# 第9回 解答

<!-- 宿題の結果を書きます。演習で試した質問や変更も、そのまま含めてかまいません。 -->

## 使った環境

- 使った環境：open-quri（Codespaces）
- 使ったモデル：model=gemini-3.5-flash-lite 

## 質問と判定

<!-- 必要なだけ行を足します。 -->

| # | 質問 | 判定（○・△・×） | 一言メモ |
|---|---|---|---|
| 1 | 宿題の締め切りはいつまでですか？|⚪︎ | 質問にない言葉への言い換えを交えてkeyword_searchを3回実施|
| 2 | 第8回の宿題はどれか1つできれば完了になりますか？|⚪︎ |問題なし |
| 3 | 演習用のブランチを作り直したい時のコマンドを教えて|△ |区別せずに書いた |

- 原因がありそうなところ（一言）：システムプロンプト
- 失敗の分類と件数：区別せずに書く。1件。

## 変更と前後の比較

<!-- 実装・発展で書きます。基礎でも、演習の STEP 3 を行ったときは書いてかまいません。 -->

- 変えた 1 か所：If only partial or indirect evidence exists in the materials, hedge your answer and separate the
material-grounded part from the general-knowledge supplement.の後にこの文言「Even when the materials support most of
the answer, label any step, command, or recommendation that does not appear in the retrieved materials as a
general-knowledge supplement.」を足す。
- 比べた質問：TreeとGraphはどう使い分ければ良いですか？
- 変更前の回答（要点）とトレースの `prompt=`：Tree（木構造） と Graph（グラフ構造） の使い分けについては、解きたい質問の性質やデータの
関係性、および許容できる時間・費用（コスト）の観点から以下のように選びます。prompt=e8bc154203bc
- 変更後の回答（要点）とトレースの `prompt=`：講義内容に基づくと、**Tree（木構造）とGraph（グラフ構造・GraphRAG）**は、情報の持ち方や検索の
アプローチ、向いている質問の性質によって以下のように使い分けます。prompt=657aa0594389
- 違い（変わらなかった場合も、そのまま書く）：講義資料の範囲で説明するようになった。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装
- 仮説：原因はシステムプロンプト。補足と分ける指示は「部分的な根拠しかない時」だけのため、資料が見つかると補足部分まで資料として書くから
- 結果：変更内容が失敗の補正（資料にないことは資料と区別して書く）に効いたので採用する。
- 気づき・疑問：システムプロンプトの変更だけでも出力内容に大きな影響を与えることを理解した。