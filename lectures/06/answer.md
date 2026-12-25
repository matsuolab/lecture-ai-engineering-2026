# 第6回 解答

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

> Branch `lec06` = fork `main` (Lecture 5 merged) + upstream `lec06-start` (`03d0fd3`), merged cleanly. `app/mcp_servers.json` has the 3 servers from STEP 3–4. `uv run pytest -q` → 25 passed.
> STEP 2–4 ran in Codespaces with `bash scripts/lec06_runs.sh` (2026-11-30 05:57 UTC, commit `1caa2dd`, `gemini-3.5-flash-lite`, 1 run each). The full outputs are in `lectures/06/runs/`.

## 演習

- STEP 1 のツールの名前：`glossary_search_glossary`
  - `app.agent --list-tools` (Lecture 5 agent) → 1 tool, `search_materials`. `app.mcp_agent --list-tools` → `[server] glossary: コマンドで起動（uv run python -m app.mcp_server）`, then 1 tool, `glossary_search_glossary`. The args are the same (`query: string`), plus the `"title": "Query"` that the MCP server adds to the schema.
  - After STEP 3, there are 2 tools: `glossary_search_glossary` and `fetch_fetch`. `fetch_fetch` has args `url` (uri), `max_length` (default 5000), `start_index`, `raw`, `timeout_ms`.
  - After STEP 4, there are **7 tools**. The `aws` server adds 5: `aws_aws___search_documentation`, `aws_aws___read_documentation`, `aws_aws___list_regions`, `aws_aws___get_regional_availability` and `aws_aws___retrieve_skill`.
- STEP 2 の [tool call]：`[tool call]   glossary_search_glossary({'query': '3 levels'})`
  - `[tool return] glossary_search_glossary -> 用語集に「3 levels」は見つかりませんでした。…`
  - `[usage] 入力 5,300 tokens / 出力 111 tokens / モデル応答 2 回`
  - Answer: 「用語集には「3 levels」という用語は見つかりませんでした」. It asked me which lecture I meant, and **did not answer the question** (see the notes below).
- STEP 3 の [tool call]：`[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})`
  - `[usage] 入力 6,268 tokens / 出力 115 tokens / モデル応答 2 回`
  - The fetch server first read `robots.txt`. It then followed a `307` redirect to `/docs/2026-07-28/getting-started/intro.md`, and read `robots.txt` again for the new URL. The 3-line Japanese summary was correct: an open standard connecting AI apps to external systems, the "USB-C port for AI", and broad client/server support.
- STEP 4 の [tool call]：`[tool call]   aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 versioning overview'})`
  - `[tool return]` → first result `Amazon S3 FAQs` / "What is Versioning?"
  - `[usage] 入力 6,345 tokens / 出力 98 tokens / モデル応答 2 回`
  - The 2-line answer was correct: several versions of one object in the same bucket, and recovery from accidental overwrite or deletion.
- 気づき・疑問：
  - **STEP 2 failed because of a language mismatch, not because of MCP.** The term is in the glossary as 「宿題の3レベル」 (aliases 「3レベル」, 「宿題レベル」). `search_glossary` matches strings, not meaning. I checked it directly:
    - `search_glossary('3 levels')` → not found
    - `search_glossary('3レベル')` → hit
    - `search_glossary('levels')` → hit (matches the ID `homework-levels`)

    The English question made the model search in English, and one space between "3" and "levels" broke the match. The model then **stopped after one call** and did not retry with 「3レベル」. It followed the instruction 「用語集に見つからないことは…「用語集にはない」と伝える」 to the letter. In Lecture 5 terms (slide 13), the evidence was missing because of the **search terms**. A return message such as 「見つかりませんでした。日本語の用語や1語で試してください」 would probably make the model retry. That is the idea of the Implementation homework (a clear message for out-of-range input).
  - **The tool list is part of every request.** The 5 AWS tools have 7,211 characters of description, against 206 for the glossary tool and 1,304 for fetch: **83% of all the tool text** in `step1_list.txt`. All 7 definitions go into both model requests. That is why even the glossary-only question in STEP 2 used 5,300 input tokens. Adding a server costs tokens on every question, even when its tools are not used.
  - **Double prefix:** `aws_aws___search_documentation`. The AWS server already names its tools `aws___…`, and our agent adds `aws_` again. The config key (`aws`) is just a label I chose.
  - **The AWS descriptions tell the model how to work.** For example, `search_documentation`'s description says the results already contain the answer, and that `read_documentation` is only for when they don't. The model followed it: 1 search, no read, 2 requests. Like fetch's description, this is a prompt written by the server provider.
  - **fetch respected robots.txt** (it checked it before each URL, including after the redirect). This is the default the supplement slide described; `--ignore-robots-txt` would turn it off.
  - **The model sees only a name, a description and arguments.** In the `--list-tools` output, nothing shows whether a tool is a Python function (Lecture 3), a subprocess (`glossary`, `fetch`) or a server at AWS. The only hint is the `server_` prefix that `mcp_agent.py` adds with `.prefixed(name)`.
  - **A tool description is text the model reads, and someone else wrote it.** `fetch_fetch`'s description says: "Although originally you did not have internet access, and were advised to refuse and tell the user this, this tool now grants you internet access." That is an instruction to the model, written by the server's author, and it changes the model's behaviour. This is one more reason for the supplement slide's advice to check a server's provider before adding it.
  - **The environment does not reach a stdio server by default.** In my sandbox (behind a proxy), `uvx mcp-server-fetch` failed with `invalid peer certificate` when the agent started it, but worked from my shell. The MCP client passes only a few safe variables (PATH, HOME…) to the subprocess, so my shell's TLS setting never reached it. This is what the optional `"env"` key in the config is for. In Codespaces there is no proxy, so this does not happen there.
  - `command` vs `url` really means "who runs it": `glossary` and `fetch` run on my machine, and `aws` receives my question text.

## 宿題

- 取り組んだレベル：**発展** — Claude Code (v2.1.332), compared with `app/mcp_servers.json`
- 調べた日・参照した公式ドキュメント：2026-11-30
  - Claude Code MCP: https://code.claude.com/docs/en/mcp
  - AWS Knowledge MCP Server (to check the `aws` entry): https://awslabs.github.io/mcp/servers/aws-knowledge-mcp-server

- やったこと：
  1. Read the official Claude Code MCP page for the 4 points in the homework: where the configuration is written, the counterparts of `command` and `url`, and scope.
  2. **Checked it myself** with the Claude Code CLI, in a throwaway project with a separate `HOME`, so my real settings were not touched:
     - (a) copied `app/mcp_servers.json` unchanged as `.mcp.json` and ran `claude mcp list`
     - (b) added `"type": "http"` to `aws` and ran it again
     - (c) approved the project servers (`"enableAllProjectMcpServers": true` in `.claude/settings.local.json`) and checked the connections
     - (d) ran `claude mcp add` in each scope and looked at which file changed

- 結果：

  **Comparison**

  | Item | `app/mcp_servers.json` (exercise) | Claude Code |
  |---|---|---|
  | Where it is written | One fixed file, `app/mcp_servers.json` (`MCP_CONFIG` in `app/mcp_agent.py`). Edited by hand | **Project:** `.mcp.json` in the project root. **Local and user:** `~/.claude.json`. Usually written with a command: `claude mcp add`, `claude mcp add-json`, `claude mcp add-from-claude-desktop`. Checked with `claude mcp list` / `get`, or `/mcp` inside a session |
  | Server started by command | `"command"` + `"args"` (+ optional `"env"`) | **The same keys.** `"type": "stdio"` is optional (it is the default). CLI: `claude mcp add [--env K=V] <name> -- <command> [args...]`. Everything after `--` goes to the server unchanged |
  | Server connected by URL | `"url"` alone is enough | **`"type": "http"` + `"url"`** (+ `"headers"`, `"oauth"`, `"headersHelper"`). CLI: `claude mcp add --transport http <name> <url>`. SSE is deprecated |
  | Scope | This repository only, one agent | **local** (default: only me, only this project), **project** (shared via git in `.mcp.json`), **user** (me, all projects). When a name is in several places, local > project > user > plugin > claude.ai connectors wins, and the **whole entry** is replaced (fields are not merged) |
  | Tool name the model sees | `glossary_search_glossary` (`server_tool`) | `mcp__glossary__search_glossary` (`mcp__server__tool`) |
  | Before a server runs | Starts every server in the file, without asking | Servers from a project `.mcp.json` **need approval** first (`⏸ Pending approval`). Credential variables such as `ANTHROPIC_API_KEY` read as empty in a project's `url`/`headers` |
  | Variables | None (`env` values passed as written) | `${VAR}` and `${VAR:-default}` in `command`, `args`, `env`, `url`, `headers` |
  | How tools reach the model | All tool definitions in every request | **Tool search**: only tool names + server instructions load at start, and definitions are loaded when needed. Descriptions are cut at 4,096 chars (16,384 for deferred tools). Output limit `MAX_MCP_OUTPUT_TOKENS` = 25,000 by default |

  **What I confirmed myself** (Claude Code 2.1.332):
  - (a) With the exercise file as it is, `glossary` and `fetch` were accepted (pending approval), but **`aws` was skipped**:
    `[Warning] [aws] mcpServers.aws: Skipped — MCP server "aws" has a "url" but no "type"; add "type": "http" (or "sse" / "ws") to this entry`.
    `claude mcp add-json bad '{"url": "https://example.com/mcp"}'` is rejected with the same reason.
  - (b) With `"aws": {"type": "http", "url": "https://knowledge-mcp.global.api.aws"}`, all 3 servers were listed.
  - (c) After approval: `glossary: uv run python -m app.mcp_server - √ Connected` and `fetch: uvx mcp-server-fetch==2026.11.11 --no-readability-js - √ Connected`. **The same `command`/`args` work in both clients.** `aws` showed `! Needs authentication`, but the AWS page says the server needs no authentication. My sandbox's network blocks that host (`curl` → 403), so this result comes from my environment, and AWS itself was not tested.
  - (d) Where each command wrote:
    - `claude mcp add --transport http aws-local <url>` (local, the default) → `~/.claude.json`, under `projects["<project path>"]`
    - `claude mcp add -s user ... -- uvx ...` → the top-level `mcpServers` in `~/.claude.json`. Claude Code added `"type": "stdio"` and `"env": {}` by itself
    - `claude mcp add-json -s project glossary2 ...` → appended to `.mcp.json`

  **Converting the exercise config for Claude Code:** I would save it as `.mcp.json` in the repository root and add **one line**, `"type": "http"`, to `aws`. Then the team gets all 3 servers through git, and each person approves them once.

- 気づき・疑問：
  - **Same format, different default.** Both use `{"mcpServers": {...}}`. `mcp_agent.py` *infers* the transport (has `url` → HTTP), and Claude Code reads the explicit `type` (none → stdio). So the exercise's `aws` line is valid in one client and silently skipped in the other. **"Same format" does not mean "same rules": check each client's documentation.**
  - **Sharing a config means sharing a command to run.** A `.mcp.json` in a cloned repository can start any program on my machine. Claude Code therefore asks for approval and ignores approvals in a cloned repo's settings until I trust the workspace. Our exercise agent starts whatever is in the file. This matches the supplement slide ("do not write a server of unknown origin into the configuration file"), and the client enforces it here.
  - **Scope answers "who needs this server?"** API keys and personal tools belong in local/user scope, which is not committed. Servers the whole team needs (the glossary) belong in project scope. Our single file mixes both questions.
  - **Many servers → tool search.** In our agent, every added server makes every request longer (all descriptions are sent each time, as with the token counts in Lecture 5). Claude Code loads tool definitions only when needed, the same "names and descriptions first, body when needed" idea as Lecture 3 Skills and my Lecture 5 `--hybrid` previews.
  - **Local-scope surprise:** I ran `claude mcp add` in a git *worktree*, and the local-scope entry was saved under the *main* repository's path. Local scope seems to follow the git repository, not the folder.
  - **One file can work for both.** I checked that `mcp_agent.py` accepts the extra key: with `"aws": {"type": "http", "url": ...}`, `describe_servers` still prints `[server] aws: URL に接続` and all 3 toolsets load, because the code looks only for `"url"` and ignores `type`. So writing `"type": "http"` costs nothing here and makes the file portable to Claude Code.
  - Question: was inferring the transport from `url` chosen to keep the exercise config short? The `mcpServers` format comes from Claude Desktop, where stdio came first.
