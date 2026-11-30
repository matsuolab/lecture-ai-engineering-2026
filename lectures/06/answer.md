# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
- STEP 2 の [tool call]：
- STEP 3 の [tool call]：
- STEP 4 の [tool call]：
- 気づき・疑問：

## 宿題

- 取り組んだレベル：基礎
- やったこと：ツールの追加。実行の確認。
- 結果：
glossary_get_lecture_summary
[tool call]   glossary_get_lecture_summary({'lecture': 2})

- 気づき・疑問：
MCPサーバ側の変更のみで、エージェントができることが変わった。
uv run pytest -q では1件FAILEDとなったがCoplilotに確認したところ、test_build_rag_index.pyでRAG_TOP_Kが1に設定されていたことのようだが、十分に理解できなかった。
