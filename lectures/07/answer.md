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

※ plan の再実行により最初の計画ファイルが上書きされたため、保存していた初回のターミナルログから該当部分を抽出し、アカウントIDをマスキングした。
```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：ELER0MLFP05RM
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）HTTP/2 401

```text
2026-12-01T16:04:41.718000+00:00 2026/12/01/[$LATEST]9f78aa4693da4ad295e89f301fdcf96e Using model: us.amazon.nova-lite-v1:0
2026-12-01T16:04:42.928000+00:00 2026/12/01/[$LATEST]9f78aa4693da4ad295e89f301fdcf96e Bedrock response: {"output": {"message": {"content": [{"text": "量子もつれとは、量子力学における現象で、二つの量子状態が互いに密接に関連し、一方の状態が観測されると、もう一方の状態も即座に確定するという特性です。この関係は距離に関係なく持続し、量子情報技術や量子通信の基礎となる重要な概念です。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 86, "outputTokens": 86, "totalTokens": 172, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-01T16:04:42.938000+00:00 2026/12/01/[$LATEST]9f78aa4693da4ad295e89f301fdcf96e REPORT RequestId: 0a763a8c-9455-4f22-b286-2ca5622fa1c0    Duration: 2986.80 ms    Billed Duration: 3357 ms       Memory Size: 128 MB      Max Memory Used: 90 MB  Init Duration: 369.32 ms
```

- 気づき・疑問：Terraformを使用することで、Lambda、API Gateway、Cognito、CloudFrontなど、複数のAWSサービスを一括して構築できることを確認した。当初、AWSの管理画面でLambda関数が表示されなかったため、アカウントIDの設定に問題があると考えた。しかし、原因は管理画面で選択していたリージョンとデプロイ先のリージョンが異なっていたことであった。このことから、AWSではアカウントIDだけでなく、リージョンの確認も重要であることを学んだ。また、適用済みの計画を再度適用するとSaved plan is staleとなり、改めてplanを実行するとNo changesとなることを確認した。この結果から、Terraformがstateを利用してインフラの状態を管理し、構成に差分がなければ不要な変更を行わないことを理解した。さらに、ログインせずにAPIを呼び出すと401が返ることから、認証によるアクセス制御が機能していることを確認した。実際に公開されたチャットアプリから質問を送信し、Amazon BedrockのNova Liteによる回答が得られることを確認した。また、CloudWatchのログから、入力・出力トークン数、Lambdaの実行時間、課金対象時間、メモリ使用量を確認できた。AIアプリケーションをクラウド上で動作させるだけでなく、ログを利用して処理性能や利用コストを定量的に把握できることを学んだ。また、Lambdaの初期化時間と実行時間が個別に記録されていることから、実行環境の初期化が応答時間や利用料金にどの程度影響するのかにも関心を持った。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：Terraformを使用して、Amazon Bedrockを利用するチャットアプリケーションをAWSにデプロイした。デプロイ前にアカウントID、リージョン、作業ロールを確認し、planで作成資源、公開範囲、IAMの権限を確認した。applyでは36個のリソースが作成された。デプロイ後は、別ブラウザでログイン前後の動作を確認し、質問を送信して回答が返ることを確認した。また、CloudWatchからLambdaのログを取得し、リクエストID、実行時刻、入出力トークン数、実行時間、メモリ使用量を確認した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：  
【動作】  
Amazon Nova Liteを使用したチャットアプリから正常に回答が得られた。演習時および宿題時の実行結果は以下のとおりであった。


  | 項目 | 演習時 | 宿題1回目 | 宿題2回目 |
  |---|---:|---:|---:|
  | 入力トークン数 | 86 | 19 | 155 |
  | 出力トークン数 | 86 | 108 | 158 |
  | 合計トークン数 | 172 | 127 | 313 |
  | 実行時間（ms） | 2986.80 | 3573.67 | 1445.12 |
  | 課金対象時間（ms） | 3357 | 3931 | 1446 |
  | 初期化時間（ms） | 369.32 | 357.30 | 記録なし |
  | 最大メモリ使用量（MB） | 90 | 90 | 90 |  
    
  CloudWatchのログにより、各処理の時刻とリクエストIDを確認した。 

【公開範囲】

Web画面はCloudFrontを通してインターネットに公開されているが、チャット機能を利用できるのはCognitoによって認証されたユーザーに限定されている。ログインせずにcurlでAPIを呼び出した結果、HTTP/2 401が返り、認証によるアクセス制御が機能していることを確認した。また、S3のパブリックアクセスはブロックされている。

【構成】

  - S3：Webアプリケーションの保存
  - CloudFront：Webアプリケーションの配信
  - Cognito：ユーザー認証
  - API Gateway：APIの受付と認証確認
  - Lambda：バックエンド処理
  - Bedrock：生成AIによる回答生成
  - IAM：アクセス権限の管理
  - CloudWatch：ログの記録と監視
  - Terraform：インフラ構成の自動構築・管理

【月額試算】

個人の学習用途を想定し、利用者1人、1日20回、月30日間の利用と仮定した。月間リクエスト数は600回とした。  
演習および宿題の3回の測定値から、平均入力トークン数86.67、平均出力トークン数117.33、平均課金対象時間2.91133秒、Lambdaの設定メモリ容量128MBとして計算した。

  | サービス | 月額費用（USD） |
  |---|---:|
  | Bedrock（入力） | 0.003120 |
  | Bedrock（出力） | 0.016896 |
  | Lambda（実行時間） | 0.003639 |
  | Lambda（リクエスト） | 0.000120 |
  | API Gateway | 0.002100 |
  | 合計 | 0.025875 |


1ドル150円と仮定すると、月額約3.88円となった。なお、AWSの公開料金を参考とした主要3サービスの概算であり、無料利用枠、通信量、その他のAWSサービスの費用および税金は含めていない。

【失敗した場所と原因】

AWS管理画面でLambda関数が表示されなかったため、当初はAWSアカウントIDの設定に問題があると考えた。AWS CLIを使用してアカウントIDや認証設定を確認した結果、管理画面で選択していたリージョンとデプロイ先のリージョンが異なっていたことが原因であると分かった。

また、適用済みのplanを再度適用した際にSaved plan is staleというエラーが発生した。その後、planを再作成することでNo changesとなることを確認した。
- AI ツールを使った箇所と、自分で確かめた範囲：Terraformの実行ログの分析、AWSサービスの構成の整理、Lambda関数が表示されない原因の切り分け、CloudWatchのログの比較、月額費用の試算にChatGPTを利用した。Terraformによるデプロイ、AWS CLIによる実行先の確認、ブラウザでのログイン前後の動作、質問に対する回答、curlによる401の確認およびCloudWatchのログ取得は自分で実施した。
- 気づき・疑問：Lambdaの実行ログを複数回取得して比較したところ、宿題の2回目では初期化時間の記録がなく、1回目と比較して課金対象時間が約63.2％短縮されていた。同じログストリームであることから、Lambdaの実行環境が再利用されたと考えられる。ただし、実行時間の差は初期化時間だけでは説明できず、Bedrockの応答時間などの影響もあると考えた。また、会話を継続した際に入力トークン数が増加したことから、会話履歴が利用コストに影響する可能性があると考えた。今回の演習と宿題を通じて、AIアプリケーションの開発では、回答品質だけでなく、認証、公開範囲、実行性能、利用コストも含めてシステム全体を評価することが重要であると学んだ。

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
- `terraform destroy` の最後の行：Destroy complete! Resources: 36 destroyed.
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。
