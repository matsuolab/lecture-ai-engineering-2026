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
- やったこと：MCP サーバー（app/mcp_server.py）に `get_lecture_summary` ツールを公開する行を追加した（`server.tool()(tools.get_lecture_summary)`）
- 結果：ツール一覧に `glossary_get_lecture_summary` が表示され、エージェントが「What do we learn in Lecture 2?」という質問に対してツールを呼び出して講義の要点を返すことに成功した。全テストも通過（21 passed）
- 気づき・疑問：docstring と型ヒントだけで、MCP がツールの説明文と引数スキーマを自動抽出してくれるので、サーバー側での定義が最小限で済む。エージェント側のコード変更なしで新しいツールが利用できるようになる仕組みが効果的
