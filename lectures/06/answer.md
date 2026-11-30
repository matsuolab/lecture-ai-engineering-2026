# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
- STEP 2 の [tool call]：
- STEP 3 の [tool call]：
- STEP 4 の [tool call]：
- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：app/mcp_server.py の # TODO(宿題・基礎) の行の下に、server.tool()(tools.get_lecture_summary) を追記した。app/mcp_agent.py と app/mcp_servers.json は変更していない。
- 結果：uv run python -m app.mcp_agent --list-tools で、「モデルに見えているツール: 2 個」と表示され、glossary_search_glossary に加えて glossary_get_lecture_summary（引数は lecture：整数）が一覧に増えていることを確認した。uv run python -m app.mcp_agent --trace "第2回では何を学びますか？" では、[tool call] glossary_get_lecture_summary({'lecture': 2}) と表示され、書き足したツールが呼ばれた。ツールの返り値は「# 第2回 ファインチューニングとLoRA」から始まる要約で、回答はこの内容に基づき「ファインチューニングとLoRA」をテーマとして示された。使用量は入力 1,274 tokens、出力 171 tokens、モデル応答 2 回だった。uv run pytest -q では、21 passed in 4.73s となり、テストがすべて通った。
- 気づき・疑問：- 気づき・疑問：エージェント側を変えず、サーバー側に1行足しただけで、モデルが新しいツールを選んで呼んだ。ツール名はサーバー名 glossary と関数名をつないだ形だった。講義内で説明された、エージェントが起動のたびにサーバーへツールの一覧を問い合わせという事実に適合した結果であったと考える。