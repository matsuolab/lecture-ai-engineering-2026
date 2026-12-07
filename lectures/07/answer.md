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

- STEP 4 の apply の最後の行：`Apply complete! Resources: 36 added, 0 changed, 0 destroyed.`
- STEP 4 の `cloudfront_distribution_id`：`E1B4C60LN84YLE`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401 Unauthorized`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-07T07:16:35.841000+00:00 2026/12/07/[$LATEST]7da569be9dfe44d888b87d3f5f6b381c Using model: us.amazon.nova-lite-v1:0
2026-12-07T07:16:36.615000+00:00 2026/12/07/[$LATEST]7da569be9dfe44d888b87d3f5f6b381c Bedrock response: {"output": {"message": {"content": [{"text": "Hello! How can I assist you today? If you have any questions or need information on a particular topic, feel free to ask. Whether it's about science, technology, history, or something else, I'm here to help."}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 1, "outputTokens": 50, "totalTokens": 51, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T07:16:36.621000+00:00 2026/12/07/[$LATEST]7da569be9dfe44d888b87d3f5f6b381c REPORT RequestId: ee4b1625-f130-4a67-9f32-ada34e8c351d    Duration: 2657.30 ms    Billed Duration: 3033 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 375.08 ms
```

- 気づき・疑問：特になし。スムーズにデプロイメントと動作確認が完了した。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：AWS SSO ログイン、state 用 S3 バケット作成、画面のビルド、Terraform によるインフラデプロイ（STEP 1〜4）、Lambda 実行・CloudWatch Logs 確認・未認証時 401 確認（STEP 5）
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - **動作**：`cloudfront_url` から画面にアクセスし、Cognitoの仮パスワードでサインイン、新しいパスワードを設定して質問を送信したところ、正常にAmazon Nova Liteから回答が得られました。未認証の `curl` リクエストでは `401 Unauthorized` が返り、Lambda のログには `Using model: us.amazon.nova-lite-v1:0` および `Bedrock response:` が正しく記録され、実行時間は約 2.6 秒、使用メモリは 90 MB でした。
  - **公開範囲**：画面の URL（CloudFront）はインターネット上に公開されていますが、Cognito のユーザープールにより認証された、`allowed_emails` に登録されたメールアドレスを持つユーザーしかログインできません。画面からの新規サインアップ（Create Account）は無効化されており、未認証状態では API Gateway のエンドポイントへの直接アクセスも 401 エラーになります。
  - **構成**：
    - 画面配信（CDN）：Amazon CloudFront (`aws_cloudfront_distribution.website`)
    - 画面ファイル保存：Amazon S3 (`aws_s3_bucket.website`)
    - 利用者認証：Amazon Cognito (`aws_cognito_user_pool.chatbot`)
    - API 入口：Amazon API Gateway (`aws_api_gateway_rest_api.chatbot`)
    - アプリ処理：AWS Lambda (`aws_lambda_function.chat`)
    - 回答生成：Amazon Bedrock (Amazon Nova Lite)
    - ログ：Amazon CloudWatch Logs (`aws_cloudwatch_log_group.chat_lambda`)
  - **月額試算**（前提：利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回/月）：
    - 1 回あたりのトークン数（ログの `usage` より）：入力 1 トークン、出力 50 トークン（※会話が続くと入力は増加します）。
    - Amazon Bedrock (Nova Lite) の単価（バージニア北部リージョン）：
      - 入力単価：$0.00006 / 1,000 トークン
      - 出力単価：$0.00024 / 1,000 トークン
    - 推論の月額費用 = 20,000 回 × (1 × $0.00006/1000 + 50 × $0.00024/1000) = 20,000 × (0.00000006 + 0.000012) = 20,000 × 0.00001206 = $0.2412 /月
- AI ツールを使った箇所と、自分で確かめた範囲：
  - 手順の確認やコマンドの実行、ログの解釈はすべて手動で実施し、本エージェントには解答ファイルの編集などを依頼しました。
- 気づき・疑問：特になし。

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
