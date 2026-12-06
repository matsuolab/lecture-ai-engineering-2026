# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
- STEP 3 の plan の最後の行：
Plan: 36 to add, 0 to change, 0 to destroy.

- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：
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
      + source_code_hash               = "brxEawySDbKyPxuBaYHMWxOTTst568fAsfmeVyulcu0="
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
```

- STEP 4 の apply の最後の行：
- STEP 4 の `cloudfront_distribution_id`：
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
- STEP 4 の apply の最後の行：
website_bucket_name = "simplechat-web-4d3feff9ce7e816ef572cdfada"

- STEP 4 の `cloudfront_distribution_id`：
cloudfront_distribution_id = "E3C9I1HVPAOBQ2"

- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
HTTP/2 401 

- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：
2026-12-06T03:12:36.438000+00:00 2026/12/06/[$LATEST]3016fa82e99f4226a3b180623d5bb4a3 Using model: us.amazon.nova-lite-v1:0
2026-12-06T03:12:37.565000+00:00 2026/12/06/[$LATEST]3016fa82e99f4226a3b180623d5bb4a3 Bedrock response: {"output": {"message": {"content": [{"text": "おはようございます！今日も素敵な一日をお過ごしください。何か特別な計画や目標がありますか？それとも今日はゆっくりとした休日ですか？何かお手伝いできることがあれば、ぜひ教えてくださいね。また、おはようございますの挨拶を返すと、より一層気分が良くなりますよ。どうぞ、心地よい一日をお過ごしください！"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 94, "outputTokens": 99, "totalTokens": 193, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T03:12:37.579000+00:00 2026/12/06/[$LATEST]3016fa82e99f4226a3b180623d5bb4a3 REPORT RequestId: 5abbd8d2-fd61-44ed-ba9f-f73ba8aaa092    Duration: 2916.47 ms    Billed Duration: 3250 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 333.25 ms

```

- 気づき・疑問：AWSのAIモデルとして「Amazon Nova-Lite」が存在することを知りませんでした。


## 宿題

<!-- 基礎・実装・発展1・発展2のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：初回デプロイの完了と確認を行いました。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
動作
　時刻：2026-12-06T04:56:25.969000+00:00 
　使ったモデル：us.amazon.nova-lite-v1:0
　トークン数："inputTokens": 5, "outputTokens": 382, "totalTokens": 387
　実行時間：Duration: 5431.45 ms    Billed Duration: 5781 ms 
公開範囲
　使える人：kenken0401@gmail.com
　ログインしないと「simplechat-chat」が使えない
構成
　vscode ➜ /workspaces/aie-exercises/simplechat/terraform (lec07) $ terraform state list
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
　aws_cognito_user_pool_cl　ient.chatbot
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
月額試算
　１．1ヶ月の質問数：利用者100人✖︎1日20回✖︎20日=40,000回
　２．1回あたりの入力・出力のトークン数：入力トークン数300 出力トークン数600
　３．使ったモデルの入力・出力の単価：Amazon Nova Lite Price per 1M input tokens USD 0.06 Price per 1M output tokens USD 0.24
　４．推論の月額 = (API質問数40,000 ✖︎ 入力トークン数300 ✖︎ 入力単価0.06/1M) + (API質問数40,000 ✖︎ 出力トークン数600 ✖︎ 出力単価0.24/1M)：
　　　(12 ✖︎ 0.06) + (24 ✖︎ 0.24) = 0.72 + 5.76 = USD 6.48
- AI ツールを使った箇所と、自分で確かめた範囲：
　AIツールを使った箇所：AWSアクセスポータルへのアクセス
　自分で確かめたこと：使用モデルの入力・出力の単価
- 気づき・疑問：100万トークン当たりの金額設定のため、月額固定課金のものより従量課金の方が安くすむのかなと思いました。


### 実装 の記録

<!-- 実装に取り組んだ場合だけ書きます。 -->

- 変更したところと理由：
- plan の差分（最後の行と、変わるリソース）：
- 変更の前後の結果（同じ質問での違い）：
- 戻し方（実際に戻した場合はその結果）：

### 発展1 の記録

<!-- 発展1 に取り組んだ場合だけ書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：
- API の仕様（認証・リクエストとレスポンスの形）：
- API キーの渡し方：
- 観測した失敗と、その原因・修正の根拠：
- 動作の結果（Lambda のログなど）：

### 発展2 の記録

<!-- 発展2 に取り組んだ場合だけ書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます）。 -->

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

- 片付けの状況：後で行う（予定の時期：12/21）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
