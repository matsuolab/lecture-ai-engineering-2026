# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text

```

- STEP 4 の apply の最後の行：
- STEP 4 の `cloudfront_distribution_id`：
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text

```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：実装
- やったこと：Nova LiteからNova Microへモデルを変更し、Terraformで再デプロイ。同じ質問 hello を送信して応答を比較した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
- 動作：CloudWatch LogsでNova Liteの実行ログを確認。3回分の記録は、入力4・出力53トークン（合計57、実行時間3588.60ms）、入力63・出力30トークン（合計93、593.99ms）、
  入力98・出力35トークン（合計133、476.93ms）。いずれもモデルは us.amazon.nova-lite-v1:0。
- 公開範囲：CloudFrontで画面を公開し、Cognitoで認証する構成。allowed_emails に登録された利用者を対象とし、未認証の利用者はAPIを利用できない構成。新規利用者の登録は管理者側 
   で行う。
- 構成：CloudFront（画面配信）、S3（フロントエンドの格納）、Cognito（利用者認証）、API Gateway（API受付）、Lambda（アプリケーション処理）、Amazon Bedrock（生成AI推論）、CloudWatch Logs（実行ログ）、S3（Terraform stateの保存）。
- 月額試算：実測3回の平均値（入力55トークン、出力約39.3トークン）を月1,000回利用すると仮定。Nova Liteの推論料金を入力100万トークンあたり0.06 USD、出力100万トークンあたり0.24 USDとして計算すると、月約0.013 USD（約2円、1 USD＝150円換算）。AWSの他サービスの料金は含まない。

- AI ツールを使った箇所と、自分で確かめた範囲：ChatGPTを手順確認とTerraformの差分の読み取りに使用した。Terraformの適用結果と、CloudFront経由で送信した質問に対するモデルの応答は自分で確認した。
- 気づき・疑問：Terraformのplanで、モデル変更に伴いLambdaの環境変数だけが更新され、他のリソースには変更がないことを確認できた。Nova Microの応答はNova Liteより長かったが、hello だけではモデルの性能差までは判断できない。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：terraform.tfvars の model_id を us.amazon.nova-lite-v1:0 から us.amazon.nova-micro-v1:0 に変更した。Lambdaで使用する生成AIモデルを変更するため。
- plan の差分：Plan: 0 to add, 1 to change, 0 to destroy. aws_lambda_function.chat の MODEL_ID が us.amazon.nova-lite-v1:0 から us.amazon.nova-micro-v1:0 に変更。
- 変更の前後の結果（同じ質問での違い）：変更前（Nova Lite）：hello に対して、Hello! How can I assist you today? と回答した。
- 変更後（Nova Micro）：hello に対して、Hello! How can I assist you today? If you have any questions or need information on a particular topic, feel free to let  
       me know. Whether it's about science, technology, history, or anything else, I'm here to help. と回答した。
- 比較：どちらも自然な挨拶を返した。今回の確認では、Nova Microの回答の方が長かった。
- 戻し方と、戻した結果：terraform.tfvars の model_id を us.amazon.nova-micro-v1:0 から us.amazon.nova-lite-v1:0 に戻し、terraform plan と terraform apply を実行して
  元のモデルに復旧する。復旧結果：未実施。AWS SSOの認証エラーにより、元のモデルへの復旧は保留中。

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

- 片付けの状況：実施状況：未実施。CloudFront、S3、Cognito、API Gateway、Lambda等のAWSリソースは残っている
- `terraform destroy` の最後の行：未実施（terraform destroy は実行していない）
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：未実施（delete-state-bucket.sh は実行していない）。
