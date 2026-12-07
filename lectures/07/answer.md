# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：`Plan: 36 to add, 0 to change, 0 to destroy.`
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
  # aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：`Apply complete! Resources: 36 added, 0 changed, 0 destroyed.`
- STEP 4 の `cloudfront_distribution_id`：`E3BQWTNDLUOXC2`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`（`x-amzn-errortype: UnauthorizedException`、本文は `{"message":"Unauthorized"}`）
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-07T07:04:00.099000+00:00 2026/12/07/[$LATEST]51f6acd966ce4ea7a1426ef5f15040ab Using model: us.amazon.nova-lite-v1:0
2026-12-07T07:04:02.258000+00:00 2026/12/07/[$LATEST]51f6acd966ce4ea7a1426ef5f15040ab Bedrock response: {"output": {"message": {"content": [{"text": "日本は東京を事実上の首都としていますが、法律上は明治憲法下の「首都」が存在しないため、日本国憲法下では正式な首都を定めていません。\n\nしかしながら、一般的には東京が首都として認識されています。東京は日本政府の所在地であり、皇居（天皇の住む場所）も東京にあります。東京は日本の政治、経済、文化の中心地であり、多くの国外の大使館も東京に設置されています。\n\nまた、日本の首相官邸、国会議事堂、最高裁判所、主要省庁も東京に位置しています。東京は世界の主要都市の一つとして、国際的に重要な役割を果たしています。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 6, "outputTokens": 157, "totalTokens": 163, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T07:04:02.280000+00:00 2026/12/07/[$LATEST]51f6acd966ce4ea7a1426ef5f15040ab REPORT RequestId: c3a51c36-ddd6-4350-8cd0-c8941c3ef475	Duration: 3932.15 ms	Billed Duration: 4265 ms	Memory Size: 128 MB	Max Memory Used: 90 MB	Init Duration: 331.94 ms
```

- 気づき・疑問：
  - ログインせずに呼んだ API（07:04:37 UTC）は 401 で断られ、Lambda のログには何も出なかった。API Gateway が Cognito のトークンを入口で確かめるので、Lambda も Bedrock も動かない。
  - 最初の 1 回だったので、`REPORT` に `Init Duration: 331.94 ms`（コールドスタート）が出た。`Duration` は 3,932 ms で、そのうち `Using model:` から `Bedrock response:` までの約 2.2 秒が Bedrock の応答待ちだった。
  - 回答に「明治憲法下の『首都』が存在しないため」という、根拠のはっきりしない説明が混ざっていた。LLM の回答は、そのまま事実として扱えない。
  - 入力トークンが 6 しかなかった。`index.py` にはシステムプロンプトがなく、質問の文だけを送っているため。
  - `curl` の応答に `via: … (CloudFront)` と `x-amz-cf-pop: SIN2` があった。API Gateway の REST API は、種類を指定しないとエッジ最適化（CloudFront の拠点を経由する形）になるためと考えられる。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：演習の準備〜STEP 5 を行い、Terraform で 36 個のリソースを初回デプロイした。plan で「作成だけであること・作られるリソース・Lambda の権限」を確かめてから apply し、公開 URL でログインと回答を確かめた。ログインなしで API を呼ぶと 401 になること、Lambda のログ（モデル・トークン数・実行時間）も確かめた。そのうえで、基礎の 4 項目（動作・公開範囲・構成・月額試算）を記録した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：

**動作**（STEP 5 の手順 7 のログ）

| 項目 | 値 |
|---|---|
| 時刻 | 2026-12-07 07:04:00〜07:04:02 UTC（日本時間 16:04） |
| 質問 | 「日本の首都はどこ？」（会話の履歴なし） |
| 使ったモデル | `us.amazon.nova-lite-v1:0` |
| トークン数 | 入力 6・出力 157（合計 163）。`stopReason` は `end_turn`（途中で切れていない） |
| 実行時間 | `Duration` 3,932.15 ms（`Billed Duration` 4,265 ms。コールドスタートの `Init Duration` 331.94 ms がある回） |
| メモリ | 128 MB のうち 90 MB を使用 |
| RequestId | `c3a51c36-ddd6-4350-8cd0-c8941c3ef475` |

**公開範囲**

| 対象 | 誰が使えるか | 根拠 |
|---|---|---|
| 画面の URL（CloudFront） | URL を知っていれば、画面（HTML・JS・CSS）は誰でも開ける。ただし質問はできない | 画面ファイルの S3 バケットは一般公開をブロックし、CloudFront（OAC）からだけ読める |
| サインアップ | 誰もできない。画面に Create Account のタブもない | Cognito の `allow_admin_create_user_only = true` |
| ログイン | `terraform.tfvars` の `allowed_emails` に書いた 1 アドレスだけ | Terraform が `aws_cognito_user` でそのアドレスだけを作る |
| API（`POST /chat`） | ログインして Cognito のトークンを持つ人だけ。トークンなしは 401 | API Gateway の Cognito オーソライザー。STEP 5 の `curl` で 401 を確認 |
| Lambda | API Gateway の `POST /chat` からだけ呼ばれる | `aws_lambda_permission.api_gateway` の `source_arn` |

ログインしないとできないこと：質問を送って回答を受け取ること（Bedrock の呼び出し）。画面は開けても、API が 401 を返す。

**構成**（`terraform state list` の 36 個を、役割ごとに分けたもの）

| 役割 | AWS のサービス | 対応するリソース |
|---|---|---|
| 画面の配信（CDN） | CloudFront | `aws_cloudfront_distribution.website`、`aws_cloudfront_origin_access_control.website`（2 個） |
| 画面ファイルの保存 | S3 | `aws_s3_bucket.website`、`aws_s3_bucket_public_access_block.website`、`aws_s3_bucket_policy.website`、`aws_s3_bucket_cors_configuration.website`、`aws_s3_object.index_html`、`aws_s3_object.config_js`、`aws_s3_object.frontend[...]`（2 個）（計 8 個） |
| 利用者の認証 | Cognito | `aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed[0]`（3 個） |
| API の入口 | API Gateway | `aws_api_gateway_rest_api.chatbot`、`aws_api_gateway_resource.chat`、`aws_api_gateway_method.chat_post`、`aws_api_gateway_integration.chat_post`、`aws_api_gateway_authorizer.cognito`、`aws_api_gateway_deployment.chatbot`、`aws_api_gateway_stage.prod`、CORS 用の `options`・`gateway_response`（計 17 個） |
| アプリの処理 | Lambda | `aws_lambda_function.chat`、`aws_lambda_permission.api_gateway`、`aws_iam_role.chat_lambda`、`aws_iam_role_policy_attachment.chat_lambda_basic`（4 個） |
| 回答の生成 | Bedrock | `aws_iam_role_policy.chat_lambda_bedrock`（`bedrock:InvokeModel` などの権限、1 個）と、Lambda の環境変数 `MODEL_ID`。Bedrock 自体は Terraform では作らない |
| ログ | CloudWatch Logs | `aws_cloudwatch_log_group.chat_lambda`（1 個） |

このほかに、state を保存する S3 バケット（`simplechat-tfstate-<ACCOUNT_ID>-us-east-1`）を、スクリプトで Terraform の外に作った。

**月額試算**（推論＝Bedrock の分）

- 前提：利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回／月
- 1 回のトークン数：STEP 5 のログの `usage`（入力 6・出力 157）
- 単価（`us.amazon.nova-lite-v1:0`、オンデマンド）：入力 $0.00006／1,000 トークン、出力 $0.00024／1,000 トークン。Bedrock の料金ページは表を取得できなかったため、AWS 公式ブログ（Demystifying Amazon Bedrock Pricing for a Chatbot Assistant）の計算例の単価を使った
- 計算：20,000 ×（6 × 0.00006 / 1,000 ＋ 157 × 0.00024 / 1,000）= 20,000 × $0.00003804 ≒ **$0.76／月**
- 会話を続けると、それまでの会話も入力に入る。1 回の入力を平均 1,000 トークンと仮定すると、20,000 ×（1,000 × 0.00006 / 1,000 ＋ 157 × 0.00024 / 1,000）≒ **$1.95／月**
- Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の料金と、無料利用枠の条件は、今回は計算していない

- AI ツールを使った箇所と、自分で確かめた範囲：
  - AI（Claude）：手順の案内、plan から確認する部分を取り出すコマンド（`grep`・`awk`）、`terraform.tfvars` を書き換える `sed`、単価の調査と月額の計算、この answer.md の下書き
  - 自分：すべてのコマンドの実行、AWS へのログイン（SSO）、ブラウザでのログイン・パスワード変更・質問、plan・apply・`curl`・ログの結果の確認、answer.md の内容の確認
- 気づき・疑問：
  - plan をファイルに保存して apply に渡すと、確かめた 36 個だけが作られる。「読んでから適用する」を仕組みで守れる。
  - 作業の途中で Codespace が再起動し、`export AWS_PROFILE` の設定が消えた。ターミナルの設定は消えるが、`/workspaces` のファイル（`terraform.tfvars`・`backend.hcl`）と AWS 側の state 用バケットは残った。
  - state 用バケットのスクリプトを、作成の途中で Ctrl+C で止めてしまった。もう一度実行すると「すでにあります」から続きの設定だけを行った。何度実行しても同じ結果になるように作られている。
  - 疑問：推論だけなら月 $1 前後だが、CloudFront や API Gateway などを含めると、どれがいちばん大きくなるのか。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：
- plan の差分（最後の行と、変わるリソース）：
- 変更の前後の結果（同じ質問での違い）：
- 戻し方と、戻した結果：

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：
- API の仕様（認証・リクエストとレスポンスの形）：
- API キーの渡し方：
- 観測した失敗と、その原因・修正の根拠：
- 動作の結果（Lambda のログなど）：
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：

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

- 片付けの状況：後で行う（予定の時期：2026-12-07 中）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
