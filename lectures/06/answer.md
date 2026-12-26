# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：[glossary_search_glossary]
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：MCP サーバー（app/mcp_servers.json）
- STEP 4 の [tool call]：[tools] MCP サーバー（app/mcp_servers.json）,[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'}),[tool call]   aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要'}),aws_aws___search_documentation({'search_phrase': 'Using versioning in S3 buckets'})
- 気づき・疑問：MCPサーバーを使用するのはすごく簡単ではあるが、簡単すぎる分どういう危険性や情報があるのかをちゃんとしらないといけないと感じた。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：get_lecture_summaryも公開をする
- 結果：講座を参照して回答ができるようになった
- 気づき・疑問：この程度のツールの量であればいいが、大量にツールを参照させるとむしろツールが多すぎて精度が悪くなる可能性があるのかなと疑問になった。
