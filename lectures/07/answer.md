# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
AWS Lambdaの主な作成内容は以下のとおり。
# aws_lambda_function.chat will be created
+ resource "aws_lambda_function" "chat" {
    + filename      = "./.build/chat_lambda.zip"
    + function_name = "simplechat-chat"
    + handler       = "index.lambda_handler"
    + memory_size   = 128
    + package_type  = "Zip"
    + region        = "us-east-1"
    + runtime       = "python3.14"
    + timeout       = 30

    + environment {
        + variables = {
            + "MODEL_ID" = "us.amazon.nova-lite-v1:0"
            + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
        }
    }
}

```

- STEP 4 の apply の最後の行：
- STEP 4 の `cloudfront_distribution_id`：
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
TerraformによるAWSリソースの作成は正常に完了した。

Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
CloudFront distribution ID：

E1X4A59HXQ9P72


認証情報を付けずにチャットAPIへPOSTリクエストを送信した結果、以下の応答が返った。

HTTP/2 401
x-amzn-errortype: UnauthorizedException
認証されていない利用者からのAPIアクセスが拒否されることを確認した。


ログイン後、チャット画面から質問を送信したところ、Amazon Bedrockから正常に回答が返った。

質問：

クラウドとは何ですか。1文で説明してください。
回答：

クラウドとは、インターネットを通じてリモートサーバー上でデータやアプリケーションを管理・提供するサービスのことです。


CloudWatch Logsで、使用モデル、Amazon Bedrockの応答及びLambdaの実行状況を確認した。

Using model: us.amazon.nova-lite-v1:0
Bedrock response:
stopReason: end_turn
inputTokens: 14
outputTokens: 28
totalTokens: 42
cacheReadInputTokenCount: 0
cacheWriteInputTokenCount: 0
REPORT
Duration: 2757.88 ms
Billed Duration: 3152 ms
Memory Size: 128 MB
Max Memory Used: 90 MB
Init Duration: 393.60 ms

- 気づき・疑問：
Switching to the shared Bedrock roleというログは表示されなかったため、自分のAWSアカウントで利用可能なAmazon Nova Liteが直接使用されたと考えられる。

```



## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装 / 発展1 / 発展2
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
- AI ツールを使った箇所と、自分で確かめた範囲：
- 気づき・疑問：

基礎
1.動作
公開したチャット画面へCognitoの登録ユーザーでログインし、質問に対して正常に回答が返ることを確認した。

確認時刻：2026年12月3日 13時42分頃（UTC） 使用モデル：us.amazon.nova-lite-v1:0 入力トークン：14 出力トークン：28 合計トークン：42 Lambda実行時間：2757.88 ms 課金対象時間：3152 ms 設定メモリ：128 MB 最大使用メモリ：90 MB

認証情報を付けずにAPIを呼び出した場合はHTTP 401 （UnauthorizedException）が返り、未認証アクセスが拒否された。

2.公開範囲
画面のURLはインターネットからアクセスできるが、チャット機能を利用できるのは、Terraformのallowed_emailsに登録され、Amazon Cognitoで認証された利用者だけである。

利用者が画面から自由にサインアップする機能はなく、allowed_emailsに登録されていないメールアドレスではログインできない。

チャットAPIはインターネット上に公開されているが、Amazon API GatewayがAmazon Cognitoの認証トークンを確認する。認証トークンを付けずにAPIを呼び出すとHTTP 401となり、AWS Lambdaは実行されない。

公開URLは第三者へ共有せず、answer.mdにも記載しない。


3.構成
画面の配信：Amazon CloudFront
画面ファイルの保存：Amazon S3
利用者の認証：Amazon Cognito
APIの入口：Amazon API Gateway
アプリの処理：AWS Lambda（Python）
回答の生成：Amazon Bedrock（Amazon Nova Lite）
ログの保存・確認：Amazon CloudWatch Logs
Terraform stateの保存：Amazon S3
処理の流れは、利用者がCloudFrontから画面を取得し、 Cognitoで認証後、API Gatewayを経由してLambdaを呼び出し、 LambdaがAmazon Bedrockから回答を取得する構成である。


4.月額試算
前提：
利用者100人
1人当たり1日10回
月20日利用
月間質問数：100人 × 10回 × 20日 ＝ 20,000回
1回当たり入力14トークン、出力28トークン
Amazon Nova Liteの単価を、入力100万トークン当たり 0.06米ドル、出力100万トークン当たり0.24米ドルとした

計算：
入力：20,000回 × 14トークン ＝ 280,000トークン
出力：20,000回 × 28トークン ＝ 560,000トークン
入力料金：280,000 ÷ 1,000,000 × 0.06 ＝ 0.0168米ドル
出力料金：560,000 ÷ 1,000,000 × 0.24 ＝ 0.1344米ドル
推論料金合計：約0.1512米ドル／月
これはAmazon Bedrockの推論料金だけの試算であり、 AWS Lambda、Amazon API Gateway、Amazon CloudFront、Amazon S3、 Amazon Cognito、Amazon CloudWatch Logs等の料金は含んでいない。

また、実際の会話では過去の会話履歴も入力に含まれるため、 入力トークン数と料金がこの試算より増える可能性がある。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->
1.変更内容
terraform.tfvarsのmodel_idを変更し、チャットで使用するAmazon BedrockのモデルをAmazon Nova LiteからAmazon Nova Microへ変更した。

変更前：us.amazon.nova-lite-v1:0
変更後：us.amazon.nova-micro-v1:0
モデルの変更による回答内容、使用トークン数及び応答時間の違いを確認するため、この変更を実施した。

2.Terraform planの確認
最初に保存済みの古いplanを適用しようとしたところ、Terraformのstateがplan作成後に更新されていたため、次のエラーとなった。

Error: Saved plan is stale

The given plan file can no longer be applied because the state was changed
by another operation after the plan was created.
このため、古いday7.tfplanを削除し、現在のTerraform stateにデプロイ済みのリソースが登録されていることを確認した上で、planを作成し直した。

作成し直したplanでは、AWS Lambdaの環境変数MODEL_IDだけがインプレース更新され、リソースの追加、削除及び置換がないことを確認した。

# aws_lambda_function.chat will be updated in-place
~ resource "aws_lambda_function" "chat" {
      id   = "simplechat-chat"
      tags = {}

      # (32 unchanged attributes hidden)

    ~ environment {
        ~ variables = {
            ~ "MODEL_ID" = "us.amazon.nova-lite-v1:0"
              -> "us.amazon.nova-micro-v1:0"

              # (1 unchanged element hidden)
          }
      }

      # (3 unchanged blocks hidden)
  }

Plan: 0 to add, 1 to change, 0 to destroy.

Changes to Outputs:
  ~ model_id = "us.amazon.nova-lite-v1:0"
    -> "us.amazon.nova-micro-v1:0"

3.Terraform applyの結果
保存し直したplanを適用した結果、AWS Lambdaの設定1件だけが変更され、リソースの追加及び削除は発生しなかった。

aws_lambda_function.chat: Modifying...
aws_lambda_function.chat: Modifications complete after 7s

Apply complete! Resources: 0 added, 1 changed, 0 destroyed.
適用後のmodel_idが次の値になっていることを確認した。

us.amazon.nova-micro-v1:0

4.動作確認
変更前後の比較のため、チャット画面から次の質問を送信した。

クラウドとは何ですか。1文で説明してください。
Amazon Nova Microから、次の回答が正常に返された。

クラウドは、インターネットを介して共有された、
オンデマンドでアクセス可能なリソースとサービスを提供する
プラットフォームです。

5.AWS Lambdaログの確認
Amazon CloudWatch Logsで、変更後のモデルが使用されていることを確認した。

Using model: us.amazon.nova-micro-v1:0
Amazon Bedrockの応答は正常終了しており、使用トークン数は次のとおりであった。

stopReason: end_turn
inputTokens: 64
outputTokens: 33
totalTokens: 97
cacheReadInputTokenCount: 0
cacheWriteInputTokenCount: 0
AWS Lambdaの実行結果は次のとおりであった。

Duration: 2747.21 ms
Billed Duration: 3121 ms
Memory Size: 128 MB
Max Memory Used: 90 MB
Init Duration: 373.65 ms

6.変更前後の比較
比較項目	変更前：Nova Lite	変更後：Nova Micro
モデルID	us.amazon.nova-lite-v1:0	us.amazon.nova-micro-v1:0
入力トークン	14	64
出力トークン	28	33
合計トークン	42	97
Lambda実行時間	2757.88 ms	2747.21 ms
課金対象時間	3152 ms	3121 ms
最大使用メモリ	90 MB	90 MB
今回の1回の測定では、Nova Microも質問に対して正常に回答した。Lambdaの実行時間はNova Liteが2757.88 ms、Nova Microが2747.21 msで、約10.67 msの差にとどまり、実質的に同程度であった。

トークン数はNova Microの方が多かったが、変更前と変更後で入力コンテキストの量が異なる可能性があるため、この1回の結果だけからモデル自体の効率差を断定することはできない。モデルを厳密に比較する場合は、会話履歴を初期化した上で同じ質問を複数回実行し、回答品質、トークン数及び応答時間の平均値を比較する必要がある。

7.元の構成への戻し方
検証後は、terraform.tfvarsのmodel_idを次の値へ戻す。

us.amazon.nova-lite-v1:0
その後、terraform planを実行し、AWS Lambdaの環境変数MODEL_IDだけがNova MicroからNova Liteへインプレース更新され、リソースの削除及び置換がないことを確認する。

確認後、保存したplanをterraform applyで適用し、チャットの動作及びAmazon CloudWatch LogsのUsing modelが次の値に戻ったことを確認する。

Using model: us.amazon.nova-lite-v1:0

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
