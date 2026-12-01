# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：
  - aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要'})
  - aws_aws___search_documentation({'search_phrase': '"Versioning" site:docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html', 'topics': ['general']})
- 気づき・疑問：STEP 1 では用語集サーバーのツールが表示され、STEP 2〜4 では質問内容に応じて用語集・Web取得・AWSドキュメント検索のツールが呼び出された。サーバーごとに異なるツールを追加してエージェントから使えることを確認した。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：`app/mcp_server.py` に `server.tool()(tools.get_lecture_summary)` を追加し、エージェント側の設定やコードは変更せずにツール一覧と質問時の呼び出しを確認した。
- 結果：一覧に `glossary_get_lecture_summary` が追加された。「第2回では何を学びますか？」への回答で `glossary_get_lecture_summary({'lecture': 2})` が呼び出され、第2回の要点が返った。`uv run pytest -q` は 21 件すべて成功した。
- 気づき・疑問：サーバー側で既存関数をツールとして登録するだけで、エージェント本体を変えずにツールがモデルへ渡り、質問に応じて使われることを確認した。
