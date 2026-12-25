# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
- STEP 2 の [tool call]：
- STEP 3 の [tool call]：
- STEP 4 の [tool call]：
- 気づき・疑問：Codespacesの無料利用枠上限に達しているため、実施できなかった。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->
- 取り組んだレベル：基礎 
- やったこと：app/mcp_server.py の変更内容を作成した。app/mcp_server.py を編集し、既存の search_glossary に加えて get_lecture_summary をMCPサーバーに登録する。
　server.tool()(tools.search_glossary)
　server.tool()(tools.get_lecture_summary)
　これにより、MCPクライアントから用語検索だけでなく、各講義の要約も取得できるようになる。
  ただし、Codespacesの無料利用枠上限に達しているため、現時点では実行テスト、ツール一覧の確認、pytestによるテストは未実施である。今後、利用可能な環境で確認する。
- 結果：Codespacesを利用せずに、手動で変更する方法を学んだ。
- 気づき・疑問：MCPを利用することで、既存のPython関数を共通のインターフェースを通じてAIエージェントに提供できることを学んだ。ツールの提供側と利用側を分離することで、異なるAIクライアント間で機能を再利用しやすくなる。
