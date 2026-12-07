# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：`Plan: 36 to add, 0 to change, 0 to destroy.`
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

- STEP 4 の apply の最後の行：`Apply complete! Resources: 36 added, 0 changed, 0 destroyed.`
- STEP 4 の `cloudfront_distribution_id`："ENNUNL59ACN1P"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```
Using model: us.amazon.nova-lite-v1:0
Bedrock response: {"output": {"message": {"content": [{"text": "Amazon Simple Storage Service (S3) is a cloud-based object storage service provided by Amazon Web Services (AWS). Here are the primary functions and features of Amazon S3:\n\n### Key Functions:\n1. **Storage**: S3 provides scalable and durable storage for a wide range of data types, including documents, backups, multimedia files, and more.\n\n2. **Durability and Availability**: \n    - **Durability**: S3 is designed to provide 99.999999999% (11 9's) durability of objects over a given year.\n    - **Availability**: S3 is designed to provide 99.99% availability of objects over a given year.\n\n3. **Scalability**: S3 can handle any amount of data and any level of request traffic, making it highly scalable.\n\n4. **Data Management**: \n    - **Storage Classes**: S3 offers different storage classes (e.g., S3 Standard, S3 Intelligent-Tiering, S3 Glacier, S3 Glacier Deep Archive) to optimize costs based on data access patterns.\n    - **Lifecycle Policies**: Users can define lifecycle policies to transition objects between storage classes automatically.\n\n5. **Security**:\n    - **Access Control**: S3 provides various access control mechanisms, including IAM roles, bucket policies, and ACLs (Access Control Lists).\n    - **Encryption**: Data can be encrypted at rest and in transit. S3 supports server-side encryption (SSE) and client-side encryption.\n    - **Data Backup and Archive**: S3 can be used for data backup and long-term archive storage.\n\n6. **Data Transfer**:\n    - **Data Transfer Options**: S3 provides options for data transfer, including AWS DataSync for large-scale data migrations and AWS Snowball for petabyte-scale data transport.\n    - **Transfer Acceleration**: S3 Transfer Acceleration enables fast, easy, and secure transfers of files over long distances.\n\n7. **Integration and Automation**:\n    - **Integration**: S3 integrates with a variety of AWS services, such as AWS Lambda, Amazon EMR, and Amazon Athena, to enable data processing, analytics, and machine learning.\n    - **Event Notifications**: S3 can trigger events and notify other AWS services (e.g., SNS, SQS, Lambda) when certain actions occur, like object uploads or deletions.\n\n8. **Data Analytics**: \n    - **Querying**:"}], "role": "assistant"}}, "stopReason": "max_tokens", "usage": {"inputTokens": 7, "outputTokens": 512, "totalTokens": 519, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
REPORT RequestId: fdc82d47-26f1-467d-8d14-d40248957aad  Duration: 7093.04 ms    Billed Duration: 7429 ms        Memory Size: 128 MB     Max Memory Used: 92 MB     Init Duration: 335.18 ms
```

- 気づき・疑問：The API returned HTTP/2 401 when I send a request without a token. The Lambda log showed a response from Nova Lite after signed in and asked about Amazon S3. The response stopped at 512 output tokens with `max_tokens`, so I can see why the answer ended in the middle of a list.

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：発展2
- やったこと：I completed 4 levels in order. First, I deployed the chat app in us-east-1 and test it with/without authentication. Next, I used the Lambda logs to check which model answered question and how many tokens it used. 
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  Behavior: Lambda called us.amazon.nova-lite-v1:0 on December 7 at 05:16:42 UTC for question about Amazon S3. The request used 7 input token and 512 output tokens. It reported a duration of 7,093.04 ms.
  Access: Anyone with the CloudFront URL can open the sign-in page. Self-registration is disabled and only invited users can sign in. When I call the chat API without token, it returns HTTP/2 401.
  Architecture: S3 stores the web files and CloudFront delivers them to the browser. Cognito handles sign-in. API Gateway check the token before forward the request to Lambda. Lambda calls Amazon Bedrock and CloudWatch Logs record the results. 
  Monthly inference estimate: I assumed 100 users ask 10 questions/day for 20 days or 20,000 questions/month. At 7 input tokens and 512 output tokens per question, that is 140 input tokens and 10,240,000 output tokens per month. Using $0.06/million input tokens and $0.24/million output tokens, the estimation is $0.0084+$2.4576=$2.446 per month. This covers Bedrock inference only, before free-tier allowances.
  Pricing source: https://aws.amazon.com/bedrock/pricing/ 
- AI ツールを使った箇所と、自分で確かめた範囲：I used AI to help me explain each step and check if the code is wrong. I ran Terraform and curl myself and check the model name, token count, and duảtion in the Lambda log. I also estimate the cost write the answer by myself.
- 気づき・疑問：The result make me understand the cost for input and output token, how it works and how to control it.

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：I change `maxTokens` from 512 to 128 in `simplechat/lambda/index.py` to explore how a lower output limit affect the answer to the same question.
- plan の差分（最後の行と、変わるリソース）：`Plan: 0 to add, 1 to change, 0 to destroy.` Terraform updates `aws_lambda_function.chat` in place. Its `source_code_hash` change.
- 変更の前後の結果（同じ質問での違い）： The question I ask is "What does Amazon S3 do?". The input stayed at 7 tokens. The output decrease from 512 to 128 tokens. The result with 512 output tokens is full and completed answer. While with the limit of 128 output tokens, the answer stopeped mid-sentence in the third item, after “(11 9's) of”. It meams that the answer has not completed yet.
- 戻し方と、戻した結果：I restored `maxTokens` to 512 and applied the Terraform plan. It report `1 changed`, and a second plan reported `No changes`

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル： I used Gemini API from Codespaces `gemini-3.5-flash-lite`. Use the same question "What does Amazon S3 do?". The API response HTTP 200, 8 input tokens and 741 output tokens (total is 749). The finish reason was `STOP`.
- API の仕様（認証・リクエストとレスポンスの形）：I asked Gemini: **“What does Amazon S3 do?”** I sent the question from Codespaces using an HTTP `POST` request to `https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent`. I passed the API key in the `x-goog-api-key` header. The request is:

  ```json
  {
    "contents": [
      {
        "role": "user",
        "parts": [
          { "text": "What does Amazon S3 do?" }
        ]
      }
    ]
  }
  ```
  Gemini return `HTTP 200`. It explain Amazon S3 is a AWS service for storing and retrieving data such as images, videos, files
  The opening sentence indicate how the response was structured. Gemini returned it across two "text" entries within the same reply. The first entry ended with “a cloud-based object storage service offered”. The second began with “ by Amazon Web Services (AWS).” and continued with examples. A chatbot that reads only the first entry would stop at “offered”, so it needs to join the text entries in order. A chatbot that reads only the first entry would stop at “offered”, so it needs to join the text entries in order.
  The response reported `finishReason:STOP`. Under `usageMetadata`, it record  
    "promptTokenCount": 8,
    "candidatesTokenCount": 741,
    "totalTokenCount": 749,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 8
      }
- API キーの渡し方：I stored Gemini API keys in AWS Secrets Manager as `simplechat/gemini-api-key` in `us-east-1`. I passed the value from the Codespace environment without putting it in the source code or Terraform configuration.
- 観測した失敗と、その原因・修正の根拠：The Lambda call reached Gemini successfully. But, generation stopped at the output limit: CloudWatch recorded `Gemini finishReason: MAX_TOKENS`. The Lambda code I set `maxOutputTokens` to 512. As a result, my earlier direct API request from Codespaces finish with `STOP` and return 741 output tokens.
- 動作の結果（Lambda のログなど）： For the question "What does Amazon S3 do?", the Lambda log show `Using model: gemini-3.5-flash-lite`. Gemini report 8 input tokens, 508 output tokens (total is 516). This confirms the deployed Lambda received a response from Gemini.
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：The restore plan show `Plan: 0 to add, 1 to change, 1 to destroy.`. It update the chat Lambda and removed its permission to read the Gemini secret. After apply the plan, I ask the same question in SimpleChat and received an answer. The CloudWatch showed `Using model: us.amazon.nova-lite-v1:0`. Finally, the next Terraform plan reported `No changes`.

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：I will switch to Green only if it returns relevent answer, has 0 error in the test and its average response time is no more than twice Blue's. I will compare Lambda `Duration` value after excluding cold starts. If I has fewer than three green responses without a cold start, I will run another batch before deciding.
- 2-1 Green の変更：I changed the model from Amazon Nova Lite (Blue, Lambda version 1) to Amazon Nova Micro (Green, Lambda version 2). The canary plan show `Plan: 0 to add, 2 to change, 0 to destroy.`Then, I check the `live` alias: version 1 remained the primary version while version 2 had a routing weight of 0.1
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
エイリアス化 (Create the `live` alias): `Plan: 3 to add, 3 to change, 2 to destroy.`
カナリア(Route 10% to Green v2): `Plan: 0 to add, 2 to change, 0 to destroy.`
切り替え(Switch all traffic to Green v2):`Plan: 0 to add, 1 to change, 0 to destroy.`
切り戻し(Roll back to Blue v1): `Plan: 0 to add, 1 to change, 0 to destroy.`
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）： I sent "Hello" 30 times through the `live` alias with an empty conversation history. The Blue handled 25 calls and Green handled 5. Neither the version response error. I excluded 1 cold start from each version: the mean Lambda duration is 747 ms for 24 warm Blue calls and 409 ms for 4 warm Green calls. All 5 Green calls greeted user and offered help.
- 2-1 切り替えたか、切り戻したか、その理由：I switched all traffic to Green as it met criteria in the canary: 0 error, relevant replies, mean warm duration of 409 ms, below the limitation of 1,494 ms. Then, I verified 30 test calls "Hello" ran on version 2 with zero error. None ran on Blue. The result is 29 warm calls averaged 414 msm excluding one cold start.
- 2-1 切り戻しにかかった時間：The rollback time is 13.345s, measured with `time terraform apply adv2-rollback.tfplan` (`real 0m13.345s`, `user 0m4.244s`,`sys 0m0.973s`). I verified the `live` alias show to Blue v1 with no additional routing weights.
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：I used the AWS CLI to show `live` directly to vesion 2 while my terraform configuration still specified version 1. The next plan show `function_version = "2" -> "1"` and `Plan: 0 to add, 1 to change, 0 to destroy.`I chose version 1 as Blue is intended state after my rollback drill. Then I apply the plan, the final `terraform plan` reported `No changes.`
- 2-2 使った AI と、指示（貼り付け）：I used Github Copilot Chat in Codespace to inspect terraform plans, run the canary test and apply the rollback after my approval. Before deployment — inspect the saved plan: Resume Advanced 2-2 at checkpoint 1 only. Report the exact Plan: line, each resource action, any deletion or replacement, the intended model, which version stays Blue, and the proposed Green weight. Distinguish values verified in the saved plan from maxTokens verified in the packaged code. Flag any mismatch. Do not run terraform apply, invoke Lambda, or change the alias. Stop after the checkpoint 1 report and wait for my decision. After the canary test — apply only the rollback plan I reviewed: Resume checkpoint 3. Apply only the reviewed adv22-rollback.tfplan in simplechat/terraform. If all checks pass, run: terraform apply -input=false adv22-rollback.tfplan. If a check fails or Terraform rejects the saved plan, stop and report the error. Do not generate a replacement plan. After apply, use get-alias to read back the live routing. Report the exact “Apply complete!” line and the final Primary and Weights values. Do not print account IDs, invoke Lambda, or run cleanup.
- 2-2 ① デプロイの報告と、自分の判断：I approved 10% canary test of green while keeping blue v1 as the primary version. Both use Nove Lite, the change is green's output token to 16 tokens limit. I checked the limit in packaged `index.py`, verified that the package hash matched the saved plan. The plan show: `Plan: 0 to add, 2 to change, 0 to destroy.`After deployment, the `live` alias routed 90% of traffic to v1, 10% to the newly published v3.
- 2-2 ② カナリアの状況の報告と、自分の判断：I test the prompt "Explain what Amazon S3 does and give 2 examples of how people use it." of 30 calls through `live`, 27 reached blue v1 and 3 reached green v3. All 30 returned HTTP 200. One Blue reply explained both backup and content distribution. All 3 green's call stopped at `max_tokens`. None gave both examples. For example, one ended at “Amazon Simple Storage Service (S3) is a cloud storage service provided by Amazon”. Green's two warm call averaged 477.74 ms, but the replies did not meet the task requirement. I decided against promoting v3.
- 2-2 ③ 切り替えの報告と、自分の判断：I choose rollback to Blue v1. I reviewed the saved rollback plan:`Plan: 0 to add, 1 to change, 0 to destroy.`It only change was to remove v3's 10% traffic share from the `live` alias. After I approved it, terraform reported `Apply complete! Resources: 0 added, 1 changed, 0 destroyed.` I verified the result with `get-alias`, which returned `{"Primary":"1","Weights":null}`. This confirmed that all traffic through `live` was routed to v1.
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：For me, Copilot initially checked alias by comparing CLI text with the exact string `1 0.1`. It report `FAIL` and stopped before applying. It not saved the text it received, so I could not determine why that comparison failed. I asked it to check the JSON fields directly. The new check confirmed that v1 was primary and v3 had a weight of 0.1. In 2-1, I tested the prompt “Hello” and switched traffic to Green v2. In 2-2, the prompt require 2 concrete examples. Reading the actual replies show me why HTTP 200 and short response times were not enough to approve Green v3.

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済
- `terraform destroy` の最後の行：`Destroy complete! Resources: 37 destroyed.`
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：`バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。`
