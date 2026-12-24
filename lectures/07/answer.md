# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：  + website_bucket_name        = (known after apply)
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
l           = "apigateway.amazonaws.com"
      + region              = "us-east-1"
      + source_arn          = (known after apply)
      + statement_id        = "AllowAPIGatewayInvoke"
      + statement_id_prefix = (known after apply)
    }

```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`："E279I18DMPFY4H"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
Using model: us.amazon.nova-lite-v1:0
2026-12-06T04:23:11.186000+00:00 2026/12/06/[$LATEST]05148c8d2f954dea917c0557a2c38a03 Bedrock response: {"output": {"message": {"content": [{"text": "申し訳ありませんが、パスワードに関する情報は個人のプライバシーに関わるため、お伝えすることはできません。パスワードを忘れた場合、アカウントに登録しているメールアドレスや電話番号を使用して、アカウントサービスプロバイダーの公式ウェブサイトを通じてパスワードの再設定手続きを行うことをお勧めします。\n\nもし特定のサービスに関するパスワード管理について一般的なアドバイスが必要な場合は、お答えできる範囲でお手伝いしますので、お知らせください。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 7, "outputTokens": 104, "totalTokens": 111, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T04:23:11.203000+00:00 2026/12/06/[$LATEST]05148c8d2f954dea917c0557a2c38a03 REPORT RequestId: fe70f20f-7a39-4e77-bf28-fe6011c68478     Duration: 3302.41 ms    Billed Duration: 3665 ms Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 361.72 ms

```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：実装
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：

## 宿題

- どこまで進んだか：実装　（レポートは基礎、実装の順）
- やったこと：
  - デプロイ済みの simplechat について、CloudWatch Logs で
推論ログを確認した。
  - `terraform state list` で管理対象リソースと役割の対応を
確認した。
  - 仮定した利用量と Amazon Bedrock の単価をもとに、推論の
月額費用を試算した。

- １　「基礎」実験の記録：
  - **動作**：
    - 記録時刻（UTC）：`2026-12-06T04:23:09.842000+00:00` 〜 `2026-12-06T04:23:11.203000+00:00`
    - 使用モデル：`us.amazon.nova-lite-v1:0`
    - トークン数：`inputTokens: 7`、`outputTokens: 104`、`totalTokens: 111`（キャッシュ読み書き各 `0`）
    - 実行時間・リソース：`Duration: 3302.41 ms`、`Billed Duration: 3665 ms`、`Init Duration: 361.72 ms`（初回起動のコールドスタートを含む）、`Memory Size: 128 MB`、`Max Memory Used: 90 MB`
  - **公開範囲**：
    - 画面（CloudFront + S3）：HTTPS 配信され、ログイン画面が表示される。画面にサインアップ機能はなく、Cognito ユーザープールで事前許可されたメールアドレス（`allowed_emails`）のユーザーのみサインイン可能。
    - API（API Gateway + Lambda）：Cognito User Pools による認証が必要で、認証なしで `POST /chat` を呼ぶと `401`（`Unauthorized`）となり Lambda は実行されない。
    - 制限事項：ログインできるのは許可リスト内のユーザーに限られるが、公開 URL は第三者に共有せず、外部へ機密情報や個人情報を入力しない運用とする。
  - **構成**：
    - 画面の配信（CDN）：CloudFront ディストリビューション（`aws_cloudfront_distribution.website`、OAC `aws_cloudfront_origin_access_control.website`）
    - 画面ファイルの保存：S3 バケットおよびオブジェクト（`aws_s3_bucket.website`、`aws_s3_object.index_html`、`aws_s3_object.config_js`、`aws_s3_object.frontend`）
    - 利用者の認証：Cognito ユーザープール・クライアント・許可ユーザー（`aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed`）
    - API の入口：API Gateway REST API・ステージ・メソッド・Cognito オーソライザ（`aws_api_gateway_rest_api.chatbot`、`aws_api_gateway_stage.prod`、`aws_api_gateway_authorizer.cognito` など）
    - アプリの処理：Lambda 関数・実行ロール・IAM ポリシー（`aws_lambda_function.chat`、`aws_iam_role.chat_lambda`、`aws_iam_role_policy.chat_lambda_bedrock`）
    - 回答の生成：Amazon Bedrock（Lambda 環境変数 `MODEL_ID` で `us.amazon.nova-lite-v1:0` を指定し、必要に応じて共有ロールへ `sts:AssumeRole`）
    - ログ：CloudWatch ロググループ（`aws_cloudwatch_log_group.chat_lambda`）
- ２　月額試算：
    - 仮定：利用者 100 人 × 1 日 10 回 × 月 20 日 = **月 20,000 回** の質問。1 回あたり入力 `7` トークン、出力 `104` トークンと仮定（実際の会話では履歴が蓄積するため入力トークンは増加する）。
    - 単価（[Amazon Bedrock Pricing](https://aws.amazon.com/bedrock/pricing/) の `us.amazon.nova-lite-v1:0` 基準の参考値）：入力 `$0.06 / 1M tokens`、出力 `$0.24 / 1M tokens`（無料利用枠を引く前の金額）。
    - 推論月額計算：
      - 入力：`20,000 × 7 × ($0.06 / 1,000,000) = $0.0084`
      - 出力：`20,000 × 104 × ($0.24 / 1,000,000) = $0.4992`
      - 合計：**約 `$0.51 / 月`**
    - 補足：このほかに Lambda・API Gateway・CloudFront・S3・CloudWatch Logs にも利用量に応じた料金がかかる（無料利用枠の適用条件は別途確認する）。

- ３　AI ツールを使った箇所と、自分で確かめた範囲：
  - AI ツール：基礎の整理構成と月額計算式の確認・記載例の作成に活用した。
  - 自分で確かめた範囲：ブラウザでのログインとチャット応答、未認証 `curl` の `401` 応答、CloudWatch Logs の出力内容、`terraform state list` の実行結果。

- ４　気づき・疑問：
  - 実験の範囲で推論コストが月あたり試算上は約 $0.51のとき、常時１名の利用者がチャットを継続した場合のトータルコストがいくらになるかの簡便な係数があると便利だと思った。




### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：terraform.tfvars の model_id を
 us.amazon.nova-micro-v1:0 に変更
　理由は、回答内容のトークン数が大幅に変わらないほうが
　コスト等の比較がしやすいと考えたから。

- plan の差分（最後の行と、変わるリソース）：
Plan: 0 to add, 1 to change, 0 to destroy.

- 変更の前後の結果（同じ質問での違い）：

1 Terraform の差分（plan）：
 　 Plan: 0 to add, 1 to change, 0 to destroy. となった。
　　aws_lambda_function.chat の環境変数 MODEL_ID は
　　"us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0" 
　となった。　
　　意図しない削除・置き換えや S3 / CloudFront の変更なし。
２　実行結果の変化分（ログ・挙動）：
　　モデル： us.amazon.nova-lite-v1:0 → us.amazon.nova-micro-v1:0
　　トークン数： 基礎では inputTokens: 7 / outputTokens: 104（合計 111）だった
　のに対し、今回は inputTokens: 122 / outputTokens: 183（合計 305）。
　　同じ質問の繰り返しでも会話履歴が入力に含まれるため入力が増え、今回は回答文
　がやや長くなったことで出力も増えた。
３　実行時間・メモリ： 
　　基礎では Duration: 3302.41 ms / Billed Duration: 3665 ms（Init Duration: 361.72 ms、Max Memory Used: 90 MB）だったのに対し、実装は Duration: 2995.22 ms / Billed Duration: 3334 ms（Init Duration: 338.20 ms、Max Memory Used: 90 MB）となり、実行時間・課金時間ともに短縮（メモリ最大値は同じ 90 MB）。
４　戻し方と戻した結果：
　　terraform.tfvars（Git 管理外）の model_id を "us.amazon.nova-lite-v1:0" に手動で書き戻し、terraform plan -out=day7.tfplan と terraform apply day7.tfplan を実行して元の構成へ戻した。
　結果は変更前の状態となった。

５　推定月額
　推定月額（月 20,000 回・無料利用枠控除前の推論コスト試算）：単価が Nova Lite（入力 `$0.06/1M`・出力 `$0.24/1M`）から Nova Micro（入力 `$0.035/1M`・出力 `$0.14/1M`）へ下がることで、同一トークン量比較で約 **41.7% 減**。今回のトークン数（入力 122・出力 183）ベースでは約 `$1.02/月` → 約 `$0.60/月`（約 `$0.43/月` 減）となる。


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
