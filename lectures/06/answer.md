# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary（比較用の第5回までのエージェントは search_materials）
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 versioning overview'})
- 気づき・疑問：設定ファイルに数行足すだけで、ツールが1個→2個→7個（aws から5個）と増えた。エージェントのコードは変えていない。入力トークンは STEP 2 が715、STEP 3 が2,230、STEP 4 が6,353と増えた。取得したページや検索結果の分に加え、ツールの説明文も毎回モデルに渡るためだと思われる。fetch はページ取得の前に robots.txt を確認していて、`/` から `/docs/.../intro.md` へのリダイレクトにも従っていた。aws のツール名は `aws_aws___search_documentation` で、サーバー側の名前 `aws___search_documentation` に設定ファイルのキー `aws_` が付いていた。ツールを増やしすぎると、説明文によるトークン増や、モデルのツール選択の誤りがどの程度起きるのかが疑問

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎 / 実装 / 発展
- やったこと：
- 結果：
- 気づき・疑問：
