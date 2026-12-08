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
- やったこと：「app/mcp_server.py」に「server.tool()(tools.get_lecture_summary)」を追加して保存し、エージェント側や設定ファイルは変更せずにツール一覧・実行・テストを確認した。
- 結果：「uv run python -m app.agent --mcp --list-tools」で「glossary_get_lecture_summary」が追加表示され、「--trace」付きで「第2回では何を学びますか？」と質問すると「glossary_get_lecture_summary({'lecture': 2})」が呼ばれて第2回の要点を回答できた。
- 気づき・疑問：エージェント側のコードを変えなくても、MCPサーバー側で公開するツールを追加するだけで、起動時にツール一覧へ反映され質問内容に応じて自動的に使われる仕組みになることがわかった。
