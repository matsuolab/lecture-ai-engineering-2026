# Lecture 09 answers

<!-- Record your homework results. You may include questions and changes from the exercise. -->

## Environment

- Environment used — Quri (quri.omnicamp.us)
- Model used in open-quri (`model=` in the `[versions]` trace line) — N/A (Quri hosted site; traces unavailable, answers and citations used instead)

## Questions and ratings

<!-- Add as many rows as you need. -->

| # | Question | Rating (○ / △ / ×) | Brief note |
|---|---|---|---|
| 1 | What command should I use to create the branch for an exercise or homework? | ○ | Correct: `git switch -c <branch>`, preceded by `git switch main` and `git pull --no-rebase`. Matches the submission steps in the lecture materials. |
| 2 | When is the homework due? | ○ | Correct: "one week after the lecture", matching the materials, with a sensible note to confirm the exact date per lecture. |
| 3 | What counts as completing a homework assignment? | ○ | Correct and well-cited to the Student Guide: submit the required assignment for at least 8 of 13 sessions, optional/advanced not required. |
| 4 | How do the exercises in Lecture 03 and Lecture 05 differ? | ○ | Accurate: L03 = tracing agent/tool execution, editing INSTRUCTIONS/docstrings (Impl: tool with user approval). L05 = retrieval quality with vector/Tree/Graph, separating "failed to retrieve" from "failed to use evidence". Matches both problem.md files. |
| 5 | Which platform and GPU should I use for the LoRA exercise in Lecture 02? | ○ | Correct: Google Colab, T4 GPU (free tier), notebook lora_format_tuning.ipynb. All details match. |
| 6 | How many pages does the bundled search database in Lecture 05 cover? | △ | The asked figure is correct (214 pages, Lectures 01–03). But it volunteered a wrong extra figure: "438 pages across 9 documents" for full context, whereas the materials say 398 pages / 8 documents. Thus leading to Wrong number category. |
| 7 | Which API do I call in Lecture 01? | ○ | Correct: Gemini API, via GEMINI_API_KEY that was set up in Codespaces secrets, matching the Lecture 01 goals. |
| 8 | According to Lecture 03, what is an agent made of? | △ | Core correct (model + loop + tools), but added "memory" as a fourth element, which is not in the Lecture 03 definition ("model + loop + tools"). Unsupported addition / general-knowledge supplement not grounded in the materials. |
| 9 | Which tool do I use to deploy the chat app to AWS in Lecture 07? | ○ | Correct: Terraform (Amazon Bedrock chat app). The extra detail is also right build the React frontend with npm (npm ci / npm run build) first, then Terraform provisions. |
| 10 | What does Lecture 06 use from an agent? | ○ | Correct: MCP server tools from an agent — own glossary server (Lecture 03), inspect tool names/descriptions/arguments, add others via app/mcp_servers.json (fetch server). Matches the lecture. (Minor: called it "web-fetch"; materials say "fetch server".) |
| 11 | What is recorded as an MLflow run in Lecture 08? | ○ | Parameters (model/version, instructions_sha, tools_sha, index_sha, rag_top_k, eval_set/version, judge) and Metrics (pass_rate, citation_rate, requests/tokens, latency) matched the lecture almost item-for-item. Minor error: "artifacts/JSON results" is a plausible MLflow feature but not explicitly confirmed in the materials. |
| 12 | How do I submit my homework? What are the pull request steps? | ○ | Correct: branch -> edit answer.md -> git add -A / commit "Lecture XX homework" -> git push -u origin lecXX -> open PR from branch to main with the fork as base repository, plus adding the no-API-keys note. Minor omission: didn't mention `git switch main` + `git pull --no-rebase` before branching. |

- Likely source of the issue, in a few words — Over-elaborating when generating answer: the core answer is right, but the model volunteers extra details not supported by the retrieved materials (ex. a wrong secondary number or an extra component). Retrieval itself was usually fine in every case tested.
- Failure categories and counts (out of 12: 10 ○, 2 △, 0 ×) —
  - Retrieval miss: 0
  - Incomplete generation: 0
  - Hallucination / information not in the materials (In Q8 memory from L03 was added to the definition agent definition): 1
  - Wrong number/deadline (full-context stated as 438 pages / 9 docs instead of 398 / 8, Q6): 1
  - Improper refusal: 0
  - Formatting/clarity: 0

## Change and comparison

<!-- Required for Implementation and Advanced. Optional for Basic if you completed STEP 3. -->

- One change you made
- Questions compared
- Before — main points of the answer and `prompt=` from the trace
- After — main points of the answer and `prompt=` from the trace
- Differences, including any lack of change

## Homework

<!-- Complete any one level. -->

- Level — Basic
- Hypothesis (Implementation and Advanced) — N/A
- Results (Advanced — include times or token counts before and after) — N/A
- Observations and questions —
  - I wrote 12 verifiable questions and checked each answer against the course materials in this repository (the lecture `problem.md` files) and, for the course-completion rule, against the Student Guide "Course Completion" page.
  - 10 of 12 answers were fully correct (○). The 2 imperfect ones (△) were unsupported details added when generating the answer, one wrong secondary number in Q6 and one extra element not present in the stated definition ("memory").
  - This matches the motivation behind the Lecture 09 STEP 3 prompt change: labeling anything not grounded in the retrieved materials as a general-knowledge supplement would likely have caught both △ cases.
