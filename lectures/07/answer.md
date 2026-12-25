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
- STEP 4 の `cloudfront_distribution_id`：cloudfront_distribution_id = "EZRZ52KB2V61Q"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-07T15:16:38.957000+00:00 2026/12/07/[$LATEST]bd3bac06c8564cbfa9c72f40510397e0 Using model: us.amazon.nova-lite-v1:0
2026-12-07T15:16:42.887000+00:00 2026/12/07/[$LATEST]bd3bac06c8564cbfa9c72f40510397e0 Bedrock response: {"output": {"message": {"content": [{"text": "東京大学の松尾岩沢研究室は、数学を専攻する研究室です。以下に松尾岩沢研究室の概要を紹介します。\n\n### 研究室の概要\n\n*   **研究分野**: 数学、特に代数学、代数幾何学、数論、ホモロジー代数学など\n*   **研究室長**: 松尾岩沢教授\n*   **所属**: 東京大学理学部数学科\n\n### 研究室の活動\n\n松尾岩沢研究室では、数学のさまざまな分野における研究を行っています。研究室では、代数学、代数幾何学、数論、ホモロジー代数学などの分野において、新しい理論や定理の発見を目指しています。研究室では、研究室長である松尾岩沢教授をはじめとする教員や大学院生、学部生が協力して、数学の研究を進めています。\n\n### 研究室の特徴\n\n松尾岩沢研究室は、数学の研究に特化した研究室です。研究室では、数学の基礎的な理論から応用的な研究まで、幅広い分野の研究を行っています。研究室のメンバーは、数学の研究に情熱を持ち、高い学問的水準を目指しています。研究室では、研究室長をはじめとする教員や大学院生、学部生の交流が活発に行われており、互いに刺激を与え合いながら研究を進めています。\n\n### 研究室の活動の成果\n\n松尾岩沢研究室の研究活動は、数学の分野において多くの成果を上げています。研究室のメンバーは、数学の分野における重要な定理や理論の発見に貢献し、多くの学術論文を発表しています。研究室の活動は、数学の研究に大きな影響を与え、数学の分野における日本の研究水準を高めることに貢献しています。\n\n以上が、東京大学の松尾岩沢研究室の概要です。数学の研究に興味がある方や、数学の研究に携わりたいと考えている方は、松尾岩沢研究室の活動に注目してみてはいかがでしょうか。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 407, "outputTokens": 489, "totalTokens": 896, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T15:16:42.898000+00:00 2026/12/07/[$LATEST]bd3bac06c8564cbfa9c72f40510397e0 REPORT RequestId: 6623711b-2f71-4e11-8a01-98dad420fff6    Duration: 5878.10 ms    Billed Duration: 6233 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 354.12 ms
```

- 気づき・疑問：
レスポンス401は、有効な認証情報がないため、リクエストが拒否されたことを示す。
最近さくらインターネットで、各種LLMが使えるようになったが、amazonではもっと多様なLLMを使用できることを知った。今後いろいろと使ってみたい。
## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：実装  
- やったこと：problem.mdにそって、基礎と実装を順番に進めた。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：terraformを使用してAWS環境にデプロイし、その後ブラウザから動作を確認した。「東京大学の松尾研究室について教えてください。」とプロンプトに入力すると、回答を得た。公開範囲は、私のアカウント・パスワードを知っているもののみである。
構成　CloudFront　画面の配信、S3　画面ファイルを保存、CoGnito　利用者認証、API Gateway　トークンを検証、Lambda　アプリの処理、Bedrock　回答を生成・外部LLM役である。
動作
　時刻21時16分(日本時間)、inputTokens": 407, "outputTokens": 489, "totalTokens": 896, モデル名　us.amazon.nova-lite-v1:0　実行時間6233 msである。
公開範囲　ログイン画面は認証なしで表示されるが、IDパスワードによって認証後に使用可能である。認証情報なしで呼び出すと、401で拒否されることをcurlコマンドで確認した。


４　月額試算　自分が使うでもいいし。公開して想定を書けばよい。
自分専用のAIエージェントであるので、1日100回使用するとする。
一か月で3000回である。一回input400トークン、output500トークンとすると、
Bedrockの費用は、400*3000*0.06/1000000+500*3000*0.24/1000000 = 0.432ドル/月
このほか、サーバ、ネットワーク転送、S3、CloudFront、Cognito、API Gateway、Lambdaの費用が必要である。
geminiに教えてもらったところ、月額概算は、AmazonCloufFront0.118ドル、AWS Lambda 0.063ドル、Amazon S3 0.026ドル、Amazon API Gateway 0.013ドル、計0.220ドル、Bedrockを加えて合計約0.65ドル/月である。

- AI ツールを使った箇所と、自分で確かめた範囲：
Quriに、途中まで演習を行い、続きを行う際の注意点について問い合わせ、再度入力が必要な部分を教えて頂き、指示にしたがって演習を続けた。
Geminiに、Bedrock以外のAWS費用について、概算計算依頼した。

- 気づき・疑問：
・今回はec2を借りているわけでもなく、buildしてS3に、HTML、CSS、JavaScrip等を置くと、API GatewayとLambdaが連携して、Bedrockを呼び出すのが非常に不思議である。理解を深めたい。


### 実装 の記録

<!-- 実装まで進んだら書きます。 -->


- 変更したところと理由：terraform.tfvars の model_idをus.amazon.nova-micro-v1:0にした。回答の違いを確かめたかったから。
- plan の差分（最後の行と、変わるリソース）："MODEL_ID"                = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"　Plan: 0 to add, 1 to change, 0 to destroy.
- 変更の前後の結果（同じ質問での違い）：東京大学松尾研究室について教えてくださいと質問した場合、us.amazon.nova-lite-v1:0では適切に回答したが、us.amazon.nova-micro-v1:0では、東京大学の物理学部や理学部に所属する研究室の一つです。などと回答した。なお料金を確認したところ、100万トークンあたり、入力0.035ドル、出力0.14ドルで、Amazon Nova Liteの約6割の水準である。
- 戻し方と、戻した結果：terraform.tfvarsはgit管理外なので手動で戻す。git diffの相違点はなかった。terraform plan -out=day7.tfplanとterraform apply day7.tfplanで戻す。ファイルを変更した場合は、git diffで確認し、git restore ファイル名で戻す。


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

- 片付けの状況：後で行う（予定の時期：　12月14日　可能なら土日に発展をすすめたい。）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：