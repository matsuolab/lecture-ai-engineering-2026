# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 versioning overview', 'topics': ['general']})

- 気づき・疑問：ツールが動く場所である自分のパソコンの中や外部のサーバーでの起動の仕方がバラバラでも、設定ファイル（app/mcp_servers.json）に書き足すだけで、すべて同じように扱えている。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：
  `app/mcp_server.py` に `server.tool()(tools.get_lecture_summary)` の1行の入力、用語集 MCP サーバーから公開するツールに `get_lecture_summary` を追加する。エージェント側の設定（`app/mcp_servers.json`）やコード（`app/mcp_agent.py`）は変更していない。
- 結果：
  - `uv run python -m app.mcp_agent --list-tools` を実行し、モデルに見えているツールが7個から8個に増え、`glossary_get_lecture_summary` が追加される。
  - `uv run python -m app.mcp_agent --trace "第2回では何を学びますか？"` を実行し、`[tool call] glossary_get_lecture_summary({'lecture': 2})` が呼ばれて第2回の要点となる。
  - `uv run pytest -q` を実行し、`11 passed in 4.00s` で全テストを行う。

- 気づき・疑問：エージェントの起動すると MCP サーバーから公開中のツール一覧を動的に取得する。エージェント側のコードや設定を書き換えなくても、サーバー側に1行の追加で新しいツールが自動的に認識される。
