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
- STEP 4 の `cloudfront_distribution_id`：`E18UDI1JD4I7KH`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-06T13:30:02.995000+00:00 2026/12/06/[$LATEST]3cd247a674da4c03b62370d857c06fcf Using model: us.amazon.nova-lite-v1:0
2026-12-06T13:30:06.761000+00:00 2026/12/06/[$LATEST]3cd247a674da4c03b62370d857c06fcf Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！「帰納的バイアス」という概念は、主に機械学習と人工知能の分野で使われる用語です。ここでは、帰納的バイアスの基本的な概念とその重要性について説明します。\n\n### 帰納的バイアスとは\n\n帰納的バイアス（inductive bias）とは、モデルが観測されたデータから学習する際に、特定の方向や形態に学習を導く傾向や制約のことです。機械学習モデルがデータから学習する際、すべての可能なパターンやモデルを等しく検討することは不可能です。したがって、特定の仮定や制約に基づいて学習プロセスをガイドする必要があります。これが帰納的バイアスです。\n\n### 帰納的バイアスの重要性\n\n1. **学習能力**:\n   帰納的バイアスは、モデルがデータから正しく学習し、新しい観測データに対して適切に予測を行うために不可欠です。適切な帰納的バイアスを持つことで、モデルは過学習（overfitting）や過少学習（underfitting）を避けることができます。\n\n2. **汎化能力**:\n   帰納的バイアスは、モデルの汎化能力に影響を与えます。汎化能力とは、モデルが未知のデータに対してうまく機能する能力のことです。適切な帰納的バイアスを持つモデルは、新しいデータに対しても有効な予測を行うことができます。\n\n3. **仮定の明示化**:\n   帰納的バイアスは、モデルが学習する際の仮定や制約を明示化します。これにより、研究者や開発者がモデルの適用範囲や限界を理解し、適切なモデル選択を行うことができます。\n\n### 例\n\n例えば、線形回帰モデルは、データが線形関係にあるという帰納的バイアスを持っています。一方で、サポートベクターマシン（SVM）は、データを可能な限り広い範囲で分離しようとする帰納的バイアスを持っています。\n\n### 帰納的バイアスの種類\n\n1. **構造的バイアス（Structural Bias）**:\n   モデルの構造や形態に関連するバイアス。例えば、ニューラルネットワークの層の数やノード"}], "role": "assistant"}}, "stopReason": "max_tokens", "usage": {"inputTokens": 63, "outputTokens": 512, "totalTokens": 575, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T13:30:06.776000+00:00 2026/12/06/[$LATEST]3cd247a674da4c03b62370d857c06fcf REPORT RequestId: 8f7c3c5b-6233-47e1-b19f-611fb7429fd7   Duration: 5603.74 ms    Billed Duration: 6003 ms        Memory Size: 128 MB    Max Memory Used: 90 MB  Init Duration: 398.77 ms
```

- 気づき・疑問：CloudFront の画面はログイン前でも表示できる一方、API は Cognito の認証が必要で、未ログインの POST は `HTTP/2 401` になった。ログでは入力 63・出力 512 トークンで `stopReason` が `max_tokens` だったため、回答は設定上限で途中までになっている。会話履歴も入力に含まれるので、会話が長くなるほど入力トークン数と費用が増える点が気になった。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：演習で行ったデプロイとログイン後の質問・未ログイン API 呼び出しを基礎の記録として整理し、構成と推論費用を確認した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作：2026-12-06 13:30 UTC のログで `Using model: us.amazon.nova-lite-v1:0` を確認。Bedrock の `usage` は入力 63、出力 512 トークン、`stopReason` は `max_tokens`。Lambda の実行時間は 5603.74 ms（ログ時刻 13:30:06.776 UTC）。
  - 公開範囲：CloudFront の画面 URL はインターネットから開けるが、S3 バケット自体は公開されず CloudFront 経由の読み取りのみ。API エンドポイントにはアクセスできるものの、チャット POST は Cognito 認証が必要で、未ログインでは 401 となり Lambda は呼ばれない。サインアップは無効で、`allowed_emails` に設定された利用者だけが招待・ログインできる。URL 自体はここには記載しない。
  - 構成：画面配信は CloudFront（`aws_cloudfront_distribution.website`）、画面ファイル保存は S3（`aws_s3_bucket.website`）、認証は Cognito（`aws_cognito_user_pool.chatbot` と許可ユーザー）、API 入口は API Gateway（Cognito authorizer 付き）、処理は Python Lambda（`aws_lambda_function.chat`）、回答生成は Amazon Bedrock（Amazon Nova Lite）、ログは CloudWatch Logs（`aws_cloudwatch_log_group.chat_lambda`）。Terraform state 用の S3 バケットも別途使用する。
  - 月額試算（推論のみ、無料利用枠を差し引く前）：利用者 100 人 × 1 日 10 回 × 20 日 = 月 20,000 回と仮定。ログの 1 回分（入力 63、出力 512 トークン）を各回の目安にし、Amazon Nova Lite の単価を入力 $0.06 / 100 万トークン、出力 $0.24 / 100 万トークンとして計算すると、20,000 × (63 × $0.06 / 1,000,000 + 512 × $0.24 / 1,000,000) = **約 $2.53/月**。単価は [Amazon Bedrock の料金ページ](https://aws.amazon.com/bedrock/pricing/) を参照。会話履歴の増加や実際の出力量で変わる概算であり、Lambda・API Gateway・CloudFront・S3・CloudWatch Logs などの料金は含めていない。無料利用枠も差し引いておらず、適用条件はアカウントごとに別途確認が必要。
- AI ツールを使った箇所と、自分で確かめた範囲：この記録の整理と試算に AI を使用。提示済みの演習結果・Lambda ログと教材および Terraform 定義を照合し、トークン数・時刻・実行時間・構成・計算式を確認した。AWS へ再接続して稼働状態や請求額を確認したものではない。
- 気づき・疑問：1 回の推論費用は小さく見えても、会話履歴を毎回送る設計では入力トークンが蓄積する。利用者数や会話の長さが増えた場合の上限・履歴の扱いをどう設計するか、また推論以外の常時稼働・転送・ログの費用が全体にどの程度加わるかを確認したい。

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

- 片付けの状況：済 / 後で行う（予定の時期：　　）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
