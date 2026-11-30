# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
- STEP 2 の [tool call]：
- STEP 3 の [tool call]：
- STEP 4 の [tool call]：
- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル: 基礎
- やったこと:
  - `app/mcp_server.py` に `server.tool()(tools.get_lecture_summary)` を1行追加し、MCP サーバーから `get_lecture_summary` ツールを公開した（`app/mcp_servers.json` と `app/mcp_agent.py` は未変更）。
  - `git status` で変更ファイルが `app/mcp_server.py` のみであることを確認した。
  - `uv run python -m app.mcp_agent --list-tools` で公開ツールの一覧を確認した。
  - `uv run python -m app.mcp_agent --trace "第2回では何を学びますか?"` を実行し、ツール呼び出しを確認した。
  - `uv run pytest -q` を実行し、既存テストが通ることを確認した。
- 結果:
  - `--list-tools` の表示ツールが1個から2個に増え、`glossary_get_lecture_summary`（引数: `lecture` 整数）が一覧に表示された。
  - `--trace` で `glossary_get_lecture_summary({'lecture': 2})` が呼ばれ、第2回（ファインチューニングとLoRA）の要点が返り、それを元に回答が生成された（モデル応答2回）。
  - `pytest` は21件すべて成功（`21 passed`）した。
- 気づき・疑問:
  - エージェント側（`app/mcp_agent.py` や `app/mcp_servers.json`）を変更しなくても、MCP サーバー側でツールを追加公開するだけで起動時に一覧へ反映され、質問内容に応じて適切に呼び分けられることが分かった。
