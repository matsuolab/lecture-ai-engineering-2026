# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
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
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::801829805030:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }

  # aws_lambda_permission.api_gateway will be created
  + resource "aws_lambda_permission" "api_gateway" {
      + action              = "lambda:InvokeFunction"
      + function_name       = "simplechat-chat"
      + id                  = (known after apply)
      + principal           = "apigateway.amazonaws.com"
      + region              = "us-east-1"
      + source_arn          = (known after apply)
      + statement_id        = "AllowAPIGatewayInvoke"
      + statement_id_prefix = (known after apply)
    }

  # aws_s3_bucket.website will be created
  + resource "aws_s3_bucket" "website" {
      + acceleration_status         = (known after apply)
      + acl                         = (known after apply)
      + arn                         = (known after apply)
      + bucket                      = (known after apply)
      + bucket_domain_name          = (known after apply)
      + bucket_namespace            = (known after apply)
      + bucket_prefix               = "simplechat-web-"
      + bucket_region               = (known after apply)
      + bucket_regional_domain_name = (known after apply)
      + force_destroy               = true
      + hosted_zone_id              = (known after apply)
      + id                          = (known after apply)
      + object_lock_enabled         = (known after apply)
      + policy                      = (known after apply)
      + region                      = "us-east-1"
      + request_payer               = (known after apply)
      + tags_all                    = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + website_domain              = (known after apply)
      + website_endpoint            = (known after apply)

      + cors_rule (known after apply)

      + grant (known after apply)

      + lifecycle_rule (known after apply)

      + logging (known after apply)

      + object_lock_configuration (known after apply)

      + replication_configuration (known after apply)

      + server_side_encryption_configuration (known after apply)

      + versioning (known after apply)

      + website (known after apply)
    }

  # aws_s3_bucket_cors_configuration.website will be created
  + resource "aws_s3_bucket_cors_configuration" "website" {
      + bucket = (known after apply)
      + id     = (known after apply)
      + region = "us-east-1"

      + cors_rule {
          + allowed_headers = [
              + "*",
            ]
          + allowed_methods = [
              + "GET",
              + "HEAD",
            ]
          + allowed_origins = [
              + "*",
            ]
          + expose_headers  = []
            id              = null
          + max_age_seconds = 3000
        }
    }

  # aws_s3_bucket_policy.website will be created
  + resource "aws_s3_bucket_policy" "website" {
      + bucket = (known after apply)
      + id     = (known after apply)
      + policy = (known after apply)
      + region = "us-east-1"
    }

  # aws_s3_bucket_public_access_block.website will be created
  + resource "aws_s3_bucket_public_access_block" "website" {
      + block_public_acls       = true
      + block_public_policy     = true
      + bucket                  = (known after apply)
      + id                      = (known after apply)
      + ignore_public_acls      = true
      + region                  = "us-east-1"
      + restrict_public_buckets = true
    }

  # aws_s3_object.config_js will be created
  + resource "aws_s3_object" "config_js" {
      + acl                    = (known after apply)
      + arn                    = (known after apply)
      + bucket                 = (known after apply)
      + bucket_key_enabled     = (known after apply)
      + cache_control          = "no-cache"
      + checksum_crc32         = (known after apply)
      + checksum_crc32c        = (known after apply)
      + checksum_crc64nvme     = (known after apply)
      + checksum_sha1          = (known after apply)
      + checksum_sha256        = (known after apply)
      + content                = (known after apply)
      + content_type           = "application/javascript"
      + etag                   = (known after apply)
      + force_destroy          = false
      + id                     = (known after apply)
      + key                    = "config.js"
      + kms_key_id             = (known after apply)
      + region                 = "us-east-1"
      + server_side_encryption = (known after apply)
      + storage_class          = (known after apply)
      + tags_all               = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + version_id             = (known after apply)
    }

  # aws_s3_object.frontend["assets/index-CcxwEGk7.css"] will be created
  + resource "aws_s3_object" "frontend" {
      + acl                    = (known after apply)
      + arn                    = (known after apply)
      + bucket                 = (known after apply)
      + bucket_key_enabled     = (known after apply)
      + checksum_crc32         = (known after apply)
      + checksum_crc32c        = (known after apply)
      + checksum_crc64nvme     = (known after apply)
      + checksum_sha1          = (known after apply)
      + checksum_sha256        = (known after apply)
      + content_type           = "text/css"
      + etag                   = "af67ed714e0704e97e2ef2475b40ab1b"
      + force_destroy          = false
      + id                     = (known after apply)
      + key                    = "assets/index-CcxwEGk7.css"
      + kms_key_id             = (known after apply)
      + region                 = "us-east-1"
      + server_side_encryption = (known after apply)
      + source                 = "./../frontend/build/assets/index-CcxwEGk7.css"
      + storage_class          = (known after apply)
      + tags_all               = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + version_id             = (known after apply)
    }

  # aws_s3_object.frontend["assets/index-Y9S7VBKr.js"] will be created
  + resource "aws_s3_object" "frontend" {
      + acl                    = (known after apply)
      + arn                    = (known after apply)
      + bucket                 = (known after apply)
      + bucket_key_enabled     = (known after apply)
      + checksum_crc32         = (known after apply)
      + checksum_crc32c        = (known after apply)
      + checksum_crc64nvme     = (known after apply)
      + checksum_sha1          = (known after apply)
      + checksum_sha256        = (known after apply)
      + content_type           = "application/javascript"
      + etag                   = "799bd69ef2ea4fdfcf849ec9ffedbb96"
      + force_destroy          = false
      + id                     = (known after apply)
      + key                    = "assets/index-Y9S7VBKr.js"
      + kms_key_id             = (known after apply)
      + region                 = "us-east-1"
      + server_side_encryption = (known after apply)
      + source                 = "./../frontend/build/assets/index-Y9S7VBKr.js"
      + storage_class          = (known after apply)
      + tags_all               = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + version_id             = (known after apply)
    }

  # aws_s3_object.index_html will be created
  + resource "aws_s3_object" "index_html" {
      + acl                    = (known after apply)
      + arn                    = (known after apply)
      + bucket                 = (known after apply)
      + bucket_key_enabled     = (known after apply)
      + cache_control          = "no-cache"
      + checksum_crc32         = (known after apply)
      + checksum_crc32c        = (known after apply)
      + checksum_crc64nvme     = (known after apply)
      + checksum_sha1          = (known after apply)
      + checksum_sha256        = (known after apply)
      + content                = <<-EOT
            <!DOCTYPE html>
            <html lang="ja">
              <head>
                <meta charset="utf-8" />
                <meta name="viewport" content="width=device-width, initial-scale=1" />
                <meta name="theme-color" content="#000000" />
                <meta
                  name="description"
                  content="Amazon Bedrock を使用したチャットボットアプリケーション"
                />
                <title>Bedrock チャットボット</title>
                <!-- デプロイ時に、Terraform がここに config.js（API の URL など）を読み込むタグを差し込む -->
                <script type="module" crossorigin src="/assets/index-Y9S7VBKr.js"></script>
                <link rel="stylesheet" crossorigin href="/assets/index-CcxwEGk7.css">
              <script src="/config.js"></script></head>
              <body>
                <noscript>このアプリを実行するには、JavaScriptを有効にする必要があります。</noscript>
                <div id="root"></div>
              </body>
            </html>
        EOT
      + content_type           = "text/html"
      + etag                   = (known after apply)
      + force_destroy          = false
      + id                     = (known after apply)
      + key                    = "index.html"
      + kms_key_id             = (known after apply)
      + region                 = "us-east-1"
      + server_side_encryption = (known after apply)
      + storage_class          = (known after apply)
      + tags_all               = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + version_id             = (known after apply)
    }
```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：EREVTFDV2CGAQ
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-02T13:20:33.835000+00:00 2026/12/02/[$LATEST]a76d20aff0c54e5eada6fa5bcb184d7d Using model: us.amazon.nova-lite-v1:0
2026-12-02T13:20:34.994000+00:00 2026/12/02/[$LATEST]a76d20aff0c54e5eada6fa5bcb184d7d Bedrock response: {"output": {"message": {"content": [{"text": "こんばんは！今日はどんなことを話したいですか？映画の感想、本の感想、お仕事の話題などなんでも構いませんよ。楽しい時間を過ごしましょう！"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 6, "outputTokens": 45, "totalTokens": 51, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-02T13:20:34.996000+00:00 2026/12/02/[$LATEST]a76d20aff0c54e5eada6fa5bcb184d7d REPORT RequestId: 2e44dce9-d0f0-44b6-ab7f-42dc01d44a34    Duration: 2956.09 ms    Billed Duration: 3249 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 292.62 ms
```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：Terraform の plan を保存し、適用して 36 個のリソースを作成した。出力でモデル ID と CloudFront ディストリビューション ID を確認した。
- 基礎の記録
  - 動作：初回デプロイの完了を確認した。ログイン前の API は HTTP 401 を返した。ログイン後に「こんばんは」と送信し、チャット画面に回答が表示されることを確認した。2026年12月2日 22:20:33〜34（日本時間）のログで、モデルは `us.amazon.nova-lite-v1:0`、入力 6・出力 45 トークン（計 51）、Lambda の実行時間は 2,956.09 ms（課金対象 3,249 ms）だった。
  - 公開範囲：設定上、CloudFront の画面は URL を知っていれば閲覧できる。配信用 S3 バケットはパブリックアクセスをブロックしている。API Gateway の `POST /chat` は Cognito のトークンを要求するため、未ログインでは質問を送れない。セルフサインアップは無効で、管理者が登録した利用者がログインできる。
  - 構成：CloudFront（`aws_cloudfront_distribution.website`）が非公開 S3（`aws_s3_bucket.website`）の画面を配信する。Cognito（`aws_cognito_user_pool.chatbot`）で認証し、API Gateway（`aws_api_gateway_rest_api.chatbot`）が Lambda（`aws_lambda_function.chat`）を呼び出す。Lambda は Bedrock の Nova Lite（設定値 `us.amazon.nova-lite-v1:0`）で回答を生成し、実行ログを CloudWatch Logs（`aws_cloudwatch_log_group.chat_lambda`）に記録する。Terraform の state は配信用とは別の S3 バケットに保存する。 
  - 月額試算：100 人 × 1 日 10 問 × 20 日で月 20,000 問と仮定した。今回の実測（1 問あたり入力 6・出力 45 トークン）を使い、Nova Lite の入力 100 万トークンあたり 0.06 USD、出力は 0.24 USD として、20,000 × (6 × 0.06 ＋ 45 × 0.24) ÷ 1,000,000 ＝ **月 0.2232 USD（約 0.22 USD）**。
  短い挨拶と同程度の質問を想定した、無料枠控除前の推論料。配信・API・関数実行・保存・ログの料金は別途。
- AI ツールを使った箇所と、自分で確かめた範囲：Codex を使って実行結果と設問を照合し、構成と試算を整理した。手元の実行で確認できた範囲は、初回の plan・apply・Terraform の出力と、未ログイン時の HTTP 401、ログイン後のチャット応答、Lambda のログまで。
- 気づき・疑問：会話履歴が入力に含まれるため、同じ質問数でも会話が長くなると推論料が増える。単発の質問と会話を続けた場合で、ログの入力トークン数がどの程度変わるか確かめたい。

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

- 片付けの状況：済
- `terraform destroy` の最後の行：`Destroy complete! Resources: 36 destroyed.`
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行）：`バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。`
