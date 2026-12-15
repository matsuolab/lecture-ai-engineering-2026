# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 versioning overview'})
- 気づき・疑問：MCP サーバーはツールの名前・説明・引数をエージェントに渡し、エージェントはユーザーの質問に合うツールを選んで呼び出す仕組みだと分かった。用語集はローカルのコマンドで起動し、fetch は uvx で取得して起動し、AWS は URL に接続する点の違いも確認できた。外部サーバーに渡す質問や取得した内容は提供者側に送られる可能性があるため、サーバーの出所とリスクを確認する必要がある。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：`app/mcp_server.py` に `server.tool()(tools.get_lecture_summary)` を追加して、講義要点を取得するツールを MCP サーバーから公開した。エージェント側の設定やコードは変更せず、「第2回では何を学びますか？」と質問した。
- 結果：ツール一覧に `glossary_get_lecture_summary` が増え、質問時に `[tool call] glossary_get_lecture_summary({'lecture': 2})` として呼ばれたことを確認した。`uv run pytest -q` は21件すべて成功した。
- 気づき・疑問：サーバー側で公開したツールをエージェント側に個別登録せず、設定ファイルの MCP サーバー経由で受け取れることが分かった。関数の docstring と型ヒントは MCP のツール説明・引数としてモデルに渡されるため、説明文の内容がツール選択に影響する点も確認したい。
