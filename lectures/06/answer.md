# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要', 'topics': ['general']})<br>aws_aws___search_documentation({'search_phrase': 'What is S3 Versioning', 'topics': ['general']})
- 気づき・疑問：STEP4でAWSのMCPサーバーを使用した際、日本語での入力に対してaws__search documentationのツールが日本語での検索と英語での検索の２回の呼び出しが行われていた。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：発展
- やったこと：VS CodeにおけるMCPサーバーの設定方法を調べた。<br>【調べた日付】2026年11月29日<br>【参照した公式ドキュメントのURL】https://code.visualstudio.com/docs/agent-customization/mcp-servers#_use-your-servers-tools<br>https://code.visualstudio.com/docs/agents/reference/mcp-configuration
- 結果：【設定を書く場所・有効になる範囲】①全てのプロジェクトを対象とする場合→"COPILOT_HOME"の直下にある"mcp-config.json" ②特定のプロジェクト（workspace）のみを対象とする場合→対象とするworkspaceの"Workspace-root.mcp.json"<br>【コマンドで起動する書き方】演習の場合と同様、"command"に設定するサーバーを実行するコマンドを記載し、"args"にオプションなどの引数を記載する。<br>【URLで接続する書き方】演習の場合と同様、"url"にサーバーのURLを記載する。
- 気づき・疑問：VS Codeの公式ドキュメントによると、MCPサーバーの設定方法としては自分でファイルにコマンドやURLを追記する方法のほか、Copilot Connectorというサービスを使用する方法や、公開されたintegrationをインストール等する方法も案内されていた。
