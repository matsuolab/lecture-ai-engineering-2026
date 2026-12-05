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
- STEP 4 の `cloudfront_distribution_id`：E1M7L1X0O0LLWI
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-11-30T01:50:21.789000+00:00 2026/11/30/[$LATEST]420e1cd26de446fd9b8d223d085fa80b Using model: us.amazon.nova-lite-v1:0
2026-11-30T01:50:26.317000+00:00 2026/11/30/[$LATEST]420e1cd26de446fd9b8d223d085fa80b Bedrock response: {"output": {"message": {"content": [{"text": "Terraformは、インフラストラクチャをコードとして管理するツールです。クラウドサービスやネットワーク機器の構成や展開を自動化し、一貫性のある環境を簡単に再現できます。宣言型の設定ファイルを使用することで、インフラの状態を管理し、変更を効率的に実施することが可能になります。DevOpsやIaC（インフラストラクチャ・アズ・コード）の観点からも重要なツールです。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 14, "outputTokens": 97, "totalTokens": 111, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-11-30T01:50:26.330000+00:00 2026/11/30/[$LATEST]420e1cd26de446fd9b8d223d085fa80b REPORT RequestId: 0dc49cc6-72e0-455f-afa8-7cc6ee71fc7b    Duration: 6276.56 msBilled Duration: 6565 ms Memory Size: 128 MB     Max Memory Used: 92 MB  Init Duration: 288.06 ms
```

- 気づき・疑問：
- 気づき・疑問：
  - Terraformを使うことで、36個のAWSリソースをまとめて構築できることが分かった。
  - Cognitoによるログイン認証が機能し、認証情報なしでAPIにアクセスすると401エラーが返ることを確認できた。
  - Lambdaのログから、AIのトークン使用量や処理時間を確認できることが分かった。
  - Bedrockを直接呼び出した際には利用上限のエラーが発生したが、構築したチャットアプリでは正常に回答が得られた。共用環境への切り替えがどのように行われるのか、さらに理解を深めたい。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 
- やったこと：基礎の記録
基礎の記録
-　動作：Cognitoでログインし、チャットで質問するとAmazon Nova Liteから回答が返ることを確認した。
- 公開範囲：Web画面はCloudFront経由で公開されるが、ログインできるメールアドレスは許可したものに限定される。未認証のAPIアクセスはHTTP 401で拒否された。
- 構成：Terraformで36個のAWSリソースを構築。CloudFront、S3、Cognito、API Gateway、Lambda、Bedrock、CloudWatch Logsなどを利用した。
- 月額試算：100人が1日10回、月20日利用すると仮定。1回あたり入力14トークン、出力97トークンとして、Amazon Nova Liteのオンデマンド料金（入力100万トークンあたり$0.06、出力100万トークンあたり$0.24）で計算。月間の入力トークンは280,000、出力トークンは1,940,000となり、Bedrockの推論料金は月額約$0.48（約72円、1ドル150円換算）。他のAWSサービス料金は含まない。（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
- AI ツールを使った箇所と、自分で確かめた範囲：
ChatGPTを使い、AWSのSSO設定、Terraformの実行、ログの確認、月額料金の計算方法について助言を受けた。AWSリソースの構築、Cognitoでのログイン、チャットの応答、未認証APIアクセスのHTTP 401、Lambdaログの内容は自分で操作・確認した。
- 気づき・疑問：
少ないトークン数であればBedrockの推論料金は小さい一方、CloudFrontやLambdaなど他のAWSサービスの料金も考慮する必要があると分かった。実際の利用者数や質問内容によってトークン使用量が変わるため、ログを使って見積もりを見直すことも重要だと感じた。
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
