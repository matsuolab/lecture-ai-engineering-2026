# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
- STEP 2 の [tool call]：
- STEP 3 の [tool call]：
- STEP 4 の [tool call]：
- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：新しいツールとして，get_lecture_summaryを公開した．
- 結果：uv run python -m app.mcp_agent --list-tools で新しいツールが見られるようになった．
app.mcp_agent を走らせると，tools には何も変化がないが，
get_lecture_summary を使えるようにしたら get_lecture_summary を 1 回だけ call して
回答を生成するようになった．
- 気づき・疑問：今回は用途の明らかなツールが少ない個数だけ提供されているが，
ツールの組み合わせ方が複数通りある場合，どのような生成になるのかが疑問である．
