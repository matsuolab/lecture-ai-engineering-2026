# 第6回 解答

## 演習

- STEP 1 のツールの名前：glossary_search_glossary

- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})

- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})

- STEP 4 の [tool call]：

aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 バージョニング 概要'})

aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Using versioning S3 developer guide'})

- 気づき・疑問：

従来のエージェントではPython関数を直接ツールとして登録していたが、MCPではサーバーを介してツールを利用できることを確認した。

app/mcp_servers.jsonに設定を追加することで、既存のエージェントを大きく変更せずに、fetchやAWS Knowledgeなどの外部ツールを利用できた。

STEP 4では、AWS Knowledge MCPサーバーへの接続により5個のAWS関連ツールが追加され、モデルがドキュメント検索を2回行って回答を生成した。

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
- STEP 2 の [tool call]：
- STEP 3 の [tool call]：
- STEP 4 の [tool call]：
- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎 / 実装 / 発展
- やったこと：
- 結果：
- 気づき・疑問：
