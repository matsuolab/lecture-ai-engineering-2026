# 第8回 演習・宿題：変更を記録し、品質ゲートで止める

## この回のゴール

エージェントへの変更を測って記録し、品質が落ちる変更を止める仕組みを、自分で動かして確かめます。できるようになることは 3 つです。

- 1 回の評価を、条件（モデル・指示・参照データ・ツール・評価セットの版）と結果の組（run）として記録できる
- テストは通るのに品質が落ちる変更を、品質ゲートで止められることを確かめる
- 2 つの run とトレースを見比べて、何を変えたせいで、どこで落ちたのかを説明できる

演習は、自分の fork の GitHub Codespaces で行います。Gemini API のキーは、第1回で登録したものを使います。記録には MLflow を使います。MLflow は Codespaces の中で動くので、アカウントの登録は要りません。

## 品質ゲートとベースライン

品質ゲートは、基準を下回る変更を、マージ前に止める仕組みです。ゲートは「関門」という意味で、検査を通った変更だけを先へ進ませます。第8回の講義で扱った考え方です。演習では、`app/gate.py` を品質ゲートとして使います。以下では、短くゲートと呼びます。

ゲートは、安い検査から順に 2 つの段階を走らせ、落ちたらその段階で止めます。

| | 段階0 | 段階1 |
|---|---|---|
| すること | 既存のテストを実行し、ベースラインから変わったものを表示します | 退行ケース 3 件で回答を作り、ルールで判定します |
| LLM | 呼びません | 呼びます（1 件あたり、モデル応答 2〜3 回と検索） |
| 止める条件 | テストが 1 件でも失敗したとき | 退行ケースが 1 件でも不合格のとき |

段階1で使う退行ケースは、退行判定用のケースです。今のエージェントが正しく答えられる質問を使い、変更のあとに正しく答えられなくなったら、品質が下がった（退行した）と判断します。判定のルールは 4 つで、どれも LLM を呼ばずに、コードで判定します。

| ルール | 合格の条件 |
|---|---|
| 出典 | 回答に「第N回・PDF p.N」の形の出典がある |
| 検索 | `search_materials` を呼んでいる |
| 検索エラーなし | `search_materials` が error を返していない |
| 根拠の回 | 出典に、質問が対象とする回が含まれる |

変更で良くなったのか悪くなったのかは、比べる相手がないと判断できません。比べる基準になる結果を、ベースラインと呼びます（第4回の講義でも扱いました）。第8回では、変更を加える前のエージェントで、講師が退行ケースを 3 回まわした結果を、ベースラインとして `data/eval/lec08_baseline.json` に入れてあります。ゲートは、実行したときの条件と結果を、このベースラインと並べて表示します。

## 第8回で使うファイル

演習で書き換えるファイルは、`app/agent.py` の 1 つです。STEP 2 で 1 行消し、STEP 3 で元に戻します。

| ファイル | 何をするファイルか | 第8回ですること |
|---|---|---|
| [app/gate.py](../../app/gate.py) | 品質ゲートの本体です。結果を MLflow に run として記録します | コマンドで実行します（宿題の実装で書き足します） |
| [data/eval/lec08_regression.jsonl](../../data/eval/lec08_regression.jsonl) | 退行ケース（第1〜3回から 1 問ずつ、計 3 件）です | 読むだけです |
| [data/eval/lec08_gate.json](../../data/eval/lec08_gate.json) | ゲートの設定（評価セットの版、ルールの説明）です | 読むだけです |
| [data/eval/lec08_baseline.json](../../data/eval/lec08_baseline.json) | ベースライン（講師が 3 回測った条件と結果）です | 読むだけです |
| [app/agent.py](../../app/agent.py) | 第5回までの演習で使ってきたエージェントです | STEP 2 で 1 行消し、STEP 3 で元に戻します |
| [lectures/08/gate.yml](gate.yml) | GitHub Actions でゲートを走らせる設定の雛形です | 宿題の発展で使います |

## 演習（30分）

準備から STEP 4 までを、約 23 分で行います。

### 準備：lec08 ブランチを作る（約3分）

第8回の更新を自分の fork に取り込み、作業用の `lec08` ブランチを作ります。

1. 自分の fork のページで **Sync fork → Update branch** を押します。**Update branch** のボタンが出ない場合は、すでに最新です。特に対応は必要ありません
2. Codespaces のターミナルで、次のコマンドを上から順に実行します

```bash
git switch main
git pull --no-rebase
git switch -c lec08
uv sync --frozen
```

3. 次のコマンドで、MLflow を取得しておきます。初回は 40 秒ほどかかります（2 回目からはすぐに終わります）

```bash
uv run --with mlflow==3.18.0 python -c "import mlflow; print(mlflow.__version__)"
```

`3.18.0` と表示されれば準備は完了です。

- `git switch main` で止まるときは、前の回のブランチに変更が残っています。commit してから、もう一度実行します
- `a branch named 'lec08' already exists` と出るときは、`git switch lec08` で切り替えます
- `git pull --no-rebase` で `CONFLICT` と出るときは、`git merge --abort` で元に戻し、下の手順で始めます（自分の変更は消えません）

#### 前の回までの作業が終わっていない場合

第8回の開始時点（`lec08-start` タグ）から始めます。次のコマンドを上から順に実行します。

```bash
git fetch -f https://github.com/matsuolab/lecture-ai-engineering-2026.git tag lec08-start
git switch -c lec08 lec08-start
uv sync --frozen
```

Sync fork で衝突の表示が出た場合も、こちらで始めます。「Discard commits」は押しません（自分のコミットが消えます）。

### STEP 1：ゲートを通し、run として記録する（約6分）

ゴール：今のエージェントがゲートを通ることを確かめ、その記録を MLflow の画面で読む

1. 次のコマンドで、ゲートを実行します

```bash
uv run --with mlflow==3.18.0 python -m app.gate
```

表示の例です（回答の中身は毎回変わるので、秒数や回数は人によって違います）。

```text
[条件] モデル gemini-3.5-flash-lite ／ 指示 b922c00126d0 ／ 評価セット data/eval/lec08_regression.jsonl v1 ／ コミット 1a2b3c4
[段階0] テストを実行します（LLM を呼びません）
  28 passed in 5.43s
  ベースラインから変わったもの: なし（答えを決めるものは同じです。CI なら段階1を省けます）
[段階1] 退行ケース 3 件で回答を作り、ルールで判定します（LLM を呼びます）
  lec01-5steps   出典 ✓  検索 ✓  検索エラーなし ✓  根拠の回 ✓  → 合格（モデル応答 2 回・2.6 秒）
  lec02-lora     出典 ✓  検索 ✓  検索エラーなし ✓  根拠の回 ✓  → 合格（モデル応答 2 回・2.1 秒）
  lec03-loop     出典 ✓  検索 ✓  検索エラーなし ✓  根拠の回 ✓  → 合格（モデル応答 3 回・3.6 秒）
[集計]
  退行ケースの合格率: 1.00（ベースライン 1.00 ± 0.00）
  出典付与率: 1.00（ベースライン 1.00 ± 0.00）
  検索エラーの割合: 0.00（ベースライン 0.00）
  1回の質問のモデル応答: 2.33（ベースライン 2.33）
  1回の質問の時間: 平均 2.8 秒・中央値 2.6 秒・最大 3.6 秒（ベースライン 平均 2.6 秒）
[判定] 合格：退行ケースはすべて合格しました
[run] MLflow に記録しました（experiment: lec08-gate ／ run: 1a2b3c4）
```

- 最初の `[条件]` の行は、この run の条件です。`指示` の後ろの 12 文字は、指示文（`app/agent.py` の `INSTRUCTIONS`）の指紋（ハッシュ）です。指示文が 1 文字でも変われば、別の値になります
- 前の回の宿題で、指示文や検索の設定を変えた人は、「ベースラインから変わったもの」に `指示` や `参照データ` と出ます。そのまま進めてかまいません
- `28 passed` の数は、前の回の宿題でテストを足した人は多くなります

2. 記録を画面で見るために、MLflow のサーバーを起動します。サーバーは、起動したターミナルの中で動き続けるので、そのターミナルでは別のコマンドを打てなくなります。そこで、新しいターミナルを開いて起動します。ターミナルのパネルの右上にある **＋** を押すと、新しいターミナルが開きます。これまで使っていたターミナルは、そのまま残ります
3. 新しいターミナルで、次のコマンドを実行します

```bash
uv run --with mlflow==3.18.0 mlflow server --backend-store-uri sqlite:///.cache/mlflow/mlflow.db --port 5000
```

`Uvicorn running on http://127.0.0.1:5000` という行が出れば、起動しています。このあとのコマンドは、元のターミナルで実行します。ターミナルは、パネルの右側にある一覧で切り替えられます

4. サーバーが起動すると、画面の右下に、**ブラウザーで開く** というボタンの付いた通知が、少しの間だけ表示されます。押すと、ブラウザーの新しいタブで MLflow の画面が開きます。通知が消えてしまったときは、パネルの **ポート** タブを開き、ポート 5000 の行にマウスを合わせて、地球のアイコン（ブラウザーで開く）を押します
5. 実験の一覧から `lec08-gate` を開き、STEP 1 の run を選びます。条件（Parameters）と結果（Metrics）に、次の値があることを確かめます

| 種類 | 名前 | 中身 |
|---|---|---|
| 条件 | `model`、`model_version` | 指定したモデル名と、API が返した版付きのモデル名 |
| 条件 | `instructions_sha`、`tools_sha` | 指示文と、モデルに渡したツールの指紋 |
| 条件 | `index_sha`、`embedding_model`、`rag_top_k` | 検索に使う索引の指紋と、作ったときの設定 |
| 条件 | `eval_set`、`eval_set_sha`、`judge` | 評価セットの版と指紋、判定の方法 |
| 結果 | `pass_rate`、`citation_rate` | 退行ケースの合格率と、出典付与率 |
| 結果 | `requests_per_question`、`input_tokens`、`output_tokens` | 1 回の質問のモデル応答の回数と、トークン数 |
| 結果 | `latency_sec`、`latency_sec_median`、`latency_sec_max` | 1 回の質問の時間（平均・中央値・最大） |

6. STEP 2 で原因を調べるときに使うので、トレースの見方を確かめておきます。トレースは、1 回の回答の中身（モデルの呼び出し、検索、かかった時間）の記録です。トレースの一覧から 1 件を開くと、1 回の質問が次の順に記録されています

```text
Agent.run_sync          （エージェント全体）
  Agent.run
    GoogleModel.request （モデル応答 1 回目：検索を呼ぶと決める）
    search_materials    （検索。出力に "lecture" と "page" がある）
    GoogleModel.request （モデル応答 2 回目：回答を書く）
```

`search_materials` を選び、出力に、検索で取得したページの回（`"lecture"`）とページ番号（`"page"`）があることを確かめます。

### STEP 2：テストは通るのに品質が落ちる変更を、ゲートで止める（約8分）

ゴール：テストでは見つからない品質の低下を、段階1が止めることを確かめ、原因をトレースで突き止める

「指示文が長いので整理したい」として、出典の指示を消す変更が出された、という想定です。

1. `app/agent.py` を開き、`INSTRUCTIONS` の中から次の 1 行を消して保存します

```text
- 根拠ごとに「第N回・PDF p.N」を付ける。資料に記載された例・誤答・過去の仕様を区別する。
```

2. 消したのが 1 行だけであることを確かめてから、テストを実行します

```bash
git diff app/agent.py
uv run pytest -q
```

テストはすべて通ります。テストで使う TestModel は、決まった応答を返す偽のモデルなので、回答の出典がなくなったことは分かりません。

3. run の名前を付けて、ゲートを実行します。続けて `echo $?` で、ゲートの終了コードを表示します

```bash
uv run --with mlflow==3.18.0 python -m app.gate --name 出典の指示なし
echo $?
```

表示の例です。

```text
[条件] モデル gemini-3.5-flash-lite ／ 指示 f5b3ae3f5037 ／ 評価セット data/eval/lec08_regression.jsonl v1 ／ コミット 1a2b3c4（未コミットの変更あり）
[段階0] テストを実行します（LLM を呼びません）
  28 passed in 4.52s
  ベースラインから変わったもの: 指示（答えが変わりうるので、段階1で測る必要があります）
[段階1] 退行ケース 3 件で回答を作り、ルールで判定します（LLM を呼びます）
  lec01-5steps   出典 ✗  検索 ✓  検索エラーなし ✓  根拠の回 ✗  → 不合格（モデル応答 2 回・2.6 秒）
      回答の冒頭: 第1回資料によると、AIエンジニアリングにおける5つの工程は以下の通りです。…
  （lec02-lora と lec03-loop も同じように不合格になります）
[判定] 不合格：退行ケースのうち 3 件が不合格です。この変更はゲートで止まります
1
```

- 段階0は通り、「ベースラインから変わったもの」に `指示` と出ます。ゲートは、指示が変わったことには気づきますが、それで品質が落ちたかどうかは、段階1で回答を作るまで分かりません
- 最後の `1` は、ゲートの終了コードです。合格なら `0`、不合格なら `1` になります。CI は、この終了コードで PR を止めます

4. MLflow の画面で、STEP 1 の run と `出典の指示なし` の run の 2 つを選んで比べます。条件のうち値が違うものと、`citation_rate` の違いを確かめます
5. `出典の指示なし` の run のトレースを 1 件開き、`search_materials` の span の出力を見ます。検索の結果に、ページ番号（`"page"`）が含まれているかを確かめます

検索がページ番号を返しているのに、回答に出典がないなら、原因は検索ではなく、指示の変更です。トレースを見ると、原因がどの段にあるかを切り分けられます。

回答によっては、「講義資料第2回 p.52」のように、決めた形とは違う書き方でページ番号を書くことがあります。このルールは「第N回・PDF p.N」の形で判定するので、不合格になります。形は合っているが中身が違う、といった意味の誤りまで見るには、第4回の LLM による採点を使います。

### STEP 3：元に戻して、ゲートを通す（約3分）

ゴール：変更を取り消すと、ゲートの結果がベースラインに戻ることを確かめる

1. 消した行を元に戻し、差分がなくなったことを確かめます

```bash
git restore app/agent.py
git diff app/agent.py
```

`git diff` で何も表示されなければ、元に戻っています。

2. もう一度ゲートを実行します

```bash
uv run --with mlflow==3.18.0 python -m app.gate --name 元に戻した
```

「ベースラインから変わったもの: なし」と出て、合格に戻ることを確かめます。公開したあとに問題が見つかったときも、まず変更を取り消して良い状態に戻し、原因はそのあとで調べます。

### STEP 4：提出して、Codespaces を停止する（約3分）

ゴール：結果を `answer.md` に書いて PR を出し、MLflow と Codespaces を停止する

1. `lectures/08/answer.md` に、STEP 1〜3 の結果を書きます。書く例です

```text
- STEP 1〜3 の判定：STEP 1 は合格、STEP 2 は不合格（出典と根拠の回のルール）、STEP 3 は合格
- STEP 2 で不合格になった原因：2 つの run で値が違った条件は instructions_sha だけだった。検索の結果にはページ番号があったので、原因は出典の指示を消したこと
```

2. commit と push をします。MLflow の記録（`.cache/mlflow/`）は、commit されないようになっています

```bash
git add -A
git commit -m "第8回 演習"
git push -u origin lec08
```

3. GitHub で、`lec08` から自分の fork の `main` への PR を作ります。base repository が自分の fork になっていることを確認します
4. MLflow のサーバーを起動したターミナルに切り替えて **Ctrl+C** を押し、サーバーを止めます
5. 画面左下の「Codespaces」を押し、「Stop Current Codespace」を選びます

STEP 3 まで終わらなかった場合は、終わったところまでを書いて提出し、続きは同じブランチに push します。

### うまくいかないとき

解決しないときは、チャットで、症状と表示されたメッセージを知らせてください。

| 症状 | 対処 |
|---|---|
| 「レート制限に達しました」と出る | ゲートは 30 秒待って、自動で再実行します。それでも止まるときは、1 分ほど待ってから、同じコマンドをもう一度実行します |
| 「MLflow が見つからないので、記録しません」と出る | `uv run` のあとの `--with mlflow==3.18.0` が抜けています。付けて実行し直します |
| `Address already in use` と出て、MLflow の画面が起動しない | 前に起動した MLflow が残っています。そのターミナルで Ctrl+C を押すか、`pkill -f "mlflow server"` を実行してから起動し直します。止めずに試すなら、`--port 5001` で起動し、ポート タブで 5001 を開きます |
| ターミナルでコマンドを打っても反応しない | MLflow のサーバーを起動したターミナルで打っています。サーバーが動いている間は、そのターミナルはふさがっています。パネルの右側の一覧で、元のターミナルに切り替えます |
| MLflow の画面に run が出ない | 起動のコマンドに `--backend-store-uri sqlite:///.cache/mlflow/mlflow.db` が付いているか、リポジトリの一番上のフォルダで起動したかを確認します |
| `No module named app.gate` と出る | 第8回の更新が、まだ自分のブランチに入っていません。準備の手順で `main` を更新してから、`git switch lec08`、`git merge main` の順に実行します |
| 段階0で止まる（テストが失敗する） | 前の回の宿題で変えたコードが、テストに合っていない可能性があります。表示された失敗のテスト名を、チャットで知らせてください |
| STEP 1 や STEP 3 で、不合格のケースがある | 回答はモデルの出力なので、毎回少しずつ変わります。不合格のケースの「回答の冒頭」を見てから、もう一度実行します。続けて不合格になるときは、チャットで知らせてください |
| `GEMINI_API_KEY` が見つからないと出る | 第1回の手順で Codespaces secret を登録し、Codespaces を再起動します |

## 宿題（どれか1つで完了）

基礎・実装・発展の 3 つのレベルから 1 つを選びます。どれか 1 つに取り組めば完了です。

| レベル | 内容 |
|---|---|
| 基礎 | 予備のモデル（`gemini-3.1-flash-lite`）で同じゲートを 3 回まわし、ベースラインと比べます。障害のときの切り替え先として使えるかを、記録をもとに判断します。コードは書きません |
| 実装 | ゲートにルールを 1 つ足します。回答に書いた「第N回・PDF p.N」のページが、その質問で検索したページに本当に含まれているか（検索していないページを出典にしていないか）を確かめるルールです |
| 発展 | GitHub Actions で、PR を出すたびにゲートを自動で走らせます。わざと落ちる変更の PR を出し、PR の画面で止まることを確かめます |

### 基礎の進め方

モデルを替えるのは、環境変数 `AIE_MODEL` だけです。コードは変えません。

1. 予備のモデルで、ゲートを 3 回まわします

```bash
AIE_MODEL=gemini-3.1-flash-lite uv run --with mlflow==3.18.0 python -m app.gate --repeat 3 --name 予備モデル
```

2. 「ベースラインから変わったもの」に `モデル` と出ることを確かめます
3. `[集計]` の値とベースラインを比べます。MLflow の画面でも、ベースラインの条件の run（STEP 1 の run）と比べます
4. 切り替え先として使えるかを判断し、理由を書きます

比べるとよい値は、次のとおりです。

| 値 | 見るところ |
|---|---|
| 品質 | 退行ケースの合格率、出典付与率 |
| 速さ | `latency_sec`、`latency_sec_median`、`latency_sec_max`（1 回の質問の時間の平均・中央値・最大） |
| 使う量 | `requests_per_question`、`input_tokens`、`output_tokens` |
| 版 | `model_version`（API が返した版付きのモデル名） |

- API でのモデルの呼び出しに、何十秒もかかることがあります。1 件だけ極端に遅いと、平均は大きく引っ張られます。平均だけで判断せず、中央値と最大値も見ます
- レート制限は、モデルごとに数えられます。予備のモデルに切り替えると、元のモデルの上限とは別に使えます
- 3 回まわすと、9 回質問します。途中でレート制限に達したときは、ゲートが自動で待ってから続けます

### 実装の進め方

書き換えるのは `app/gate.py` の `check_answer` です。`check_answer` は、引数 `retrieved` で、検索で取得したページを `(回, ページ)` の集まりとして受け取ります（例：`{(2, 51), (2, 52)}`）。

1. `check_answer` の `TODO` の場所で、回答から「第N回・PDF p.N」の回とページを取り出します。1 つの出典に複数のページが書かれることもあります（例：「第2回・PDF p.51, p.52」）
2. 取り出したページが、すべて `retrieved` に含まれていれば合格とするルールを、返す辞書に足します（名前の例：`"cited_pages_retrieved"`）
3. 同じファイルの `CHECK_NAMES` に、表示に使う名前（例：`"出典のページ"`）を足します
4. 次のコマンドで、検索していないページを出典にした回答が不合格になることを確かめます。2 つ目の行（p.99）で、足したルールが `False` になれば合っています

```bash
uv run python -c "from app.gate import check_answer; print(check_answer('固定します（第2回・PDF p.52）', ['search_materials'], [], 2, {(2, 52)}))"
uv run python -c "from app.gate import check_answer; print(check_answer('固定します（第2回・PDF p.99）', ['search_materials'], [], 2, {(2, 52)}))"
```

5. ゲートを実行し、退行ケースが合格のままであることを確かめます

```bash
uv run --with mlflow==3.18.0 python -m app.gate --name ルールを追加
```

- ページを取り出すには、正規表現を使う方法があります。同じファイルの `CITATION` が、回を取り出す正規表現です
- このルールは、モデルが資料にないページ番号を作ってしまう誤りを、LLM を呼ばずに見つけるためのものです

### 発展の進め方

GitHub Actions の設定ファイルを fork に置き、PR を出すと、GitHub のサーバーでゲートが自動で走るようにします。公開リポジトリ（fork）の Actions は、無料で使えます。

1. **設定ファイルを置く**：GitHub の画面で、自分の fork を開き、ブランチを `lec08` に切り替えます。**Add file → Create new file** を押し、ファイル名に `.github/workflows/gate.yml` と入力します。中身に [lectures/08/gate.yml](gate.yml) の内容をすべて貼り付け、**Commit changes** で `lec08` に commit します
2. Codespaces で `git pull` を実行し、GitHub の画面で作ったファイルを取り込みます
3. **Actions が使えるかを確かめる**：fork の **Actions** タブを開きます。表示される画面によって、することが違います
   - 「Get started with GitHub Actions」と表示された場合は、問題なく Actions が動作します。特に対応は必要ありません。この画面のボタンは押さずに、次へ進みます（「set up a workflow yourself」を押すと、main に別の設定ファイルができてしまいます）
   - 「Workflows aren't being run on this forked repository」と表示された場合は、**I understand my workflows, go ahead and enable them** を押します
4. **API キーを登録する**：fork の **Settings → Secrets and variables → Actions → New repository secret** で、名前を `GEMINI_API_KEY`、値を第1回で発行したキーにして登録します。Codespaces の secret とは別に登録が必要です。登録しない場合は、段階0だけが走ります
5. **落ちる変更の PR を出す**：Codespaces で、`lec08` から新しいブランチを作り、STEP 2 と同じ 1 行を消して push します

```bash
git switch -c lec08-gate-test
# app/agent.py から STEP 2 と同じ 1 行を消して保存する
git add app/agent.py
git commit -m "出典の指示を消す（ゲートの確認用）"
git push -u origin lec08-gate-test
```

6. GitHub で、`lec08-gate-test` から自分の fork の `lec08` への PR を作ります。PR の画面の下に、品質ゲートの結果が出ます。数分待って、✗ になることを確かめます。**Details** を押すと、段階ごとの表示が見られます。PR は、自分の fork の中のブランチどうしで作ります（ほかの人の fork から出された PR には、secret が渡りません）
7. 同じブランチで、消した行を元に戻して push し、PR の結果が ✓ に変わることを確かめます。`git revert` は、直前の commit を打ち消す commit を作るコマンドです

```bash
git revert --no-edit HEAD
git push
```

8. 確かめ終わったら、この PR はマージせずに閉じます

answer.md に書くことの例は、次のとおりです。すべてを書く必要はありません。

| 書くことの例 | 書き方の例 |
|---|---|
| Actions の実行結果 | ✗ のときと ✓ のときの両方 |
| 段階0と段階1のそれぞれで、何が表示されたか | 段階0は通り、段階1で出典のルールが落ちた、など |
| このゲートを、変更する側が書き換えられないようにするには、何が必要か | `.github/workflows/` や `data/eval/` を書き換えた PR を、誰が承認するかを決める方法（GitHub のブランチ保護や CODEOWNERS）を調べる |

- PR を作って 1 分ほど待っても実行が出ないときは、**Settings → Actions → General** の「Actions permissions」で **Allow all actions and reusable workflows** が選ばれているかを確認して保存します。そのあと `git commit --allow-empty -m "Actions の再実行"` と `git push` で、もう一度走らせます
- Actions の画面の表示は、変わることがあります。見当たらないときは、GitHub の公式ドキュメントで確かめてください
- API キーは、Actions の実行の記録には `***` と表示され、中身は出ません

### 宿題の提出

演習と同じ `lectures/08/answer.md` の「宿題」欄に、取り組んだレベル、やったこと、結果、気づき・疑問を書き、同じ `lec08` ブランチに push します。AI ツールは使ってかまいません。自分で確かめたことを書いてください。

## 参考

- MLflow のトレース（Pydantic AI との連携）: https://mlflow.org/docs/latest/genai/tracing/integrations/listing/pydantic_ai/
- MLflow を自分で起動する: https://mlflow.org/docs/latest/self-hosting/
- Gemini API のレート制限: https://ai.google.dev/gemini-api/docs/rate-limits
- GitHub Actions: https://docs.github.com/en/actions
- GitHub Actions の secret: https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets
- CODEOWNERS: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
