# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行： # aws_lambda_function.chat will be created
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
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text

```

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-e7b0ff6c17fabc1c803eec1574"
- STEP 4 の `cloudfront_distribution_id`："EAGQZZI07ZHYG"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：(aie2026-exercises) @Maki-Kato-0811 ➜ /workspaces/lecture-ai-engineering-2026/simplechat/terraform (lec07) $ curl -i -X POST "$(terraform output -raw chat_api_endpoint)" \
  -H 'Content-Type: application/json' \
  -d '{"message":"hello","conversationHistory":[]}'
HTTP/2 401 
content-type: application/json
content-length: 26
date: Tue, 01 Dec 2026 09:36:06 GMT
x-amz-apigw-id: Hsw5IGrWIAMEVog=
x-amzn-requestid: 75d7c427-12f7-4ed3-8038-b8a42f4cbfa0
access-control-allow-origin: *
access-control-allow-headers: Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token
x-amzn-errortype: UnauthorizedException
x-cache: Error from cloudfront
via: 1.1 709aea2345270d1139c14176dfc88a7a.cloudfront.net (CloudFront)
x-amz-cf-pop: SIN2-P7
x-amz-cf-id: 6zpq6kzDntMx923gaZOx_TnaseTANYTpjuEbc5YZul5PhMEJ7lZj4w==

- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：2026-12-01T09:35:45.377000+00:00 2026/12/01/[$LATEST]5b5661cd10e348d5848fe5f176fb3e37 Using model: us.amazon.nova-lite-v1:0
2026-12-01T09:35:46.128000+00:00 2026/12/01/[$LATEST]5b5661cd10e348d5848fe5f176fb3e37 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！お元気ですか？今日は何かお手伝いできることはありますか？質問があれば、いつでも聞いてくださいね。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 32, "totalTokens": 34, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-01T09:35:46.137000+00:00 2026/12/01/[$LATEST]5b5661cd10e348d5848fe5f176fb3e37 REPORT RequestId: e81015db-58e5-4ebe-9eb8-94655f1fc988    Duration: 2502.07 ms    Billed Duration: 2809 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 306.75 ms

```text


## 宿題
どこまで進んだか：基礎（デプロイ・画面での動作確認まで完了）

やったこと：setup-state-bucket.sh で state 用のバケットを作成し、画面をビルドした。terraform plan（36 追加）の内容を確認してから apply（36 作成）した。ログインなしで API が 401 になることを確認した。ログインした画面から「こんにちは」を送り、回答が返ることを確認した。Lambda のログからモデル・トークン数・実行時間を確認した。

### 基礎の記録

#### 動作

- 確認時刻：2026-12-01 09:35 UTC（日本時間 18:35）。API の確認は 09:36 UTC
- 使用モデル：us.amazon.nova-lite-v1:0
- 1 回あたりのトークン数：入力 2、出力 32（合計 34）。会話履歴のない 1 回目の値
- 実行時間：Bedrock の呼び出し約 0.75 秒、Duration 2,502 ms、課金時間 2,809 ms、Init 306.75 ms（コールドスタート）、メモリ 128 MB（最大使用 90 MB）
- 画面での確認：ログインして「こんにちは」を送信し、画面に回答が返った（ログの回答と同じ内容）
- 補足：ログの 1 件は curl より前に、認証を通過したリクエストで実行されたもの。ログインなしの curl は API Gateway で 401 となり、Lambda は呼ばれない
- 未確認：共有 Bedrock への切り替え（`Switching` の行の有無）

#### 公開範囲

| 画面・API・サインアップ | 場所 | 誰が使えるか | ログインしないとできないこと |
|---|---|---|---|
| 画面 | CloudFront で配信（URL は記載しない） | 招待されたメールアドレスの利用者 | 質問はできない（画面からログインが必要） |
| チャット API | `https://z5tslkxedf.execute-api.us-east-1.amazonaws.com/prod/chat`（POST） | Cognito のトークンを持つ利用者 | 不可。トークンなしは 401 |
| サインアップ | Cognito ユーザープール | 管理者が登録したアドレスのみ（`allowed_emails`） | 不可。画面に作成タブはない |

#### 構成

| 演習で作るアプリの役割 | 対応するリソース |
|---|---|
| 画面の配信（CDN） | `aws_cloudfront_distribution.website`、`aws_cloudfront_origin_access_control.website` |
| 画面ファイルの保存 | `aws_s3_bucket.website`、`aws_s3_object`、`aws_s3_bucket_policy.website` |
| 利用者の認証 | `aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed` |
| API の入口 | `aws_api_gateway_rest_api.chatbot`、`aws_api_gateway_method.chat_post`、`aws_api_gateway_authorizer.cognito`、`aws_api_gateway_stage.prod` |
| アプリの処理 | `aws_lambda_function.chat` |
| 回答の生成 | Bedrock の呼び出しを許可する `aws_iam_role_policy.chat_lambda_bedrock` |
| ログ | `aws_cloudwatch_log_group.chat_lambda` |

この表は apply の出力のリソース名から作りました。`terraform state list` の結果と照合して、必要なら直してください。

#### 月額試算

- 前提：利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回／月
- 単価（us.amazon.nova-lite-v1:0、us-east-1）：入力 $0.06、出力 $0.24（100 万トークンあたり）。第三者の料金情報サイトで確認。公式の料金ページでは未確認

| 項目 | 計算 | 月額（USD） |
|---|---|---|
| 推論（1 回完結。ログの値） | 20,000 ×（2 × 0.06 ＋ 32 × 0.24）／100 万 | 約 0.16 |
| 推論（会話を続ける想定。入力 1,000、出力 300 と仮定） | 20,000 ×（1,000 × 0.06 ＋ 300 × 0.24）／100 万 | 約 2.64 |
| Lambda | 2.809 秒 × 0.125 GB × 20,000 回 × $0.0000166667（リクエスト料金を含む） | 約 0.12 |
| API Gateway（REST） | 20,000 回 × $3.50／100 万 | 約 0.07 |
| CloudFront・S3・CloudWatch Logs | 通信量・保存量・ログ量が小さい | 未計算（数セント程度と見込む） |

- 合計（CloudFront・S3・CloudWatch Logs を除く、無料利用枠を引く前）：約 0.35 ～ 2.83 USD／月
- Lambda と API Gateway の単価は、料金ページでの確認が必要

#### AI ツールを使った箇所と、自分で確かめた範囲

AI ツール（Claude）に、answer.md の整理と月額計算の確認を依頼した。単価は AI が第三者サイトから取得したため、公式ページでの確認は未実施。plan・curl・ログの値は、ターミナルの出力と照らして自分で確かめた。画面での回答は、ブラウザで自分で確かめた。

#### 気づき・疑問

- ログインなしの curl は 401 で止まり、Lambda のログには出なかった。認証は API Gateway の段階で行われている。
- 1 回目の入力トークンが 2 と少ないのは、会話履歴が空だからで、会話が続くと入力が増えるので、推論の月額は入力側で大きく変わる。
- 初回の実行は Init 306 msを含む。2 回目以降の実行時間と比べたい。
- 共有 Bedrock に切り替わっていないかは、Switchingの行の有無で確かめる必要がある。
- 疑問：URL を知っていても、トークンがなければ API は使えない。画面に入れる人を Cognito の設定でどこまで絞れるのかを確かめたい。


## 片付け
 状況：片付け済み
- 削除の結果：Destroy complete! Resources: 36 destroyed.
- state 用バケット：delete-state-bucket.sh で削除（Versions 9 件、DeleteMarkers 4 件を含む）
- コンソールでの確認：S3・Lambda・API Gateway・Cognito・CloudWatch Logs（us-east-1）・CloudFront に残りがないことを確認しました
- Secrets Manager：未使用（発展1 は未実施です）