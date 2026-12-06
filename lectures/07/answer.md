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
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }

```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：E3M3VU6LICMI6Z
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-06T02:34:07.821000+00:00 2026/12/06/[$LATEST]0536fb417ca64bd0b12f5798f54e03d3 Using model: us.amazon.nova-lite-v1:0
2026-12-06T02:34:10.868000+00:00 2026/12/06/[$LATEST]0536fb417ca64bd0b12f5798f54e03d3 Bedrock response: {"output": {"message": {"content": [{"text": "Hello! How can I assist you today? If you have any questions or need information on a particular topic, feel free to let me know. Whether it's about science, technology, history, or something else, I'm here to help."}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 1, "outputTokens": 52, "totalTokens": 53, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T02:34:10.882000+00:00 2026/12/06/[$LATEST]0536fb417ca64bd0b12f5798f54e03d3 REPORT RequestId: b50ed23a-a678-43a8-b7f4-3d6767f115ac    Duration: 4865.95 ms    Billed Duration: 5204 ms        Memory Size: 128 MB     Max Memory Used: 92 MB  Init Duration: 337.96 ms
```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：
  - simplechat を Terraform で us-east-1 にデプロイした（plan で 36 個の作成だけであることを確かめてから apply）
  - 画面からログインし、`hello` を送って回答が返ることを確かめた。ログインせずに `curl` で API を呼び、401 が返ることを確かめた
  - CloudWatch Logs で Lambda のログを確かめた
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作（演習の STEP 5 のログより）
    - 時刻：2026-12-06T02:34:07Z（日本時間 11:34）
    - 使ったモデル：`us.amazon.nova-lite-v1:0`
    - トークン数：入力 1、出力 52、合計 53
    - 実行時間：`Duration` 4865.95 ms（課金 5204 ms）。うち起動の時間（コールドスタート）`Init Duration` 337.96 ms。ログの時刻の差から、Bedrock の応答を待っていた時間は約 3.0 秒
    - メモリ：128 MB のうち 92 MB を使用
  - 公開範囲
    - 画面の URL（CloudFront）：URL を知っていれば誰でも画面を開ける。ただし、ログインしないとチャットは使えない
    - サインアップ：誰もできない。Cognito で管理者だけがユーザーを作れる設定（`allow_admin_create_user_only = true`）で、Terraform が `allowed_emails` のアドレスのユーザーだけを作る
    - API：Cognito のトークンが必要。トークンなしで呼ぶと、API Gateway が 401 を返し、Lambda は呼ばれない（ログにも出ない）
    - 画面ファイルの S3：直接は公開されていない（パブリックアクセスをブロック）。CloudFront からだけ読める（Origin Access Control）
  - 構成（`terraform state list` より。`data.` で始まる読み取りだけのものは除く）

    | 役割 | 主なリソース |
    |---|---|
    | 画面の配信（CDN） | `aws_cloudfront_distribution.website`、`aws_cloudfront_origin_access_control.website` |
    | 画面ファイルの保存 | `aws_s3_bucket.website`（とポリシー・アクセスブロック・CORS）、`aws_s3_object.frontend[...]`・`index_html`・`config_js` |
    | 利用者の認証 | `aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed[0]` |
    | API の入口 | `aws_api_gateway_rest_api.chatbot`、`aws_api_gateway_authorizer.cognito`、`aws_api_gateway_method.chat_post`、`aws_api_gateway_stage.prod` など |
    | アプリの処理 | `aws_lambda_function.chat`、`aws_lambda_permission.api_gateway`、`aws_iam_role.chat_lambda` |
    | 回答の生成（Bedrock を呼ぶ権限） | `aws_iam_role_policy.chat_lambda_bedrock` |
    | ログ | `aws_cloudwatch_log_group.chat_lambda` |

  - 月額試算
    - 質問数：（要記入）回／月（例：利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回）
    - 1 回あたりのトークン数：入力（要記入）、出力（要記入）（実測は `hello` で入力 1・出力 52。実際の質問の長さと、会話の履歴が入力に足されることを考えて決める）
    - 単価（Nova Lite、us-east-1、オンデマンド）：入力（要記入）ドル／100 万トークン、出力（要記入）ドル／100 万トークン（Bedrock の料金ページで確認）
    - 推論の月額 = 質問数 ×（入力トークン数 × 入力単価 ＋ 出力トークン数 × 出力単価）=（要記入）
    - Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の料金は、この試算に含めていない
- AI ツールを使った箇所と、自分で確かめた範囲：
  - コマンドは基本的に自分でターミナルに打って理解した。
  - Claude Code に、npm・`terraform.tfvars`・Lambda のコードのハッシュ（`source_code_hash`）・`terraform init` のエラーの意味・Lambda のログの見方を説明してもらった
  - 演習欄は自分で貼ったものを、Claude Code が problem.md の指示どおりの形に整えた（plan の最後の行・リソース数・ログは、Claude Code もコマンドで確認した）
  - 宿題欄の「やったこと」「動作」「公開範囲」「構成」は、Claude Code が `terraform state list`・ログ・Terraform のファイルをもとに下書きした
  - 自分で確かめた範囲：AWS へのログイン、plan・apply・`curl`・ログのコマンドの実行と結果、画面でのログインと質問、月額試算の前提と計算
- 気づき・疑問：
  - terraformのGUIを操作する必要がない便利さ。
  - AWSにはMCPが用意されていて、Claudeと接続して開発できること。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：
- plan の差分（最後の行と、変わるリソース）：
- 変更の前後の結果（同じ質問での違い）：
- 戻し方と、戻した結果　 ：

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
