# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
  - 従来方式：search_materials
  - MCP方式：glossary_search_glossary

- STEP 2 の [tool call]：
  - [tool call]   glossary_search_glossary({'query': '3レベル'})

- STEP 3 の [tool call]：
  - [tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})

- STEP 4 の [tool call]：
  - [tool call]   aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要', 'topics': ['general']})
  - [tool call]   aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Using versioning in S3 buckets'})

- 気づき・疑問：
  - MCPを利用することで、エージェント本体のコードを変更することなく、設定ファイルへの追記だけで利用可能なツールを1個から7個に増やすことができた。
  - 自作サーバー、公開されているサーバーをローカルで起動する方式、外部で稼働するサーバーにURLで接続する方式の違いを理解できた。
  - STEP 4では、モデルが最初の検索結果を受けて検索語を変更し、再度ツールを呼び出していた。取得した情報に応じて次の行動を決定するエージェントの仕組みを確認できた。
  - 入力トークン数はSTEP 2で715、STEP 3で2,230、STEP 4で11,309となった。ツールの定義や取得情報、モデルの応答回数が増えることで、トークン消費量も増加する可能性があると考えた。利用可能なツールがさらに増えた場合、ツール選択の精度やコストにどのような影響があるのか疑問に感じた。


## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

## 宿題

- 取り組んだレベル：基礎
- やったこと：
  - `app/mcp_server.py` に `server.tool()(tools.get_lecture_summary)` を追加し、既存の講義要約取得関数をMCPツールとして公開した。
  - ツール一覧を確認し、第2回の講義内容について質問した。
  - pytestによる動作確認と、失敗したテストの原因の切り分けを行った。

- 結果：
  - エージェントから利用可能なツールが7個から8個に増加した。
  - 新たに追加したツールが正常に呼び出され、第2回の講義内容を取得できた。
  - [tool call]   glossary_get_lecture_summary({'lecture': 2})
  - 入力6,046 tokens、出力353 tokens、モデル応答2回であった。
  - pytestの結果は28件成功、1件失敗であった。失敗したRAG関連のテストについて、git worktreeを利用して変更前のコードでも検証したところ、同じエラーが再現された。

- 気づき・疑問：
  - MCPサーバー側に既存の関数を1行追加するだけで、エージェント本体や接続設定を変更せずに新しいツールを利用できることを確認した。
  - 関数のdocstringや型ヒントからツールの説明や引数の定義が生成され、モデルが自然言語の質問に応じて適切なツールと引数を選択する仕組みを理解できた。
  - テストが失敗した際に、git worktreeを利用して変更前後のコードを比較することで、自身の変更に起因する不具合かどうかを切り分けられることを学んだ。
