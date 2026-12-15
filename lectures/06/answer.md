# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：[glossary_search_glossary]
- STEP 2 の [tool call]： glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]： fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]： aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 バージョニング 概要'})
- 気づき・疑問： step2では入力トークン数が715、step3では2,230、step4では11153となり、レベルが上がるごとに入力トークンが増えたのはなぜか。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：app/mcp_server.pyのTODOの行の下に「server.tool()(tools.get_lecture_summary)」を書き加え、uv run python -m app.mcp_agent --list-tools（コマンド1）とuv run python -m app.mcp_agent --trace "第2回では何を学びますか？"（コマンド2）、uv run pytest -q（コマンド3）
- 結果：コマンド1を実行したら、「モデルに見えているツール: 7 個」から「モデルに見えているツール: 8 個」へと増え、「glossary_get_lecture_summary」という新しいツールも見えた。
		コマンド2を実行したら、「第2回では、**「ファインチューニングとLoRA」**について学びます」で始まる正しい答えが返され、モデルの応答回数は書き足す前と同じだった。
		コマンド3を実行したら、「21 passed in 6.13s」が返され、テストがすべて通ったことを確認した。
- 気づき・疑問：app/tools.pyに「get_lecture_summary」という関数があるので、app/mcp_server.pyのTODOの行の下に「server.tool()(tools.get_lecture_summary)」を書き足しモデルに呼ばれることができるようにすることが可能だが、自分でtool関数を書く場合は、どんなところ（書式とか、必ず入れなければならない内容とか）に注意しておけばスムーズに呼ばれることができる関数になるかについて気になった。