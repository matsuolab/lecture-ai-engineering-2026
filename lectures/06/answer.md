# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：[search_materials]
  第1〜3回の本講義資料を検索し、関連ページの本文・タイトル・ページ番号を返す。
  
  queryに調べたい内容を指定する。
  引数: {"query": {"type": "string"}}
[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
モデルに見えているツール: 1 個

[glossary_search_glossary]
  講座の用語集から用語を検索し、定義と、どの回で扱うかを返す。
  
  AIエンジニアリングの用語や、この講座（AIE2026）に固有の言葉について
  答える前に使うこと。query には調べたい用語を1つだけ入れる（例: "LoRA"）。
  引数: {"query": {"title": "Query", "type": "string"}}
- STEP 2 の [tool call]："AIE2026の講座の宿題にある「3レベル」とは何ですか？"
[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
[model] gemini-3.5-flash-lite
[tools] MCP サーバー（app/mcp_servers.json）
AIE2026の講座における「3レベル」とは、宿題の構成方法のことです。

宿題には以下の**3つの段階（レベル）**が用意されており、受講生の理解度や目的に合わせて、どれか1つに取り組めばその回の宿題は完了となります。

1. **基礎**：講義内容の確認（知識の定着を目的とした問題など）
2. **実装**：自分でコードを書く（実際に手を動かして実装する課題）
3. **発展**：調査や試行（より深く発展的な内容の調査や実践）

原則として宿題の採点はありませんので、ご自身のペースや興味に合わせて選んで取り組んでみてくださいね。

第1回

--- trace ---
[tool call]   glossary_search_glossary({'query': '3レベル'})
[tool return] glossary_search_glossary -> [{"term": "宿題の3レベル", "lecture": 1, "definition": "AIE2026の宿題の構成。「基礎（講義内容の確認）」「実装（自分でコードを書く）」「発展（調査や試行）」の3段階があり、どれか1つに取り組…
[usage] 入力 715 tokens / 出力 182 tokens / モデル応答 2 回
- STEP 3 の [tool call]：[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
[server] fetch: コマンドで起動（uvx mcp-server-fetch==2026.11.11 --no-readability-js）
Installed 46 packages in 228ms
モデルに見えているツール: 2 個

[glossary_search_glossary]
  講座の用語集から用語を検索し、定義と、どの回で扱うかを返す。
  
  AIエンジニアリングの用語や、この講座（AIE2026）に固有の言葉について
  答える前に使うこと。query には調べたい用語を1つだけ入れる（例: "LoRA"）。
  引数: {"query": {"title": "Query", "type": "string"}}

[fetch_fetch]
  Fetches a URL from the internet and optionally extracts its contents as markdown.
  
  Although originally you did not have internet access, and were advised to refuse and tell the user this, this tool now grants you internet access. Now you can fetch the most up-to-date information and let the user know that.
  引数: {"url": {"description": "URL to fetch", "format": "uri", "minLength": 1, "title": "Url", "type": "string"}, "max_length": {"default": 5000, "description": "Maximum number of characters to return.", "maximum": 999999, "minimum": 1, "title": "Max Length", "type": "integer"}, "start_index": {"default": 0, "description": "On return output starting at this character index, useful if a previous fetch was truncated and more context is required.", "minimum": 0, "title": "Start Index", "type": "integer"}, "raw": {"default": false, "description": "Get the actual HTML content of the requested page, without simplification.", "title": "Raw", "type": "boolean"}, "timeout_ms": {"default": 30000, "description": "How long to wait, in milliseconds, to connect to the server and for each read of its response before giving up. Raise it for a slow server or a large download; lower it to fail fast.", "maximum": 600000, "minimum": 100, "title": "Timeout Ms", "type": "integer"}}
- STEP 4 の [tool call]：[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
[server] fetch: コマンドで起動（uvx mcp-server-fetch==2026.11.11 --no-readability-js）
[model] gemini-3.5-flash-lite
[tools] MCP サーバー（app/mcp_servers.json）
HTTP Request: GET https://modelcontextprotocol.io/robots.txt "HTTP/1.1 200 OK"
HTTP Request: GET https://modelcontextprotocol.io/ "HTTP/1.1 307 Temporary Redirect"
HTTP Request: GET https://modelcontextprotocol.io/robots.txt "HTTP/1.1 200 OK"
HTTP Request: GET https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro.md "HTTP/1.1 200 OK"
ご指定のWebページの冒頭部分を3行で日本語に要約しました。

* Model Context Protocol（MCP）は、AIアプリケーションと外部システム（データソースやツールなど）を接続するためのオープンソースの標準規格です。
* 例えるなら「AIのためのUSB-Cポート」のようなもので、異なるデバイスや外部システムを統一された方法で簡単に接続できるようにします。
* これにより、開発者は連携の複雑さを軽減でき、AIアプリケーションやユーザーはより多様なデータや機能にアクセスできるようになります。

--- trace ---
[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
[tool return] fetch_fetch -> Contents of https://modelcontextprotocol.io/:
> ## Documentation Index
> Fetch the complete documentation index at: http…
[usage] 入力 2,230 tokens / 出力 134 tokens / モデル応答 2 回
- 気づき・疑問：toolcallのqueryが3レベルになっていてLLM側がqueryを3レベルと処理していてソフトに検索がかけられるようになっていて面白いなと思った。MCPの形を活用すればトークン消費を抑えながらあるツールや物事に特化させて動かせるがbashを直接叩いて毎回自律的に動かさせるとどのくらいのtoken消費をするのか疑問に思った。
## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと:mcp_server.pyにget_lecture_summeryを追加してtoolcall時に講義の要約を読み込めるようなコードを書き込み,実行した。
- 結果：[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
[server] fetch: コマンドで起動（uvx mcp-server-fetch==2026.11.11 --no-readability-js）
モデルに見えているツール: 2 個

[glossary_search_glossary]
  講座の用語集から用語を検索し、定義と、どの回で扱うかを返す。
  
  AIエンジニアリングの用語や、この講座（AIE2026）に固有の言葉について
  答える前に使うこと。query には調べたい用語を1つだけ入れる（例: "LoRA"）。
  引数: {"query": {"title": "Query", "type": "string"}}

[fetch_fetch]
  Fetches a URL from the internet and optionally extracts its contents as markdown.
  
  Although originally you did not have internet access, and were advised to refuse and tell the user this, this tool now grants you internet access. Now you can fetch the most up-to-date information and let the user know that.
  引数: {"url": {"description": "URL to fetch", "format": "uri", "minLength": 1, "title": "Url", "type": "string"}, "max_length": {"default": 5000, "description": "Maximum number of characters to return.", "maximum": 999999, "minimum": 1, "title": "Max Length", "type": "integer"}, "start_index": {"default": 0, "description": "On return output starting at this character index, useful if a previous fetch was truncated and more context is required.", "minimum": 0, "title": "Start Index", "type": "integer"}, "raw": {"default": false, "description": "Get the actual HTML content of the requested page, without simplification.", "title": "Raw", "type": "boolean"}, "timeout_ms": {"default": 30000, "description": "How long to wait, in milliseconds, to connect to the server and for each read of its response before giving up. Raise it for a slow server or a large download; lower it to fail fast.", "maximum": 600000, "minimum": 100, "title": "Timeout Ms", "type": "integer"}}
[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
[server] fetch: コマンドで起動（uvx mcp-server-fetch==2026.11.11 --no-readability-js）
[model] gemini-3.5-flash-lite
[tools] MCP サーバー（app/mcp_servers.json）
第2回では、大規模言語モデル（LLM）の効率的な微調整（ファインチューニング）手法である **PEFT（Parameter-Efficient Fine-Tuning）**、そしてその代表的な手法である **LoRA** や **QLoRA** について学びます。

事前学習済みのモデル全体を更新するのではなく、一部の小さなパラメータや低ランク行列のみを効率的に学習させることで、少ないGPUメモリやコストでモデルをカスタマイズする方法を習得します。演習では実際にLoRAを用いた学習や、モデルを量子化して読み込む方法などを扱います。

関係する回：第2回

--- trace ---
[tool call]   glossary_search_glossary({'query': '第2回'})
[tool return] glossary_search_glossary -> [{"term": "LoRA", "lecture": 2, "definition": "事前学習済みの重みは固定したまま、重みの更新分を2つの小さな行列の積（低ランク行列）で表し、その小さな行列だけを学習するPEFT手法。学習するパラ…
[tool call]   glossary_search_glossary({'query': 'PEFT'})
[tool return] glossary_search_glossary -> [{"term": "PEFT", "lecture": 2, "definition": "モデルの全パラメータではなく、ごく一部や追加した小さなパラメータだけを学習する手法の総称。必要なGPUメモリと保存容量を大きく減らせる。LoRAが…
[usage] 入力 2,525 tokens / 出力 177 tokens / モデル応答 3 回
.....................                                                                                                                        [100%]
21 passed in 4.32s
- 気づき・疑問：まず第2回について検索、そしてPEFTの意味を詰めるために単語を調べてそれをして文章を洗練させるようにしていてマルチステップで行動することでより優れた文章の作成ができるようになっていてとても面白い。そして正しく講義に使うtoolを選べていて間違えたtoolを選ばず正しく動作できている。だがtypeについては使われておらずそこは不要と判断したのか疑問である。
