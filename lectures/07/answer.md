# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

{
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
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::801829805030:role/simplechat-shared-bedrock"
            }
        }


- STEP 4 の apply の最後の行：
Apply complete! Resources: 36 added, 0 changed, 0 destroyed.

- STEP 4 の `cloudfront_distribution_id`：
cloudfront_distribution_id = "E19AQFF7EGNUDS"

- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
  -H 'Content-Type: application/json' \
  -d '{"message":"hello","conversationHistory":[]}'
HTTP/2 401 
content-type: application/json
content-length: 26
date: Wed, 02 Dec 2026 08:10:03 GMT
x-amz-apigw-id: Hv3OTEJnIAMECrA=
x-amzn-requestid: c7b9deb6-4cea-4cc7-a347-15a827d66639
access-control-allow-origin: *
access-control-allow-headers: Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token
x-amzn-errortype: UnauthorizedException
x-cache: Error from cloudfront
via: 1.1 e1530acb2ab28e2bdd1621e582ac12ec.cloudfront.net (CloudFront)
x-amz-cf-pop: KUL51-P2
x-amz-cf-id: 6ioTFSjciEe0H01ICKkdRb-NgsWKkMSIj3OR9SrEP1zD2ALgoYAW9A==

- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどんなことをお手伝いできますか？質問があればなんでもどうぞ。元気に過ごせていますか？"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 30, "totalTokens": 32, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}

REPORT RequestId: ed7cda55-7526-4967-a301-70cb9f7008a0    Duration: 2803.19 ms    Billed Duration: 3124 ms        Memory Size: 128 MB    Max Memory Used: 90 MB   Init Duration: 320.36 ms

- 気づき・疑問：
　授業はわかりやすかったが、AWSを初めて使ったので慣れが必要と感じた。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：自分専用の公開URLを開設した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
　動作：Bedrockチャットボットと対話できることを確認した。
　公開範囲：terraform.tfvarsのallowed_account_ids及びallowed_emailsを自身のものに設定したため、私にしか公開されない。
　構成：ユーザー認証機能を持ったUI付きの対話型チャットアプリ
　月額試算：
　　AmazonBedrock
　　　見積もり料金($) ＝ (入力トークン数(2)　*　入力トークン100万個あたりの料金($0.06)) + (出力トークン数(30) * 出力トークン100万個あたりの料金($0.24)) / 1000000(トークン100個) * 1000(月間使用回数) = 0.00732
　　AWS Lambda
　　　見積もり料金($) = (0.125(メモリ容量(GB)) * 3.124(Lambdaの課金対象実行時間) * 0.0000166667(メモリ使用量1GBで実行時間１秒あたり料金) + 0.0000002(Lambdaの実行リクエスト１回あたり料金)) * 1000(月間使用回数) = 0.00671
　　合計
　　　0.00732 + 0.00671 = 0.01403$（月額）

- AI ツールを使った箇所と、自分で確かめた範囲：
　月額試算の相場感が分からなかったため、計算式等AIに尋ねた。トークン数等はログからの実績値、月間使用回数は私のキメである。
　それ以外は自身で確認作業等を行った。
- 気づき・疑問：
　授業はわかりやすかったが、AWSを初めて使ったので慣れが必要と感じた。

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

- 片付けの状況：済
- `terraform destroy` の最後の行：Destroy complete! Resources: 36 destroyed.
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
バケット simplechat-tfstate-************-us-east-1 を削除しました。
