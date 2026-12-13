# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text

```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：E9FT5ZBL664I
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：
2026-12-13T11:07:37.203000+00:00 2026/12/13/[$LATEST]4f1ad41ae59342888400a95aa22f234c INIT_START Runtime Version: python:3.14.mainline.v118     Runtime Version ARN: arn:aws:lambda:us-east-1::runtime:eaebdc1115476ede1dce9876df554dcaaae527c20c43bd19bfeaa754e9eafb4d
2026-12-13T11:07:37.561000+00:00 2026/12/13/[$LATEST]4f1ad41ae59342888400a95aa22f234c START RequestId: d96ffe3d-26fc-4ea5-a0ba-7497c3243c31 Version: $LATEST
2026-12-13T11:07:39.341000+00:00 2026/12/13/[$LATEST]4f1ad41ae59342888400a95aa22f234c Initialized Bedrock client in region: us-east-1
2026-12-13T11:07:39.341000+00:00 2026/12/13/[$LATEST]4f1ad41ae59342888400a95aa22f234c Processing message: hello
2026-12-13T11:07:39.341000+00:00 2026/12/13/[$LATEST]4f1ad41ae59342888400a95aa22f234c Using model: us.amazon.nova-lite-v1:0
2026-12-13T11:07:39.360000+00:00 2026/12/13/[$LATEST]4f1ad41ae59342888400a95aa22f234c Calling Bedrock invoke_model API with payload: {"messages": [{"role": "user", "content": [{"text": "hello"}]}], "inferenceConfig": {"maxTokens": 512, "stopSequences": [], "temperature": 0.7, "topP": 0.9}}
2026-12-13T11:07:40.997000+00:00 2026/12/13/[$LATEST]4f1ad41ae59342888400a95aa22f234c This account cannot use Bedrock yet: ThrottlingException
2026-12-13T11:07:40.997000+00:00 2026/12/13/[$LATEST]4f1ad41ae59342888400a95aa22f234c Switching to the shared Bedrock role (temporary, for lecture 7): arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock
2026-12-13T11:07:42.393000+00:00 2026/12/13/[$LATEST]4f1ad41ae59342888400a95aa22f234c Bedrock response: {"output": {"message": {"content": [{"text": "Hello! How can I assist you today? If you have any questions or need information on a particular topic, feel free to let me know. Whether it's about science, technology, history, or something else, I'm here to help. If you're looking for recommendations or advice, I can offer suggestions based on your interests. Just let me know what you need!"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 1, "outputTokens": 79, "totalTokens": 80, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-13T11:07:42.401000+00:00 2026/12/13/[$LATEST]4f1ad41ae59342888400a95aa22f234c END RequestId: d96ffe3d-26fc-4ea5-a0ba-7497c3243c31
2026-12-13T11:07:42.401000+00:00 2026/12/13/[$LATEST]4f1ad41ae59342888400a95aa22f234c REPORT RequestId: d96ffe3d-26fc-4ea5-a0ba-7497c3243c31    Duration: 4839.64 ms    Billed Duration: 5194 ms        Memory Size: 128 MB     Max Memory Used: 92 MB  Init Duration: 353.70 ms

```text

```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：基礎
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作：2026-12-13 11:07 頃のログで、`us.amazon.nova-lite-v1:0` を使用。`hello` 1 回の `usage` は入力 1・出力 79 トークン、Lambda の実行時間は約 4.84 秒。自分のアカウントからの Bedrock 呼び出しは `ThrottlingException` になったが、共有 Bedrock ロールへ切り替わり、回答が返った。
  - 公開範囲：Cognito でログインできるのは `allowed_emails` に登録されたアドレスのみ。利用者自身のサインアップは不可。API Gateway に Cognito 認証が設定されている。未ログイン時の API 応答（401）は、この記録では未確認。
  - 構成：CloudFront が画面を配信し、画面ファイルは S3 に保存。Cognito が認証し、画面からの API リクエストを API Gateway が受けて Lambda（Python）を呼び出す。Lambda が Bedrock（Nova Lite）で回答を生成し、ログは CloudWatch Logs に保存。Terraform の state は別の S3 バケットに保存。
  - 月額試算（推論のみ・無料利用枠を引く前）：課題の例に合わせ、月 20,000 回（100 人 × 1 日 10 回 × 20 日）と仮定。ログで観測した 1 回分（入力 1、出力 79 トークン）が毎回同じと仮定し、Amazon Nova Lite の単価を入力 $0.06／100 万トークン、出力 $0.24／100 万トークンとして計算すると、20,000 × ((1 × $0.06 + 79 × $0.24) ÷ 1,000,000) = 約 $0.38／月。短い質問 1 回のログを使った概算であり、実際の質問や会話履歴ではトークン数が変わる。この金額に Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の料金は含まない。Bedrock は共有ロール経由で呼ばれたため、実際の請求先はこのログだけでは確認できない。
- AI ツールを使った箇所と、自分で確かめた範囲：Copilotにログの整理と月額試算を手伝ってもらった。apply結果とLambdaログは自分で取得した。未ログインAPIの401は未確認
- 気づき・疑問：自分のBedrock呼び出しは制限されたが、共有ロールへの切り替え後は回答が返った。共有ロール利用時の請求先が気になる。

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
