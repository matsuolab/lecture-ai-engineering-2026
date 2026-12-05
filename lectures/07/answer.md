# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```aws_lambda_function.chat will be created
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

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-469941dc38bc1d0ebd5ab2da13"
- STEP 4 の `cloudfront_distribution_id`："E2BPZMRG3P0GJ7"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）： 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```2026-12-03T13:43:31.278000+00:00 2026/12/03/[$LATEST]69d41f95895642e086dd4b0bc2957a07 Bedrock response: {"output": {"message": {"content": [{"text": "私はAIアシスタントです。何か質問やお手伝いできることがあれば、どうぞお気軽に教えてください。例えば、情報の提供、アドバイス、特定のタスクの支援など、さまざまな方法でサポートすることができます。何か具体的なリクエストがありますか？"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 67, "totalTokens": 69, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-03T13:43:31.285000+00:00 2026/12/03/[$LATEST]69d41f95895642e086dd4b0bc2957a07 REPORT RequestId: c1a29d5b-9340-4566-b064-522da9779df6     Duration: 5190.40 ms    Billed Duration: 5485 msMemory Size: 128 MB      Max Memory Used: 92 MB  Init Duration: 293.88 ms
2026-12-03T13:44:33.646000+00:00 2026/12/03/[$LATEST]69d41f95895642e086dd4b0bc2957a07 Using model: us.amazon.nova-lite-v1:0
2026-12-03T13:44:34.266000+00:00 2026/12/03/[$LATEST]69d41f95895642e086dd4b0bc2957a07 Bedrock response: {"output": {"message": {"content": [{"text": "申し訳ありませんが、具体的なAIモデルの名前についてはお答えできません。私はAmazonのチームが開発したAIシステムとして、お客様のお手伝いをするためにここにいます。具体的な質問やリクエストがあれば、できる限りお手伝いさせていただきます。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 256, "outputTokens": 63, "totalTokens": 319, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-03T13:44:34.287000+00:00 2026/12/03/[$LATEST]69d41f95895642e086dd4b0bc2957a07 REPORT RequestId: 2b312a47-9387-4dab-a703-6c712ff145e1     Duration: 647.44 ms     Billed Duration: 648 ms Memory Size: 128 MB      Max Memory Used: 92 MB
2026-12-03T13:47:43.327000+00:00 2026/12/03/[$LATEST]69d41f95895642e086dd4b0bc2957a07 Using model: us.amazon.nova-lite-v1:0
2026-12-03T13:47:44.665000+00:00 2026/12/03/[$LATEST]69d41f95895642e086dd4b0bc2957a07 Bedrock response: {"output": {"message": {"content": [{"text": "申し訳ありませんが、具体的な組織や研究室に関する情報についてはお答えできません。しかし、一般的に、研究室とは科学や工学、人文科学などの分野で研究活動を行う場所です。研究室は通常、大学や研究所に所属し、特定のテーマや分野に特化した研究を行います。研究室では、研究者や学生が共同で研究プロジェクトに取り組み、新しい知見や技術を発展させます。具体的な研究室や組織に関する情報は、その組織の公式ウェブサイトや学術論文などを通じて入手することができます。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 448, "outputTokens": 131, "totalTokens": 579, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}

```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：実装 。発展1は作業中。
- やったこと：実際にログインを行い、質問を投げてみて、回答を確認。自分以外のアクセスがないかを含めてログを確認。月額料金の推計を行なった。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
動作 ログで確かめたこと：時刻、使ったモデル、トークン数、実行時間
公開範囲 画面の URL・API・サインアップを、誰が使えるか：指定したアカウントのみ
ログインしないと何ができないか ：　チャットの利用が不可
月額試算 下の手順で計算した、推論の月額と、その前提：us.amazon.nova-lite-v1:0の単価は、入力100万トークンあたり $0.06、出力100万トークンあたり $0.24 である。ログで計測された1日のユーザーの使用トークンは、入力 21,180で$0.06 / 100万で計算すると、$0.0012708、出力7,830を同様に$0.24 / 100万で計算すると$0.0018792、合計で$0.00315となる。これを前提に、同様の知識の持った3,000人に解放したとして、1日1回（1人あたり $\$0.00315$）の利用を3,000人が30日間継続した場合、月額料金は $283.50 となる。
- AI ツールを使った箇所と、自分で確かめた範囲：
- 気づき・疑問：

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：ambda/index.pyの「MAX_HISTORY_MESSAGES 」を0に変更し、履歴を使用しない場合の影響を検証できるか試みた。ユーザーとして使用している際、履歴があることで便利な場合もある反面、不便になるケースもあるため設定が変えられると利便性が上がると考えた。
- plan の差分（最後の行と、変わるリソース）：- MAX_HISTORY_MESSAGES = 20
+ MAX_HISTORY_MESSAGES = 0

- 変更の前後の結果（同じ質問での違い）：以下の質問を行なったが回答は同じであった。Q1 で行なったA君の「文学部で哲学」を前提とした回答であった。「「MAX_HISTORY_MESSAGES」を0にしても、過去の会話の記録は持ってしまっている。
Q1 : 学部生のA君は修士課程でMI研究室でAIの研究をしたいと考えています。現在は文学部で哲学を専攻しています。入試対策の本を教えて下さい。
Q2:学部生のA君の進学後の研究テーマとしての候補を考えて下さい。
Q3:学部生のA君の卒論のテーマを考えて下さい。進学先は考慮しなくても良いです。
Q4:学部生のA君の専攻は？

- 戻し方と、戻した結果：変更したファイルを元に戻し、「sso login --profile lecture-practical-ai-engineering --use-device-code」を行い承認をした。その後、「terraform plan -out=day7.tfplan
terraform apply day7.tfplan」を行い元に戻した。元々回答内容自体は変化がなかったが、依然同じ結果が再現された。

追記：２箇所以上の変更になるが、上記に加えて、「# 新しいほうから MAX_HISTORY_MESSAGES 件だけ使う。」の箇所で、「if MAX_HISTORY_MESSAGES == 0: history = [] else: history = conversation_history[-MAX_HISTORY_MESSAGES:] while history and history[0]["role"] != "user": history = history[1:]」としたことで、会話において過去の履歴を参照しなくなった。Q4であれば正しく解答ができていたのが、「申し訳ありませんが、あなたから提供された情報だけでは、学部生のA君の専攻を特定することはできません。」という回答になった。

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

- 片付けの状況：で行う（予定の時期：　　2026年12月中）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
