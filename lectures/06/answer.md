# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：`app.agent` は `search_materials`、MCP 経由では `glossary_search_glossary`（ほかに `glossary_get_lecture_summary`、`glossary_make_quiz`、fetch と AWS のツール）。
- STEP 2 の [tool call]：`[tool call]   glossary_search_glossary({'query': '3レベル'})`
- STEP 3 の [tool call]：`[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})`。続けて `glossary_search_glossary({'query': 'MCP'})` も呼ばれた。
- STEP 4 の [tool call]：`[tool call]   aws_aws___search_documentation({'search_phrase': 'Amazon S3 versioning overview'})`
- 気づき・疑問：STEP 3 では `fetch_fetch` でページを取得したあと、用語確認のため `glossary_search_glossary` も呼ばれた。STEP 4 では URL 接続の AWS サーバーのツールが呼ばれた。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装・発展
- やったこと：`app/mcp_server.py` に `make_quiz` ツールを追加し、指定回の用語から問題と答えを返すようにした。用語がない回では利用できる回を示すメッセージを返すようにした。2026-11-30 に Codex の公式 MCP 設定ドキュメントを調べ、演習の設定と比べた（https://developers.openai.com/codex/extend/mcp）。
- 結果：`--list-tools` に `glossary_make_quiz` が表示された。「第99回のクイズを作って」のトレースで、範囲外のメッセージが `[tool return]` に表示され、モデルは第99回が存在しないことを回答した。`uv run pytest -q` は21件すべて成功した。Codex は既定で `~/.codex/config.toml` に MCP 設定を保存し、信頼済みプロジェクトでは `.codex/config.toml` にも設定できる。ローカル起動（STDIO）とリモート接続（Streamable HTTP）に対応し、ChatGPT デスクトップアプリ・Codex CLI・IDE 拡張で設定を共有する。演習の `app/mcp_servers.json` も `command` または `url` で接続先を指定するが、設定ファイルの形式と置き場所、クライアント間の共有方法が異なる。
- 気づき・疑問：手続きを決めておくと、必要な処理やデータだけをやり取りでき、利用者や処理が増えたときにも再利用しやすい。トークン節約は、その結果として期待できるが、比較して確かめる必要がある。
