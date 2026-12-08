# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
1つ目 [search_materials]
2つ目 [glossary_search_glossary]

- STEP 2 の [tool call]：
[tool call]   glossary_search_glossary({'query': '3レベル'})

- STEP 3 の [tool call]：
[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})

- STEP 4 の [tool call]：
[tool call]   aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 versioning overview'})

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装
- やったこと：make_quiz関数をToolに加えてAgentが参照できるようにmcp_server.pyに追加した。
　tool(make_quiz)側でlecture回数が10回を超える場合は"存在しない講義回です"というコメントをAgentに返すようにした。
- 結果：
　Agentがtoolの回答をもとに存在しない旨のメッセージを返答してくれた。

"第999回は存在しないため、クイズを作成することができません。
講座の回数（例: 第1回〜第10回など）を指定していただければ、対応する回の確認問題を作成いたします。どのような回について知りたいか、再度教えていただけますでしょうか？"

- 気づき・疑問：
toolの呼び出しへの型と、その返答をもとにAgent側で回答をする方式が非常にクリアに理解できた。
並列でtoolをから相反する情報が出てきた場合どのようになるのか気になる。