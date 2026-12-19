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
      + source_code_hash               = "<省略>"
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
- STEP 4 の `cloudfront_distribution_id`："EXKNO871GWF76"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-05T03:42:35.531000+00:00 2026/12/05/[$LATEST]<省略>Using model: us.amazon.nova-lite-v1:0
2026-12-05T03:42:39.052000+00:00 2026/12/05/[$LATEST]<省略>Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどんなことをお手伝いできるでしょうか？質問や話したいことがありましたら、ぜひ教えてくださいね。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 3, "outputTokens": 28, "totalTokens": 31, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T03:42:39.054000+00:00 2026/12/05/[$LATEST]<省略>REPORT RequestId:<省略> Duration: 5275.38 ms    Billed Duration: 5613 ms        Memory Size: 128 MB   Max Memory Used: 92 MB  Init Duration: 337.02 ms
2026-12-05T03:42:59.094000+00:00 2026/12/05/[$LATEST]<省略>Using model: us.amazon.nova-lite-v1:0
2026-12-05T03:42:59.815000+00:00 2026/12/05/[$LATEST]<省略>Bedrock response: {"output": {"message": {"content": [{"text": "私はオープンアシスタント（Open-Assistant）という名前のAIアシスタントです。多くの質問に答え、さまざまなトピックについて情報を提供したり、対話を楽しんだりするために作成されました。あなたが知りたいことや相談したいことがあれば、お気軽に質問してくださいね。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 40, "outputTokens": 65, "totalTokens": 105, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T03:42:59.817000+00:00 2026/12/05/[$LATEST]<省略>REPORT RequestId: <省略> Duration: 723.83 ms     Billed Duration: 724 ms Memory Size: 128 MB  Max Memory Used: 92 MB
```

- 気づき・疑問：2つの質問を入力して回答を得たところ、１回目よりも２回目のほうが質問・回答の文字数が多かったにもかかわらずaws logではDurationやBilled Durationが１回目のほうが長くなった。文字数以外でどのような要素が実行時間に影響を与えたのかが分からなかった。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：発展2-1
- やったこと：演習のSTEP5まで実施
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：<br>【動作】時刻→2026-12-05T03:42:35.531000+00:00（日本時間2026年12月5日12時42分35.531000秒）、使ったモデル→us.amazon.nova-lite-v1:0、トークン数→入力3・出力28、実行時間→5275.38 ミリ秒<br>【公開範囲】画面のURLにはURLを知る人であれば誰でもアクセスできるが、ログインせずにAPIに接続しようとすると認証エラー（401）により接続を拒否される。<br>【構成】画面の配信（CDN）→CloudFront、画面ファイルの保存→s3、利用者の認証→Cognito、APIの入口→API Gateway、アプリの処理→Lambda、回答の生成→Bedrock、ログ→CloudWatch Logs<br>【月額試算】利用者7人×1日20回×20日=2800回、1回あたりの入力トークン数22・出力トークン数47、us.amazon.nova-lite-v1:0の単価・入力トークン100万個あたり0.06米ドル/出力トークン100万個あたり0.24米ドル<br>推定される月額=2800×(22×0.06/1M+47×0.24/1M)=0.0035米ドル
- AI ツールを使った箇所と、自分で確かめた範囲：<br>【AIツールを使った箇所】Quriを使ってproblem.mdに記載された各コードの意味や、simplechatの各ファイルに記載されたコードの意味を調べた。answer.mdにCodespacesの出力結果を転記する際に各項目が公開しても差し支えない情報かどうかを確認した。モデルをGemini APIに変更するためにAPIキーをシークレットにした上でリクエストのヘッダーに渡す具体的な方法を調べた。plan及びapplyでエラーが出た際にエラーメッセージを入力し原因を調べた。<br>【自分で確かめた範囲】problem.mdの説明に沿ってCodespacesからAWSにログインし、stateを保存するs3バケットの作成、s3にアップロードする画面ファイルのビルド、変更計画を確認・適用し、アプリの公開URLからログインした場合とログインしない場合とで動作の確認を行った。Amazon Bedrockの料金ページから単価を確認し、月額利用料金の試算を行った。モデルをus.amazon.nova-micro-v1:0に変更、最大出力トークン数、画面表示を変更した上で再度デプロイし、応答内容やトークン数の変化などを確認した。モデルをGemini APIに切り替え、応答内容やトークン数の変化などを確認した。今の版（Blue）を動かしたまま新しい版（Green）を用意し、確かめてから切り替える方法を手動で行い、各段階でのplanの表示内容やログの内容を確認した。
- 気づき・疑問：宿題（基礎）で行った試算は演習で実施したアプリの動作確認による入出力トークン数の平均値を用いたため、試算による月額は実際の利用見込みよりもかなり過小評価されている。実際に月額料金を試算する際には利用目的等を踏まえ入出力トークン数を利用見込み人数を十分に大きめに見積もった上で行う必要があると感じた。宿題（発展2）においては、2-1でGreenを1割としたテストを行ったが、30回試行したログの情報をターミナル上で確認するのは見づらいため、表形式に出力するなどの工夫が必要であると感じた。また、判断にあたって今回はGreenが3回以上であることを条件としたが、モデルが切り替わったときの最初の１回はコールドスタートであり応答時間の評価に使うことができないため、Greenの最低回数はもう少し多いほうが良いと感じた。2-2でGithubのCodespacesでCopilotに指示して実施しようとしたところ、ASWの認証が見つからないとして実施することができず、ターミナル上でAWSにログインしなおしても解消されなかった。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：<br>①モデルを変更（terraform.tfvars の model_idをus.amazon.nova-micro-v1:0に変更。）<br>②生成の設定を変更（simplechat/lambda/index.py の maxTokensを512から100に変更。）<br>③初期画面に表示するメッセージを変更（simplechat/frontend/src/App.jsxのChatInterfaceの中のメッセージを変更。）
- plan の差分（最後の行と、変わるリソース）：<br>①
"Plan: 0 to add, 1 to change, 0 to destroy." aws_lambda_function.chatのmodel_idが"us.amazon.nova-lite-v1:0" から"us.amazon.nova-micro-v1:0"に変更。<br>②"Plan: 0 to add, 1 to change, 0 to destroy." aws_lambda_function.chatのsource_code_hashが変更。<br>③"Plan: 1 to add, 2 to change, 1 to destroy." aws_s3_object.frontendが新規作成、aws_s3_object.frontendが削除、aws_s3_object.index_htmlが更新。
- 変更の前後の結果（同じ質問での違い）：<br>①例えば、東京大学の住所を訪ねた場合、変更前のモデル（nova-lite）では主要なキャンパスの住所を全て列挙したが、変更後のモデル（nova-micro）では本郷キャンパスの住所のみを回答した。<br>②変更前と変更後の間で回答の内容そのものは大きく変わらないものの、出力トークン数が100に制限されたことにより回答が途中で終わる形になっていた。<br>③修正したとおり初期画面のメッセージが変更された。質問への回答内容等には変更はなかった。
- 戻し方と、戻した結果：git diffでは変更箇所を確認の上、手動でファイルを元に戻した。戻した後再度、画面のビルド、plan、applyを実施し改めてgit diffを実施し、変更箇所がなくなったことを確認。

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：Gemini API
- API の仕様（認証・リクエストとレスポンスの形）：<br>APIキーによる認証。<br>リクエストの形→送信先URL、ペイロード（JSON:"contents","generationConfig"）、ヘッダー（APIキー、ペイロードの形式（JSON））、HTTPメソッド（POST）<br>レスポンスの形→HTTPステータスコード、レスポンスの内容（JSON："candidates", "content"(parts, role), "finishReason"）
- API キーの渡し方：APIキーを AWS Secrets Manager に保存した上で、"aws_secretsmanager_secret"で設定した名前からシークレット（APIキー）を探し、リクエストのヘッダーに渡す。
- 観測した失敗と、その原因・修正の根拠：<br>①terraform planを実行したところ、lambda.tfファイルに実行ロールにSecrets Managerの内容を追加したときの入力内容に誤り（実行ロールの名前の誤り）がありplanが実行できなかったため、正しい名前に修正。<br>②terraform planを実行したところ、lambda.tfファイルに"aws_secretsmanager_secret"を追加した際に指定したシークレット名に誤りがありplanが実行できなかったため、正しい名前に修正。<br>③apply後、チャットアプリに質問を入力した結果、「Request failed with status code 500」のエラーメッセージが表示された。ログを確認したところ実際のエラー原因はHTTP400Badrequestであり、具体的にはリクエストのJSONペイロードの形式の誤り（Bedrockの"messages"という名前から変更漏れ）であった。index.pyのrequest_payloadをGemini APIに合わせて"messages"から"contents"に修正。
- 動作の結果（Lambda のログなど）：<br>同じ質問（桃太郎の話を3行で教えて）を行ったところ、出力トークン数はBedrockが37でGeminiが73と大幅に増えた。また、Bedrockでは連続した文章で３行程度の回答が返されたが、Geminiにおいては1、2、3と項目分けした回答が返された。<br>
2026-12-06T02:55:47.305000+00:00 2026/12/06/[$LATEST]<省略> Using model: gemini-3.5-flash-lite
2026-12-06T02:55:47.305000+00:00 2026/12/06/[$LATEST]<省略> Calling Gemini API with payload: {"contents": [{"role": "user", "parts": [{"text": "桃太郎の話を3行で教えて"}]}], "generationConfig": {"maxOutputTokens": 512, "temperature": 0.7, "topP": 0.9}}
2026-12-06T02:55:48.717000+00:00 2026/12/06/[$LATEST]<省略> Gemini response: {"candidates": [{"content": {"parts": [{"text": "1. おばあさんが川から拾った桃から生まれた桃太郎が、犬・猿・キジを仲間にする。\n2. 鬼ヶ島へ行き、仲間たちと協力して悪い鬼たちを退散させる。\n3. 宝物を持ち帰り、おじいさんやおばあさんと幸せに暮らした。", "thoughtSignature": "<省略>"}], "role": "model"}, "finishReason": "STOP", "index": 0}], "usageMetadata": {"promptTokenCount": 9, "candidatesTokenCount": 73, "totalTokenCount": 82, "promptTokensDetails": [{"modality": "TEXT", "tokenCount": 9}], "serviceTier": "standard"}, "modelVersion": "gemini-3.5-flash-lite", "responseId": "<省略>"}
2026-12-06T02:55:48.737000+00:00 2026/12/06/[$LATEST]<省略> REPORT RequestId: <省略> Duration: 1432.41 ms    Billed Duration: 1981 ms        Memory Size: 128 MB   Max Memory Used: 92 MB  Init Duration: 548.37 ms
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：Plan: 0 to add, 1 to change, 1 to destroy. Using model:us.amazon.nova-lite-v1:0

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：<br>エラーが 0 件、応答時間が Blue の 2 倍を超えない、回答が質問に沿っていること。Greenが３件未満なら呼び出しを追加する。
- 2-1 Green の変更：モデルをus.amazon.nova-micro-v1:0に変更。
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：<br>エイリアス化→Plan: 3 to add, 3 to change, 2 to destroy.<br>カナリア→Plan: 0 to add, 2 to change, 0 to destroy.<br>切り替え→Plan: 0 to add, 1 to change, 0 to destroy.
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：<br>バージョン1は27回、バージョン2は3回<br>ログで見た違い：バージョン１の平均応答時間は596.42ms、バージョン2の平均応答時間は367.23（各バージョンの最初の呼び出しを除く。）応答内容について、Hello!という入力に対してバージョン1ではユーザーからの質問を歓迎する言葉に加えて、質問として想定される分野の例（science, technology, histry その他）を挙げていたが、バージョン2ではそのような例示はなかった。
- 2-1 切り替えたか、切り戻したか、その理由：<br>バージョン2への切り替えを行った。（エラーは発生せず、応答時間・応答内容にも問題はなかったため。）
- 2-1 切り戻しにかかった時間：<br>
planにかかった時間16.753秒、applyにかかった時間13.134秒
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：Terraformを通さずにバージョン2に切り戻したときのplanのコード上ではfunction_version = "2" -> "1"と表示されるが、実際のアプリを利用したログを見るとバージョン2が適用されていた。ログを見なければどのバージョンが適用されているのかが分からなくなってしまうため、Terraformを通して切り戻したほう（コード）に合わせるべき。
- 2-2 使った AI と、指示（貼り付け）：Github CodespacesのCopilotエージェント<br>以下の内容を指示したが、途中でASW認証情報が見つからないとして作業を継続することができなかった。<br>simplechat の Lambda を、エイリアス live の重み付けで Blue/Green に切り替える作業を手伝ってください。<br>作業するディレクトリは simplechat/terraform です。手順は lectures/07/problem.md の「2-1」と同じです。<br>
Green の変更：index.py の maxTokens を 16 にする<br>
判断の基準：エラーが 0 件、応答時間が Blue の 2 倍を超えない、回答が途中で切れない（ログの stopReason が max_tokens でない）<br>
次のルールを必ず守ってください。<br>
次の 3 か所では作業を止めて報告し、私が「承認」と書くまで先に進まない<br>
① Green を出す terraform apply の前（plan の結果を報告する）<br>
②カナリアの確認のあと（バージョンごとの回数・エラー・応答時間を表にし、切り替えか切り戻しかを、理由とともに提案する）<br>
③切り替え（または切り戻し）の terraform apply の前<br>
terraform apply には、私が承認した plan のファイルだけを渡す。-auto-approve は使わない<br>
terraform apply には、私が承認した plan のファイルだけを渡す。-auto-approve は使わない<br>
terraform destroy、terraform state のコマンド、force-unlock、AWS の設定の変更はしない<br>
変更してよいファイルは terraform.tfvars と、Green の変更に必要なファイルだけ<br>
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済 
- `terraform destroy` の最後の行：Destroy complete! Resources: 37 destroyed.
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-<省略>-us-east-1 を削除しました。
