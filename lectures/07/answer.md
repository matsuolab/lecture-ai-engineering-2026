# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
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

- STEP 4 の apply の最後の行：Codespaceが途中でstopしてしまい表示は確認できずその後再開し、terraform apply day7-recheck2.tfplanで
Apply complete! Resources: 1 added, 0 changed, 0 destroyed.と表示
terraform planでNo changes. Your infrastructure matches the configuration.と表示されることを確認
- STEP 4 の `cloudfront_distribution_id`："E2JIFIL9AKE01R"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-02T05:09:28.715000+00:00 2026/12/02/[$LATEST]644a46cbbb1b458fa6b924dc81a5bc40 Using model: us.amazon.nova-lite-v1:0
2026-12-02T05:09:32.686000+00:00 2026/12/02/[$LATEST]644a46cbbb1b458fa6b924dc81a5bc40 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどんなお手伝いが必要ですか？質問があればなんでも聞いてくださいね。元気に過ごしていますか？"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 30, "totalTokens": 32, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-02T05:09:32.695000+00:00 2026/12/02/[$LATEST]644a46cbbb1b458fa6b924dc81a5bc40 REPORT RequestId: 5d3fc686-7afc-45b0-8d6d-1f0971a5db17    Duration: 5707.34 ms    Billed Duration: 6047 ms       Memory Size: 128 MB     Max Memory Used: 92 MB  Init Duration: 339.31 ms
```

- 気づき・疑問：applyのコマンド実行中にcodespaceが急にstopし、処理が止まってしまいデータがどうなっていたのか不安になったが、処理済みだった作成結果はstateに記録されていたため、未作成の部分のみ再度実行することで処理を完了することができた。


## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装
- やったこと：AWS に初回デプロイし、Cognito でログインして質問・回答を確認。未ログイン API の 401 と Lambda の CloudWatch Logs も確認した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
- 動作：2026-12-02 に Amazon Nova Lite（`us.amazon.nova-lite-v1:0`）で回答を確認。CloudWatch Logs の `usage` は入力 2・出力 30 トークン。
  - 公開範囲：画面は CloudFront の URL からインターネット経由で開けるが、ログインできるのは Cognito に登録した `allowed_emails` の利用者だけ。画面からのサインアップは不可。チャット API（`POST /chat`）もインターネットから到達できるが Cognito 認証が必要で、未ログインの `curl` は HTTP 401。S3 の画面ファイルは非公開で、CloudFront からのみ読み取り可能。
  - 構成：画面配信は CloudFront（`aws_cloudfront_distribution.website`）、画面ファイル保存は非公開 S3（`aws_s3_bucket.website`）。認証は Cognito User Pool・登録ユーザー・アプリクライアント（`aws_cognito_user_pool.chatbot`、`aws_cognito_user.allowed`、`aws_cognito_user_pool_client.chatbot`）。API の入口は API Gateway REST API・`/chat`・`prod` ステージと Cognito authorizer。処理は Lambda `simplechat-chat`（Python 3.14）、回答生成は Amazon Bedrock Nova Lite、ログは CloudWatch Logs（`/aws/lambda/simplechat-chat`）。Terraform state は別の S3 バケットに保存。
  - 月額試算（推論のみ）：月 20,000 回（利用者 100 人 × 1 日 10 回 × 20 日）、毎回のトークン数を今回のログと同じ入力 2・出力 30 と仮定。Nova Lite の単価を入力 $0.06／100 万トークン、出力 $0.24／100 万トークンとして計算すると、20,000 × (2 × 0.06 + 30 × 0.24) ÷ 1,000,000 = **$0.1464／月**。会話履歴が増えると入力トークン数も増える。Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の料金と無料利用枠はこの試算に含めない。
  - AI ツールを使った箇所と、自分で確かめた範囲：GitHub Copilot で手順と記録を整理。AWS へのデプロイ、画面でのログイン・質問、未ログイン API の HTTP 401、CloudWatch Logs の結果は自分で実施・確認。
- 気づき・疑問：apply の実行中に Codespace が停止したが、作成済みリソースは state に記録されていた。再開後に残りを apply し、`terraform plan` が `No changes.` になることを確認できた。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：タイムアウト設定を短くしユーザーを長時間待たせないための改善を行った。
- plan の差分（最後の行と、変わるリソース）：
```text
Terraform will perform the following actions:

  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
        tags                           = {}
      ~ timeout                        = 30 -> 25
        # (31 unchanged attributes hidden)

        # (4 unchanged blocks hidden)
    }

Plan: 0 to add, 1 to change, 0 to destroy.
```
ログ
```text
2026-12-03T00:28:18.042000+00:00 2026/12/03/[$LATEST]189f21c6ff0641749cd093e4389c0729 Using model: us.amazon.nova-lite-v1:0
2026-12-03T00:28:22.216000+00:00 2026/12/03/[$LATEST]189f21c6ff0641749cd093e4389c0729 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどんなことをお手伝いできますか？質問や話したいことがありましたら、ぜひ教えてください。😊"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 28, "totalTokens": 30, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-03T00:28:22.218000+00:00 2026/12/03/[$LATEST]189f21c6ff0641749cd093e4389c0729 REPORT RequestId: 2ed3a092-509b-4f16-8a9b-988492b6bec5 Duration: 5887.41 ms    Billed Duration: 6223 ms        Memory Size: 128 MB     Max Memory Used: 92 MB       Init Duration: 334.61 ms
```
- 変更の前後の結果（同じ質問での違い）：タイムアウト設定の変更のため変わらず,awsの管理画面では25秒に変更されていることを確認
- 戻し方と、戻した結果： terraform.tfvars の lambda_timeout_seconds を 25 から既定値の 30 に戻し、
  terraform plan と terraform apply を実行した。
  AWS Lambda コンソールの「設定」→「一般設定」でタイムアウトが30秒に戻ったこと、
  その後の terraform plan が No changes. になることを確認した。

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
- `terraform destroy` の最後の行：Destroy complete! Resources: 1 destroyed.
最初に実行したコマンドではエラーで一つだけ実行できなかったため。
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-<ID>-us-east-1 を削除しました。
