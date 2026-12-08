# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 versioning overview'})
- 気づき・疑問：
  - エージェントのコードは変えずに、設定ファイル（app/mcp_servers.json）に数行足すだけでツールが 1 個 → 2 個 → 7 個と増えた。ツールが増えても、モデルは説明文を手がかりに質問に合ったツールを選んでいた
  - 入力トークンが STEP 2 の 715 から、STEP 3 で 2,230、STEP 4 で 6,353 に増えた。ツールの説明文は毎回モデルに渡り、ツールの結果も入力になるので、ツールを足すほどコストが増える
  - fetch_fetch の説明文には「本来インターネットにアクセスできないが、このツールでアクセスできるようになった」という、モデルへの指示のような文があった。作者の書いた説明文がそのままモデルに渡るので、信頼できないサーバーを足すと、モデルの振る舞いを変えられるおそれがあると感じた
  - STEP 4 では、日本語の質問に対し、モデルが英語の検索語（'Amazon S3 versioning overview'）を自分で作っていた。外部サーバーには、この検索語が AWS に送られている
  - STEP 2 の回答の最後に「第1回」とだけ出た。ツールの結果の "lecture": 1 をそのまま書いたように見える。小さいモデルだと、ツールの結果の扱いが雑になることがあるのか疑問に思った

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：app/mcp_server.py の TODO の下に `server.tool()(tools.get_lecture_summary)` を 1 行書き足し、get_lecture_summary を MCP のツールとして公開した。エージェント側（app/mcp_servers.json、app/mcp_agent.py）は変えていない
- 結果：
  - `--list-tools` で、ツールが 7 個から 8 個になり、glossary_get_lecture_summary が増えた（引数: {"lecture": {"title": "Lecture", "type": "integer"}}）
  - 「第2回では何を学びますか？」と質問すると、`glossary_get_lecture_summary({'lecture': 2})` が呼ばれ、第2回（ファインチューニングとLoRA）の要点をもとに答えた
  - `uv run pytest -q` は 21 passed
- 気づき・疑問：
  - エージェントは起動するたびにサーバーへツールの一覧を問い合わせるので、サーバー側に 1 行足すだけで、エージェント側を変えずにツールが使えるようになった
  - 説明文は新しく書いておらず、関数の docstring と型ヒント（lecture: int）がそのまま説明文と引数になった。質問の「第2回」を、モデルが整数の 2 にして渡していた
  - docstring の「『第3回では何を学ぶ？』のように聞かれたときに使う」という例が、ツールを選ぶ手がかりになっていると思う。この例を消したら、同じ質問でもツールが選ばれなくなるのか試してみたい
