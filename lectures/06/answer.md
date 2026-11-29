# 第6回 解答

## 演習

- `--list-tools` で見えたツール名と、第3回（`--mcp` なし）との違い：
- `--mcp --trace` で見えたツール呼び出し（ツール名と引数）と、`requests` の回数：
- MCP サーバーに公開したツールと、その説明文：`glossary_search_glossary`、`glossary_make_quiz`
- fetch サーバーを足したときのツール呼び出し（ツール名と引数）：

## 宿題

- 取り組んだレベル：実装
- やったこと：`app/tools.py` に講義回（`lecture`）と問題数（`num_questions`）の入力範囲を検証する `make_quiz` を追加し、`app/mcp_server.py` の `server.tool()(tools.make_quiz)` で公開した。範囲外の場合は例外で落とさず案内メッセージを返すようにした。
- 結果：`uv run python -m app.agent --mcp --list-tools` で `glossary_make_quiz` を確認し、`uv run python -m app.agent --mcp --trace "第99回のクイズを作って"` で `glossary_make_quiz({"num_questions": 3, "lecture": 99})` 呼び出しと範囲外案内メッセージの返却、有効範囲（第1回〜第6回）を案内する回答を確認した（`requests=2`, `tool_calls=1`）。
- 気づき・疑問：範囲外エラーを分かりやすいテキストで返すと、モデルが有効範囲を把握してユーザーへ適切に再指定を促せる。`requests=2` はツール呼び出し判断と結果反映の回答生成で2往復するため。
