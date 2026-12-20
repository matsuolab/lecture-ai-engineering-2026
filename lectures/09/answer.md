# Lecture 09 — Homework Answers

## Environment

- Environment: Windows, Visual Studio Code, Google Chrome
- Quri URL: https://quri.omnicamp.us/chat/fad68570-aba7-4c92-ab3a-6e0931120c5b
- Model (from trace `model=`): gpt-5.6-luna

## Exercises

### Evaluation questions

| ID | Question | Judgment (○ / △ / ×) | One-line trace observation |
|---|---|---|---|
| Q01 | How do data engineering and prompt engineering contribute to continuous improvement in an AI application? | ○ | Correctly explained the improvement cycle, data pipeline, prompt control, failure diagnosis, and before/after evaluation. |
| Q02 | What are the five main stages of Quri's answer-generation pipeline, and what typical failure can occur at each stage? | ○ | Correctly identified all five stages (materials, ingestion, question and retrieval, system prompt, answer and citation) and explained the typical failure at each stage. |
| Q03 | If Quri retrieves the correct lecture material but the generated answer ignores an important condition stated in that material, where is the most likely failure, and what improvement should be considered? | ○ | Correctly diagnosed a Stage 4 system-prompt failure and recommended revising the prompt to explicitly preserve important conditions from retrieved material. |
| Q04 | If an important passage exists in the lecture materials but Quri consistently fails to retrieve it, what possible causes should be investigated, and which parts of the pipeline should be improved? | △ | Correctly identified ingestion and retrieval failures and suggested checking indexing, chunk boundaries, metadata, search terms, and reranking. However, several bullet points were incomplete or malformed. |
| Q05 | Why should an AI engineer evaluate the same set of questions before and after making a change to an AI application? What should be measured, and why should a correctly answered control question be included? | △ | Identified retrieval, answer quality, citations, evidence, latency, and token usage as evaluation metrics. Correctly explained regression checking, but parts of the answer were incomplete or cut off. |
| Q06 | What is the difference between a data-engineering problem and a prompt-engineering problem in Quri? Give one example of each and explain how the appropriate fix differs. | ○ | Correctly distinguished missing or incorrectly retrieved context from correctly retrieved but misused context; gave examples and appropriate fixes for both. |
| Q07 | What is the purpose of inspecting execution traces in Quri when evaluating an answer? Which information in a trace can help identify where a failure occurred? | ○ | Correctly explained trace inspection and identified the question, search/tool calls, retrieved chunks, answer, citations, and execution metadata as evidence for locating failures. |
| Q08 | What is a regression in AI system improvement, and how can an engineer detect it? | △ | Correctly explained before-and-after evaluation, control questions, and fixed conditions, but the example was incomplete. |
| Q09 | When evaluating a change to an AI application, what should an engineer compare before and after the change, and why should answer quality, citations, execution time, and token usage all be considered? | △ | Correctly explained before-and-after evaluation and all four metrics, including the trade-off between quality, speed, and cost; the response was incomplete at the beginning and end. |
| Q10 | Why should an AI engineer change only one component at a time when improving an AI application, and how does this help identify the cause of an improvement or regression? | ○ | Correctly explained controlled, one-variable-at-a-time changes, causal attribution, reproducibility, rollback, and testing with failed and previously correct control questions. |

### Failure categories and counts

| Failure category | Count | Evidence / notes |
|---|---:|---|
| Incomplete, truncated, or malformed responses | 4 | Q04, Q05, Q08, and Q09 contained incomplete bullet points, missing examples, or cut-off explanations. |
| Completely incorrect answers | 0 | No answer was judged completely incorrect. |
| Other confirmed failures | 0 | No additional failure category was confirmed during the evaluation. |

## Homework

- Level attempted: Basic

- What I did: Created and evaluated 10 questions using Quri, covering data engineering, prompt engineering, the answer-generation pipeline, retrieval, execution traces, regression testing, and controlled improvements. Inspected the generated answers and available execution traces.

- Results: 6 answers were judged correct (○), 4 partially correct (△), and 0 incorrect (×). The main observed weakness was answer completeness rather than incorrect technical explanations.

- Observations and questions: Quri generally explained the core concepts correctly, but some responses contained incomplete bullet points, missing examples, or cut-off explanations. This suggests that answer completeness should be checked alongside factual correctness. Execution traces are useful for distinguishing retrieval problems from answer-generation problems.

- What I verified myself: Personally reviewed the generated responses, compared them with the Lecture 9 material, assigned the ○ / △ / × judgments, and recorded observations for all 10 evaluation questions.
