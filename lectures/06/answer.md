# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要', 'topics': ['general']})
- 気づき・疑問：ツールを追加することにより、agentは指示に対して適切なツールを使うことができることが分かった。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：サーバー側のファイルにツールを足すことにより、エージェント側の設定とコードを変えなくても、追加されたツールが呼ばれることを確認した。
- 結果：app/mcp_server.pyにtools.get_lecture_summaryを追加することにより、指定した回の要点を問う入力に対し、agentが追加したツールを利用して回答することが確認できた。
- 気づき・疑問：サーバー側にツールを追加することで、エージェントそのものを修正しなくても簡単に使えるツールを増やすことができることが理解できた。
