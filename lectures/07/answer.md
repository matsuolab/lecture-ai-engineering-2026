# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：  Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：
```text
{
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
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::801829805030:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }


```

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-22444562e4ab2e7fd2f7b6840d"
- STEP 4 の `cloudfront_distribution_id`："E3AIJYW968FS4X"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-13T10:27:14.645000+00:00 2026/12/13/[$LATEST]f8b1ddbc43f742e88bc2698fd08b1669 Using model: us.amazon.nova-lite-v1:0
2026-12-13T10:27:15.740000+00:00 2026/12/13/[$LATEST]f8b1ddbc43f742e88bc2698fd08b1669 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどのようなお手伝いが必要ですか？何か質問があれば、お気軽に聞いてくださいね。元気ですか？"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 33, "totalTokens": 35, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-13T10:27:15.745000+00:00 2026/12/13/[$LATEST]f8b1ddbc43f742e88bc2698fd08b1669 REPORT RequestId: ec020063-cb37-4374-a8ce-69d31ae889da      Duration: 2884.37 ms      Billed Duration: 3226 ms        Memory Size: 128 MB     Max Memory Used: 90 MB    Init Duration: 341.31 ms
```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：AWSの設定の指示に従い、Bedrock LLM チャットボットを作成した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - **動作**：CloudFront の公開 URL（https://dty76g9h0d6zz.cloudfront.net/）にアクセスし、Cognito ユーザーでログイン後、Amazon Bedrock 経由でチャット応答が返ってくることを確認した。
  - **公開範囲**：
    - フロントエンド（CloudFront）はインターネットからアクセス可能だが、Cognito 認証（メールアドレス・パスワード）がないとチャット画面に進めないことを確認した。
    - バックエンド API（API Gateway）に直接トークンなしでリクエストを送ると `401 Unauthorized` が返り、未認証アクセスが遮断されることを確認した。
  - **構成**：CloudFront + S3（フロントエンド配信）、Amazon Cognito（ユーザー認証）、API Gateway + AWS Lambda（バックエンド処理）、Amazon Bedrock（LLM 推論）のサーバーレス構成。Terraform でプロビジョニングした。
  - **月額試算（Bedrock 推論コスト）**：
    - 仮定：利用者 100 人 × 1 日 10 回 × 20 日 ＝ **20,000 回 / 月**
    - モデル：Amazon Nova Lite（`us-east-1`、オンデマンド）
    - 単価：入力 $0.06 / 100万トークン、出力 $0.24 / 100万トークン
    - 実測トークン数（STEP 5 ログより）：入力 62 トークン、出力 210 トークン
    - 計算式：20,000 × (62 × $0.06 / 1,000,000 ＋ 210 × $0.24 / 1,000,000) ＝ $0.0744 ＋ $1.008 ＝ **$1.0824 / 月（約 $1.08）**
- AI ツールを使った箇所と、自分で確かめた範囲：
     - AWS のログイン設定やエラー確認コマンドの意味、編集するファイルの場所を確認した
     - トークン数をもとにした月額料金の計算と、記録の文章を整理した。
     - AWS へのログインと、自分のアカウント ID の一致を確認した
     - 設定ファイルの書き換え・反映、およびブラウザからのチャット動作を確認した
     - ログインせずにアクセスした際にエラー（401）で弾かれることを確認した。
     - ログから実際のトークン数を読み取り、料金ページでモデルの単価を確認した。
- 気づき・疑問：
     - 金銭的な問題もあるため実行しないが、目的に応じたモデルの設定について、チャット画面上で確認できるか実行してみたい。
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
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
バケット ************ を削除しました。