# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要'})
aws_aws___search_documentation({'search_phrase': '"Versioning" "Amazon S3" what is', 'topics': ['general', 'reference_documentation']})
- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル： 実装
- やったこと：toolsのmake_quiz をmcp_server.py に追加した。範囲外の内容(存在しない回)のときは作れる回のアナウンスを返す。make_quiz も書き換えて用語集にないときは現在扱っている範囲を知らせるように変更。test_mcp_server.py に　glossary_make_quiz を追加
- 結果：第99回のクイズを作ってと聞くと現在扱っているのは、第６回までです。ご希望の回をお知らせくださいと帰ってくる。 glossary_make_quiz事態は第99回の用語用語集にありません。確認問題を作れる回:第1~6回と返している。
- 気づき・疑問：mcpサーバに server.toolを追加するだけでツール公開ができる。fetch やawsを追加しているが上から順番に質問を問い合わせしてヒットしたものを返すようになっているということか？
