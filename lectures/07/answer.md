# 第7回 解答

### 共通演習：AWSへのチャットアプリのデプロイ

**1. Terraformによるデプロイ**

AWS CLIのSSO認証を行い、StudentロールでAmazon BedrockのNova Liteモデルを呼び出せることを確認した。

Terraformの初期化・構成検証を実施し、以下の計画を確認した。

```text
Plan: 36 to add, 0 to change, 0 to destroy.
```

計画に基づいてデプロイを実行した結果、36個のAWSリソースが正常に作成された。

```text
Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
```

CloudFront Distribution ID: `E1K274AQT03MVB`

**2. チャットアプリの動作確認**

CloudFront経由でWebアプリにアクセスし、Amazon Cognitoによるユーザー認証に成功した。

チャット画面からメッセージを送信し、Amazon BedrockのNova Liteモデルから正常な回答が返ることを確認した。

**3. API認証の確認**

認証トークンを付けずにAPI GatewayのチャットAPIへPOSTリクエストを送信した結果、次の応答が返された。

```text
HTTP/2 401
{"message":"Unauthorized"}
```

未認証ユーザーによるAPI呼び出しが拒否されることを確認した。

**4. CloudWatch Logsの確認**

CloudWatch Logsで、以下の実行情報を取得した。

| 項目 | 実測結果 |
|---|---|
| 使用モデル | us.amazon.nova-lite-v1:0 |
| 入力トークン | 2 |
| 出力トークン | 94 |
| 合計トークン | 96 |
| Lambda実行時間 | 3,096.52 ms |
| 課金対象時間 | 3,479 ms |
| 設定メモリ | 128 MB |
| 最大メモリ使用量 | 90 MB |

これにより、CloudFront、Cognito、API Gateway、Lambda、Amazon Bedrockを連携させたチャットアプリが正常に動作することを確認した。

## 宿題

### 基礎

**1. 動作確認**

CloudFront経由で公開したチャットアプリにアクセスし、Cognito認証後にAmazon BedrockのNova Liteモデルから回答を得られることを確認した。

実際に「What is Amazon Bedrock? Explain in two sentences.」と質問し、正常な回答を取得できた。CloudWatch Logsでもモデルの呼び出しとLambdaの正常終了を確認した。

**2. 公開範囲と認証**

シークレットウィンドウではログイン画面が表示され、認証前にはチャットを利用できなかった。一方、認証済みのブラウザでは質問を送信できた。

Terraformの状態から以下を確認した。

- API Gateway：`COGNITO_USER_POOLS`による認証
- S3：一般公開防止の4項目がすべて`true`
- Cognito：`allow_admin_create_user_only = true`
- 未認証API呼び出し：`HTTP 401 Unauthorized`

これにより、画面の配信は公開しつつ、チャットAPIの利用を認証済みユーザーに制限する構成になっていることを確認した。

**3. AWSの構成**

CloudFrontがWeb画面を配信し、S3が画面ファイルを保存する。Cognitoが利用者を認証し、API Gatewayが認証情報を検証する。Lambdaがリクエストを処理し、BedrockのNova Liteが回答を生成する。CloudWatch Logsには処理状況を記録する。

これらのリソースはTerraformで管理している。

**4. 月額費用の試算**

以下の利用条件を仮定した。

| 項目 | 仮定 |
|---|---:|
| 利用者 | 100人 |
| 質問回数 | 1人1日10回 |
| 利用日数 | 20日／月 |
| 月間質問回数 | 20,000回 |
| 入力トークン | 500／回 |
| 出力トークン | 200／回 |

Amazon Nova Liteの月間入力は1,000万トークン、出力は400万トークンとなる。

入力費用：10 × $0.06 = $0.60

出力費用：4 × $0.24 = $0.96

したがって、Bedrockの月額推論費用は**$1.56**となる。

その他のAWSサービスについても、次の追加条件を仮定して試算した。

- Lambda：1回あたり3.479秒、128 MB、月20,000回
- API Gateway：月20,000回のREST APIリクエスト
- CloudFront：月2 GBの配信、8,000回のHTTPSリクエスト、米国向け料金
- S3：保存容量0.01 GB、GET 1,000回、PUT 10回
- CloudWatch Logs：1回あたり2 KB、月0.04 GBのログ取り込み、同量を1か月保存する保守的な仮定
- Cognito：月間アクティブユーザー100人、無料枠内

| サービス | 月額概算 |
|---|---:|
| Amazon Bedrock | $1.560 |
| AWS Lambda | $0.152 |
| API Gateway | $0.070 |
| CloudFront | $0.178 |
| S3 | $0.001未満 |
| CloudWatch Logs | $0.021 |
| Cognito | $0.000 |
| **合計** | **約$1.98** |

AWSの公開料金を基に、原則としてLambda、API Gateway、CloudFrontなどの無料枠を差し引かずに計算した。ただし、Cognitoについては100人が無料枠内のため0ドルとした。

実際の請求額は、無料枠の適用状況、配信地域、実際のトークン数、通信量、ログ量によって変動する。

参考料金：

- https://aws.amazon.com/bedrock/pricing/
- https://aws.amazon.com/lambda/pricing/
- https://aws.amazon.com/api-gateway/pricing/
- https://aws.amazon.com/cloudfront/pricing/
- https://aws.amazon.com/s3/pricing/
- https://aws.amazon.com/cloudwatch/pricing/
- https://aws.amazon.com/cognito/pricing/

**5. AIツールの利用と確認範囲**

AIツールを使用してAWS CLIとTerraformの検証コマンド、ログの読み方、月額費用の計算方法を整理した。

一方、AWSへのデプロイ、Cognito認証、未認証APIのHTTP 401、チャット応答、Terraformの公開設定、CloudWatch Logsは自分で実行して確認した。月額費用は公式料金と仮定に基づく試算であり、実際の請求額ではない。

**6. 気づき・疑問**

アプリを公開することと、APIを誰でも利用できるようにすることは別であると理解した。また、生成AIの推論費用だけでなく、API処理、配信、ログ保存などの費用も考慮する必要があると分かった。

利用者数だけでなく、質問履歴による入力トークン増加や、利用頻度の急増にも注意が必要である。