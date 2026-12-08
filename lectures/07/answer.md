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
      + source_code_hash               = "brxEawySDbKyPxuBaYHMWxOTTst568fAsfmeVyulcu0="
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
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::801829805030:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }

```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`："E1PYMYT60X0O7A"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：ログインできていてしまいました
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
 --since 10m \
  --filter-pattern '?"Using model" ?"Bedrock response" ?REPORT'
2026-12-06T10:07:39.646000+00:00 2026/12/06/[$LATEST]3169158a16b846e8a81642413c4d1459 Using model: us.amazon.nova-lite-v1:0
2026-12-06T10:07:40.414000+00:00 2026/12/06/[$LATEST]3169158a16b846e8a81642413c4d1459 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどのようなお手伝いができますか？何か質問や話したいことがありましたら、ぜひ教えてください。元気に過ごしていますか？"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 36, "totalTokens": 38, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T10:07:40.417000+00:00 2026/12/06/[$LATEST]3169158a16b846e8a81642413c4d1459 REPORT RequestId: 04b5e24e-3356-48f7-8d06-5a761eaba3d5        Duration: 2550.10 ms        Billed Duration: 2885 ms        Memory Size: 128 MBMax Memory Used: 90 MB   Init Duration: 334.66 ms
```

- 気づき・疑問：AWSのアプリケーションには載っていないのがなぜなのか疑問です。また、正しく片付けができているかも不安です。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 
- やったこと：講義資料の指示に従って動作確認を行いました
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
動作確認

CloudWatch LogsでLambdaの実行ログとBedrockの応答を確認した。

実行日：2026年12月6日
使用モデル：us.amazon.nova-lite-v1:0
入力トークン数：2
出力トークン数：36
合計トークン数：38
Lambda実行時間：2550.10 ms（確認した実行記録の一例）
Lambdaメモリ：128 MB
最大メモリ使用量：90 MB

Bedrockの応答に含まれるusageから、入力・出力トークン数を確認できた。

公開範囲

Web画面

CloudFrontを通じてWeb画面を配信する。
S3バケットは直接公開せず、CloudFront経由でのみ読み取り可能にしている。
CloudFrontのURLを知っていれば、画面自体はログインなしでも開ける構成である。

API

API Gatewayを経由してLambdaを呼び出す。
/chat のPOSTリクエストにはAmazon Cognitoによる認証が設定されている。
そのため、ログインして有効な認証トークンを持つユーザーだけがチャットAPIを利用できる。
OPTIONSリクエストなど、一部の通信確認用処理は認証なしで利用できる場合がある。

サインアップ

Amazon Cognitoのユーザープールを使用している。
Terraformの allowed_emails に指定したメールアドレスのユーザーを作成する方式である。
一般利用者が自由にサインアップできる構成ではなく、登録対象を制限している。

ログインしない場合

Web画面を開くことはできる。
ただし、認証が必要なチャットAPIを利用できないため、チャット機能は利用できない。

構成について、Terraformの terraform state list を実行し、アプリを構成するAWSリソースを確認した。

CloudFront：Webアプリの画面を配信する
S3：フロントエンドのファイルを保存する
API Gateway：チャットAPIへのリクエストを受け付ける
Cognito：ユーザー認証を担当する
Lambda：チャットの処理を実行する
Amazon Bedrock：AIモデルによる回答生成を行う
IAM：Lambdaなどに必要なアクセス権限を付与する
CloudWatch Logs：Lambdaの実行ログを記録する

これらのリソースをTerraformで管理していることを確認した。

トークン使用量の確認

CloudWatch LogsからBedrockの応答に含まれるusageを確認した。

実行	入力トークン	出力トークン
1回目	2	36
2回目	10	46
3回目	67	98
4回目	176	153
5回目	343	46

会話を続けるにつれて入力トークン数が増加することを確認した。これは過去の会話履歴なども入力に含まれるためと考えられる。


月額試算

以下の利用条件を仮定した。

利用者数：100人
1人あたりの質問回数：1日10回
月間利用日数：20日
月間質問数：100人 × 10回 × 20日 = 20,000回

CloudWatch Logsで取得した5回分のBedrockのusageから、1回あたりの平均トークン数を計算した。

平均入力トークン数：119.6
平均出力トークン数：75.8

使用モデル：us.amazon.nova-lite-v1:0

料金の前提：

入力：100万トークンあたり $0.06
出力：100万トークンあたり $0.24

月間トークン数：

入力：20,000 × 119.6 = 2,392,000
出力：20,000 × 75.8 = 1,516,000

月額推論料金：

入力料金：2.392 × $0.06 = $0.14352
出力料金：1.516 × $0.24 = $0.36384
合計：$0.50736（約$0.51／月）

この金額は推論料金のみの試算であり、Lambda、API Gateway、CloudFront、S3、CloudWatch Logsなどの料金は含まない。また、無料利用枠を差し引く前の金額である。




- AI ツールを使った箇所と、自分で確かめた範囲：こんにちはと挨拶をしたところ、挨拶を返してくれました。
会話の記録を消しても消さなくても、LLMはログを記憶できていないことがわかりました。
- 気づき・疑問：AWSのアプリケーションには載っていないのがなぜなのか疑問です。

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

- 片付けの状況： 未（12月末までに終わらせます）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
