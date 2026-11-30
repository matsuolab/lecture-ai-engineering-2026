# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：[tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：[tool call]   glossary_search_glossary({'query': 'MCP'})
- STEP 4 の [tool call]：[tool call]   aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要', 'topics': ['general']})
- 気づき・疑問：設定ファイル app/mcp_servers.json に数行書き足すだけで、fetch や AWS のサーバーが使えるようになった。自分でコードを書かなくても、ほかの人が作ったツールを足せるのは便利だと感じた。
  一方で、途中でつまずいた。名前が似ている app/mcp_server.py（サーバー本体）に JSON を貼り付けてしまい、「MCP サーバーに接続できませんでした: Connection closed」と出た。エラーメッセージは設定ファイルの確認をすすめていたが、実際の原因はサーバー側のファイルだった。サーバーを直接起動したり、どの行まで表示されたかを見たりして、どこで止まっているかを切り分ける必要があると分かった。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：app/mcp_server.py に get_lecture_summary を公開する1行を追加した。
- 結果：--list-tools で glossary_get_lecture_summary が増えた。「第2回では何を学びますか？」で以下が表示された。[tool call]   glossary_get_lecture_summary({'lecture': 2})
- 気づき・疑問：サーバー側に1行足すだけで、エージェントを変えずにツールが増える動きを見ることができました。エージェントは起動のたびにツール一覧を問い合わせるので、1か所の修正で完了したのはとても便利で楽だと感じた。メンテナンス性にも優れていると思う。pytest はすべて通った
