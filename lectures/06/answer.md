# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary（比較用の第5回までのエージェントは search_materials）
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 versioning overview'})
- 気づき・疑問：設定ファイルに数行足すだけで、ツールが1個→2個→7個（aws から5個）と増えた。エージェントのコードは変えていない。入力トークンは STEP 2 が715、STEP 3 が2,230、STEP 4 が6,353と増えた。取得したページや検索結果の分に加え、ツールの説明文も毎回モデルに渡るためだと思われる。fetch はページ取得の前に robots.txt を確認していて、`/` から `/docs/.../intro.md` へのリダイレクトにも従っていた。aws のツール名は `aws_aws___search_documentation` で、サーバー側の名前 `aws___search_documentation` に設定ファイルのキー `aws_` が付いていた。ツールを増やしすぎると、説明文によるトークン増や、モデルのツール選択の誤りがどの程度起きるのかが疑問

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：`app/mcp_server.py` の TODO の下に `server.tool()(tools.get_lecture_summary)` を1行書き足した。`git status` で、変更が `app/mcp_server.py` だけであることを確認した（`app/mcp_servers.json` と `app/mcp_agent.py` は変えていない）
- 結果：
  - `--list-tools` に `glossary_get_lecture_summary` が増えた（説明文「指定した回（1始まりの整数）の講義の要点を返す。」、引数 `{"lecture": {"title": "Lecture", "type": "integer"}}`）
  - 「第2回では何を学びますか？」の [tool call]：`glossary_get_lecture_summary({'lecture': 2})`。回答は「ファインチューニングとLoRA」がテーマで、事前学習とファインチューニング、SFT、PEFT と LoRA、QLoRA、Colab での演習を挙げた。入力 5,942 tokens／出力 262 tokens／モデル応答 2 回
  - `uv run pytest -q`：21 passed
- 気づき・疑問：エージェント側を変えなくても、起動時にサーバーへツール一覧を問い合わせるので、サーバー側の1行だけで新しいツールが使えた。関数の docstring と型ヒント（`lecture: int`）がそのまま説明文と引数の型になり、モデルは「第2回」を整数 2 に変換して渡していた。用語集の `search_glossary` ではなく `get_lecture_summary` が選ばれたのは、説明文の「第3回では何を学ぶ？のように…聞かれたときに使う」という一文が効いたからだと思われる。入力トークンが約5,900と大きいのは、要点の本文に加えて、STEP 4 で足した aws の5個のツールの説明文も毎回渡しているためだと思われる。使わないサーバーを設定から外すと、どのくらい減るのかを確かめたい
