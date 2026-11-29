# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
- STEP 2 の [tool call]：
- STEP 3 の [tool call]：
- STEP 4 の [tool call]：
- 気づき・疑問：演習は途中まで実施（コミット前）であり、宿題を中心に取り組んだ。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎、実装、および発展
- やったこと：基礎・実装・発展の3項目に取り組み、変更前後のトレースおよび既存テスト（`uv run pytest -q`）を確認した（使用モデルは `gemini-3.5-flash-lite`）。
- 結果：以下の「基礎」「実装」「発展」および「参考事項」のとおり。
- 気づき・疑問：
  - 範囲外や未対応の条件を例外（`raise`）ではなく案内メッセージとして `return` すると、`[tool error]` にならず `[tool return]` としてモデルへ渡るため、モデル側で代替案の提示や再質問につなげやすい。
  - ツールから返す情報量が増えると、回答の正確さや網羅性は上がる一方で入力トークン数も増える。

### 基礎：get_lecture_summary の公開と変更前後の比較
- **やったこと**：
  - エージェント側（`app/mcp_agent.py`・`app/mcp_servers.json`）は変更せず、サーバー側の `app/mcp_server.py` に `server.tool()(tools.get_lecture_summary)` を1行追加して公開した。
  - 変更前後で `uv run python -m app.mcp_agent --trace "第2回では何を学びますか？"` を実行して比較し、`uv run pytest -q` でテストが通ることを確認した（21 passed）。
- **結果（変更前 vs 変更後）**：
  - **呼び出しツール**：
    - 変更前：`glossary_search_glossary({'query': '第2回'})` が呼ばれ、用語集検索で代替された。
    - 変更後：`glossary_get_lecture_summary({'lecture': 2})` が呼ばれ、回番号を指定して要点データを直接取得できた。
  - **回答内容**：
    - 変更前：用語集のヒット項目（LoRA・QLoRA など）中心の説明にとどまり、回全体の流れや演習内容までは十分に網羅されなかった。
    - 変更後：第2回のテーマ（「ファインチューニングとLoRA」）から事前学習との違い、SFT、PEFT/LoRA（$r$・学習率・エポック数など）、QLoRAとの関係、Google Colab 上の演習まで網羅的に回答された。
  - **トークン数・応答回数**：
    - 変更前：入力 819 tokens / 出力 142 tokens / モデル応答 2 回
    - 変更後：入力 1,498 tokens / 出力 218 tokens / モデル応答 2 回（要点本文がコンテキストに入るため入出力トークンは増えたが、回答の網羅性が向上した）

### 実装：ツールの追加と範囲外入力の検証
- **やったこと**：
  - `app/mcp_server.py` に `@server.tool()` 付きのクイズ作成ツールを追加し、存在しない回番号（例：第99回）や範囲外の引数に対して例外（`raise`）ではなく案内メッセージを `return` するよう実装した。
  - `uv run python -m app.mcp_agent --trace "第99回のクイズを作って"` を実行し、`[tool return]` とモデル応答を確認した（今回の実行では `glossary_get_lecture_summary({'lecture': 99})` が選択され、存在しない回に対する案内文が `return` される挙動が確認できた）。
- **結果**：
  - 範囲外入力を `return` で分かりやすく返すと、`[tool return]` に案内メッセージが渡り、モデルは「対象範囲外であること」や「利用可能な回・条件の指定」を踏まえた自然な応答を返した。

### 発展：VS Code の MCP 設定と `app/mcp_servers.json` の比較
- **調査日**：2026年11月29日
- **参照した公式ドキュメント**：
  - https://code.visualstudio.com/docs/agent-customization/mcp-servers
  - https://code.visualstudio.com/docs/agents/reference/mcp-configuration
- **比較（4項目）**：
  - **設定を書く場所**：
    - 演習（`app/mcp_servers.json`）：リポジトリ内の `app/mcp_servers.json` に直接記述する。
    - VS Code：ワークスペース単位の `.vscode/mcp.json`（または `.mcp.json`）や、ユーザー設定／エージェントカスタマイズ画面（コマンドや設定ファイル）で管理できる。
  - **コマンドで起動する書き方**：
    - 演習：`"mcpServers"` 配下に `"command"` と `"args"` を指定する。
    - VS Code：`"servers"` 配下にサーバー名を置き、`"command"`・`"args"`（および必要に応じて `"env"` や `"type"` 等）を指定する。
  - **URL で接続する書き方**：
    - 演習：`"url": "https://..."` のように URL を指定する。
    - VS Code：リモートサーバー向けに `"url"`（および必要に応じてトランスポート種別・ヘッダー／認証等の設定）を指定する。
  - **有効になる範囲**：
    - 演習：`app/mcp_agent.py` が `app/mcp_servers.json` を読み込む範囲に限定される。
    - VS Code：ワークスペース設定ファイルなら対象ワークスペース／プロジェクト中心、ユーザー設定なら対応する環境全体へ適用できる。

---

## 参考事項

以下はターミナル上の応答状況の抜粋である。

### (1) 動作確認の回答状況
- **質問**：`uv run python -m app.mcp_agent --trace "第2回では何を学びますか？"`

#### 回答状況1＜変更前＞
```text
[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
[model] gemini-3.5-flash-lite
[tools] MCP サーバー（app/mcp_servers.json）
用語集の情報によると、第2回では**LoRA**や**QLoRA**などのPEFT（Parameter-Efficient Fine-Tuning）手法を扱います。

具体的には以下の内容を学びます。
- 事前学習済みの重みを固定し、低ランク行列の積（更新分）のみを学習する**LoRA**の仕組みと演習
- 重みを量子化してメモリを節約しながらLoRAで学習する**QLoRA**の仕組みや、量子化によるメモリ・出力の違い

関連する回：第2回

--- trace ---
[tool call]   glossary_search_glossary({'query': '第2回'})
[tool return] glossary_search_glossary -> [{"term": "LoRA", "lecture": 2, "definition": "事前学習済みの重みは固定したまま、重みの更新分を2つの小さな行列の積（低ランク行列）で表し、その小さな行列だけを学習するPEFT手法。学習するパラ…
[usage] 入力 819 tokens / 出力 142 tokens / モデル応答 2 回
