# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```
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

- STEP 4 の apply の最後の行： 
Apply complete! Resources: 36 added, 0 changed, 0 destroyed. 
- STEP 4 の `cloudfront_distribution_id`： 
cloudfront_distribution_id = "E2S2L8UZOXWFZB" 

- STEP 5 のログイン前の API の結果（`curl` の 1 行目）： 
HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）： 

```text
  --filter-pattern '?"Using model" ?"Bedrock response" ?REPORT'
2026-11-30T12:27:29.117000+00:00 2026/11/30/[$LATEST]00e58d5e7d88429b9a1e3e2d19724de1 Using model: us.amazon.nova-lite-v1:0
2026-11-30T12:27:29.983000+00:00 2026/11/30/[$LATEST]00e58d5e7d88429b9a1e3e2d19724de1 Bedrock response: {"output": {"message": {"content": [{"text": "申し訳ありませんが、私は最新の天気予報にアクセスする機能がありません。天気予報については、お近くの気象情報ウェブサイトやアプリ、あるいはお使いのスマートフォンの天気ウィジェットなどで最新情報をご確認ください。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 9, "outputTokens": 57, "totalTokens": 66, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-11-30T12:27:29.997000+00:00 2026/11/30/[$LATEST]00e58d5e7d88429b9a1e3e2d19724de1 REPORT RequestId: 38cc8c06-2823-4e7d-ad07-77277083e0dc Duration: 3281.59 ms    Billed Duration: 3639 ms        Memory Size: 128 MB     Max Memory Used: 90 MB       Init Duration: 357.01 ms
2026-11-30T12:28:15.300000+00:00 2026/11/30/[$LATEST]00e58d5e7d88429b9a1e3e2d19724de1 Using model: us.amazon.nova-lite-v1:0
2026-11-30T12:28:17.384000+00:00 2026/11/30/[$LATEST]00e58d5e7d88429b9a1e3e2d19724de1 Bedrock response: {"output": {"message": {"content": [{"text": "申し訳ありませんが、具体的な機能やシステムの詳細については、私の設計上お伝えすることはできません。しかし、一般的に、AIアシスタントには以下のような機能がある場合があります：\n\n1. **自然言語処理**：ユーザーの質問や指示を理解し、それに応じた回答を提供します。\n\n2. **情報検索**：一般的な知識ベースに基づいて、幅広いトピックに関する情報を検索し、提供します。\n\n3. **テキスト生成**：記事、レポート、ストーリー、詩など、特定の文脈に基づいたテキストを生成します。\n\n4. **タスク管理**：スケジュール、リマインダー、タスクリストの管理を支援します。\n\n5. **翻訳**：複数の言語間でテキストを翻訳します。\n\n6. **会話**：ユーザーとの会話を楽しんだり、特定の話題について議論したりすることができます。\n\n7. **学習と適応**：ユーザーとの対話を通じて、より良い回答を提供するために学習します。\n\nこれらの機能は、私の開発や運用に使用されているプラットフォームやサービスによって異なります。また、ユーザーのプライバシーとデータ保護を重視し、安全な環境で運用されています。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 78, "outputTokens": 275, "totalTokens": 353, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-11-30T12:28:17.397000+00:00 2026/11/30/[$LATEST]00e58d5e7d88429b9a1e3e2d19724de1 REPORT RequestId: 7a3a28b7-c923-4c39-ab73-90e77d277c85 Duration: 2097.14 ms    Billed Duration: 2098 ms        Memory Size: 128 MB     Max Memory Used: 90 MB
```

- 気づき・疑問： 
当初、登録メールアドレスを誤って設定したため、仮パスワードが届かなかった。
そのためStep3からやり直したが、aws_cognito_userが変わっていることを確認できた。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 
- やったこと：初回デプロイを完了し、動作を確認 
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
- AI ツールを使った箇所と、自分で確かめた範囲： 
AIツール未利用 
- 気づき・疑問：
変更点について、plan作成時に確実に差分として検出されるので、誤操作等、意図しない内容を検知できるのはわかりやすいと感じた。 
 
### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由： 画面[simplechat/frontend/src/index.html]の文面を変更し、目視で変更を確認できるようにした 
- plan の差分（最後の行と、変わるリソース）：
  - 最後の行 
    Plan: 0 to add, 1 to change, 0 to destroy.
  - 変わるリソース 
          -     <title>Bedrock チャットボット</title>
          +     <title>Bedrock チャットボット 改良版</title>

- 変更の前後の結果（同じ質問での違い）：
    画面のタイトルが変更されていることを確認した 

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
Destroy complete! Resources: 36 destroyed.  
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：  
  Destroy complete! Resources: 36 destroyed.

  ※再実行時の出力  

  AWS アカウント : xxxxxxxxxx 
  
  state バケット :  simplechat-tfstate-xxxxxxxxxxxx-us-east-1 

  state に管理中のリソースはありません。

