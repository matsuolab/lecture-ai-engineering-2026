# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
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
```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`："E3B7O9J9ONJ6TJ"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-05T08:23:13.293000+00:00 2026/12/05/[$LATEST]b4e53cdaa2a84099ad2d5fe99fde6825 Using model: us.amazon.nova-lite-v1:0
2026-12-05T08:23:14.092000+00:00 2026/12/05/[$LATEST]b4e53cdaa2a84099ad2d5fe99fde6825 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどんなお手伝いをしましょうか？何か質問や話したいことがあれば、遠慮なく教えてくださいね。元気に過ごせていますか？"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 37, "totalTokens": 39, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T08:23:14.094000+00:00 2026/12/05/[$LATEST]b4e53cdaa2a84099ad2d5fe99fde6825 REPORT RequestId: e5a3b3c3-1d1f-43cb-9e7a-3fed962f48e0 Duration: 2613.06 ms    Billed Duration: 2980 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 366.12 ms
```

- 気づき・疑問：Terraformのplanで作成予定の36リソースを確認し、applyでも36リソースが作成された。ログイン前のAPIアクセスは401となり、未認証のリクエストが拒否されることを確認できた。また、Lambdaのログから、Amazon Bedrockのus.amazon.nova-lite-v1:0が呼び出され、回答が返ったことを確認した。画面の表示だけでなく、認証とバックエンドのログを分けて確認する重要性が分かった。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：Terraformを使ってAWS上にウェブアプリの環境を構築し、認証前のAPI応答と、LambdaからBedrockを呼び出した際のログを確認した。planとapplyの作成件数を照合し、モデル名・回答内容・トークン数・実行時間を記録した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
動作： planは「36 to add, 0 to change, 0 to destroy」、applyは「36 added, 0 changed, 0 destroyed」となり、予定した件数のリソースが作成された。Lambdaのログにはモデルの回答が記録され、入力2・出力37・合計39トークンだった。実行時間は2,613.06ms、最大メモリ使用量は90MBだった。
公開範囲： 未ログインのAPIリクエストはHTTP 401となった。
構成： 記録からCloudFront、チャット処理用Lambda、Amazon Bedrockの利用を確認した。LambdaはPython 3.14、メモリ128MB、リージョンはus-east-1で、Bedrockの利用モデルはus.amazon.nova-lite-v1:0だった。
月額試算： 家族4人が全体で1日15往復、月450回利用すると仮定した。Amazon Nova Liteへの入力を1回平均1,000トークン、出力を300トークンとすると、モデル利用料は月約$0.06となる。Lambdaは128MB・平均3秒で月約$0.003と見積もった。配信・保存・認証・API・ログの費用は構成確認後に加算する。常時課金リソースや有料固定プランがない前提で、暫定予算を月$1とした。無料枠・クレジット・税は試算に含めない。
- AI ツールを使った箇所と、自分で確かめた範囲：AIは実行記録の整理と考察文の作成補助に使用した。自分ではTerraformのplan・applyの結果、未ログイン時のAPI応答、Lambdaのモデル名・回答・実行情報を確認した。
- 気づき・疑問：環境の作成成功だけでなく、認証でアクセスを制限できることと、モデルが実際に回答したことを別々に確認する必要があると分かった。また、Lambdaでは実行時間と課金対象時間が異なり、今回のログではそれぞれ2,613.06msと2,980msだった。今後は公開範囲を構成定義から確認し、利用量を仮定した月額費用と、不要になったリソースの削除まで記録したい。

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
