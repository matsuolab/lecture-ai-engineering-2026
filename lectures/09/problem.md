# 第9回 演習・宿題：open-quri を動かし、システムプロンプトを 1 か所変えて比べる

## この回のゴール

第9回の講義で扱った改善の 4 段階（回答を集めて分類する、原因の仮説を立てる、最小の変更を 1 つ決める、変更前後を比較する）を、自分の手で小さく一巡します。できるようになることは 4 つです。

- open-quri を手元のパソコンか Codespaces で起動し、質問に回答が返ることを確かめる
- ターミナルのトレースを読み、回答のもとになったチャンクを読む
- システムプロンプトを 1 か所だけ変える
- 同じ質問を送り、変更の前後を比べる

open-quri は講座の質問対応チャットボット Quri をもとに公開しているリポジトリです（[matsuolab/open-quri](https://github.com/matsuolab/open-quri)）。演習では open-quri を、自分の手元のパソコンか GitHub Codespaces で動かします。手元で環境を作れる人は、手元で動かすほうが演習も宿題も安定して進められます。演習は提出しません。提出するのは宿題だけで、これまでの回と同じく、この講座リポジトリの fork に `lectures/09/answer.md` を書いて PR を出します。演習で試した質問や変更は、宿題にそのまま使えます。

回答を作るモデルは、OpenAI か Gemini のどちらかを選びます。Quri（quri.omnicamp.us）は OpenAI のモデルで動いているので、API の利用料がかかってもよければ、OpenAI を使います。無料の範囲で済ませたいときは、第1回で登録した Gemini API のキーを使います。

## 第9回で使うもの

動かすのは open-quri、宿題で提出するのはこの講座リポジトリの `answer.md` です。

| 使うもの | 場所 | 役割 |
|---|---|---|
| open-quri | 手元のパソコン、または自分の fork の Codespace | 質問に回答するエージェントと画面 |
| 教材のインデックス | `apps/demo-api/data/index.sqlite`（open-quri） | 検索の対象。配布した zip を展開して置きます |
| トレース | `pnpm dev` のターミナルと、`apps/demo-api/data/traces.jsonl`（open-quri） | 質問ごとの検索・チャンク・根拠の記録 |
| システムプロンプト | `packages/chat-core/src/quri_chat_core/infrastructure/pydantic_ai_engine.py` の `_ANSWER_RULES`（open-quri） | 回答の書き方を決めている文。STEP 3 で変えます |
| 提出ファイル | [lectures/09/answer.md](answer.md)（この講座リポジトリ） | 宿題の結果を書きます |

教材のインデックスは Quri（quri.omnicamp.us）の講座 aie-2026 から、第1〜8回と講座共通の資料（日本語版）を取り出したものです。教材そのものは open-quri のリポジトリには入っていません。インデックスの zip は受講生だけが見られる次の場所に置いてあります。

- インデックスの置き場所（Google Drive）：https://drive.google.com/drive/folders/1kOOZ3clEJuBNbzxcH8nkg7p2XpcSaYO

| zip | 使うとき |
|---|---|
| `aie-index-openai.zip` | OpenAI API のキーで動かすとき（Quri と同じく OpenAI のモデルを使う。利用料がかかる） |
| `aie-index-gemini.zip` | Gemini API のキーで動かすとき（第1回で登録したキーを使い、無料の範囲で済ませる） |

## 演習（40分）

準備から STEP 4 までを、約 38 分で行います。

### 準備：open-quri を動かす環境を用意する（約5分）

手元のパソコンで動かす（準備 A）か、Codespaces で動かす（準備 B）かを選びます。手元で環境を作れる人には準備 A をおすすめします。Codespaces のように停止の手間や無料枠の時間を気にせず、宿題でも同じ環境を使い続けられます。

第1回の Gemini API キーを覚えていなくても、GitHub の Codespaces Secrets に登録済みなら再発行は不要です。その場合は準備 B を選び、既存の `GEMINI_API_KEY` を使います。

#### 準備 A：手元のパソコンで動かす

講義の前に済ませておくと、演習の時間を STEP 1 から使えます。手順は macOS で確かめています。Windows では WSL の中で同じ手順を行います。

1. 次の 3 つを入れます。すでに入っている場合は、バージョンを確かめます
   - Node.js 24（`node -v` で `v24` と出ること）
   - pnpm 10（Node.js に付いている corepack で、`corepack enable` を実行すると使えます）
   - [uv](https://docs.astral.sh/uv/getting-started/installation/) 0.12.10 以降（`uv --version` で確かめます。Python 3.13 は uv が自動で用意します）
2. open-quri を取得し、依存を入れます

```bash
git clone https://github.com/matsuolab/open-quri.git
cd open-quri
pnpm install --frozen-lockfile --filter 'learning-app...'
uv sync --frozen --package quri-demo-api
```

3. 設定の例を写して、`apps/demo-api/.env` を作ります

```bash
cp apps/demo-api/.env.example apps/demo-api/.env
```

4. `apps/demo-api/.env` をエディターで開き、使うモデルに合わせて書き換えて保存します。`.env` は commit されないようになっています
   - OpenAI：`OPENAI_API_KEY=` のあとに OpenAI API のキーを入れます。`ANSWER_AGENT_MODEL_NAME` が `gpt-5.6-luna` になっているかを確かめ、違っていれば書き換えます
   - Gemini：先頭の 3 行（`LLM_PROVIDER=openai` から `ANSWER_AGENT_MODEL_NAME=` の行まで）を、下の 3 行に置き換えます。`...` には、第1回で発行した Gemini API のキーを入れます。キーを覚えておく必要はありません。この `.env` に一度保存すれば、次回から再入力せずに使えます

```text
LLM_PROVIDER=gemini
GEMINI_API_KEY=...
ANSWER_AGENT_MODEL_NAME=gemini-3.5-flash-lite
```

この例は準備 A（手元のパソコン）用です。`...` は実際のキーに置き換える必要があります。キーを手元で確認できない場合は、この例を使わず準備 B（Codespaces）を選んでください。Codespaces では、下の準備 B にある2行だけを `.env` に書きます。

5. 上の Google Drive から、使うモデルに合わせた zip をダウンロードし、`apps/demo-api/` に展開します。下は OpenAI の例です。Gemini なら `aie-index-gemini.zip` にします。ダウンロードした場所に合わせて、zip のパスを書き換えます

```bash
unzip ~/Downloads/aie-index-openai.zip -d apps/demo-api
```

`apps/demo-api/data/index.sqlite` ができれば準備は完了です。STEP 1 に進みます。

#### 準備 B：Codespaces で動かす

Codespace の作成には数分かかります。説明の間に作り始めてください。

1. [matsuolab/open-quri](https://github.com/matsuolab/open-quri) を開き、右上の **Fork** で自分のアカウントに fork します
2. GitHub の [Settings → Codespaces](https://github.com/settings/codespaces) の「Secrets」で、キーを登録します。どちらも「Repository access」に、いま作った open-quri の fork を選びます。キーの値はコードやコミットには書きません
   - OpenAI：New secret で `OPENAI_API_KEY`（OpenAI API のキー）と `ANSWER_AGENT_MODEL_NAME`（値は `gpt-5.6-luna`）の 2 つを登録します
   - Gemini：第1回に登録した `GEMINI_API_KEY` の編集を開き、「Repository access」に fork を足して保存します。登録済みのキーを使うので、値を覚えたり入力し直したりする必要はありません
3. open-quri の fork のページで、**Code → Codespaces → Create codespace on main** を押します。ブラウザに VS Code が開き、続けて依存のインストールが走ります。ターミナルにプロンプトが戻るまで待ちます
4. Gemini を使う場合だけ、左のエクスプローラーで `apps/demo-api/` に `.env` というファイルを作り、次の 2 行を書いて保存します（`.env` は commit されないようになっています）。OpenAI の場合は、この手順は要りません

```text
LLM_PROVIDER=gemini
ANSWER_AGENT_MODEL_NAME=gemini-3.5-flash-lite
```

5. 上の Google Drive から、使うモデルに合わせた zip をダウンロードし、左のエクスプローラーの `apps/demo-api/` にドラッグ＆ドロップします。ターミナルで次を実行して展開します。下は OpenAI の例です。Gemini なら `aie-index-gemini.zip` にします

```bash
cd apps/demo-api && unzip aie-index-openai.zip && cd ../..
```

`apps/demo-api/data/index.sqlite` ができれば準備は完了です。

- 手順 2 を、Codespace を作ったあとに行った場合は、Codespace の停止と再開が要ります（画面左下の「Codespaces」→「Stop Current Codespace」、そのあと fork のページから開き直します）
- Gemini で `.env` を書かないと、`LLM_PROVIDER` が既定の `openai` のままになり、OpenAI のキーを探して「モックモード」で起動します
- zip と `LLM_PROVIDER` が合っていないと、起動時に「埋め込みモデルが一致しない」というエラーで止まります

### STEP 1：起動して、質問を 1 つ送る（約10分）

ゴール：画面から質問を送り、回答が返る

1. ターミナルで `pnpm dev` を実行します。「demo-api (http://localhost:8001, LLM_PROVIDER=openai) と learning-app を起動します...」のように出れば（Gemini なら `LLM_PROVIDER=gemini`）、正しく起動しています
2. ブラウザで画面を開きます。手元で動かしている場合は http://localhost:5173 を開きます。Codespaces の場合は、「ポート」タブから 5173 番を開きます（自動で開くこともあります）
3. 教材について質問を 1 つ送り、回答が返ることを確かめます
4. `pnpm dev` のターミナルに出た `--- trace ---` から `--- end trace ---` までを読みます

トレースの主な行は次のとおりです。第3・5・6回に `--trace` で見たものと同じ 4 つ（質問、検索、返ったチャンク、回答と引用）に、根拠の記録が加わっています。

| 行 | 何が書かれているか |
|---|---|
| `[question]` | 送った質問 |
| `[tool call]` | 検索の呼び出しと、検索に渡した言葉（`query`） |
| `[tool return]` | 返ったチャンクの件数と、1 件ずつの ID・資料名・検索の種類・スコア・本文の抜き出し |
| `[answer basis]` | モデルが申告した回答の種類（資料に基づく `grounded` など）と、根拠にしたチャンクの数。採用されなかった ID はその理由 |
| `[citations]` | 画面に引用元として出した資料 |
| `[answer]` | 回答の字数、かかった秒数、トークン数 |
| `[versions]` | モデル名と、システムプロンプトのハッシュ（`prompt=`） |

同じ内容は `apps/demo-api/data/traces.jsonl` にも、1 回の質問ごとに 1 行で残ります。

### STEP 2：質問を 3 つ送り、一言メモを書く（約9分）

ゴール：3 問それぞれに、○・△・× と一言メモがついている

1. 教材を見れば、自分で答えを確かめられる質問を 3 つ作ります
2. 1 問ずつ送り、回答を読んで ○・△・× をつけます
3. トレースを読みます。答えに必要なチャンクが返っているか、根拠の記録で外された ID がないかを見ます
4. どこに原因がありそうかを一言で、手元にメモします

質問の例です。観点を変えて作ります。

| 観点 | 質問の例 |
|---|---|
| 手順やコマンドを聞く | 演習用のブランチを作り直したいときのコマンドは？ |
| 回をまたぐ | 第3回と第5回の演習の違いは？ |
| 数字や期限を聞く | 宿題の締切はいつまで？ |
| 条件がつく | どの場合に宿題が完了になる？ |

- 全部 ○ でもかまいません。そのときは、なぜ答えられたかを、チャンクから書きます
- 手順やコマンドを聞いた質問は、STEP 3 で使います

### STEP 3：システムプロンプトを 1 か所変えて、同じ質問を送る（約10分）

ゴール：変更の前と後で、同じ質問の回答が 2 つ手元にある

1. エディターで、open-quri の次のファイルを開きます。`_ANSWER_RULES` が、回答の書き方を決めているシステムプロンプトです。Codespaces では `pnpm dev` とは別のターミナルで `code` に続けてこのパスを入力すると開けます

```text
packages/chat-core/src/quri_chat_core/infrastructure/pydantic_ai_engine.py
```

2. `"If only partial or indirect evidence exists in the materials, hedge your answer "` の次の行は、`"and separate the material-grounded part from the general-knowledge supplement.\n"` です。この行の `supplement.` と `\n"` のあいだに、半角の空白を 1 つ入れてから、下の 1 文を 1 行で足します。引用符（`"`）の外に出さないでください。保存すると、demo-api は自動で起動し直します

```text
Even when the materials support most of the answer, label any step, command, or recommendation that does not appear in the retrieved materials as a general-knowledge supplement.
```

（訳：教材が回答の大部分を支えている場合でも、検索で返った教材にない手順・コマンド・推奨は、一般知識による補足だと明記する）

3. 画面で新しいスレッドを作り、STEP 2 の 1 問をそのまま送ります。STEP 2 で「チャンクにないことが混ざっている」とメモした 1 問を選びます。なければ、手順やコマンドを聞いた 1 問を選びます
4. 変更前と変更後の回答を比べます。トレースの `[versions]` の `prompt=` が変わっていることも確かめます

- 新しいスレッドで送るのは、前の会話が回答に影響しないようにするためです
- 変わらなかった、印が付きすぎて読みにくくなった、も結果です。そのまま書きます

### STEP 4：open-quri を止める（約4分）

ゴール：演習の結果が手元に残り、open-quri（Codespaces なら Codespace も）が止まっている

1. 送った質問と判定、一言メモ、STEP 3 の変更前後の回答とトレースの `prompt=` を、手元のメモに残します。宿題の `answer.md` にそのまま使えます
2. STEP 3 でファイルを変えた場合は、元に戻して保存します
3. `pnpm dev` のターミナルで **Ctrl+C** を押して止めます。Codespaces の場合は、続けて画面左下の「Codespaces」→「Stop Current Codespace」で停止します

演習は提出しません。終わらなかった STEP は、宿題の時間に続けてかまいません。

### うまくいかないとき

解決しないときは、チャットで症状と表示されたメッセージを知らせてください。

| 症状 | 対処 |
|---|---|
| Codespace の作成が終わらない | ページを再読み込みします。だめなら作り直します |
| 「モックモード」で起動した（手元） | `apps/demo-api/.env` の `LLM_PROVIDER`・キー（`OPENAI_API_KEY` か `GEMINI_API_KEY`）・`ANSWER_AGENT_MODEL_NAME` と、インデックスの場所（`apps/demo-api/data/index.sqlite`）を確かめます。`uv --version` が 0.12.10 より古いときも、モックモードになります。`uv self update` で更新します |
| 「モックモード」で起動した（Codespaces） | 登録した secret の Repository access に open-quri の fork が入っているか、Gemini なら `apps/demo-api/.env` の `LLM_PROVIDER`、インデックスの場所（`apps/demo-api/data/index.sqlite`）を確かめます。secret を直したときは、Codespace を停止して開き直します |
| 起動時に「埋め込みモデルが一致しない」と出る | zip と `LLM_PROVIDER` が合っていません。Gemini なら `aie-index-gemini.zip`、OpenAI なら `aie-index-openai.zip` を使います |
| 5173 番の画面が開かない | `pnpm dev` が動いているかを見ます。Codespaces では「ポート」タブの転送も見ます |
| `pnpm install` で Node.js のバージョンが合わないと出る | `node -v` が `v24` かを確かめます。nvm などを使っている場合は、open-quri のフォルダで `nvm use` を実行します（`.nvmrc` に 24 と書いてあります） |
| エラーになる（429・503） | 429 は回数制限（Gemini の無料枠など）、503 は混雑です。1 分待ってから送り直します。503 が続くときは時間をおきます |
| STEP 3 のあと、回答が返らなくなった | ターミナルのエラーを見ます。足した 1 文が引用符の内側にあるかを確かめ、直して保存します |
| システムプロンプトを変えても回答が変わらない | トレースの `prompt=` を見ます。変わっていなければ、ファイルが保存されているかを確かめます |
| ターミナルにトレースが出ない | `.env` に `QURI_TRACE=0` と書いていないかを確かめ、起動し直します |

## 宿題（どれか1つで完了）

基礎・実装・発展の 3 つのレベルから 1 つを選びます。どれか 1 つに取り組めば完了です。

| レベル | 内容 |
|---|---|
| 基礎 | 評価用の質問を 10 問以上作り、回答を ○・△・× で判定して、失敗を分類して数えます |
| 実装 | 基礎を 20 問以上で行い、取り組む分類を選んで、その事例をまとめて読んで仮説を書きます。1 か所変えて、ケース 2 問で前後を比べます |
| 発展 | 品質を保ったまま、速く・安くします。基礎を 20 問以上で行い、1 か所変えて、× を増やさずに秒数かトークン数が減ったかを、全問で比べます |

演習のあと、同じ環境で続けると二度手間になりません。演習と同じ open-quri とモデルで続けるときは、STEP 2 で送った 3 問と一言メモを宿題の問数に含めてかまいません。STEP 3 の変更と前後の比較も、実装・発展の 1 か所の変更として使えます。

Gemini の無料枠では 1 分に 2 問ほどのペースで送ります。日を分けてもかまいません（1 日の上限は毎日戻ります）。エラーになった質問はトレースが残らないので、送り直します。

### 基礎の進め方

基礎は変更を入れずに「回答を集めて分類する」までです。

1. 評価用の質問を 10 問以上作ります。自分で教材を開いて、答えを確かめられる質問にします
2. 1 問ずつ送り、○・△・× で判定します
3. トレースを読み、一言メモを書きます。Quri（quri.omnicamp.us）ではトレースが見られないので、回答と引用元から分かることを書きます
4. メモをまとめて分類を作り、分類ごとの件数を数えます

- 基礎だけなら、Quri（quri.omnicamp.us）で行ってもかまいません。実装・発展まで進むなら、基礎から open-quri で行います（モデル・インデックス・システムプロンプトが違う環境の結果は、前後として比べられません）
- 問数は多いほど、分類ごとの件数を比べやすくなります

### 実装の進め方

実装は仮説を立てて「1 か所変えて比べる」までです。

1. 基礎を open-quri で 20 問以上行い、件数と深刻さを見て、取り組む分類を 1 つ選びます
2. その分類の事例をすべて読み、原因の仮説を、どの工程で起きているか（検索・返ったチャンク・回答など）と、その根拠で書きます
3. 仮説に合う変更を 1 か所だけ入れます（システムプロンプト、検索の設定など）。仮説に合うなら、演習の STEP 3 と同じ変更でもかまいません
4. 選んだ分類の事例から 1 問と、○ だった 1 問を、変更後にもう一度送り、前後を比べます

- ○ だった 1 問も比べるのは、変更でほかの質問の回答が悪くならないかを確かめるためです

### 発展の進め方

発展は品質を保ったまま、回答を速く・安くします。環境は open-quri です。

1. 基礎を open-quri で 20 問以上行い、変更前の判定とトレースをそろえます
2. 次のどれか 1 か所だけを変えます：より安いモデルに変える／検索で返すチャンクの件数を減らす／システムプロンプトを短くする
3. 全問を変更後にもう一度送り、○・△・× の件数と、トレースの秒数・トークン数（入力・出力）を前後で比べます
4. × を増やさずに、秒数かトークン数が減ったかを書きます。減ったが × も増えた、も結果として書きます

秒数とトークン数は、`apps/demo-api/data/traces.jsonl` から `jq` で合計できます。

```bash
jq -s '{"件数": length, "秒数": (map(.elapsed_s) | add), "入力トークン": (map(.usage.input_tokens) | add), "出力トークン": (map(.usage.output_tokens) | add)}' apps/demo-api/data/traces.jsonl
```

- 変更の前と後を分けて数えるには、変更の前に `traces.jsonl` を別の名前に写しておき、空にしてから送り直します
- 1 か所だけ変える決まりは、実装と同じです。モデルと件数を同時に変えると、どちらが効いたか分かりません

### 宿題の提出

1. この講座リポジトリの fork で、Sync fork → Update branch を押し、これまでの回と同じように Codespaces を開きます。ターミナルで次を実行して、`lec09` ブランチを作ります

```bash
git switch main
git pull --no-rebase
git switch -c lec09
```

2. `lectures/09/answer.md` に、使った環境とモデル、質問と判定、失敗の分類と件数を書きます。実装・発展では「変更と前後の比較」も書きます。最後の「宿題」欄に、取り組んだレベル、仮説（実装・発展）、結果、気づき・疑問を書きます
3. commit と push をして、GitHub で `lec09` から自分の fork の `main` への PR を作ります。base repository が自分の fork になっていることを確認します

```bash
git add -A
git commit -m "第9回 宿題"
git push -u origin lec09
```

- `git switch main` で止まるときは、前の回のブランチに変更が残っています。commit してから、もう一度実行します
- `a branch named 'lec09' already exists` と出るときは、`git switch lec09` で切り替えます

締切は原則として講義日から 1 週間です。AI ツールは使ってかまいません。自分で確かめたことを書いてください。

## 参考

- open-quri: https://github.com/matsuolab/open-quri
- Husain & Shankar (2026), Evals FAQ（エラー分析の進め方）: https://hamel.dev/blog/posts/evals-faq/
- OpenAI API のキー: https://platform.openai.com/api-keys
- Gemini API のレート制限: https://ai.google.dev/gemini-api/docs/rate-limits
- GitHub Codespaces のシークレット: https://docs.github.com/en/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-github-codespaces
