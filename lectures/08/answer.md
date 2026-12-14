# 第8回 解答

## 演習

<!-- 終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1〜3 の判定（合格／不合格）：
  STEP1：合格
  STEP2：不合格
  STEP3：合格
- STEP 2 で不合格になった原因（run の比較とトレースから分かったこと）：
　app/agent.py の INSTRUCTIONS から ”- 根拠ごとに「第N回・PDF p.N」を付ける。資料に記載された例・誤答・過去の仕様を区別する。"を削除したことが原因．
　MLflowのrunの値が，以下のようになっていた．

　値,出典の指示なし,STEP1 のrun　　　　　　　　　　　　　　　
　citation_rate,0,1
　expected_lecture_rate,0,1
　pass_rate,0,1

  トレースで検索の出力を見ると，search_materialsのspanの出力には，回とページ番号が記載されていた．
　そのため，原因は検索ではなく，指示の変更であることが確定できた．
  "results":[
    {"page_id":"lec01-main-p034",
    　"document_id":"lec01-main",
    　"lecture":1,
    　...
    }
  ]
- 気づき・疑問：
　MLflowのrun実行後の値やトレースでの検索で，テストに不合格の場合の原因を分析できることがわかった．

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：モデルをgemini-3.1-flash-lightに変更して，ゲートを3回まわした．
- 結果：
　* parameterのmodelが，gemini-3.5-flash-lite から gemini-3.1-flash-lite に変更された．
　* 合格率・出典付与率はともに1.00で品質的には問題ない．
  * レイテンシの平均時間，中央値，最大時間が，gemini-3.5-flash-light では2.1秒，2.13秒，2.36秒であったのに対し，gemini-3.1-flash-lightでは，4.0秒，3.6秒，5.4秒となる．
  * output_tokensが，前者では598，後者では平均789であった．
  * 品質的には問題ないものの，レイテンシが1.9倍と遅くなるため，障害時の代替モデルとしては使えない．
- 気づき・疑問：
　* output_tokensがgemini-3.1-flash-lightで増えていたが，モデルの性能の低さに起因する問題かが疑問．