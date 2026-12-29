"""第1回: 素のLLMに質問するスクリプト（単発モード・対話モード対応）。

使い方:
    uv run python -m app.ask "LoRAとは何ですか？"
    uv run python -m app.ask            # 質問を省略すると、講座に固有の質問をする
    uv run python -m app.ask --chat     # 会話履歴を保ったまま続けて質問する
"""

import argparse
import time

from google import genai
from google.genai import errors

from app.config import MODEL, api_error_message, get_api_key

# 講座に固有の質問。正しい答えは data/glossary.json の homework-levels にある
DEFAULT_QUESTION = "AIE2026の講座の宿題にある「3レベル」とは何ですか？"


def ask(question: str) -> str:
    client = genai.Client(api_key=get_api_key())
    start = time.perf_counter()
    response = client.models.generate_content(model=MODEL, contents=question)
    elapsed = time.perf_counter() - start

    usage = response.usage_metadata
    print(f"[time] {elapsed:.2f} sec")
    print(
        f"[tokens] 入力 {usage.prompt_token_count} "
        f"/ 出力 {usage.candidates_token_count}"
    )

    return response.text


def chat() -> None:
    """会話履歴を保ったまま連続して質問できる対話ループ。"""
    client = genai.Client(api_key=get_api_key())
    chat_session = client.chats.create(model=MODEL)

    print(f"[model] {MODEL}（対話モード）")
    print("終了するには 'exit' または 'quit' と入力してください。\n")

    while True:
        try:
            question = input("あなた> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n終了します。")
            break

        if not question:
            continue
        if question.lower() in {"exit", "quit"}:
            print("終了します。")
            break

        try:
            response = chat_session.send_message(question)
        except errors.APIError as e:
            print(api_error_message(e.code, e.message))
            continue

        usage = response.usage_metadata
        print(
            f"[tokens] 入力 {usage.prompt_token_count} "
            f"/ 出力 {usage.candidates_token_count}"
        )
        print(f"AI> {response.text}\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="素のLLMに質問する")
    parser.add_argument("question", nargs="?", default=DEFAULT_QUESTION)
    parser.add_argument(
        "--chat",
        action="store_true",
        help="会話履歴を保ったまま続けて質問する対話モードで起動する",
    )
    args = parser.parse_args()

    if args.chat:
        chat()
        return

    print(f"[model] {MODEL}")
    print(f"[質問] {args.question}\n")
    try:
        print(ask(args.question))
    except errors.APIError as e:
        print(api_error_message(e.code, e.message))
        raise SystemExit(1)


if __name__ == "__main__":
    main()