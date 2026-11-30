# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：[search_materials]
- STEP 2 の [tool call]：[tool call]   glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'}) 
... [tool call]   glossary_search_glossary({'query': 'MCP'})
- STEP 4 の [tool call]：[tool call]   aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 versioning overview'})
- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：[glossary_get_lecture_summary]の追加
- 結果：--list-toolsに[glossary_get_lecture_summary]が追加されていることを確認した。
- 気づき・疑問：高い頻度でツールを追加したりする場合、MCPを用いた設計のほうがメンテナンス作業を効率的に行う事ができそうだと感じた。
