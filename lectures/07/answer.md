# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：  + website_bucket_name        = (known after apply)
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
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

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-cd0aab23b8cdfd7ab8ec48bb84"
　　　補足：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：cloudfront_distribution_id = "E3GL0DNCC52BLR"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
  --filter-pattern '?"Using model" ?"Bedrock response" ?REPORT'
2026-12-13T07:42:09.986000+00:00 2026/12/13/[$LATEST]1493e68869cb46d7b99d8fc6e21839d5 Using model: us.amazon.nova-lite-v1:0
2026-12-13T07:42:11.528000+00:00 2026/12/13/[$LATEST]1493e68869cb46d7b99d8fc6e21839d5 Bedrock response: {"output": {"message": {"content": [{"text": "もちろんです。\n\n英語で一般的な挨拶としては以下のようなものがあります：\n\n- **Hello!** - 一般的な挨拶で、朝から夜までいつでも使用できます。\n- **Hi!** - よりカジュアルな挨拶で、友人や知人との会話によく使われます。\n- **Good morning!** - 朝の挨拶に使用されます。\n- **Good afternoon!** - 午後の挨拶に使用されます。\n- **Good evening!** - 夜の挨拶に使用されます。\n- **How are you?** - 「お元気ですか？」という意味で、相手の調子を気遣うときに使われます。\n- **Nice to meet you!** - 「はじめまして！」という意味で、初めて会う人に使います。\n\nこれらの挨拶をぜひお試しください！"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 17, "outputTokens": 210, "totalTokens": 227, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-13T07:42:11.547000+00:00 2026/12/13/[$LATEST]1493e68869cb46d7b99d8fc6e21839d5 REPORT RequestId: 6e2deca4-d424-4e42-8133-e44df192a167    Duration: 3325.87 ms    Billed Duration: 3675 ms        Memory Size: 128 MB    Max Memory Used: 90 MB  Init Duration: 348.24 ms
```

- 気づき・疑問：
　　　　・別途チャットボットから返された回答がAWSの CloudWatch Logs に保存され、その情報をコマンド実行していくことで、ターミナルに取得することができた。
　　　　・STEP5の手順6では 　-H "Authorization: $ID_TOKEN"　をつけることでエラー回避できるようだ。(AIツールに相談した結果であり、現在は未検証です)


## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
　　動作：モデルは us.amazon.nova-lite-v1:0、入力17、出力210、合計227トークン。
　　　　　実行時間は3325.87ms、課金時間3675ms、最大メモリ90MB。
　　　　　英語の挨拶を質問し、日本語でその挨拶についての回答が返ってきた。
　　公開範囲：
　　　　　自身のメールアドレスのみで利用できるようになっている。
　　　　　ログインしないと、チャットボットへの質問と回答を得ることができない。
　　構成：
　　- 画面の配信（CDN）：aws_cloudfront_distribution.website
　　- 画面ファイルの保存：aws_s3_bucket.website
　　- 利用者の認証：aws_cognito_user_pool.chatbot、aws_cognito_user_pool_client.chatbot、　　aws_cognito_user.allowed[0]
　　- APIの入口：aws_api_gateway_rest_api.chatbot、aws_api_gateway_resource.chat、　　aws_api_gateway_method.chat_post、aws_api_gateway_integration.chat_post、　　aws_api_gateway_authorizer.cognito、aws_api_gateway_deployment.chatbot、aws_api_gateway_stage.prod
　　- アプリの処理：aws_lambda_function.chat
　　- 回答の生成：aws_lambda_function.chatからAmazon Bedrockを呼び出し、aws_iam_role_policy.　　chat_lambda_bedrockで権限を付与
　　- ログ：aws_cloudwatch_log_group.chat_lambda

　　月額試算：
　　- 前提：利用者 1,000 人 × 1 日 3 回 × 20 日 = 60,000 回
　　- 1 回あたり：入力 17 トークン、出力 210 トークン
　　- モデル：us.amazon.nova-lite-v1:0
　　- Amazon Nova Lite の単価：
　　  - 入力 $0.06 / 1M トークン
　　  - 出力 $0.24 / 1M トークン
　　- 推論の月額：
　　  - 入力：60,000 × 17 ÷ 1,000,000 × $0.06 = $0.0612
　　  - 出力：60,000 × 210 ÷ 1,000,000 × $0.24 = $3.024
　　  - 合計：$3.0852 ≒ $3.09 / 月


- AI ツールを使った箇所と、自分で確かめた範囲：
　　・演習を実施し、codespaceを一旦停止して、再度実行し直した際に、plan作成でエラーが発生したため、AIツールでエラー内容を確認をして、tarraform.tfvarsが初期化されていることが分かり、再度id、メールを更新したこと。
　　・上記、基礎の記録にある構成の回答はAIツールを使用した。terraform state listの一覧を取得して、その情報をツールに渡して、構成と紐づけてもらっている。

　　・上記、基礎の記録にある月額試算の回答はAIツールを使用した。想定の利用人数を記載して、
　　　後は、usegeのログや単価、AWS料金ページはAIツールに調査してもらい、月額算出までしてもらった。

- 気づき・疑問：
　　・人の力で実行結果の情報を読み解くのは難しい。
　　　どこに何が記載されているか分かる場合はそうでもないが、実際に多量のコマンド実行結果が返された場合、
　　　AIツールによって読み取ってもらうことも必要と感じた。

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

- 片付けの状況：済 / 後で行う（予定の時期：　　）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
