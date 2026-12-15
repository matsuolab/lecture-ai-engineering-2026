# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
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
```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`："E2KO3SYP75OW37"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-06T18:03:20.780000+00:00 2026/12/06/[$LATEST]0e6e33875dcb4125bb480663ca4a9eb9 Using model: us.amazon.nova-lite-v1:0
2026-12-06T18:03:25.442000+00:00 2026/12/06/[$LATEST]0e6e33875dcb4125bb480663ca4a9eb9 Bedrock response: {"output": {"message": {"content": [{"text": "「LLM」は、様々な分野で異なる意味を持つ頭字語です。以下に、いくつかの一般的な意味を示します：\n\n1. **Large Language Model（大規模言語モデル）**：\n   - 機械学習と自然言語処理（NLP）を組み合わせたモデルで、大量のテキストデータを使ってトレーニングされています。この種のモデルは、テキスト生成、翻訳、質問応答など、多岐にわたる自然言語処理タスクに使用されます。有名な例にはOpenAIのGPTシリーズ（例：GPT-3、GPT-4）があります。\n\n2. **Local Longitudinal Model（局所縦断モデル）**：\n   - 主に交通工学や都市計画で使用され、特定の道路セグメントや地域における交通フローや車両の挙動をモデル化するために使われます。\n\n3. **Learning Management System（学習管理システム）**：\n   - 教育やトレーニングの管理、配信、記録のためのソフトウェアプラットフォームです。\n\n4. **Master of Laws（法学修士）**：\n   - 法学の分野で、通常は法律実務家が法律の専門知識を深めるために取得する学位です。\n\nこれらのいずれの意味が適切かは、文脈によって異なります。文脈が明確でない場合、具体的な説明や追加の情報があれば、より正確な解釈を提供できるでしょう。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 6, "outputTokens": 317, "totalTokens": 323, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T18:03:25.460000+00:00 2026/12/06/[$LATEST]0e6e33875dcb4125bb480663ca4a9eb9 REPORT RequestId: a84594f0-b94b-4ef6-9190-a793753280d0       Duration: 6645.95 ms    Billed Duration: 7021 ms        Memory Size: 128 MB     Max Memory Used: 92 MB  Init Duration: 374.77 ms
```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：質問して、ログを記録した
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
動作:時刻2026/12/06, 
使ったモデル: us.amazon.nova-lite-v1:0
トークン数:"inputTokens": 6, "outputTokens": 317, "totalTokens": 323
実行時間:6645.95 ms
公開範囲:使えるのは自分のメールアカウントだけ,ログインしないと401を返す
構成:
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
月額試算:
1か月質問数:利用者1人×1日10回×20日=200
トークン数:"inputTokens": 6, "outputTokens": 317
input USD 0.198 output USD 1.6555
(6*0.198 + 317 * 1.6555) * 200 =  $105196.3
- AI ツールを使った箇所と、自分で確かめた範囲：自分で全部入力して確かめた
- 気づき・疑問：ブラウザで作れるとチャットがとてもやりやすい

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
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-ACCOUNT_ID-us-east-1 を削除しました。
