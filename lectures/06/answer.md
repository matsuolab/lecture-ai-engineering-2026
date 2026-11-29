# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 バージョニング 概要'})
aws_aws___search_documentation({'search_phrase': '"Versioning" "Amazon S3" what is', 'topics': ['general']})
- 気づき・疑問：STEP４の検索が２回行われているが、一回目の検索では欲しい情報が手に入らなかったから、２回目を検索している。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装
- やったこと：
①make_quiz を、app/mcp_server.py で公開。
tools.pyに、引数が範囲外のときに分かりやすいメッセージを返すようにコードを足した。（"第{lecture}回の用語は見つかりません。用語がある回: {lectures}"）
mcp_agent.pyにクイズの時はmake_quizを使う指示を加えた。（クイズを求められたら、必ず glossary_make_quiz を使う。）
"第99回のクイズを作って"と質問した。
②return f"第{lecture}回の用語は見つかりません。用語がある回: {lectures}"
→raise ValueError(f"第{lecture}回の用語は見つかりません。用語がある回: {lectures}")
上のように変更した。
- 結果：
①[tool return] glossary_make_quiz -> 第99回の用語は見つかりません。用語がある回: 第1回、第2回、第3回、第4回、第6回…
このメッセージをモデルが受けて、モデルは用語がある回を案内し、どの回が希望か聞いてきた。[tool error] にはならなかった。
②[tool error]  glossary_make_quiz -> Error executing tool make_quiz
return の場合は、ツールが返した「用語がある回」の一覧が [tool return] としてモデルに渡り、モデルは具体的に案内した。raise の場合は [tool error] となり、Error executing tool make_quiz と表示された。モデルの案内も、”講座の開講範囲内の回（例えば第1回〜第N回など）”のように、曖昧になった。
- 気づき・疑問：raiseだと、N回といった曖昧な表現が出たので、範囲外の質問でも、returnだと分かりやすいメッセージを返せるので、より適切だと思った。