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

- どこまで進んだか：基礎
- やったこと：lec07 ブランチで AWS SSO ログイン、state 用 S3 バケット作成、フロントエンドビルド、`terraform plan`・`terraform apply` によるデプロイ、画面からの質問応答確認、未認証 `401` 確認、CloudWatch Logs のログ確認、推論の月額試算を行った。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作：CloudWatch Logs（2026-12-05T07:48:48.428000+00:00〜2026-12-05T07:48:52.649000+00:00）で `us.amazon.nova-lite-v1:0` の呼び出しを確認。トークン数は入力 12 / 出力 71 / 合計 83。Lambda は Duration 5993.10 ms、Billed Duration 6390 ms、Init Duration 396.19 ms、Memory Size 128 MB / Max Memory Used 92 MB。
  - 公開範囲：画面はサインアップ不可で、`allowed_emails` に登録したユーザーのみログイン可能。API は Cognito 認証が必要で、未認証アクセスは `401 Unauthorized` となる。
  - 構成：CloudFront と S3 でフロントエンド配信・保存、Cognito でユーザー認証、API Gateway でリクエスト受付とトークン検証、Lambda で Bedrock 呼び出し処理、CloudWatch Logs で実行ログ収集を行うサーバーレス構成。
  - 月額試算（無料利用枠考慮前）：1 か月の質問数を 20,000 回、1 回あたりのトークン数をログ通りの入力 12・出力 71（会話履歴が増えると入力トークン増加）と仮定。`us.amazon.nova-lite-v1:0` の単価を入力 $0.06 / 100万トークン、出力 $0.24 / 100万トークンとすると、1 回あたり $0.00001776、月間では入力 $0.0144 + 出力 $0.3408 = $0.3552/月（約 $0.36）。（Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の利用量課金は別途発生）
- AI ツールを使った箇所と、自分で確かめた範囲：コマンド手順の整理やエラー原因の切り分けに AI を活用。`terraform plan` と `terraform apply` の結果、ブラウザでのログインとチャット応答、未認証 `401` 応答、CloudWatch Logs の出力は自分で確認した。
- 気づき・疑問：AWS アカウント側の Bedrock 呼び出しで日次トークン上限エラーが出たが、共有 Bedrock ロールへの切り替えで応答が得られた。

### 実装 の記録

### 1. 変更内容と Terraform 実行結果
- **変更対象**：`simplechat/terraform/terraform.tfvars` に `model_id` を追加し、`us.amazon.nova-lite-v1:0` から `us.amazon.nova-micro-v1:0` へ変更。
- **変更時の `terraform plan`**：`aws_lambda_function.chat` の環境変数 `MODEL_ID` が `"us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"` となる `~ update in-place` を確認（`Plan: 0 to add, 1 to change, 0 to destroy.`）。
- **変更時の `terraform apply`**：`Apply complete! Resources: 0 added, 1 changed, 0 destroyed.` で反映。

### 2. 同一質問での比較結果
- **質問文**：`おはようございます。お名前はなんですか、よろしくお願いします`

| 比較項目 | 変更前（`us.amazon.nova-lite-v1:0`） | 変更後（`us.amazon.nova-micro-v1:0`） |
| :--- | :--- | :--- |
| **応答内容** | 「おはようございます！こちらはAIアシスタントで、お手伝いができれば幸いです。お名前をお聞かせいただければ、より親しみやすくお話しできますよ。今日は何かお手伝いできることがあれば教えてくださいね。よろしくお願いします！」 | 「おはようございます！こちらはAIアシスタントです。特別な名前はつけていませんが、何かお手伝いできることがあれば、いつでもお知らせください。今日も良い一日をお過ごしください！何か質問やご相談があれば、遠慮なくどうぞ。」 |
| **トークン数 (`input` / `output` / `total`)** | `15` / `64` / `79` | `98` / `64` / `162` |
| **Lambda `Duration` / `Billed Duration`** | `6237.84 ms` / `6627 ms` | `5983.33 ms` / `6317 ms` |

- **考察**：両モデルとも出力トークン数は `64` で一致し、語尾や表現のトーンに違いが見られました。変更後の `inputTokens` が増えているのは、同一セッションの直前の会話履歴（ユーザー発話とアシスタント応答）が `messages` に含まれて送信されたためです。

### 3. 元の状態への復元
- `terraform.tfvars` から追記した `model_id` 行を削除し、`terraform plan`（`Plan: 0 to add, 1 to change, 0 to destroy.`）と `terraform apply` を実行。
- 出力 `model_id` が `"us.amazon.nova-lite-v1:0"` に戻ったことを確認しました。
### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：Gemini API（`gemini-3.5-flash-lite`、`terraform.tfvars` の `model_id` で指定）
- API の仕様（認証・リクエストとレスポンスの形）：`POST https://generativelanguage.googleapis.com/v1beta/models/{model_id}:generateContent` に `x-goog-api-key` ヘッダーと `Content-Type: application/json` で送信。会話履歴の `assistant` を `model` に変換し、`contents[].parts[].text` と `generationConfig`（`maxOutputTokens`、`temperature`、`topP`）を渡す。応答テキストは `candidates[0].content.parts[0].text`、トークン数は `usageMetadata` から取得。
- API キーの渡し方：Terraform の state に平文が残らないよう AWS CLI で Secrets Manager シークレット（`simplechat/gemini-api-key`）を作成し、Terraform（`lambda.tf`）で `data "aws_secretsmanager_secret"` による ARN 参照、対象シークレット限定の `secretsmanager:GetSecretValue` IAM ポリシー、環境変数 `GEMINI_API_KEY_SECRET_ARN` を設定。`index.py` では `get_secret_value` で取得した値をグローバル変数 `gemini_api_key` にキャッシュ。
- 観測した失敗と、その原因・修正の根拠：
  - 事前に `curl` で最小リクエストを送り、HTTP 200 と `candidates[0].content.parts[0].text`・`usageMetadata` を確認したうえで実装・デプロイした。
  - 端末操作の過程では、シェルへの HCL 直接貼り付けによるコマンド未検出エラーや、ヒアドキュメント終端・`git diff` ページャーでの停止が発生したが、`git restore` と Python によるファイル書き込みで復旧した。
  - Lambda には `index.py` のみを配置する構成のため外部 SDK ではなく標準ライブラリ `urllib.request` を使用し、不要な再取得を避けるため API キーをグローバル変数に保持する設計とした。
- 動作の結果（Lambda のログなど）：チャット画面から 2 ターン送信し、1 ターン目（`2026-12-06T00:19:32` 開始）は `Loaded Gemini API key from Secrets Manager` と `Using model: gemini-3.5-flash-lite` が出力され、`Duration: 3456.92 ms`、`usageMetadata` は `promptTokenCount: 16`、`candidatesTokenCount: 103`、`totalTokenCount: 119`。2 ターン目（`2026-12-06T00:19:53` 開始）は履歴の `assistant` を `model` に変換して送信し、シークレット再取得なしで `Duration: 1077.23 ms`、`promptTokenCount: 123`、`candidatesTokenCount: 87`、`totalTokenCount: 210` となった。
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：`Plan: 0 to add, 1 to change, 1 to destroy.`、ログに `Using model: us.amazon.nova-lite-v1:0` が出力されることを確認。

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：カナリア配信中の複数回リクエストでエラーやタイムアウトがなく、CloudWatch Logs でバージョン別のルーティングと応答・ログを確認できたら Green へ切り替え、異常や想定外の挙動があれば Blue へ切り戻す。
- 2-1 Green の変更：`terraform.tfvars` の `model_id` を `us.amazon.nova-lite-v1:0`（Blue：Version `1`）から `us.amazon.nova-micro-v1:0`（Green：Version `2`）へ変更し、`live` エイリアスの重み付けルーティングで Version `1` に `0.2`（20%）を配分。
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：エイリアス化 `Plan: 3 to add, 3 to change, 2 to destroy.` / カナリア `Plan: 0 to add, 2 to change, 0 to destroy.` / 切り替え（`routing_config` 解除） `Plan: 0 to add, 1 to change, 0 to destroy.` / 切り戻し：未実施。
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：全 6 リクエスト中、`Version: 2`（`nova-micro-v1:0`）が 4 回、`Version: 1`（`nova-lite-v1:0`）が 2 回呼ばれました。ログストリーム（`[2]...` と `[1]...`）が分かれており、モデル名や応答内容、`Duration` の違いを確認できました。
- 2-1 切り替えたか、切り戻したか、その理由：Green（`Version: 2`）へ切り替えました。カナリア配信中の全リクエストでエラーやタイムアウトがなく、正常に応答したためです。
- 2-1 切り戻しにかかった時間：未実施。
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：未実施（Terraform 構成の Green `Version: 2`・`routing_config` なしにそろえています）。
- 2-2 使った AI と、指示（貼り付け）：
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済済 / 後で行う（予定の時期：　　）
- `terraform destroy` の最後の行：`Destroy complete! Resources: 37 destroyed.`
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：`delete-state-bucket.sh` 実行完了（state 用 S3 バケットを削除済み。アカウント ID は伏せています）。
