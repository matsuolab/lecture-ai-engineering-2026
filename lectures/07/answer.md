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
- STEP 4 の `cloudfront_distribution_id`：`E3TB96VH2IWNL8`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2027-01-01T01:26:40.524000+00:00 2027/01/01/[$LATEST]9b672d0cf7ed4c06a02c190176f3af00 Using model: us.amazon.nova-lite-v1:0
2027-01-01T01:26:41.302000+00:00 2027/01/01/[$LATEST]9b672d0cf7ed4c06a02c190176f3af00 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどんなことをお手伝いできますか？質問や話題があれば、遠慮なく教えて下さいね。😊"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 30, "totalTokens": 32, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2027-01-01T01:26:41.304000+00:00 2027/01/01/[$LATEST]9b672d0cf7ed4c06a02c190176f3af00 REPORT RequestId: 608296b0-d0f4-4dca-9eab-25b4666570d1     Duration: 2623.02 ms     Billed Duration: 2975 ms        Memory Size: 128 MB     Max Memory Used: 91 MB   Init Duration: 351.22 ms
```

- 気づき・疑問：ログインせずに API を呼ぶと 401 が返り、表示した Lambda のログには、ログイン後の質問 1 回分の記録だけがあった。認証は Lambda の手前の API Gateway で行われていることが分かった。また、36 個のリソースのうち、CloudFront の作成に最も時間がかかった（3 分 10 秒）。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：Terraform で simplechat を AWS にデプロイし、ログイン後は質問に回答が返り、ログインなしでは API を使えないことを確かめた。その結果をもとに、公開範囲・構成・月額試算をまとめた。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - **動作**：2027-01-01 10:26（日本時間）の質問に回答が返った。モデルは `us.amazon.nova-lite-v1:0`、入力 2 トークン、出力 30 トークン、実行時間は約 2.6 秒、メモリの使用量は 128 MB 中 91 MB だった。
  - **公開範囲**：
    - 画面：URL を知っていれば誰でも開ける。S3 への直接の公開アクセスは禁止している。
    - API：質問の送信には Cognito のログインが必要で、ログインしないと 401 が返る。
    - サインアップ：画面からはできない。`allowed_emails` に登録したユーザーだけがログインできる。
  - **構成**：
    - 画面の配信：CloudFront（`aws_cloudfront_distribution.website`）
    - 画面のファイル置き場：S3（`aws_s3_bucket.website`）
    - ログイン：Cognito（`aws_cognito_user_pool.chatbot`）
    - API の入口：API Gateway（`aws_api_gateway_rest_api.chatbot`）
    - 処理：Lambda（`aws_lambda_function.chat`）
    - 回答の生成：Amazon Bedrock の Nova Lite（Terraform では作らず、Lambda から呼び出す）
    - 権限：IAM ロール（`aws_iam_role.chat_lambda`）
    - ログ：CloudWatch Logs（`aws_cloudwatch_log_group.chat_lambda`）
  - **月額試算**：
    - 前提：利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回。1 回あたり入力 2 トークン、出力 30 トークン。
    - 単価：100 万トークンあたり入力 0.06 ドル、出力 0.24 ドル（Nova Lite、オンデマンド、バージニア北部。AWS の公開料金データ、2026-12-01 時点）
    - 計算：20,000 ×（2 × 0.06 ＋ 30 × 0.24）÷ 1,000,000 = 0.1464 ドル（約 0.15 ドル/月）
    - 推論だけの金額で、Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の料金は含まない。短い挨拶 1 回の値をもとにしたため、質問が長い場合や会話を続ける場合は増える。
- AI ツールを使った箇所と、自分で確かめた範囲：Claude Code を、手順の確認、実行結果の抜粋、料金単価の調査、試算、この記録の文章の下書きに使った。デプロイ、画面での質問、`curl`、ログの表示は自分で実行し、結果を確かめた。
- 気づき・疑問：今回の前提では推論の料金はとても小さいが、会話を続けるとそれまでの会話も入力に含まれるため、入力トークンが増えていく。実際の費用を見積もるには、普段に近い長さの質問と会話で測る必要がある。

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
