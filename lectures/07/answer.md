# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Releasing state lock. This may take a few moments...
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

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-6719bdbba572247264aa8ec8cb"
- STEP 4 の `cloudfront_distribution_id`："E1RHF9TZ5HEXOI"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-06T01:58:16.138000+00:00 2026/12/06/[$LATEST]c45994abac4640269a8930545ef64da8 Using model: us.amazon.nova-lite-v1:0
2026-12-06T01:58:16.976000+00:00 2026/12/06/[$LATEST]c45994abac4640269a8930545ef64da8 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！チャットのテストをありがとうございます。お手伝いできることはありますか？質問や話したいトピックがあれば、遠慮なく教えてください。例えば、天気について話したり、映画のおすすめを聞いたり、何か学びたいことについて議論したりすることができます。どうしましょうか？"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 5, "outputTokens": 68, "totalTokens": 73, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T01:58:16.979000+00:00 2026/12/06/[$LATEST]c45994abac4640269a8930545ef64da8 REPORT RequestId: 67d1b89b-8f1b-4d81-b8ab-202c9ad1048f     Duration: 2638.97 ms    Billed Duration: 2982 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 342.19 ms
2026-12-06T01:58:30.983000+00:00 2026/12/06/[$LATEST]c45994abac4640269a8930545ef64da8 Using model: us.amazon.nova-lite-v1:0
2026-12-06T01:58:32.063000+00:00 2026/12/06/[$LATEST]c45994abac4640269a8930545ef64da8 Bedrock response: {"output": {"message": {"content": [{"text": "申し訳ありませんが、具体的なモデルやシステムについての詳細は公開されていません。ただし、このような対話型AIは、自然言語処理と機械学習技術に基づいて開発されています。これらの技術は、大規模なテキストデータセットを使って学習し、自然な会話を生成できるように設計されています。会話の文脈を理解し、適切な応答を生成するために、さまざまな言語モデルやアルゴリズムが使用されています。\n\n具体的なモデルの詳細については、開発元の情報や公開されたドキュメントを参照することをお勧めします。多くの場合、AIの開発にはオープンソースの技術や既存のフレームワークが利用されています。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 81, "outputTokens": 157, "totalTokens": 238, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T01:58:32.079000+00:00 2026/12/06/[$LATEST]c45994abac4640269a8930545ef64da8 REPORT RequestId: d31bb668-c60d-4b5d-aebd-2511b2e6be94     Duration: 1095.94 ms    Billed Duration: 1096 ms        Memory Size: 128 MB     Max Memory Used: 90 MB

```

- 気づき・疑問：今一つAWSにて公開されたアプリを使用している感覚が持てない。
 codespace上で動いている訳ではないという分かりやすい痕跡は無いか。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：基礎の記録
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
　動作：モデルは"us.amazon.nova-lite-v1:0", 入力トークン数は 5, 出力トークン数は 68, 実行時間は 2638.97ms
　公開範囲：画面は登録したメールアドレスにてログインした場合のみ使用できる。ログインしないとチャットアプリが起動しない。
　構成：すみません、課題の意図が分かりませんでした。
　月額試算：1 か月の質問数を仮定（利用者 300 人 × 1 日 10 回 × 20 日 = 60,000 回）, 1 回あたりの入力・出力のトークン数 5, 68, モデルの単価 ("us.amazon.nova-lite-v1:0" に一致するものが無く、 Amazon Nova Lite (バージョン無し)で確認) Price per 1M input tokens - USD 0.072, Price per 1M output tokens - USD 0.288
　→ 1.19664米ドル ($0.0216 + $1.17504)
- AI ツールを使った箇所と、自分で確かめた範囲：AIツールは使っておらず、自身でログ解析しました。
- 気づき・疑問：トークン数の試算は難しいと感じました。ログ見たところ、2つ目以降の質問は1つ目の回答が足されたトークン数になっているようです。(LLMでは過去の会話記録をまとめて次のリクエストとするため、合致する)
今回は1つ目の質問をサンプルとして取得していますが、会話のラリーが何往復するかによりトークン使用量は大幅に増えていくため参考にならないと考えます。「何往復くらい会話が続くのか」を指標として持たすべきなのかな？と思いました。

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
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-************-us-east-1 を削除しました。

