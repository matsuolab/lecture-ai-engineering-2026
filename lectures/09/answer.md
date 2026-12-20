# 第9回 解答

<!-- 宿題の結果を書きます。演習で試した質問や変更も、そのまま含めてかまいません。 -->

## 使った環境

- 使った環境：open-quri（Codespaces） 
- 使ったモデル（open-quri のとき。トレースの `[versions]` の `model=`）：gpt-5.6-luna

## 質問と判定

<!-- 必要なだけ行を足します。 -->

| # | 質問 | 判定（○・△・×） | 一言メモ |
|---|---|---|---|
| 1 |第７回の宿題は？ |▲ |明確ではない |
| 2 |第６回の要点は？ |▲ |ややぼやけている |
| 3 |トレースとは？ |○ |正しい |

- 原因がありそうなところ（一言）：宿題の内容、要点をより絞ること
- 失敗の分類と件数：不明瞭で漠然としている：2件

## 変更と前後の比較

<!-- 実装・発展で書きます。基礎でも、演習の STEP 3 を行ったときは書いてかまいません。 -->

- 変えた 1 か所：_ANSWER_RULES = (
    "You are an educational assistant. Answer students' questions carefully.\n"
    "Always end your answer with one short quiz question to check the student's understanding.\n"
    ...

- 比べた質問：第７回の要点は？
- 変更前の回答（要点）とトレースの `prompt=`：_ANSWER_RULES = (
- 変更後の回答（要点）とトレースの `prompt=`：_ANSWER_RULES = (
    "You are an educational assistant. Answer students' questions carefully.\n"
    "Always end your answer with one short quiz question to check the student's understanding.\n"
    ...

- 違い（変わらなかった場合も、そのまま書く）：問題が追加されたこと

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- 結果（発展は、秒数かトークン数の前後も）：２種類の失敗に分類された：1.回答にまとまりがない、2.教材にない内容を答えてしまう
- 気づき・疑問：10問だと失敗の分類が困難である。
