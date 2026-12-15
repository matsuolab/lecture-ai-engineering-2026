# lambda/index.py
import json
import os
import boto3
from urllib.parse import quote
from urllib.request import Request, urlopen

# モデルID
MODEL_ID = os.environ.get("MODEL_ID", "us.amazon.nova-lite-v1:0")
GEMINI_API_KEY_SECRET_ARN = os.environ.get("GEMINI_API_KEY_SECRET_ARN", "")
gemini_api_key = None
secrets_manager_client = None

# 1 回のリクエストで受け付ける量の上限
MAX_MESSAGE_CHARS = 4000     # 1 つのメッセージの文字数
MAX_HISTORY_MESSAGES = 20    # モデルに送る会話の履歴の数（古いものから捨てる）

# 画面に返す HTTP ヘッダー（CORS）
RESPONSE_HEADERS = {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token",
    "Access-Control-Allow-Methods": "OPTIONS,POST"
}


def get_gemini_api_key():
    global gemini_api_key, secrets_manager_client
    if gemini_api_key is None:
        if not GEMINI_API_KEY_SECRET_ARN:
            raise RuntimeError("GEMINI_API_KEY_SECRET_ARN is not configured")
        if secrets_manager_client is None:
            secrets_manager_client = boto3.client("secretsmanager")
        secret = secrets_manager_client.get_secret_value(
            SecretId=GEMINI_API_KEY_SECRET_ARN
        ).get("SecretString")
        if not isinstance(secret, str) or not secret:
            raise RuntimeError("Gemini API key secret has no SecretString")
        gemini_api_key = secret
    return gemini_api_key


def invoke_gemini(contents):
    request_payload = {
        "contents": [
            {
                "role": "model" if message["role"] == "assistant" else "user",
                "parts": [{"text": message["content"]}]
            }
            for message in contents
        ],
        "generationConfig": {
            "maxOutputTokens": 2048,
            "temperature": 0.7,
            "topP": 0.9
        }
    }
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"{quote(MODEL_ID, safe='')}:generateContent"
    )
    request = Request(
        url,
        data=json.dumps(request_payload).encode("utf-8"),
        headers={
            "x-goog-api-key": get_gemini_api_key(),
            "Content-Type": "application/json"
        },
        method="POST"
    )
    with urlopen(request, timeout=25) as response:
        return json.loads(response.read())


# リクエストの内容に誤りがあるときに使う例外（400 を返す）
class BadRequest(Exception):
    pass


def make_response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": RESPONSE_HEADERS,
        "body": json.dumps(body)
    }


# リクエストボディを確かめ、メッセージと会話履歴を取り出す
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

    # 新しいほうから MAX_HISTORY_MESSAGES 件だけ使う。
    # 会話はユーザーの発言から始める必要があるので、先頭の assistant は捨てる
    history = conversation_history[-MAX_HISTORY_MESSAGES:]
    while history and history[0]["role"] != "user":
        history = history[1:]

    return message, history


def lambda_handler(event, context):
    try:
        # event には、ログインのトークン（Authorization ヘッダー）やメールアドレスが
        # 含まれるため、ログにはそのまま書かない

        # リクエストボディの解析
        message, conversation_history = parse_request(event)

        print("Processing message:", message)
        print("Using model:", MODEL_ID)

        # 会話履歴を使用
        messages = conversation_history.copy()

        # ユーザーメッセージを追加
        messages.append({
            "role": "user",
            "content": message
        })

        print("Calling Gemini generateContent API")
        response_body = invoke_gemini(messages)
        print("Gemini response:", json.dumps(response_body, ensure_ascii=False))

        candidates = response_body.get("candidates")
        if not isinstance(candidates, list) or not candidates:
            raise RuntimeError("No response candidates from Gemini")
        parts = candidates[0].get("content", {}).get("parts", [])
        assistant_response = next(
            (part["text"] for part in parts
             if isinstance(part, dict) and isinstance(part.get("text"), str)),
            None
        )
        if assistant_response is None:
            raise RuntimeError("No response text from Gemini")

        # アシスタントの応答を会話履歴に追加
        messages.append({
            "role": "assistant",
            "content": assistant_response
        })

        # 成功レスポンスの返却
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
        # 詳しい内容はログにだけ書く（ロールの ARN などを画面に返さない）
        print("Error:", str(error))
        return make_response(500, {
            "success": False,
            "error": "Internal server error"
        })
