# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_serach_glossary
- STEP 2 の [tool call]：glossary_search_glossary
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要', 'topics': ['general']}
- 気づき・疑問：MCPを増やすことで、できることが増える反面、トークンの入力数や、使用するツールの量が増えることがわかった。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル: 発展
- やったこと：CodexのMCPの設定方法を調べた。
- 結果：CodexのMCPの設定を書く場所では、それぞれ用途別に書き方が異なっていた。まず、ユーザー共通（ユーザが開く全てのもの）では、~/.codex/config.toml　（〜は自分のフォルダの名前）を書くことで、自分が開く別のプロジェクトでも、MCPを利用することができる。プロジェクト専用の場合は、my-app/.codex/config.tomlで、my-appを信用済みにした時にMCPが有効になる。ただし、別のプロジェクトに対応はできなくて、信用済みにした物のみである。CLIに関してはterminalで、codex mcp listと入力すれば登録済みのMCPサーバと繋げることができる。
コマンドで起動するやり方は、mcp_servers.サーバー名の下に commandで実行コマンド、argsで引数を指定する
URLで接続する書き方は、mcp_servers.サーバー名の下に、url でMCPのエンドポイントを指定する
有効になる範囲に関しては、上記で書いたように、ユーザー共通、プロジェクト専用、CLIと、用途別にMCPが有効になる範囲を決めることができる。
（2026/11/29, url: https://learn.chatgpt.com/docs/extend/mcp?surface=cli）

- 気づき・疑問：
設定の仕方は、mcp_servers.jsonのfetchや、awsのMCPの接続方法と同じだった。フォルダの名前を指定し、command＋argsまたはurlを指定してあげる方法。しかし、codexでは、用途別にあるプロジェクト専用か、それとも全てのプロジェクトに適応させるかを選び、それに応じて書き方が変わった。
大きな違いとしては、codexでは、サーバーごとにmcp.servers.サーバー名を書かなければならない点だ。mcp_servers.josonでは、mcpServers": {}の中にサーバーを並べているが、codexでは一つ一つ書かなければならない。
演習で取り扱ったjsonのように、一括りでまとめる方法と、codexのように一つずつサーバー名で区切るのはなんの意味があるのだろうかと思った。
