# lambda/index.py
import json
import os
import boto3
import re  # Import regular expressions.
from datetime import datetime, timedelta, timezone
from botocore.config import Config
from botocore.exceptions import ClientError


# Extract the region from the Lambda context.
def extract_region_from_arn(arn):
    # ARN format: arn:aws:lambda:region:account-id:function:function-name
    match = re.search('arn:aws:lambda:([^:]+):', arn)
    if match:
        return match.group(1)
    return "us-east-1"  # Default region

# Initialize the global client before the handler runs.
bedrock_client = None
bedrock_region = None

# Model ID
MODEL_ID = os.environ.get("MODEL_ID", "us.amazon.nova-lite-v1:0")

# ------------------------------------------------------------
# Fallback to shared Bedrock access
# Temporary for Lecture 07. Do not use for the final project.
# The shared role is removed after the homework deadline.
#
# If Bedrock is unavailable in your account (verification pending or a zero
# daily token quota), assume the shared role in the course team's account
# and invoke Bedrock there. Only Amazon Nova models are available.
# ------------------------------------------------------------
SHARED_BEDROCK_ROLE_ARN = os.environ.get("SHARED_BEDROCK_ROLE_ARN", "")
use_shared_bedrock = False   # After fallback, keep using shared access for this Lambda instance.
shared_bedrock_client = None
shared_bedrock_expiration = None


def cannot_use_own_bedrock(error):
    # Check whether the error indicates Bedrock is unavailable in this account.
    if not isinstance(error, ClientError):
        return False
    code = error.response.get("Error", {}).get("Code", "")
    message = error.response.get("Error", {}).get("Message", "")
    return ((code == "AccessDeniedException" and "being verified" in message)
            or (code == "ThrottlingException" and "tokens per day" in message))


def get_shared_bedrock_client():
    # Assume the shared role and create a Bedrock client with its temporary credentials.
    # Credentials expire after one hour. Refresh them when fewer than five minutes remain.
    global shared_bedrock_client, shared_bedrock_expiration
    now = datetime.now(timezone.utc)
    if shared_bedrock_client is None or shared_bedrock_expiration - now < timedelta(minutes=5):
        sts = boto3.client('sts', region_name=bedrock_region)
        credentials = sts.assume_role(
            RoleArn=SHARED_BEDROCK_ROLE_ARN,
            RoleSessionName="simplechat-shared-bedrock"
        )["Credentials"]
        shared_bedrock_client = boto3.client(
            'bedrock-runtime',
            region_name=bedrock_region,
            aws_access_key_id=credentials["AccessKeyId"],
            aws_secret_access_key=credentials["SecretAccessKey"],
            aws_session_token=credentials["SessionToken"]
        )
        shared_bedrock_expiration = credentials["Expiration"]
    return shared_bedrock_client


def invoke_bedrock(**kwargs):
    # Call Bedrock in your own account first. Fall back only if it is unavailable.
    global use_shared_bedrock
    if not use_shared_bedrock:
        try:
            return bedrock_client.invoke_model(**kwargs)
        except ClientError as error:
            if not SHARED_BEDROCK_ROLE_ARN or not cannot_use_own_bedrock(error):
                raise
            print("This account cannot use Bedrock yet:", error.response["Error"]["Code"])
            print("Switching to the shared Bedrock role (temporary, for lecture 7):", SHARED_BEDROCK_ROLE_ARN)
            use_shared_bedrock = True
    return get_shared_bedrock_client().invoke_model(**kwargs)

# Limit the amount accepted in one request to control Bedrock costs.
MAX_MESSAGE_CHARS = 4000     # Characters in one message
MAX_HISTORY_MESSAGES = 20    # History messages sent to the model, dropping oldest first

# HTTP response headers for the frontend (CORS)
RESPONSE_HEADERS = {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token",
    "Access-Control-Allow-Methods": "OPTIONS,POST"
}


# Exception for an invalid request (returns HTTP 400).
class BadRequest(Exception):
    pass


def make_response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": RESPONSE_HEADERS,
        "body": json.dumps(body)
    }


# Validate the request body and extract the message and conversation history.
def parse_request(event):
    try:
        body = json.loads(event.get('body') or '')
    except json.JSONDecodeError:
        raise BadRequest("request body must be JSON")
    if not isinstance(body, dict):
        raise BadRequest("request body must be a JSON object")

    message = body.get('message')
    if not isinstance(message, str) or not message.strip():
        raise BadRequest("message must be a non-empty string")
    if len(message) > MAX_MESSAGE_CHARS:
        raise BadRequest(f"message must be at most {MAX_MESSAGE_CHARS} characters")

    conversation_history = body.get('conversationHistory', [])
    if not isinstance(conversation_history, list):
        raise BadRequest("conversationHistory must be a list")
    for msg in conversation_history:
        if (not isinstance(msg, dict)
                or msg.get("role") not in ("user", "assistant")
                or not isinstance(msg.get("content"), str)
                or len(msg["content"]) > MAX_MESSAGE_CHARS):
            raise BadRequest("conversationHistory has an invalid message")

    # Keep only the latest MAX_HISTORY_MESSAGES messages.
    # A conversation must start with a user turn, so discard leading assistant turns.
    history = conversation_history[-MAX_HISTORY_MESSAGES:]
    while history and history[0]["role"] != "user":
        history = history[1:]

    return message, history


def lambda_handler(event, context):
    try:
        # Read the execution region from the context and initialize the client.
        global bedrock_client, bedrock_region
        if bedrock_client is None:
            bedrock_region = extract_region_from_arn(context.invoked_function_arn)
            # Retry once at most to avoid delaying fallback to the shared account.
            bedrock_client = boto3.client('bedrock-runtime', region_name=bedrock_region,
                                          config=Config(retries={"mode": "standard", "max_attempts": 2}))
            print(f"Initialized Bedrock client in region: {bedrock_region}")

        # The event can contain authentication tokens in Authorization and email addresses,
        # so do not log the raw event.

        # Parse the request body.
        message, conversation_history = parse_request(event)

        print("Processing message:", message)
        print("Using model:", MODEL_ID)

        # Use the conversation history.
        messages = conversation_history.copy()

        # Append the user message.
        messages.append({
            "role": "user",
            "content": message
        })

        # Build the request payload for Nova Lite.
        # Include the conversation history.
        bedrock_messages = []
        for msg in messages:
            if msg["role"] == "user":
                bedrock_messages.append({
                    "role": "user",
                    "content": [{"text": msg["content"]}]
                })
            elif msg["role"] == "assistant":
                bedrock_messages.append({
                    "role": "assistant",
                    "content": [{"text": msg["content"]}]
                })

        # Request payload for invoke_model
        request_payload = {
            "messages": bedrock_messages,
            "inferenceConfig": {
                "maxTokens": 512,
                "stopSequences": [],
                "temperature": 0.7,
                "topP": 0.9
            }
        }

        # Use ensure_ascii=False to keep Unicode readable instead of writing escape sequences.
        print("Calling Bedrock invoke_model API with payload:", json.dumps(request_payload, ensure_ascii=False))

        # Call invoke_model, using shared Bedrock if it is unavailable in this account.
        response = invoke_bedrock(
            modelId=MODEL_ID,
            body=json.dumps(request_payload),
            contentType="application/json"
        )

        # Parse the response.
        response_body = json.loads(response['body'].read())
        print("Bedrock response:", json.dumps(response_body, default=str, ensure_ascii=False))

        # Validate the response.
        if not response_body.get('output') or not response_body['output'].get('message') or not response_body['output']['message'].get('content'):
            raise Exception("No response content from the model")

        # Read the assistant’s reply.
        assistant_response = response_body['output']['message']['content'][0]['text']

        # Append the assistant’s reply to the history.
        messages.append({
            "role": "assistant",
            "content": assistant_response
        })

        # Return a success response.
        return make_response(200, {
            "success": True,
            "response": assistant_response,
            "conversationHistory": messages
        })

    except BadRequest as error:
        print("Bad request:", str(error))
        return make_response(400, {
            "success": False,
            "error": str(error)
        })

    except Exception as error:
        # Keep diagnostic details in logs, including role ARNs, out of the frontend response.
        print("Error:", str(error))
        return make_response(500, {
            "success": False,
            "error": "Internal server error"
        })
