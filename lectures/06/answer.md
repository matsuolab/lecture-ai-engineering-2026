# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要'})

- STEP 4 の [tool call]：
- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：`app/mcp_server.py` に `server.tool()(tools.get_lecture_summary)` を1行追加して公開した。
- 結果：`--list-tools` のツール数が8個に増え、`glossary_get_lecture_summary` が表示された。「第2回では何を学びますか？」の質問で `[tool call] glossary_get_lecture_summary({'lecture': 2})` が呼ばれ、`uv run pytest -q` も 21 passed で通過した。
- 気づき・疑問：エージェント側の `app/mcp_servers.json` や `app/mcp_agent.py` を一切変更しなくても、サーバー側でツールを公開するだけでエージェント起動時に動的にツール一覧が取得され、自動的に利用できるようになることが確認できた。