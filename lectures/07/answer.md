# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.

Changes to Outputs:
  + api_gateway_url            = (known after apply)
  + aws_account_id             = "<ACCOUNT_ID>"
  + aws_region                 = "us-east-1"
  + chat_api_endpoint          = (known after apply)
  + chat_lambda_function_name  = "simplechat-chat"
  + cloudfront_distribution_id = (known after apply)
  + cloudfront_url             = (known after apply)
  + model_id                   = "us.amazon.nova-lite-v1:0"
  + user_pool_client_id        = (known after apply)
  + user_pool_id               = (known after apply)
  + website_bucket_name        = (known after apply)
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
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }

```text

```

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-50d65d70f1882cafb37ae155b1"
- STEP 4 の `cloudfront_distribution_id`：cloudfront_distribution_id = "E1PBP6H7104EBY"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text

```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 実装、発展１
- 基礎の記録（動作・公開範囲・構成・月額試算）：＜時刻＞2026-12-03T12:57:28.500000+00:00 2026/12/03/＜モデル＞ Using model: us.amazon.nova-lite-v1:0
Switching to the shared Bedrock role＜トークン数＞"usage": {"inputTokens": 2, "outputTokens": 31, "totalTokens": 33, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}＜実行時間＞Duration: 5879.07 ms
●公開範囲　画面の URL（CloudFront / S3）   CloudFront の URL（[https://d33caea6asqruy.cloudfront.net/](https://d33caea6asqruy.cloudfront.net/)）自体はインターネット経由でアクセスでき、ログイン画面（サインイン画面）が表示されます。ただし、チャット画面やチャット機能を使うには Cognito での認証が必要
サインアップ（新規ユーザー登録）誰でも画面から自由にセルフサインアップできるわけではなく、terraform.tfvars の allowed_emails に登録されたユーザー（管理者が Cognito ユーザープールに作成したユーザー）が対象
APIAPI Gateway 側で Cognito 認証（JWT / オーソライザー）がかかっており、有効な認証トークンがないと API は呼べない。
ログインしないと何ができないかチャット画面の利用（メッセージ送信・返信受信）ができず、API を叩いても認証エラーになり、Bedrock での推論も実行されない
●構成
画面配信（CDN・静的ファイル配置）

Amazon CloudFront：aws_cloudfront_distribution.website、aws_cloudfront_origin_access_control.website

Amazon S3：aws_s3_bucket.website、aws_s3_object.index_html、aws_s3_object.config_js、aws_s3_object.frontend["assets/index-CcxwEGk7.css"]、aws_s3_object.frontend["assets/index-Y9S7VBKr.js"]、バケットポリシー／CORS／パブリックアクセスブロック関連リソース

認証・ユーザー管理

Amazon Cognito：aws_cognito_user_pool.chatbot、aws_cognito_user_pool_client.chatbot、aws_cognito_user.allowed[0]

API 受け口

Amazon API Gateway：aws_api_gateway_rest_api.chatbot、aws_api_gateway_resource.chat、aws_api_gateway_method.chat_post、aws_api_gateway_integration.chat_post、aws_api_gateway_stage.prod、および options / root 用の method・integration・response 関連リソース

チャット処理・権限（IAM）・推論呼び出し

AWS Lambda：aws_lambda_function.chat、aws_lambda_permission.api_gateway

AWS IAM：aws_iam_role.chat_lambda、aws_iam_role_policy.chat_lambda_bedrock、aws_iam_role_policy_attachment.chat_lambda_basic

Amazon Bedrock：Terraform state 上の AWS リソースではなく、Lambda から推論 API（今回ログで確認した us.amazon.nova-lite-v1:0）を呼び出す連携先

ログ

Amazon CloudWatch：aws_cloudwatch_log_group.chat_lambda

●月額計算
　前提　モデル：us.amazon.nova-lite-v1:0（US クロスリージョン / US リージョン基準）   入力単価：$0.06 / 100万トークン（1トークンあたり $0.00000006）   出力単価：$0.24 / 100万トークン（1トークンあたり $0.00000024）   1 か月の質問数の仮定（例）：利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回1 回あたりのトークン数の仮定：先ほどログで確認した「こんにちは」1回分（入力 2 トークン、出力 31 トークン）を基準
●推論の月額　

1 回の質問あたりの推論コスト（無料枠含む）

入力：2 × $0.00000006 = $0.00000012

出力：31 × $0.00000024 = $0.00000744

合計：2 × ($0.06 / 1,000,000) + 31 × ($0.24 / 1,000,000) = $0.00000756 / 回

月 20,000 回の場合の推論月額

入力合計：20,000 × 2 = 40,000 トークン → 40,000 / 1,000,000 × $0.06 = $0.0024

出力合計：20,000 × 31 = 620,000 トークン → 620,000 / 1,000,000 × $0.24 = $0.1488

推論の月額合計：$0.0024 + $0.1488 = $0.1512（約 $0.15、1ドル=150円換算で約23円）

 AI ツールを使った箇所と、自分で確かめた範囲：月額計算と基礎の記録はAIを使った。そのほかは調べた
- 気づき・疑問：

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：モデルを変えた　理由は一番簡単に変更できそうだったから
- plan の差分（最後の行と、変わるリソース）：Changes to Outputs:
  ~ model_id                   = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
- 変更の前後の結果（同じ質問での違い）：質問「AWS Lambdaとは何ですか？3行で教えてください。」
  - 変更前（`us.amazon.nova-lite-v1:0`）：「AWS Lambdaは、サーバーレスコンピューティングサービスで〜（中略）〜簡単な方法を提供します。」（`inputTokens: 12`, `outputTokens: 98`, `totalTokens: 110`, `Duration: 5083.56 ms`）
  - 変更後（`us.amazon.nova-micro-v1:0`）：「AWS Lambdaは、コードを実行するためのイベント駆動型計算サービスです。〜（中略）〜バックエンド処理に適しています。」（`inputTokens: 13`, `outputTokens: 66`, `totalTokens: 79`, `Duration: 6189.91 ms`）
  - 違い：`nova-micro` の方が表現が簡潔で出力トークン数が少なく（98 → 66トークン）なった。実行時間は今回の試行では `nova-lite` の方が約1.1秒短かった。
- 戻し方と、戻した結果：`simplechat/terraform/terraform.tfvars` の `model_id` を `"us.amazon.nova-lite-v1:0"` に書き戻し、`terraform plan -out=day7.tfplan` と `terraform apply day7.tfplan` を実行した。結果は `Apply complete! Resources: 0 added, 1 changed, 0 destroyed.` となり、ログでも `Using model: us.amazon.nova-lite-v1:0` に戻ったことを確認した。

### 発展1 の記録

<!-### 発展1 の記録

- 接続先と、使ったモデル：Google Gemini API（`generativelanguage.googleapis.com`）、モデル `gemini-3.5-flash-lite`
- API の仕様（認証・リクエストとレスポンスの形）：
  - 認証：HTTP ヘッダー `x-goog-api-key` に API キーを指定して `POST` 送信
  - リクエスト：`contents` 配列（役割は `user` と `model`、`parts: [{"text": ...}]`）と `generationConfig`（`maxOutputTokens` など）を送る（フロントエンドとの履歴は `assistant` のまま保持し、Gemini 送信時のみ `model` に変換）
  - レスポンス：回答本文は `candidates[0].content.parts[0].text`、トークン数は `usageMetadata` から取得
- API キーの渡し方：AWS CLI で AWS Secrets Manager にシークレット（`simplechat/gemini-api-key`）として保存し、Terraform（`lambda.tf`）で参照権限（`secretsmanager:GetSecretValue`）と ARN の環境変数を Lambda に設定。`index.py` で初回のみ `boto3` で取得してグローバル変数にキャッシュした。
- 観測した失敗と、その原因・修正の根拠：`lambda.tf` の編集時にブロックの挿入位置を誤り構文エラーとなったため、`git checkout -- lambda.tf` で一度リセットしてから正しいブロック位置（IAM ポリシードキュメント内の `statement` および環境変数ブロック）に追記して解消した。
- 動作の結果（Lambda のログなど）：
  - 1往復目（「AWS Lambdaとは何ですか？3行で教えてください。」）：`Using model: gemini-3.5-flash-lite`、`promptTokenCount: 12`、`candidatesTokenCount: 83`、`totalTokenCount: 95`、`Duration: 3099.60 ms`
  - 2往復目（「初心者でも使えるかな」）：会話履歴を引き継いで応答し、`promptTokenCount: 101`、`candidatesTokenCount: 161`、`totalTokenCount: 262`、`Duration: 1041.98 ms` と高速に動作した。

- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：`git restore ../lambda/index.py lambda.tf` と `terraform.tfvars` の `model_id = "us.amazon.nova-lite-v1:0"` への書き戻し・`apply` により、元の Bedrock 構成へ戻した。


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
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-us-east-1 を削除しました。