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
- STEP 4 の `cloudfront_distribution_id`：`E1683ZAU1JIRGL`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text

```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：Terraform の plan と apply を確認し、ログインしてチャットを実行した。認証なしの API 呼び出しが拒否されることと、Lambda の実行ログも確認した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：動作ログ（2026-12-05 04:49 UTC）では `us.amazon.nova-lite-v1:0` を使用し、入力4・出力26 tokens、Lambda 実行時間 2,558 ms（課金対象 2,896 ms）、最大メモリ使用量 90/128 MB だった。Bedrock の応答が記録され、共有 Bedrock への切り替えログはなかった。CloudFront が画面を配信し、S3 バケット自体は非公開で CloudFront からのみ読み取れる。ログインは Cognito が担当し、`allowed_emails` に登録したユーザーだけが使える。利用者自身のサインアップは無効。`POST /chat` は Cognito 認証が必要で、認証なしの curl は `HTTP/2 401` となった。構成は CloudFront → S3（画面）、Cognito（ユーザープール・クライアント・登録ユーザー）、API Gateway（Cognito authorizer）→ Lambda（Python 3.14、128 MB）→ Bedrock、ログは CloudWatch Logs。Terraform state は別の S3 バケットに保存される。月額推論費は月2万回（利用者100人 × 1日10回 × 20日）と仮定し、実測の1回あたり入力4・出力26 tokens、Nova Lite の単価（AWS公式料金ページを2026-12-05確認：入力 $0.06 / 100万tokens、出力 $0.24 / 100万tokens）から、20,000 × (4 × 0.06 + 26 × 0.24) ÷ 1,000,000 = **$0.1296/月** と試算した。無料枠は差し引かず、Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の料金は含めない。会話履歴が増えると入力tokensも増える。
- AI ツールを使った箇所と、自分で確かめた範囲：AI にログから使用モデル・token usage・実行時間を抽出させ、月額推論費の計算と記録文の整理に使った。plan/apply、画面でのチャット、認証なし API の 401、AWS の state と CloudWatch Logs は自分の環境で確認した。
- 気づき・疑問：認証なしのリクエストは API Gateway の Cognito authorizer が 401 を返すため、Lambda の実行ログには残らない。短い1回の会話のtoken数だけで月額を見積もると、会話履歴を含む継続利用の入力tokensを過小評価する可能性がある。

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
- `terraform destroy` の最後の行：`Destroy complete! Resources: 36 destroyed.`
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：`バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。`
