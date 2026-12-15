# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：  + resource "aws_lambda_function" "chat" {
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

```text

```

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-a007d94f8178d37cc687c8c52a"
- STEP 4 の `cloudfront_distribution_id`：E1ISPP79V13PO8
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：-H 'Content-Type: application/json' \
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）："/aws/lambda/$(terraform output -raw chat_lambda_function_name)" --since 10m \ction_name)" --since 10m \
  --filter-pattern '?"Using model" ?"Bedrock response" ?REPORT ?Switching'

```text

```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 
- やったこと： 
  - 演習の STEP 1〜6 を行い、simplechat を自分の AWS アカウント（us-east-1）にデプロイした
  - 公開 URL からログインして質問し、回答が返ることと、ログイン前の API が 401 になることを確かめた
  - Lambda のログから、モデル・トークン数・実行時間を確かめ、月額を試算した
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作
    - 時刻：2026-12-06 20:23（JST）
    - モデル：us.amazon.nova-lite-v1:0（ログに「Switching to the shared Bedrock role」の行は【あり／なし】）
    - トークン数：入力 6 / 出力 165（stopReason: end_turn）
    - 実行時間：Duration 3270 ms。初回だったため Init Duration 330 ms が加わり、課金は 3601 ms
    - メモリ：128 MB 中 90 MB 使用
  - 公開範囲
    - 画面（CloudFront の URL）：URL を知っていれば誰でも開けるが、ログインしないとチャットは使えない
    - API：Cognito のトークンがないと 401 が返る（curl で確認）。このとき Lambda は呼ばれない
    - サインアップ：画面に Create Account がなく、allowed_emails に書いたアドレスだけがログインできる
    - S3：public access block がすべて true で、直接は公開されていない。画面は CloudFront 経由でだけ配信される
  - 構成（terraform state list で確認）
    - 画面の配信：【aws_cloudfront_distribution.…】
    - 画面ファイルの保存：【aws_s3_bucket.website、aws_s3_object.…】
    - 認証：【aws_cognito_user_pool.…、aws_cognito_user.…】
    - API の入口：【aws_api_gateway_…】
    - アプリの処理：aws_lambda_function.chat
    - 回答の生成：【aws_iam_role_policy.chat_lambda_bedrock】（Bedrock を呼ぶ権限。モデル ID は Lambda の環境変数 MODEL_ID）
    - ログ：【aws_cloudwatch_log_group.…】
  - 月額試算（推論のみ）
    - 前提：利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回／月。1 回あたり入力 6・出力 165 トークン（STEP 5 のログの usage）
    - 単価：Nova Lite（us-east-1、On-Demand）入力 $【0.06】/100万トークン、出力 $【0.24】/100万トークン（Amazon Bedrock の料金ページで確認）
    - 計算：20,000 ×（6 × 0.06 + 165 × 0.24）÷ 1,000,000 ≒ 0.80 ドル／月
    - 含めていないもの：Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の料金。無料利用枠は差し引いていない

- AI ツールを使った箇所と、自分で確かめた範囲：
  - Claude に手順の進め方、エラー（allowed_account_ids の不一致）の原因の切り分け、ログの読み方、月額の計算式の当てはめを相談した
  - コマンドの実行と結果の確認（plan の件数、apply の結果、401 の応答、ログの値）は自分で行った。単価は料金ページで自分で確かめた
- 気づき・疑問：
  - 料金のほとんどは出力から来ている（出力は単価が入力の 4 倍で、量も多い）。費用を下げるには、maxTokens などで回答を短くするのが効きそう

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
