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
- STEP 4 の `cloudfront_distribution_id`：E2LWOHQH2JH7IS
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-09T09:38:06.869000+00:00 2026/12/09/[$LATEST]f942e715dd76464a94e5db9ab2d4c713 Using model: us.amazon.nova-lite-v1:0
2026-12-09T09:38:10.744000+00:00 2026/12/09/[$LATEST]f942e715dd76464a94e5db9ab2d4c713 Bedrock response: {"output": {"message": {"content": [{"text": "私はオープンソースの人工知能アシスタントで、様々な質問に答え、タスクの支援、情報の提供などを行っています。具体的には、テキストベースの情報に基づいて回答を生成し、学習したデータを活用して質問に対応します。開発・提供団体は特定の組織や企業ではなく、広くコミュニティーベースで行われています。何か質問や話したいことがあれば、お気軽に聞いてください。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 6, "outputTokens": 105, "totalTokens": 111, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-09T09:38:10.749000+00:00 2026/12/09/[$LATEST]f942e715dd76464a94e5db9ab2d4c713 REPORT RequestId: af2f1a9f-c6b3-4ded-834d-3e5d93617f74    Duration: 5629.90 ms    Billed Duration: 5977 ms        Memory Size: 128 MB     Max Memory Used: 92 MB  Init Duration: 346.15 ms
```

- 気づき・疑問：  
認証されていないリクエストはLambdaまで届かないので、不正なアクセスで課金が増えることはないことを知った。
## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：初回デプロイと動作の確認
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作:  
  2026-12-09 09:38（UTC）に画面から質問を1回送った。使ったモデルは us.amazon.nova-lite-v1:0。トークン数は入力6・出力105・合計111。Lambda の実行時間は 5629.90 ms（課金対象 5977 ms）、メモリは128MB中92MBを使用。初回の起動時間（Init Duration）は 346.15 ms

  - 公開範囲:  
    - 画面の URL：誰でも開けるが、ログインしないとチャットは使えない
    - API：ログインせずに呼ぶと API Gateway が 401 を返し、Lambda は呼ばれない
    - サインアップは画面からはできない。ログインできるのはallowed_emails に書いたアドレスだけ
  - 構成:  
    - 画面の配信（CloudFront）：aws_cloudfront_distribution.website、aws_cloudfront_origin_access_control.website
    - 画面ファイルの保存（S3）：  
    aws_s3_bucket.website とその CORS・ポリシー・公開ブロックの設定、aws_s3_object.*（index.html・config.js・JS・CSS）
    - 利用者の認証（Cognito）：  
    aws_cognito_user_pool.chatbot、aws_cognito_user_pool_client.chatbot、aws_cognito_user.allowed[0]
    - API の入口（API Gateway）：aws_api_gateway_rest_api.chatbot、resource・method・integration・response の各リソース、authorizer.cognito、deployment.chatbot、stage.prod
    - アプリの処理（Lambda）：  
    aws_lambda_function.chat、aws_lambda_permission.api_gateway、aws_iam_role.chat_lambda、aws_iam_role_policy_attachment.chat_lambda_basic
    - 回答の生成（Bedrock）：  
    専用のリソースはなく、aws_iam_role_policy.chat_lambda_bedrock（呼び出す権限）と Lambda の環境変数 MODEL_ID で指定している
    - ログ（CloudWatch Logs）：  
    aws_cloudwatch_log_group.chat_lambda
  - 月額試算
    - 一か月の利用者数の仮定: 利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回
    - 使ったモデル（terraform output model_id）の入力・出力の単価: Amazon Bedrock の料金ページ（Standard Tier）で、Nova Lite は入力 $0.06/100万tokens、出力 $0.24/100万tokens
    - 1回あたりのトークン数：4往復の会話を2回行い、ログの usage 8回分を平均した。入力 約630 tokens、出力 約395 tokens。
    - 推論の月額: 20,000 ×（630 × $0.06/1M ＋ 395 × $0.24/1M）＝ 約 $2.65/月
    - 推論以外（無料利用枠を引く前）：Lambda 約 $0.25、API Gateway 約 $0.07、CloudFront 約 $0.06、S3 ほぼ $0、CloudWatch Logs 約 $0.03。合計 約 $0.41/月。推論と合わせて 約 $3.06/月。
    - 無料利用枠：2025年7月15日以降に作られたアカウントは12か月の無料枠はない。ずっと無料の枠は残っており、Lambda、CloudFront、CloudWatch Logsは、今回の想定の利用量なら枠内に収まる。API Gateway の毎月100万回の枠と S3 の5GBの枠は、2025年7月15日より前のアカウント向けの12か月の枠で、新しいアカウントではクレジットで払う扱いになる。講座のアカウントで `aws freetier get-free-tier-usage` を実行すると無料枠の項目は空で、`aws freetier get-account-plan-state` は「このアカウントのデータがない」（ResourceNotFoundException）だった。講座のアカウントは運営の組織の下で作られており、個人のアカウントの無料プランやクレジットは使われていないと考えられる。

- AI ツールを使った箇所と、自分で確かめた範囲：
  - AI（Claude）を使った箇所：エラーの原因の切り分け（Bedrock の ThrottlingException、認証情報の切れ、ディレクトリの間違い）、Terraform・Lambda などの用語の説明。構成。アカウントのクレジットstatusの確認。
  - 自分で確かめた範囲: 月額試算の計算と、推論以外のサービスの単価の見積もり、ログの確認
  
- 気づき・疑問：  
構成を見ると今回デプロイしたシステムは様々な部品からなるということが判明した。しかし予想以上にその部品の種類は豊富でそれらを管理することはかなり負担であり、Terraformの意義を感じた。今後これらをAIに完全に任せるためにはどのような仕組みを気づけばよいのだろうか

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
