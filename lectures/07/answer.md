# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：aws_lambda_function.chat will be created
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

```text

```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：EHP2KQ7ZTZ281
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：2026-12-07T13:49:30.139000+00:00 2026/12/07/[$LATEST]2c41c613473441538bc6abdfe167c7e2 Using model: us.amazon.nova-lite-v1:0
2026-12-07T13:49:34.047000+00:00 2026/12/07/[$LATEST]2c41c613473441538bc6abdfe167c7e2 Bedrock response: {"output": {"message": {"content": [{"text": "おはようございます！今日も素晴らしい一日になりますように。何かお手伝いできることはありますか？"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 3, "outputTokens": 25, "totalTokens": 28, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T13:49:34.049000+00:00 2026/12/07/[$LATEST]2c41c613473441538bc6abdfe167c7e2 REPORT RequestId: d98d188a-5416-4c18-8df9-be562256baf5    Duration: 5729.30 ms    Billed Duration: 6080 ms        Memory Size: 128 MB     Max Memory Used: 92 MB       Init Duration: 350.34 ms
2026-12-07T13:54:06.041000+00:00 2026/12/07/[$LATEST]2c41c613473441538bc6abdfe167c7e2 Using model: us.amazon.nova-lite-v1:0
2026-12-07T13:54:06.463000+00:00 2026/12/07/[$LATEST]2c41c613473441538bc6abdfe167c7e2 Bedrock response: {"output": {"message": {"content": [{"text": "ありがとう！何か特別なことをしたの？何でも話してね。僕はここにいるよ！😊"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 5, "outputTokens": 28, "totalTokens": 33, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T13:54:06.465000+00:00 2026/12/07/[$LATEST]2c41c613473441538bc6abdfe167c7e2 REPORT RequestId: 398714c3-14a6-4e64-819e-55aa5869b959    Duration: 438.55 ms     Billed Duration: 439 ms Memory Size: 128 MB     Max Memory Used: 92 MB
2026-12-07T13:54:23.268000+00:00 2026/12/07/[$LATEST]2c41c613473441538bc6abdfe167c7e2 Using model: us.amazon.nova-lite-v1:0
2026-12-07T13:54:25.503000+00:00 2026/12/07/[$LATEST]2c41c613473441538bc6abdfe167c7e2 Bedrock response: {"output": {"message": {"content": [{"text": "このシステムは、主に以下のような構成で作られています。\n\n1. **データソース**：このシステムは、様々なデータソースから情報を収集します。これには、一般的な知識やデータベース、ウェブページなどの情報源が含まれます。\n\n2. **言語モデル**：このシステムの核となるのは、強力な自然言語処理（NLP）モデルです。このモデルは、大量のテキストデータを使用して学習され、文脈を理解し、人間のような会話を生成することができます。\n\n3. **ユーザーインターフェース**：ユーザーがこのシステムと対話するためのインターフェースです。これは、テキストベースのインターフェースであり、ユーザーはテキストメッセージを入力して、モデルからの応答を受け取ります。\n\n4. **処理パイプライン**：ユーザーからの入力が受信されると、この入力はまず自然言語処理のパイプラインを通過します。このパイプラインには、テキストの前処理、文脈の理解、応答の生成などが含まれます。\n\n5. **応答生成**：モデルは、ユーザーの入力に基づいて適切な応答を生成します。これには、文法的にも意味的にも正確なテキストを作成し、ユーザーの質問に答えることが目的です。\n\n6. **フィードバックループ**：ユーザーからのフィードバックは、システムの改善に役立ちます。このフィードバックは、将来のモデルの学習やシステムの改善に使用されます。\n\nこのシステムは、継続的に学習し、改善するために設計されています。新しいデータやフィードバックを活用して、より正確で有用な応答を提供する能力を向上させます。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 56, "outputTokens": 384, "totalTokens": 440, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T13:54:25.521000+00:00 2026/12/07/[$LATEST]2c41c613473441538bc6abdfe167c7e2 REPORT RequestId: 6f54c17f-ac01-4ee4-8bbe-2fe5f4e58965    Duration: 2253.16 ms    Billed Duration: 2254 ms        Memory Size: 128 MB     Max Memory Used: 92 MB

```text

```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装 / 発展1 / 発展2
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
2026-12-07T13:49:30.139000+00:00 2026/12/07/、us.amazon.nova-lite-v1:0、"inputTokens": 3, "outputTokens": 25, "totalTokens": 28、5729.30 ms
aws_cloudfront_distribution.website
aws_s3_bucket.website
aws_lambda_function.chat
aws_api_gateway_authorizer.cognito
aws_api_gateway_deployment.chatbot
aws_cognito_user.allowed[0]
20,000 回 * 21.3(inputAVG) * 0.077 / 1M tokens + 145.66(outputAVG) * 0.308 / 1M tokens = 0.093USD = ￥14

- AI ツールを使った箇所と、自分で確かめた範囲：各ステップの回答とterraform state listの結果から構成のどこに該当するか
- 気づき・疑問：入力トークン数に対して、出力トークンが多く、AIの返答は長い。今回は短い会話（挨拶）などしかしていなかったため、かなり安い金額で収まったが、本番では数倍の入出力トークン数がかかり、かなりの費用になることが想定される。改めて、予算の試算を行うことの重要性を学習することができた

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：maxtokensを512から256に変更
request_payload = {
            "messages": bedrock_messages,
            "inferenceConfig": {
                "maxTokens": 256,
                "stopSequences": [],
                "temperature": 0.7,
                "topP": 0.9
            }
        }
- plan の差分（最後の行と、変わるリソース）：Plan: 0 to add, 1 to change, 0 to destroy.
- 変更の前後の結果（同じ質問での違い）：第七回授業の要点を５つピックアップして(変更前611文字、UTF-8：1765Byte / 変更後507文字、UTF-8：1465Byte)

第七回授業の要点を５つピックアップしてご紹介します。ただし、具体的な授業内容については不明ですので、一般的な教育の授業を想定してピックアップしています。以下が考えられる重要な要点です：
1. **主要なテーマの説明**：
- 授業の中心となるテーマやトピックについて詳しく説明しました。例えば、数学の授業なら特定の数学概念や公式、歴史の授業なら重要な出来事や人物など。
2. **実践的な例題**：
- 理論を理解しやすくするために、実践的な例題を解説しました。例えば、数学の授業で問題を解く過程を示す、歴史の授業で歴史的な出来事の背景を説明するなど。
3. **グループワークやディスカッション**：
- 生徒同士でグループワークやディスカッションを行い、互いに理解を深め合いました。これは、チームワークとコミュニケーションスキルを養うための重要な機会です。
4. **課題の発表**：
- 前回の課題について発表し、フィードバックを受けました。これは、生徒が学んだ内容を適用し、教師から評価を受ける機会です。
5. **次回の授業の予告**：
- 次回の授業の内容を予告し、事前に準備することを促しました。これにより、生徒は次回の授業に向けて学習計画を立てることができます。
これらの要点は、授業が効果的に行われるために不可欠な部分です。もし具体的な授業内容やカリキュラムがある場合は、それに合わせて要点を調整するとより的確になるでしょう。

第七回授業の要点を５つピックアップすると、以下のようになるかもしれません：
1. **主要な理論の深化：** 授業では、前回に引き続き主要な理論の詳細な説明が行われました。特に、理論の適用範囲や制限について具体的な例を用いて解説しました。
2. **実践的なケーススタディ：** 理論をより具体的に理解するために、実際のケーススタディが取り上げられました。このケーススタディを通じて、理論がどのように実践に適用されるかが示されました
3. **グループディスカッション：** 学生同士でグループを作り、与えられたテーマについてディスカッションを行いました。このセッションでは、グループ内での意見交換が促進され、多様な視点が得られました。
4. **課題発表：** 前回の課題について、各グループが発表を行いました。発表を通じて、他の学生からフィードバックを受け取り、さらなる改善点を見つけることができました。
5. **今後の課題と期待される成果：** 次回に向けての課題が発表されました。この課題を通じて、より深い理解と実践的なスキルの向上が期待されています。
これらのポイントは、授業の進行と内容を理解する上で重要です。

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
