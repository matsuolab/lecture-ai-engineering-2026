# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：search_glossary
- STEP 2 の [tool call]：   glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：   glossary_search_glossary({'query': 'Model Context Protocol'})
- STEP 4 の [tool call]：[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
モデルに見えているツール: 1 個

[glossary_search_glossary]
  講座の用語集から用語を検索し、定義と、どの回で扱うかを返す。
  
  AIエンジニアリングの用語や、この講座（AIE2026）に固有の言葉について
  答える前に使うこと。query には調べたい用語を1つだけ入れる（例: "LoRA"）。
  引数: {"query": {"title": "Query", "type": "string"}}

- 気づき・疑問：サーバーと繋がってないような気がします。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：get_lecture_summaryのツールを追加で公開した
- 結果：ちゃんと追加したツールが呼び出すことを確認した。
- 気づき・疑問：ツールの呼び出され方は、書き込んだ順番になっていた
