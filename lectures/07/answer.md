# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：`Plan: 36 to add, 0 to change, 0 to destroy.`
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
# aws_lambda_function.chat will be created
+ resource "aws_lambda_function" "chat" {
      + function_name = "simplechat-chat"
      + handler       = "index.lambda_handler"
      + runtime       = "python3.14"
      + memory_size   = 128
      + publish       = false
      + timeout       = 30
      + source_code_hash = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }
    }
```

- STEP 4 の apply の最後の行：`Apply complete! Resources: 36 added, 0 changed, 0 destroyed.`
- STEP 4 の `cloudfront_distribution_id`：`E3DHF06GM3IDEO`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-05T11:50:19.192000+00:00 2026/12/05/[$LATEST]d5c326be999c4f11ae37d9049bf81a35 Using model: us.amazon.nova-lite-v1:0
2026-12-05T11:50:20.138000+00:00 2026/12/05/[$LATEST]d5c326be999c4f11ae37d9049bf81a35 Bedrock response: {"output": {"message": {"content": [{"text": "Hello! How can I assist you today?..."}]}, "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 1, "outputTokens": 91, "totalTokens": 92, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T11:50:20.152000+00:00 2026/12/05/[$LATEST]d5c326be999c4f11ae37d9049bf81a35 REPORT RequestId: 45099715-f6ee-4862-a374-3acdd67fd2 Duration: 2692.56 ms Billed Duration: 3021 ms Memory Size: 128 MB Max Memory Used: 90 MB Init Duration: 328.06 ms
```

- 気づき・疑問：認証なしの API は 401 で拒否され、直接 Lambda をテストした場合は Nova Lite が 200 を返した。CloudFront と Cognito のデプロイは完了した。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装 / 発展1 / 発展2（発展は未着手）
- やったこと：AWS SSO ログイン、state バケット作成、フロントビルド、Terraform plan/apply、401 確認、Lambda 応答とログ確認、Nova Lite/Micro の切替と Lite への戻しを実施。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作：直接 Lambda テストで `stopReason=end_turn`、Lite は入力 1 トークン・出力 91 トークン、実行 2692.56 ms（コールドスタート時）、メモリ最大 90 MB を確認した。時刻は 2026-12-05 11:50 UTC。
  - 公開範囲：画面は CloudFront から配信し、`allowed_emails` に登録された利用者だけ Cognito サインインで利用できる想定。サインアップ画面はなく、認証なしの POST は API Gateway で 401 を返し、Lambda は呼ばれない。
  - 構成：S3 が画面と state を保存、CloudFront が配信、Cognito が認証、API Gateway が入口、Lambda が Bedrock 呼び出し、CloudWatch Logs がログを保持。`terraform state list` で 36 個のリソースが管理対象であることを確認した。
  - 月額試算：利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回と仮定。観測値の入力 1・出力 91 トークンと、AWS Bedrock 料金表の Nova Lite 標準オンデマンド $0.06/1M 入力、$0.24/1M 出力を使うと、推論月額は `20,000 × (1×0.06/1,000,000 + 91×0.24/1,000,000) = $0.4608/月`。会話履歴が増えると入力トークンが増えるため変動する。無料利用枠適用前の推論費のみ。
- AI ツールを使った箇所と、自分で確かめた範囲：AWS コマンドと解答記録を Copilot とともに実行・整形し、plan、apply、API 401、Lambda 応答、ログ、Terraform state はツール出力で自分で確認した。
- 気づき・疑問：ブラウザからの Cognito サインイン確認は、この環境からの操作では完了できなかった。Lambda 直接テストと認証なし API は確認できた。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：`terraform.tfvars` の `model_id` を Nova Lite から Nova Micro に変更し、同じコードでモデル差を確認した。
- plan の差分（最後の行と、変わるリソース）：`Plan: 0 to add, 1 to change, 0 to destroy.`。差分は `aws_lambda_function.chat` の環境変数 `MODEL_ID` のみで、出力の `model_id` も変更された。
- 変更の前後の結果（同じ質問での違い）：同じ `hello` で Lite は出力 91 トークン、実行 2692.56 ms、Micro は出力 57 トークン、実行 2448.88 ms（コールドスタートを含む）だった。両方とも `end_turn` で正常応答したが、Micro の文章は Lite より短い。
- 戻し方と、戻した結果：`terraform.tfvars` を Lite に戻し、plan は `0 to add, 1 to change, 0 to destroy`、apply 後に Lite の直接テストを実施。ログは `Using model: us.amazon.nova-lite-v1:0` に戻った。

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

- 片付けの状況：後で行う（予定の時期：課題提出後に実施）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
