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
- STEP 4 の `cloudfront_distribution_id`：`E1S5H3L17SP1X3`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-07T00:40:48.401000+00:00 2026/12/07/[$LATEST]89ca7653f10a46a5ba7bb1458c45cfa6 Using model: us.amazon.nova-lite-v1:0
2026-12-07T00:40:49.219000+00:00 2026/12/07/[$LATEST]89ca7653f10a46a5ba7bb1458c45cfa6 Bedrock response: {"output": {"message": {"content": [{"text": "Hello! How can I assist you today? If you have any questions or need information on a particular topic, feel free to let me know. Whether it's about science, technology, history, or something else, I'm here to help. If you're looking for recommendations or advice, just ask!"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 1, "outputTokens": 65, "totalTokens": 66, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T00:40:49.222000+00:00 2026/12/07/[$LATEST]89ca7653f10a46a5ba7bb1458c45cfa6 REPORT RequestId: 9df86dc9-d3a0-411e-a074-6df0e959d734    Duration: 2674.71 ms    Billed Duration: 3008 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 332.48 ms
```

- 気づき・疑問：知識が全然ないので演習で動画を適宜止めて確認しながら示されたとおりに実施した．詰まったところはなかったが，勘違いで間違ったGUI操作をやりかけたところがあり相当な慣れが必要と感じた．

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：Terraform で初回デプロイを適用し、未認証の API 呼び出しが `HTTP/2 401` になることと、Lambda のログに Bedrock の応答が残ることを確認。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作は 2026 年 12 月 7 日 00:40:49 UTC の Lambda ログで確認。`us.amazon.nova-lite-v1:0` の 1 回の応答で入力 1、出力 65、合計 66 トークン。Lambda の実行時間は 2,674.71 ms。
  - 公開範囲は CloudFront のサインイン画面まで。サインインできるのは `allowed_emails` で登録したユーザーで、自己サインアップは無効。API の `POST /chat` は有効な Cognito トークンを求め、未認証のリクエストには 401 を返す。
  - 構成は CloudFront 配信 `aws_cloudfront_distribution.website`、画面保存 `aws_s3_bucket.website`、認証 `aws_cognito_user_pool.chatbot`、API `aws_api_gateway_rest_api.chatbot`、処理 `aws_lambda_function.chat`、回答生成 Amazon Bedrock の Nova Lite、ログ `aws_cloudwatch_log_group.chat_lambda`。
  - 月額試算の例は 100 人 × 1 日 10 回 × 20 日 = 20,000 回。毎回のトークン数を今回の 1 回と同じと仮定する。`us-east-1` の Amazon Nova Lite のオンデマンド単価は 100 万トークンあたり入力 0.06 USD、出力 0.24 USD。無料利用枠適用前の推論費用は `20,000 × (1 × 0.06 + 65 × 0.24) ÷ 1,000,000 = 0.3132 USD/月`。 [Amazon Bedrock の料金](https://aws.amazon.com/bedrock/pricing/)・[us-east-1 の公開料金データ](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrock/current/us-east-1/index.json)
- AI ツールを使った箇所と、自分で確かめた範囲：
  - AI ツール（Codex）が保存済み plan とターミナル出力から記録を整理し、公開料金を確認して月額試算の例を作成。
  - 自分で確かめた範囲：ログを読み込んで，なんとなくの雰囲気を感じられた程度．
- 気づき・疑問：仕事になるくらいなので相当な熟練が必要と感じた．修練するのにとてもいいチャンスなのに，他の勉強もあって時間が限られている．この点，生成AIの助けは本当に有用だ．ただ，基礎段階で片づけてしまうが，演習資料は手元にあるのであとで自分のリソースで生成AIの助けを借りて自前演習できるはず．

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

- 片付けの状況：済（Terraform の state に管理中のリソースがないことと、state 用 S3 バケットの削除を確認）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：`バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。`
