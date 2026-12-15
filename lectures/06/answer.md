# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：
- STEP 3 の [tool call]：
- STEP 4 の [tool call]：
- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：発展

- やったこと：
  - 普段使っている **Claude Code** を選び、公式ドキュメント「Connect Claude Code to tools via MCP」で MCP サーバーの設定方法を調べた
    - URL：https://code.claude.com/docs/en/mcp
    - 調べた日：2026-11-29（Claude Code v2.1.332）
  - 演習の `app/mcp_servers.json` に書いたサーバーを、実際に Claude Code に登録してみて、書き出される設定と動作を確かめた

    ```bash
    # コマンドで起動するサーバー（演習の glossary）
    claude mcp add --scope project glossary -- uv run python -m app.mcp_server
    # URL で接続するサーバー（演習の aws）
    claude mcp add --transport http --scope project aws https://knowledge-mcp.global.api.aws
    ```

- 結果：

  **4 つの観点での比較**

  | 調べること | 演習（`app/mcp_servers.json`） | Claude Code |
  |---|---|---|
  | 設定を書く場所 | `app/mcp_servers.json`。`app/mcp_agent.py` が起動時に読む | `claude mcp add` コマンドで登録する。保存先はスコープで変わる（下の「有効になる範囲」） |
  | コマンドで起動する書き方 | `"command"` と `"args"` | 同じく `"command"` と `"args"`。登録すると `"type": "stdio"` が付く。CLI では `--` の後ろに起動コマンドを書く（`--` より前は Claude Code 自身のオプション）。環境変数は `--env KEY=value` |
  | URL で接続する書き方 | `"url"` だけ | `"type": "http"` と `"url"` の **両方が必要**。CLI では `--transport http <名前> <URL>`。認証ヘッダーは `--header`、OAuth にも対応 |
  | 有効になる範囲 | このリポジトリのエージェント（`app/mcp_agent.py`）だけ | 3 つのスコープから選ぶ。local（既定）：そのプロジェクトだけ・自分だけ（`~/.claude.json`）／project：そのプロジェクトだけ・チームで共有（プロジェクト直下の `.mcp.json` を git で共有）／user：自分のすべてのプロジェクト（`~/.claude.json`） |

  **実際に登録して書き出された `.mcp.json`（project スコープ）**

  ```json
  {
    "mcpServers": {
      "glossary": {
        "type": "stdio",
        "command": "uv",
        "args": ["run", "python", "-m", "app.mcp_server"],
        "env": {}
      },
      "aws": {
        "type": "http",
        "url": "https://knowledge-mcp.global.api.aws"
      }
    }
  }
  ```

  - 外側の `"mcpServers"` というキーと、`command`／`args`／`url` の名前は演習と同じだった
  - 演習の書き方のまま `"url"` だけを渡すと、Claude Code はエラーになった
    `Invalid configuration: it has a "url" but no "type". Add "type": "http" (or "sse" / "ws").`
    （ドキュメントにも、`type` のない項目は stdio として読まれる、と書かれている）
  - `claude mcp list` では、local スコープで登録した glossary は `Connected` になった。project スコープ（`.mcp.json`）のサーバーは `Pending approval` と表示され、`claude` を起動して承認するまで使われなかった

- 気づき・疑問：
  - 演習のエージェントは `command` があれば起動、`url` があれば接続と、キーの有無で判断していた。Claude Code は `type` で明示させる。stdio・HTTP に加えて SSE・WebSocket もあるので、明示させる設計の方が誤りに気づきやすいと感じた
  - `.mcp.json` を git で共有できるのは便利だが、clone したリポジトリが勝手にサーバーを起動しないように、承認の手順が入っている。第6回で学んだ「出所の分からないサーバーは足さない」を、ツール側の仕組みで守っていると分かった
  - 逆方向も試した：Claude Code が書き出した glossary の項目（`"type": "stdio"` と `"env": {}` 付き）を `app/mcp_servers.json` に貼ると、演習のエージェントは `type` を無視して、そのまま glossary_search_glossary を一覧に出した（`--list-tools` で確認）。つまり「`type` を足した書き方」なら、両方で通用する
  - 疑問：Claude Code は同じ名前のサーバーが複数のスコープにあると、local → project → user の順で 1 つだけを使う（項目はマージしない）。チームで `.mcp.json` を共有したとき、個人の local 設定が気づかないうちに優先されて、挙動がずれることはないか
