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
- STEP 4 の `cloudfront_distribution_id`：`E24XENQOCU4150`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-06T10:59:02.668000+00:00 2026/12/06/[$LATEST]0aa3450bedef4856859c93688e492de5 Using model: us.amazon.nova-lite-v1:0
2026-12-06T10:59:04.641000+00:00 2026/12/06/[$LATEST]0aa3450bedef4856859c93688e492de5 Switching to the shared Bedrock role (temporary, for lecture 7): arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock
2026-12-06T10:59:06.263000+00:00 2026/12/06/[$LATEST]0aa3450bedef4856859c93688e492de5 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！私はオープンアシスタントという名前のAIアシスタントです。私はオープンソースのプロジェクトとして開発されており、さまざまな質問や話題について情報を共有したり、助言を提供したりするのが得意です。あなたが気軽に質問できる友達のような存在でありたいと思っています。あなたが知りたいことや話したいことがあれば、いつでも私に質問してくださいね。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 7, "outputTokens": 83, "totalTokens": 90, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T10:59:06.265000+00:00 2026/12/06/[$LATEST]0aa3450bedef4856859c93688e492de5 REPORT RequestId: 2db48f5a-5ab2-4275-9868-8f7eacc678c1    Duration: 5323.20 ms   Billed Duration: 5672 ms Memory Size: 128 MB     Max Memory Used: 92 MB  Init Duration: 347.86 ms
```

- 気づき・疑問：
  - STEP 1 で自分のアカウントの Bedrock は ThrottlingException になったが、ログに Switching to the shared Bedrock role の行が出ており、Lambda が共有の Bedrock に自動で切り替えて回答を返していた。
  - ログイン前の curl は API Gateway が Cognito のトークンを確かめて 401 で止めるため、Lambda は呼ばれず、ログにも記録が残らなかった。
  - 初回の呼び出しでは Init Duration として約 0.35 秒の起動時間が加わり、全体で約 5.3 秒かかった。講義で扱った LLM の応答時間の長さとコールドスタートを実際に確認できた。
  - apply の途中で誤って Ctrl+Z を押し terraform を一時停止させたが、fg で再開すると最後まで適用され、state のロックも完了時に解放された。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：演習の STEP 1〜5 で simplechat を自分の AWS アカウントにデプロイし、画面からのログインと回答、ログイン前の API が 401 になること、Lambda のログを確かめた。そのログと `terraform state list` をもとに、動作・公開範囲・構成・月額試算をまとめた。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作
    - 時刻：2026-12-06 10:59（UTC）、日本時間 19:59
    - 使ったモデル：`us.amazon.nova-lite-v1:0`。自分のアカウントの Bedrock は ThrottlingException で使えなかったため、ログに `Switching to the shared Bedrock role` が出て、共有の Bedrock で回答が生成された
    - トークン数：入力 7、出力 83、合計 90（`stopReason` は `end_turn` で、途中で切れずに終わった）
    - 実行時間：`Duration` 5323.20 ms、課金対象 5672 ms、初回の起動 `Init Duration` 347.86 ms。メモリは 128 MB のうち 92 MB を使用
  - 公開範囲
    - 画面の URL：CloudFront の URL を知っていれば、誰でもログイン画面までは開ける。画面ファイルを置いた S3 バケットは一般公開を禁止しており、CloudFront からしか読めない
    - API：API Gateway が Cognito のトークンを確かめるため、ログインしたユーザーしか使えない。トークンなしで呼ぶと 401 が返り、Lambda は呼ばれない
    - サインアップ：画面に Create Account のタブはなく、利用者が自分で登録することはできない。ログインできるのは、`allowed_emails` に書いて Terraform で Cognito に作ったアドレスだけ
    - ログインしないとできないこと：質問を送って回答を得ること（API の呼び出し）
  - 構成（`terraform state list` で確認。`data.` で始まる読み取り専用のものを除く 36 個）

    | 役割 | 対応するリソース |
    |---|---|
    | 画面の配信（CDN） | `aws_cloudfront_distribution.website`、`aws_cloudfront_origin_access_control.website` |
    | 画面ファイルの保存 | `aws_s3_bucket.website`、`aws_s3_bucket_policy.website`、`aws_s3_bucket_public_access_block.website`、`aws_s3_bucket_cors_configuration.website`、`aws_s3_object.index_html`、`aws_s3_object.config_js`、`aws_s3_object.frontend[...]` |
    | 利用者の認証 | `aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed[0]`、`aws_api_gateway_authorizer.cognito` |
    | API の入口 | `aws_api_gateway_rest_api.chatbot`、`aws_api_gateway_resource.chat`、`aws_api_gateway_method.*`、`aws_api_gateway_method_response.*`、`aws_api_gateway_integration.*`、`aws_api_gateway_integration_response.*`、`aws_api_gateway_deployment.chatbot`、`aws_api_gateway_stage.prod`、`aws_api_gateway_gateway_response.cors[...]` |
    | アプリの処理 | `aws_lambda_function.chat`、`aws_lambda_permission.api_gateway`、`aws_iam_role.chat_lambda`、`aws_iam_role_policy_attachment.chat_lambda_basic` |
    | 回答の生成 | `aws_iam_role_policy.chat_lambda_bedrock`（`bedrock:InvokeModel`・`bedrock:InvokeModelWithResponseStream` と、共有の Bedrock の `sts:AssumeRole` を許可） |
    | ログ | `aws_cloudwatch_log_group.chat_lambda` |

  - 月額試算（推論の料金のみ）
    - 質問数：利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回
    - 1 回のトークン数：STEP 5 のログの `usage` から、入力 7、出力 83
    - 単価（`us.amazon.nova-lite-v1:0`）：入力 100 万トークンあたり 0.06 ドル、出力 100 万トークンあたり 0.24 ドル
    - 1 回あたり：7 × 0.06 ÷ 1,000,000 + 83 × 0.24 ÷ 1,000,000 = 0.00002034 ドル
    - 月額：20,000 × 0.00002034 = 約 0.41 ドル
    - 前提：1 回目の短い質問のトークン数で計算した。会話を続けるとそれまでの会話も入力に含まれるので、実際の入力トークンはこれより増える。Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の料金は含めておらず、無料利用枠も引いていない
- AI ツールを使った箇所と、自分で確かめた範囲：Claude に problem.md の手順の案内と、answer.md の文章の下書きを手伝ってもらった。コマンドの実行、plan・apply・curl・ログの出力の確認、ブラウザでのログインと回答の確認は自分で行った。Nova Lite の単価は Bedrock の料金ページで確かめた。
- 気づき・疑問：
  - 1 回の質問の推論料金は 0.00002 ドル程度で、月 2 万回でも 1 ドルに届かなかった。料金はモデルの単価よりも、会話の履歴で入力トークンがどれだけ増えるかや、ほかのサービスの料金のほうに左右されそうだと感じた。
  - 質問 1 回に約 5.3 秒かかっており、講義で扱った同時実行数の考え方を当てはめると、利用者が増えたときに Lambda の同時実行数や Bedrock の利用上限に先に当たりそうだと思った。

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