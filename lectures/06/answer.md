# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：[tool call]   glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：[tool call]   aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 バージョニング 概要'})
- 気づき・疑問：MCPサーバーごとにツール名へサーバー名が付くため、複数サーバーでもツールを区別できる。コマンド起動とURL接続の両方を試せた。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：app/mcp_server.py に get_lecture_summary を MCPツールとして公開した。
- 結果：一覧に glossary_get_lecture_summary が増え、「第2回では何を学びますか？」で呼び出された。uv run pytest -q は21件すべて成功した。
- 気づき・疑問：サーバー側にツールを1行追加するだけでエージェントから使える点が工夫しやすかった。ツール名や引数を一覧で確認できた一方、説明文がモデルの呼び出し判断にどう影響するかは難しかった。
