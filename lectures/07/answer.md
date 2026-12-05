# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：  + website_bucket_name        = (known after apply)
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```  # aws_lambda_function.chat will be created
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

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-a48c061ec3f01982322949193d"
- STEP 4 の `cloudfront_distribution_id`：cloudfront_distribution_id = "EGZBVN2RFOHSZ"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```2026-12-05T05:43:47.232000+00:00 2026/12/05/[$LATEST]6c3d4c30a5b8444bb0c09e9be33bb1b2 Using model: us.amazon.nova-lite-v1:0
2026-12-05T05:43:48.326000+00:00 2026/12/05/[$LATEST]6c3d4c30a5b8444bb0c09e9be33bb1b2 Bedrock response: {"output": {"message": {"content": [{"text": "初めまして！お会いできて嬉しいです。私はAIアシスタントで、いろいろなお手伝いや質問にお答えできますよ。何かお手伝いできることはありますか？どうぞお気軽にお尋ねください！"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 5, "outputTokens": 55, "totalTokens": 60, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T05:43:48.333000+00:00 2026/12/05/[$LATEST]6c3d4c30a5b8444bb0c09e9be33bb1b2 REPORT RequestId: 79fa3118-fe4b-40c0-bcdb-ae1d838491f4        Duration: 2895.55 ms    Billed Duration: 3225 ms        Memory Size: 128 MB Max Memory Used: 90 MB  Init Duration: 329.26 ms
2026-12-05T05:44:54.754000+00:00 2026/12/05/[$LATEST]6c3d4c30a5b8444bb0c09e9be33bb1b2 Using model: us.amazon.nova-lite-v1:0
2026-12-05T05:44:56.416000+00:00 2026/12/05/[$LATEST]6c3d4c30a5b8444bb0c09e9be33bb1b2 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！いろいろなことができますよ。以下にいくつかの例を挙げています：\n\n1. **質問への回答**\n   - 一般的な知識や事実に関する質問にお答えします。\n   - 科学、歴史、技術など幅広い分野についての情報を提供します。\n\n2. **情報の提供**\n   - 天気予報やニュースの概要をお知らせします。\n   - 料理レシピや健康に関するアドバイスを提供します。\n\n3. **文章の作成**\n   - メールや手紙、エッセイなどの文章を作成します。\n   - ビジネス文書やレポートの作成をお手伝いします。\n\n4. **学習のお手伝い**\n   - 数学、物理、化学などの問題の解き方を説明します。\n   - 言語学習のサポートや単語の翻訳もできます。\n\n5. **プログラミングのサポート**\n   - コードのデバッグやプログラムの説明をします。\n   - アルゴリズムやデータ構造についての質問にお答えします。\n\n6. **エンターテイメント**\n   - 映画や本、音楽についてのおすすめをご提案します。\n   - クイズやゲームで楽しむこともできます。\n\n他にもいろいろなことができるので、何か具体的なリクエストがあれば、ぜひ教えてください！"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 68, "outputTokens": 291, "totalTokens": 359, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T05:44:56.418000+00:00 2026/12/05/[$LATEST]6c3d4c30a5b8444bb0c09e9be33bb1b2 REPORT RequestId: efd82131-2421-4803-8a21-0fd9b8dd0e80        Duration: 1665.26 ms    Billed Duration: 1666 ms        Memory Size: 128 MB Max Memory Used: 90 MB

```

- 気づき・疑問：簡単に作れるが、セキュリティの観点（誰がアクセスできるか）と、ログや課金のアラートを作って、コストの管理も重要。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 
- やったこと：モデルの変更 lite => micro
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
```

Terraform used the selected providers to generate the following execution
plan. Resource actions are indicated with the following symbols:
  ~ update in-place

Terraform will perform the following actions:

  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
        tags                           = {}
        # (32 unchanged attributes hidden)

      ~ environment {
          ~ variables = {
              ~ "MODEL_ID"                = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
                # (1 unchanged element hidden)
            }
        }

        # (3 unchanged blocks hidden)
    }

Plan: 0 to add, 1 to change, 0 to destroy.

Changes to Outputs:
  ~ model_id                   = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
```
```
lite：usage: {"inputTokens": 68, "outputTokens": 291, "totalTokens": 359, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
micro：usage: {"inputTokens": 5, "outputTokens": 215, "totalTokens": 220, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
```
- AI ツールを使った箇所と、自分で確かめた範囲： 
  - microの方が回答がシンプル。tokens数も少ない
  - liteとmicroで同じ質問数/token数としたとしても、5000円ぐらいの差が発生する
  - liteとmicroでは主となる用途が異なる。microは入力がtextのみで、liteはテキスト、画像、動画などマルチに利用できる。要約、分類、抽出、チャット、短い文章生成はmicroでも可能であるが、画像解析、文書・動画の理解、一般的な生成はliteが優れている。高速で処理したいテキストレベルのみであれば、microがコスト的にメリットがある。
- 気づき・疑問：
  - 選択するモデルによって費用が異なる。コストメリットも踏まえた、用途に応じた使い分けが必要。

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
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-XXXXXXXXX-us-east-1 を削除しました。
