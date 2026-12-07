# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：36 to add, 0 to change, 0 to destroy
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
      + source_code_hash               = "brxEawySDbKyPxuBaYHMWxOTTst568fAsfmeVyulcu0="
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

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`："E3074FHG4P06A0"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：
2026-12-02T13:31:47.519000+00:00 2026/12/02/[$LATEST]cc8b6c85a222428eab727bb825955017 Using model: us.amazon.nova-lite-v1:0
2026-12-02T13:31:48.724000+00:00 2026/12/02/[$LATEST]cc8b6c85a222428eab727bb825955017 Bedrock response: {"output": {"message": {"content": [{"text": "Hello! It looks like you might be testing out this platform. If you have any questions or need assistance with something specific, feel free to let me know. Whether it's about a particular topic, a problem you're facing, or anything else, I'm here to help. If you're just exploring, you might want to ask about a wide range of subjects, from science and technology to arts and culture. How can I assist you today?"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 1, "outputTokens": 95, "totalTokens": 96, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-02T13:31:48.737000+00:00 2026/12/02/[$LATEST]cc8b6c85a222428eab727bb825955017 REPORT RequestId: ce6ffb02-e94d-4372-a113-cf94c0923881	Duration: 2964.34 ms	Billed Duration: 3248 ms	Memory Size: 128 MB	Max Memory Used: 90 MB	Init Duration: 283.18 ms

- 気づき・疑問：
・terraform plan で作成予定のリソースや変更内容（36個追加）を事前に確認でき、CloudFront や Lambda の設定を把握できた。
・terraform apply 完了直後は CloudFront の反映待ちなどで URL がすぐには開けなかったが、少し待ってから開くとチャット画面が表示され、Cognito のログインや Bedrock（Nova Lite）からの応答まで一連の動作を確認できた。
・認証なしで API エンドポイントへ curl 送信すると 401 が返り、未認証アクセスが弾かれていることを体感できた。
・CloudFront の URL が反映されて表示できるようになるまでの待ち時間は、どのような要因で変わるのか？
・allowed_emails に登録されていないメールアドレスや、認証トークンがないリクエストに対して、API Gateway と Cognito はどの段階でどのようにアクセスを遮断しているのか？

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装 / 発展1 / 発展2
- やったこと：初回デプロイ（36リソース追加）、ブラウザでのログインとチャット応答、未認証APIの 401、Lambdaログの確認、現在の構成と出力値を確認、月額試算
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
- **動作**
  - CloudFront の公開URLからアクセスし、Cognito による初回ログイン（仮パスワード変更）とチャット画面での質問・応答を確認した。
  - 認証ヘッダなしで API エンドポイントへ `curl` 送信すると `HTTP/2 401` が返り、未認証アクセスが拒否されることを確認した。
  - CloudWatch Logs（`/aws/lambda/...`）で `Using model: us.amazon.nova-lite-v1:0`、`Bedrock response:`、`REPORT`（実行時間・メモリ使用量）が出力されることを確認した。
- **公開範囲**
  - フロントエンドは CloudFront 経由でインターネット公開されている（オリジンの S3 バケットは OAC により直接アクセス不可）。
  - バックエンド API（API Gateway）は Cognito Authorizer で保護されており、ユーザー作成は管理者が `allowed_emails` で登録したメールアドレスに限定されている。
- **構成**
  - フロントエンド：Amazon CloudFront + Amazon S3（静的ファイル配信）
  - 認証：Amazon Cognito（User Pool / User Pool Client）
  - バックエンド・推論：Amazon API Gateway + AWS Lambda（Python）+ Amazon Bedrock（`us.amazon.nova-lite-v1:0`）
  - 監視・権限：Amazon CloudWatch Logs、AWS IAM（計 36 リソースを Terraform で構築）
- **月額試算（前提：個人検証で1日10回・月300回質問、1回あたり入力300トークン・出力300トークン、リージョン `us-east-1`）**
  - Amazon Bedrock（Nova Lite）：月間 入力 90,000 トークン・出力 90,000 トークン規模のため、従量課金で月額数円〜数十円程度。
  - AWS Lambda / API Gateway / Amazon S3 / Amazon Cognito / CloudWatch Logs：月300リクエスト・少人数利用の範囲では無料枠内または数円〜数十円規模。
  - Amazon CloudFront：静的ファイル配信と API 経由の転送量が少量の個人検証では無料枠内〜数十円規模。
  - 合計目安：個人検証の低頻度利用であれば月額 100 円未満に収まる見込み（アクセス数や長文トークンが増えると Bedrock と CloudFront の転送量に比例して増加する）。
- AI ツールを使った箇所と、自分で確かめた範囲：
- **AI ツールを使った箇所**
  - エラーメッセージの意味の整理や、次の確認コマンド・手順の候補出し
  - 「基礎」の月額試算の前提条件の置き方や、記録文章の構成・表現の整理
- **自分で確かめた範囲**
  - `simplechat/terraform` ディレクトリでの `terraform plan` / `terraform apply`（36 リソース作成）、`terraform output`、`terraform state list` の実行結果
  - ブラウザからのアクセス、Cognito によるログイン・パスワード変更、チャット画面での質問送信と応答の表示
  - 未認証状態で API へ `curl` 送信した際の `HTTP/2 401` レスポンス
  - CloudWatch Logs での `Using model: us.amazon.nova-lite-v1:0`、`Bedrock response:`、`REPORT` ログの確認
  - リポジトリルートやホームディレクトリで `git status` / `terraform output` を実行した際に発生したエラーの原因確認と、正しいフォルダへの移動による解消
- 気づき・疑問：
- **気づき**
  - 実行するディレクトリが違うだけで `fatal: not a git repository` や `No state file was found!` のようなエラーになるため、作業場所（`simplechat/terraform` やリポジトリルート）を意識することが重要だと実感した[cite: 5, 8]。
  - 認証なしの `curl` で `401` が返り、ログにモデル名やトークン数・実行時間（`REPORT`）が残るため、認証保護と動作確認の両方を客観的に確かめられた[cite: 2, 4, 6]。
  - CloudFront、S3、API Gateway、Cognito、Lambda、Bedrock が連携して 1 つのチャットアプリとして動く構成を、リソース一覧（`terraform state list`）と実際の画面の両面から結びつけて理解できた[cite: 1, 9]。
- **疑問**
  - `terraform apply` 完了後、CloudFront の配信が反映されて画面が開けるようになるまでの待ち時間は、どのような仕組みで決まっているのか？
  - 実際に利用者が増えてトークン数やリクエスト数が増えた場合、どのリソースのコストが最も早く伸び、どの設定を見直すのが効果的になるのか？

### 実装 の記録
- 変更したところと理由：Lambda のメモリ割り当てを 128 MB から 256 MB へ増やし、処理の余裕を持たせた状態で再デプロイし、設定変更の反映や実行時間・メモリ表示（REPORT）への影響を確かめるため。
- plan の差分（最後の行と、変わるリソース）：aws_lambda_function.chat の memory_size を 128 から 256 へ変更（1リソース更新）。
- 変更の前後の結果（同じ質問での違い）：terraform apply が成功し、チャット応答と CloudWatch Logs の REPORT で Memory Size: 256 MB が確認できた。
- 戻し方と、戻した結果：lambda.tf の memory_size を 128 に戻して terraform apply を実行した。
  
### 発展1 の記録
- 接続先と、使ったモデル：
- **接続先**：Amazon Bedrock（`bedrock-runtime` エンドポイント、リージョン `us-east-1`）。`lambda/index.py` の `invoke_bedrock` 実装上、自アカウントの Bedrock 利用が制限されている場合（かつ `SHARED_BEDROCK_ROLE_ARN` 設定時）は共有ロールへ切り替える仕組みになっている[cite: 16]。
- **使ったモデル**：変更後は推論プロファイル ID `us.amazon.nova-micro-v1:0` を指定して `terraform apply` を行い、チャット応答を確認した（元のモデルは `us.amazon.nova-lite-v1:0`）[cite: 15, 17]。
- API キーの渡し方：
- 静的・平文の API キー文字列ではなく、AWS の IAM 認証（SigV4）および一時認証情報で呼び出す方式。- API の仕様（認証・リクエストとレスポンスの形）：Lambda（lambda/index.py）は bedrock-runtime クライアントの invoke_model を呼び出し、Amazon Nova 系の入出力スキーマ（response_body['output']['message']['content'][0]['text'] など）を前提としている。
- 観測した失敗と、その原因・修正の根拠：
- index.py の Nova 向け入出力前提およびクロスリージョン推論プロファイルの仕様に基づき、terraform.tfvars の model_id を "us.amazon.nova-micro-v1:0" に設定して terraform apply することで、コード側のレスポンス解析ロジックを変更せずにモデル接続先を切り替えられるため。
- 動作の結果（Lambda のログなど）：
- `terraform apply` で環境変数 `MODEL_ID` が `"us.amazon.nova-micro-v1:0"` に更新（`0 added, 1 changed, 0 destroyed`）された後、ブラウザのチャット画面からメッセージを送信し、正常にアシスタント応答が返ることを確認した[cite: 17]。
- CloudWatch Logs（`/aws/lambda/simplechat-chat`）で `Using model: us.amazon.nova-micro-v1:0`、`Bedrock response:`、および `REPORT`（実行時間・メモリ使用量など）が出力されることを確認した[cite: 17]。
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：
- `terraform.tfvars` の `model_id` を元の `"us.amazon.nova-lite-v1:0"` に戻し、`terraform plan` および `terraform apply` を実行して切り戻した[cite: 15]。
- 切り戻し時の `terraform plan` 最後の行：
  `Plan: 0 to add, 1 to change, 0 to destroy.`（`MODEL_ID` が `"us.amazon.nova-micro-v1:0" -> "us.amazon.nova-lite-v1:0"` に戻る差分）[cite: 16, 17]
- 切り戻し後にチャットを送信した際の CloudWatch Logs の `Using model:` 行：
  `Using model: us.amazon.nova-lite-v1:0`（元のモデルに戻って応答することを確認）[cite: 15]

### 発展2 の記録
- 2-1 判断の基準（Green を出す前に決めたもの）：カナリア配信（10回送信）でエラー（500やBedrockエラー）が0件で、ログ上の Using model: が各バージョンの意図したモデルになっていれば切り替えを進め、エラーや異常があれば切り戻す基準とした。
- 2-1 Green の変更：model_id を "us.amazon.nova-lite-v1:0"（Blue）から "us.amazon.nova-micro-v1:0"（Green）へ変更し、publish = true と aws_lambda_alias（live）・canary_weight による重み付きルーティングを導入した。
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
エイリアス化段階：Plan: 3 to add, 3 to change, 2 to destroy.
カナリア段階：Plan: 0 to add, 2 to change, 0 to destroy.
切り戻し段階：Plan: 0 to add, 2 to change, 0 to destroy.
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：0回の送信ログを確認したところ、バージョン [1]（us.amazon.nova-lite-v1:0）が8回（Duration 約2231ms〜4372ms）、バージョン [2]（us.amazon.nova-micro-v1:0）が2回（Duration 約1779ms〜2387ms）処理され、いずれもエラーなしでモデル名と実行時間の違いが確認できた。
- 2-1 切り替えたか、切り戻したか、その理由：カナリア検証で新バージョン（us.amazon.nova-micro-v1:0）の動作を確認したうえで切り替え・切り戻しを検証。
- 2-1 切り戻しにかかった時間：Terraform による切り戻しは END: 22:22:14 に完了した（START との差分を記録）。
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：aws lambda update-alias でエイリアス live をバージョン 1 に直接戻したあと terraform plan を実行すると、~ function_version = "1" -> "2" の差分（Plan: 0 to add, 1 to change, 0 to destroy.）が表示され、Terraform 定義・state にそろえて terraform apply で復旧した。
- 2-2 使った AI と、指示（貼り付け）：lambda.tf・api_gateway.tf・variables.tf のエイリアス・カナリア対応コード作成、重み付き配信の適用、ログ確認、切り戻し・ドリフト確認の手順案内。
- 2-2 ① デプロイの報告と、自分の判断：plan の変更対象リソースと差分内容（既存の不要な削除がないか、MODEL_ID やエイリアス設定が意図通りか）を確認したうえで apply を承認した。
- 2-2 ② カナリアの状況の報告と、自分の判断：AI の報告だけでなく、実際の CloudWatch Logs で [1] と [2] の回数、Using model:、Duration、エラーの有無を目視確認し、事前に決めた基準を満たしているかを判断した。
- 2-2 ③ 切り替えの報告と、自分の判断：切り替え・切り戻しおよびドリフト確認後の plan / apply 結果と実環境の状態を確認したうえで、次ステップや復旧を承認した。
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：AI の説明やコマンド出力をそのまま信じるのではなく、.tf や terraform.tfvars の反映結果、実際の CloudWatch Logs の行、エイリアスや plan の差分を自分の目で確かめた。「AI の誤り」はコマンドやコードの構文・前提の食い違い（例：シェルへの直接貼り付けによるパースエラーやファイル更新の未反映など）として起きるが、自分で出力と実環境を検証することで誤りに早期に気づき、安全な判断につなげられた。
  
## 片付け
- 片付けの状況：後で行う（予定の時期：発展2の記録・確認完了後）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
