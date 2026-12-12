# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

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

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-ef2f368788dda8ea738afe4a33"
- STEP 4 の `cloudfront_distribution_id`：cloudfront_distribution_id = "E39D5HS0OQ7S12"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
  --filter-pattern '?"Using model" ?"Bedrock response" ?REPORT'
2026-12-06T07:07:24.241000+00:00 2026/12/06/[$LATEST]d54089c2aa884332857bbfe387c67949 Using model: us.amazon.nova-lite-v1:0
2026-12-06T07:07:29.309000+00:00 2026/12/06/[$LATEST]d54089c2aa884332857bbfe387c67949 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！私はいろいろな質問に答えたり、情報を提供したり、さまざまなタスクをサポートしたりすることができます。具体的には：\n\n1. **情報提供**：一般的な知識、科学、技術、歴史、文化などについて情報を提供します。\n2. **質問への回答**：多岐にわたるトピックに関する質問に答えます。\n3. **文章作成**：エッセイ、レポート、物語、メールなどを作成します。\n4. **翻訳**：複数の言語間での文章の翻訳を行えます。\n5. **学習支援**：数学、物理、化学、言語学習など、勉強に関する質問や問題を解説します。\n6. **アドバイス**：生活のアドバイス、キャリア相談、技術的なヒントなどを提供します。\n7. **プログラミング**：コードの作成、デバッグ、アルゴリズムの説明などを行います。\n\n他にも色々なことができますので、何か特定の質問やリクエストがあれば、お気軽に教えてください！"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 6, "outputTokens": 232, "totalTokens": 238, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T07:07:29.320000+00:00 2026/12/06/[$LATEST]d54089c2aa884332857bbfe387c67949 REPORT RequestId: fad84edd-917b-4ebb-9e52-9e51612d5c9b    Duration: 7105.13 ms    Billed Duration: 7478 ms        Memory Size: 128 MB     Max Memory Used: 92 MB      Init Duration: 372.68 ms
```

- 気づき・疑問：アカウントのメールアドレスを小文字で記載して、ログイン時大文字にしたら入れなかった。大文字でもログインできるようにもできるか。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：基礎の記録
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
```text
動作　2026-12-06T07:07:24,Using model: us.amazon.nova-lite-v1:0, "inputTokens": 6, "outputTokens": 232, "totalTokens": 238, Duration: 7105.13 ms
公開範囲：私のメールアドレスのみ、ログインしないとAPIを呼んでもプログラムを実行できない

構成：
画面の配信（CDN）	Amazon CloudFront
data.aws_cloudfront_cache_policy.caching_optimized
data.aws_cloudfront_response_headers_policy.security_headers

API の入口	Amazon API Gateway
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

ログ	Amazon CloudWatch Logs
aws_cloudwatch_log_group.chat_lambda

利用者の認証	Amazon Cognito
aws_cognito_user.allowed[0]
aws_cognito_user_pool.chatbot
aws_cognito_user_pool_client.chatbot

回答の生成	Amazon Bedrock（Amazon Nova Lite）
aws_iam_role.chat_lambda
aws_iam_role_policy.chat_lambda_bedrock
aws_iam_role_policy_attachment.chat_lambda_basic

アプリの処理	AWS Lambda（Python）
aws_lambda_function.chat
aws_lambda_permission.api_gateway

画面ファイルの保存	Amazon S3
aws_s3_bucket.website
aws_s3_bucket_cors_configuration.website
aws_s3_bucket_policy.website
aws_s3_bucket_public_access_block.website
aws_s3_object.config_js
aws_s3_object.frontend["assets/index-CcxwEGk7.css"]
aws_s3_object.frontend["assets/index-Y9S7VBKr.js"]
aws_s3_object.index_html

試算：
1 か月の質問数：利用者 10 人 × 1 日 5 回 × 20 日 = 1,000 回
1 回あたりの入力・出力のトークン数："inputTokens": 6, "outputTokens": 232,
使ったモデル（terraform output model_id）の入力・出力の単価：
Amazon Nova 2 Lite	
Price per 1M　input tokens　	USD 0.30
Price per 1M output tokens　　USD 2.50

推論の月額 = 質問数 ×（入力トークン数 × 入力単価 ＋ 出力トークン数 × 出力単価）：
1000*(6*0.3+232*2.5)=581,800 USD

```

- AI ツールを使った箇所と、自分で確かめた範囲：AWS lambdaについてAIにたずねた
- 気づき・疑問：出力の値段が高く、作成者の側で出力トークンを減らす工夫をしないと使用量が予想以上に高くなるかもということに気づいた。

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
- `terraform destroy` の最後の行：Destroy complete! Resources: 36 destroyed.
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：codespaceをとじてしまい最初の実行結果が消えてしまいました
bash: ./simplechat/scripts/delete-state-bucket.sh: No such file or directory
