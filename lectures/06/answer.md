# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：search_materials、glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要'})　aws_aws___search_documentation({'search_phrase': 'What is S3 Versioning Amazon S3 Developer Guide'})
- 気づき・疑問：STEP 3 と STEP 4 では、設定ファイルに数行足すだけで、外部に接続できてしまうので、要確認が必要だと感じた。設定が簡単にできる分、セキュリティや気を付けるポイントが多いと感じた。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：
app/mcp_server.py の TODO の下に server.tool()(tools.get_lecture_summary) を1行追加しました。
git status で、変更が app/mcp_server.py だけであることを確認しました。
--list-tools で、公開ツールの一覧を確認しました。
「第2回では何を学びますか？」を --trace 付きで実行し、ツールが呼ばれるか確認しました。
uv run pytest -q を実行しました。

- 結果：
git status：変更は app/mcp_server.py のみで、エージェント側の mcp_servers.json と mcp_agent.py は無変更でした。
ツール一覧：2個になり、glossary_search_glossary に加えて glossary_get_lecture_summary（引数 lecture: integer）が増えました。
トレース：モデルが glossary_get_lecture_summary({'lecture': 2}) を自動で呼びました。回答は「第2回 ファインチューニングとLoRA」の要点（事前学習とFTの違い、SFT、PEFT/LoRA、過学習、Colab演習）で、ツールの返却内容と一致しています。トークンは入力1,274／出力244、モデル応答は2回でした。
pytest：22 passed（4.44秒）でした。

- 気づき・疑問：エージェントは起動のたびにサーバーへツール一覧を問い合わせる。そのため、サーバー側に1行足すだけで機能を増やせます。MCPの「接続先とツール定義の分離」のよさを体感しました。
