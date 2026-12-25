# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
  + chat_lambda_function_name  = "simplechat-chat"
  + cloudfront_distribution_id = (known after apply)
  + cloudfront_url             = (known after apply)
  + model_id                   = "us.amazon.nova-lite-v1:0"
  + user_pool_client_id        = (known after apply)
  + user_pool_id               = (known after apply)
  + website_bucket_name        = (known after apply)
```

- STEP 4 の apply の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 4 の `cloudfront_distribution_id`：E1O840XGGVA6A9
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-07T05:37:16 INIT_START Runtime Version: python:3.14.mainline.v118       Runtime Version ARN: arn:aws:lambda:us-east-1::runtime:eaebdc1115476ede1dce9876df554dcaaae527c20c43bd19bfeaa754e9eafb4d
2026-12-07T05:37:16 START RequestId: 98c8e9d3-174d-4871-9c94-208aaff64176 Version: $LATEST
2026-12-07T05:37:18 Initialized Bedrock client in region: us-east-1
2026-12-07T05:37:18 Processing message: LoRAとQLoRAの違いを、学習するパラメータやメモリ使用量の観点から簡潔に教えてください。
2026-12-07T05:37:18 Using model: us.amazon.nova-lite-v1:0
2026-12-07T05:37:18 Calling Bedrock invoke_model API with payload: {"messages": [{"role": "user", "content": [{"text": "LoRAとQLoRAの違いを、学習するパラメータやメモリ使用量の観点から簡潔に教えてください。"}]}], "inferenceConfig": {"maxTokens": 512, "stopSequences": [], "temperature": 0.7, "topP": 0.9}}
2026-12-07T05:37:21 Bedrock response: {"output": {"message": {"content": [{"text": "LoRA（Low-Rank Adaptation）とQLoRA（Quick Low-Rank Adaptation）は、大規模言語モデルの微調整を行うためのアプローチで、主にパラメータの効率的な使用とメモリ使用量の観点から設計されています。以下に、主な違いを簡潔にまとめます。\n\n### LoRA (Low-Rank Adaptation)\n\n1. **学習するパラメータ**:\n   - LoRAは、元のモデルの重み行列を低ランク近似で更新することで微調整を行います。\n   - 低ランク行列を学習することで、元のモデルの重みを直接変更せずに微調整を実現します。\n\n2. **メモリ使用量**:\n   - 低ランク行列のみを学習するため、全体的なメモリ使用量が低くなります。\n   - 元のモデルの重みを変更せずに低ランク行列を追加することで、メモリ効率が高い。\n\n### QLoRA (Quick Low-Rank Adaptation)\n\n1. **学習するパラメータ**:\n   - QLoRAは、LoRAのアプローチをさらに改良したものです。\n   - 元のモデルの重みを直接更新するだけでなく、特定のレイヤーやブロックに限定して低ランク近似を適用します。\n\n2. **メモリ使用量**:\n   - 特定のレイヤーやブロックに限定して低ランク近似を適用することで、さらにメモリ使用量を削減できます。\n   - 特定の部分に適用することで、必要に応じて柔軟にメモリ使用量を調整できます。\n\n### 主な違い\n\n- **適用範囲**: LoRAは全体に適用されるのに対し、QLoRAは特定のレイヤーやブロックに適用されます。\n- **メモリ効率**: QLoRAは特定の部分に限定することで、さらにメモリ効率が向上します。\n- **学習プロセス**: QLoRAは特定の部分で低ランク近似を適用することで、より効率的な学習プロセスを実現します。\n\n以上の点が、LoRAとQLoRAの主な違いです。どちらも大規模言語モデルの微調整において、メモリ使用量と学習効率を向上させるためのアプローチです。"}], "role": "assistant"}}, "stopReason": "max_tokens", "usage": {"inputTokens": 34, "outputTokens": 512, "totalTokens": 546, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T05:37:21 END RequestId: 98c8e9d3-174d-4871-9c94-208aaff64176
2026-12-07T05:37:21 REPORT RequestId: 98c8e9d3-174d-4871-9c94-208aaff64176      Duration: 4701.49 ms    Billed Duration: 5050 ms        Memory Size: 128 MBMax Memory Used: 90 MB   Init Duration: 348.06 ms
2026-12-07T05:37:46 START RequestId: 9e7b56dc-f0d2-4d45-97f8-de1bce7ebb56 Version: $LATEST
2026-12-07T05:37:46 Processing message: 14回講義の宿題締め切りは？
2026-12-07T05:37:46 Using model: us.amazon.nova-lite-v1:0
2026-12-07T05:37:46 Calling Bedrock invoke_model API with payload: {"messages": [{"role": "user", "content": [{"text": "LoRAとQLoRAの違いを、学習するパラメータやメモリ使用量の観点から簡潔に教えてください。"}]}, {"role": "assistant", "content": [{"text": "LoRA（Low-Rank Adaptation）とQLoRA（Quick Low-Rank Adaptation）は、大規模言語モデルの微調整を行うためのアプローチで、主にパラメータの効率的な使用とメモリ使用量の観点から設計されています。以下に、主な違いを簡潔にまとめます。\n\n### LoRA (Low-Rank Adaptation)\n\n1. **学習するパラメータ**:\n   - LoRAは、元のモデルの重み行列を低ランク近似で更新することで微調整を行います。\n   - 低ランク行列を学習することで、元のモデルの重みを直接変更せずに微調整を実現します。\n\n2. **メモリ使用量**:\n   - 低ランク行列のみを学習するため、全体的なメモリ使用量が低くなります。\n   - 元のモデルの重みを変更せずに低ランク行列を追加することで、メモリ効率が高い。\n\n### QLoRA (Quick Low-Rank Adaptation)\n\n1. **学習するパラメータ**:\n   - QLoRAは、LoRAのアプローチをさらに改良したものです。\n   - 元のモデルの重みを直接更新するだけでなく、特定のレイヤーやブロックに限定して低ランク近似を適用します。\n\n2. **メモリ使用量**:\n   - 特定のレイヤーやブロックに限定して低ランク近似を適用することで、さらにメモリ使用量を削減できます。\n   - 特定の部分に適用することで、必要に応じて柔軟にメモリ使用量を調整できます。\n\n### 主な違い\n\n- **適用範囲**: LoRAは全体に適用されるのに対し、QLoRAは特定のレイヤーやブロックに適用されます。\n- **メモリ効率**: QLoRAは特定の部分に限定することで、さらにメモリ効率が向上します。\n- **学習プロセス**: QLoRAは特定の部分で低ランク近似を適用することで、より効率的な学習プロセスを実現します。\n\n以上の点が、LoRAとQLoRAの主な違いです。どちらも大規模言語モデルの微調整において、メモリ使用量と学習効率を向上させるためのアプローチです。"}]}, {"role": "user", "content": [{"text": "14回講義の宿題締め切りは？"}]}], "inferenceConfig": {"maxTokens": 512, "stopSequences": [], "temperature": 0.7, "topP": 0.9}}
2026-12-07T05:37:47 Bedrock response: {"output": {"message": {"content": [{"text": "14回の講義の宿題締め切り日程は、講義のカリキュラムや授業形態によって異なります。具体的な締め切り日は、授業のシラバスや講義担当教員からの通知を確認する必要があります。\n\n一般的に、大学や専門学校などで行われる講義では、各授業のシラバスに宿題の提出期限が明記されていることが多いです。また、講義担当教員が授業中に提出期限を伝えることもあります。\n\nもし具体的な講義の詳細やシラバスにアクセスできない場合は、直接講義担当教員や授業の運営者に問い合わせることで正確な情報を得ることができます。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 565, "outputTokens": 156, "totalTokens": 721, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T05:37:47 END RequestId: 9e7b56dc-f0d2-4d45-97f8-de1bce7ebb56
2026-12-07T05:37:47 REPORT RequestId: 9e7b56dc-f0d2-4d45-97f8-de1bce7ebb56      Duration: 1493.16 ms    Billed Duration: 1494 ms        Memory Size: 128 MBMax Memory Used: 90 MB
```

- 気づき・疑問：AWSの初期設定とアプリ構築は手順に沿って進めると意外とスムーズで、全体像がつかめるまでが一番時間がかかった。また、GitHub（Codespacesや連携・権限まわり）が開発や環境構築において多くの権限・役割を担っていることを実感した。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：基礎のTerraformデプロイ、未認証API（401）の確認、チャット動作確認およびCloudWatch LogsでのLambda実行ログ確認まで実施。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：動作：認証後にチャット応答を確認済み、未認証アクセスは401で拒否／公開範囲：CloudFront経由のWebアプリとCognito認証付きAPI（演習環境）／構成：CloudFront・S3・API Gateway・Cognito・Lambda（us.amazon.nova-lite-v1:0）／月額試算：利用量に応じた従量課金ベース（試算詳細は確認中・検証後はリソース削除予定）。
- AI ツールを使った箇所と、自分で確かめた範囲：AIツール：コマンド確認やanswer.mdの記述整理の補助に活用／自分で確かめた範囲：Terraformの実行・出力値確認、ログイン前のcurl応答（401）、チャットボットの実際の応答、CloudWatch Logsのログ内容、およびGitへの反映。
- 気づき・疑問：基礎のデプロイから動作確認まで一通り通せたことで、Webアプリと認証・API・LLM連携の流れがつかめた。まずは基礎を確実に定着させつつ、必要に応じて次のステップへ進みたい。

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
