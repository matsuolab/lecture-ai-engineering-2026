# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要'})、aws_aws___search_documentation({'topics': ['general', 'reference_documentation'], 'search_phrase': '"Versioning" "Amazon S3" what is versioning'})
- 気づき・疑問：質問内容に応じて検索ツールを複数回呼び出し、検索条件を変えながら必要な情報を絞り込んでいた。ツールの数が増えた場合、AIエージェントが適切なツールを選択できるのか。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：app/mcp_server.pyにserver.tool()(tools.get_lecture_summary)を追加し、講義の要約を取得するMCPツールを公開した。
- 結果：MCPツールが7個から8個に増加、glossary_get_lecture_summary が一覧に追加、「第2回では何を学びますか？」という質問で追加したツールが呼び出された、pytestの結果：21 passed in 4.38s
- 気づき・疑問：MCPサーバー側にツールを追加するだけで、エージェント側のコードや接続設定を変更せずに、新しいツールを利用できる
