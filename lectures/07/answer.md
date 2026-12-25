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

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：E2GSIRHM24Q7W1
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-11-30T12:16:07.791000+00:00 2026/11/30/[$LATEST]4aebeebfd6034bbf95313111ee615f25 Using model: us.amazon.nova-lite-v1:0
2026-11-30T12:16:08.646000+00:00 2026/11/30/[$LATEST]4aebeebfd6034bbf95313111ee615f25 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどのようなお手伝いが必要でしょうか？何か質問や話したいことがありましたら、どうぞお知らせください。元気に過ごせていますか？"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 37, "totalTokens": 39, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-11-30T12:16:08.648000+00:00 2026/11/30/[$LATEST]4aebeebfd6034bbf95313111ee615f25 REPORT RequestId: fae399a8-5262-445b-aac5-81456e064303  Duration: 2854.96 ms    Billed Duration: 3274 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 418.07 ms
2026-11-30T12:16:22.848000+00:00 2026/11/30/[$LATEST]4aebeebfd6034bbf95313111ee615f25 Using model: us.amazon.nova-lite-v1:0
2026-11-30T12:16:23.831000+00:00 2026/11/30/[$LATEST]4aebeebfd6034bbf95313111ee615f25 Bedrock response: {"output": {"message": {"content": [{"text": "私はプログラムなので感情はありませんが、お手伝いができることを嬉しく思います！あなたの元気な姿勢、素晴らしいです。今日は何か特別な計画や興味のある話題がありますか？例えば、新しい趣味、旅行先、本や映画などについて語り合っても楽しいかもしれませんね。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 53, "outputTokens": 70, "totalTokens": 123, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-11-30T12:16:23.833000+00:00 2026/11/30/[$LATEST]4aebeebfd6034bbf95313111ee615f25 REPORT RequestId: b6e9d434-88ba-4fbe-a47b-f8b6be7ee78b  Duration: 985.24 ms     Billed Duration: 986 ms Memory Size: 128 MB     Max Memory Used: 90 MB
```

- 気づき・疑問：単純に使用するだけなら問題ないが、どこまで理解しながら実行するかが難しい。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装 
- やったこと：
    実行先のアカウント・リージョン・作業ロールを確認した
    `plan` で公開範囲、権限、作成されるリソースを確認した
    planを一度destroyしてから再度initした
    初回デプロイを実行した
    公開後、URLへのアクセス、認証、質問への回答を確認した
    ログを確認した
    利用量を仮定して月額費用を試算した

- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  初回デプロイ：成功
  ログイン済みの利用者だけが利用できる設定
  質問への回答を確認

  2026-12-03T11:50:07.789000+00:00
  Using model: us.amazon.nova-lite-v1:0
  "inputTokens": 9, "outputTokens": 512, "totalTokens": 521
  REPORT 
    RequestId: f346249f-e2a2-4c0b-8140-a04dad8420fe    
    Duration: 5205.83 ms  
    Billed Duration: 5475 ms        
    Memory Size: 128 MB     
    Max Memory Used: 90 MB  
    Init Duration: 268.98 ms
  
  コスト試算
    1日あたり利用者10人
    1利用者あたり1日5回質問
    30日利用すると仮定
    月間質問数：10人×5回×30日=1500回
    入力トークン：9
    出力トークン：512
    月間コスト：9*1500*0.18/1000000+512*1500*1.505/1000000　= 1.15827$

- AI ツールを使った箇所と、自分で確かめた範囲：
  Codespaceを作り直したわけではないが、途中でターミナルの挙動がおかしくなり再起動したり、terraform planがNo changes.しか表示されなくなりそのまま進めて良いのか分からず一旦terraform destroyで設定を削除した。

- 気づき・疑問：
  どのようにAWSのAPIを利用しているのか具体的に理解できていない。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：モデル変更
    meta.llama3-2-3b-instruct-v1:0
- plan の差分（最後の行と、変わるリソース）：
    Plan: 0 to add, 1 to change, 0 to destroy.

    Changes to Outputs:
      ~ model_id                   = "us.amazon.nova-lite-v1:0" -> "meta.llama3-2-3b-instruct-v1:0"
- 変更の前後の結果（同じ質問での違い）：エラーが発生しました: Request failed with status code 500
- 戻し方と、戻した結果：terraform.rfvarsのmodel_idを元に戻し、ログインしたまま前回と同じ回答が得られた。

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
