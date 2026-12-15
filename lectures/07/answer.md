# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：   + website_bucket_name        = (known after apply)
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

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-1e23705a425622db87ae4eefa0"
- STEP 4 の `cloudfront_distribution_id`：cloudfront_distribution_id = "E17ORAOG8DHLR5"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：REPORT RequestId: 13447f32-6237-4d66-8c17-3a49e5c1aa62    Duration: 4939.50 ms    Billed Duration: 5283 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 343.50 ms

```text

```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
　* 動作
　　* 時刻：2026-12-06T01:44:56.451000+00:00
　　* 使ったモデル：us.amazon.nova-lite-v1:0
　　* トークン数："inputTokens": 1311 / "outputTokens": 512 /  "totalTokens": 1823
　　* 実行時間：Duration: 2492.54 ms / Billed Duration: 2493 ms
　* 公開範囲
　　* 画面のURL：https://dw4azisgd2s7w.cloudfront.net/
　　* API：https://2a5vy1o7r5.execute-api.us-east-1.amazonaws.com/prod/
　　* サインアップを，誰が使えるか：terraform.tfvarsのallowed_emailsで指定したメールアドレスのユーザ
　　* ログインしないと何ができないか：Bedrock Chatbotが使えない．
　* 構成：

### ① 画面の配信（CDN）— CloudFront
| リソース | 役割 |
|---|---|
| `aws_cloudfront_distribution.website` | CDN本体（画面配信） |
| `aws_cloudfront_origin_access_control.website` | CloudFrontがS3へ安全にアクセスする設定 |
| `data.aws_cloudfront_cache_policy.caching_optimized` | キャッシュ方針 |
| `data.aws_cloudfront_response_headers_policy.security_headers` | セキュリティヘッダ設定 |

### ② 画面ファイルの保存 — S3
| リソース | 役割 |
|---|---|
| `aws_s3_bucket.website` | 画面ファイルの入れ物（バケット） |
| `aws_s3_bucket_policy.website` | バケットのアクセス許可 |
| `aws_s3_bucket_public_access_block.website` | 公開ブロック設定 |
| `aws_s3_bucket_cors_configuration.website` | CORS設定 |
| `aws_s3_object.index_html` / `config_js` / `frontend["..."]` | 実際の画面ファイル（HTML/JS/CSS） |
| `data.aws_iam_policy_document.website_bucket` | バケットポリシーの定義 |

### ③ 利用者の認証 — Cognito
| リソース | 役割 |
|---|---|
| `aws_cognito_user_pool.chatbot` | 利用者を管理する入れ物 |
| `aws_cognito_user_pool_client.chatbot` | 画面がログインに使うクライアント |
| `aws_cognito_user.allowed[0]` | 許可された利用者（1名登録） |

### ④ APIの入口 — API Gateway
| リソース | 役割 |
|---|---|
| `aws_api_gateway_rest_api.chatbot` | API本体 |
| `aws_api_gateway_resource.chat` | `/chat` のパス |
| `aws_api_gateway_method.chat_post` / `integration.chat_post` | POST処理とLambda連携 |
| `aws_api_gateway_authorizer.cognito` | **Cognito認証チェック**（401の仕組み） |
| `aws_api_gateway_stage.prod` / `deployment.chatbot` | 公開ステージ |
| `method.options[...]` / `integration.options[...]` ほか | **CORS（OPTIONSプリフライト）対応** |
| `aws_api_gateway_gateway_response.cors[...]` | エラー時のCORSヘッダ付与 |

### ⑤ アプリの処理 — Lambda
| リソース | 役割 |
|---|---|
| `aws_lambda_function.chat` | 処理本体（Python / index.py） |
| `data.archive_file.chat_lambda` | コードをzip化 |
| `aws_lambda_permission.api_gateway` | API GatewayがLambdaを呼ぶ許可 |
| `aws_iam_role.chat_lambda` | Lambdaの実行ロール |
| `aws_iam_role_policy_attachment.chat_lambda_basic` | 基本実行権限（ログ出力など） |

### ⑥ 回答の生成 — Bedrock（Nova Lite）
| リソース | 役割 |
|---|---|
| `aws_iam_role_policy.chat_lambda_bedrock` | **BedrockをInvokeする権限** |
| `data.aws_iam_policy_document.chat_lambda_bedrock` | その権限の定義 |

### ⑦ ログ — CloudWatch Logs
| リソース | 役割 |
|---|---|
| `aws_cloudwatch_log_group.chat_lambda` | Lambdaのログ保管先 |

---

　* 月額試算：
   - 1 か月の質問数の仮定
   　- 利用者 50 人 (所属部署人数)
     - 1 日 50 回  (1日あたりの使用)
     - 20 日　　　　(平日)
     - 合計：50,000回
   - 1 回あたりの入力・出力のトークン数:3,000・512 (複数回累積する場合を想定)
   
   - 使ったモデル（terraform output model_id）の入力・出力の単価
   　us.amazon.nova-lite-v1:0　(us-east-1)
     Input  USD 0.30 (/1M input)
     Output USD 2.50 (/1M output)
      
   - 月額
　　　質問数 ×（入力トークン数 × 入力単価 ＋ 出力トークン数 × 出力単価）
　　　= 50,000 × (3000*0.30 + 512*2.5) / 1,000,000
     = 109
- AI ツールを使った箇所と、自分で確かめた範囲：
  「構成」を調査するときに，AIツール(Claude Opus 4.8)を使用．それ以外は目視で確認

- 気づき・疑問：Chatbotアプリの構築を通し，必要な機能や費用感をつかむことができた．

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
- `terraform destroy` の最後の行：
  - website_bucket_name        = "simplechat-web-1e23705a425622db87ae4eefa0" -> null

──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────

Note: You didn't use the -out option to save this plan, so Terraform can't guarantee to take exactly these actions if you run "terraform apply" now.
Releasing state lock. This may take a few moments...
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-************-us-east-1 を削除しました。