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
- STEP 4 の `cloudfront_distribution_id`：E3CS6PIRK99IFO
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：
```text
2026-12-05T10:10:27.294000+00:00 2026/12/05/[$LATEST]7f8f6c5cc0d643e7b83555b534542656 Using model: us.amazon.nova-lite-v1:0
2026-12-05T10:10:30.211000+00:00 2026/12/05/[$LATEST]7f8f6c5cc0d643e7b83555b534542656 Switching to the shared Bedrock role (temporary, for lecture 7): arn:aws:iam::801829805030:role/simplechat-shared-bedrock
2026-12-05T10:10:33.218000+00:00 2026/12/05/[$LATEST]7f8f6c5cc0d643e7b83555b534542656 Bedrock response: {"output": {"message": {"content": [{"text": "The European Union (EU) is a political and economic union of member countries that are primarily located in Europe. Here are some key points about the EU:\n\n1. **Member States**: The EU currently has 27 member countries. Some of the most notable members include Germany, France, Italy, Spain, and the United Kingdom (which left the EU in 2020).\n\n2. **Purpose**: The EU was established to foster economic cooperation, political stability, and closer integration among its members. It aims to promote peace, prosperity, and solidarity among European nations.\n\n3. **Institutions**: The EU is governed by several key institutions, including:\n   - The European Commission: Proposes legislation and implements decisions.\n   - The European Council: Sets the EU’s political direction and priorities.\n   - The European Parliament: Represents EU citizens and has legislative powers.\n   - The Court of Justice of the European Union: Interprets EU law to ensure it is applied uniformly.\n\n4. **Euro**: Many EU member countries use the euro (€) as their currency, forming the Eurozone. Not all members are part of the Eurozone.\n\n5. **Single Market**: The EU operates a single market, which allows for the free movement of goods, services, capital, and people among member states.\n\n6. **Policies**: The EU has policies on a wide range of issues, including trade, agriculture, environmental protection, and human rights.\n\n7. **Enlargement**: Over the years, the EU has expanded to include more member states, originally starting with six countries in 1957.\n\nThe EU is one of the world's largest economies and plays a significant role in global politics, trade, and diplomacy."}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 4, "outputTokens": 349, "totalTokens": 353, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T10:10:33.235000+00:00 2026/12/05/[$LATEST]7f8f6c5cc0d643e7b83555b534542656 REPORT RequestId: 7a59cfcd-a123-4193-93b8-a5a7ec183c46    Duration: 7714.75 ms    Billed Duration: 8047 ms        Memory Size: 128 MB     Max Memory Used: 92 MB  Init Duration: 331.46 ms 
```

- 気づき・疑問：
Unauthenticated requests are rejected with a 401 error, while authenticated requests fall back to a model call and a shared Bedrock role, and that token usage and execution time are logged in CloudWatch Logs.
## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装 / 発展1 / 発展2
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

- 片付けの状況：済 / 後で行う（予定の時期：　　）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
