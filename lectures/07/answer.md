# 第7回 解答

## 演習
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

    - 動作：
  公開URLでログインし、短い質問を送って回答が返ることを確認した。
  Lambdaのログで、使ったモデルは us.amazon.nova-lite-v1:0、
  入力 6 トークン・出力 512 トークン（stopReason は max_tokens）、
  実行時間は約 5.9 秒だった。

- 公開範囲：
  ・画面：CloudFront のURLを知っていれば画面は開けるが、ログインできるのは
    allowed_emails に書いたアドレスだけ（サインアップは不可）。
  ・API：Cognito のトークンが必要。ログインなしで呼ぶと 401（Unauthorized）になる（curl で確認）。

- 構成：
  terraform state list の結果と、役割の対応（CloudFront＝画面の配信、S3＝画面ファイルの保存、
  Cognito＝認証、API Gateway＝APIの入口、Lambda＝処理、Bedrock＝回答の生成、CloudWatch Logs＝ログ）。

- 月額試算：
質問数：1か月に20,000回と仮定（利用者100人×1日10回×20日）。
トークン数：入力は、会話の履歴を含めて平均500トークンと仮定。出力は、今回のログが最大の512トークンだったので、512と仮定。
単価：Nova Liteの入力と出力の単価を、Bedrockの公式料金ページで確認して書きます。講義スライドの例は、入力$0.06・出力$0.24（100万トークンあたり）です。
計算（上の単価を使った場合）：
入力：20,000×500＝1,000万トークン→10×$0.06＝$0.60
出力：20,000×512＝1,024万トークン→10.24×$0.24＝約$2.46
推論の月額：約$3.06
注記：Lambda、API Gateway、CloudFront、S3、CloudWatch Logsにも、利用量に応じた料金がかかります。無料利用枠を引く前の金額で計算して、無料枠の条件は別に確認する。