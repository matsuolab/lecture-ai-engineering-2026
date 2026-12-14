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

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：ET5YCTPRG4E3H
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-14T06:58:15.456000+00:00 2026/12/14/[$LATEST]e02dc27d5c884a87ba8b9afbcf9b6f7b Using model: us.amazon.nova-lite-v1:0
2026-12-14T06:58:16.746000+00:00 2026/12/14/[$LATEST]e02dc27d5c884a87ba8b9afbcf9b6f7b Bedrock response: {"output": {"message": {"content": [{"text": "私はオープンアシスタント（Open Assistant）です。オープンソースの人工知能アシスタントで、オープンな知識と協力に基づいて構築されています。オープンアシスタントは、質問に答えたり、会話したり、さまざまなタスクで支援したりするのに役立ちます。私は、オープンな知識と協力の精神に基づいて構築されており、オープンなコミュニティによって継続的に改善されています。オープンアシスタントは、オープンな知識と協力の精神に基づいて構築されており、オープンなコミュニティによって継続的に改善されています。オープンアシスタントは、オープンな哲学を共有する個人や組織によって使用および貢献することができ、人工知能の力を使って世界中の知識とアイデアの共有を促進することを目的としています。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 4, "outputTokens": 149, "totalTokens": 153, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-14T06:58:16.757000+00:00 2026/12/14/[$LATEST]e02dc27d5c884a87ba8b9afbcf9b6f7b REPORT RequestId: d2a0bf42-1470-4f4c-9f9b-224000d892d0	Duration: 3037.88 ms	Billed Duration: 3363 ms	Memory Size: 128 MB	Max Memory Used: 90 MB	Init Duration: 325.01 ms
```

- 気づき・疑問：
  - plan では作成だけで、Lambda は Python 3.14、タイムアウト 30 秒、メモリ 128 MB で作られることを確認できた。`MODEL_ID` は Nova Lite で、共有 Bedrock のロール ARN も環境変数として渡されている。
  - ログインせずに API を呼ぶと 401 が返り、認証されていない利用者は Lambda の処理まで進めないことを確認できた。
  - ログイン後の質問では、入力 4 トークン、出力 149 トークンで、Lambda の実行時間は 3037.88 ms だった。出力が短い質問でも出力トークン数が大きく、月額試算では出力単価の影響が大きそうだ。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎まで完了（実装・発展1・発展2は未着手）
- やったこと：演習の STEP 3〜5 を完了し、`terraform state list`、`terraform output`、ログ、AWS Pricing API の結果を確認した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作：2026-12-14 06:58 UTC に短い質問を送り、`us.amazon.nova-lite-v1:0` で回答を得た。ログの `usage` は入力 4 トークン、出力 149 トークン、合計 153 トークンで、`REPORT` の実行時間は 3037.88 ms、最大メモリ使用量は 90 MB だった。
  - 公開範囲：画面の CloudFront URL は誰でも開けるが、ログインできるのは `allowed_emails` に登録したアドレスだけである。画面からのサインアップはできず、ログイン前に API を呼ぶと 401 が返る。ログイン後は Cognito のトークンを付けた API リクエストだけが Lambda を呼べる。
  - 構成：`terraform state list` は 44 件で、画面配信は `aws_cloudfront_distribution.website`、画面ファイルは `aws_s3_bucket.website` と `aws_s3_object`、認証は `aws_cognito_user_pool.chatbot`・`aws_cognito_user_pool_client.chatbot`・`aws_cognito_user.allowed`、API は `aws_api_gateway_rest_api.chatbot`・`aws_api_gateway_resource.chat`・`aws_api_gateway_method.chat_post`・`aws_api_gateway_stage.prod`、処理は `aws_lambda_function.chat`、Bedrock の呼び出し権限は `aws_iam_role_policy.chat_lambda_bedrock`、ログは `aws_cloudwatch_log_group.chat_lambda` に対応する。state 用バケットは Terraform の state 一覧とは別に作った S3 バケットである。
  - 月額試算：利用量を「利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回」と仮定した。AWS Pricing API の `us-east-1` の Nova Lite は入力 $0.06/1M トークン、出力 $0.24/1M トークンで、ログの入力 4・出力 149 トークンを使うと、推論の月額は `20,000 × (4 × $0.06/1M + 149 × $0.24/1M) = $0.72` だった。これは無料利用枠を引く前の推論のみの金額で、Lambda・API Gateway・CloudFront・S3・CloudWatch Logs は含めていない。
- AI ツールを使った箇所と、自分で確かめた範囲：AI ツールには、取得した Terraform・AWS CLI の出力を整理させた。実際の確認は `terraform state list`、`terraform output`、ログイン前の `curl`、Lambda の `aws logs tail`、AWS Pricing API の `us-east-1` の Nova Lite 単価と計算式で行った。
- 気づき・疑問：今回のログでは出力が 149 トークンと多く、推論の月額は入力より出力トークンの単価の影響が大きい。会話を続けると入力に過去の会話も含まれるため、月額試算では会話の長さを別の前提として確認する必要がある。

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
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。
