# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：search_materials   glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要'})
- 気づき・疑問：意外と簡単にサーバへの接続が行えることが分かった。AWSサーバへの接続でモデルの応答回数が増えたのが疑問だった

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：ツールを追加した
"fetch": {
    "command": "uvx",
    "args": ["mcp-server-fetch==2026.11.11", "--no-readability-js"]
    },
    "aws": {"url": "https://knowledge-mcp.global.api.aws"}
削除    
- 結果： uv run python -m app.mcp_agent --list-tools
[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
モデルに見えているツール: 1 個

[glossary_search_glossary]
  講座の用語集から用語を検索し、定義と、どの回で扱うかを返す。
  
  AIエンジニアリングの用語や、この講座（AIE2026）に固有の言葉について
  答える前に使うこと。query には調べたい用語を1つだけ入れる（例: "LoRA"）。
  引数: {"query": {"title": "Query", "type": "string"}}
@haya-upa ➜ /workspaces/lecture-ai-engineering-2026 (lec06) $ uv run python -m app.mcp_agent --list-tools
uv run python -m app.mcp_agent --trace \
"第2回では何を学びますか？ "
uv run pytest -q
[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
モデルに見えているツール: 2 個

[glossary_search_glossary]
  講座の用語集から用語を検索し、定義と、どの回で扱うかを返す。
  
  AIエンジニアリングの用語や、この講座（AIE2026）に固有の言葉について
  答える前に使うこと。query には調べたい用語を1つだけ入れる（例: "LoRA"）。
  引数: {"query": {"title": "Query", "type": "string"}}

[glossary_get_lecture_summary]
  指定した回（1始まりの整数）の講義の要点を返す。
  
  「第3回では何を学ぶ？」のように、回の内容や関係を聞かれたときに使う。
  引数: {"lecture": {"title": "Lecture", "type": "integer"}}
[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
[model] gemini-3.5-flash-lite
[tools] MCP サーバー（app/mcp_servers.json）
第2回では、「ファインチューニングとLoRA」をテーマに以下の内容を学びます。

- **事前学習とファインチューニングの違い**：ファインチューニングが向く場面・向かない場面の理解。
- **SFT（教師あり微調整）**：入力と望ましい出力のペアによる学習とデータの重要性。
- **PEFTとLoRAの考え方**：全パラメータを更新せず、小さな低ランク行列だけを学習してリソースを抑える仕組み。
- **QLoRAとの関係**：4bit量子化とLoRAを組み合わせた手法の概要。
- **Google Colabでの演習**：小さなモデル（Qwen3.5-0.8Bなど）を用いた架空FAQデータでのLoRA学習の体験と、過学習やハルシネーションへの注意点。

関係する回：第2回

--- trace ---
[tool call]   glossary_get_lecture_summary({'lecture': 2})
[tool return] glossary_get_lecture_summary -> # 第2回 ファインチューニングとLoRA

## この回のねらい

- 事前学習とファインチューニングの違い、ファインチューニングが向く場面と向かない場面を理解する
- LoRAの考え方を理解し、Google Colab上で小さなモデルを…
[usage] 入力 1,276 tokens / 出力 213 tokens / モデル応答 2 回
.....................                                          
- 気づき・疑問：モデルから見えているツールが増えたことが分かった。サーバ側を変更することで、ほかのエージェントからは参照するだけで、機能変更ができることを実感できた
