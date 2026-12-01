
import json
import os
import urllib.request
import urllib.error

import boto3


GEMINI_MODEL = os.environ.get(
    "GEMINI_MODEL", "gemini-3.5-flash-lite"
)


def invoke_gemini(message, history):
    secret_arn = os.environ["GEMINI_SECRET_ARN"]

    # APIキーはTerraformの状態やLambdaの環境変数に保存しない。
    # 実行時にSecrets Managerから取得する。
    client = boto3.client("secretsmanager")
    result = client.get_secret_value(SecretId=secret_arn)
    api_key = result["SecretString"]

    contents = []

    for item in history:
        role = "user" if item["role"] == "user" else "model"
        contents.append({
            "role": role,
            "parts": [{"text": item["content"]}]
        })

    contents.append({
        "role": "user",
        "parts": [{"text": message}]
    })

    payload = {
        "contents": contents,
        "generationConfig": {
            "maxOutputTokens": 512,
            "temperature": 0.7
        }
    }

    url = (
        "https://generativelanguage.googleapis.com/"
        f"v1beta/models/{GEMINI_MODEL}:generateContent"
    )

    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            data = json.load(response)
    except urllib.error.HTTPError as error:
        # APIキーやリクエスト本文をログに出さない
        raise RuntimeError(
            f"Gemini API returned HTTP {error.code}"
        ) from None

    candidates = data.get("candidates", [])
    if not candidates:
        raise RuntimeError("Gemini returned no candidates")

    parts = candidates[0].get("content", {}).get("parts", [])
    answer = "".join(
        part["text"]
        for part in parts
        if isinstance(part.get("text"), str)
    )

    if not answer:
        raise RuntimeError("Gemini returned no text")

    print("Using model:", GEMINI_MODEL)
    print("Gemini response received successfully")

    return answer
