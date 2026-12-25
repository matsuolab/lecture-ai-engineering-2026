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
- STEP 4 の `cloudfront_distribution_id`："E15FPR0QBKPK4D"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
Using model: us.amazon.nova-lite-v1:0
Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどのようなお手伝いが必要ですか？何か質問や話したいことがありましたら、遠慮なくお知らせください。元気に過ごせていますか？"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 38, "totalTokens": 40, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
REPORT RequestId: [実際のRequestId] Duration: 5776.06 ms Billed Duration: 6127 ms Memory Size: 128 MB Max Memory Used: 92 MB Init Duration: 350.78 ms
```

- 気づき・疑問：
  - 今回の演習を通じて、Terraformを使うことで、複数のAWSリソースをコードでまとめて構築・管理できることを理解した。
  - また、CloudFront、S3、Cognito、API Gateway、Lambda、Amazon Bedrockなど、複数のサービスを連携させることで、認証機能付きのAIチャットボットを構築できることが分かった。
  - 特に、ログアウト状態ではAPIがHTTP 401を返すことや、CloudWatch LogsでLambdaからBedrockへのリクエストと応答を確認できたことから、認証制御やサービス間の連携を実際に確認できた点が印象に残った。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装 / 発展1
- やったこと：
  - Terraformを使ってAWS上に認証機能付きAIチャットボットの環境を構築した。
  - CloudFront、S3、Cognito、API Gateway、Lambda、Amazon Bedrockなどのサービスを連携させ、ログイン後にチャットボットを利用できることを確認した。
  - また、ログアウト状態ではAPIへのアクセスが拒否されることを確認した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作：
    - 実行日時：2026年11月30日 22:39
    - 使用モデル：us.amazon.nova-lite-v1:0（Amazon Nova Lite）
    - 入力トークン数：857
    - 出力トークン数：338
    - 合計トークン数：1,195
    - Lambda実行時間：約2.98秒
    - 最大メモリ使用量：92 MB
    - チャット画面から質問を送信すると、AIから回答が返ってくることを確認した。
  - 公開範囲：
    - チャット画面はCloudFront経由でアクセスできる。
    - チャットの利用にはCognitoによる認証が必要である。
    - Cognitoでは管理者が作成したユーザーのみ利用できる設定になっており、一般ユーザーによる自由な新規登録は許可されていない。
    - メールアドレスは検証対象として設定されている。
    - ログアウト状態でAPIにアクセスするとHTTP 401が返り、未認証でのAPI利用が拒否されることを確認した。
  - 構成：
    - CloudFront：Web画面を配信する。
    - S3：Web画面のファイルを保存する。
    - Cognito：ユーザー認証とログインを管理する。
    - API Gateway：APIリクエストを受け付け、認証を行う。
    - Lambda：Pythonでチャット処理を実行する。
    - Amazon Bedrock：Nova Liteを利用してAIの回答を生成する。
    - CloudWatch Logs：Lambdaの実行ログを記録する。
    - IAM：AWSサービス間のアクセス権限を管理する。
    - Terraform：AWSリソースをコードで構築・管理する。
  - 月額試算：
    - 使用モデル：us.amazon.nova-lite-v1:0
    - 入力料金：100万トークンあたり $0.06
    - 出力料金：100万トークンあたり $0.24
    - 1回あたりの入力トークン数：857
    - 1回あたりの出力トークン数：338
    - 1回あたりの料金：約 $0.000133
    - 月間利用回数：20,000回（100人 × 1日10回 × 20日）
    - 月額料金：約 $2.65

    ※ 今回の実測値を毎回の平均値と仮定した概算。  
    ※ Lambda、API Gateway、CloudFront、S3、CloudWatch Logsなどの料金は含まない。
- AI ツールを使った箇所と、自分で確かめた範囲：
  - AIツールは、TerraformやAWSの設定内容の理解、コマンドの実行方法、CloudWatch Logsの読み方、AWSリソースの役割の整理に利用した。
  - 自分でTerraformによる環境構築、Cognitoでのログイン、チャットボットへの質問と回答、未認証状態でのAPIアクセス（HTTP 401）、CloudWatch Logsの確認、terraform state listによるリソースの確認を行った。
- 気づき・疑問：
  - Terraformを使うことで、複数のAWSリソースをコードでまとめて構築・管理できることを理解した。
  - CloudFront、S3、Cognito、API Gateway、Lambda、Amazon Bedrockなど、複数のサービスを連携させることで、認証機能付きのAIチャットボットを構築できることが分かった。
  - また、CloudWatch Logsを確認することで、AIの利用状況やLambdaの実行時間などを把握できることが分かった。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：
  - simplechat/terraform/terraform.tfvars の model_id を us.amazon.nova-lite-v1:0 から us.amazon.nova-micro-v1:0 に変更した。
  - Nova LiteとNova Microの回答や処理時間の違いを確認するため、使用するモデルを変更した。
- plan の差分（最後の行と、変わるリソース）：
  - planの結果は Plan: 0 to add, 1 to change, 0 to destroy. だった。
  - TerraformのOutputsでは、model_id が us.amazon.nova-lite-v1:0 から us.amazon.nova-micro-v1:0 に変更されることを確認した。
  - リソースの変更内容は、Lambda関数の環境変数 MODEL_ID の変更である。
- 変更の前後の結果（同じ質問での違い）：
  - 変更前：Nova Lite（us.amazon.nova-lite-v1:0）でチャットが正常に動作することを確認した。
  - 変更後：Nova Micro（us.amazon.nova-micro-v1:0）でもチャットが正常に動作することを確認した。
  - Nova Microで「こんにちは」と質問した際、入力トークン数は2、出力トークン数は32だった。Lambdaの実行時間は初回約5.56秒、2回目以降は約0.76～1.62秒だった。
  - ただし、変更前後で質問内容や会話履歴が完全に同じ条件での比較はできていないため、処理時間や回答品質の優劣は断定できない。
- 戻し方と、戻した結果：
  - terraform.tfvars の model_id を us.amazon.nova-lite-v1:0 に戻した。
  - terraform plan -out=day7.tfplan を実行し、Plan: 0 to add, 1 to change, 0 to destroy. であることを確認した。
  - terraform apply day7.tfplan を実行した。
  - Apply complete! Resources: 0 added, 1 changed, 0 destroyed. と表示され、Nova Liteへの復元が完了した。

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：Google Gemini APIを使用した。モデルは gemini-3.5-flash-lite。
- API の仕様（認証・リクエストとレスポンスの形）：
  - HTTP POSTでGemini APIにリクエストを送信した。
  - 認証にはHTTPヘッダー x-goog-api-key を使用し、Content-Type は application/json とした。
  - リクエスト本文は、contents 配列の中に role と parts を指定する形式。role はユーザーの発言を user、AIの発言を model として送信した。parts の中に質問や会話内容を text として格納した。また、generationConfig で最大出力トークン数を512、temperatureを0.7、topPを0.9に設定した。
  - レスポンスはJSON形式で返され、回答本文は candidates[0].content.parts[0].text から取得した。トークン使用量は usageMetadata から取得できた。
- API キーの渡し方：
  - APIキーをソースコードに直接記述せず、AWS Secrets Managerに simplechat/gemini-api-key という名前で保存した。
  - TerraformでSecrets ManagerのシークレットARNを参照し、Lambdaの環境変数 GEMINI_API_KEY_SECRET_ARN に設定した。また、Lambdaの実行ロールに、対象のシークレットだけを読み取れる secretsmanager:GetSecretValue 権限を付与した。
  - LambdaのPythonコードでは、boto3のSecrets Managerクライアントを使ってAPIキーを取得し、Gemini APIへのリクエスト時に x-goog-api-key ヘッダーに設定した。取得したキーはLambdaのグローバル変数にキャッシュした。
- 観測した失敗と、その原因・修正の根拠：
  - 今回、Gemini APIの単体テストではHTTP 200が返り、正常に回答を取得できた。LambdaからのGemini API呼び出しでもエラーは発生しなかった。
  - APIキーの保存先について、最初はAWS Systems Manager Parameter Storeを使用したが、課題の指示に従いAWS Secrets Managerに変更した。その後、Parameter Storeに保存していたパラメータを削除した。
  - また、Bedrockに戻した後のCloudWatch Logsでは、最初のBedrock呼び出しで ThrottlingException が発生した。ログに Switching to the shared Bedrock role と記録されており、授業用の共有Bedrockロールに切り替えて再試行した結果、正常に回答を取得できた。
- 動作の結果（Lambda のログなど）：
  - CodespacesからGemini APIに直接リクエストを送信し、HTTP 200と回答を確認した。Lambdaからの呼び出しでも正常に動作し、Webアプリから質問するとGeminiの回答が返ってきた。
  - CloudWatch Logsでは以下を確認した。
    - Using model: gemini-3.5-flash-lite
    - Gemini API key loaded from Secrets Manager
    - Calling Gemini API
    - Token usage: {"promptTokenCount": 9, "candidatesTokenCount": 84, "totalTokenCount": 93, ...}
  - Lambdaの実行時間は約3.23秒だった。エラーなく処理が終了した。
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：
  - 発展1の終了後、LambdaのPythonコードとTerraform設定をBedrock用に戻し、terraform.tfvars のモデルIDも us.amazon.nova-lite-v1:0 に戻した。
  - Terraformのplan結果は以下のとおり。
    Plan: 0 to add, 1 to change, 1 to destroy.
  - 削除対象はGemini APIキーを取得するために追加したIAMポリシー aws_iam_role_policy.chat_lambda_secrets であり、Lambda関数はBedrock用に更新された。
  - apply結果は以下のとおり。
    Apply complete! Resources: 0 added, 1 changed, 1 destroyed.
  - CloudWatch Logsでは以下を確認した。
    Using model: us.amazon.nova-lite-v1:0
  - また、Bedrockへの直接呼び出しは ThrottlingException となったが、授業用の共有Bedrockロールへの切り替え後に正常な回答を取得できた。Webアプリでも回答が返ることを確認した。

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
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：Versions: 21 件を削除しました。DeleteMarkers: 12 件を削除しました。バケット xxx を削除しました。
