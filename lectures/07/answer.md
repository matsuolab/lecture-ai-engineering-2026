# 第7回 解答

## 演習

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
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

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：E26PSC90A3KLHR
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP 401（ログインせずに API を呼ぶと、認証エラーで拒否された）
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-02T00:28:16.847000+00:00 Using model: us.amazon.nova-lite-v1:0
2026-12-02T00:28:19.431000+00:00 Bedrock response: {"output": {"message": {"content": [{"text": "LoRA（Low-Rank Adaptation）は、大規模な言語モデルを高効率に微調整するための技術です。…"}]}}, …, "usage": {"inputTokens": 6, "outputTokens": 244, "totalTokens": 250, …}}
2026-12-02T00:28:19.447000+00:00 REPORT Duration: 4424.18 ms  Billed Duration: 4773 ms  Memory Size: 128 MB  Max Memory Used: 90 MB  Init Duration: 348.42 ms
```

- 気づき・疑問：
  - plan で「作成だけ（destroy 0）」「Lambda の権限は bedrock:InvokeModel など」を確かめてから apply した。最初の plan は、tfvars のメールアドレスが例のままでエラーになっていたが、最後の数行だけを見ていて気づかず、apply の段階で止まった。plan はエラーの有無も含めて全体を読む必要がある
  - ログに Switching の行がなく、自分のアカウントの Bedrock で動いた
  - Nova Lite の回答には「パラメータを更新するのではなく」「重みの更新を行わずに」など、講義資料（元の重みは固定し、差分を小さな行列で学習する）と食い違う説明が含まれていた。デプロイが動いても、回答の正しさは別に評価する必要がある

## 宿題

- どこまで進んだか：基礎
- やったこと：演習の STEP 5 までを終え、ログ・公開範囲・構成を確かめ、推論の月額を試算した
- 基礎の記録：
  - 動作：2026-12-02 09:28（日本時間）に「LoRAとは何ですか？」を送信。モデル us.amazon.nova-lite-v1:0、入力 6 トークン・出力 244 トークン、Lambda の実行時間 4,424 ms（初回起動 348 ms を含まない。課金は 4,773 ms）、メモリ 128 MB 中 90 MB を使用
  - 公開範囲：
    - 画面の URL（CloudFront）は、だれでも開けて画面ファイルは表示される。ただし、ログインできるのは allowed_emails に書いたアドレスだけ
    - サインアップはできない（画面に Create Account のタブがない）
    - API は Cognito のトークンが必要で、ログインしないと 401 で拒否され、Lambda も呼ばれない
    - 画面ファイルの S3 バケットは一般公開を禁止し、CloudFront からだけ読めるようにしている（public access block、origin access control）
  - 構成（terraform state list の主なリソース）：

| 役割 | リソース |
|---|---|
| 画面の配信（CDN） | aws_cloudfront_distribution.website、aws_cloudfront_origin_access_control.website |
| 画面ファイルの保存 | aws_s3_bucket.website、aws_s3_bucket_policy.website、aws_s3_bucket_public_access_block.website、aws_s3_object.frontend / index_html / config_js |
| 利用者の認証 | aws_cognito_user_pool.chatbot、aws_cognito_user_pool_client.chatbot、aws_cognito_user.allowed[0] |
| API の入口 | aws_api_gateway_rest_api.chatbot、aws_api_gateway_authorizer.cognito、aws_api_gateway_method.chat_post、aws_api_gateway_stage.prod など |
| アプリの処理 | aws_lambda_function.chat、aws_lambda_permission.api_gateway、aws_iam_role.chat_lambda |
| 回答の生成（権限） | aws_iam_role_policy.chat_lambda_bedrock |
| ログ | aws_cloudwatch_log_group.chat_lambda |

  - 月額試算（推論のみ）：
    - 前提：利用者 100 人 × 1 日 10 回 × 20 日 = 月 20,000 回。1 回あたり入力 6・出力 244 トークン（STEP 5 のログ）
    - 単価（Amazon Nova Lite）：入力 0.06 ドル／100 万トークン、出力 0.24 ドル／100 万トークン
    - 計算：20,000 ×（6 × 0.06 ＋ 244 × 0.24）÷ 1,000,000 ≒ 1.18 ドル／月
    - 会話を続けると履歴が入力に加わる。入力 500・出力 300 トークンと仮定すると約 2.04 ドル／月
    - Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の料金は含めていない（無料利用枠の条件は別に確認が必要）
- AI ツールを使った箇所と、自分で確かめた範囲：コマンドの組み立て、エラーの原因の切り分け、answer.md の下書きに Claude を使った。plan の確認、apply、ブラウザでのログイン・質問、401 の確認、ログとトークン数の確認は、自分で実行して確かめた
- 気づき・疑問：
  - 推論の費用は、出力トークンがほとんどを占めた（1 回あたり入力 0.36、出力 58.56 マイクロドル）。回答を短くする指示や maxTokens の設定が、費用に直接効く
  - 入力が 6 トークンしかなく、システムへの指示も会話の履歴も送っていなかった。回答の正確さを上げるには、指示や参照資料を足す必要があり、その分入力の費用は増える

## 片付け

- 片付けの状況：済
- `terraform destroy` の最後の行：Destroy complete! Resources: 36 destroyed.
- state 用のバケットの削除：バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。
