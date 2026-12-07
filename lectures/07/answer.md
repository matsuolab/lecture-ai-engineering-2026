# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：`Plan: 36 to add, 0 to change, 0 to destroy.`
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

- STEP 4 の apply の最後の行：`Apply complete! Resources: 36 added, 0 changed, 0 destroyed.`
- STEP 4 の `cloudfront_distribution_id`：`E3J1158IUKFLEH`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-06T18:23:53 Using model: us.amazon.nova-lite-v1:0
2026-12-06T18:23:54 Bedrock response: {"output": {"message": {"content": [{"text": "Terraformの`plan`は変更をシミュレートし、何が変更されるかを表示します。`apply`は実際に変更を適用してインフラストラクチャーを更新します。`plan`は変更を確認し、`apply`は変更を実行します。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 16, "outputTokens": 59, "totalTokens": 75, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T18:23:55 REPORT RequestId: 01b91347-ad9e-4ef3-b667-e42bcdf182dd	Duration: 3032.27 ms	Billed Duration: 3375 ms	Memory Size: 128 MB	Max Memory Used: 90 MB	Init Duration: 342.53 ms
```

- 気づき・疑問：
  - AI ツール（Claude Code）に任せた範囲：Codespace でのコーディング、Nova の単価の確認と月額の計算
  - 自分で確かめた範囲：lite と micro の回答の読み比べ、実装の操作

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：実装
- やったこと：演習の STEP 1〜5 を終えた（基礎）。そのあと `model_id` を `us.amazon.nova-micro-v1:0` に変えて plan・apply し、同じ質問で Nova Lite と比べてから、Nova Lite に戻した（実装）。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作：ログインして短い質問を送ると回答が返った。ログでは、時刻 2026-12-06T18:23:53（ログの表示のまま）、使ったモデル `us.amazon.nova-lite-v1:0`、入力 16・出力 59 トークン、Lambda の処理時間 3032 ms（初回の起動 Init 343 ms は別に表示）、メモリの使用量 90 MB／128 MB。ログインせずに API を呼ぶと `HTTP/2 401` が返った。
  - 公開範囲：画面（CloudFront）は URL を知っていれば開けるが、ログインできるのは `allowed_emails` に入れた 1 件のアドレスだけ（Create Account のタブはない）。チャットの API は API Gateway が Cognito のトークンを確かめ、トークンがなければ 401 を返すので Lambda は呼ばれない。
  - 構成（`terraform state list` の 36 リソースを役割ごとに分けたもの）：
    - 画面の配信（CDN）：`aws_cloudfront_distribution.website`、`aws_cloudfront_origin_access_control.website`
    - 画面ファイルの保存：`aws_s3_bucket.website`、`aws_s3_bucket_public_access_block.website`、`aws_s3_bucket_policy.website`、`aws_s3_bucket_cors_configuration.website`、`aws_s3_object.frontend`（2 件）、`aws_s3_object.index_html`、`aws_s3_object.config_js`
    - 利用者の認証：`aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed`
    - API の入口：`aws_api_gateway_rest_api.chatbot`、`aws_api_gateway_resource.chat`、`aws_api_gateway_authorizer.cognito`、`aws_api_gateway_method.chat_post`、`aws_api_gateway_integration.chat_post`、OPTIONS（CORS）用の `method`・`integration`・`method_response`・`integration_response` の各 `options`、`aws_api_gateway_gateway_response.cors`、`aws_api_gateway_deployment.chatbot`、`aws_api_gateway_stage.prod`
    - アプリの処理：`aws_lambda_function.chat`、`aws_lambda_permission.api_gateway`（API Gateway からの呼び出しを許可）、`aws_iam_role.chat_lambda`、`aws_iam_role_policy_attachment.chat_lambda_basic`
    - 回答の生成：Bedrock は Terraform のリソースとしては作らない。`aws_iam_role_policy.chat_lambda_bedrock` で呼び出しを許可し、`aws_lambda_function.chat` の環境変数 `MODEL_ID` で使うモデルを決めている
    - ログ：`aws_cloudwatch_log_group.chat_lambda`
  - 月額試算（推論のみ）：仮定＝利用者 100 人 × 1 日 10 回 × 20 日＝月 20,000 回、1 回は入力 16・出力 59 トークン（STEP 5 のログの `usage`）。単価（Nova Lite・us-east-1・オンデマンド）＝入力 0.00006 ドル／1,000 トークン、出力 0.00024 ドル／1,000 トークン（AWS の価格表 Price List の 2026-12-04 版で確認）。20,000 ×（16 × 0.00006 ＋ 59 × 0.00024）÷ 1,000 ＝ 約 0.30 ドル（約 48 円、1 ドル＝160 円）。会話を続けると前の会話も入力に入るため、平均で入力 500・出力 100 トークンと置くと 20,000 ×（500 × 0.00006 ＋ 100 × 0.00024）÷ 1,000 ＝ 約 1.08 ドル（約 173 円）。Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の料金はこの試算に含めていない。
- AI ツールを使った箇所と、自分で確かめた範囲：
  - AI ツール（Claude Code）に任せた範囲：Codespace でのコーディング、Nova の単価の確認と月額の計算
  - 自分で確かめた範囲：lite と micro の回答の読み比べ、実装の操作
- 気づき・疑問：モデルはコストとのバランスも大事だが、まず使われ、定着することも重要だと感じた。最初は性能の高いモデルで定着を目指し、利用が安定してから安価なモデルに切り替えるのがよいのか。また、よくある質問をもとに回答を磨くための情報（利用のログなど）を集められるか、回答の改善を自動で回す仕組みを組み込めるかなど、運用面のコツも知りたいと思った。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：`terraform.tfvars` は書き換えず、`terraform plan -var 'model_id=us.amazon.nova-micro-v1:0' -out=day7-micro.tfplan` でモデルだけを Nova Micro に変えた。単価が入力・出力とも Nova Lite の約 6 割のモデルで、同じ質問への回答・トークン数・処理時間がどう変わるかを見るため。
- plan の差分（最後の行と、変わるリソース）：`Plan: 0 to add, 1 to change, 0 to destroy.` 変わるのは `aws_lambda_function.chat` の環境変数 `MODEL_ID`（`us.amazon.nova-lite-v1:0` → `us.amazon.nova-micro-v1:0`）だけで、置き換えではなくその場の更新（update in-place）。
- 変更の前後の結果（同じ質問での違い）：
  - 質問は「Terraform の plan と apply の違いを3行で説明して」。会話をクリアしてから送った。
  - Nova Lite：入力 16・出力 59 トークン、処理時間 3032 ms（初回の起動 Init 343 ms を含む）。3 文で、plan は変更の確認、apply は実行と説明した。
  - Nova Micro：入力 16・出力 100 トークン、処理時間 902 ms（起動済み）。箇条書き 3 点で、回答が長くなり、「インフラストラク」と語が途中で切れた箇所があった。
  - Nova Lite の回は初回の起動を含むので、処理時間は単純には比べられない。Nova Micro で会話をクリアせずに送った回は、前の会話が入力に入って入力 95 トークンになった（下のログの 2 組目）。
  - 1 回あたりの推論料金：Nova Lite は 16 × 0.00006 ＋ 59 × 0.00024 ＝ 0.0000151 ドル、Nova Micro は 16 × 0.000035 ＋ 100 × 0.00014 ＝ 0.0000146 ドル（いずれも ÷1,000 後の値）。出力が長くなったぶん、単価の差ほどは安くならなかった。

```text
2026-12-06T18:23:53 Using model: us.amazon.nova-lite-v1:0
2026-12-06T18:23:54 Bedrock response: {"output": {"message": {"content": [{"text": "Terraformの`plan`は変更をシミュレートし、何が変更されるかを表示します。`apply`は実際に変更を適用してインフラストラクチャーを更新します。`plan`は変更を確認し、`apply`は変更を実行します。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 16, "outputTokens": 59, "totalTokens": 75, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T18:23:55 REPORT RequestId: 01b91347-ad9e-4ef3-b667-e42bcdf182dd	Duration: 3032.27 ms	Billed Duration: 3375 ms	Memory Size: 128 MB	Max Memory Used: 90 MB	Init Duration: 342.53 ms
2026-12-06T18:28:33 Using model: us.amazon.nova-micro-v1:0
2026-12-06T18:28:34 Bedrock response: {"output": {"message": {"content": [{"text": "Terraformの`plan`は、変更を反映したインフラストラクチャーの予定を表示し、変更内容を事前に確認します。`apply`は、`plan`で示された変更を実際のシステムに適用し、新しい状態を実現します。つまり、`plan`はシミュレーション、`apply`は実行です。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 95, "outputTokens": 78, "totalTokens": 173, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T18:28:34 REPORT RequestId: fda1e77c-af68-4f10-8e28-ce5087bfc715	Duration: 2724.43 ms	Billed Duration: 3007 ms	Memory Size: 128 MB	Max Memory Used: 90 MB	Init Duration: 282.37 ms
2026-12-06T18:29:21 Using model: us.amazon.nova-micro-v1:0
2026-12-06T18:29:21 Bedrock response: {"output": {"message": {"content": [{"text": "Terraformの`plan`と`apply`は、インフラストラクを変更するためのコマンドです。\n\n- `plan`: 変更をプレビューし、必要なリソースの追加、変更、削除を表示します。\n- `apply`: `plan`で承認された変更を実行し、指定されたインフラストラクを更新します。\n- つまり、`plan`は変更を提示し、`apply`はそれらを適用します。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 16, "outputTokens": 100, "totalTokens": 116, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T18:29:21 REPORT RequestId: e17b6b68-8f14-4e84-8442-e935c84ee6b2	Duration: 901.92 ms	Billed Duration: 902 ms	Memory Size: 128 MB	Max Memory Used: 90 MB
```
- 戻し方と、戻した結果：`-var` を付けずに `terraform plan -out=day7-revert.tfplan` を作り（`terraform.tfvars` の `us.amazon.nova-lite-v1:0` に戻る）、`Plan: 0 to add, 1 to change, 0 to destroy.`（`MODEL_ID` を Nova Micro → Nova Lite）を確かめて apply し、`Apply complete! Resources: 0 added, 1 changed, 0 destroyed.` となった。`aws lambda get-function-configuration` で `MODEL_ID` が `us.amazon.nova-lite-v1:0` に戻ったことを確認した。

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
