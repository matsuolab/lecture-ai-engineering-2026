# 第7回 解答

## 演習

- STEP 3 の plan の最後の行：`Plan: 36 to add, 0 to change, 0 to destroy.`
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック：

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
- STEP 4 の `cloudfront_distribution_id`：`E3TB96VH2IWNL8`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ：

```text
2027-01-01T01:26:40.524000+00:00 2027/01/01/[$LATEST]9b672d0cf7ed4c06a02c190176f3af00 Using model: us.amazon.nova-lite-v1:0
2027-01-01T01:26:41.302000+00:00 2027/01/01/[$LATEST]9b672d0cf7ed4c06a02c190176f3af00 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどんなことをお手伝いできますか？質問や話題があれば、遠慮なく教えて下さいね。😊"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 30, "totalTokens": 32, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2027-01-01T01:26:41.304000+00:00 2027/01/01/[$LATEST]9b672d0cf7ed4c06a02c190176f3af00 REPORT RequestId: 608296b0-d0f4-4dca-9eab-25b4666570d1     Duration: 2623.02 ms     Billed Duration: 2975 ms        Memory Size: 128 MB     Max Memory Used: 91 MB   Init Duration: 351.22 ms
```

- 気づき・疑問：認証は Lambda の手前の API Gateway で行われ、未ログインの呼び出しは 401 になると分かった。

## 宿題

- どこまで進んだか：基礎
- やったこと：アプリを AWS にデプロイし、動作・公開範囲・構成・月額を確かめた。
- 基礎の記録：
  - 動作：2027-01-01 10:26（日本時間）に回答を確認。Nova Lite、入力 2・出力 30 トークン、約 2.6 秒。
  - 公開範囲：画面は URL を知っていれば誰でも開ける。質問にはログインが必要。サインアップはできず、`allowed_emails` のユーザーだけが使える。
  - 構成：画面は CloudFront と S3、ログインは Cognito、API の入口は API Gateway、処理は Lambda、回答の生成は Bedrock、ログは CloudWatch Logs。
  - 月額試算：100 人 × 10 回 × 20 日 = 20,000 回。単価は 100 万トークンあたり入力 0.06 ドル、出力 0.24 ドル。20,000 ×（2 × 0.06 ＋ 30 × 0.24）÷ 1,000,000 = 約 0.15 ドル（推論のみ）。
- AI ツールを使った箇所と、自分で確かめた範囲：手順の確認、単価の調査、試算、文章の作成に Claude Code を使った。デプロイ、質問、`curl`、ログの確認、片付けは自分で実行した。
- 気づき・疑問：短い挨拶をもとにした試算なので、長い質問や会話の継続では費用が増える。

### 実装 の記録

未実施

### 発展1 の記録

未実施

### 発展2 の記録

未実施

## 片付け

- 片付けの状況：済
- `terraform destroy` の最後の行：`Destroy complete! Resources: 36 destroyed.`
- state 用のバケットの削除：`バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。`