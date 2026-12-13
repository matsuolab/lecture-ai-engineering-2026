# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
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

```text

```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`： "E3JAAJN2GK0PJJ"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：Using model: us.amazon.nova-lite-v1:0
Bedrock response: {"output": {"message": {"content": [{"text": "申し訳ありませんが、私はリアルタイムの情報にアクセスできないため、今日の天気について具体的な情報を提供できません。天気を確認するには、お住まいの地域の天気予報ウェブサイト、スマートフォンの天気アプリ、または地元のラジオ・テレビの天気予報をご覧いただくことをお勧めします。\n\n一般的な方法として：\n1. スマートフォンの天気アプリを開く。\n2. インターネットで「[お住まいの地域] 天気」と検索する。\n3. 地元のラジオやテレビの天気予報をチェックする。\n\nこれらの方法を使えば、最新の天気情報を得ることができます。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 7, "outputTokens": 145, "totalTokens": 152, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
REPORT RequestId: af86822d-097d-4b2b-9c9c-7d8ae7100bfd Duration: 2995.72 ms     Billed Duration: 3352 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 355.80 ms
```text

```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
動作：
時刻：2026-12-13T02:08:13(UTC)、使ったモデル：us.amazon.nova-lite-v1:0、トークン数：入力トークン数=11,出力トークン数=337,合計トークン数=348、実行時間：4001.69 ms
公開範囲：
画面を開いてログインしている状態で質問を入力すれば、回答が返ってくるが、ログインしていない状態では、認証エラーとなり回答が返ってこない。allowed_emailsで設定した以外のメールアドレスではサインアップもログインもできない状態となっている。allowed_emailsで設定するメールアドレスを変更することでサインアップする人の範囲を設定することができる。
構成：
画面の配信|Amazon CloudFront|Web画面を利用者に配信する。
画面ファイルの保存|Amazon S3|HTML、JavaScript、CSSなどのフロントエンドファイルを保存する。
利用者の認証|Amazon Cognito|ユーザー情報を管理し、利用者の認証を行う。
APIの入口|Amazon API Gateway|利用者からのチャットリクエストを受け付け、認証後にバックエンドへ連携する。
アプリの処理|AWS Lambda|チャットメッセージを受け取り、AIモデルへの問い合わせなどの処理を行う。
回答の生成|Amazon Bedrock|AIモデルを利用してユーザーへの回答を生成する。
ログ管理|Amazon CloudWatch Logs|Lambdaの実行ログを保存し、アプリケーションの動作確認やエラー調査に利用する。
月額試算：
1 か月の質問数を10名のプロジェクトメンバーが利用するとして以下のように仮定する
利用者 10 人 × 1 日 50 回 × 20 日 = 10,000 回
1 回あたりの入力トークン数を50、出力のトークン数を300とする。
amazon nova lite 1.0の料金はAmazon Bedrock 料金ページによれば、100万トークンあたり、入力$0.06 / 出力$0.24とされていることから、
推論の月額=10,000*(50*0.06+300*0.24)/1,000,000=$0.75
- AI ツールを使った箇所と、自分で確かめた範囲：構成についてchatGPTを使って整理した。
- 気づき・疑問：AWSの利用の構成そのものは理解できるものの、具体的なアプリのデプロイについて理解するのが難しかった。推論に必要な料金はモデルがそれほど高度ではないということもあって意外と安いと感じた。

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
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
バケット simplechat-tfstate-*********-us-east-1 を削除しました。


（ログ）terraform state listの出力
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