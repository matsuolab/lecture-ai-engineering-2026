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
- STEP 4 の `cloudfront_distribution_id`：EMZPOIEJBDVLF
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-07T07:13:22.365000+00:00 2026/12/07/[$LATEST]3962b7c92433492798be691ba7b29b62 Using model: us.amazon.nova-lite-v1:0
2026-12-07T07:13:25.938000+00:00 2026/12/07/[$LATEST]3962b7c92433492798be691ba7b29b62 Bedrock response: {"output": {"message": {"content": [{"text": "クラウドコンピューティングは、インターネットを通じて、コンピューターのリソース（ハードウェア、ソフトウェア、ストレージなど）をオンデマンドで利用できるサービスです。以下に、クラウドコンピューティングの仕組みとそのメリット・デメリットを詳しく説明します。\n\n### クラウドコンピューティングの仕組み\n\n1. **基盤として必要なITインフラ**：\n   - **データセンター**：大規模なデータセンターは、物理的なサーバー、ストレージ、ネットワーク機器、電力供給などを含みます。\n   - **仮想化技術**：仮想マシン（VM）やコンテナ技術を用いて、物理サーバーのリソースを仮想的に分割し、複数の仮想環境を一つの物理サーバー上で動作させます。\n\n2. **サービスモデル**：\n   - **IaaS（Infrastructure as a Service）**：仮想化されたコンピューティングリソース（サーバー、ストレージ、ネットワーク）を提供します。ユーザーはオペレーティングシステムやアプリケーションをインストールし管理します。\n   - **PaaS（Platform as a Service）**：アプリケーション開発のためのプラットフォームと環境を提供します。開発者はプラットフォーム上でアプリケーションを開発・デプロイできます。\n   - **SaaS（Software as a Service）**：アプリケーションソフトウェアをインターネット経由で提供します。ユーザーはアプリケーションを直接利用し、メンテナンスやアップデートはプロバイダーが行います。\n\n3. **デリバリーモデル**：\n   - **パブリッククラウド**：一般向けに提供されるサービスで、クラウドサービスプロバイダーが所有するインフラを利用します（例：Amazon Web Services (AWS)、Microsoft Azure、Google Cloud Platform）。\n   - **プライベートクラウド**：特定の組織のために構築されたサービスで、その組織の内部でのみ利用されます。\n   - **ハイブリッドクラウド**：パブリッククラウドとプライベートクラウドの両方を組み合わせたサービスモデルです。\n   - **コミュニティクラウド**：複数の組織で共有されるクラウドで、特定のコミュニティの共通のニーズに対応します。\n\n### クラウドコンピューティングのメリット\n\n1. **コスト削減**：\n   - "}], "role": "assistant"}}, "stopReason": "max_tokens", "usage": {"inputTokens": 22, "outputTokens": 512, "totalTokens": 534, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T07:13:25.946000+00:00 2026/12/07/[$LATEST]3962b7c92433492798be691ba7b29b62 REPORT RequestId: 52cbf9c7-a445-49b0-bf75-39609f3bd05f    Duration: 5419.13 ms    Billed Duration: 5777 ms    Memory Size: 128 MB     Max Memory Used: 90 MB      Init Duration: 357.39 ms
```

- 気づき・疑問：Terraformを利用することで、複数のAWSサービスをまとめて構築でき、planによって変更内容を事前に確認できることを学んだ。また、Cognitoによる認証やCloudWatchによるログ管理の重要性を理解した。実際にクラウド上でAIアプリケーションを動かすことで、開発だけでなく、セキュリティや運用、費用管理も重要であると感じた。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：実装
- やったこと：Terraformを使用してAWS上にチャットアプリをデプロイし、ログイン、AIの回答生成、APIの認証、Lambdaのログを確認した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：動作：2026年12月7日16時13分頃にAmazon Nova Liteを使用して回答を生成した。入力22トークン、出力512トークン、合計534トークンであった。Lambdaの実行時間は5419.13ms、最大メモリ使用量は90MBであった。stopReasonがmax_tokensであり、生成上限に達したことを確認した。

公開範囲：画面はCloudFront経由でアクセスできるが、チャット機能を利用するにはCognitoによる認証が必要である。未認証のAPIアクセスではHTTP/2 401が返った。サインアップは管理者のみに制限されている。

構成：CloudFrontが画面配信、S3が画面ファイルの保存、Cognitoが利用者認証、API GatewayがAPIの入口、Lambdaがアプリの処理、Bedrockが回答生成、CloudWatch Logsがログ管理を担当する。

月額試算：利用者100人、1日10回、月20日と仮定し、月間質問数を20000回とした。入力単価を100万トークンあたり0.06ドル、出力単価を0.24ドルとすると、20000×（22×0.06÷1000000＋512×0.24÷1000000）＝2.484ドル/月となる。無料利用枠やBedrock以外のサービス料金は含めていない。
- AI ツールを使った箇所と、自分で確かめた範囲：エラーへの対処、ログの分析、月額試算を行った
- 気づき・疑問：生成トークン数の上限に達すると回答が途中で終了することが分かった。生成量の設定を変更することで、回答の長さや実行時間、推論費用がどのように変化するか確認したい。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：simplechat/lambda/index.py の195行目にある maxTokens を512から128に変更した。生成トークン数の上限を75%削減することで、回答の長さ、実行時間、推論費用にどのような影響があるか確認するためである。
- plan の差分（最後の行と、変わるリソース）：Plan: 0 to add, 1 to change, 0 to destroy. となった。
aws_lambda_function.chat の source_code_hash が変更され、既存のLambda関数が更新されることを確認した。applyの結果は Apply complete! Resources: 0 added, 1 changed, 0 destroyed. であった。
- 変更の前後の結果（同じ質問での違い）：applyの結果は Apply complete! Resources: 0 added, 1 changed, 0 destroyed. であった。

変更の前後の結果（同じ質問での違い）：「クラウドコンピューティングの仕組みとメリット、デメリットについて詳しく説明してください。」という同じ質問で比較した。入力トークン数はともに22であったが、出力トークン数は512から128に減少し、75%削減された。Lambdaの実行時間は5419.13msから2778.11msとなり、今回の測定では約48.7%短縮された。最大メモリ使用量はともに90MBであった。stopReasonはともにmax_tokensであった。変更前はクラウドの仕組みやサービスモデル、メリットの冒頭まで説明されたが、変更後はIaaSの説明途中で回答が終了した。月間20000回の利用を仮定したBedrockの推論費用は2.484ドルから0.6408ドルとなり、約74.2%削減される試算となった。この結果から、生成トークン数の制限によって費用や実行時間を削減できる一方、回答の情報量が減少することを学んだ。
- 戻し方と、戻した結果：simplechat/lambda/index.py の maxTokens を128から512に戻した。Terraformのplanは Plan: 0 to add, 1 to change, 0 to destroy. となり、Lambdaのsource_code_hashが初回デプロイ時の値に戻ることを確認した。applyの結果は Apply complete! Resources: 0 added, 1 changed, 0 destroyed. であった。同じ質問で動作確認した結果、入力22トークン、出力512トークン、合計534トークンとなり、初回と同じ出力トークン数に戻った。Lambdaの実行時間は4431.48ms、最大メモリ使用量は90MBであった。以上から、Terraformを利用して設定の変更と復元を安全に管理できることを確認した。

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
