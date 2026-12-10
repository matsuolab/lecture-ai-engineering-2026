
# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：`Plan: 36 to add, 0 to change, 0 to destroy.`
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

- STEP 4 の apply の最後の行：`Apply complete! Resources: 36 added, 0 changed, 0 destroyed.`
  - （再適用）`allowed_emails` 修正後：`Apply complete! Resources: 1 added, 0 changed, 1 destroyed.`
- STEP 4 の `cloudfront_distribution_id`：`E16W6F1HWINN0Y`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`（`x-amzn-errortype: UnauthorizedException`）
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
※ Bedrock response の回答本文（text）は長いため「…」で省略。それ以外はコマンドの出力のまま。
2026-12-06T07:54:06.891000+00:00 2026/12/06/[$LATEST]325b7c162a1244dab41bb9df425d1379 Using model: us.amazon.nova-lite-v1:0
2026-12-06T07:54:08.714000+00:00 2026/12/06/[$LATEST]325b7c162a1244dab41bb9df425d1379 Bedrock response: {"output": {"message": {"content": [{"text": "「Lora（ローラ）」という言葉は、…"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 5, "outputTokens": 287, "totalTokens": 292, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T07:54:08.733000+00:00 2026/12/06/[$LATEST]325b7c162a1244dab41bb9df425d1379 REPORT RequestId: 7cfa2766-8846-422f-85ef-e9d15db98c81       Duration: 3576.41 ms    Billed Duration: 3920 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 342.77 ms
2026-12-06T07:54:30.204000+00:00 2026/12/06/[$LATEST]325b7c162a1244dab41bb9df425d1379 Using model: us.amazon.nova-lite-v1:0
2026-12-06T07:54:32.011000+00:00 2026/12/06/[$LATEST]325b7c162a1244dab41bb9df425d1379 Bedrock response: {"output": {"message": {"content": [{"text": "もちろんです。…"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 301, "outputTokens": 359, "totalTokens": 660, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T07:54:32.032000+00:00 2026/12/06/[$LATEST]325b7c162a1244dab41bb9df425d1379 REPORT RequestId: bdcd0e24-ea3a-49cf-83e5-099fd8c745e9       Duration: 1828.60 ms    Billed Duration: 1829 ms        Memory Size: 128 MB     Max Memory Used: 90 MB
2026-12-06T07:54:48.129000+00:00 2026/12/06/[$LATEST]325b7c162a1244dab41bb9df425d1379 Using model: us.amazon.nova-lite-v1:0
2026-12-06T07:54:50.195000+00:00 2026/12/06/[$LATEST]325b7c162a1244dab41bb9df425d1379 Bedrock response: {"output": {"message": {"content": [{"text": "わかりました。…"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 666, "outputTokens": 456, "totalTokens": 1122, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T07:54:50.212000+00:00 2026/12/06/[$LATEST]325b7c162a1244dab41bb9df425d1379 REPORT RequestId: 54f54572-a34b-4045-adcc-397e8abd81d7       Duration: 2083.90 ms    Billed Duration: 2084 ms        Memory Size: 128 MB     Max Memory Used: 90 MB
2026-12-06T07:54:58.878000+00:00 2026/12/06/[$LATEST]325b7c162a1244dab41bb9df425d1379 Using model: us.amazon.nova-lite-v1:0
2026-12-06T07:55:01.223000+00:00 2026/12/06/[$LATEST]325b7c162a1244dab41bb9df425d1379 Bedrock response: {"output": {"message": {"content": [{"text": "了解しました。…"}], "role": "assistant"}}, "stopReason": "max_tokens", "usage": {"inputTokens": 1127, "outputTokens": 512, "totalTokens": 1639, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T07:55:01.232000+00:00 2026/12/06/[$LATEST]325b7c162a1244dab41bb9df425d1379 REPORT RequestId: 9ea8ecc8-c14a-4f49-aa8f-8e741a2ec789       Duration: 2354.74 ms    Billed Duration: 2355 ms        Memory Size: 128 MB     Max Memory Used: 90 MB
```

- 気づき・疑問：
  - `Switching to the shared Bedrock role` の行が出ていないので、共有ではなく自分のアカウントの Bedrock で応答している。
  - 401 の応答ヘッダーに `x-amzn-errortype: UnauthorizedException` があり、API Gateway の Cognito オーソライザーで止まっている（Lambda は呼ばれず、ログにも出ない）。`via: ... cloudfront.net` が付いており、API Gateway（エッジ最適化）も CloudFront を経由していた。
  - 4 回目の応答は `stopReason: max_tokens`（出力 512 トークン）で、回答が途中で切れた。生成上限が 512 であることがログから分かった。
  - 入力トークンが 5 → 301 → 666 → 1127 と増えた。会話履歴を毎回すべて送っているためで、会話が続くほど費用と待ち時間が増える。
  - 1 回目だけ `Init Duration: 342.77 ms` が付き、Duration も 3.5 秒と長かった（コールドスタート）。2 回目以降は 1.8〜2.4 秒。
  - 「Lora」について質問したところ、LoRa（無線通信）の説明に加え、実在が確認できない人物名・意味を並べた回答が返った。小さいモデルでは、もっともらしい誤情報に注意が必要。
  - つまずきと対処（詳細は宿題欄）：SSO プロファイル名の設定ミス、`terraform.tfvars` の重複行、`allowed_emails` の書き間違いによるログイン不可。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：
  - 演習の STEP 1〜5 を実施し、初回デプロイ、ログイン、質問と回答、ログイン前の API の 401、Lambda のログを確認した。
  - 途中で次のつまずきがあり、原因を切り分けて直した。
    1. `aws configure sso` を実行しておらず、`The config profile ... could not be found`。設定時に入力が 1 つずれて、出力形式（output）にスタート URL が入り `Unknown output type` になったため、`aws configure set output json` で直した。
    2. `terraform.tfvars` の書き換えで `allowed_account_ids` が 2 行になり、`Attribute redefined`。重複行を削除した。
    3. 招待メールが届かず、ログインもできなかった。`list-users` と `admin-get-user` で登録内容を確かめたところ、`allowed_emails` に書いたアドレスが `<` `>` で囲まれたままになっていた。山かっこを外し、plan で `aws_cognito_user` の置き換え（1 to add, 1 to destroy）だけであることを確かめてから apply した。
    4. 原因が分かるまでに `admin-set-user-password` を試した際、パスワードポリシー（英大文字が必要）の違反や、作業ディレクトリ違いで `user_pool_id` が空になる失敗があった。また、画面からのログイン失敗が続き `Password attempts exceeded`（一時ロック）になった。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作：2026-12-06 07:54〜07:55（UTC）に 4 回質問。モデルは `us.amazon.nova-lite-v1:0`。トークン数は入力 5〜1127、出力 287〜512。実行時間は 1.8〜3.6 秒（初回はコールドスタートで Init 343ms）。メモリは 128MB 中 90MB。
  - 公開範囲：
    - 画面の URL（CloudFront）：URL を知っていれば誰でも開けるが、ログインしないとチャットは使えない。
    - API（API Gateway）：Cognito のトークンがないと 401 で拒否される（curl で確認）。
    - サインアップ：画面に Create Account がなく、`allowed_emails` に書いたアドレスだけが利用できる。
  - 構成（`terraform state list` で確認）：
    - 画面の配信：`aws_cloudfront_distribution.website`
    - 画面ファイルの保存：`aws_s3_bucket.website`、`aws_s3_object.frontend[...]`、`aws_s3_object.index_html`、`aws_s3_object.config_js`
    - 利用者の認証：`aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed[0]`、`aws_api_gateway_authorizer.cognito`
    - API の入口：`aws_api_gateway_rest_api.chatbot`、`aws_api_gateway_method.chat_post`、`aws_api_gateway_stage.prod`
    - アプリの処理：`aws_lambda_function.chat`
    - 回答の生成（Bedrock を呼ぶ権限）：`aws_iam_role_policy.chat_lambda_bedrock`
    - ログ：`aws_cloudwatch_log_group.chat_lambda`
  - 月額試算（推論のみ）：
    - 質問数：100 人 × 1 日 10 回 × 20 日 = 20,000 回／月
    - 1 回あたりのトークン数：今回の 4 回の平均で、入力 約 525、出力 約 404
    - 単価（Nova Lite）：入力 $0.06、出力 $0.24（100 万トークンあたり）
    - 計算：20,000 ×（525 × 0.06 ＋ 404 × 0.24）÷ 1,000,000 ≒ 約 2.6 ドル／月
    - 会話が長くなると入力トークンが増えるので、この値より大きくなる。Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の料金は別にかかる。
- AI ツールを使った箇所と、自分で確かめた範囲：
  - Claude を使った箇所：エラーの原因の切り分け（プロファイル、tfvars の重複、ログインできない原因の調べ方）、plan の確認ポイントの整理、answer.md の下書き。
  - 自分で確かめた範囲：コマンドの実行と出力の確認、plan の件数と内容（作成のみ、権限の範囲）、画面でのログインと回答、curl の 401、ログの内容。
- 気づき・疑問：
  - plan を読んでから apply する流れのおかげで、メールアドレスの修正が `aws_cognito_user` の置き換えだけで済むことを、適用前に確かめられた。
  - Cognito の画面は、存在しないユーザーでも `Incorrect username or password.` を返すため、画面のメッセージだけでは原因が分からなかった。CLI で登録内容を直接見ることで切り分けられた。
  - 疑問：会話履歴を毎回すべて送る設計では、長い会話ほど費用と待ち時間が増える。実運用では、履歴の要約や件数の上限をどう決めるのがよいか。