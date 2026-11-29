# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：(app.agnet)search_materials,
 (app.mcp_agent)glossary_search_glossary,fetch_fetch,aws_aws___read_documentation,aws_aws___search_documentation,aws_aws___list_regions,aws_aws___get_regional_availability,aws_aws___retrieve_skill
- STEP 2 の [tool call]：glossary_search_glossary
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'}),glossary_search_glossary({'query': 'MCP'})
- STEP 4 の [tool call]：[tool call]   aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 バージョニング 概要'}),[tool call]   aws_aws___search_documentation({'search_phrase': '"Versioning" site:docs.aws.amazon.com/AmazonS3/latest/userguide', 'topics': ['general']})
- 気づき・疑問：2回tool callをしているのか気になりました。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：mcp_server.pyにget_lecture_summaryを追加した。
- 結果：新しく追加したget_lecture_summaryを使用して講義の要約を行った。
- 気づき・疑問：サーバー側だけ変更すればエージェント側を変更せずに機能を追加できるのは便利だなと感じた。
