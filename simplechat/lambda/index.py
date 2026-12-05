# lambda/index.py
import json
import os
import urllib.request
import urllib.error
from urllib.parse import quote


# ------------------------------------------------------------
# Gemini API 設定
# ------------------------------------------------------------

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

# 使用するGeminiモデル
MODEL_ID = os.environ.get("MODEL_ID", "gemini-3.5-flash")

GEMINI_API_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    + quote(MODEL_ID, safe="")
    + ":generateContent"
)


# ------------------------------------------------------------
# リクエスト制限
# ------------------------------------------------------------

MAX_MESSAGE_CHARS = 4000

# モデルに送る会話履歴の数
# 0の場合、過去の会話履歴を送信しない
MAX_HISTORY_MESSAGES = 0


# ------------------------------------------------------------
# 画面に返すHTTPヘッダー（CORS）
# ------------------------------------------------------------

RESPONSE_HEADERS = {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": (
        "Content-Type,X-Amz-Date,Authorization,"
        "X-Api-Key,X-Amz-Security-Token"
    ),
    "Access-Control-Allow-Methods": "OPTIONS,POST"
}


# ------------------------------------------------------------
# リクエストの内容に誤りがあるときに使う例外
# ------------------------------------------------------------

class BadRequest(Exception):
    pass


# ------------------------------------------------------------
# HTTPレスポンスを作成
# ------------------------------------------------------------

def make_response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": RESPONSE_HEADERS,
        "body": json.dumps(body, ensure_ascii=False)
    }


# ------------------------------------------------------------
# リクエストボディを解析
# ------------------------------------------------------------

def parse_request(event):

    try:
        body = json.loads(event.get("body") or "")
    except json.JSONDecodeError:
        raise BadRequest("request body must be JSON")

    if not isinstance(body, dict):
        raise BadRequest("request body must be a JSON object")

    message = body.get("message")

    if not isinstance(message, str) or not message.strip():
        raise BadRequest("message must be a non-empty string")

    if len(message) > MAX_MESSAGE_CHARS:
        raise BadRequest(
            f"message must be at most {MAX_MESSAGE_CHARS} characters"
        )

    conversation_history = body.get("conversationHistory", [])

    if not isinstance(conversation_history, list):
        raise BadRequest("conversationHistory must be a list")

    for msg in conversation_history:

        if (
            not isinstance(msg, dict)
            or msg.get("role") not in ("user", "assistant")
            or not isinstance(msg.get("content"), str)
            or len(msg["content"]) > MAX_MESSAGE_CHARS
        ):
            raise BadRequest(
                "conversationHistory has an invalid message"
            )

    # 新しいほうからMAX_HISTORY_MESSAGES件だけ使用
    if MAX_HISTORY_MESSAGES == 0:
        history = []
    else:
        history = conversation_history[-MAX_HISTORY_MESSAGES:]

    # 会話はユーザーの発言から始める
    while history and history[0]["role"] != "user":
        history = history[1:]

    return message, history


# ------------------------------------------------------------
# Gemini APIを呼び出す
# ------------------------------------------------------------

def invoke_gemini(contents):

    if not GEMINI_API_KEY:
        raise RuntimeError(
            "GEMINI_API_KEY environment variable is not configured"
        )

    # Gemini API用リクエストペイロード
    request_payload = {
        "contents": contents,
        "generationConfig": {
            "maxOutputTokens": 512,
            "temperature": 0.7,
            "topP": 0.9
        }
    }

    # JSON形式に変換
    request_body = json.dumps(
        request_payload,
        ensure_ascii=False
    ).encode("utf-8")

    # HTTPリクエストを作成
    req = urllib.request.Request(
        GEMINI_API_URL,
        data=request_body,
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": GEMINI_API_KEY
        },
        method="POST"
    )

    # Gemini APIを呼び出す
    try:
        with urllib.request.urlopen(req, timeout=60) as response:
            response_body = json.loads(
                response.read().decode("utf-8")
            )

    except urllib.error.HTTPError as error:

        error_body = error.read().decode(
            "utf-8",
            errors="replace"
        )

        print(
            "Gemini API HTTP error:",
            error.code,
            error_body
        )

        raise RuntimeError(
            f"Gemini API returned HTTP {error.code}"
        )

    except urllib.error.URLError as error:

        print("Gemini API connection error:", str(error))

        raise RuntimeError(
            "Failed to connect to Gemini API"
        )

    return response_body


# ------------------------------------------------------------
# Lambda ハンドラー
# ------------------------------------------------------------

def lambda_handler(event, context):

    try:

        # リクエストボディの解析
        message, conversation_history = parse_request(event)

        print("Processing message")
        print("Using Gemini model:", MODEL_ID)

        # ----------------------------------------------------
        # 会話履歴をGemini API形式に変換
        # ----------------------------------------------------

        contents = []

        for msg in conversation_history:

            if msg["role"] == "user":
                gemini_role = "user"

            else:
                # assistant → model
                gemini_role = "model"

            contents.append({
                "role": gemini_role,
                "parts": [
                    {
                        "text": msg["content"]
                    }
                ]
            })

        # ----------------------------------------------------
        # 今回のユーザーメッセージを追加
        # ----------------------------------------------------

        contents.append({
            "role": "user",
            "parts": [
                {
                    "text": message
                }
            ]
        })

        # ----------------------------------------------------
        # Gemini APIを呼び出す
        # ----------------------------------------------------

        print(
            "Calling Gemini generateContent API"
        )

        response_body = invoke_gemini(contents)

        # ----------------------------------------------------
        # Gemini APIのレスポンスを確認
        # ----------------------------------------------------

        candidates = response_body.get("candidates", [])

        if not candidates:
            print(
                "No candidates returned:",
                json.dumps(
                    response_body,
                    ensure_ascii=False,
                    default=str
                )
            )
            raise RuntimeError(
                "No response candidates from Gemini"
            )

        candidate_content = candidates[0].get("content", {})

        parts = candidate_content.get("parts", [])

        if not parts:
            raise RuntimeError(
                "No response parts from Gemini"
            )

        # ----------------------------------------------------
        # アシスタントの回答を取得
        # ----------------------------------------------------

        assistant_response = "".join(
            part["text"]
            for part in parts
            if isinstance(part.get("text"), str)
        )

        if not assistant_response:
            raise RuntimeError(
                "No text response from Gemini"
            )

        # ----------------------------------------------------
        # トークン使用量を取得
        # ----------------------------------------------------

        usage_metadata = response_body.get(
            "usageMetadata",
            {}
        )

        print(
            "Gemini usageMetadata:",
            json.dumps(
                usage_metadata,
                ensure_ascii=False
            )
        )

        # ----------------------------------------------------
        # 会話履歴にアシスタントの回答を追加
        # ----------------------------------------------------

        messages = conversation_history.copy()

        messages.append({
            "role": "user",
            "content": message
        })

        messages.append({
            "role": "assistant",
            "content": assistant_response
        })

        # ----------------------------------------------------
        # 成功レスポンスを返却
        # ----------------------------------------------------

        return make_response(200, {
            "success": True,
            "response": assistant_response,
            "conversationHistory": messages
        })

    # --------------------------------------------------------
    # 400 Bad Request
    # --------------------------------------------------------

    except BadRequest as error:

        print("Bad request:", str(error))

        return make_response(400, {
            "success": False,
            "error": str(error)
        })

    # --------------------------------------------------------
    # 500 Internal Server Error
    # --------------------------------------------------------

    except Exception as error:

        print("Error:", str(error))

        return make_response(500, {
            "success": False,
            "error": "Internal server error"
        })
