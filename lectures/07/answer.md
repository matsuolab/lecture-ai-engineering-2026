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
      + source_code_hash               = "ViUGuAuVGZr3M5rOjdYeXB0JTR2TFVdsZfFalmfvEOc="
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
              + "MODEL_ID" = "us.amazon.nova-lite-v1:0"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`："E3NAVHJ3B9J47M"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-06T15:40:26.242000+00:00 2026/12/06/[$LATEST]3dc1914fc133453f9a3b3a9cfb144e7f Using model: us.amazon.nova-lite-v1:0
2026-12-06T15:40:27.329000+00:00 2026/12/06/[$LATEST]3dc1914fc133453f9a3b3a9cfb144e7f Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！私はオープンソースの言語モデルに基づいたチャットボットです。具体的なモデル名は共有できませんが、多くの情報を理解し、さまざまな質問に回答できるよう設計されています。\n\nあなたがどんな質問や話題について興味があっても、お手伝いできることがあれば教えてください！初めてのチャットボットとのやり取りを楽しんでくださいね。どんな質問でもどうぞ！"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 16, "outputTokens": 89, "totalTokens": 105, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T15:40:27.343000+00:00 2026/12/06/[$LATEST]3dc1914fc133453f9a3b3a9cfb144e7f REPORT RequestId: 601a971d-9e06-4d98-9b30-6e3966f92731      Duration: 3202.32 ms    Billed Duration: 3538 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 335.28 ms
```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- 取り組んだレベル：基礎 
- やったこと：`us.amazon.nova-lite-v1:0` を用いたチャットアプリを AWS（`us-east-1`りーじょん）にデプロイし
- 基礎の記録
動作：モデル→`us.amazon.nova-lite-v1:0`
　　　トークン→"inputTokens": 16, "outputTokens": 89, "totalTokens": 105, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}
公開範囲：ネット上にあるが、ログイン認証が必要
構成：cloudfront,S3,cognito,aptgateway,lamba,bedrock
月額試算：公開情報によると、単価（米国東部・バージニア北部リージョン）は、
- 入力：$0.06 / 100万トークン（$0.00000006 / トークン）
- 出力：$0.24 / 100万トークン（$0.00000024 / トークン）

試算の前提
月間質問数：利用者 100 人 × 1 日 10 回 × 20 営業日 = 20,000 回 / 月
1 回あたりのトークン数：約100で、複数回会話するとしたら、800程度と予想。
よっておよそ2＄程度の想定。

- AI ツールを使った箇所と、自分で確かめた範囲：演習は動画をみながら自分でやり、基礎はAIにアドバイスをききながら自分で実施した。
- 気づき・疑問：説明いただいた点は理解したが、それぞれまだどういった役割なのかを身をもって実感できていないので時間をかけて実装以降もやってみたい。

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

- 片付けの状況： 後で行う（予定の時期：来週の締め切り　　）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
