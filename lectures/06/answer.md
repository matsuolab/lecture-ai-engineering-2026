# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：
- STEP 4 の [tool call]：
- 気づき・疑問：MCPサーバーのツール名が「サーバー名_ツール名」になることで、複数のサーバーやツールを区別できると分かった。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：`app/mcp_server.py` に `server.tool()(tools.get_lecture_summary)` を追記し、`--list-tools`、`--trace "第2回では何を学びますか？"`、`pytest`（MCPテスト）で動作確認を行った。
- 結果：一覧に `glossary_get_lecture_summary` が追加され、質問時に `glossary_get_lecture_summary({'lecture': 2})` が呼ばれて第2回の要約が返ってきた。
- 気づき・疑問：エージェント側を変えずにサーバー側の公開設定を1行足すだけで、起動時に新しいツールが認識されて使えるようになった。