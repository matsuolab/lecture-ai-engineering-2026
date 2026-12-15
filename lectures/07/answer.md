# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：aws_s3_bucket_policy.website: Refreshing state... [id=simplechat-web-79fb610865c01dedfb18747bee]
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
aws_lambda_function.chat: Refreshing state... [id=simplechat-chat]
```

- STEP 4 の apply の最後の行：
- STEP 4 の `cloudfront_distribution_id`：
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
  -H 'Content-Type: application/json' \
  -d '{"message":"hello","conversationHistory":[]}'
HTTP/2 401 
content-type: application/json
content-length: 26
date: Mon, 07 Dec 2026 05:29:22 GMT
x-amz-apigw-id: H_-X6GLkoAMEAPQ=
x-amzn-requestid: a0fedc07-e4da-49c8-9822-59b9fb23d645
access-control-allow-origin: *
access-control-allow-headers: Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token
x-amzn-errortype: UnauthorizedException
x-cache: Error from cloudfront
via: 1.1 e378f7d9572d7f46c15741156467e0a8.cloudfront.net (CloudFront)
x-amz-cf-pop: SIN3-P5
x-amz-cf-id: 8cMW3mA4jov6B9a8GJszHQIBJ20IDKEQUjpIaUbunjRYOwRt6YWPhg==
```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 
- やったこと：simple chatを実行
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
Terraform has compared your real infrastructure against your configuration and found no differences, so no changes are needed.
Releasing state lock. This may take a few moments...
(aie2026-exercises) @three3mi ➜ /workspaces/lecture-ai-engineering-2026/simplechat/terraform (lec07) $ terraform output -raw cloudfront_url
(aie2026-exercises) @three3mi ➜ /workspaces/lecture-ai-engineering-2026/simplechat/terraform (lec07) $ curl -i -X POST "$(terraform output -raw chat_api_endpoint)" \rm output -raw chat_api_endpoint)" \
  -H 'Content-Type: application/json' \
  -d '{"message":"hello","conversationHistory":[]}'
HTTP/2 401 
content-type: application/json
content-length: 26
date: Mon, 07 Dec 2026 05:29:22 GMT
x-amz-apigw-id: H_-X6GLkoAMEAPQ=
x-amzn-requestid: a0fedc07-e4da-49c8-9822-59b9fb23d645
access-control-allow-origin: *
access-control-allow-headers: Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token
x-amzn-errortype: UnauthorizedException
x-cache: Error from cloudfront
via: 1.1 e378f7d9572d7f46c15741156467e0a8.cloudfront.net (CloudFront)
x-amz-cf-pop: SIN3-P5
x-amz-cf-id: 8cMW3mA4jov6B9a8GJszHQIBJ20IDKEQUjpIaUbunjRYOwRt6YWPhg==

{"message":"Unauthorized"}(aie2026-exercises) @three3mi ➜ /workspaces/lecture-ai-engineering-2026/simplecha(aie2026-exercises) @three3mi ➜ /workspaces/lecture-ai-engineering-2026/simplechat/terraform (lec07) $ aws logs tail "/aws/lambda/$(terraform output -raw chat_lambda_function_name)" --since 10m \
  --filter-pattern '?"Using model" ?"Bedrock response" ?REPORT'
2026-12-07T05:27:58.090000+00:00 2026/12/07/[$LATEST]5225f27f999a4b6a8fcee5c35792fe8e Using model: us.amazon.nova-lite-v1:0
2026-12-07T05:27:59.227000+00:00 2026/12/07/[$LATEST]5225f27f999a4b6a8fcee5c35792fe8e Bedrock response: {"output": {"message": {"content": [{"text": "日本の首都は東京です。東京は政令指定都市の一つで、日本の政治、経済、文化の中心地となっています。東京は13の特別区から成り、23区と呼ばれる地域が主要な都市部を形成しています。皇居は東京都千代田区に位置し、天皇の住まいとなっています。東京は世界有数の大都市の一つで、多くの観光スポット、博物館、ショッピング街、レストランなどがあります。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 6, "outputTokens": 101, "totalTokens": 107, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T05:27:59.231000+00:00 2026/12/07/[$LATEST]5225f27f999a4b6a8fcee5c35792fe8e REPORT RequestId: 56da01ce-81d5-4795-9ae9-3e8ec9529e57       Duration: 2990.37 ms    Billed Duration: 3340 ms        Memory Size: 128 MB        Max Memory Used: 90 MB  Init Duration: 349.38 ms
2026-12-07T05:28:39.112000+00:00 2026/12/07/[$LATEST]5225f27f999a4b6a8fcee5c35792fe8e Using model: us.amazon.nova-lite-v1:0
2026-12-07T05:28:40.903000+00:00 2026/12/07/[$LATEST]5225f27f999a4b6a8fcee5c35792fe8e Bedrock response: {"output": {"message": {"content": [{"text": "申し訳ありませんが、2026年12月7日の首相官邸の動きを予測することはできません。首相官邸の活動は、その日々に起こる様々な政治、経済、社会の出来事に応じて変化するためです。しかし、首相官邸は日本の政府の中心であり、首相や閣僚が政策や決定を行う場所であり、国内外の重要な訪問や会議が行われることもあります。\n\n2026年12月7日の首相官邸の活動がどのようなものかを知りたい場合は、その時期にその情報を入手できるようにする必要があります。日本政府や首相官邸の公式ウェブサイトやニュースリリースをチェックしたり、関連するニュースや報道を追跡したりすることが有効です。また、その時期に日本を訪問する機会があれば、現地で首相官邸の活動を確認することもできます。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 134, "outputTokens": 195, "totalTokens": 329, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T05:28:40.905000+00:00 2026/12/07/[$LATEST]5225f27f999a4b6a8fcee5c35792fe8e REPORT RequestId: ed2669f2-eaed-4489-8789-7e6e04ef3e86       Duration: 1793.62 ms    Billed Duration: 1794 ms        Memory Size: 128 MB        Max Memory Used: 90 MB
- AI ツールを使った箇所と、自分で確かめた範囲：
- 気づき・疑問：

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
