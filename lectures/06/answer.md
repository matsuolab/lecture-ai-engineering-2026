# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：app.agent, app.mcp_agent
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：
   - aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 バージョニング 概要'})
   - aws_aws___search_documentation({'search_phrase': 'Using versioning in S3 buckets', 'topics': ['general']}) 
- 気づき・疑問：
   - 気づき：モデルから見ると、MCP経由のツールも通常のツールと同じように、名前・説明・引数を持つツールとして見えている。
   - 気づき：ツールの実装や追加はMCPサーバー側で行い、エージェント側はサーバーに接続するだけにできる。
   - 疑問：モデル側で、自作ツール、、フェッチのツール、MCPサーバのツールなどが複数登録されている場合、エージンとはどのようにそれらのToolを使い分けているのか？
## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：
  - app/mcp_server.py修正：(get_lecture_summaryをMCPサーバにTool公開)
- 結果：
  - Tool一覧に[glossary_get_lecture_summary]が追加された
  - [glossary_get_lecture_summary]がTool Callとして呼ばれ、用語集の回答ができた
- 気づき・疑問：
  - 気づき：サーバー側だけの変更でツールを追加できる
  - 質問：複数のMCPサーバーに同じ名前のツールがある場合、どのように区別するのか? 
