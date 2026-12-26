# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：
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

```text

```

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-9a2cc767f1b97ae52da6560e0c"
- STEP 4 の `cloudfront_distribution_id`："E1VEHVF0AN6SC0"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：
2026-12-05T15:15:08.901000+00:00 2026/12/05/[$LATEST]3150bec3c5644f0cb38345b6755c0fa7 INIT_START Runtime Version: python:3.14.mainline.v118     Runtime Version ARN: arn:aws:lambda:us-east-1::runtime:eaebdc1115476ede1dce9876df554dcaaae527c20c43bd19bfeaa754e9eafb4d
2026-12-05T15:15:09.248000+00:00 2026/12/05/[$LATEST]3150bec3c5644f0cb38345b6755c0fa7 START RequestId: cd1333b5-8c49-4c5c-a2c5-01a06c87f9f5 Version: $LATEST
2026-12-05T15:15:11.087000+00:00 2026/12/05/[$LATEST]3150bec3c5644f0cb38345b6755c0fa7 Initialized Bedrock client in region: us-east-1
2026-12-05T15:15:11.087000+00:00 2026/12/05/[$LATEST]3150bec3c5644f0cb38345b6755c0fa7 Processing message: テスト
2026-12-05T15:15:11.087000+00:00 2026/12/05/[$LATEST]3150bec3c5644f0cb38345b6755c0fa7 Using model: us.amazon.nova-lite-v1:0
2026-12-05T15:15:11.087000+00:00 2026/12/05/[$LATEST]3150bec3c5644f0cb38345b6755c0fa7 Calling Bedrock invoke_model API with payload: {"messages": [{"role": "user", "content": [{"text": "Hello!"}]}, {"role": "assistant", "content": [{"text": "Hello! How can I help you today? If you have any questions or need assistance with something, feel free to let me know. Whether it's about a specific topic, a problem you're facing, or just looking for information, I'm here to help. 😊\n\nIf you're curious about a particular subject or need advice on a topic, just ask! Here are a few examples of what I can assist with:\n\n- **General Knowledge:** Facts, explanations, and insights on a wide range of topics.\n- **Study Help:** Assistance with homework, explanations of concepts, and study tips.\n- **Technology:** Guidance on using software, troubleshooting tech issues, and understanding new gadgets.\n- **Health and Wellness:** General advice on fitness, nutrition, and mental well-being (though for specific medical advice, please consult a healthcare professional).\n- **Creative Projects:** Ideas for writing, art, music, and other creative endeavors.\n- **Travel:** Recommendations, tips, and information about destinations.\n\nWhat would you like to chat about today?"}]}, {"role": "user", "content": [{"text": "こんにちは"}]}, {"role": "assistant", "content": [{"text": "こんにちは！お元気ですか？今日は何かお手伝いできることはありますか？質問や相談がある場合は、遠慮なく聞いてくださいね。\n\n例えば：\n\n- **言語の質問:** 日本語で何か聞きたいことがあれば、どんどん質問してください。\n- **文化や習慣:** 日本の歴史、文化、お祭りについて知りたいことがあれば教えますよ。\n- **レシピ:** 日本の料理やお菓子のレシピが知りたい場合は、教えることができます。\n- **旅行:** 日本の観光地やおすすめのスポットについて話しましょう。\n- **技術:** プログラミング、ガジェット、その他の技術的な質問も対応できます。\n\n何か具体的に聞きたいことがあれば、教えてくださいね！"}]}, {"role": "user", "content": [{"text": "テスト"}]}], "inferenceConfig": {"maxTokens": 512, "stopSequences": [], "temperature": 0.7, "topP": 0.9}}
2026-12-05T15:15:12.640000+00:00 2026/12/05/[$LATEST]3150bec3c5644f0cb38345b6755c0fa7 Bedrock response: {"output": {"message": {"content": [{"text": "テストですか？もちろんです！テストの準備や、特定のトピックについて質問したい場合は、こちらからサポートします。\n\n例えば：\n\n1. **数学のテスト対策:**\n   - 数学の基本的な概念や公式の説明\n   - 問題の解き方や例題の解説\n   - 過去のテスト問題の解答と解説\n\n2. **言語のテスト対策:**\n   - 単語の意味や使い方の説明\n   - 文法のルールを解説\n   - 文章の構造や構成の解説\n\n3. **科学のテスト対策:**\n   - 基本的な科学の概念や法則の説明\n   - 実験の方法や結果の解説\n   - 関連する事例や実験の例\n\n具体的にどのようなテストの準備をしたいのか、またはどのような質問がありますか？それについてお手伝いしますよ！"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 386, "outputTokens": 210, "totalTokens": 596, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T15:15:12.647000+00:00 2026/12/05/[$LATEST]3150bec3c5644f0cb38345b6755c0fa7 END RequestId: cd1333b5-8c49-4c5c-a2c5-01a06c87f9f5
2026-12-05T15:15:12.647000+00:00 2026/12/05/[$LATEST]3150bec3c5644f0cb38345b6755c0fa7 REPORT RequestId: cd1333b5-8c49-4c5c-a2c5-01a06c87f9f5    Duration: 3398.30 ms  Billed Duration: 3742 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 343.66 ms
```text

```

- 気づき・疑問：監査や運用をする意味でもAI技術が進んでもAWSのようなクラウド技術の勉強はしないといけないと思った。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
- AI ツールを使った箇所と、自分で確かめた範囲：
- 気づき・疑問：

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
- `terraform destroy` の最後の行：Destroy complete! Resources: 36 destroyed.
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-＊＊＊＊＊＊＊＊＊＊＊＊＊＊-us-east-1 を削除しました。
