# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：[glossary_search_glossary]
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 versioning overview'})
- 気づき・疑問：mcp_servers.json で設定した3種類のサーバの使い分けを行っている箇所が気になりました。質問が曖昧な場合に意図しないサーバを見に行くのでしょうか。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：mcp_server.py に "get_lecture_summary" をツールとして追加した。
- 結果：[tool call]   glossary_get_lecture_summary({'lecture': 2}) の通り、追加したツールを mcpサーバ経由で使用し、適切な返答が出ることを確認しました。
- 気づき・疑問：特になし。演習で感じたことと同様。
