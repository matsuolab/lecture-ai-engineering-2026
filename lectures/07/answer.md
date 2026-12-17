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
- STEP 4 の `cloudfront_distribution_id`：  EQ1OF92OGKGFV
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
Using model: us.amazon.nova-lite-v1:0
2026-12-17T10:38:17.105000+00:00 2026/12/17/[$LATEST]ad08291864b246a599dd5dc2f44df2e5 Bedrock response: {"output": {"message": {"content": [{"text": "AWS（Amazon Web Services）のサービスの一部であり、それぞれ以下の機能を提供します。\n\n*   **AWS Lambda**：サーバーレスコンピューティングサービスで、コードを実行する際にサーバーを管理する必要がないため、アプリケーションの拡張性とコスト効率を向上させます。\n*   **Amazon CloudFront**：コンテンツ配信ネットワーク（CDN）サービスで、高速で安全なコンテンツ配信を提供し、ウェブサイトやアプリケーションのパフォーマンスを向上させます。\n*   **Amazon S3（Simple Storage Service）**：オブジェクトストレージサービスで、大量のデータを保存・保護・管理できるクラウドストレージを提供します。\n\nこれらのサービスを組み合わせることで、高度なアプリケーションやサービスを構築・運用することができます。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 119, "outputTokens": 166, "totalTokens": 285, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-17T10:38:17.108000+00:00 2026/12/17/[$LATEST]ad08291864b246a599dd5dc2f44df2e5 REPORT RequestId: 86b7bd27-1f02-4b6a-a558-240ef12918d5  Duration: 3205.80 ms    Billed Duration: 3543 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 336.99 ms
2026-12-17T10:39:20.644000+00:00 2026/12/17/[$LATEST]ad08291864b246a599dd5dc2f44df2e5 Using model: us.amazon.nova-lite-v1:0
2026-12-17T10:39:22.324000+00:00 2026/12/17/[$LATEST]ad08291864b246a599dd5dc2f44df2e5 Bedrock response: {"output": {"message": {"content": [{"text": "**Amazon Cognito** は、AWS（Amazon Web Services）が提供するユーザー管理サービスです。ユーザーサインアップ、サインイン、アクセス制御、認証機能を提供し、アプリケーションのセキュリティとユーザー体験を向上させます。\n\n主な機能：\n\n*   **ユーザープール**：ユーザーの登録、認証、アカウント管理を簡素化します。\n*   **アイデンティティプール**：AWSリソースへの一時的なアクセス権限を発行し、セキュアな認証情報の提供を容易にします。\n*   **同期機能**：ユーザーデータをクラウドと同期し、オフラインでも利用可能なアプリケーションを作成します。\n\nAmazon Cognitoは、アプリケーションのユーザー管理を簡素化し、セキュリティを強化するために広く使用されています。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 294, "outputTokens": 173, "totalTokens": 467, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-17T10:39:22.329000+00:00 2026/12/17/[$LATEST]ad08291864b246a599dd5dc2f44df2e5 REPORT RequestId: bc87ff0a-73c0-4789-8e0f-51faa5a32e97  Duration: 1685.28 ms    Billed Duration: 1686 ms        Memory Size: 128 MB     Max Memory Used: 90 MB
```

- 気づき・疑問
：Terraformを用いることで、複数のAWSサービスをコードによって一括構築できることを理解した。また、planで変更内容を事前に確認し、保存した計画をapplyする仕組みは、意図しないインフラ変更を防ぐ上で有効だと感じた。実際にチャットアプリを動作させ、Cognitoによる認証や未認証アクセスの拒否も確認できた。CloudWatchのログからは、会話の継続に伴う入力トークン数の増加や、Lambdaのコールドスタートによる初期化時間を確認できた。生成AIアプリケーションの運用においては、回答精度だけでなく、処理時間、セキュリティ、トークン消費量なども考慮する必要があると学んだ。

## 宿題

- **どこまで進んだか：** 基礎

- **やったこと：**
  - Terraformを用いて、Amazon Bedrockを利用したチャットアプリケーションをAWS上に構築した。
  - planによる変更計画の確認後、applyを実行し、36個のリソースを作成した。
  - チャットアプリへのログイン、回答生成、未認証アクセスの拒否を確認した。
  - CloudWatch Logsからトークン数やLambdaの実行時間を取得した。
  - terraform state listによるリソース構成の確認と、実測したトークン数に基づく月額推論費用の試算を行った。

- **基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：**

  **① 動作**

  Cognitoによるログイン後、チャットアプリから質問を送信し、Amazon Nova Liteによる回答が正常に返ることを確認した。CloudWatch Logsから以下の実行結果を取得した。

  | 項目 | 1回目 | 2回目 |
  |---|---:|---:|
  | 実行日時（JST） | 2026/12/17 19:38:15 | 2026/12/17 19:39:20 |
  | モデル | Nova Lite | Nova Lite |
  | 入力トークン数 | 119 | 294 |
  | 出力トークン数 | 166 | 173 |
  | 合計トークン数 | 285 | 467 |
  | Lambda実行時間 | 3205.80ms | 1685.28ms |
  | 最大メモリ使用量 | 90MB | 90MB |

  **② 公開範囲**

  - 画面URL：CloudFrontを通じてインターネットからアクセス可能。
  - API：Cognitoによる認証が必要であり、未認証状態でcurlによるアクセスを試みた結果、HTTP/2 401が返ることを確認した。
  - サインアップ：cognito.tfのallow_admin_create_user_onlyがtrueに設定されており、利用者自身による新規登録は禁止されている。
  - 利用者：allowed_emailsで指定されたユーザーが登録され、認証後にチャット機能を利用できる。

  **③ 構成**

  terraform state listを実行し、36個の管理対象リソースと8個のデータソースを確認した。

  | AWSサービス | 主なリソース | 役割 |
  |---|---|---|
  | CloudFront | aws_cloudfront_distribution.website | Web画面の配信 |
  | S3 | aws_s3_bucket.website | 画面ファイルの保存 |
  | Cognito | aws_cognito_user_pool.chatbot | ユーザー認証 |
  | API Gateway | aws_api_gateway_rest_api.chatbot | APIの受付 |
  | Lambda | aws_lambda_function.chat | アプリケーション処理 |
  | IAM | aws_iam_role.chat_lambda | 実行権限の管理 |
  | CloudWatch Logs | aws_cloudwatch_log_group.chat_lambda | 実行ログの管理 |
  | Bedrock | LambdaからAPI経由で利用 | LLMによる回答生成 |

  **④ 月額試算**

  以下の条件を仮定し、月額推論費用を算出した。

  - 利用者数：100人
  - 1人あたりの質問数：10回/日
  - 月間利用日数：20日
  - 月間質問数：20,000回
  - 使用モデル：us.amazon.nova-lite-v1:0
  - 平均入力トークン数：206.5
  - 平均出力トークン数：169.5
  - 入力単価：0.00006ドル/1,000トークン
  - 出力単価：0.00024ドル/1,000トークン

  月額推論費用の計算結果は以下のとおり。

  - 入力費用：20,000 × 206.5 ÷ 1,000 × 0.00006 = 0.2478ドル
  - 出力費用：20,000 × 169.5 ÷ 1,000 × 0.00024 = 0.8136ドル
  - 合計：1.0614ドル/月（1ドル150円と仮定すると約159円/月）

  料金参考資料：
  https://aws.amazon.com/blogs/machine-learning/effective-cost-optimization-strategies-for-amazon-bedrock/

  無料利用枠適用前の推論費用として試算した。単価はAWS公式ブログの掲載値を使用しており、最新のリージョン別単価は未確認である。また、Bedrock以外のAWSサービスの費用は含めていない。

- **AI ツールを使った箇所と、自分で確かめた範囲：**

  ChatGPTを活用し、TerraformやAWS CLIの各コマンドの意味、AWSサービス間の関係、エラー発生時の対処方法、CloudWatch Logsの分析方法、月額費用の計算方法について理解を深めた。一方、コマンドの実行、planとapplyの結果、チャットアプリの動作、未認証アクセス時のHTTPステータスコード、CloudWatchの実行ログ、Terraformのリソース一覧、Cognitoの設定内容については、自身の環境で実際に確認した。

- **気づき・疑問：**

  Terraformを利用することで、複数のAWSサービスをコードによって一括構築・管理できることを理解した。特に、planとapplyを分離することで、意図しないインフラ変更を防止できる点が有効だと感じた。また、CloudWatchのログから、会話の継続に伴う入力トークン数の増加や、Lambdaのコールドスタートによる初期化時間を確認できた。生成AIアプリケーションの実運用では、回答精度だけでなく、認証・アクセス制御・処理時間・運用コストなどを総合的に考慮する必要があると学んだ。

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
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
