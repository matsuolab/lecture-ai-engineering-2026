# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：`Plan: 36 to add, 0 to change, 0 to destroy.`
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```hcl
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

- STEP 4 の apply の最後の行：
Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：E2X9FWEC5JTF28
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
cloudfront_distribution_id = "E2X9FWEC5JTF28"

- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：
2026-12-07T06:32:07.029000+00:00 2026/12/07/[$LATEST]521e968fae2444d58fadbc6a7a21b940 Using model: us.amazon.nova-lite-v1:0
2026-12-07T06:32:07.803000+00:00 2026/12/07/[$LATEST]521e968fae2444d58fadbc6a7a21b940 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどんなことをお手伝いできるでしょうか？質問や話したいことがありましたら、どうぞお知らせください。元気に過ごせていますか？"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 35, "totalTokens": 37, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T06:32:07.810000+00:00 2026/12/07/[$LATEST]521e968fae2444d58fadbc6a7a21b940 REPORT RequestId: 9088c44f-6c6e-4eec-988a-253c88b05dfc    Duration: 3042.43 ms    Billed Duration: 3420 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 377.45 ms

- 気づき・疑問：
Terraform で変更計画（plan）を事前に確認してから適用（apply）する流れや、未認証の API リクエストが Cognito オーソライザーの段階で 401 として弾かれ Lambda が起動しない仕組みを確認できた。

## 宿題

### 基礎

- **動作（ログで確認したこと）**
  - 実行時刻：`2026-12-07T06:32:07Z`（UTC）
  - 使用モデル：`us.amazon.nova-lite-v1:0`
  - トークン数：入力 `2` トークン / 出力 `35` トークン（合計 `37` トークン）
  - 実行時間：初回コールドスタート（`Init Duration: 377.45 ms`）を含み `Duration: 3042.43 ms`（課金対象 `Billed Duration: 3420 ms`）、最大メモリ使用量 `90 MB`（割り当て `128 MB`）

- **公開範囲**
  - **画面の URL（CloudFront + S3）**：公開 URL を知っている人なら誰でもログイン画面自体にはアクセスできる。ただし S3 バケットはパブリックアクセスブロック（`aws_s3_bucket_public_access_block.website`）により直接アクセスが禁止されており、CloudFront の OAC（`aws_cloudfront_origin_access_control.website`）経由でのみ配信される。
  - **サインアップとログイン（Cognito）**：画面に自己サインアップ（Create Account）の機能はなく、`terraform.tfvars` の `allowed_emails` に事前登録したユーザー（`aws_cognito_user.allowed[0]`）のみサインインできる。
  - **API（API Gateway + Lambda）**：Cognito オーソライザー（`aws_api_gateway_authorizer.cognito`）による認証トークン検証が必須。ログインせずに API エンドポイントへ POST すると、Lambda は起動せず API Gateway の段階で `401 Unauthorized` が返り拒否される。

- **構成（役割と Terraform リソースの対応）**
  - **画面の配信（CDN）**：Amazon CloudFront（`aws_cloudfront_distribution.website`、`aws_cloudfront_origin_access_control.website`）
  - **画面ファイルの保存**：Amazon S3（`aws_s3_bucket.website`、`aws_s3_bucket_policy.website`、`aws_s3_bucket_public_access_block.website`、`aws_s3_bucket_cors_configuration.website`、`aws_s3_object.index_html`、`aws_s3_object.config_js`、`aws_s3_object.frontend[...]`）
  - **利用者の認証**：Amazon Cognito（`aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed[0]`）
  - **API の入口**：Amazon API Gateway（`aws_api_gateway_rest_api.chatbot`、`aws_api_gateway_resource.chat`、`aws_api_gateway_method.chat_post`、`aws_api_gateway_integration.chat_post`、`aws_api_gateway_authorizer.cognito`、`aws_api_gateway_deployment.chatbot`、`aws_api_gateway_stage.prod` など）
  - **アプリの処理**：AWS Lambda（`aws_lambda_function.chat`、`aws_lambda_permission.api_gateway`、`aws_iam_role.chat_lambda`、`aws_iam_role_policy_attachment.chat_lambda_basic`）
  - **回答の生成**：Amazon Bedrock（モデル `us.amazon.nova-lite-v1:0`、呼び出し権限 `aws_iam_role_policy.chat_lambda_bedrock`）
  - **ログ**：Amazon CloudWatch Logs（`aws_cloudwatch_log_group.chat_lambda`）

- **月額試算（推論の月額と前提）**
  - **前提条件**：
    - 利用量：利用者 100 人 × 1 日 10 回 × 月 20 営業日 ＝ **月間 20,000 回**
    - 1 回あたりのトークン数：演習の初回実測値（短い挨拶）では **入力 2 トークン・出力 35 トークン**。なお、実際のチャット利用では会話履歴（`conversationHistory`）が毎回送信されるため、実用的な平均値として **入力 200 トークン・出力 150 トークン** とした場合もあわせて試算する。
    - モデル単価（Amazon Bedrock `us-east-1` / Amazon Nova Lite オンデマンド料金）：入力 `$0.00006 / 1,000 トークン`、出力 `$0.00024 / 1,000 トークン`
  - **推論の月額計算（無料利用枠適用前）**：
    - **ケース A（演習の実測値：入力 2 / 出力 35 トークン）**
      - 1 回あたり：$2 \times \frac{\$0.00006}{1000} + 35 \times \frac{\$0.00024}{1000} = \$0.00000012 + \$0.0000084 = \$0.00000852$
      - 月間 20,000 回：$20,000 \times \$0.00000852 = \mathbf{\$0.1704}$（約 **26 円**、1 ドル = 150 円換算）
    - **ケース B（会話履歴を含む実用平均の仮定：入力 200 / 出力 150 トークン）**
      - 1 回あたり：$200 \times \frac{\$0.00006}{1000} + 150 \times \frac{\$0.00024}{1000} = \$0.000012 + \$0.000036 = \$0.000048$
      - 月間 20,000 回：$20,000 \times \$0.000048 = \mathbf{\$0.96}$（約 **144 円**、1 ドル = 150 円換算）
  - **その他の AWS サービスの料金と無料利用枠の条件**：
    - 推論料金以外に、Lambda（リクエスト数・GB-秒の実行時間）、API Gateway（REST API リクエスト数：100 万件あたり $3.50）、CloudFront（データ転送量・HTTPS リクエスト数）、S3（ストレージ・GET リクエスト）、CloudWatch Logs（ログ取り込み・保存）にも利用量に応じた料金がかかる（月 20,000 回規模であれば無料利用枠を除くベースでも合計数ドル以内）。
    - 無料利用枠の条件として、AWS Lambda は月間 100 万リクエストおよび 40 万 GB-秒のコンピューティング時間が常時無料枠として提供される一方、API Gateway や CloudFront の無料利用枠は新規アカウント作成後 12 か月間などの期限付き条件があり、Amazon Bedrock 自体には常時無料の推論トークン枠はないため利用量に応じて課金される。