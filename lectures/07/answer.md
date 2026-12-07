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
- STEP 4 の `cloudfront_distribution_id`：EF9BFI0KMCA60
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
RequestId: 673020f7-5039-4548-adbc-5d89d3c9bd1f  Duration: 4130.80 ms    Billed Duration: 4500 ms   Memory Size: 128 MB     Max Memory Used: 90 MB     Init Duration: 368.83 ms
```
- 気づき・疑問：
  - 最初に `terraform output` の `api_gateway_url`（execute-api）を開いたところ `Missing Authentication Token` と出た。エラーかと思ったが、ログインのトークンなしで API を呼んだときの拒否であり、認証が働いている証拠だった。画面は `cloudfront_url` から開く、と区別する必要があると分かった。
  - `plan` で「36 to add, 0 to change, 0 to destroy」と、作成だけであることを apply の前に確認できた。削除や置き換えがないかを読む習慣が大事だと感じた。
  - 質問1回で、入力6トークン・出力342トークンが課金対象になることがログで分かった。会話を続けると履歴ぶん入力が増えるはずなので、使い方で料金が変わる。
  - 疑問：演習用アカウントの料金は、受講者と運営のどちらが負担するのか。（片付けを忘れたときの扱いも知りたい。）

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装 / 発展1 / 発展2
基礎
演習の STEP 1〜5 を行い、公開 URL でのログイン・質問・回答、ログイン前 API の 401、Lambda のログを確認した。実装・発展1・発展2 は未着手。
- 基礎の記録：
  - 動作：質問を送り回答が返った。モデルは `us.amazon.nova-lite-v1:0`、入力6・出力342トークン、実行時間は約4.1秒。
  - 公開範囲：画面は CloudFront で配信。API は Cognito のトークンがないと 401（`curl` で確認）。ログインできるのは `allowed_emails` のアドレスだけ（problem.md の説明。自分では未確認）。
  - 構成：CDN は CloudFront、画面の保存は S3、認証は Cognito、API の入口は API Gateway、処理は Lambda、回答生成は Bedrock（Nova Lite）、ログは CloudWatch Logs。
  - 月額試算（推論のみ）：月20,000回、単価は講義資料の Nova Lite（入力 $0.06、出力 $0.24 / 100万トークン）で計算。今回のログの量なら約 $1.65、履歴で入力が2,000トークンに増えるなら約 $4.04。ほかのサービスの料金と無料枠は未確認。
- AI ツールを使った箇所と、自分で確かめた範囲：AI（Claude）は手順の解説、ログの読み方の説明、月額の計算、下書き作成に使った。コマンドの実行と、画面・ログ・401 の確認は自分で行った。
- 気づき・疑問：演習欄の「気づき・疑問」と同じ。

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
