# 第6回 解答

## 演習

- `--list-tools` で見えたツール名と、第3回（`--mcp` なし）との違い：
- `--mcp --trace` で見えたツール呼び出し（ツール名と引数）と、`requests` の回数：
- MCP サーバーに公開したツールと、その説明文：
- fetch サーバーを足したときのツール呼び出し（ツール名と引数）：

## 宿題

- 取り組んだレベル：基礎
- やったこと：ツールの追加。実行の確認。
- 結果：
glossary_get_lecture_summary
[tool call]   glossary_get_lecture_summary({'lecture': 2})

- 気づき・疑問：
MCPサーバ側の変更のみで、エージェントができることが変わった。
uv run pytest -q では1件FAILEDとなったがCoplilotに確認したところ、test_build_rag_index.pyでRAG_TOP_Kが1に設定されていたことのようだが、十分に理解できなかった。
