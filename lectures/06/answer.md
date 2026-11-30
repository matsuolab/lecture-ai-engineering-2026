# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：`glossary_search_glossary`、`glossary_get_lecture_summary`（宿題の基礎で追加）
- STEP 2 の [tool call]：`glossary_search_glossary({'query': '3レベル'})`
- STEP 3 の [tool call]：
- STEP 4 の [tool call]：
- 気づき・疑問：第5回までのエージェントには `search_materials` が直接登録されている一方、第6回のエージェントはMCPサーバーからツールを受け取る。STEP 2 のトレースでは用語検索ツールが呼ばれ、結果を受けて回答し、モデル応答は2回だった。現在の `app/mcp_servers.json` では `fetch` と `aws` が `glossary` の中に入っているため、サーバーとして一覧に出ず、STEP 3・4 は未確認。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：`app/mcp_server.py` で `tools.get_lecture_summary` を MCP ツールとして登録した。
- 結果：ツール一覧に `glossary_get_lecture_summary` が追加された。「第2回では何を学びますか？」と質問すると `lecture=2` でツールが呼ばれ、第2回の要点を含む回答が返った。
- 気づき・疑問：エージェント側のコードを変更しなくても、MCP サーバーが公開するツールを追加すると、エージェントが一覧からそのツールを使えることを確認した。`--trace` でツール呼び出しと戻り値、その後の回答まで追えた。
