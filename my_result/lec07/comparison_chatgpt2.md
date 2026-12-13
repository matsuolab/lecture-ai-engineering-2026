# lec07: Copilotとのやり取り記録（2）

このファイルは、第7回の演習・宿題について Copilot とやり取りした内容をまとめたものです。

## 1. STEP 5までの結果を answer.md の「書く内容」に対応づける

### 質問

`lectures/07/problem.md` を実行して、添付画像の「書く内容」に示されたものがどこに書いてあり、どのような結果であったかをまとめてほしい。

### 回答

`lectures/07/answer.md` の「演習」欄には、STEP 3〜5の実績が記録されています。

- STEP 3のplan:
  - Lambdaの作成ブロックが記録されている
  - `runtime` は `python3.14`
  - `MODEL_ID` は `us.amazon.nova-lite-v1:0`
  - `SHARED_BEDROCK_ROLE_ARN` は共有Bedrockロール
  - `timeout` は30秒
- STEP 4のapply:
  - `website_bucket_name` が記録されている
  - `Apply complete! Resources: 36 added, 0 changed, 0 destroyed.`
  - `cloudfront_distribution_id` が記録されている
- STEP 5:
  - ログイン前のAPIは `HTTP/2 401`
  - Lambdaログでは `Using model: us.amazon.nova-lite-v1:0`
  - 入力17トークン、出力210トークン、合計227トークン
  - 実行時間は3325.87ms、課金時間3675ms、最大メモリ90MB

宿題の「基礎の記録」欄は未記入です。画像の4項目について、現在の状態は次のとおりです。

| 項目 | 現在の状態 |
|---|---|
| 動作 | STEP 5のログの内容を演習欄から拾える |
| 公開範囲 | ログイン前のAPIが401であることのみ記録済み。誰が使えるかの整理は未記入 |
| 構成 | 未記入。`terraform state list` の結果と表を対応づける必要がある |
| 月額試算 | 未記入。質問数、入力・出力トークン、単価、計算式が必要 |

## 2. `terraform state list` がエラーになった

### 質問

`terraform state list` を実行してエラーになった。`problem.md` のどこを実行するとエラーにならないか？

### 回答

`terraform state list` は `simplechat/terraform` ディレクトリで実行します。S3バックエンドが初期化されていない場合は、STEP 3の初期化コマンドを先に実行します。

```bash
cd /workspaces/lecture-ai-engineering-2026/simplechat/terraform
terraform init -backend-config=backend.hcl
terraform state list
```

`backend.hcl` がない場合は、リポジトリ直下でSTEP 2のスクリプトを実行します。

```bash
cd /workspaces/lecture-ai-engineering-2026
./simplechat/scripts/setup-state-bucket.sh

cd simplechat/terraform
terraform init -backend-config=backend.hcl
terraform state list
```

`Unable to locate credentials` が出る場合は、AWSプロファイルを設定します。

```bash
export AWS_PROFILE=lecture-practical-ai-engineering
```

## 3. STEP 2の画面ビルドでディレクトリエラーになった

### 質問

次のように進めたが、どこがいけないか？

```bash
cd simplechat/frontend
npm ci
npm run build
cd ../terraform
```

現在は `simplechat/terraform` にいるため、`cd simplechat/frontend` が失敗し、続けて `npm ci` は `terraform` ディレクトリで実行されていた。

### 回答

現在のディレクトリが `simplechat/terraform` の場合は、次のようにやり直します。

```bash
cd /workspaces/lecture-ai-engineering-2026/simplechat/frontend
npm ci
npm run build
cd ../terraform
```

`problem.md` の「Codespace を作り直したとき」にあるコマンドは、リポジトリ直下から実行する前提です。現在のディレクトリから実行する場合は、相対パスではなく絶対パスを使うか、`cd ../frontend` を使います。

## 4. `terraform show` と `terraform apply` が失敗した

### 質問

次のように進めたが、どこがいけないか？

```bash
terraform show -no-color day7.tfplan | sed -E '...'
terraform apply day7.tfplan
terraform output
```

`terraform show` は `Planning failed. Terraform encountered an error while generating this plan.` と表示し、`terraform apply` は `Cannot apply incomplete plan` と表示した。

### 回答

`day7.tfplan` が「計画生成失敗」の不完全なプランになっています。`terraform show` は失敗したプランを修復できません。成功した `terraform plan` を作ってから、`show` と `apply` を実行します。

```bash
cd /workspaces/lecture-ai-engineering-2026/simplechat/terraform

terraform init -backend-config=backend.hcl
terraform fmt -check
terraform validate
terraform plan -out=day7.tfplan
```

`terraform plan` が成功し、次のような表示が出てから進みます。

```text
Plan: 36 to add, 0 to change, 0 to destroy.
```

その後にだけ、以下を実行します。

```bash
terraform show -no-color day7.tfplan |
  sed -E 's/[0-9]{12}/<ACCOUNT_ID>/g; s/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/<EMAIL>/g'

terraform apply day7.tfplan
terraform output
```

`terraform output` は既存stateの出力を表示するため、applyが成功したことを意味しません。

## 5. `terraform plan` の根本エラー

### 質問

`terraform plan -out=day7.tfplan` を再実行したが、次のエラーになった。

```text
Error: Invalid value for variable

on terraform.tfvars line 15:
15: allowed_emails = ["you@example.com"]

allowed_emails が例のまま（@example.com）です。
自分のメールアドレスに書き換えてください。
```

### 回答

エラー箇所は `terraform.tfvars` の15行目です。

```hcl
allowed_emails = ["you@example.com"]
```

例のままなので、Terraformの検証で拒否されています。`problem.md` のSTEP 3手順2に従い、自分のメールアドレスへ書き換えます。

```hcl
allowed_emails = ["自分のメールアドレス"]
```

修正後に再実行します。

```bash
terraform plan -out=day7.tfplan
```

このエラーは設定値の問題であり、AWS認証、backend、provider、Terraform構文には問題ありません。

## 6. `terraform state list` のコマンド

### 質問

`terraform state list` で一覧を常時したい。コマンドを教えてほしい。

### 回答

`simplechat/terraform` に移動して実行します。

```bash
cd /workspaces/lecture-ai-engineering-2026/simplechat/terraform
terraform state list
```

リポジトリ直下にいる場合は、次でも実行できます。

```bash
terraform -chdir=simplechat/terraform state list
```

バックエンド初期化がまだの場合は、先に実行します。

```bash
terraform -chdir=simplechat/terraform init -backend-config=backend.hcl
terraform -chdir=simplechat/terraform state list
```

## 7. `terraform state list` の構成対応

### 質問

取得した `terraform state list` の一覧を、「演習で作るアプリ」の表の役割に対応づけてほしい。

### 回答

`terraform state list` のリソースを、役割ごとに対応づけると次のようになります。

| 役割 | 対応するリソース |
|---|---|
| 画面の配信（CDN） | `aws_cloudfront_distribution.website` |
| 画面ファイルの保存 | `aws_s3_bucket.website` |
| 利用者の認証 | `aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed[0]` |
| APIの入口 | `aws_api_gateway_rest_api.chatbot`、`aws_api_gateway_resource.chat`、`aws_api_gateway_method.chat_post`、`aws_api_gateway_integration.chat_post`、`aws_api_gateway_authorizer.cognito`、`aws_api_gateway_deployment.chatbot`、`aws_api_gateway_stage.prod` |
| アプリの処理 | `aws_lambda_function.chat` |
| 回答の生成 | `aws_lambda_function.chat`、`aws_iam_role_policy.chat_lambda_bedrock` |
| ログ | `aws_cloudwatch_log_group.chat_lambda` |

補助リソースは次のとおりです。

- 画面配信・保存:
  - `aws_cloudfront_origin_access_control.website`
  - `aws_s3_bucket_cors_configuration.website`
  - `aws_s3_bucket_public_access_block.website`
  - `aws_s3_bucket_policy.website`
  - `aws_s3_object.index_html`
  - `aws_s3_object.config_js`
  - `aws_s3_object.frontend[...]`
- API Gateway:
  - `aws_api_gateway_method.options[...]`
  - `aws_api_gateway_integration.options[...]`
  - `aws_api_gateway_integration_response.options[...]`
  - `aws_api_gateway_method_response.options[...]`
  - `aws_api_gateway_gateway_response.cors[...]`
- Lambda:
  - `aws_iam_role.chat_lambda`
  - `aws_iam_role_policy.chat_lambda_bedrock`
  - `aws_iam_role_policy_attachment.chat_lambda_basic`
  - `aws_lambda_permission.api_gateway`
  - `data.archive_file.chat_lambda`
  - `data.aws_iam_policy_document.*`

Amazon Bedrockのモデル自体は `terraform state list` にリソースとして表示されません。LambdaがBedrockを呼び出し、IAMポリシーで権限を与えています。

stateを保存するS3バケットは、このTerraform設定の管理対象ではありません。`setup-state-bucket.sh` が別途作成するため、`terraform state list` に出ません。

## 8. 月額試算

### 質問

利用人数1000人、1日3回、20日で質問数60000とした場合、`answer.md` のusageログを使い、Amazon Bedrock料金ページの入力・出力単価を当てはめて、推論の月額を計算してほしい。

### 回答

利用条件は次のとおりです。

- 利用人数: 1,000人
- 1日あたり: 3回
- 利用日数: 20日
- 質問数: 1,000 × 3 × 20 = 60,000回
- `answer.md` のログ:
  - 入力: 17トークン
  - 出力: 210トークン
- モデル: `us.amazon.nova-lite-v1:0`
- Amazon Nova Liteの単価:
  - 入力: $0.06 / 1Mトークン
  - 出力: $0.24 / 1Mトークン

計算は次のとおりです。

#### 入力トークン

```text
60,000 × 17 = 1,020,000入力トークン
1,020,000 ÷ 1,000,000 × $0.06 = $0.0612
```

#### 出力トークン

```text
60,000 × 210 = 12,600,000出力トークン
12,600,000 ÷ 1,000,000 × $0.24 = $3.024
```

#### 推論の月額

```text
$0.0612 + $3.024 = $3.0852
```

したがって、推論のみの月額は約 **$3.09/月**です。

`answer.md` の「月額試算」欄には、次のように記録できます。

```text
- 前提：利用者 1,000 人 × 1 日 3 回 × 20 日 = 60,000 回
- 1 回あたり：入力 17 トークン、出力 210 トークン
- モデル：us.amazon.nova-lite-v1:0
- Amazon Nova Lite の単価：
  - 入力 $0.06 / 1M トークン
  - 出力 $0.24 / 1M トークン
- 推論の月額：
  - 入力：60,000 × 17 ÷ 1,000,000 × $0.06 = $0.0612
  - 出力：60,000 × 210 ÷ 1,000,000 × $0.24 = $3.024
  - 合計：$3.0852 ≒ $3.09 / 月
```

これは無料利用枠を引く前の推論料金のみです。Lambda、API Gateway、CloudFront、S3、CloudWatch Logsの料金は含みません。会話を続ける場合は、過去の会話が入力トークンに含まれるため、実際の料金は増える可能性があります。
