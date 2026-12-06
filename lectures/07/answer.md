# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Saved the plan to: day7.tfplan

To perform exactly these actions, run the following command to apply:
    terraform apply "day7.tfplan"
Releasing state lock. This may take a few moments...
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```{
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

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-b386fc93e6bec73f34f634d977"
- STEP 4 の `cloudfront_distribution_id`："E3B7R714OQ9WNR"

- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：


```Using model: us.amazon.nova-lite-v1:0
Bedrock response: {"output": {"message": {"content": [{"text": "申し訳ありませんが、AIモデルはリアルタイムの情報にアクセスできないため、現在の正確な時刻を伝えることはできません。しかし、あなたがいる場所の時刻を知りたい場合は、インターネットで時刻を検索したり、デバイスの時計を確認したりすることができます。また、もし特定の時間に関する質問や情報があれば、お手伝いできる範囲で喜んでお答えします。"}]
Duration: 847.55 
```

- 気づき・疑問：何度やってもログインができなかったがClaudeで解決した。間違っている際のログインの問題点の簡単な発見が困難であったので、チェックリストや一発で分かるようなプログラムがあると便利と感じた。


## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装 / 発展1 / 発展2
- やったこと：  - 演習の STEP 1〜5 を実施し、Terraform で Bedrock チャットアプリ（CloudFront / S3 / Cognito / API Gateway / Lambda / CloudWatch Logs）を自分の AWS アカウントにデプロイした
  - 画面からログインして質問し、回答が返ることと、Lambda のログに記録が残ることを確認した
  - ログの usage から、1 か月の推論費用と周辺サービスの費用を試算した

- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
### 動作
  ログ（直近の Lambda ログ。2026-12-06 UTC）で確かめた内容。

  | 項目 | 1 回目（06:48:03） | 2 回目（06:49:27） |
  |---|---|---|
  | 使ったモデル（Using model） | us.amazon.nova-lite-v1:0 | 同左 |
  | 入力トークン | 5 | 47 |
  | 出力トークン | 33 | 87 |
  | 実行時間（Duration） | 2433 ms（Init Duration 327 ms を含むコールドスタート） | 848 ms |
  | stopReason | end_turn | end_turn |

  - 自分のアカウントの Bedrock で動いており、共有の Bedrock への切り替え（Switching の行）はなかった
  - 2 回目の入力トークンが増えたのは、1 回目の会話が履歴として入力に含まれるため

  ### 公開範囲
  - 画面（CloudFront の URL）：URL を知っていれば、画面の HTML/JS は誰でも開ける。ログインしないと質問はできない
  - API（POST /chat）：Cognito のトークンが必要。ログインしないと 401 になる【要確認：STEP 5 手順 6 の curl の結果（401）を貼る】
  - サインアップ：無効。ログインできるのは `allowed_emails` に書いた 1 アドレスだけ
  - S3 バケット：一般公開は禁止。CloudFront 経由でのみ配信される

  ### 構成
  `terraform state list` で確かめた。`data.` で始まる 8 行（読み取り専用）を除くと、作成されたリソースは 36 個で、apply の `36 added` と一致した。

  | 役割 | AWS のサービス | リソース（Terraform） |
  |---|---|---|
  | 画面の配信（CDN） | CloudFront | aws_cloudfront_distribution.website、aws_cloudfront_origin_access_control.website |
  | 画面ファイルの保存 | S3 | aws_s3_bucket.website、aws_s3_bucket_policy.website、aws_s3_bucket_public_access_block.website、aws_s3_bucket_cors_configuration.website、aws_s3_object（index_html、config_js、frontend の assets 2 ファイル） |
  | 利用者の認証 | Cognito | aws_cognito_user_pool.chatbot、aws_cognito_user_pool_client.chatbot、aws_cognito_user.allowed[0] |
  | API の入口 | API Gateway | aws_api_gateway_rest_api.chatbot、aws_api_gateway_resource.chat、aws_api_gateway_method.chat_post、aws_api_gateway_integration.chat_post、aws_api_gateway_authorizer.cognito、aws_api_gateway_deployment.chatbot、aws_api_gateway_stage.prod、OPTIONS 関連（method・integration・response、CORS 用）、aws_api_gateway_gateway_response.cors（4XX・5XX） |
  | アプリの処理 | Lambda | aws_lambda_function.chat、aws_lambda_permission.api_gateway（API Gateway から呼ぶ許可）、aws_iam_role.chat_lambda（実行ロール） |
  | 回答の生成 | Bedrock（Nova Lite） | Bedrock 自体は Terraform のリソースではない。呼び出す権限 aws_iam_role_policy.chat_lambda_bedrock と、モデル ID（変数 model_id）で使う |
  | ログ | CloudWatch Logs | aws_cloudwatch_log_group.chat_lambda、aws_iam_role_policy_attachment.chat_lambda_basic（ログを書き込む権限） |

 ### 月額試算
  前提：利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回/月
  単価：Nova Lite 入力 $0.06 / 出力 $0.24（100 万トークンあたり、us-east-1）【要確認：Bedrock 料金ページの Amazon Nova の欄で、us-east-1 の Nova Lite（Standard）と一致するか確かめる】

  推論の月額 = 質問数 ×（入力トークン × 入力単価 ＋ 出力トークン × 出力単価）

  | ケース | 入力/出力トークン | 月額 |
  |---|---|---|
  | ログの実測（1 回目） | 5 / 33 | 約 $0.16 |
  | ログの実測（2 回目） | 47 / 87 | 約 $0.47 |
  | 想定（会話の履歴を含む） | 1,000 / 500 | 約 $3.60 |

  周辺サービス（無料利用枠を引く前の概算）：

  | サービス | 前提 | 月額 |
  |---|---|---|
  | Lambda | 128MB・約 1 秒 × 20,000 回 | 約 $0.05 |
  | API Gateway（REST） | $3.50/100 万リクエスト（OPTIONS を含む場合は 2 倍） | $0.07〜0.14 |
  | CloudFront | 画面の初回配信 約 0.3MB × 2,000 訪問 | 約 $0.06 |
  | S3 | 画面ファイル約 1MB | ほぼ $0 |
  | CloudWatch Logs | 約 2KB × 20,000 回 ≒ 40MB | 約 $0.02 |

  合計：実測ベースで約 $0.7、想定ベースで約 $3.9（周辺サービスは約 $0.2〜0.3）。費用の大半は Bedrock の推論。


  - 内訳：API Gateway 17、CloudFront 2、CloudWatch Logs 1、Cognito 3、IAM 3、Lambda 2、S3 8（バケット関連 4、ファイル 4）の合計 36


- AI ツールを使った箇所と、自分で確かめた範囲：
  - AI（Claude）を使った箇所：ログインできない原因の切り分けとコマンドの案、ログが出ないときの確認手順、Nova Lite の単価の調査、月額試算の計算と周辺サービスの概算、この記録の下書き
  - 自分で確かめた範囲：
 - 　　plan の内容を読み、No changes になることを確認して apply した
　　　- 画面にログインして質問し、回答が返ることを確認した
　　　 Lambda のログで、モデル・トークン数・実行時間を確認した
- 気づき・疑問：
 - ログが `--since 10m` で出ないときは、質問からの経過時間や実行するディレクトリを確かめる必要がある
  - 費用の大半は推論で、会話の履歴が入力に積み上がるため、実際の費用は実測値より大きくなる。履歴の長さを制限すると、費用はどう変わるか
  - 疑問：無料利用枠は、アカウントの種類や作成時期でどう変わるか

- どこまで進んだか：基礎 / 実装 / 発展1 / 発展2
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
- AI ツールを使った箇所と、自分で確かめた範囲：
- 気づき・疑問：

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：　terraform.tfvars の model_id us.amazon.nova-micro-v1:0 に変更　
  理由　モデルによる変化を確認したかった。
- plan の差分（最後の行と、変わるリソース）：Changes to Outputs:
  ~ model_id                   = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
- 変更の前後の結果（同じ質問での違い）：
項目 | 変更前（nova-lite） | 変更後（nova-micro） |
  |---|---|---|
  | 質問1 入力/出力トークン | 5 / 33 | 5 / 138 |
  | 質問2 入力/出力トークン | 47 / 87 | 153 / 105 |
  | 質問1 実行時間（コールドスタート） | 2433 ms | 2949 ms |
  | 質問2 実行時間（ウォーム） | 848 ms | 755 ms |
  | 質問1 回答 | 挨拶として返答 | 言葉の解説（意図を取り違え） |
  | 質問2 回答 | 時刻は答えられないと説明 | 言い回しの解説（質問に答えていない） |
- 戻し方と、戻した結果：terraform.tfvars の model_id を nova-lite に手で書き戻し、plan（MODEL_ID の 1 か所の更新のみ）→ apply。
  ログの Using model: が us.amazon.nova-lite-v1:0 に戻ったことを確認した

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル： Gemini API 
- API の仕様（認証・リクエストとレスポンスの形）：
  - 呼び出し：POST https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent（HTTPS）。curl で最小の 1 リクエストを通し、HTTP エラーなく回答が返ることを確認した
  - 認証：リクエストヘッダー x-goog-api-key に API キーを入れる（Bedrock は Lambda の実行ロールによる IAM 認証で、キーは不要）
  - リクエスト：{"contents":[{"role":"user","parts":[{"text":"..."}]}]}。会話の履歴は contents に並べ、役割は user と model（Bedrock の assistant は、Gemini に送るときだけ model に変える）。生成の設定は generationConfig（maxOutputTokens・temperature）
  - レスポンス：
    - 回答：candidates[0].content.parts[0].text（Bedrock は output.message.content[0].text）
    - 終了理由：candidates[0].finishReason が STOP（Bedrock の stopReason の end_turn に相当）
    - トークン数：usageMetadata の promptTokenCount（入力）・candidatesTokenCount（出力）・totalTokenCount（合計）。今回の質問「桃太郎の話を3行で教えて」は、入力 9・出力 74・合計 83（Bedrock の usage は inputTokens・outputTokens）
    - parts には text のほかに thoughtSignature（モデルの内部情報）が入る。回答は text のみ使う
  - 画面とやりとりする形式（message と conversationHistory）は変えず、Lambda の中で変換する

- API キーの渡し方： Secrets Manager 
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
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-アカウント ID-us-east-1 を削除しました。
