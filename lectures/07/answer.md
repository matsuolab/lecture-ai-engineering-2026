# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
`Releasing state lock. This may take a few moments...`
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
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::801829805030:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }

```

- STEP 4 の apply の最後の行：`website_bucket_name = "simplechat-web-f899c3c58592e9d57bc0a3c4db"`
- STEP 4 の `cloudfront_distribution_id`：`"E2D1MA0DH9U0DE"`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401 `
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
Bedrock response: {"output": {"message": {"content": [{"text": "松尾研のAIエンジニアリング講座の内容に関する質問には、できる限り的確に回答するよう努めますが、具体的な内容によっては限界があるかもしれません。講座が提供する最新の技術や理論に関する質問であれば、一般的な知識に基づいて回答することができます。\n\n以下は、AIエンジニアリングでよく取り上げられるトピックの一部です：\n\n1. **機械学習の基礎**：モデルの選定、トレーニング、評価、ハイパーパラメータの調整など。\n\n2. **深層学習**：ニューラルネットワークの構造、活性化関数、バックプロパゲーション、CNN、RNNなど。\n\n3. **データの前処理**：データのクリーニング、正規化、変換、データ拡張など。\n\n4. **自然言語処理（NLP）**：テキストデータのベクトル化、トピックモデリング、言語モデルなど。\n\n5. **強化学習**：エージェント、環境、報酬関数、Q学習、政策勾配法など。\n\n6. **モデルのデプロイメント**：モデルの保存、ロード、APIの作成、クラウドサービスの使用など。\n\n具体的な質問やコードの例があれば、それに合わせてより詳細な回答を提供できるかもしれません。何か質問があれば、ぜひ教えて下さい！😊"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 289, "outputTokens": 310, "totalTokens": 599, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
```

- 気づき・疑問：
 演習では言われた事をただやるだけに終始してしまった。
## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：app/mcp_server.py に get_lecture_summaryのToolを追加
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作：公開URLにアクセスし、ログイン後に質問への回答が返ることを確認認証なしのAPIアクセスでは401 Unauthorizedとなることを確認
  - 公開範囲：画面は公開URLからアクセスできるが、チャットAPIの利用にはログインが必要
  - 構成：CloudFront、S3、Cognito、API Gateway、Lambda、LLM APIで構成されている
- AI ツールを使った箇所と、自分で確かめた範囲：
  - AIツールを使った箇所：Git、Terraform、AWS CLI、curlコマンド
  - 自分で確かめた範囲：Terraformのデプロイ、公開URLへのアクセス、APIへのcurl実行、401 Unauthorizedの確認
- 気づき・疑問：Terraformを使うと、複数のAWSサービスをコードからまとめて構築できることが分かった。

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
