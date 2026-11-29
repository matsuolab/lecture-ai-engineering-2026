# 第6回 解答

## 演習

- STEP 1 のツールの名前：search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要', 'topics': ['general']})
            [tool call]：aws_aws___search_documentation({'search_phrase': 'Using versioning in S3 buckets overview', 'topics': ['general']})
- 気づき・疑問：
　最終的にAWS側でのsearch documentationが呼ばれた．

## 宿題
- 取り組んだレベル：基礎
- やったこと：MCPサーバーに，ツールをもう一つ公開した(get_lecture_summary)
- 結果：
　「uv run python -m app.mcp_agent --trace "第2回では何を学びますか?" 」を実行．
　[tool call]   glossary_get_lecture_summary({'lecture': 2})
- 気づき・疑問：
　MCPサーバーに公開したツールがコールされた．
