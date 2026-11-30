# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 バージョニング 概要'})、aws_aws___search_documentation({'search_phrase': 'Using versioning in S3 buckets', 'topics': ['general']})
- 気づき・疑問：設定ファイルに数行足すだけでツールが1→2→7個に増え、エージェントのコードは変えずに外部の機能を使えた。STEP 4 ではモデルが検索を2回呼び、送る検索語はモデルが決めていた。外部のサーバーには質問の内容がそのまま送られるので、足す前に提供元を確かめる必要があると感じた。疑問：ツールが増えるほど毎回の入力に一覧が載るが、何個くらいから選び間違いや費用が問題になるのか。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：`app/mcp_server.py` の TODO の下に `server.tool()(tools.get_lecture_summary)` を1行書き足した。`git status` で変更が `app/mcp_server.py` だけであることを確認し、エージェント側（`app/mcp_servers.json`・`app/mcp_agent.py`）は変えていない。
- 結果：`--list-tools` で `glossary_get_lecture_summary` が増えた（用語集サーバーのツールが1個→2個、fetch・aws を含めた全体は7個→8個）。説明文は docstring の「指定した回（1始まりの整数）の講義の要点を返す。」、引数は `{"lecture": {"type": "integer"}}` として渡っていた。`--trace "第2回では何を学びますか？"` では `[tool call] glossary_get_lecture_summary({'lecture': 2})` が呼ばれ、「第2回 ファインチューニングとLoRA」の要点をもとに答えた（モデル gemini-3.5-flash-lite、入力 5,942 / 出力 265 tokens、モデル応答 2 回）。`uv run pytest -q` は 25 passed。
- 気づき・疑問：サーバー側に1行足すだけで、エージェント側を変えずにツールが増え、関数のdocstringと型ヒントがそのまま説明と引数になった。モデルは「第2回」を lecture=2 に直して呼んでいたので、説明文の書き方で呼び出しの正しさが変わると感じた。疑問：範囲外の値（例 lecture=99）が来たとき、どんなエラーを返せばモデルが自分で直せるか。
