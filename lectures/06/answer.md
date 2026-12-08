# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
glossary_search_glossary

- STEP 2 の [tool call]：
[tool call]   glossary_search_glossary({'query': '3レベル'})


- STEP 3 の [tool call]：
[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})

- STEP 4 の [tool call]：
[tool call]   aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要', 'topics': ['general']})
[tool call]   aws_aws___search_documentation({'search_phrase': 'Using versioning in S3 buckets overview', 'topics': ['general']})

- 気づき・疑問：
わりとスムーズにMCPへの接続とデータfetchができて感動した。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装
- やったこと：[tool return] glossary_make_quiz -> エラー: 第99回は存在しません。1から13までの回数を指定してください。
- 結果：retuenを受けたモデルがフォローメッセージを追加する事が確認できました（要約：第1回〜第13回の中から、どの回のクイズをご希望でしょうか？）
- 気づき・疑問：今までの講義内容が繋がったようでモデルとハーネス（今回は接続）の理解が深まりました
