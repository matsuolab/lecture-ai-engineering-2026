# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 1 to add, 0 to change, 1 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text

```

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-f2c53b74145089a65663012aeb"
- STEP 4 の `cloudfront_distribution_id`："ENG82KWK9ETDH"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text

```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
動作：
Duration: 5256.47 ms     Billed Duration: 5594 ms        Memory Size: 128 MB     Max Memory Used: 92 MB  Init Duration: 337.18 ms
公開範囲：
URL自体は知っている人が全員使える。しかし他の機能はログインした人が使える。ログインしないと機能が基本的に使えない。
構成：
| 役割 | AWSのサービス | Terraformリソース |
| --- | --- | --- |
| 画面の配信（CDN） | Amazon CloudFront | `aws_cloudfront_distribution.website` |
| 画面ファイルの保存 | Amazon S3 | `aws_s3_bucket.website` |
| 利用者の認証 | Amazon Cognito | `aws_cognito_user_pool.chatbot` |
| APIの入口 | Amazon API Gateway | `aws_api_gateway_rest_api.chatbot` |
| アプリの処理 | AWS Lambda | `aws_lambda_function.chat` |
| 回答の生成 | Amazon Bedrock | `aws_iam_role_policy.chat_lambda_bedrock`（呼び出し権限） |
| ログ | Amazon CloudWatch Logs | `aws_cloudwatch_log_group.chat_lambda` |
月額試算：
前提
- 利用者数：200人
- 1人あたりの1日の質問数：10回
- 月間利用日数：20日
- 使用モデル：Amazon Nova Lite
- リージョン：東京（ap-northeast-1）
- 1回あたりの入力トークン数：1,000（仮定）
- 1回あたりの出力トークン数：500（仮定）
- 入力単価：0.072 USD / 100万トークン
- 出力単価：0.288 USD / 100万トークン
- 為替レート：1 USD = 150円（仮定）

計算
月間質問数
= 200 × 10 × 20
= 40,000回

入力トークンの月額
= 40,000 × 1,000 × 0.072 / 1,000,000
= 2.88 USD

出力トークンの月額
= 40,000 × 500 × 0.288 / 1,000,000
= 5.76 USD

推論の月額
= 2.88 + 5.76
= 8.64 USD
= 約1,296円

結果
上記の利用条件を仮定した場合、Amazon Bedrock
による推論の月額は約1,296円となる。

- AI ツールを使った箇所と、自分で確かめた範囲：
- 気づき・疑問：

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
