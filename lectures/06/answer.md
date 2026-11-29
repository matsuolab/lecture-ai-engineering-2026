# 第6回 解答
- STEP 1 のツールの名前：glossary_search_glossary
  - 第5回までのエージェント（`app.agent --list-tools`）では `search_materials` と `make_quiz` の2個。MCP 経由のエージェント（`app.mcp_agent --list-tools`）では、用語集サーバーの `glossary_search_glossary` の1個が見えた。名前の頭に、サーバー名（glossary）が付いている。
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
  - 入力 715 tokens / 出力 137 tokens / モデル応答 2回
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
  - 入力 2,179 tokens / 出力 134 tokens / モデル応答 2回
- STEP 4 の [tool call]：
  - aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要', 'topics': ['general']})
  - aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Using versioning in S3 buckets'})
  - 入力 11,153 tokens / 出力 130 tokens / モデル応答 3回
  - ツールの一覧は、glossary だけのとき 1個 → fetch を足して 2個 → aws を足して 7個 に増えた。エージェントのコードは変えず、`app/mcp_servers.json` を書き足しただけ。

### 気づき

- AWS を足した後に STEP 3 と同じ質問をすると、入力トークンが 2,179 → 9,964 に増え、モデル応答も 2回 → 3回 になった。AWS のツールの説明文は英語で長く、質問のたびにモデルへ送られるためだと考えられる。ツールは足すほど、使わない回にも費用がかかる。
- STEP 4 では、日本語の検索語で1回検索したあと、英語の検索語（'Using versioning in S3 buckets'）でもう一度検索していた。1回目は S3 のメタデータ照会の結果が上位に来ており、目的のページが見つからなかったので、モデルが自分で言い方を変えて探し直したように見える。
- fetch の説明文に「元々あなたはインターネットにつながっていなかったが、このツールでつながるようになった」という、モデルへの指示のような文があった。他の人が作ったサーバーの説明文は、そのままモデルに届く。足す前に提供元と中身を確かめる必要があると感じた。

## 宿題

- 取り組んだレベル：発展
- やったこと：
  - Claude Code の公式ドキュメント「Connect Claude Code to tools via MCP」で、MCP サーバーの設定方法を調べ、演習の `app/mcp_servers.json` と比べた。
  - 参照：https://code.claude.com/docs/en/mcp（2026-11-24 確認）
- 結果：

| 調べること | Claude Code | 演習（app/mcp_servers.json） |
|---|---|---|
| 設定を書く場所 | ① コマンド `claude mcp add` で登録する ② プロジェクト直下の `.mcp.json` に書く ③ ホームの `~/.claude.json`（コマンドで登録したものはここに入る） | リポジトリの `app/mcp_servers.json`（ファイル名と場所は、演習のアプリが決めたもの） |
| コマンドで起動する書き方（"command"） | `claude mcp add glossary -- uv run python -m app.mcp_server`（`--` の後ろが起動コマンド）。JSON なら `"command"` と `"args"` で、演習と同じ形 | `"command": "uv", "args": ["run", "python", "-m", "app.mcp_server"]` |
| URL で接続する書き方（"url"） | `claude mcp add --transport http aws https://knowledge-mcp.global.api.aws`。JSON なら `"type": "http"` と `"url"` を書く。**type を書かずに url だけ書くと設定エラー** | `"url": "https://knowledge-mcp.global.api.aws"` だけ |
| 有効になる範囲 | 3種類から選ぶ（`--scope`）。local（既定）：このプロジェクトだけ・自分だけ。project（`.mcp.json`）：このプロジェクトだけ・git で共有。user：自分のすべてのプロジェクト | このリポジトリだけ。ファイルを commit するので、fork した人とも共有される |

- 気づき・疑問：
  - 一番上の `"mcpServers"` と、`"command"`・`"args"` の書き方は演習とほぼ同じだった。演習の JSON は、よく使われている書き方に合わせて作られていると分かった。
  - 違いは URL の書き方。演習では `"url"` だけで接続先と判断していたが、Claude Code は `"type": "http"` が必要。演習の aws の行をそのまま `.mcp.json` に写すと動かない（ドキュメントの記述から。実際には試していない）。
  - Claude Code は「誰が使うか・どこで使うか」で範囲を選べる。自分だけの API キーを使うサーバーは local、チームで同じものを使うなら project、と使い分ける仕組みになっている。
  - `.mcp.json`（project）のサーバーは、初めて使うときに Claude Code が「使ってよいか」の承認を求める。他の人が書いた設定ファイルに、知らないサーバーが入っていることがあるため。講義・演習の「出所の分からないサーバーは足さない」という話を、ソフトの側でも仕組みにしている。
  - 演習では、AWS のサーバーを足しただけで、同じ質問の入力トークンが 2,179 → 9,964 に増えた。Claude Code は「ツール検索」が既定で有効になっていて、使えるツールが多いときに説明文を全部最初に送らない工夫がされているらしい。演習のエージェントに同じ工夫を入れたら、どれくらい減るか試してみたい。
  - Claude Code は、MCP ツールの出力を既定で 25,000 トークンまでに制限している（講義 Part 3 のスライドと一致）。
