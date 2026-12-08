# 第6回 解答

## 演習
- STEP 1 のツールの名前：glossary_search_glossary、fetch_fetch
- STEP 2 の [tool call]：[tool call]   glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：
  - [tool call]   aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 説明'})
  - [tool call]   aws_aws___read_documentation({'requests': [{'url': 'https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html'}]})
- 気づき・疑問：
  - 質問の内容に合わせて、AI が自分で使うツールを選んでいたのが面白かった（用語の質問では用語集、URL があるときは fetch、AWS の質問では AWS 検索）。
  - ウェブページやドキュメントを読むと、入力トークン数がかなり増えていた（STEP 2 は 715、STEP 4 は 12,508）。

## 宿題
- 取り組んだレベル：基礎 
- やったこと：
  - app/mcp_server.py に `server.tool()(tools.get_lecture_summary)` を追加した（mcp_servers.json とエージェント側は変更していない）
  - `uv run python -m app.mcp_agent --list-tools` でツール一覧を確認した
  - `uv run python -m app.mcp_agent --trace "第3回の要点を教えて"` で、ツールが呼ばれるか確認した
- 結果：
  - ツール一覧に [glossary_get_lecture_summary] が追加された（glossary サーバーのツールが1個から2個に増えた。全体では aws も含めて8個）
  - 説明文は「指定した回（1始まりの整数）の講義の要点を返す」、引数は lecture（整数）だった
  - 質問すると、次のようにツールが呼ばれ、第3回の要点（モデル＋ループ＋ツール、Pydantic AI など）が返ってきた
    [tool call]   glossary_get_lecture_summary({'lecture': 3})
- 気づき・疑問：
  - サーバー側に1行足すだけで、json もエージェント側も変えずに、新しいツールが使えるようになった
  - 「第3回」という文章から、AI が引数 lecture に整数の 3 を入れていた。ツールの説明文と型ヒントが、引数の決め方の手がかりになっていると思った
