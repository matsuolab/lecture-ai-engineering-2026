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

### 実装

**変更したところと理由：**

`simplechat/terraform/terraform.tfvars`の`model_id`を、Amazon Nova LiteからNova Microへ変更した。

```hcl
# 変更前
model_id = "us.amazon.nova-lite-v1:0"

# 変更後
model_id = "us.amazon.nova-micro-v1:0"
```

アプリケーションコードやAWSの構成を変更せず、モデル設定だけを変更して再デプロイできることを確認するためである。

**planの差分（最後の行と、変わるリソース）：**

```text
# aws_lambda_function.chat will be updated in-place

MODEL_ID = "us.amazon.nova-lite-v1:0"
        -> "us.amazon.nova-micro-v1:0"

Plan: 0 to add, 1 to change, 0 to destroy.
```

`terraform apply day7-micro.tfplan`を実行した結果、Lambda関数のみが更新された。

```text
Apply complete! Resources: 0 added, 1 changed, 0 destroyed.
```

**変更の前後の結果（同じ質問での違い）：**

比較には次の質問を使用した。

> Explain the difference between machine learning and deep learning in three sentences.

| 項目 | Nova Lite（変更前） | Nova Micro（変更後） |
|---|---|---|
| 応答 | 正常 | 正常 |
| 文数 | 3文 | 3文 |
| 主な説明 | 機械学習と深層学習の包含関係、画像・音声認識への応用 | 特徴量設計と自動的な特徴抽出の違い |
| CloudWatch Logs | `Using model: us.amazon.nova-lite-v1:0` | `Using model: us.amazon.nova-micro-v1:0` |

どちらも質問に沿った回答を生成したが、説明の焦点に違いが見られた。ただし、各モデル1回の比較であるため、性能の優劣は判断できない。

**戻し方と、戻した結果：**

`terraform.tfvars`の`model_id`を`us.amazon.nova-lite-v1:0`へ戻し、`terraform plan`で変更対象がLambda関数のみであることを確認した。

```text
# aws_lambda_function.chat will be updated in-place

MODEL_ID = "us.amazon.nova-micro-v1:0"
        -> "us.amazon.nova-lite-v1:0"

Plan: 0 to add, 1 to change, 0 to destroy.
```

復元後に同じ質問を送信したところ、正常な回答が得られた。

CloudWatch Logsでも次の順に実行されたことを確認した。

```text
Using model: us.amazon.nova-lite-v1:0
Using model: us.amazon.nova-micro-v1:0
Using model: us.amazon.nova-lite-v1:0
```

以上より、TerraformによってLambdaのモデル設定を変更し、既存の構成を維持したまま再デプロイと復元が可能であることを確認した。

### 発展1

**目的**

AWS LambdaからAmazon Bedrock以外のLLM APIを利用できることを確認するため、Google Gemini APIへの接続を実装した。

**実装内容**

- Gemini APIの`gemini-3.5-flash-lite`に直接接続し、HTTP 200と正常な回答を確認した。
- Gemini APIキーをAWS Secrets Managerに保存した。
- `gemini_client.py`を作成し、会話履歴の変換、API呼び出し、レスポンス解析を実装した。
- `index.py`に`LLM_PROVIDER`による接続先の切り替えを追加した。
- TerraformでLambdaの環境変数とSecrets Managerの読み取り権限を設定した。

**Terraformの変更結果**

```text
Plan: 1 to add, 1 to change, 0 to destroy.
Apply complete! Resources: 1 added, 1 changed, 0 destroyed.
```

**動作確認**

質問：

> Explain the difference between machine learning and deep learning in three sentences.

Gemini APIから3文の回答を取得し、ブラウザで正常に表示できた。

CloudWatch Logs：

```text
Using provider: Gemini
Using model: gemini-3.5-flash-lite
Gemini response received successfully
```

**復元と後片付け**

`LLM_PROVIDER`を`bedrock`へ戻して再デプロイした。

```text
Apply complete! Resources: 0 added, 1 changed, 0 destroyed.
Using model: us.amazon.nova-lite-v1:0
```

Gemini専用のIAM権限と環境変数を削除した。

```text
Apply complete! Resources: 0 added, 1 changed, 1 destroyed.
No changes. Your infrastructure matches the configuration.
```

Gemini対応のPythonコードは残し、AWS環境はBedrockを使用する状態に復元した。

**考察**

BedrockとGeminiでは認証方法やAPIのリクエスト・レスポンス形式が異なるため、接続先を変更するには単なるモデルIDの変更以上の対応が必要だった。

一方、Lambdaからフロントエンドへ返すJSON形式を統一することで、チャット画面を変更せずに異なるLLMを利用できた。

また、Secrets Managerを利用することで、APIキーをソースコードやTerraformの状態ファイルに直接保存せずに運用できた。

### 発展2-1：Blue/Greenデプロイと切り戻し

#### 実施内容

TerraformでLambdaの`publish = true`を設定し、Version 1（Blue）とVersion 2（Green）を作成した。Greenには環境変数`DEPLOY_COLOR = "green"`を追加した。

`live`エイリアスを作成してAPI Gatewayの接続先を変更し、公開URLを変更せずにLambdaの実行バージョンを切り替えられるようにした。

#### カナリア配信

`live`エイリアスをBlue 90%、Green 10%に設定した。AWS CLIで設定を確認したが、少数回のブラウザテストではVersion 1のみが観測された。

そのためVersion 2を直接呼び出し、`ExecutedVersion: 2`、HTTP 200、Lambda実行エラーなし、アプリ応答成功を確認した。

#### 全面切り替えと切り戻し

`live`をVersion 2へ100%切り替え、ブラウザのチャット応答とCloudWatch Logsの`Version: 2`を確認した。

その後、Version 1へ100%切り戻し、CloudWatch Logsで`Version: 1`の実行を確認した。

最終状態は`Version: 1`、`Routing: null`だった。

#### 考察

Lambdaのバージョンとエイリアスを利用することで、公開URLを変更せずに段階的な配信、全面切り替え、旧版への切り戻しを実現できた。10%のカナリア配信では少数のテストでGreenが観測されない場合があり、十分な検証回数とログ確認が重要だと分かった。

### 発展2-2 AI:Agent

#### 承認①：カナリア配信

- AIが既存のTerraformエイリアスを編集した。
- 初回のplanはAWS認証エラーで失敗した。
- 指定AWSプロファイルで認証を確認してplanを再実行し、追加0・変更1・削除0を確認した。
- 人間の承認後、Blue（Version 1）90%・Green（Version 2）10%を適用した。

#### 承認②：カナリア検証

- `live`経由で同じテスト入力を30回実行した。Version 1は26回、Version 2は4回だった。
- Lambda実行エラーは0回で、アプリ応答は30回すべて成功した。
- CloudWatch Logsの実行件数もVersionごとの結果と一致した。
- 人間が検証結果を確認し、次段階への進行を承認した。

#### 承認③：Greenへの100%切り替え

- AIが既存エイリアスをVersion 2へ切り替えるTerraform計画を作成した。追加0・変更1・削除0だった。
- 人間の承認後、保存済みplanを適用し、`live`がVersion 2を100%参照することを確認した。
- 切り替え後のテストは3回ともVersion 2で実行され、Lambda実行エラーは0件だった。
- アプリ応答は2回で成功を直接確認した。残る1回はHTTPステータスを直接確認できなかったが、CloudWatch Logsには正常な処理とモデル応答が記録されていた。

#### 考察

AIエージェントには既存Terraformの編集、plan作成、検証作業を任せられた。一方、配信割合の変更や100%切り替えは人間がplanと検証結果を確認してから承認した。認証エラー時も認証情報を作成・変更せず、指定プロファイルで認証を確認して再実行した。AIの報告だけで判断せず、planの差分、実際の配信バージョン、アプリ応答、CloudWatch Logsを確認し、段階ごとに承認を設けることが重要である。
