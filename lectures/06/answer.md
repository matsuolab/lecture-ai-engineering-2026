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

- 取り組んだレベル：基礎 / 実装 / 発展
- やったこと：
- 結果：
- 気づき・疑問：
