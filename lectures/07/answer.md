# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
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
      + source_code_hash               = "brxEawySDbKyPxuBaYHMWxOTTst568fAsfmeVyulcu0="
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
- STEP 4 の `cloudfront_distribution_id`："E6JNAXDCR2004"

- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
HTTP/2 401 

- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-03T12:44:27.187Z
Processing message: こんばんは
2026-12-03T12:44:27.187Z
Using model: us.amazon.nova-lite-v1:0
2026-12-03T12:44:27.225Z
Calling Bedrock invoke_model API with payload: {"messages": [{"role": "user", "content": [{"text": "こんばんは"}]}], "inferenceConfig": {"maxTokens": 512, "stopSequences": [], "temperature": 0.7, "topP": 0.9}}
2026-12-03T12:44:30.358Z
This account cannot use Bedrock yet: ThrottlingException
2026-12-03T12:44:30.358Z
Switching to the shared Bedrock role (temporary, for lecture 7): arn:aws:iam::801829805030:role/simplechat-shared-bedrock
2026-12-03T12:44:31.716Z
Bedrock response: {"output": {"message": {"content": [{"text": "こんばんは！お元気そうですね。今日は何か特別なことを計画していますか、それともリラックスして過ごす予定ですか？何かお手伝いできることがあれば教
```

- 気づき・疑問：
気づき：ログイン前の API 呼び出しは HTTP/2 401 となり、認証が必要なことを確認した。
私のアカウントの Bedrock は ThrottlingException になったが、アプリでは Lambda が共有 Bedrock に切り替えて回答を返した。
疑問：共有 Bedrock の枠も混雑した場合、アプリはどのようなエラーを返し、利用者にはどのように再試行を案内するのがよいか。


## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：実装
- やったこと：index.pyのハイパラメータ変更。具体的にはtemplatureを0.7から1.0に修正。
- 基礎の記録（動作・公開範囲・構成・月額試算）：
動作：許可したメールアドレス以外ではログインできないようアクセス制御している。出力時間は５～１０秒程度。
公開範囲：許可したメールアドレスのみ
構成：ブラウザ → CloudFront / API Gateway → Cognito認証 → Lambda → Bedrock
## 利用料金の試算（1,000トークンあたり）

### 前提条件
* **入力トークン量：** 60 トークン
* **出力トークン量：** 120 トークン
* **入力料金単価：** 0.002 USD / 1,000トークン
* **出力料金単価：** 0.006 USD / 1,000トークン
* **利用頻度：** 1日 30回 × 30日（月間 900回）

---

### 計算内訳

#### 1. 1回あたりの料金
* **入力料金：** 60 ÷ 1,000 × 0.002 USD ＝ `0.00012 USD`
* **出力料金：** 120 ÷ 1,000 × 0.006 USD ＝ `0.00072 USD`
* **1回の合計：** 0.00012 ＋ 0.00072 ＝ **`0.00084 USD`**

#### 2. 1日あたり（30回）の料金
* 0.00084 USD × 30回 ＝ **`0.0252 USD`**

#### 3. 1ヶ月あたり（30日）の料金
* 0.0252 USD × 30日 ＝ **`0.756 USD`**

---

### 試算結果まとめ

| 期間・単位 | 利用回数 | 料金（USD） | 日本円換算目安（1ドル＝150円） |
| :--- | :---: | :---: | :---: |
| **1回あたり** | 1回 | 0.00084 USD | 約 0.13 円 |
| **1日あたり** | 30回 | 0.0252 USD | 約 3.78 円 |
| **1ヶ月あたり（30日）** | 900回 | **0.756 USD** | **約 113 円** |

## 入力 お好み焼きの歴史について語ってください

## 出力
お好み焼きは、日本料理の一つで、特に広島県を代表する郷土料理として知られています。その歴史は比較的近代的ですが、興味深い発展を遂げています。

### 起源と発展

#### 戦後の誕生

お好み焼きの起源は、第二次世界大戦後の食糧難の時代にさかのぼります。戦後の広島は、食糧が不足しており、人々は安価で栄養価の高い食事を作る必要がありました。1945年、広島市の紙屋町で、戦災で焼け野原となった場所に、何人かの商売人が屋台を出し始めました。当時、卵、小麦粉、キャベツなどの安価な食材を使い、鉄板で焼いて販売するようになったのが、お好み焼きの起源の一つとされています。

#### 戦後の食文化

戦後の混乱期に、お好み焼きは、家庭でも手軽に作れる料理として人気を集めました。戦前から存在した「もんじゃ焼き」や「大判焼き」といった類似の料理と融合し、現在のお好み焼きの形になっていきました。

### 広島と大阪のお好み焼き

#### 広島風お好み焼き

広島風お好み焼きは、生地に鶏の卵を入れて焼き、キャベツなどの具材を加え、最後に青のりを振りかけるというスタイルです。もちもちした生地が特徴で、具材は基本的にキャベツのみです。

#### 大阪風お好み焼き

一方、大阪風お好み焼きは、より厚焼きの生地に様々な具材を混ぜ込み、焼き上げるスタイルです。具材は豚肉、エビ、タコ、ネギ、チーズなど多岐にわたります。

### 現代の人気

現代では、お好み焼きは日本のみならず、世界中で親しまれる料理となりました。特に広島県では、お好み焼きをテーマにしたイベントやフェスティバルも開催され、観光客を引き付けています。また、広島県外の各地にも、広島風お好み

- AI ツールを使った箇所と、自分で確かめた範囲：
　templatureの変更のみ行ったため、AI ツールを使った箇所はなし。

- 気づき・疑問：templatureが0.3変わるだけで、出力が暴走することを確認できた（広島風お好み焼きと大阪風お好み焼きの混同）

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：
生成の設定を変える : `simplechat/lambda/index.py` の `temperature`　0.7　→　1.0
変更理由 多様な出力結果を得るため

- plan の差分（最後の行と、変わるリソース）：
最後の行
Plan: 0 to add, 1 to change, 0 to destroy.
変わるリソース
  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
      ~ last_modified                  = "2026-12-05T06:07:35.718+0000" -> (known after apply)
      ~ source_code_hash               = "brxEawySDbKyPxuBaYHMWxOTTst568fAsfmeVyulcu0=" -> "cYLdnyRCcwQTnr6g+G1VZ8d0o8DpBWa19W+Ga4ZaU+g="
        tags                           = {}
    }


- 実装の記録（動作・公開範囲・構成・月額試算）：
動作：許可したメールアドレス以外ではログインできないようアクセス制御している。出力時間は５～１０秒程度。
公開範囲：許可したメールアドレスのみ
構成：ブラウザ → CloudFront / API Gateway → Cognito認証 → Lambda → Bedrock
## 利用料金の試算（1,000トークンあたり）

### 前提条件
* **入力トークン量：** 228 トークン
* **出力トークン量：** 131 トークン
* **入力料金単価：** 0.002 USD / 1,000トークン
* **出力料金単価：** 0.006 USD / 1,000トークン
* **利用頻度：** 1日 30回 × 30日（月間 900回）

---

### 計算内訳

#### 1. 1回あたりの料金
* **入力料金：** 228 ÷ 1,000 × 0.002 USD ＝ `0.000456 USD`
* **出力料金：** 131 ÷ 1,000 × 0.006 USD ＝ `0.000786 USD`
* **1回の合計：** 0.000456 ＋ 0.000786 ＝ **`0.001242 USD`**

#### 2. 1日あたり（30回）の料金
* 0.001242 USD × 30回 ＝ **`0.03726 USD`**

#### 3. 1ヶ月あたり（30日）の料金
* 0.03726 USD × 30日 ＝ **`1.1178 USD`**

---

### 試算結果まとめ

| 期間・単位 | 利用回数 | 料金（USD） | 日本円換算目安（1ドル＝150円） |
| :--- | :---: | :---: | :---: |
| **1回あたり** | 1回 | 0.001242 USD | 約 0.19 円 |
| **1日あたり** | 30回 | 0.03726 USD | 約 5.59 円 |
| **1ヶ月あたり（30日）** | 900回 | **1.1178 USD** | **約 168 円** |

- 変更の前後の結果（同じ質問での違い）：
（出力の多様性により、真逆の説明が発生）
お好み焼きについて熱く語ってもらったところ、以下の出力では、
広島風を「生地に具材をたっぷり混ぜる（実際は大阪風）」とし、
大阪風を「具材が層になっていて、その上に麺（実際は広島風）」となってしまった。

## 入力（再掲） お好み焼きの歴史について語ってください

## 出力

お好み焼きは、日本における代表的な街の食べ物の一つであり、その歴史は明治時代後期から大正時代にかけての広島県広島市に遡ります。

### 起源と発展

1. **戦前の起源**

お好み焼きの起源は、戦前まで遡ります。最初はお好み焼きという呼び方はなく、「焼きそば」や「もんじゃ焼き」と呼ばれていた時期がありました。当時、広島では大量の小麦粉と卵が生産されており、これらを原材料として、屋台や路上で安価に提供される軽食として広まっていました。

2. **戦時中の普及**

第二次世界大戦中、食料品が不足していた時代、小麦粉が比較的手に入りやすかったことから、小麦粉を主原料とした食べ物が兵士や一般の人々の間で広まっていきました。この時期、お好み焼きは戦火の中でも食べられる手軽な食事として、ますます人気を集めました。

3. **戦後の多様化**

戦後、お好み焼きは「お好み焼き」として独立した食べ物としての位置を確立し、様々な具材を組み合わせる「お好み焼き」と、もんじゃ焼きと呼ばれる生地が薄くて柔らかいタイプに分かれていきました。広島では、「もんじゃ焼き」という呼び名が現在でも使われています。

### 地域の特徴

- **広島風お好み焼き**

広島風お好み焼きは、もちもちした生地にキャベツなどの野菜や豚肉、麩などの具材をたっぷりと混ぜ、サツマイモ粉などの隠し味を使って焼き上げます。特有の半熟卵をトッピングして、マヨネーズやソースをかけるのが特徴です。

- **大阪風お好み焼き**

大阪風お好み焼きは、具材が層になっていて、一番下にお好みの具材、その上に麺（キャベツなど）の層、そして最後に卵を溶いて焼きます。大阪では「もんじゃ焼き」よりも「お好み焼き」という呼び
- 戻し方と、戻した結果：
　戻し方：index.pyのtemplatureを1.0→0.7にして、terraform planを実行。実行結果は次の通りで、source_code_hashが元に戻った。
  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
      ~ last_modified                  = "2026-12-05T06:40:58.000+0000" -> (known after apply)
      ~ source_code_hash               = "cYLdnyRCcwQTnr6g+G1VZ8d0o8DpBWa19W+Ga4ZaU+g=" -> "brxEawySDbKyPxuBaYHMWxOTTst568fAsfmeVyulcu0="
        tags                           = {}
        # (30 unchanged attributes hidden)

        # (4 unchanged blocks hidden)
    }

Plan: 0 to add, 1 to change, 0 to destroy.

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
