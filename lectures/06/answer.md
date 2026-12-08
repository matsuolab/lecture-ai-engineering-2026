# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：search_materials,glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 versioning overview'})
- 気づき・疑問：MCPを利用するとローカルツールだけでなく、Webページ取得やAWSの外部サービスも同じ形式で利用できることが分かった。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：app/mcp_server.py にserver.tool()(tools.get_lecture_summary)を追加し、MCPツールとして公開した。
- 結果：glossary_get_lecture_summary が利用可能であることを確認した。「第2回では何を学びますか？」の質問でget_lecture_summary が呼び出された。uv run pytest -q を実行し、21 passed を確認した。
- 気づき・疑問：MCPサーバー側で公開した get_lecture_summary が、質問時に glossary_get_lecture_summary として呼び出されることを確認した。
