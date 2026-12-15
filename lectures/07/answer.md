# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：website_bucket_name = "simplechat-web-66224acc9c315a407b771dab60"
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
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::801829805030:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }

```

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-66224acc9c315a407b771dab60"
- STEP 4 の `cloudfront_distribution_id`：cloudfront_distribution_id = "E2NNCYFRUTJ0EL"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：curl: option : blank argument where content is expected
curl: try 'curl --help' or 'curl --manual' for more information
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

2026-12-06T16:04:03.011000+00:00 2026/12/06/[$LATEST]a9d258521afb420aae68a4337119eb48 Using model: us.amazon.nova-lite-v1:0
2026-12-06T16:04:05.384000+00:00 2026/12/06/[$LATEST]a9d258521afb420aae68a4337119eb48 Bedrock response: {"output": {"message": {"content": [{"text": "AWS（Amazon Web Services）は、Amazonが提供するクラウドコンピューティングプラットフォームです。AWSは、企業や個人が柔軟性、拡張性、およびコスト効率の高い方法でITリソースを利用できるようにする幅広いサービスを提供しています。\n\n以下に、AWSの主要なサービスカテゴリーとその例を挙げます：\n\n### 1. **コンピューティング**\n   - **Amazon EC2 (Elastic Compute Cloud)**: 仮想サーバー (インスタンス) を提供します。\n   - **AWS Lambda**: イベント駆動のサーバーレスコンピューティングプラットフォームです。\n\n### 2. **ストレージ**\n   - **Amazon S3 (Simple Storage Service)**: オブジェクトストレージサービスで、データのバックアップやアーカイブに適しています。\n   - **Amazon EBS (Elastic Block Store)**: ブロックレベルのストレージボリュームを提供します。\n\n### 3. **データベース**\n   - **Amazon RDS (Relational Database Service)**: マネージドデータベースサービスで、MySQL、PostgreSQL、Oracle、SQL Serverなどサポートしています。\n   - **Amazon DynamoDB**: ドキュメントおよびキー値ストアとして利用できるマネージドNoSQLデータベースサービスです。\n\n### 4. **ネットワークとコンテンツデリバリー**\n   - **Amazon VPC (Virtual Private Cloud)**: プライベートなセグメント内でリソースをホストするための専用ネットワークを提供します。\n   - **Amazon CloudFront**: コンテンツデリバリーネットワーク (CDN) サービスで、高速かつ安全な方法でコンテンツを配信します。\n\n### 5. **セキュリティとコンプライアンス**\n   - **AWS IAM (Identity and Access Management)**: ユーザーとサービスへのアクセスを管理するためのサービスです。\n   - **AWS Key Management Service (KMS)**: 暗号化キーを管理するためのサービスです。\n\n### 6. **開発ツール**\n   - **AWS CodeCommit**: Git ベースのリポジトリサービスで、コードの保存と共同開発に使用できます。\n   - **AWS CodeBuild**: ビルドプロセスを管理するためのサービスです。\n\n### 7. **マネジメントとガバナンス**\n   - **AWS Config**: リソースの構成と関連性の追跡を行うサービスです。\n   - **AWS CloudTrail**:"}], "role": "assistant"}}, "stopReason": "max_tokens", "usage": {"inputTokens": 522, "outputTokens": 512, "totalTokens": 1034, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T16:04:05.392000+00:00 2026/12/06/[$LATEST]a9d258521afb420aae68a4337119eb48 REPORT RequestId: 756dee89-fc30-4ffb-8df5-2a3950b73256    Duration: 4207.56 ms Billed Duration: 4553 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 344.55 ms

- 気づき・疑問：デプロイが完了した。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：デプロイを実行
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
動作： 2026-12-06 16:04 UTC のLambdaログで、モデル us.amazon.nova-lite-v1:0 の呼び出しと回答を確認した。ログ上の使用量は入力522トークン・出力512トークン。実行時間は約4.21秒、最大メモリ使用量は90 MB（128 MB中）だった。
公開範囲： 画面はCloudFront経由で配信され、URLを知っていれば画面自体は開ける。ただし、ログインできるのは allowed_emails に登録された招待ユーザーだけで、利用者自身のサインアップは不可。チャットAPIのPOSTにはCognito認証が必要。S3バケットは非公開で、CloudFront経由の読み取りだけを許可する。
構成： CloudFront → S3（フロントエンド配信）、Cognito（ユーザー認証）、API Gateway REST API（POST /chat の認証）→ Lambda（Python 3.14、128 MB、30秒タイムアウト）→ Amazon Bedrock（Nova Lite）。LambdaのログはCloudWatch Logsに保存する。

- AI ツールを使った箇所と、自分で確かめた範囲：説明は自分の実行結果とリポジトリ内の設定を照合した。自分ではTerraformのapply完了とLambdaログを確認し、Nova Liteの呼び出し、回答、トークン数（入力522・出力512）、実行時間を確かめた。

- 気づき・疑問：デプロイに関して一連の流れを確認した。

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
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：


