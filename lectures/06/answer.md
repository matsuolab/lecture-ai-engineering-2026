# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：MCP サーバー（app/mcp_servers.json）
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]： fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要', 'topics': ['general']})
- 気づき・疑問：実装を実行した結果、ステップが進むごとにモデルの応答回数が増えていった。[tool call] でツールを呼び出し、[tool return] で結果を受け取り、その結果をもとに次の応答を生成していることに気づいた。モデルが一度の応答で処理を終えるのではなく、ツールとのやり取りを挟みながら段階的に処理している点が興味深かった。どの条件で次のステップへ進むのか、また応答回数に上限があるのか疑問に思った。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎 / 実装 / 発展
- やったこと：
- 結果：
- 気づき・疑問：
