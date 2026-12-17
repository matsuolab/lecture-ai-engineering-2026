# AIE2026 Exercises and Homework Repository

This repository is used for exercises and homework in the AI Engineering Pilot Course (AIE2026).
Throughout the course, you will gradually develop an **agent that supports learning AI engineering**.

## Expected Environment

The exercises are designed to run **entirely in a browser**. You do not need to install anything on your own PC.

| What you need | Purpose | Notes |
|---|---|---|
| A **personal** GitHub account | Fork this repository and submit work through a working branch and PR | Accounts managed by a company or school may restrict Codespaces and Copilot |
| GitHub Codespaces | Development environment for Lecture 01, Lecture 03, Lecture 05, and other sessions. The configuration in `.devcontainer/` automatically prepares a container with Python 3.12, uv, and Node.js | Personal accounts have a free allowance of 120 core-hours per month (about 60 hours with 2 cores). **Stop your Codespace when you finish** |
| GitHub Copilot (Free is sufficient) | Code completion and chat | Free has monthly limits on completions and chat usage |
| Gemini API (Google AI Studio free tier) | Call the LLM. Create a key with a **personal** Google account and pass it through the Codespaces secret `GEMINI_API_KEY` | The free tier has per-minute and daily limits (see "Assumptions and Constraints" below) |
| Google Colab (T4 GPU, free tier) | Used only for LoRA training in Lecture 02 | GPU usage time is limited. Disconnect and delete the runtime when you finish |
| AWS account (issued by the course) | Deploy in Lecture 07. Sign in with `aws sso login` | AWS resources incur charges. Clean them up after the exercise and homework |

To run locally on your own PC, install Python 3.12 and [uv](https://docs.astral.sh/uv/), run `uv sync --frozen`, and set the `GEMINI_API_KEY` environment variable.

## Getting Started (Lecture 01)

1. **Fork** this repository to your own account
2. Create a Gemini API key in [Google AI Studio](https://aistudio.google.com/apikey)
3. Register `GEMINI_API_KEY` under GitHub **Settings → Codespaces → Secrets**, and select your own fork for repository access
4. In your fork, select **Code → Codespaces → Create codespace on main**
5. Check that everything works in the terminal

```bash
uv run pytest -q
uv run python -m app.ask "What is LoRA?"
```

See [lectures/01/problem.md](lectures/01/problem.md) for detailed instructions.

<a id="lecture-05-retrieval"></a>

## Lecture 05: Search the Lecture Materials

The bundled search database covers 214 pages from the main materials for Lectures 01–03. It reuses the Japanese source vectors and returns translated text. Full context covers 8 documents and 398 pages, including the Lecture 01 and 02 exercises.

See [lectures/05/problem.md](lectures/05/problem.md) for the exercises and homework, and record results in [lectures/05/answer.md](lectures/05/answer.md).

The repository includes `data/rag_data/index.sqlite3`, a search database with embeddings for 214 pages from the main materials for Lectures 01–03. Set `GEMINI_API_KEY` and install the dependencies from the repository root, then try retrieval and answering. Query embedding and answer generation use the API.

```bash
uv sync --frozen
uv run python -m app.retrieval "LoRA QLoRA difference"
uv run python -m app.agent --trace "What is the difference between LoRA and QLoRA?"
uv run python -m app.agent --graph --trace "What is the difference between LoRA and QLoRA?"
```

If you change the materials' text or embedding settings, create an experimental database. In a terminal where `AIE_RAG_DB` is set, both index creation and retrieval use that path.

```bash
export AIE_RAG_DB="$PWD/.cache/rag/custom.sqlite3"
uv run python -m scripts.build_rag_index
```

To recreate the same experimental database, add `--rebuild` to the build command. Run `unset AIE_RAG_DB` to return to the bundled database. Tree mode (`--tree`) and full context (`--full-context`) do not need the search database.

## Lecture 07 — Deploy a chat app to AWS

See [the exercise and homework](lectures/07/problem.md) and [the submission template](lectures/07/answer.md). Deploy the [simplechat](simplechat/) Bedrock app using Terraform. Rebuild the Codespace after syncing Lecture 07 to install Terraform and AWS CLI. The [app README](simplechat/README.md) lists the commands and troubleshooting.

## Lecture 08 — Record changes and enforce a quality gate

See [the exercise and homework](lectures/08/problem.md) and [the submission template](lectures/08/answer.md). Run unit tests and regression cases in order, and record the results locally in MLflow.

```bash
uv run --with mlflow==3.18.0 python -m app.gate
uv run python -m app.gate --stage 0
uv run --with mlflow==3.18.0 mlflow server --backend-store-uri sqlite:///.cache/mlflow/mlflow.db --port 5000
```

## Lecture 09 — Run open-quri and compare answers after one system prompt change

See [the exercise and homework](lectures/09/problem.md) and [the submission template](lectures/09/answer.md).

Run [matsuolab/open-quri](https://github.com/matsuolab/open-quri) in Codespaces or locally with the supplied course index ZIP. Submit your results in `answer.md` in your fork of this course repository.

## Structure

```
.devcontainer/   Codespaces environment definition (Python 3.12, uv, Node.js, Terraform, AWS CLI; runs uv sync --frozen on startup)
app/
  config.py      Loads the model name and API key
  ask.py         Lecture 01: ask the LLM a question
  tools.py       Lecture 03: agent tools (glossary search, etc.)
  agent.py       Lecture 03: Pydantic AI learning support agent (Lecture 05 uses lecture material retrieval)
  judge.py       Lecture 04: grade the evaluation set with an LLM and report agreement with human labels
  retrieval.py   Lecture 05: retrieval, Tree traversal, Graph traversal, and full context for lecture materials
  mcp_server.py  Lecture 06: MCP server that exposes the glossary
  mcp_agent.py   Lecture 06: learning support agent that uses MCP server tools (MCP client)
  mcp_servers.json Lecture 06: configuration of MCP servers to use (mcpServers format)
  gate.py        Lecture 08: quality gate and MLflow tracking
data/
  glossary.json  Course glossary
  lectures/      Key points from each session
  eval/          Lecture 04: evaluation set (lec04_cases.jsonl) and grading rubric (rubric.md)
                  Lecture 08: regression cases, gate configuration and baseline (lec08_*)
  rag_data/      Lecture 05: text (lectures.json), table of contents (tree.json), page/term relationships (graph.json), search database (index.sqlite3)
tools/
  annotate.py    Lecture 04: interface for labeling the evaluation set (Streamlit; temporarily added with uv run --with)
.streamlit/      Streamlit configuration for access through Codespaces port forwarding
lectures/NN/
  problem.md     Exercises and homework for that session
  answer.md      File for you to fill in and submit
  08/gate.yml    Lecture 08: GitHub Actions homework template
notebooks/       Lecture 02: LoRA notebook for Google Colab (lora_format_tuning.ipynb)
scripts/
  build_rag_index.py Lecture 05: embed materials and build the search database
  make_sft_dataset.py Lecture 02: prepare training data
simplechat/      Lecture 07 chatbot deployed to AWS
tests/           Tests (no API key required)
pyproject.toml / uv.lock  Dependencies and their pinned versions
```

## How to Submit

1. Create a working branch for each session (for example, `git switch -c lec01`)
2. Complete the exercises and homework, and fill in `lectures/NN/answer.md`
3. Push, then create a PR from your working branch to `main` **within your own fork**

Homework has three levels: "Basic", "Implementation", and "Advanced". Completing any one level is sufficient. For Lecture 07, work through Basic, Implementation, Advanced 1, and Advanced 2 in order and submit your progress.

## Assumptions and Constraints

- **Dependency versions are pinned** (`uv.lock`: Python 3.12, pydantic-ai-slim 2.57.0, google-genai 2.31.0). We will not upgrade them during the course. Install them as provided with `uv sync --frozen`.
- **The default model is `gemini-3.5-flash-lite`**. Change it with the `AIE_MODEL` environment variable (see "Switching Models" below). You may also use other models or your own API subscription
- **The Gemini API free tier has rate limits**. Agents (Lecture 03 onward) call the LLM multiple times for one question, so they reach the limit sooner than in Lecture 01. If you see `Rate limit reached`, wait about 1 minute. If `The model is busy (503)` keeps appearing, try `AIE_MODEL=gemini-3.1-flash-lite`
- **Pass the API key only through the `GEMINI_API_KEY` environment variable**. Do not paste it into code, commits, or chat. If it leaks, delete it in AI Studio and create a new one
- Codespaces can access the internet, but outside connections cannot enter your Codespace (forwarded ports are private by default). The MCP servers you start in Lecture 06 run inside Codespaces
- Tests (`uv run pytest -q`) run without an API key (they use TestModel, which does not call an LLM)

## Rules to Follow

- **Do not put API keys in code or commits.** Pass them through Codespaces secrets
- **Stop Codespaces when you finish.** You cannot start a Codespace after exhausting the free allowance
- You may use AI tools such as Copilot. Read and understand suggested code before accepting it

## Switching Models

The default model is `gemini-3.5-flash-lite`. Change it with the `AIE_MODEL` environment variable.

```bash
AIE_MODEL=gemini-3.5-flash uv run python -m app.ask "What is LoRA?"
```

The free tier has per-minute and daily request limits. See the [Gemini API rate limits page](https://ai.google.dev/gemini-api/docs/rate-limits) for the limits.
