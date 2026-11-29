# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 versioning overview'})
- 気づき・疑問：各質問の回答を確認し、それぞれ特徴が異なるということがわかったため、何を使用するかは目的によって変える必要があると気づいた。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：get_lecture_summaryを公開する
- 結果：tool callでglossary_get_lecture_summary({'lecture': 2})が呼び出された
- 気づき・疑問：公開方法は簡単であるとわかったが、むやみに追加して公開した場合ツールの精度は下がりそうだなと感じた
