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

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`："E1OM6E0BPYKJ70"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-05T10:51:06.488000+00:00 2026/12/05/[$LATEST]45419eb54c0a43c4ae77505d0ba67752 Bedrock response: {"output": {"message": {"content": [{"text": "大瀬良大地（おおせら だいち、1991年10月18日 - ）は、日本のプロ野球選手です。広島東洋カープに所属する投手として活躍しています。\n\n彼は広島県広島市出身で、東海大学付属甲府高等学校から東海大学へ進学しました。大学時代は東都大学野球リーグで活躍し、高い評価を得ました。2013年のNPBドラフト会議で広島東洋カープから2巡目で指名され、プロ入りしました。\n\n大瀬良は2014年に一軍デビューを果たし、その後、先発ローテーションの一角を担うまでに成長しました。2016年にはチームのリーグ優勝に貢献し、同年のクライマックスシリーズではMVPを獲得しました。彼の安定感のある投球スタイルと、温厚な人柄がファンに愛されています。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 8, "outputTokens": 206, "totalTokens": 214, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T10:51:06.493000+00:00 2026/12/05/[$LATEST]45419eb54c0a43c4ae77505d0ba67752 REPORT RequestId: 8a8002b3-ae99-4d30-8b16-b068952048eb    Duration: 3799.16 ms    Billed Duration: 4121 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 321.40 ms
```


## 宿題


- 取り組んだレベル：基礎
- やったこと：初回デプロイをし、動作を確認した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作：2026-12-05 10:51 UTC、`us.amazon.nova-lite-v1:0` の応答を確認。usage は入力 8・出力 206 tokens、Lambda 実行時間は 3,799.16 ms。
  - 公開範囲：画面は CloudFront で配信。ログインは `allowed_emails` の利用者に限られ、自己登録は不可。`POST /chat` は Cognito 認証が必要で、未認証リクエストは HTTP/2 401。
  - 構成：CloudFront → S3（画面）、Cognito（認証）、API Gateway → Lambda（処理）→ Bedrock（回答）、CloudWatch Logs（ログ）。Terraform state は別の S3 バケットに保存。
  - 月額予算（推論分）：月 20,000 回（100 人 × 10 回/日 × 20 日）と仮定。実測 8 入力・206 出力 tokens/回と、Bedrock 料金ページの Nova Lite 単価（入力 $0.06・出力 $0.24 / 100 万 tokens）から、20,000 × (8 × $0.06 + 206 × $0.24) ÷ 1,000,000 = $0.9984、約 **$1.00/月**。他の AWS サービス料金は含まない。参考：[Amazon Bedrock 料金ページ](https://aws.amazon.com/bedrock/pricing/)（2026-12-05 確認）。
- AI ツールを使った箇所と、自分で確かめた範囲：Copilot で記録と費用計算を補助。usage・実行時間・401 は terminal 出力で確認し、単価は上記料金ページを参照。
- 気づき・疑問：上記の費用の計算は 1 回の実測値での概算であるため、会話履歴が増えると入力 tokens も増えるため、月額も大きくは変動すると考えた。実用上はどのようなユーザのどのような用途を想定しているのかを絞ることで、試算の振れ幅を比較的小さくできるのではないかと考えた。

### 実装 の記録

<!-- 実装に取り組んだ場合だけ書きます。 -->

- 変更したところと理由：
- plan の差分（最後の行と、変わるリソース）：
- 変更の前後の結果（同じ質問での違い）：
- 戻し方（実際に戻した場合はその結果）：

### 発展1 の記録

<!-- 発展1 に取り組んだ場合だけ書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：
- API の仕様（認証・リクエストとレスポンスの形）：
- API キーの渡し方：
- 観測した失敗と、その原因・修正の根拠：
- 動作の結果（Lambda のログなど）：

### 発展2 の記録

<!-- 発展2 に取り組んだ場合だけ書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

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
