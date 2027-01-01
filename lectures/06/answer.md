# 第6回 解答

## 演習

- STEP 1 のツールの名前：`glossary_search_glossary`
- STEP 2 の [tool call]：`glossary_search_glossary({'query': '3レベル'})`
- STEP 3 の [tool call]：`fetch_fetch({'url': 'https://modelcontextprotocol.io/'})`
- STEP 4 の [tool call]：
  - `aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 バージョニング'})`
  - `aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'What is versioning in Amazon S3'})`
- 気づき・疑問：設定ファイルに数行足すだけで、外部のツールも同じ形で使えた。STEP 4 では、モデルが日本語で検索したあと、英語で検索し直して答えていた。

## 宿題

- 取り組んだレベル：基礎 
- やったこと： サーバーを `uv run python -m app.mcp_server --http` で起動し、設定ファイルの `glossary` を `{"url": "http://127.0.0.1:8000/mcp"}` に替えて同じ質問をする。stdio と Streamable HTTP で、起動の仕方・プロセス・ポートがどう違うかを記録する。あわせて、ツールの docstring を書き換えると `--list-tools` と呼ばれ方がどう変わるかを比べる 
- 結果：docstringは、そのままツールの説明文としてモデルに渡される。検索する。 に縮めると、--list-tools の表示も同じように変わった。

一方、「LoRAとは何ですか？」では、呼ばれた回数も query も変わらなかった。
- 気づき・疑問：ツール名の search_glossary と引数名の query から用途を推測できたこと、質問が単純だったこと、ツールが1個で迷う相手がなかったことが理由として考えられる。
