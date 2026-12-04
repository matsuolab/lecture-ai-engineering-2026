# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：2つ目のfetchのGemini API key取得の際、環境を再起動したので消えてしまいました。
- STEP 2 の [tool call]：2つ目のfetchのGemini API key取得の際、環境を再起動したので消えてしまいました。
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要', 'topics': ['general']})
- 気づき・疑問：LLMが「このツールが最も今回の質問への回答に適している」と判断してツールを呼び出しているのならば、mcp_servers.jsonなどには特にツールの適した用途などは記載されていないのに何を根拠にしているのかが疑問。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：app/mcp_server.pyにserver.tool()(tools.get_lecture_summary)を追記
- 結果：
        ・ツール一覧にglossary_get_lecture_summaryが追加された
        ・"第2回では何を学びますか？"という質問に対し、glossary_get_lecture_summary({'lecture': 2})が呼び出され、適切に回答が生成された
- 気づき・疑問：mcp_servers.jsonを変更せずにmcp_server.pyを変更するだけでなぜ呼び出されるツールが更新されたのか？
