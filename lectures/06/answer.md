# 第6回 解答

## 演習

- STEP 1 のツールの名前：glossary_search_glossary

- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})

- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})

- STEP 4 の [tool call]：

aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 バージョニング 概要'})

aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Using versioning S3 developer guide'})

- 気づき・疑問：

従来のエージェントではPython関数を直接ツールとして登録していたが、MCPではサーバーを介してツールを利用できることを確認した。

app/mcp_servers.jsonに設定を追加することで、既存のエージェントを大きく変更せずに、fetchやAWS Knowledgeなどの外部ツールを利用できた。

STEP 4では、AWS Knowledge MCPサーバーへの接続により5個のAWS関連ツールが追加され、モデルがドキュメント検索を2回行って回答を生成した。

## 宿題

- 取り組んだレベル：基礎

- やったこと：

app/mcp_server.py に server.tool()(tools.get_lecture_summary) を追加し、既存の get_lecture_summary 関数をMCPツールとして公開した。

app/mcp_agent.py や app/mcp_servers.json は変更せず、ツールの一覧表示と質問による動作確認を行った。

uv run pytest -q を実行し、テスト結果を確認した。

- 結果：

利用可能なMCPツールが7個から8個に増加し、新たに glossary_get_lecture_summary が表示された。

「第2回では何を学びますか？」という質問に対して、glossary_get_lecture_summary({'lecture': 2}) が呼び出された。

[tool return] では、第2回「ファインチューニングとLoRA」の講義内容が返され、モデルはその情報を用いて回答を生成した。

テストはすべて成功した（21 passed in 4.63s）。

- 気づき・疑問：

MCPサーバー側でツールを公開すると、エージェント側のコードや設定ファイルを変更しなくても、新しいツールが自動的に認識されることを確認できた。

MCPによってツールの実装とエージェントの処理を分離できるため、複数のエージェントで共通のツールを利用したり、ツールを追加・更新したりする際の管理が容易になると考えられる。
