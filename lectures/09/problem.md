# Lecture 09 exercises and homework — Run open-quri and compare answers after one system prompt change

## Goals

Work through the four stages of improvement from Lecture 09 on a small scale. Collect and classify answers, form a hypothesis about the cause, choose one minimal change, and compare the results before and after. By the end, you should be able to do the following.

- Run open-quri on your computer or in Codespaces and get an answer to a question.
- Read a trace in the terminal and inspect the chunks that supported the answer.
- Change one part of the system prompt.
- Ask the same question again and compare both answers.

[open-quri](https://github.com/matsuolab/open-quri) is the public repository based on Quri, the chatbot that answers questions about the course. Use your own computer or GitHub Codespaces. For a more reliable setup, work locally if you can. Only the homework is submitted. As in earlier lectures, complete `lectures/09/answer.md` in your fork of this course repository and open a pull request (PR). You can reuse the questions and changes from the exercise.

Choose either OpenAI or Gemini to generate answers. Quri (quri.omnicamp.us) uses OpenAI models. Choose OpenAI if you are comfortable paying for API usage. To stay within the free tier, use the Gemini API key you registered in Lecture 01.

## What you need

Run open-quri and submit your homework in the course repository.

| Item | Location | Purpose |
|---|---|---|
| open-quri | Your computer or a Codespace on your fork | Agent and interface for answering questions |
| Course index | `apps/demo-api/data/index.sqlite` in open-quri | Searchable course material. Extract the supplied ZIP here. |
| Traces | The `pnpm dev` terminal and `apps/demo-api/data/traces.jsonl` in open-quri | Searches, returned chunks and evidence for each question |
| System prompt | `_ANSWER_RULES` in `packages/chat-core/src/quri_chat_core/infrastructure/pydantic_ai_engine.py` in open-quri | Rules for composing answers. You will edit them in STEP 3. |
| Submission | [lectures/09/answer.md](answer.md) in this course repository | Record your homework results here. |

The index contains the Japanese materials for Lectures 01–08 and the course-wide materials from `aie-2026` on Quri (quri.omnicamp.us). The materials are distributed separately from the open-quri repository. Download the index from the student-only folder.

- [Course indexes on Google Drive](https://drive.google.com/drive/folders/1kOOZ3clEJuBNbzxcH8nkg7p2XpcSaYO)

| ZIP file | When to use it |
|---|---|
| `aie-index-openai.zip` | With an OpenAI API key. Uses OpenAI models like Quri (quri.omnicamp.us). API charges apply. |
| `aie-index-gemini.zip` | With the Gemini API key from Lecture 01 to use the free tier. |

## Exercise (40 minutes)

Allow about 38 minutes from preparation through STEP 4.

### Preparation — Set up open-quri (about 5 minutes)

Choose local setup (A) or Codespaces (B). We recommend A if available. You can reuse the same environment for homework without having to stop your Codespace or track the free hours remaining.

#### Setup A — On your computer

Finish this before class to start directly at STEP 1. These instructions were tested on macOS. On Windows, follow them inside WSL.

1. Install the following tools or check the installed versions.
   - Node.js 24. The output of `node -v` should start with `v24`.
   - pnpm 10. Run `corepack enable` with Corepack bundled with Node.js.
   - [uv](https://docs.astral.sh/uv/getting-started/installation/) 0.12.10 or later. Check with `uv --version`. uv installs Python 3.13 automatically.
2. Clone open-quri and install its dependencies.

```bash
git clone https://github.com/matsuolab/open-quri.git
cd open-quri
pnpm install --frozen-lockfile --filter 'learning-app...'
uv sync --frozen --package quri-demo-api
```

3. Copy the example configuration to create `apps/demo-api/.env`.

```bash
cp apps/demo-api/.env.example apps/demo-api/.env
```

4. Open `apps/demo-api/.env` in your editor, configure your model and save. Git ignores this file.
   - **OpenAI** — Paste your API key after `OPENAI_API_KEY=`. Check that `ANSWER_AGENT_MODEL_NAME` is `gpt-5.6-luna` and update it if needed.
   - **Gemini** — Replace the first three lines, from `LLM_PROVIDER=openai` through the `ANSWER_AGENT_MODEL_NAME=` line, with the following. Replace `...` with your Gemini API key from Lecture 01.

```text
LLM_PROVIDER=gemini
GEMINI_API_KEY=...
ANSWER_AGENT_MODEL_NAME=gemini-3.5-flash-lite
```

5. Download the matching ZIP from Google Drive and extract it into `apps/demo-api/`. The example uses OpenAI. For Gemini, substitute `aie-index-gemini.zip`. Adjust the path to your download location.

```bash
unzip ~/Downloads/aie-index-openai.zip -d apps/demo-api
```

Once `apps/demo-api/data/index.sqlite` exists, proceed to STEP 1.

#### Setup B — In Codespaces

Creating a Codespace takes a few minutes. Start it during the explanation.

1. Open [matsuolab/open-quri](https://github.com/matsuolab/open-quri) and select **Fork** at the top right to fork it to your account.
2. Under **Secrets** in GitHub [Settings → Codespaces](https://github.com/settings/codespaces), register the required secrets. For either provider, grant your new open-quri fork access under **Repository access**. Keep key values out of code and commits.
   - **OpenAI** — Use **New secret** to add `OPENAI_API_KEY` with your OpenAI API key and `ANSWER_AGENT_MODEL_NAME` with the value `gpt-5.6-luna`.
   - **Gemini** — Edit the `GEMINI_API_KEY` secret from Lecture 01, add the fork under **Repository access** and save.
3. On the open-quri fork, choose **Code → Codespaces → Create codespace on main**. VS Code opens in your browser and dependencies install automatically. Wait for the terminal prompt to return.
4. **Gemini only** — In the Explorer on the left, create `apps/demo-api/.env`, add these two lines and save. Git ignores this file.

```text
LLM_PROVIDER=gemini
ANSWER_AGENT_MODEL_NAME=gemini-3.5-flash-lite
```

5. Download the ZIP for your provider from Google Drive. Drag it into `apps/demo-api/` in the Explorer and run this command to extract it. For Gemini, replace the OpenAI filename with `aie-index-gemini.zip`.

```bash
cd apps/demo-api && unzip aie-index-openai.zip && cd ../..
```

Setup is complete when `apps/demo-api/data/index.sqlite` exists.

- If you did step 2 after creating the Codespace, select **Codespaces → Stop Current Codespace** at the bottom left and reopen it from your fork.
- With Gemini, omitting the `.env` file leaves `LLM_PROVIDER` at its default, `openai`. The app looks for an OpenAI key and starts in mock mode if it cannot find one.
- If the ZIP and `LLM_PROVIDER` do not match, startup stops with an embedding model mismatch.

### STEP 1 — Start the app and ask one question (about 10 minutes)

**Goal** — Send a question through the interface and get an answer.

1. Run `pnpm dev`. Look for the startup message for `demo-api` at `http://localhost:8001` and `learning-app`. Confirm `LLM_PROVIDER=openai` or `LLM_PROVIDER=gemini` as appropriate.
2. Open http://localhost:5173 locally. In Codespaces, open port 5173 from the **Ports** tab if it does not open automatically.
3. Ask one question about the materials and check that you get an answer.
4. Read the text between `--- trace ---` and `--- end trace ---` in the `pnpm dev` terminal.

The trace covers the four items you saw with `--trace` in Lectures 03, 05 and 06 (question, search, returned chunks, and answer with citations), plus a record of the evidence used.

| Line | What it shows |
|---|---|
| `[question]` | Your question |
| `[tool call]` | The search call and the search terms (`query`) |
| `[tool return]` | Number of chunks returned and each chunk’s ID, source title, search type, score and excerpt |
| `[answer basis]` | The model’s reported answer type, such as `grounded` for answers supported by the materials, the number of supporting chunks and reasons for excluding any IDs |
| `[citations]` | Sources displayed in the interface |
| `[answer]` | Answer length in characters, elapsed seconds and token counts |
| `[versions]` | Model name and system prompt hash (`prompt=`) |

The same information is saved in `apps/demo-api/data/traces.jsonl`, one line per question.

### STEP 2 — Ask three questions and take brief notes (about 9 minutes)

**Goal** — Give each answer a rating (○, △ or ×) and a short note.

1. Write three questions whose answers you can verify in the materials.
2. Ask them one at a time, read the answers and assign ○, △ or ×.
3. Read the traces. Did the search return the necessary chunks? Did the evidence record exclude any IDs?
4. Note where you think the issue arose.

Vary the type of question. Here are some examples.

| Focus | Example |
|---|---|
| Procedure or command | What command should I use to recreate an exercise branch? |
| Across lectures | How do the exercises in Lectures 03 and 05 differ? |
| Numbers or deadlines | When is the homework due? |
| Conditions | What counts as completing the homework? |

- All three answers can receive ○. In that case, use the chunks to explain why the answers were successful.
- Include a question about a procedure or command for STEP 3.

### STEP 3 — Make one system prompt change and ask the same question (about 10 minutes)

**Goal** — Keep two answers to the same question, one before the change and one after.

1. Open this file in open-quri. `_ANSWER_RULES` is the system prompt that controls how the answer is written. In Codespaces, open another terminal alongside `pnpm dev` and type `code` followed by the path.

```text
packages/chat-core/src/quri_chat_core/infrastructure/pydantic_ai_engine.py
```

2. Find `"If only partial or indirect evidence exists in the materials, hedge your answer "`. The next line reads `"and separate the material-grounded part from the general-knowledge supplement.\n"`. Between `supplement.` and `\n"`, insert one ordinary space and add the sentence below on the same line, inside the quotation marks (`"`). Saving the file automatically restarts demo-api.

```text
Even when the materials support most of the answer, label any step, command, or recommendation that does not appear in the retrieved materials as a general-knowledge supplement.
```

3. Start a new thread and resend one STEP 2 question verbatim. Choose one where your note says the answer included something absent from the chunks. If none did, use the question about a procedure or command.
4. Compare the answers before and after. Check that `prompt=` in the `[versions]` trace line changed too.

- A new thread keeps earlier conversation from influencing the answer.
- Record the actual outcome, even if the answer stayed the same or too many labels made it hard to read.

### STEP 4 — Stop open-quri (about 4 minutes)

**Goal** — Keep your results and stop open-quri and, if applicable, the Codespace.

1. Save your questions, ratings, brief notes, both answers from STEP 3 and the corresponding `prompt=` values. You can reuse these notes in your homework `answer.md`.
2. If you changed the file in STEP 3, undo that edit and save.
3. Press **Ctrl+C** in the `pnpm dev` terminal. In Codespaces, also select **Codespaces → Stop Current Codespace** at the bottom left.

Only the homework requires submission. Finish any remaining exercise steps while working on the homework.

### Troubleshooting

If the problem persists, share the symptoms and displayed message in the course chat.

| Symptom | What to do |
|---|---|
| Codespace creation hangs | Reload the page. If necessary, recreate the Codespace. |
| Mock mode starts locally | Check `LLM_PROVIDER`, the key (`OPENAI_API_KEY` or `GEMINI_API_KEY`) and `ANSWER_AGENT_MODEL_NAME` in `apps/demo-api/.env`, and confirm `apps/demo-api/data/index.sqlite` exists. If `uv --version` is below 0.12.10, run `uv self update`. Older versions can also trigger mock mode. |
| Mock mode starts in Codespaces | Check the secret’s **Repository access** for your open-quri fork, `LLM_PROVIDER` in `apps/demo-api/.env` for Gemini, and the index at `apps/demo-api/data/index.sqlite`. Stop and reopen the Codespace after editing a secret. |
| Embedding model mismatch at startup | Match the ZIP to `LLM_PROVIDER`. Use `aie-index-gemini.zip` for Gemini or `aie-index-openai.zip` for OpenAI. |
| Port 5173 does not open | Check that `pnpm dev` is running. In Codespaces check forwarding under **Ports**. |
| `pnpm install` reports a Node.js version mismatch | Check that `node -v` starts with `v24`. With nvm, run `nvm use` in open-quri. The `.nvmrc` file specifies 24. |
| Error 429 or 503 | 429 indicates a rate limit, such as the Gemini free tier. 503 indicates overload. Wait a minute and retry. If 503 persists, wait longer. |
| No answer after STEP 3 | Read the terminal error. Check that the added sentence is inside the quotes, correct it and save. |
| The answer stays the same after the prompt edit | Check `prompt=` in the trace. If it is unchanged, confirm that you saved the file. |
| No terminal trace | Check for `QURI_TRACE=0` in `.env`, remove that setting and restart. |

## Homework — Complete one level

Choose one of the three levels below.

| Level | Task |
|---|---|
| Basic | Write at least 10 evaluation questions. Rate answers ○, △ or ×, classify failures and count the cases in each category. |
| Implementation | Do the Basic task with at least 20 questions. Pick a category, read its cases together and write a hypothesis. Make one change and compare two cases before and after. |
| Advanced | Improve speed or cost while maintaining quality. Do the Basic task with at least 20 questions, make one change and compare all questions. Check whether time or token usage falls without increasing the number of × ratings. |

Reuse your exercise environment to avoid repeating setup. With the same open-quri setup and model, the three questions and notes from STEP 2 count toward the total. The STEP 3 change and comparison can count as your one change for Implementation or Advanced.

On the Gemini free tier, aim for about two questions per minute. You can spread the work over several days as the daily limit resets. Resend questions that produced errors because they leave no trace.

### Basic

Collect and classify answers with the original settings.

1. Write at least 10 questions you can verify by opening the materials.
2. Send them one at a time and rate each answer ○, △ or ×.
3. Inspect each trace and write a short note. On Quri (quri.omnicamp.us), traces are unavailable, so use the answers and citations.
4. Group your notes into categories and count the cases in each.

- For Basic alone you may use Quri (quri.omnicamp.us). For Implementation or Advanced, use open-quri from the start. A comparison needs the same starting model, index and prompt.
- More questions make the category counts easier to compare.

### Implementation

Form a hypothesis, make one change and compare the results.

1. Complete Basic in open-quri with at least 20 questions. Pick one category based on frequency and severity.
2. Read every case in it. State your hypothesis about the source of the issue, the stage involved (search, returned chunks, answer generation, etc.) and the supporting evidence.
3. Make one change consistent with your hypothesis, such as editing the system prompt or a search setting. You may reuse STEP 3 if it fits.
4. Resend one question from the chosen category and one previously rated ○. Compare each answer before and after the change.

The ○ case helps you see whether the change made another answer worse.

### Advanced

Use open-quri to reduce response time or cost while maintaining quality.

1. Complete Basic with at least 20 questions and save all original ratings and traces.
2. Make one change. Switch to a cheaper model, retrieve fewer chunks or shorten the system prompt.
3. Resend all the questions. Compare counts of ○, △ and ×, elapsed seconds, and input and output tokens from the traces.
4. Report whether time or token usage fell without more × ratings. Also report it if the savings came with more × ratings.

Use `jq` to total seconds and tokens in `apps/demo-api/data/traces.jsonl`.

```bash
jq -s '{"Questions": length, "Seconds": (map(.elapsed_s) | add), "Input tokens": (map(.usage.input_tokens) | add), "Output tokens": (map(.usage.output_tokens) | add)}' apps/demo-api/data/traces.jsonl
```

- To count the runs separately, copy `traces.jsonl` under another name before making the change. Clear the original file before resending the questions.
- As in Implementation, change only one thing. Changing the model and chunk count together makes it hard to tell which had an effect.

### Submit your homework

1. In your fork of this course repository, select **Sync fork → Update branch** and open Codespaces as usual. Create the `lec09` branch in the terminal.

```bash
git switch main
git pull --no-rebase
git switch -c lec09
```

2. In `lectures/09/answer.md`, record the environment, model, questions, ratings, and failure categories with counts. For Implementation and Advanced, complete the change and comparison section too. Under Homework, include your level, hypothesis (Implementation and Advanced), results, observations and questions.
3. Commit and push. On GitHub, open a PR from `lec09` to `main` in your own fork. Check that your fork is the base repository.

```bash
git add -A
git commit -m "Lecture 09 homework"
git push -u origin lec09
```

- If `git switch main` stops because of uncommitted changes, commit them on the previous branch and retry.
- If you see `a branch named 'lec09' already exists`, run `git switch lec09`.

The usual deadline is one week after the lecture. You may use AI tools. Describe what you verified yourself.

## References

- [open-quri](https://github.com/matsuolab/open-quri)
- [Husain & Shankar (2026), Evals FAQ — error analysis](https://hamel.dev/blog/posts/evals-faq/)
- [OpenAI API keys](https://platform.openai.com/api-keys)
- [Gemini API rate limits](https://ai.google.dev/gemini-api/docs/rate-limits)
- [GitHub Codespaces secrets](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-github-codespaces)
