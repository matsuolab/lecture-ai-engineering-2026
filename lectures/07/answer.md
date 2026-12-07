# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：`Plan: 36 to add, 0 to change, 0 to destroy.`
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```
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
- STEP 4 の `cloudfront_distribution_id`：`E2SGQRFFFTU0PQ`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-07T06:02:13.822000+00:00 2026/12/07/[$LATEST]7dd11e7d6e2943a68db1f9a47c64fd6a Using model: us.amazon.nova-lite-v1:0
2026-12-07T06:02:14.512000+00:00 2026/12/07/[$LATEST]7dd11e7d6e2943a68db1f9a47c64fd6a Bedrock response: {"output": {"message": {"content": [{"text": "Hello! How can I assist you today? If you have any questions or need information on a particular topic, feel free to let me know. Whether it's about science, technology, history, or something else, I'm here to help."}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 1, "outputTokens": 52, "totalTokens": 53, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T06:02:14.522000+00:00 2026/12/07/[$LATEST]7dd11e7d6e2943a68db1f9a47c64fd6a REPORT RequestId: 83685430-c03a-4f7f-b2f2-a620b2aa2c23	Duration: 2617.28 ms	Billed Duration: 2978 ms	Memory Size: 128 MB	Max Memory Used: 90 MB	Init Duration: 359.99 ms
```

- 気づき・疑問：
  - 気づき：会話を続けると、それまでの会話も入力に含まれるため、入力トークンが 1 → 65 → 337 と増えた。月額試算では、1 回ごとの数ではなく会話の長さを前提にする必要がある。
  - 気づき：3 回目の質問は `stopReason` が `max_tokens`（出力 512 トークン）で、回答が途中で切れた可能性が高い。ログを見るまで、画面からは切れたことに気づきにくい。
  - 気づき：出力が長いほど `Duration` が増えた（約 2.6 秒 → 4.0 秒）。実行環境が新しくなったときは、`Init Duration`（約 350 ms）が加わる。
  - 疑問：`maxTokens` を増やすと、料金と応答時間はどう変わるか。
  - 疑問：Lambda のメモリは 128 MB で使用量は 90 MB だった。メモリを増やすと速さや料金はどう変わるか。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎（実装・発展1・発展2 は未着手）
- やったこと：演習の STEP 1〜5 を行い、Terraform で AWS 上にチャットアプリを作った（36 リソース）。plan で作成のみ・Lambda の権限・環境変数を確かめてから apply し、公開 URL でログインして質問した。ログインなしの API が 401 になること、Lambda のログのトークン数と実行時間を確かめた。基礎として、動作・公開範囲・構成・月額試算（推論のみ）を記録した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作：2026-12-07 06:02〜06:08（UTC）に、画面から 3 回質問して回答が返った。使ったモデルは `us.amazon.nova-lite-v1:0`。トークン数（入力／出力）は 1／52、65／260、337／512 で、3 回目は `stopReason` が `max_tokens` だった。`Duration` は約 2.6 秒、4.0 秒、2.5 秒で、新しい実行環境の 1・2 回目には `Init Duration`（約 350 ms）が加わった。ログに `Switching` の行はなく、自分のアカウントの Bedrock で動いた。
  - 公開範囲：画面の URL（CloudFront）は、URL を知っていれば誰でも開けるが、使うにはログインが必要。ログインできるのは `allowed_emails` のアドレスだけで、画面にサインアップのタブはない。API（`/chat`）は、ログインなしで呼ぶと `HTTP/2 401` になる（API Gateway が Cognito のトークンを確かめ、Lambda は呼ばれない）。S3 のバケットは一般公開を禁止し、CloudFront 経由でだけ読める。
  - 構成：`terraform state list` では、管理対象が 36 個（ほかに読み取り専用の `data.` が 8 個）。役割との対応は次のとおり。
    - 画面の配信（CloudFront）：`aws_cloudfront_distribution.website`、`aws_cloudfront_origin_access_control.website`
    - 画面ファイルの保存（S3）：`aws_s3_bucket.website`、`aws_s3_bucket_policy.website`、`aws_s3_bucket_public_access_block.website`、`aws_s3_bucket_cors_configuration.website`、`aws_s3_object`（`index_html`、`config_js`、`frontend` の 2 個）
    - 利用者の認証（Cognito）：`aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed[0]`
    - API の入口（API Gateway）：`aws_api_gateway_rest_api.chatbot`、`aws_api_gateway_resource.chat`、`aws_api_gateway_method.chat_post`、`aws_api_gateway_authorizer.cognito`、`aws_api_gateway_integration.chat_post`、`aws_api_gateway_deployment.chatbot`、`aws_api_gateway_stage.prod`、CORS 用の `options` と `gateway_response.cors`
    - アプリの処理（Lambda）：`aws_lambda_function.chat`、`aws_lambda_permission.api_gateway`
    - Bedrock を呼ぶ権限（IAM）：`aws_iam_role.chat_lambda`、`aws_iam_role_policy.chat_lambda_bedrock`、`aws_iam_role_policy_attachment.chat_lambda_basic`。Bedrock 自体は AWS のサービスなので、Terraform のリソースはない
    - ログ（CloudWatch Logs）：`aws_cloudwatch_log_group.chat_lambda`
  - 月額試算（推論のみ）：約 **$2.09/月**。
    - 質問数：100 人 × 1 日 10 回 × 20 日 = 20,000 回/月（problem.md の例のとおりの仮定）
    - 1 回あたりのトークン数：ログの 2 回目・3 回目の平均で、入力 約 201（(65 + 337) ÷ 2）、出力 約 386（(260 + 512) ÷ 2）。1 回目は入力 1 トークンで短すぎるため使わない
    - 単価：AWS Price List API の `AmazonBedrock`（モデル `Nova Lite`、us-east-1、オンデマンド）。入力 $0.00006 / 1,000 トークン、出力 $0.00024 / 1,000 トークン
    - 計算：1 回あたり 201 × $0.00006/1,000 + 386 × $0.00024/1,000 ≒ $0.000105。これに 20,000 回をかけて ≒ $2.09。費用の約 88% は出力
    - 最悪側の目安：3 回目（入力 337、出力 512）を毎回使うと ≒ $2.86/月
    - 含まれていないもの：Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の利用量に応じた料金は、まだ見積もっていない（無料利用枠を引く前の金額と、枠の条件を別に確かめる必要がある）
    - 確かめていないこと：実際の呼び出しは `us.` の推論プロファイル経由で、上の単価（us-east-1 のオンデマンド）と同じかは未確認。料金ページの Nova の表は JavaScript で描画され、取得できなかったため、Price List API の値を使った
- AI ツールを使った箇所と、自分で確かめた範囲：
  - AI ツール（Claude Code）を使った箇所：plan の確認と Lambda ブロックの抜き出し（アカウント ID を伏せる処理を含む）、`terraform apply`、ログインなしの `curl`、Lambda のログの取得、`terraform state list` と役割への対応づけ、Nova Lite の単価の取得（Price List API）と月額の計算、`answer.md` への記入、commit と push。
  - 自分で確かめた範囲：AWS へのログインと準備、`terraform init`・`fmt`・`validate`・`plan` の実行、ブラウザでのログインと質問（回答が返ること）。plan の内容・apply の実行・ログ・単価と計算の前提は、AI の報告を読んで確認し、進めるかどうかは自分で判断した。
  - 確かめきれていないこと：月額試算の単価は Price List API の値で、料金ページの表は直接見ていない。`us.` の推論プロファイルの単価が同じかも未確認。
- 気づき・疑問：
  - 気づき：推論の月額は約 $2.09 と小さく、その約 88% が出力トークンだった。出力の単価は入力の 4 倍で、トークン数も多いので、費用を抑えるなら `maxTokens` や回答の長さが効く。
  - 気づき：試算の前提は、ログの実測にしたことで具体的になった。ただし 1 回の質問の長さで結果が大きく変わるので（入力 1 トークンの例は使えなかった）、仮定を書かないと数字だけでは意味がない。
  - 気づき：Bedrock の料金ページの表は、取得ツールでは読めなかった。Price List API なら、モデル・リージョン・種類ごとの単価をコマンドで取れた。ページの見た目と別に、正確な値の取り方を知っておくとよい。
  - 気づき：URL を知っていれば画面は開けるが、使うにはログインが必要で、API は認証なしだと 401 になる。「公開されている」ことと「誰でも使える」ことは別だと分かった。
  - 疑問：推論以外の料金（Lambda・API Gateway・CloudFront・S3・CloudWatch Logs）は、この規模でどの程度か。無料利用枠でどこまで収まるか。
  - 疑問：実際の呼び出しは `us.` の推論プロファイル経由だが、単価は us-east-1 のオンデマンドと同じか。
  - 疑問：共有の Bedrock に切り替わった場合、料金は誰に請求されるのか（今回は切り替わらなかったので確かめていない）。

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
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：スクリプトの最後の行は控えていない。削除後に `aws s3api head-bucket`（バケット `simplechat-tfstate-<ACCOUNT_ID>-us-east-1`）が 404（Not Found）を返すことで、削除を確かめた。
- 残っているリソースの確認：CLI（`us-east-1`）で、S3（`simplechat` を含むバケット）、CloudFront、Lambda、API Gateway、Cognito、CloudWatch Logs（`/aws/lambda/simplechat`）、IAM ロール（`simplechat` を含む名前）、Secrets Manager（`simplechat` を含む名前）を調べ、どれも残っていないことを確かめた。マネジメントコンソールでの確認は、別に行う。
