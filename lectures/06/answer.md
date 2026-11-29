# 第6回 演習・宿題

## 宿題

### 取り組んだレベル
基礎

### やったこと
app/mcp_server.py の TODO（宿題・基礎）の直下に、次のツール登録があることを確認した。

server.tool()(tools.get_lecture_summary)

エージェント側のコードや接続設定は変更せず、MCP経由でツールが利用できることを確認した。

### 結果
1. `uv run python -m app.agent --mcp --list-tools` を実行し、以下のツールを確認した。
   - glossary_search_glossary
   - glossary_get_lecture_summary
   - fetch_fetch

2. `uv run python -m app.agent --mcp --trace "第2回では何を学びますか？"` を実行した。
   - glossary_get_lecture_summary({'lecture': 2}) が呼び出された。
   - 第2回「ファインチューニングとLoRA」の講義要約が返された。

3. `uv run pytest -q` を実行した。
   - 11 passed in 2.44s
   - すべてのテストが成功した。

### 気づき・疑問
MCPサーバー側でツールを公開しておくと、エージェント側のコードを変更しなくても、起動時にツール一覧が取得され、質問に応じて適切なツールが呼び出されることを確認できた。
