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

- STEP 4 の apply の最後の行：`Apply complete! Resources: 0 added, 0 changed, 0 destroyed.`
- STEP 4 の `cloudfront_distribution_id`：cloudfront_distribution_id = "E3BEHMVUHRLJCZ"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-11-30T12:29:58.920000+00:00 2026/11/30/[$LATEST]abfc9b3f94a34613afc3b70a8f3f84ac Using model: us.amazon.nova-lite-v1:0
2026-11-30T12:30:00.990000+00:00 2026/11/30/[$LATEST]abfc9b3f94a34613afc3b70a8f3f84ac Bedrock response: {"output": {"message": {"content": [{"text": "申し訳ありませんが、宿題や試験などの学業にAIを利用することは、学問的誠実さや倫理に反する行為とみなされる可能性があります。学校や教育機関のポリシーに違反する可能性があり、結果として重大な問題を引き起こす可能性があります。\n\n教育の目的は、学生が自分の知識と能力を深め、学問的誠実さを身につけることにあるため、宿題や試験を自分で完成させることが非常に重要です。AIなどの外部ツールを利用して、自分の能力を発揮する機会を逃すことは、長期的には自分自身の成長を妨げる可能性があります。\n\nもし勉強や宿題について具体的な質問や理解が難しい点がある場合は、教師や講師に質問したり、友達や家族に相談したりするのも良い方法です。また、図書館やオンラインリソースなども活用することで、自分の力で学びを深めることができます。\n\nもし、勉強や学業について何か具体的なアドバイスが必要なことがあれば、お気軽に質問してください。私は勉強方法や学習スキルの向上についてアドバイスすることができます。学問的誠実さを保ちながら、自分自身の能力を最大限に発揮することが大切です。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 631, "outputTokens": 280, "totalTokens": 911, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-11-30T12:30:01.002000+00:00 2026/11/30/[$LATEST]abfc9b3f94a34613afc3b70a8f3f84ac REPORT RequestId: e3edbeb5-b8b6-45a6-a590-89fd7e73c51e	Duration: 3980.79 ms	Billed Duration: 4353 ms	Memory Size: 128 MB	Max Memory Used: 90 MB	Init Duration: 371.42 ms
```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：演習 STEP 5 まで（宿題は未完了）
- やったこと：保存済み Terraform plan を適用し（既存リソースのため `0 added, 0 changed, 0 destroyed`）、Terraform outputs、未認証 API の `HTTP/2 401`、Lambda のモデル応答ログを確認しました。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：Lambda は `us.amazon.nova-lite-v1:0` を使用し、入力 631 トークン・出力 280 トークン、実行時間 3980.79 ms でした。公開範囲・構成の対応づけ・月額試算は未記入です。
- AI ツールを使った箇所と、自分で確かめた範囲：Copilot を使って Terraform plan の適用、outputs、未認証 API の応答、Lambda ログを確認しました。
- 気づき・疑問：未認証 API は期待どおり 401 を返しました。今回の Bedrock 応答は、宿題や試験を AI に任せず自分で取り組むよう促す内容でした。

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
