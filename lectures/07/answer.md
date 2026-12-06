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
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<SHARED_BEDROCK_ACCOUNT_ID>:role/simplechat-shared-bedrock"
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
2026-12-05T10:10:30.211000+00:00 2026/12/05/[$LATEST]7f8f6c5cc0d643e7b83555b534542656 Switching to the shared Bedrock role (temporary, for lecture 7): arn:aws:iam::<SHARED_BEDROCK_ACCOUNT_ID>:role/simplechat-shared-bedrock
2026-12-05T10:10:33.218000+00:00 2026/12/05/[$LATEST]7f8f6c5cc0d643e7b83555b534542656 Bedrock response: {"output": {"message": {"content": [{"text": "The European Union (EU) is a political and economic union of member countries that are primarily located in Europe. Here are some key points about the EU:\n\n1. **Member States**: The EU currently has 27 member countries. Some of the most notable members include Germany, France, Italy, Spain, and the United Kingdom (which left the EU in 2020).\n\n2. **Purpose**: The EU was established to foster economic cooperation, political stability, and closer integration among its members. It aims to promote peace, prosperity, and solidarity among European nations.\n\n3. **Institutions**: The EU is governed by several key institutions, including:\n   - The European Commission: Proposes legislation and implements decisions.\n   - The European Council: Sets the EU’s political direction and priorities.\n   - The European Parliament: Represents EU citizens and has legislative powers.\n   - The Court of Justice of the European Union: Interprets EU law to ensure it is applied uniformly.\n\n4. **Euro**: Many EU member countries use the euro (€) as their currency, forming the Eurozone. Not all members are part of the Eurozone.\n\n5. **Single Market**: The EU operates a single market, which allows for the free movement of goods, services, capital, and people among member states.\n\n6. **Policies**: The EU has policies on a wide range of issues, including trade, agriculture, environmental protection, and human rights.\n\n7. **Enlargement**: Over the years, the EU has expanded to include more member states, originally starting with six countries in 1957.\n\nThe EU is one of the world's largest economies and plays a significant role in global politics, trade, and diplomacy."}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 4, "outputTokens": 349, "totalTokens": 353, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T10:10:33.235000+00:00 2026/12/05/[$LATEST]7f8f6c5cc0d643e7b83555b534542656 REPORT RequestId: 7a59cfcd-a123-4193-93b8-a5a7ec183c46    Duration: 7714.75 ms    Billed Duration: 8047 ms        Memory Size: 128 MB     Max Memory Used: 92 MB  Init Duration: 331.46 ms 
```

- 気づき・疑問：
Unauthenticated requests are rejected with a 401 error, while authenticated requests fall back to a model call and a shared Bedrock role, and that token usage and execution time are logged in CloudWatch Logs.
## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：発展2（基礎・実装・発展1・発展2 すべて完了）
- やったこと：Verified the baseline SimpleChat deployment and auth/logs, switched models between Nova Lite and Nova Micro, integrated Gemini API via AWS Secrets Manager and reverted to Bedrock, implemented immutable Lambda versions with alias `live` for 10% canary routing, cutover, rollback, and CLI drift checks (`2-1`), and ran an AI-assisted Blue/Green rollout across three human approval gates (`2-2`).
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - **Behavior & Auth:** Unauthenticated `POST /chat` requests are rejected by API Gateway's Cognito authorizer with `HTTP/2 401` before reaching Lambda; authenticated requests from the web UI reach Lambda, invoke Bedrock (falling back to the shared Bedrock role when needed), return model replies, and log token counts and execution durations without exposing `Authorization` headers or credentials.
  - **Public Scope:** The static frontend (`index.html`, `config.js`, JS/CSS) is served via CloudFront (`https://d32w05jxhzlnn2.cloudfront.net`) backed by S3, while `/chat` (`https://t3aegue80c.execute-api.us-east-1.amazonaws.com/prod/chat`) requires a valid Cognito token.
  - **Architecture (`us-east-1`):** `cognito.tf` (`aws_cognito_user_pool.chatbot`, `aws_cognito_user_pool_client.web`), `api_gateway.tf` (`aws_api_gateway_rest_api.chatbot`, `aws_api_gateway_authorizer.cognito`, `aws_api_gateway_stage.prod`), `lambda.tf` (`aws_lambda_function.chat` `simplechat-chat` on Python 3.14 / 128 MB, `aws_iam_role.chat_lambda`, `aws_cloudwatch_log_group.chat_lambda` at `/aws/lambda/simplechat-chat`), and `frontend.tf` (`aws_s3_bucket.website`, `aws_cloudfront_distribution.website`).
  - **Monthly Cost Estimate (100 req/day = 3,000 req/month; 500 input & 300 output tokens/req = 1.5M input & 0.9M output tokens/month):** Bedrock Nova Lite is ~$0.31/month (`1.5M * $0.06/1M + 0.9M * $0.24/1M = $0.306`), while Lambda (128 MB, ~1s avg = 375 GB-s), API Gateway (3,000 requests), S3 + CloudFront, Cognito, and CloudWatch Logs stay within free tiers at ~$0.00–$0.02/month, totaling **~$0.31–$0.33/month**.
- AI ツールを使った箇所と、自分で確かめた範囲：Used AI assistance to generate and run Terraform/Python helper edits, log queries, and the three-gate `2-2` rollout workflow; personally verified every `terraform plan` / `terraform apply` output, `ExecutedVersion` distribution count, CloudWatch log line, rollback timer, CLI drift test, and web UI behavior.
- 気づき・疑問：Environment-variable model updates (`MODEL_ID`) update Lambda in place without re-uploading code, whereas `publish = true` + `aws_lambda_alias.live` decouples immutable versioned releases from API Gateway's target and enables fast alias-only rollbacks while requiring drift reconciliation when `aws lambda update-alias` is used out of band.

### 実装 の記録

- 変更したところと理由：Updated `model_id` from `"us.amazon.nova-lite-v1:0"` to `"us.amazon.nova-micro-v1:0"` in `simplechat/terraform/terraform.tfvars` to test a lighter, faster Nova model variant.
- plan の差分（最後の行と、変わるリソース）：In-place update on `aws_lambda_function.chat` changing `environment.variables.MODEL_ID` from `"us.amazon.nova-lite-v1:0"` to `"us.amazon.nova-micro-v1:0"` (`Plan: 0 to add, 1 to change, 0 to destroy.`).
- 変更の前後の結果（同じ質問での違い）：`us.amazon.nova-lite-v1:0` produced fuller, multi-sentence responses with warm durations typically around ~410–1,075 ms (~600 ms average), whereas `us.amazon.nova-micro-v1:0` returned shorter, more concise replies with lower warm durations (~346–508 ms in canary runs).
- 戻し方と、戻した結果：Restored `model_id = "us.amazon.nova-lite-v1:0"` in `simplechat/terraform/terraform.tfvars` and ran `terraform plan` + `terraform apply`, returning `MODEL_ID` and `Using model:` logs to `us.amazon.nova-lite-v1:0`.

### 発展1 の記録

- 接続先と、使ったモデル：Endpoint `https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent` using model `gemini-3.5-flash-lite`.
- API の仕様（認証・リクエストとレスポンスの形）：Authenticated via `x-goog-api-key` header and `Content-Type: application/json`; POST JSON payload uses `contents` (`[{"role": "user"|"model", "parts": [{"text": "..."}]}]`) and `generationConfig` (`maxOutputTokens`, `temperature`, `topP`), returning assistant text under `candidates[0].content.parts[0].text` plus token counts in `usageMetadata`.
- API キーの渡し方：Stored `GEMINI_API_KEY` out of band in AWS Secrets Manager under `simplechat/gemini-api-key` (`aws secretsmanager create-secret`), granted least-privilege `secretsmanager:GetSecretValue` on that secret in `lambda.tf`, passed `GEMINI_API_KEY_SECRET_ARN` via Lambda environment variables, and cached the secret value in memory across warm invocations in `lambda/index.py` (never storing the key in Git, `.tfvars`, or Terraform state).
- 観測した失敗と、その原因・修正の根拠：An earlier inline `python3 -c` command got truncated during paste before running `terraform plan`, so I ran `python3 -m py_compile ../lambda/index.py` and `terraform validate` to verify syntax and schema integrity before applying `day7.tfplan`; also mapped conversation `"assistant"` roles to Gemini's `"model"` role so multi-turn history matches Gemini's schema.
- 動作の結果（Lambda のログなど）：CloudWatch Logs confirmed `Using model: gemini-3.5-flash-lite`, `Gemini usageMetadata: {"promptTokenCount": 7, "candidatesTokenCount": 389, "totalTokenCount": 396, "promptTokensDetails": [{"modality": "TEXT", "tokenCount": 7}], "serviceTier": "standard"}`, and `REPORT Duration: 3763.16 ms / Billed Duration: 4099 ms / Max Memory Used: 92 MB / Init Duration: 335.08 ms` with zero errors.
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：Reverted `simplechat/lambda/index.py` and `simplechat/terraform/lambda.tf` via `git restore`, restored `model_id = "us.amazon.nova-lite-v1:0"` in `terraform.tfvars`, and ran `terraform apply` (`Plan: 0 to add, 1 to change, 1 to destroy.`), returning `Using model: us.amazon.nova-lite-v1:0` in logs.

### 発展2 の記録

- 2-1 判断の基準（Green を出す前に決めたもの）：`0` Lambda/API errors; warm execution duration (excluding cold-start `Init Duration`) within `2x` Blue (version `1`) warm average; `stopReason: "end_turn"` with coherent prompt-relevant output (running extra invocations if Green had fewer than `3` hits).
- 2-1 Green の変更：Set `publish = true` on `aws_lambda_function.chat` in `lambda.tf`, added `aws_lambda_alias.live` in `lambda_alias.tf` (`stable_version` and `canary_weight` routing to the latest version), updated `api_gateway.tf` (`chat_post` integration URI to `aws_lambda_alias.live.invoke_arn` and `aws_lambda_permission.api_gateway` with `qualifier = aws_lambda_alias.live.name`), and set `model_id = "us.amazon.nova-micro-v1:0"` (version `2`) with `stable_version = "1"` and `canary_weight = 0.1`.
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
  - Alias setup (`publish = true` + `aws_lambda_alias.live` + API Gateway wiring): `Plan: 3 to add, 3 to change, 2 to destroy.`
  - 10% Canary (`canary_weight = 0.1`, `model_id = "us.amazon.nova-micro-v1:0"`): `Plan: 0 to add, 2 to change, 0 to destroy.`
  - 100% Cutover (`stable_version = "2"`, `canary_weight = 0`): `Plan: 0 to add, 1 to change, 0 to destroy.`
  - Rollback (`stable_version = "1"`): `Plan: 0 to add, 1 to change, 0 to destroy.`
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：Across 30 invocations of `simplechat-chat:live`, version `1` (`us.amazon.nova-lite-v1:0`) ran **26 times** and version `2` (`us.amazon.nova-micro-v1:0`) ran **4 times** (~13.3%). Excluding cold starts (`5058.00 ms` on v1, `6316.77 ms` on v2), warm calls ran in `438.74–1075.89 ms` (~608 ms avg) on v1 and `386.40–466.63 ms` on v2 with `0` errors and `end_turn` responses.
- 2-1 切り替えたか、切り戻したか、その理由：First cut over 100% to version `2` (`10 / 10` invocations on v2) after passing all promotion criteria, then tested rolling back to version `1` (`10 / 10` invocations on v1) to verify fast recovery.
- 2-1 切り戻しにかかった時間：`20.180s` (`real 0m20.180s`) for `terraform plan` + `terraform apply` switching `stable_version` from `"2"` to `"1"` without rebuilding or re-uploading the zip.
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：Running `aws lambda update-alias --function-name simplechat-chat --name live --function-version 2` out of band produced `~ function_version = "2" -> "1"` on `aws_lambda_alias.live` (`Plan: 0 to add, 1 to change, 0 to destroy.`), and re-applying Terraform reconciled `live` back to `FunctionVersion: "1"` (matching Terraform state/config).
- 2-2 使った AI と、指示（貼り付け）：Used this AI assistant to run a three-gate approval workflow for Blue/Green canary deployment (`Gate 1` 10% canary plan approval, `Gate 2` canary observation and 100% cutover plan approval, and `Gate 3` final cutover verification hold).
- 2-2 ① デプロイの報告と、自分の判断：Reviewed the Gate 1 plan (`Plan: 0 to add, 1 to change, 0 to destroy.` adding `routing_config` with `"2" = 0.1`), approved applying the 10% canary, and ran 25 invocations (`20` on v1, `5` on v2, `0` errors, warm durations `346.13–507.70 ms`).
- 2-2 ② カナリアの状況の報告と、自分の判断：Verified canary metrics met all promotion criteria, reviewed the Gate 2 cutover plan (`stable_version = "2"`, `canary_weight = 0`, removing `routing_config`), and approved applying the 100% cutover.
- 2-2 ③ 切り替えの報告と、自分の判断：Confirmed `10 / 10` invocations on `simplechat-chat:live` executed version `2` after cutover and held at Gate 3 before any further edits or cleanup.
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：No rule violations occurred during the gated `2-2` run; unlike the continuous `2-1` test sequence (which also tested rollback to v1 and CLI drift), `2-2` explicitly paused for human approval at each gate and stopped at Gate 3 with `live` pointing to version `2`.

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済（Secrets Manager の `simplechat/gemini-api-key` 削除および `terraform destroy` 完了）
- `terraform destroy` の最後の行：Destroy complete! Resources: 37 destroyed.
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：`simplechat/` 直下に `delete-state-bucket.sh` は存在せず、Terraform 管理リソース（37 リソース）および Secrets Manager シークレット `simplechat/gemini-api-key` を削除済み。
