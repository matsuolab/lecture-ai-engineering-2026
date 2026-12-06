# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text

```

- STEP 4 の apply の最後の行：
- STEP 4 の `cloudfront_distribution_id`：
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-05T22:37:22.853000+00:00 2026/12/05/[$LATEST]1689c1e78f8a4caf9647f383f4494eb2 Bedrock response: {"output": {"message": {"content": [{"text": "AIエンジニアリング（人工知能エンジニアリング）は、人工知能（AI）技術を開発、設計、実装、および維持するための多分野にわたるアプローチを指します。AIエンジニアリングは、AIシステムが効率的かつ効果的に機能するために、ソフトウェアエンジニアリング、データサイエンス、機械学習、およびその他の関連分野の原則と実践を組み合わせて使用します。\n\nAIエンジニアリングの主要な側面には、以下のようなものがあります：\n\n1. **システム設計**：AIシステムのアーキテクチャ設計、モジュール分割、データフローの計画などが含まれます。\n\n2. **機械学習エンジニアリング**：機械学習モデルの開発、トレーニング、評価、および最適化に焦点を当てます。これには、データの前処理、モデルのハイパーパラメータ調整、過学習と過少学習の防止などが含まれます。\n\n3. **データエンジニアリング**：AIシステムが使用するデータの収集、管理、処理、および分析に関連する技術とプロセスを含みます。\n\n4. **AIモデルのデプロイメント**：開発されたAIモデルを本番環境に安全かつ効率的に展開するためのプロセスを含みます。\n\n5. **インフラストラクチャ管理**：AIモデルをサポートするためのハードウェアとソフトウェアのインフラストラクチャの設計、管理、最適化が含まれます。\n\n6. **モニタリングとメンテナンス**：AIシステムのパフォーマンスを継続的に監視し、必要に応じて更新や修正を行うプロセスを含みます。\n\n7. **倫理とガバナンス**：AI技術の使用に関連する倫理的懸念、プライバシーの問題、および規制コンプライアンスに対応するためのガイドラインとポリシーの開発が含まれます。\n\nAIエンジニアリングは、AIシステムが実用的で信頼性があり、かつ倫理的基準を満たすようにするために、技術的専門知識と倫理的考慮の両方を必要とします。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 6, "outputTokens": 472, "totalTokens": 478, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装 / 発展1 / 発展2
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
短いプロンプトでの動作：モデル、us.amazon.nova-lite-v1:0
 {"inputTokens": 8, "outputTokens": 461, "totalTokens": 469, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
  Duration: 4812.93 ms    Billed Duration: 5179 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 365.98 ms
公開範囲：登録したメールアドレスのみ、スマートフォンからのアクセスも確認
構成：
data.archive_file.chat_lambda
data.aws_caller_identity.current
data.aws_cloudfront_cache_policy.caching_optimized
data.aws_cloudfront_response_headers_policy.security_headers
data.aws_iam_policy_document.chat_lambda_bedrock
data.aws_iam_policy_document.lambda_assume_role
data.aws_iam_policy_document.website_bucket
data.aws_region.current
aws_api_gateway_authorizer.cognito
aws_api_gateway_deployment.chatbot
aws_api_gateway_gateway_response.cors["DEFAULT_4XX"]
aws_api_gateway_gateway_response.cors["DEFAULT_5XX"]
aws_api_gateway_integration.chat_post
aws_api_gateway_integration.options["chat"]
aws_api_gateway_integration.options["root"]
aws_api_gateway_integration_response.options["chat"]
aws_api_gateway_integration_response.options["root"]
aws_api_gateway_method.chat_post
aws_api_gateway_method.options["chat"]
aws_api_gateway_method.options["root"]
aws_api_gateway_method_response.options["chat"]
aws_api_gateway_method_response.options["root"]
aws_api_gateway_resource.chat
aws_api_gateway_rest_api.chatbot
aws_api_gateway_stage.prod
aws_cloudfront_distribution.website
aws_cloudfront_origin_access_control.website
aws_cloudwatch_log_group.chat_lambda
aws_cognito_user.allowed[0]
aws_cognito_user_pool.chatbot
aws_cognito_user_pool_client.chatbot
aws_iam_role.chat_lambda
aws_iam_role_policy.chat_lambda_bedrock
aws_iam_role_policy_attachment.chat_lambda_basic
aws_lambda_function.chat
aws_lambda_permission.api_gateway
aws_s3_bucket.website
aws_s3_bucket_cors_configuration.website
aws_s3_bucket_policy.website
aws_s3_bucket_public_access_block.website
aws_s3_object.config_js
aws_s3_object.frontend["assets/index-CcxwEGk7.css"]
aws_s3_object.frontend["assets/index-Y9S7VBKr.js"]
aws_s3_object.index_html
月額試算：
Amazon Nova モデル	100 万入力トークンあたりの料金	100 万出力トークンあたりの料金
Amazon Nova Lite	USD 0.06	USD 0.24
ログより1入力10トークン、出力500トークンと仮定
一日100回で30日間利用、為替レート（計算上は1ドル160円）仮定

入力 0.288円、出力57.6円
- AI ツールを使った箇所と、自分で確かめた範囲
AIツールの仕様：言葉の意味、どうすれば必要な情報を得られるか
自分で確かめた範囲：Amazon Nova Liteのトークンの公式ページ
- 気づき・疑問：
設定させしっかりしてあれば世界に公開できるWebページの実装が容易であることが印象的だった。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：LLMのtemperatureを0.7から0.0に変更。繰り返しに対するtemperatureの影響を見たかったので
- plan の差分（最後の行と、変わるリソース）：
Terraform used the selected providers to generate the following execution
plan. Resource actions are indicated with the following symbols:
  ~ update in-place

Terraform will perform the following actions:

  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
      ~ last_modified                  = "2026-12-05T22:28:19.466+0000" -> (known after apply)
      ~ source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM=" -> "57KNmKe8iqp5MIgeFOoWoT3KKcQQjQnIttIMGtweqOI="
        tags                           = {}
        # (30 unchanged attributes hidden)

        # (4 unchanged blocks hidden)
    }

Plan: 0 to add, 1 to change, 0 to destroy.
- 変更の前後の結果（同じ質問での違い）：Temperature 0.0に変更後でも同じメッセージを2回投げても異なるメッセージだった
### 変更前
Bedrock response: {"output": {"message": {"content": [{"text": "「ループエンジニアリング」という用語は、特定の産業分野や技術分野で使われる専門用語で、その意味や適用範囲は文脈によって異なる場合があります。以下にいくつかの可能性を示します：\n\n1. **サイバー物理システム (CPS) におけるループエンジニアリング**:\n    - ループエンジニアリングは、サイバー物理システムの設計において、物理的なプロセスとサイバーシステムの相互作用を最適化するために使用される工学的アプローチです。この分野では、制御ループの設計、フィードバック制御の設計、システム全体の応答性能の向上が重要です。\n\n2. **フィードバック制御系におけるループエンジニアリング**:\n    - 制御工学の分野では、ループエンジニアリングはフィードバック制御系の設計や調整に焦点を当てます。これには、制御ループの設計、PID制御のチューニング、安定性分析などが含まれます。\n\n3. **ソフトウェア工学におけるループエンジニアリング**:\n    - ソフトウェア開発プロセスにおいて、ループエンジニアリングは、開発プロセス自体を効率化し、品質を向上させるための手法やアプローチを指す場合があります。これには、継続的インテグレーション/継続的デリバリー (CI/CD) パイプライン、テスト駆動開発 (TDD)、アジャイル開発プロセスの最適化が含まれる場合があります。\n\n4. **製造プロセスにおけるループエンジニアリング**:\n    - 製造業界では、ループエンジニアリングは生産プロセスの効率化や品質向上のために使用される工学的手法を指す場合があります。例えば、生産ラインのプロセスループの最適化、品質管理プロセスの改善などが該当します。\n\n具体的な用途や分野によって、「ループエンジニアリング」の意味は異なる場合があるので、文脈を理解することが重要です。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 8, "outputTokens": 461, "totalTokens": 469, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
### 変更後
ループエンジニアリング（Loop Engineering）は、主にシステムやプロセスの設計、最適化、改善に関連する分野で使用される用語です。この用語は、特定のプロセスやシステムにおいて、フィードバックループ（フィードバック制御系）の設計や最適化に焦点を当てています。

フィードバックループは、システムの状態や出力を観測し、その情報を用いてシステムの入力や操作を調整することで、望ましい動作やパフォーマンスを確保するためのメカニズムです。ループエンジニアリングでは、このフィードバックループの設計や調整が重要であり、以下のような側面が含まれます：

1. **フィードバックの設計**：システムの観測値をどのように収集し、フィードバックとして使用するかを決定します。

2. **制御アルゴリズムの開発**：フィードバックに基づいてシステムの入力を調整するアルゴリズムを開発します。

3. **安定性とパフォーマンスの最適化**：フィードバックループが安定して望ましい動作を示すように調整します。

4. **ノイズと干渉の管理**：外部からのノイズや干渉がシステムのパフォーマンスに与える影響を最小限に抑えます。

ループエンジニアリングは、産業オートメーション、ロボティクス、航空宇宙工学、自動車工学、医療機器など、さまざまな分野で応用されています。例えば、自動車のクルーズコントロールシステムや、産業用ロボットの位置制御システムなどは、ループエンジニアリングの適用例として挙げられます。

この分野での専門知識は、システムの設計、シミュレーション、テスト、および実装にわたって、幅広い技術的スキルを必要とします。そのため、ループエンジニアリングは、システム工学、制御工学、電気工学、機械工学などの分野の知識を統合する学際的な分野です。


- 戻し方と、戻した結果：
```
git diff
git restore simplechat/lambda/index.py
terraform plan -out=day7.tfplan
terraform apply day7.tfplan
```

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：gemini-3.5-flash-lite
- API の仕様（認証・リクエストとレスポンスの形）：認証は x-goog-api-key ヘッダーを使用
- API キーの渡し方： AWS Secrets Managerを通して
- 観測した失敗と、その原因・修正の根拠：Max Tokenが少なくて途中で切れたためにMAX_TOKENSを2048に
- 動作の結果（Lambda のログなど）：
Using model: gemini-3.5-flash-lite
 Gemini response: {"candidates": [{"content": {"parts": [{"text": "**ループエンジニアリング（Loop Engineering）**とは、主にプラント（化学工場、発電所、製油所など）や製造業の制御システムにおいて、**「制御ループ（制御の仕組み）」の設計、チューニング（調整）、検証、保守を行うエンジニアリング業務**のことです。\n\nここでいう「ループ」とは、センサー（検出端）、コントローラー（調節計）、アクチュエーター（操作端：バルブやモーターなど）が一体となって、温度や圧力、流量などの状態を自動で一定に保つ**「フィードバック制御の輪（ループ）」**を指します。\n\n---\n\n### 1. ループエンジニアリングの主な仕事内容\n\nループエンジニアリングの目的は、工場などが**「安全に、安定して、効率よく」**稼働するように制御システムを最適化することです。具体的には以下のような作業を行います。\n\n1. **設計（Design）**\n   * プロセス（生産工程）の特性に合わせて、どのような制御方式にするか（PID制御、カスケード制御など計装設計）を選定する。\n   * 機器の仕様（センサーや制御バルブのサイズなど）を決める。\n2. **チューニング（Tuning）**\n   * コントローラーのパラメータ（P, I, Dの値など）を調整し、目標値に対して温度や圧力が素早く、かつ安定して追従するようにする。\n   * オーバーシュート（行き過ぎ）やハンチング（揺らぎ）を防ぐ。\n3. **検証・コミッショニング（Commissioning）**\n   * プラントの試運転時に、実際に制御ループが意図通りに動作するかテストする。\n4. **メンテナンス・診断（Maintenance & Diagnosis）**\n   * 経年劣化やプロセスの変化によって狂った制御を再調整する。\n   * 近年では、AIや専用ソフトウェアを使って多数の制御ループを自動診断する「制御ループ性能監視（CLPM）」も重要視されています。\n\n---\n\n### 2. なぜループエンジニアリングが重要なのか？\n\n工場には何百、何千という制御ループが存在します。これらが適切に機能していないと、以下のような問題が発生します。\n\n* **製品の品質が不安定になる**（温度や圧力が一定に保たれないため）。\n* **エネルギーの無駄遣いになる**（バルブが過剰に動き、電力や燃料を消費する）。\n* **機器の寿命が縮まる**（バルブやモーターが常にハンチングを起こして摩耗する）。\n* **重大な安全上のリスク**（最悪の場合、プラントの緊急停止や事故につながる）。\n\nしたがって、熟練したエンジニアによる適切なループエンジニアリングは、プラントの**省エネ、安全性向上、コスト削減**に直結する非常に重要なプロセスです。",
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：
元に戻さないため実行せず

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
- 2-1 Green の変更：
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
- 2-1 切り替えたか、切り戻したか、その理由：
- 2-1 切り戻しにかかった時間：
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
- 2-2 使った AI と、指示（貼り付け）：
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済 / 後で行う（予定の時期：　　）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
