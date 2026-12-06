# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：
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
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::801829805030:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }

```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`："E3CM8K6G4AHT17"curl -i -X POST "$(terraform output -raw chat_api_endpoint)" \
  -H 'Content-Type: application/json' \
  -d '{"message":"hello","conversationHistory":[]}'
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

2026-12-06T05:59:04.116000+00:00 2026/12/06/[$LATEST]3ffd921a8ab04371bd729d07105dede7 Using model: us.amazon.nova-lite-v1:0
2026-12-06T05:59:06.705000+00:00 2026/12/06/[$LATEST]3ffd921a8ab04371bd729d07105dede7 Bedrock response: {"output": {"message": {"content": [{"text": "リーマン予想は、数学における最も有名な未解決問題の一つです。しかし、この問題は未解決のままです。リーマン予想は、ドイツの数学者ベルンハルト・リーマンによって1859年に初めて提唱されました。彼はゼータ関数（リーマンゼータ関数）の非自明な零点に関する予想を立てました。この予想は、素数の分布に深く関連しており、その証明は数論の分野に大きな影響を与えるでしょう。\n\nリーマン予想の証明は、まだ誰にも成功していません。多くの優秀な数学者たちがこの問題に取り組み、部分的な結果や関連する問題への洞察を得てきましたが、完全な証明は発表されていません。証明が成功したとしても、数学界はそれを非常に重大な成果として認識し、証明者には大きな名声と多くの賞が与えられると予想されています。\n\nこれまでに、リーマン予想に関連する多くの結果が得られています。例えば、エコール・ポリテクニーク教授のジャン＝ピエール・ドーニョン（Jean-Pierre Demailly）は、リーマン予想が正しいならば、それは自動的に他の多くの未解決問題の解決をもたらすと指摘しています。さらに、リーマン予想は素数の分布に関するより具体的な予測を可能にし、その結果は暗号理論やコンピュータサイエンスなど、多くの分野に影響を与える可能性があります。\n\n要するに、リーマン予想の証明はまだ待たれており、この問題の解決は数学界にとって大きな出来事となるでしょう。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 11, "outputTokens": 375, "totalTokens": 386, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}

```

- 気づき・疑問：なし

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装 / 発展1 / 発展2
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
動作　時刻2026-12-06T05:59:06.705000+00:00　モデルus.amazon.nova-lite-v1:0　総トークン数 "totalTokens": 386　実行時間2592 ms  
公開範囲　urlを知っていてログインできるパスワードを持つ人が使える。ログインしないとチャットボットを使用できない
月額試算　利用者 50 人 × 1 日 10 回 × 30 日 = 15,000 回 平均入力トークンを30　出力トークンを400とする
総入力トークン：450000　総出力トークン：6000000　　試算額1440usd+45usd=1485usd

- AI ツールを使った箇所と、自分で確かめた範囲：
- 気づき・疑問：なし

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
