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

- どこまで進んだか：実装
- やったこと：
  - 基礎の記録（動作・公開範囲・構成・月額試算）：
    - 動作：Terraform（us-east-1）で初回デプロイを実施．CloudWatch Logsで確認し，Lambda（simplechat-chat）のログから実行時間 2247.61 ms（Max Memory Used: 90 MB）を記録．
    - 公開範囲：画面は CloudFront 経由で配信し，認証はCognitoを利用．登録済みユーザーのみサインイン可能で，画面からの新規サインアップは制限し，未認証呼び出しは拒否（401）される構成を確認．
    - 構成：配信にCloudFrontとS3，認証にCognito，APIにAPI　Gateway，アプリ処理にLambda，推論にAmazon Bedrock，ログにCloudWatch Logsを使用し，TerraformのstateはS3で管理．
    - 月額試算：月間20,000 回（1回あたり入力 2,000tokens・出力500tokens，月間 40Minputtokens / 10Moutputtokens）を仮定すると，Bedrock（Nova Lite，入力 $0.06 / 1M tokens・出力 $0.24 / 1M tokens）の推論費用は 40 × $0.06 + 10 × $0.24 = $4.80/月．このほかに S3 / CloudFront / API Gateway / Lambda / CloudWatch Logs の従量課金が加算される．

- AI ツールを使った箇所と、自分で確かめた範囲：
  - AI ツールを使った箇所：手順の整理，terraform plan出力やログの見方の確認．
  - 自分で確かめた範囲：AWS 認証・実行先の確認，terraform plan の差分（作成予定リソースやマスク処理後の出力）の確認，terraform apply の実行，ブラウザでの画面・認証・応答の確認，CloudWatch Logs の出力内容の確認．

- 気づき・疑問：
  - LLM 呼び出しでは入力履歴やプロンプト長によってトークン数が変動するため，利用回数だけでなく 1 回あたりの入出力トークン数とタイムアウト・利用上限をあわせて見積もる必要がある．

### 実装 の記録

- 変更したところと理由：simplechat/lambda/index.py の inferenceConfig.maxTokensを512から128へ 1 か所変更した．指定モデル（us.amazon.nova-lite-v1:0）を維持したまま，出力トークン上限を絞ったときの応答の止まり方やトークン数・停止理由の変化を確認するため．

- plan の差分（最後の行と、変わるリソース）：terraform plan -out=day7.tfplanでaws_lambda_function.chatの更新対象を確認し，想定外の削除・置換がないことを確かめたうえでterraform apply day7.tfplanを実行した．

- 変更の前後の結果（同じ質問での違い）：質問「ハロハロ」送信時，maxTokens:512（更新前）では具材やまとめまで最後まで出力されstopReason: "end_turn"（outputTokens:364）だったのに対し，maxTokens:128では箇条書きの途中で出力が止まり，stopReason: "max_tokens"・outputTokens: 128（inputTokens:5，totalTokens: 133）となった．

- 戻し方と、戻した結果：simplechat/lambda/index.pyのmaxTokensを512に書き戻して保存し，terraform plan -out=day7.tfplanとterraform apply day7.tfplan を再実行して元の構成へ戻した．再適用後に質問「ハロハロ」を送信し，最後まで全文が出力されること，および CloudWatch Logs上も"maxTokens": 512・"stopReason": "end_turn"（outputTokens: 283）に復帰していることを確認した．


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
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-XXXXXXXXXXXX-us-east-1 を削除しました。
