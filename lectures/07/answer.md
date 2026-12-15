# 第7回 解答

## 演習

- STEP 3 の plan の最後の行：
  Plan: 36 to add, 0 to change, 0 to destroy.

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

- STEP 4 の apply の最後の行：
  Apply complete! Resources: 36 added, 0 changed, 0 destroyed.

- STEP 4 の `cloudfront_distribution_id`：
  EO7G4W74YI3TY

- STEP 5 のログイン前の API の結果：
  HTTP/2 401

- STEP 5 の Lambda のログ：

```text
2026-12-06T05:13:10.879000+00:00 2026/12/06/[$LATEST]84481e12b3f54494bf573ce3f3539324 Using model: us.amazon.nova-lite-v1:0
2026-12-06T05:13:12.074000+00:00 2026/12/06/[$LATEST]84481e12b3f54494bf573ce3f3539324 Bedrock response: {"output": {"message": {"content": [{"text": "昔、日本に桃太郎という少年がいました。悪い鬼たちが村を襲っていたので、桃太郎は老夫婦から与えられた魔法の種と犬、猿、雉でできた仲間たちと共に鬼退治に向かいました。最終的に、桃太郎たちは鬼たちを倒し、村を救いました。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 11, "outputTokens": 78, "totalTokens": 89, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T05:13:12.081000+00:00 2026/12/06/[$LATEST]84481e12b3f54494bf573ce3f3539324 REPORT RequestId: 9c2b43af-ad90-4cb3-964b-4ee5d7e3e3ea    Duration: 3018.85 ms    Billed Duration: 3386 ms    Memory Size: 128 MB    Max Memory Used: 90 MB    Init Duration: 366.43 ms
```

- 気づき・疑問：
  Terraformを使うことで、複数のAWSサービスをまとめて構築できた。また、planで構築前に変更内容を確認できる点が便利だと感じた。

## 宿題

- どこまで進んだか：基礎

- やったこと：
  AWSの環境構築、Terraformによるチャットボットのデプロイ、ログイン認証、回答生成、未認証アクセスの確認、ログ取得、費用試算を行った。

- 基礎の記録：

  **動作**

  「桃太郎の話を3行で教えて」と質問し、回答が得られることを確認した。

  - モデル：Amazon Nova Lite
  - 実行日時：2026/12/06 05:13 UTC
  - 入力：11 tokens
  - 出力：78 tokens
  - Lambda実行時間：3018.85 ms
  - 最大メモリ使用量：90 MB

  **公開範囲**

  ログイン画面はインターネットに公開されているが、チャットAPIの利用にはCognitoによる認証が必要となる。未認証のAPIアクセスはHTTP 401で拒否された。ユーザー登録は管理者に限定されている。別ブラウザでの未ログイン確認。

  **構成**

  - CloudFront：Web画面の配信
  - S3：フロントエンドの保存
  - Cognito：ユーザー認証
  - API Gateway：APIの公開と認証
  - Lambda：リクエスト処理
  - Bedrock：LLMによる回答生成
  - CloudWatch Logs：ログの記録
  - IAM：アクセス権限の管理
  - Terraform：インフラ構築・状態管理

  **月額試算**

  100人が1日10回、月20日利用すると仮定する。月間リクエスト数は20,000回となる。

  Nova Liteの参考単価を入力0.06 USD、出力0.24 USD（それぞれ100万トークン当たり）とすると、

  20,000 × (11 × 0.06 + 78 × 0.24) / 1,000,000

  = 0.3876 USD/月

  Lambdaは約0.15 USD、API Gatewayは約0.07 USDと試算した。主要3サービスの合計は約0.60 USD/月となる。

  参考単価による概算であり、その他のAWSサービスの費用や無料利用枠は含めていない。

  料金確認先：https://aws.amazon.com/bedrock/pricing/

- AI ツールを使った箇所と、自分で確かめた範囲：
  ChatGPTを使って作業手順の整理、planの確認、ログの解釈、費用試算を行った。コマンドの実行、ログイン、回答生成、未認証アクセスの拒否、ログ取得は自分で確認した。

- 気づき・疑問：
  LLMアプリケーションの運用には、モデルだけでなく認証や権限管理、ログ監視、費用管理も重要だと分かった。また、桃太郎の回答には「魔法の種」という誤った内容が含まれていたため、システムの動作と回答品質は分けて評価する必要があると感じた。

## 片付け

- 片付けの状況：済
- `terraform destroy` の最後の行：
  Destroy complete! Resources: 36 destroyed.
- state 用のバケットの削除：
  バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。
