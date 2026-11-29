# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：search_materials
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要', 'topics': ['general']})
- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：mcp_server.pyにツールをもう一つ公開する処理を追加した
- 結果：モデルに見えているツールが8個になり，ツール一覧に[glossary_get_lecture_summary]が追加されていた．
- 気づき・疑問：MCPサーバを使うことでツールを追加した際にエージェント側を変えなくてよくなる便利さを実感した．ツールを作る人と，エージェントを作る人で分業した場合，先にMCPサーバの仕様を決めておけば，ツールのみを追加した際にエージェント側の人は作業しなくてよくなるということだと思う．
