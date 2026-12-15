# lambda/index.py
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request

import boto3


# Lambda コンテキストからリージョンを抽出する関数
def extract_region_from_arn(arn):
    # ARN 形式: arn:aws:lambda:region:account-id:function:function-name
    match = re.search(r"arn:aws:lambda:([^:]+):", arn)
    if match:
        return match.group(1)
    return "us-east-1"  # デフォルト値


secrets_manager_client = None
cached_gemini_api_key = None

MODEL_ID = os.environ.get("MODEL_ID", "gemini-3.5-flash-lite")
GEMINI_API_KEY_SECRET_ARN = os.environ.get("GEMINI_API_KEY_SECRET_ARN")
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent"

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


def get_gemini_api_key(context):
    global secrets_manager_client, cached_gemini_api_key

    if cached_gemini_api_key is not None:
        return cached_gemini_api_key
    if not GEMINI_API_KEY_SECRET_ARN:
        raise RuntimeError("GEMINI_API_KEY_SECRET_ARN environment variable is required")

    if secrets_manager_client is None:
        region = extract_region_from_arn(context.invoked_function_arn)
        secrets_manager_client = boto3.client("secretsmanager", region_name=region)

    secret = secrets_manager_client.get_secret_value(
        SecretId=GEMINI_API_KEY_SECRET_ARN
    ).get("SecretString")
    if not isinstance(secret, str) or not secret.strip():
        raise RuntimeError("Gemini API key secret does not contain a string value")

    cached_gemini_api_key = secret.strip()
    return cached_gemini_api_key


def lambda_handler(event, context):
    try:
        # event には、ログインのトークン（Authorization ヘッダー）やメールアドレスが
        # 含まれるため、ログにはそのまま書かない

        # リクエストボディの解析
        message, conversation_history = parse_request(event)

        print("Using Gemini model:", MODEL_ID)

        messages = conversation_history.copy()
        messages.append({"role": "user", "content": message})

        # 画面側の assistant を Gemini の model に変換して履歴を送る
        contents = [
            {
                "role": "model" if msg["role"] == "assistant" else "user",
                "parts": [{"text": msg["content"]}],
            }
            for msg in messages
        ]

        request_payload = {
            "contents": contents,
            "generationConfig": {
                "maxOutputTokens": 512,
                "temperature": 0.7,
                "topP": 0.9
            }
        }
        #モデルにリクエストを送信
        model_name = urllib.parse.quote(MODEL_ID, safe=".-_")
        request = urllib.request.Request(
            GEMINI_API_URL.format(model_name),
            data=json.dumps(request_payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": get_gemini_api_key(context),
            },
            method="POST",
        )

        try:
            with urllib.request.urlopen(request, timeout=25) as response:
                response_body = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as error:
            print(f"Gemini API returned HTTP {error.code}")
            raise RuntimeError(
                f"Gemini API request failed with HTTP {error.code}"
            ) from error
        except urllib.error.URLError as error:
            print("Gemini API connection failed:", error.reason)
            raise RuntimeError("Gemini API connection failed") from error

        candidates = response_body.get("candidates")
        if not isinstance(candidates, list) or not candidates:
            raise RuntimeError("No candidates in Gemini API response")
        parts = candidates[0].get("content", {}).get("parts", [])
        if not parts or not isinstance(parts[0].get("text"), str):
            raise RuntimeError("No text content in Gemini API response")

        assistant_response = parts[0]["text"]
        usage_metadata = response_body.get("usageMetadata")
        print("Gemini token usage:", json.dumps(usage_metadata, ensure_ascii=False))

        # 画面が使う履歴の role は assistant のままにする
        messages.append({
            "role": "assistant",
            "content": assistant_response
        })

        # 成功レスポンスの返却
        return make_response(200, {
            "success": True,
            "response": assistant_response,
            "conversationHistory": messages,
            "usageMetadata": usage_metadata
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
