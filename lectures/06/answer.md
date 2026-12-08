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
  - 存在しない講義番号や境界値の挙動を確認するため、`python -m app.mcp_agent --trace "第0回の講義の要点を教えて"` と `python -m app.mcp_agent --trace "第30回の講義の要点を教えて"` を実行した。
  - `uv run pytest -q` を実行し、既存テストが通ることを確認した。
- 結果:
  - `--list-tools` の表示ツールが1個から2個に増え、`glossary_get_lecture_summary`（引数: `lecture` 整数）が一覧に表示された。
  - `--trace` で `glossary_get_lecture_summary({'lecture': 2})` が呼ばれ、第2回（ファインチューニングとLoRA）の要点が返り、それを元に回答が生成された（モデル応答2回）。
  - 存在しない回（`0` と `30`）を指定した際も、`glossary_get_lecture_summary({'lecture': 0})` や `glossary_get_lecture_summary({'lecture': 30})` が呼ばれ、未登録である旨と用意されている回（01, 02, 03, 04, 06, 07…）が返却され、最終回答でもそれを踏まえて案内された。
  - `pytest` は21件すべて成功（`21 passed`）した。
- 気づき・疑問:
  - エージェント側（`app/mcp_agent.py` や `app/mcp_servers.json`）を変更しなくても、MCP サーバー側でツールを追加公開するだけで起動時に一覧へ反映され、質問内容に応じて適切に呼び分けられることが分かった。
  - 登録のない講義番号（`0` や `30`）を渡してもエラーで落ちたり推測で補完したりせず、未登録の旨と利用可能な回を案内する堅実な挙動になっていることが確認できた。
