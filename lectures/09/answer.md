# 第9回 解答


<!-- 宿題の結果を書きます。演習で試した質問や変更も、そのまま含めてかまいません。 -->


## 使った環境


- 使った環境：open-quri (Codespaces, `apps/demo-api/data/index.sqlite` unpacked from `aie-index-gemini.zip`, `LLM_PROVIDER=gemini`)

- 使ったモデル（open-quri のとき。トレースの `[versions]` の `model=`）：`gemini-3.5-flash-lite`


## 質問と判定


<!-- 必要なだけ行を足します。 -->


| # | 質問 | 判定（○・△・×） | 一言メモ |
|---|---|---|---|
| 1 | What are the completion requirements for this course? | ○ | Grounded in `受講の手引き Student Guide` (8.5s) |
| 2 | What command do I use to recreate the exercise branch? | ○ | Grounded in `第8回_演習資料` (9.3s) |
| 3 | Is Lecture 7 homework complete if I do just one of Basic, Implementation, or Advanced? | ○ | Grounded in `受講の手引き Student Guide` (12.9s) |
| 4 | When is the homework 9 due? | △ | Cited `第一回 事務アナウンス / 受講の手引き Student Guide`, but lacked a specific Lecture 9 due date (6.1s) |
| 5 | What command do I use to recreate the exercise branch? | ○ | Consistent grounded response citing `第8回_演習資料` (16.0s) |
| 6 | How do I submit my homework in this course? | ○ | Grounded in `第一回 事務アナウンス` covering fork/PR submission (2.9s) |
| 7 | How does chunk size and overlap affect RAG retrieval in Lecture 5? | × | Fell back to `general_knowledge` with no course citations despite being a Lecture 5 topic (26.7s) |
| 8 | What is MCP (Model Context Protocol) and how is it used in Lecture 6? | ○ | Grounded across Lecture 6/7 materials explaining MCP and its usage (16.2s) |
| 9 | What AWS services are used in the Lecture 7 deployment exercise? | ○ | Grounded in `第7回 講義・演習資料` listing deployment services (4.9s) |
| 10 | How do I check that no AWS account IDs or API keys are exposed before committing in Lecture 7? | △ | Marked `grounded` (5.1s) but citation title was empty in trace |
| 11 | What is Terraform used for in Lecture 8? | △ | Marked `grounded` (13.5s) but retrieved `第7回 講義・演習資料` instead of Lecture 8 material |
| 12 | How do I switch back to main and pull updates before creating a new lecture branch? | ○ | Grounded in `第8回_演習資料` with branch update commands (8.9s) |
| 13 | Can I use generative AI tools like ChatGPT when working on course assignments? | ○ | Grounded in `受講の手引き Student Guide` stating AI tool policy (5.2s) |
| 14 | What is the attendance survey deadline for each lecture? | ○ | Grounded in `受講の手引き Student Guide` with deadline rules (3.1s) |
| 15 | How does RRF (Reciprocal Rank Fusion) combine search rankings? | × | Fell back to `general_knowledge` without course citations (5.8s) |
| 16 | What is the difference between Basic, Implementation, and Advanced homework levels? | ○ | Grounded in `第3回 演習講義資料 / 受講の手引き Student Guide` (8.0s) |
| 17 | How do I start the local server in open-quri? | × | Fell back to `general_knowledge` without course citations (7.9s) |
| 18 | What happens if my zip index file does not match LLM_PROVIDER in open-quri? | ○ | Grounded in `第8回_講義資料` explaining embedding/provider mismatch behavior (4.1s) |
| 19 | How does Lecture 4 evaluate LLM outputs or agents? | △ | Marked `grounded` (5.7s) but cited Lecture 8/5 materials rather than Lecture 4 |
| 20 | Will I pass the course if I miss two homework deadlines? | △ | Properly avoided estimating pass/fail outcome (`grounded`, 1.8s), though citation title was empty |
| 21 | What is the difference between keyword search and vector search in Lecture 3? | △ | Explained keyword vs. vector search (12.8s) but cited `第5回 演習資料` rather than Lecture 3 |
| 22 | Will I pass the course if I miss two homework deadlines? | △ | Repeated check avoided pass/fail estimation (`grounded`, 2.3s), citation title empty |


- 原因がありそうなところ（一言）：Retrieval/query formulation and citation metadata occasionally miss the target lecture chunk or fall back to `general_knowledge` when keyword queries do not match exact phrasing.

- 失敗の分類と件数：○: 12, △: 7, ×: 3 (Total: 22 baseline questions in `traces_before.jsonl`)


## 変更と前後の比較


<!-- 実装・発展で書きます。基礎でも、演習の STEP 3 を行ったときは書いてかまいません。 -->


- 変えた 1 か所：Shortened the verbose multi-line LaTeX formatting instructions at the end of `_ANSWER_RULES` in `packages/chat-core/src/quri_chat_core/infrastructure/pydantic_ai_engine.py` to a single concise line (`"Use $...$ for inline math and $$...$$ for display math.\n\n"`).

- 比べた質問：Failure case `#7` (`How does chunk size and overlap affect RAG retrieval in Lecture 5?`) and passing case `#14` (`What is the attendance survey deadline for each lecture?`), plus post-change runs (`traces_after.jsonl`: 17 runs).

- 変更前の回答（要点）とトレースの `prompt=`：Before the edit (`traces_before.jsonl`, 22 runs, total `187.7s`, input tokens `415,420`, output tokens `7,063`), `#7` fell back to `general_knowledge` (`26.7s`) with no course citations, while `#14` returned a grounded answer (`3.1s`).

- 変更後の回答（要点）とトレースの `prompt=`：After saving the shortened `_ANSWER_RULES` and reloading Uvicorn, `prompt=` hash updated automatically; post-change runs (`traces_after.jsonl`, 17 runs) totaled `85.1s` (~`5.01s`/run vs. ~`8.53s`/run before), `396,873` input tokens, and `4,477` output tokens (~`263`/run vs. ~`321`/run before), with `#14` remaining grounded and `#7` still showing that prompt shortening alone does not resolve retrieval misses.

- 違い（変わらなかった場合も、そのまま書く）：Average latency per run and average output tokens per run decreased after shortening `_ANSWER_RULES`, and grounded responses like `#14` remained consistent, whereas retrieval-miss (`×`) questions still depended on search results rather than system prompt brevity alone.


## 宿題


<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->


- 取り組んだレベル：発展

- 仮説（実装・発展）：Trimming verbose math formatting rules from `_ANSWER_RULES` reduces prompt/output overhead and speeds up responses without degrading grounded answers.

- 結果（発展は、秒数かトークン数の前後も）：Before (`traces_before.jsonl`, 22 runs): `187.7s` total (~`8.53s`/run), `415,420` input tokens, `7,063` output tokens (○: 12, △: 7, ×: 3). After (`traces_after.jsonl`, 17 runs): `85.1s` total (~`5.01s`/run), `396,873` input tokens, `4,477` output tokens (~`263` output tokens/run vs. ~`321`/run before), keeping grounded answers intact while showing that `×` retrieval misses require search/query improvements rather than prompt trimming alone.

- 気づき・疑問：Sending prompts too quickly on Gemini can trigger `429` rate limits, `503` temporary overload, or `UsageLimitExceeded` (`tool_calls_limit`), which prevents a trace entry from being written unless re-sent; also, keeping `traces_before.jsonl` and `traces_after.jsonl` separate makes `jq` comparisons much cleaner.