# 第8回 解答

## 演習


- STEP 1〜3 の判定（合格／不合格）：

STEP 1：未判定
理由：段階0は35件すべて通過したが、段階1でGemini APIの503が繰り返し発生し、
3件すべての判定および最終判定を取得できなかった。

STEP 2, 3：合格
理由：段階0は35件すべて通過。段階1は3件すべて通過し、終了コードも0。

- STEP 2 で不合格になった原因（run の比較とトレースから分かったこと）：

Compareの画面からparameterに以下の違いが見つかった。

| 項目 | STEP 1 | STEP 2 |
| --- | --- | --- |
| git_dirty | False | True |
| model_version | 空欄 | gemini-3.5-flash-lite

Metricsについては、STEP 1の方がすべてNaNになっていた。


- 気づき・疑問：git diffで変更を確認したが、STEP 2ではすべて合格という結果になった点を疑問に感じている。

## 宿題


- 取り組んだレベル：実装
- やったこと：app/gate.py に "cited_pages_retrieved" を追加。app/gate.py の CHECK_NAMES に、表示名 "出典のページ" を追加。
- 結果：退行のケースは合格。p52の引用では'cited_pages_retrieved': True、p99では'cited_pages_retrieved': Falseと表示された。
- 気づき・疑問：講義の回とページ数をタプルにして検査を自動で行うことができることを学べた。
