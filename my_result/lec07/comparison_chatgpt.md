# lec07: ChatGPTとのやり取り記録

このファイルは、第7回の演習・宿題について ChatGPT とやり取りした内容をまとめたものです。

## 1. `git switch -c lec07` のブランチがすでにある場合

### 質問

`git switch -c lec07` として既にあった場合、どのようにそこにアクセスできるか？
そのブランチの中を更新していくためのコマンドを知りたい。

### 回答

既存の `lec07` ブランチへ移動する場合は、`-c` を付けずに実行します。

```bash
git switch lec07
```

作業前に状態を確認する場合は次のコマンドを使います。

```bash
git status
```

ブランチ内でファイルを更新した後は、通常次の流れです。

```bash
git add .
git commit -m "lec07 の作業を更新"
git push
```

ローカルの `lec07` がリモートへまだ紐づいていない場合は、初回だけ次を実行します。

```bash
git push -u origin lec07
```

リモートの `origin` にだけブランチが存在する場合は、次でローカルブランチを作成して追跡できます。

```bash
git switch --track origin/lec07
```

ブランチ一覧を確認するには次を実行します。

```bash
git branch -a
```

`git switch -c lec07` は「新しい `lec07` ブランチを作成する」コマンドです。同名のブランチがすでに存在すると失敗します。既存ブランチへ移動する場合は `git switch lec07` を使います。

## 2. `terraform.tfvars` の場所

### 質問

`terraform.tfvars` を開きたいがどこにあるの？

### 回答

`terraform.tfvars` は次の場所にあります。

```text
simplechat/terraform/terraform.tfvars
```

VS Codeで開くには、ターミナルで次を実行します。

```bash
cd /workspaces/lecture-ai-engineering-2026/simplechat/terraform
code terraform.tfvars
```

## 3. `allowed_account_ids` の自分の AWS アカウント ID

### 質問

`allowed_account_ids = ["123456789012"]` となっているが、自分のIDはどこを見ればわかる？

### 回答

AWS コンソールでは、右上のアカウント名をクリックし、`アカウント` または `Account` の情報から `AWS アカウント ID` を確認できます。IAM ダッシュボードにもアカウント ID が表示されます。

AWS CLIを使う場合は、認証情報を設定した後に次を実行します。

```bash
aws sts get-caller-identity --query Account --output text
```

このとき実行した結果は次でした。

```text
aws: [ERROR]: An error occurred (NoCredentials): Unable to locate credentials. Y
ou can configure credentials by running "aws login".
```

AWS CLIの認証情報がまだ設定されていないため、先に次を実行する必要がありました。

```bash
aws login
```

この演習では、AWS IAM Identity Center のプロファイルを使うため、次の手順が実際には重要です。

```bash
aws configure sso --use-device-code
aws sso login --use-device-code --profile lecture-practical-ai-engineering
export AWS_PROFILE=lecture-practical-ai-engineering
aws sts get-caller-identity
```

取得した12桁のIDを `terraform.tfvars` に設定します。

```terraform
allowed_account_ids = ["取得した12桁のアカウントID"]
```

## 4. `cloudfront_url` をブラウザで開く

### 質問

`cloudfront_url` をブラウザで開きますとは？

### 回答

`cloudfront_url` は Terraform が作成した CloudFront の Web サイト URLです。

まず、次のコマンドでURLを確認します。

```bash
terraform output -raw cloudfront_url
```

表示されたURLをブラウザのアドレス欄に貼り付けて開く、という意味です。

この環境では、次のコマンドでブラウザを直接開くこともできます。

```bash
"$BROWSER" "$(terraform output -raw cloudfront_url)"
```

このURLを開くと、SimpleChatのフロントエンド画面が表示されます。

## 5. `aws logs tail` が取得しているもの

### 質問

```bash
aws logs tail "/aws/lambda/$(terraform output -raw chat_lambda_function_name)" --since 10m \
  --filter-pattern '?"Using model" ?"Bedrock response" ?REPORT'
```

このコマンドを実行した結果、チャットボットで出力された情報が返ってきた。仕組みとしては、AWSに溜められたアクセスして、データを取得しているのか？

### 回答

このコマンドは、AWSの **CloudWatch Logs** に保存された Lambda のログを取得しています。

処理の流れは次のようになります。

```text
ブラウザ
  → API Gateway
  → Lambda
  → Amazon Bedrock
  → Lambdaがログを出力
  → CloudWatch Logsに保存
  → aws logs tailで取得
```

Lambdaコードでは、`print()` を使ってログを出力しています。

```python
print("Using model:", MODEL_ID)
print("Bedrock response:", json.dumps(response_body, ...))
```

Lambdaの標準出力は自動的に CloudWatch Logs へ送られます。したがって、`aws logs tail` はチャットボットに直接アクセスしているのではなく、過去にLambdaが出力したログを読み取っています。

コマンドの各部分は次の意味です。

```bash
terraform output -raw chat_lambda_function_name
```

Terraformの出力から Lambda 関数名を取得します。

```text
/aws/lambda/<関数名>
```

その Lambda 関数の CloudWatch Logs グループを指定しています。

```bash
--since 10m
```

過去10分間のログだけを対象にします。

```bash
--filter-pattern '?"Using model" ?"Bedrock response" ?REPORT'
```

次のいずれかを含むログだけを表示します。

- `Using model`: 使用したモデル名
- `Bedrock response`: Bedrockから返されたレスポンスJSON
- `REPORT`: Lambda実行時間やメモリ使用量などの実行結果

`Bedrock response` が表示された場合、それはチャットボットの実行時に Bedrock へ送られた応答が、Lambda の `print()` によってログとして保存されたものです。`aws logs tail` はその保存済みログを CloudWatch Logs から取得しているだけです。

## 6. `answer.md` に記録したログ

### 確認した内容

`answer.md` に記録したログには、次の情報が含まれていました。

- 使用したモデル: `us.amazon.nova-lite-v1:0`
- Bedrock の応答本文
- `stopReason`: `end_turn`
- 入力・出力・合計トークン数
- Lambda の実行時間
- メモリ使用量
- コールドスタートの初期化時間

ログの例は次のようでした。

```text
2026-12-13T07:42:09.986000+00:00 ... Using model: us.amazon.nova-lite-v1:0
2026-12-13T07:42:11.528000+00:00 ... Bedrock response: {...}
2026-12-13T07:42:11.547000+00:00 ... REPORT RequestId: ... Duration: 3325.87 ms Billed Duration: 3675 ms Memory Size: 128 MB Max Memory Used: 90 MB Init Duration: 348.24 ms
```

気づきとして、別途チャットボットから返された回答が AWS の CloudWatch Logs に保存され、その情報をコマンド実行によってターミナルに取得できました。

## 7. `curl` の 401 とブラウザのアクセスの違い

### 質問

```bash
curl -i -X POST "$(terraform output -raw chat_api_endpoint)"
```

の実行では HTTP/2 401 になったが、その違いは何か？ コードベースで説明してほしい。

### 回答

違いは、ブラウザ側のリクエストには **Cognito の認証トークン** が付いているのに、`curl` のリクエストには付いていないことです。

ブラウザ側では、ログイン後に取得した ID トークンを `Authorization` ヘッダーとして送っています。

`simplechat/frontend/src/App.jsx` の処理は次のようになっています。

```jsx
const { tokens } = await fetchAuthSession();
const idToken = tokens?.idToken?.toString();

const response = await axios.post(config.apiEndpoint, {
  message: userMessage,
  conversationHistory: messages
}, {
  headers: {
    'Authorization': idToken,
    'Content-Type': 'application/json'
  }
});
```

一方、API Gateway は Cognito 認証を使うよう設定されています。

`simplechat/terraform/api_gateway.tf` の設定は次のようになっています。

```terraform
resource "aws_api_gateway_authorizer" "cognito" {
  identity_source = "method.request.header.Authorization"
}

resource "aws_api_gateway_method" "chat_post" {
  authorization = "COGNITO_USER_POOLS"
  authorizer_id = aws_api_gateway_authorizer.cognito.id
}
```

つまり、API Gateway は `Authorization` ヘッダーを見ています。

`curl` コマンドにはこのヘッダーがないため、API Gateway はトークンを確認できず、`HTTP/2 401` を返します。この時点では Lambda は呼ばれません。したがって、`parse_request()` や Bedrock の処理は実行されません。

`HTTP/2` は通信プロトコルの種類で、`401` は認証エラーです。HTTP/2で通信できていることを示しており、問題は認証情報の不足です。

なお、提示された `curl` コマンドにはリクエストボディもありません。認証ヘッダーを付けたとしても、Lambda に到達後は `message` がないため、`400` などになる可能性があります。演習のコマンドは、認証なしで `401` を確認する目的なので、この動作が意図されています。

## 8. Cognito の認証トークンはコマンドのどの部分か

### 質問

Cognito の認証トークンはコマンドで言うとどの部分か？

### 回答

コマンドでは、`Authorization` ヘッダーの部分が Cognito の認証トークンです。

```bash
curl -i -X POST "$(terraform output -raw chat_api_endpoint)" \
  -H "Authorization: $ID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"message":"hello","conversationHistory":[]}'
```

ここで `$ID_TOKEN` は、ブラウザのログイン後に Cognito が発行した **ID トークン**です。

コード上では、次の部分に相当します。

```jsx
const { tokens } = await fetchAuthSession();
const idToken = tokens?.idToken?.toString();
```

その後、次のヘッダーとして送られています。

```jsx
'Authorization': idToken
```

つまり、`curl` コマンドでの Cognito 認証トークンは次の部分です。

```bash
-H "Authorization: <CognitoのIDトークン>"
```

`aws sts get-caller-identity` の認証情報や `AWS_PROFILE` は、Cognito のログイントークンとは別物です。ブラウザでログインしたあとに取得した ID トークンを使う必要があります。

## 9. `aws logs tail` は Cognito トークンなしでアクセスできているか

### 質問

でも、次のコマンドではそのトークンは無いが、アクセスはできていないか？ コードベースで説明してほしい。

```bash
aws logs tail "/aws/lambda/$(terraform output -raw chat_lambda_function_name)" --since 10m \
  --filter-pattern '?"Using model" ?"Bedrock response" ?REPORT'
```

### 回答

そのコマンドは **Cognito の認証トークンを使わずに、AWS の IAM 認証で CloudWatch Logs にアクセスしています。**

処理は次のようになります。

```text
AWS CLI
  → AWS IAM 認証
  → CloudWatch Logs API
  → 保存済みの Lambda ログを取得
```

コマンドの中の

```bash
$(terraform output -raw chat_lambda_function_name)
```

は、Terraform の state から Lambda 関数名を取得します。例えば `simplechat-chat` が返ると、次のロググループを指定しています。

```text
/aws/lambda/simplechat-chat
```

このロググループは `simplechat/terraform/lambda.tf` で Terraform により作成されています。

```terraform
resource "aws_cloudwatch_log_group" "chat_lambda" {
  name              = "/aws/lambda/${local.chat_function_name}"
  retention_in_days = var.log_retention_days
}
```

Lambda は `print()` の内容を CloudWatch Logs に書き込んでいます。

```python
print("Using model:", MODEL_ID)
```

`Bedrock response` も同様です。

```python
print("Bedrock response:", json.dumps(response_body, ...))
```

したがって、`aws logs tail` は次のことをしています。

- Cognito にログインしているわけではない
- チャット API を呼んでいるわけではない
- `Authorization` ヘッダーを送っているわけでもない
- AWS CLI の IAM 認証で CloudWatch Logs に接続する
- 過去に Lambda が出力したログを取得する

`aws logs tail` が使う認証は、通常は次のような AWS CLI の SSO 認証です。

```bash
export AWS_PROFILE=lecture-practical-ai-engineering
```

これは、ブラウザの Cognito の ID トークンとは別の認証です。

- Cognito の ID トークン: `POST /chat` のアクセスを許可するためのもの
- AWS CLI の IAM/SSO 認証: CloudWatch Logs API にアクセスするためのもの

## 10. 全体の整理

### 認証の種類

| 操作 | 認証の種類 | 対象 |
|---|---|---|
| ブラウザからチャット API を呼ぶ | Cognito の ID トークン | API Gateway の `POST /chat` |
| `curl` を認証なしで呼ぶ | 認証なし | API Gateway が `401` を返す |
| `aws logs tail` を実行する | AWS CLI の IAM/SSO 認証 | CloudWatch Logs API |
| Lambda が Bedrock を呼ぶ | Lambda の実行ロールによる IAM 認証 | Amazon Bedrock |

### リクエストとログの流れ

```text
ブラウザ
  → Cognito にログイン
  → ID トークンを取得
  → Authorization ヘッダーに ID トークンを付ける
  → API Gateway
  → Cognito トークンを検証
  → Lambda を呼ぶ
  → Lambda が Bedrock を呼ぶ
  → Lambda が応答を返す
  → Lambda の print() が CloudWatch Logs に保存される

AWS CLI
  → AWS IAM/SSO 認証
  → CloudWatch Logs API
  → 保存済みの Lambda ログを取得
```

したがって、`aws logs tail` はチャット API へのアクセスをしているのではなく、AWS のログサービスに保存された過去の記録を取得しています。
