
# 第7回 解答

## 演習

- STEP 3 の plan の最後の行：

```text
Plan: 36 to add, 0 to change, 0 to destroy.
```

- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック：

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

- STEP 4 の apply の最後の行：

```text
Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
```

- STEP 4 の `cloudfront_distribution_id`：＜E1C1SR8VVSWLYH＞

- STEP 5 のログイン前の API の結果（`curl` の1行目）：

```text
HTTP/2 401
```

- STEP 5 の Lambda のログ：

```text
2026-12-02T11:12:08.616000+00:00 Using model: us.amazon.nova-lite-v1:0
2026-12-02T11:12:10.843000+00:00 Bedrock response: {"usage":{"inputTokens":15,"outputTokens":242,"totalTokens":257}}
2026-12-02T11:12:10.858000+00:00 REPORT RequestId: 012262d0-a0e8-497e-b8c6-9a84699da357 Duration: 4120.66 ms Billed Duration: 4497 ms Memory Size: 128 MB Max Memory Used: 90 MB Init Duration: 375.45 ms
```

※ 上記のログは実測結果の要約である。Bedrock responseの回答本文などを省略している。

- 気づき・疑問：

Terraformを利用することで、CloudFront、S3、Cognito、API Gateway、Lambdaなど複数のAWSリソースをコードから構築できることを学んだ。

特に、`terraform plan`で作成・変更・削除されるリソースを事前に確認してから`terraform apply`を実行することが、安全なデプロイに重要であると理解した。

また、認証なしのAPIアクセスではHTTP 401が返り、ログイン後はAIの回答を取得できた。CloudWatch Logsからモデル名、トークン数、処理時間なども確認でき、公開後のシステム運用における監視の重要性を理解した。

## 宿題

- どこまで進んだか：基礎・実装まで完了（発展1・発展2は未実施）

- やったこと：

Amazon Bedrockを利用するAIチャットアプリを、Terraformによって講座用AWSアカウント上にデプロイした。

AWS CLIのSSO認証、Terraformの変更計画確認、初回デプロイ、Cognitoによるログイン、AIの回答確認、未認証APIアクセスの検証、CloudWatch Logsによる監視を実施した。

さらに、実装課題ではAIモデルをAmazon Nova LiteからNova Microへ変更し、同じ質問で動作を比較した。その後、Terraformを使用して元のNova Liteに戻し、復元後のログも確認した。

### 基礎の記録

**1. 動作**

- 実施日：2026年12月2日
- AWSリージョン：us-east-1
- Lambdaログ時刻：2026年12月2日 20:12頃（日本時間）
- 使用モデル：Amazon Nova Lite
- モデルID：`us.amazon.nova-lite-v1:0`
- 入力トークン数：15
- 出力トークン数：242
- 合計トークン数：257
- Lambda実行時間：4,120.66 ms
- 課金対象実行時間：4,497 ms
- 最大使用メモリ：90 MB / 128 MB

ブラウザからCognitoによるログインを行い、「人工知能とは何ですか？日本語で簡単に説明してください。」と質問したところ、日本語の回答が正常に返された。

CloudWatch Logsからも、Amazon Nova Liteが呼び出され、回答が正常に生成されたことを確認した。

**2. 公開範囲**

画面はCloudFront経由で配信され、URLを知っている利用者はログイン画面にアクセスできる。

ただし、チャット機能の利用にはAmazon Cognitoによる認証が必要である。Terraformの`allowed_emails`で許可したメールアドレスの利用者のみがログインでき、画面からの自由なサインアップはできない設定になっている。

認証トークンを付けずにチャットAPIへPOSTリクエストを送信したところ、以下の結果となった。

```text
HTTP/2 401
```

未認証の利用者によるAPIへのアクセスが拒否されることを確認した。

**3. 構成**

| 役割 | AWSサービス | 用途 |
|---|---|---|
| 画面配信 | CloudFront | チャット画面の配信 |
| 画面ファイル保存 | S3 | Reactのビルド済みファイルを保存 |
| 認証 | Cognito | 許可した利用者のログイン認証 |
| API | API Gateway | 認証付きAPIの提供 |
| 処理 | Lambda | Pythonによるチャット処理 |
| AIモデル | Bedrock | Nova Liteによる回答生成 |
| ログ | CloudWatch Logs | 実行状況・モデル応答の確認 |
| インフラ管理 | Terraform | AWSリソースの構築・変更・削除 |
| state保存 | S3 | Terraformの管理情報を保存 |

初回デプロイでは、Terraformによって36個のリソースが作成され、既存リソースの変更や削除は発生しなかった。

**4. 月額費用の試算**

以下の利用量を仮定した。

- 利用者数：100人
- 1人あたりの質問数：10回/日
- 利用日数：20日/月
- 月間質問数：20,000回
- 1回あたり入力トークン：15
- 1回あたり出力トークン：242

Amazon Nova Liteの推論単価を以下のように設定した。

- 入力：100万トークンあたり0.06米ドル
- 出力：100万トークンあたり0.24米ドル

入力費用：

```text
20,000 × 15 × 0.06 / 1,000,000 = 0.018 USD
```

出力費用：

```text
20,000 × 242 × 0.24 / 1,000,000 = 1.1616 USD
```

月額推論費用：

```text
0.018 + 1.1616 = 1.1796 USD
```

**Amazon Bedrockの推論費用は、月額約1.18米ドルと試算した。**

料金参照先：
https://aws.amazon.com/bedrock/pricing/

この試算はBedrockの推論費用のみであり、Lambda、API Gateway、CloudFront、S3、CloudWatch Logsなどの費用は含まない。無料利用枠も差し引いていない。

また、1回の実測トークン数を一律に適用した概算であり、会話履歴の増加や質問内容によって実際の費用は変化する。

### AIツールを使った箇所と、自分で確かめた範囲

ChatGPTを使用して、AWS CLI、Terraform、Codespacesの操作手順、変更計画の読み方、ログの確認方法、費用試算、演習結果の整理について支援を受けた。

一方、AWSへのログイン、Terraformのplanとapply、ブラウザでのログイン認証、AIへの質問送信、HTTP 401の確認、CloudWatch Logsの取得、モデル変更および復元操作は自分で実行し、結果を確認した。

### 気づき・疑問

今回の演習では、ローカル環境で開発する場合と異なり、クラウド上でアプリケーションを公開する際には認証、アクセス制御、権限管理、監視、費用管理が必要であると学んだ。

また、Terraformを用いることで、設定変更の影響範囲を事前に確認しながら再デプロイできることを理解した。

今後は、システム変更時の安全な切り替えや障害発生時の復旧についても学習したい。

### 実装 の記録

- 変更したところと理由：

`simplechat/terraform/terraform.tfvars`の`model_id`を変更した。

変更前：

```hcl
model_id = "us.amazon.nova-lite-v1:0"
```

変更後：

```hcl
model_id = "us.amazon.nova-micro-v1:0"
```

変更理由は、AIモデルの設定だけを変更して再デプロイする方法を学び、モデル変更前後の回答内容と処理時間を比較するためである。

- plan の差分（最後の行と、変わるリソース）：

```text
Plan: 0 to add, 1 to change, 0 to destroy.
```

変更対象は`aws_lambda_function.chat`で、Lambdaの環境変数`MODEL_ID`のみが更新されることを確認した。

```text
# aws_lambda_function.chat will be updated in-place
~ resource "aws_lambda_function" "chat" {
      id = "simplechat-chat"
      # (32 unchanged attributes hidden)

    ~ environment {
        ~ variables = {
            ~ "MODEL_ID" = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
            # (1 unchanged element hidden)
          }
      }
      # (3 unchanged blocks hidden)
  }
```

再デプロイ結果：

```text
Apply complete! Resources: 0 added, 1 changed, 0 destroyed.
```

- 変更の前後の結果（同じ質問での違い）：

両モデルに次の質問を送信した。

「人工知能とは何ですか？日本語で簡単に説明してください。」

どちらのモデルでも正常に日本語の回答を取得できた。

| 比較項目 | Nova Lite（変更前） | Nova Micro（変更後） |
|---|---:|---:|
| 応答 | 成功 | 成功 |
| 入力トークン数 | 15 | 276 |
| 出力トークン数 | 242 | 244 |
| 合計トークン数 | 257 | 520 |
| Lambda実行時間 | 4,120.66 ms | 3,334.56 ms |
| 課金対象実行時間 | 4,497 ms | 3,687 ms |
| 最大使用メモリ | 90 MB | 90 MB |

Nova Liteでは、機械学習、自然言語処理、画像認識、ロボット工学などについて説明された。

Nova Microでは、学習能力、推論能力、問題解決能力、自然言語処理、感知能力などについて説明された。

今回の1回ずつの測定では、Nova MicroのLambda実行時間はNova Liteより785.10 ms、約19.1％短かった。

ただし、入力トークン数が異なっており、会話履歴などの条件が一致していなかった可能性がある。また、各モデル1回のみの実測であるため、処理性能の優劣は判断できない。

CloudWatch Logsでは、変更後に以下のモデルが使用されたことを確認した。

```text
2026-12-02T11:36:22.652000+00:00 Using model: us.amazon.nova-micro-v1:0
```

- 戻し方と、戻した結果：

`terraform.tfvars`のモデルIDを、元のAmazon Nova Liteに戻した。

```hcl
model_id = "us.amazon.nova-lite-v1:0"
```

再度`terraform plan`を実行したところ、次の変更計画が表示された。

```text
Plan: 0 to add, 1 to change, 0 to destroy.
```

変更対象は再び`aws_lambda_function.chat`のみであった。

```text
"MODEL_ID" = "us.amazon.nova-micro-v1:0" -> "us.amazon.nova-lite-v1:0"
```

確認後、`terraform apply`を実行した。

```text
Apply complete! Resources: 0 added, 1 changed, 0 destroyed.
```

復元後にチャットアプリから再度質問を送り、CloudWatch Logsで以下の記録を確認した。

```text
2026-12-02T11:42:27.215000+00:00 Using model: us.amazon.nova-lite-v1:0
```

この結果から、Terraformの設定変更と再デプロイにより、元のモデルへ正常に戻せたことを確認した。

今回の実装課題では、変更前にplanを確認し、変更の影響範囲を把握したうえで適用する重要性を学んだ。

### 発展1 の記録

- 接続先と、使ったモデル：未実施
- API の仕様（認証・リクエストとレスポンスの形）：未実施
- API キーの渡し方：未実施
- 観測した失敗と、その原因・修正の根拠：未実施
- 動作の結果（Lambda のログなど）：未実施
- 元に戻した結果：未実施

### 発展2 の記録

- 2-1 判断の基準（Green を出す前に決めたもの）：未実施
- 2-1 Green の変更：未実施
- 2-1 各段階の plan の最後の行：未実施
- 2-1 カナリアの結果：未実施
- 2-1 切り替えたか、切り戻したか、その理由：未実施
- 2-1 切り戻しにかかった時間：未実施
- 2-1 Terraformを通さずに切り戻したときのplanと、どちらにそろえたか：未実施
- 2-2 使ったAIと、指示：未実施
- 2-2 ① デプロイの報告と、自分の判断：未実施
- 2-2 ② カナリアの状況の報告と、自分の判断：未実施
- 2-2 ③ 切り替えの報告と、自分の判断：未実施
- 2-2 AIの誤り・ルールに反した動き、自分で行った2-1との違い：未実施

## 片付け

- 片付けの状況：後で行う（予定の時期：実装課題以降の学習・提出を終了した後）
- `terraform destroy` の最後の行：未実施
- state用のバケットの削除：未実施

※ 現在、AWSリソースは稼働中であり、利用料金が発生する可能性がある。今後AWSを使用しないと決めた段階で、公式教材の手順に従い、Terraformリソースとstate用S3バケットを削除する。
