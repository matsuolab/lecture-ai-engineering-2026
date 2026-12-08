"""第6回: 用語集と各回の要点を MCP サーバーとして公開する。

使い方:
    uv run python -m app.mcp_agent --list-tools     # このサーバーが公開するツールを一覧する（APIキー不要）
    uv run python -m app.mcp_server --http          # Streamable HTTP で起動する（http://127.0.0.1:8000/mcp）

引数なしで実行すると stdio（標準入出力）で待ち受ける。これは MCP クライアント（app.mcp_agent など）が
サブプロセスとして起動する使い方なので、手で実行すると入力待ちのまま止まって見える。

第3回では tools.py の関数を agent.py に直接登録した。MCP サーバーにすると、同じ関数を
エージェントのプログラム（app/mcp_agent.py）からも、MCP に対応したほかのソフトウェアからも、
共通の手順で使えるようになる。
"""

import argparse
from pathlib import Path

from mcp.server.mcpserver import MCPServer

from app import tools

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# サーバーの名前と説明。クライアントに表示される（設定ファイル側のキー "glossary" とは別物）
server = MCPServer(
    "aie2026-glossary",
    instructions="AIE2026（AIエンジニアリング実践講座）の用語集と各回の要点を提供する。",
)

# 第3回と同じ関数を、そのまま MCP のツールとして公開する。docstring と型ヒントが説明文になる
server.tool()(tools.search_glossary)

# TODO(宿題・基礎): get_lecture_summary も公開しよう
server.tool()(tools.get_lecture_summary)


@server.tool()
def make_quiz(lecture: int, num_questions: int = 3) -> str:
    """指定した回の講義要点をもとにクイズ問題を作成する。

    Args:
        lecture: クイズを出題する回の番号（1以上の整数）。
        num_questions: 出題数（1〜5の整数、既定は3）。
    """
    lectures_dir = DATA_DIR / "lectures"
    available_nums = sorted(
        int(p.stem)
        for p in lectures_dir.glob("*.md")
        if p.stem.isdigit()
    )

    if lecture not in available_nums:
        avail_str = ", ".join(f"第{n}回" for n in available_nums) if available_nums else "なし"
        return (
            f"第{lecture}回は対象範囲外です（存在しないか、まだ用意されていません）。"
            f"現在利用できる回: {avail_str}。"
        )

    if not (1 <= num_questions <= 5):
        return (
            f"問題数 {num_questions} は対象範囲外です。"
            "1〜5の範囲で指定してください。"
        )

    summary_path = lectures_dir / f"{lecture:02d}.md"
    summary_text = summary_path.read_text(encoding="utf-8")

    return (
        f"第{lecture}回のクイズ作成用データ（出題数: {num_questions}問）を取得しました。\n"
        f"以下の要点を踏まえて、{num_questions}問の選択式または記述式クイズを作成してください。\n\n"
        f"{summary_text}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="用語集 MCP サーバー")
    parser.add_argument("--http", action="store_true", help="Streamable HTTP で起動する（既定は stdio）")
    args = parser.parse_args()
    if args.http:
        print("MCP サーバーを http://127.0.0.1:8000/mcp で起動します（Ctrl+C で停止）")
        server.run(transport="streamable-http")
    else:
        # stdio では標準出力がプロトコルの通信路になるので、print してはいけない
        server.run()


if __name__ == "__main__":
    main()