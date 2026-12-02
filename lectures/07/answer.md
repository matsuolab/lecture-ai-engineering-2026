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
- STEP 4 の `cloudfront_distribution_id`：`E10D7TI7QOQU5Z`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`（本文は `{"message":"Unauthorized"}`）
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-01T23:30:31.110000+00:00 2026/12/01/[$LATEST]b516d1821392475fac3a4406bf09a5de Using model: us.amazon.nova-lite-v1:0
2026-12-01T23:30:35.287000+00:00 2026/12/01/[$LATEST]b516d1821392475fac3a4406bf09a5de Bedrock response: {"output": {"message": {"content": [{"text": "クラウド（Cloud …（中略）… "stopReason": "max_tokens", "usage": {"inputTokens": 6, "outputTokens": 512, "totalTokens": 518, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-01T23:30:35.292000+00:00 2026/12/01/[$LATEST]b516d1821392475fac3a4406bf09a5de REPORT RequestId: a785966e-1e16-4b71-8b40-1c3759a7eb07	Duration: 5853.54 ms	Billed Duration: 6112 ms	Memory Size: 128 MB	Max Memory Used: 90 MB	Init Duration: 258.29 ms
```

- 気づき・疑問：
  - 回答の `stopReason` が `max_tokens` で、出力が 512 トークンで打ち切られていた。長い回答は途中で切れる設定になっている。
  - 1 回の質問に、Lambda が約 5.9 秒かかった。LLM は応答時間が長いので、同時に処理している件数が、通常の API より増えやすい（講義の「到着率 × 応答時間」）。
  - 質問は短くても（入力 6 トークン）、出力が長いので、費用は出力のトークン数が大きく効く。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：`terraform plan` で作られるもの・権限・件数を確認してから `apply` し、初回デプロイをした。公開 URL でログインして質問を送り、回答が返ることを確認した。ログインなしの API が 401 になること、Lambda のログに、使ったモデル・トークン数・実行時間が出ることも確認した。そのうえで、月額費用を試算した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作：
    - 公開 URL でログインし、短い質問を送って、回答が返ることを確認した。
    - Lambda のログでは、モデルは `us.amazon.nova-lite-v1:0`、入力 6 トークン・出力 512 トークン（`stopReason` は `max_tokens`）、実行時間は約 5.9 秒（課金対象の時間は約 6.1 秒）だった。
  - 公開範囲：
    - 画面：CloudFront の URL から、ログイン画面までは開ける。ログインできるのは、`allowed_emails` に書いたアドレスだけで、画面からのサインアップはできない。画面のファイルを置く S3 は、公開アクセスをブロックしていて、CloudFront 経由でのみ配信される。
    - API：Cognito のトークンが必要。ログインなしで呼ぶと、401（Unauthorized）が返る（`curl` で確認）。
    - Lambda から Bedrock への権限は、`InvokeModel` などの必要な操作に限っている（plan で確認）。
  - 構成（Terraform の定義と plan より。役割ごとのリソース）：
    - 画面の配信：`aws_cloudfront_distribution.website`（S3 へは `aws_cloudfront_origin_access_control.website` で接続）
    - 画面ファイルの保存：`aws_s3_bucket.website`（画面のファイルは `aws_s3_object.*`、公開は `aws_s3_bucket_public_access_block.website` でブロック）
    - 認証：`aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed`
    - API の入口：`aws_api_gateway_rest_api.chatbot`（Cognito の認可は `aws_api_gateway_authorizer.cognito`、`POST /chat` は `aws_api_gateway_method.chat_post`、ステージは `aws_api_gateway_stage.prod`）
    - アプリの処理：`aws_lambda_function.chat`（実行ロールは `aws_iam_role.chat_lambda`、API Gateway からの呼び出し許可は `aws_lambda_permission.api_gateway`）
    - 回答の生成：Amazon Bedrock の Amazon Nova Lite（`aws_iam_role_policy.chat_lambda_bedrock` で、Lambda に呼び出し権限を付与）
    - ログ：`aws_cloudwatch_log_group.chat_lambda`（Amazon CloudWatch Logs）
  - 月額試算（推論の費用のみ。他のサービスは含めない）：
    - 質問数：1 か月に 20,000 回と仮定（利用者 100 人 × 1 日 10 回 × 20 日）。
    - トークン数：入力は、会話の履歴を含めて、平均 500 トークンと仮定。出力は、今回のログの 512 トークン（上限に達した値）を仮定。
    - 単価（Amazon Nova Lite。100 万トークンあたり）：入力 $0.06、出力 $0.24。第 7 回の講義資料に記載された、AWS の公式料金にもとづく値を使った（Amazon Bedrock の料金ページ・米国内・Standard 従量料金）。
    - 入力：20,000 回 × 500 = 1,000 万トークン → 10 × $0.06 = $0.60
    - 出力：20,000 回 × 512 = 1,024 万トークン → 10.24 × $0.24 = 約 $2.46
    - 推論の月額：約 $3.06
    - 利用が 10 倍（200,000 回/月）に増えた場合：約 $30.6
    - 注記：Lambda・API Gateway・CloudFront・S3・CloudWatch Logs にも、利用量に応じた料金がかかる。上の金額は、無料利用枠を引く前の、推論の費用だけである。無料利用枠の条件と、ほかのサービスの費用は、別に確認が必要。
- AI ツールを使った箇所と、自分で確かめた範囲：
  - AI（Claude）を使った箇所：手順の説明、エラー（コマンドの入力ミスや git の push の拒否など）の切り分け、`answer.md` の書き方と月額試算の計算方法の確認。
  - 自分で確かめた範囲：AWS へのログイン、`terraform plan` の内容の確認（作成のみ・削除 0 件）、`apply`、画面でのログインと質問、`curl` の 401、Lambda のログの確認。
- 気づき・疑問：
  - plan で「削除 0 件・作成のみ」を確認してから `apply` する手順が、安全に変更を反映する習慣として大切だと感じた。
  - 月額試算では、出力のトークン数（今回は上限の 512）が費用を大きく左右する。出力の上限を設ける設定は、費用の抑制にも効くと思った。

## 片付け

- 片付けの状況：後で行う（予定の時期：実装・発展まで進めたあと、または期限後に行う）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：