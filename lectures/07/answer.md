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

- STEP 4 の apply の最後の行：Apply complete! Resources: 0 added, 0 changed, 0 destroyed.
  （リソースは以前の apply で作成済みだったため 0 件。初回の apply では 36 件が作成されている）
- STEP 4 の `cloudfront_distribution_id`：E31TXI1HU9RNOB
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：* STEP 5 のログイン前の API の結果（curl の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：
2026-12-11T07:30:49.517000+00:00 2026/12/11/[$LATEST]c6ac4c3d6c0844e2a4844de1dba08b27 Using model: us.amazon.nova-lite-v1:0
2026-12-11T07:30:53.654000+00:00 2026/12/11/[$LATEST]c6ac4c3d6c0844e2a4844de1dba08b27 Bedrock response: {"output": {"message": {"content": [{"text": "私はオープンアシスタントというAIチャットボットです。特定の名前は持っていませんが、あなたが呼びやすい名前をお付けになるのも良いでしょう。例えば、「アシスタント」や「チャットボット」などの名前で呼んでいただいても構いません。何かお手伝いできることがあれば、いつでもお知らせください。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 7, "outputTokens": 77, "totalTokens": 84, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-11T07:30:53.656000+00:00 2026/12/11/[$LATEST]c6ac4c3d6c0844e2a4844de1dba08b27 REPORT RequestId: 35c12e2f-3836-4608-a6ba-15b52faa4bdb    Duration: 5976.50 ms    Billed Duration: 6426 ms        Memory Size: 128 MB    Max Memory Used: 92 MB  Init Duration: 448.88 ms

```text

```

- 気づき・疑問： - 気づき：terraform plan は「state と設定の差分」を出すため、apply 済みだと No changes になり、同じ設定でも状況によって結果が変わる。一時ワークスペース（空の state）で plan を作り直すと、既存のリソースに触れずに作成時の計画を確認できた。
  - 気づき：plan の画面出力にはアカウント ID やメールアドレスがそのまま出る。人に見せるときは terraform show と sed で伏せてから使う必要がある。
  - 気づき：ログインせずに API を呼ぶと、API Gateway の Cognito 認証が 401 を返す。Lambda は呼ばれずログにも残らないので、認証が手前で不正なアクセスを止めていることが分かった。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

# 宿題

- どこまで進んだか：基礎
- やったこと：
  - 実行先（アカウント・リージョン us-east-1・作業ロール）を確かめ、terraform plan で作られるもの（36 リソース、作成のみ）、公開範囲、権限を読んでから apply した
  - 公開 URL でログインし（仮パスワード → 新パスワード）、質問に回答が返ることを確かめた
  - ログインせずに API を呼ぶと 401 が返ることを、curl で確かめた
  - Lambda のログで、使ったモデル・トークン数・実行時間を確かめ、その値をもとに月額を試算した
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作：
    - ログイン後、質問に回答が返った（モデル：us.amazon.nova-lite-v1:0）
    - ログイン前の API 呼び出しは HTTP/2 401（UnauthorizedException）。Lambda は呼ばれず、ログにも出ない
    - 質問 1 回あたり：入力 7・出力 77 トークン。Lambda の実行は 5976.50 ms（課金は 6426 ms。初回のため初期化の 448.88 ms を含む）。メモリは 128 MB 中 92 MB を使用
  - 公開範囲：
    - インターネットに公開されるのは CloudFront の URL だけ。HTTP でのアクセスは HTTPS に転送される
    - S3 バケットはパブリックアクセスをすべてブロックしている。バケットポリシーで、この CloudFront（OAC）からの読み取りだけを許可している
    - API の POST /chat は Cognito の認証が必須。認証なしで通るのは OPTIONS（CORS の事前確認）だけ
    - Cognito でユーザーを作れるのは管理者だけで、自分でサインアップはできない。ログインできるのは allowed_emails のアドレスだけ
    - Lambda を呼べるのは API Gateway だけ。Lambda の権限は、Bedrock の呼び出し、共有ロールの引き受け、ログの書き込みだけ
  - 構成：
    - ブラウザ → CloudFront → S3（画面のファイル）
    - ブラウザ → Cognito（ログインしてトークンを受け取る）→ API Gateway（REST、Cognito で認証）→ Lambda（Python 3.14、128 MB、タイムアウト 30 秒）→ 共有ロール経由で Bedrock（Amazon Nova Lite）
    - Lambda のログは CloudWatch Logs に 7 日間残る。すべて us-east-1 に、Terraform で作成
  - 月額試算：
    - 仮定：自分 1 人が 1 日 20 回質問し、30 日で月 600 回。会話の履歴も一緒に送るので、1 回あたり入力 500・出力 200 トークンとする（実測は 7・77）。Lambda は 1 回 6 秒・128 MB。1 ドル = 150 円
    - Bedrock（Nova Lite。100 万トークンあたり入力 0.06 ドル・出力 0.24 ドル）：0.3M × 0.06 + 0.12M × 0.24 = 約 0.047 ドル
    - Lambda（1 GB 秒あたり 0.0000166667 ドル、100 万リクエストあたり 0.20 ドル）：600 × 6 秒 × 0.125 GB = 450 GB 秒 → 約 0.0076 ドル
    - API Gateway（REST、100 万リクエストあたり 3.50 ドル）：約 0.0021 ドル
    - Cognito：1 MAU。Essentials は 10,000 MAU まで無料なので 0 ドル（無料枠がなくても 0.015 ドル）
    - CloudFront・S3・CloudWatch Logs：やり取りは数 MB 程度で、合わせて 0.002 ドル未満
    - 合計：無料枠なしで約 0.07 ドル（約 11 円）/月。無料枠を使うと、ほぼ Bedrock の分だけで約 0.05 ドル（約 7 円）/月
    - すべて使った分だけの課金なので、使っていない間の固定費はほぼ 0。費用は質問の回数とトークン数にほぼ比例する
- AI ツールを使った箇所と、自分で確かめた範囲：
  - AI（Claude）を使った箇所：plan が No changes になった原因の切り分けと、一時ワークスペースで plan を作り直す方法、plan とログの伏せ字の確認、公開範囲の整理、料金の単価の検索と月額試算の計算、この記録の下書き
  - 自分で確かめた範囲：コマンドはすべて自分のターミナルで実行し、出力を自分の目で確かめた。ブラウザでのログインと回答、ログインなしで 401 になること、ログの 3 行も自分で確かめた。単価は AWS の公式の料金ページで確かめた
- 気づき・疑問：
  - 気づき：Lambda の実行時間（約 6 秒）の大半は Bedrock の応答待ちだが、待っている時間も Lambda の課金に入る
  - 気づき：使った分だけ課金される構成なので、使っていない間の費用はほぼ 0。費用の大半はモデルのトークン代で、会話が長くなるほど履歴の分だけ入力トークンが増える
  - 気づき：Bedrock は共有アカウントのロールを引き受けて呼んでいるので、モデルの料金は自分のアカウントではなく、共有アカウント側にかかると理解した
  - 疑問：API の CORS が Access-Control-Allow-Origin: * になっている。認証はあるが、CloudFront のドメインだけに絞るべきではないか
  - 疑問：Bedrock の呼び出し権限の Resource が "*" になっている。使うモデルだけに絞れないか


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
