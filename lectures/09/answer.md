# 第9回 解答

## 使った環境

- 使った環境：open-quri（手元のパソコン）, Ubuntu on Windows via WSL
- 使ったモデル（open-quri のとき。トレースの `[versions]` の `model=`）：`gemini-3.5-flash-lite`
- I used a new chat for each question and kept the model and index fixed. Q1–Q10 were my Basic set. I added Q11–Q20 to establish a common baseline for the other two levels. I counted each original question once, excluding warm-ups, duplicates and the exercise prompt test.

## 質問と判定

The table shows the original answers (`prompt=e8bc154203bc`). I used ○ for a complete answer supported by the course materials, △ for a useful answer with a missing detail, an error or insufficient citation support, and × when the main question was not answered reliably.

| # | 質問 | 判定（○・△・×） | 一言メモ |
|---|---|---|---|
| 1 | What are the main differences between the practical exercises in Lecture 3 and Lecture 5? Please answer in English. | × | Search returned the Student Guide and Lecture 8, so the answer guessed instead of comparing agent tools and loops (L3) with retrieval methods (L5). |
| 2 | According to Lecture 7, what commands should I run to delete the AWS resources and Terraform state bucket after completing the homework? Please answer in English. | △ | It gave `terraform destroy`, but the excerpts did not show the cleanup steps. It missed `terraform plan -destroy` and the course script `./simplechat/scripts/delete-state-bucket.sh`. |
| 3 | According to Lecture 8, what are the four rules used to evaluate the three regression cases in Stage 1 of the quality gate? Please answer in English. | ○ | The Lecture 8 exercise supported all four checks: citation format, search call, no search error and the expected lecture. |
| 4 | According to Lecture 8, which environment variable selects the backup model, and what exact command runs the quality gate three times with that model? Please answer in English. | △ | It identified `AIE_MODEL` and `--repeat 3` correctly, but omitted `--name backup-model` from the English homework command. The flag is optional, but I asked for the exact command. |
| 5 | According to Lecture 3, what are the three main components of an AI agent, and what is the role of each component? Please answer in English. | △ | A Lecture 3 transcript discussed tools, memory and context, but the exercise uses model, loop and tools. The cited ID was rejected as `not_visible`. |
| 6 | According to Lecture 5, how do vector search, Tree search, Graph search, and full-context input differ in retrieving information? Please answer in English. | △ | The results came from Lectures 7 and 8. The answer explained vector search and full input but missed Tree navigation via the table of contents and Graph expansion from vector hits. |
| 7 | According to Lecture 7, what is the difference between terraform plan and terraform apply, and why should we run them in that order? Please answer in English. | ○ | Lecture 7 supported previewing changes with plan before apply, including checking for unintended deletions. |
| 8 | According to Lecture 3, what is the purpose of the make_quiz tool, and what should happen when an invalid lecture number is provided? Please answer in English. | ○ | The Lecture 3 exercise and Lecture 6 review supported generating a glossary quiz and returning a helpful message for an invalid lecture number. |
| 9 | According to Lecture 5, how many pages are included in the retrieval database and the full-context input respectively? Why does this difference matter when comparing their performance? Please answer in English. | ○ | The Lecture 5 excerpts confirmed 214 versus 438 pages and explained why a fair comparison needs the same material. |
| 10 | According to Lecture 8, what is the difference between Stage 0 and Stage 1 of the quality gate? Which stage requires an API key and why? Please answer in English. | △ | It identified Stage 1 as requiring the API key, but said the LLM also grades the answers. The LLM generates answers; code checks the four rules. |
| 11 | According to the Lecture 1 Basic homework, how many times should I ask the same question for each setting, and which two settings can I vary? Please answer in English. | × | Three searches returned 15 results, but none of the excerpts gave the homework settings. The answer missed three runs per setting and the choice of model or temperature. |
| 12 | In the Lecture 2 FAQ exercise, what are the two required JSON fields, and what should the model return if the FAQ does not cover the question? Please answer in English. | ○ | It correctly identified `answer` and `needs_review`, setting `needs_review` to `true` when the FAQ has no answer. |
| 13 | According to Lecture 2, how do format compliance and content accuracy differ? Can a response pass one check and fail the other? Please answer in English. | △ | It distinguished valid JSON from correct content, but replied in Japanese despite the English request. Its missing-key example also contradicted its own explanation. |
| 14 | In the Lecture 3 exercise, what does the requests count under [usage] measure, and what does a [tool call] line show? Please answer in English. | ○ | It correctly distinguished the number of model calls per question from a tool name and its arguments. |
| 15 | According to the Lecture 4 exercise, which four criteria determine the overall pass or fail decision, and which criterion is only for reference? Please answer in English. | × | It reversed the decisive distinction: lecture indication is required even though code checks it. Clarity is for reference only. |
| 16 | In Lecture 4, how are unsure judgments handled when calculating agreement for each criterion? Please answer in English. | △ | It described human review and said unsure was neither a match nor a mismatch, but did not explicitly exclude unsure cases from the agreement denominator. |
| 17 | According to the Lecture 5 exercise, which retrieval methods require the bundled SQLite search database and which do not? Please answer in English. | ○ | It correctly grouped vector and Graph as requiring SQLite, unlike Tree and full-context input. Japanese searches returned Lecture 5 exercise material. |
| 18 | In the Lecture 6 exercise, which configuration file lists the MCP servers, and what command shows the tools available to the MCP agent? Please answer in English. | ○ | It identified `app/mcp_servers.json` and the command `uv run python -m app.mcp_agent --list-tools`. |
| 19 | According to the Lecture 7 advanced homework, how does canary_weight affect the traffic sent to the latest Lambda version, and what happens when it is set to zero? Please answer in English. | △ | It described the traffic fraction correctly, but zero removes the split. All traffic goes to the primary alias target, which can be the new version after promotion. |
| 20 | According to the Lecture 8 exercise, what do exit codes 0 and 1 mean for the quality gate, and how does CI use the result? Please answer in English. | ○ | It explained that 0 means pass, 1 means fail, and a failed gate causes the CI check to fail. |

- 原因がありそうなところ（一言）：Some searches missed the requested material. In other cases, the model found relevant material but still misinterpreted a rule or omitted a condition.
- 失敗の分類と件数：I counted each partial or unsuccessful answer once, according to its main issue.

| Primary issue | Questions | Count |
|---|---|---:|
| Search failed to retrieve the specific exercise or homework | Q1, Q6, Q11 | 3 |
| Lecture retrieved, but the cleanup procedure was missing from the excerpts | Q2 | 1 |
| Missing detail in a command or calculation | Q4, Q16 | 2 |
| Misinterpreted a rule or a condition | Q10, Q15, Q19 | 3 |
| Ambiguous framing and rejected citation | Q5 | 1 |
| Did not follow the requested language | Q13 | 1 |
| Total | 8 partial and 3 unsuccessful answers | 11 |

## 変更と前後の比較

### 実装 — Retrying searches in Japanese

- 変えた 1 か所：I added one instruction to `_ANSWER_RULES` in `pydantic_ai_engine.py`: "If keyword_search misses the requested material, retry once per missing lecture using its Japanese label (第N回) and short Japanese keywords. Keep technical names unchanged."
- 比べた質問：Q6 (partial answer) and Q9 (correct control), both about Lecture 5.
- 変更前の回答（要点）とトレースの `prompt=`：Both used `prompt=e8bc154203bc`. Q6 (△) gave a general explanation without a Lecture 5 citation. It missed how Tree follows the table of contents and Graph expands from vector hits. Q9 (○) correctly explained the 214 vs. 438 page difference and the need to compare identical material, with two accepted citations.
- 変更後の回答（要点）とトレースの `prompt=`：Both used `prompt=abcd3b3d20a5`. Q6 (○) retrieved Lecture 5 material on the second search, which included 第5回. It correctly explained all four methods, including how Tree follows the table of contents and Graph expands from vector hits. Three citations were accepted. A fourth was rejected as `not_visible`, but the remaining sources supported the main answer. Q9 (○) retained both page counts and explained why the scope should match. Both citations were accepted.
- 違い（変わらなかった場合も、そのまま書く）：Q6 improved from △ to ○, while Q9 stayed ○. The model and index were unchanged. The traces showed more than one follow-up search, so the prompt did not impose a hard limit on tool calls.

| Question | Rating | Searches | Accepted citations | Seconds | Input tokens | Output tokens |
|---|---|---|---|---|---|---|
| Q6 | △ → ○ | 2 → 5 | 0 → 3 | 5.9 → 10.1 | 16,229 → 44,770 | 677 → 733 |
| Q9 | ○ → ○ | 3 → 4 | 2 → 2 | 8.0 → 15.8 | 31,844 → 46,948 | 398 → 391 |

### 発展 — Reducing vector search results

- 変えた 1 か所：I restored the original prompt, then changed only the vector search limit in `apps/demo-api/src/main.py` from the default of 5 to 2 (`SqliteVectorRetriever(_index_conn, embedder, top_k=2)`). Keyword search kept its original limit.
- 比べた質問：I repeated Q1–Q20 with the original wording. I used the completed retries for Q17 and Q19 and the corrected Q20 without its extra question label.
- 変更前の回答（要点）とトレースの `prompt=`：The original 20 answers are shown above. Seven vector searches returned five results each. `prompt=e8bc154203bc`
- 変更後の回答（要点）とトレースの `prompt=`：Six vector searches returned two results each. The prompt stayed the same: `prompt=e8bc154203bc`.
- 違い（変わらなかった場合も、そのまま書く）：Six ratings changed, as shown below. The other 14 were unchanged.

| Question | Before → After | What changed |
|---|---|---|
| Q5 | △ → × | The answer substituted perception, reasoning and action for the course's model, loop and tools. |
| Q6 | △ → ○ | It explained the hierarchy used by Tree and the expansion from vector hits used by Graph. |
| Q8 | ○ → △ | It said the tool should not crash but omitted the helpful message for an invalid lecture number. |
| Q9 | ○ → × | It gave generic estimates instead of 214 and 438 pages. |
| Q13 | △ → ○ | It answered in English and showed how valid JSON can contain a wrong review flag. |
| Q17 | ○ → △ | It identified the SQLite requirements for vector, Graph and Tree but omitted full-context input. |

| Metric (20 questions) | Before | After |
|---|---:|---:|
| ○ | 9 | 8 |
| △ | 8 | 7 |
| × | 3 | 5 |
| Total time (seconds) | 184.6 | 146.8 |
| Input tokens | 583,184 | 578,304 |
| Output tokens | 7,059 | 7,079 |
| Total tokens | 590,243 | 585,383 |

## 宿題

### Basic

- 取り組んだレベル：基礎
- 仮説（実装・発展）：Not applicable.
- 結果（発展は、秒数かトークン数の前後も）：Of the first 10 answers, 4 were ○, 5 were △ and 1 was ×.
- 気づき・疑問：Q6 and Q9 were both about Lecture 5, yet only Q9 found the relevant material. Q10 had three accepted citations but still confused generating answers with grading them. I learned to check both the retrieved passages and the claims made in the answer.

### Implementation

- 取り組んだレベル：実装
- 仮説（実装・発展）：I chose retrieval because it accounted for two of the three × ratings. Q1 retrieved the wrong lectures, Q6 found only Lectures 7 and 8, and Q11 found an announcement rather than the homework instructions. All three used English search terms. Since Q17 found the relevant exercise with Japanese terms, I expected a Japanese retry to help when an English search missed the material.
- 結果（発展は、秒数かトークン数の前後も）：Q6 improved from △ to ○ and Q9 stayed ○. Together they took 25.9 seconds instead of 13.9, and input tokens rose from 48,073 to 91,718.
- 気づき・疑問：The search with the Japanese lecture label found the right materials for Q6. For Q9, it was a later English query that found the exercise. I would check when an extra search is worth the additional time.

### Advanced

- 取り組んだレベル：発展
- 仮説（実装・発展）：Every accepted source from vector search in the original run appeared in the first two results of at least one search. I expected a limit of two to reduce time or token use without increasing the number of × answers.
- 結果（発展は、秒数かトークン数の前後も）：Time fell from 184.6 to 146.8 seconds (20.48%). Total tokens fell from 590,243 to 585,383 (0.82%). However, × increased from 3 to 5, so the experiment did not meet the quality target.
- 気づき・疑問：The two new × answers, Q5 and Q9, used only keyword search in the second run. The smaller vector limit therefore cannot directly explain those errors. I would repeat the comparison to see how much the choice of search tool varies between runs.
