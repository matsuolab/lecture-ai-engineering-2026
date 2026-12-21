# 第9回 解答

<!-- 宿題の結果を書きます。演習で試した質問や変更も、そのまま含めてかまいません。 -->

## 使った環境

- 使った環境：open-quri（local computer, windows 10 with Ubuntu WSL）due to run out of free trial of codespace
- 使ったモデル（open-quri のとき。トレースの `[versions]` の `model=`）：gemini-3.5-flash-lite

## 質問と判定

<!-- 必要なだけ行を足します。 -->

| # | 質問 | 判定（○・△・×） | 一言メモ |
|---|---|---|---|
| 1 | What are the main differences between the practical exercises in Lecture 3 and Lecture 5? Please answer in English. | × | The search returned the student guide and lec08 materials. The chatbot provide general comparision instead of identifying the differences between 2 exercise. |
| 2 | According to Lecture 7, what commands should I run to delete the AWS resources and Terraform state bucket after completing the homework? Please answer in English. | △ | It answer correctly and mention teraform destroy but suggest AWS CLI command instead of the course provided delete-state-bucket.sh sceipt. It label the instruction as general knowledge. |
| 3 | According to Lecture 8, what are the four rules used to evaluate the three regression cases in Stage 1 of the quality gate? Please answer in English. | ○ | It fully correct and identify all 4 rules, it also cite the relevant lec08 exercise material. |


- 原因がありそうなところ（一言）：main issue appears to be retrieval. When the search did not return the necessary evidence, the chatbot relied on general knowledge rather than providing course-specific answer.
- 失敗の分類と件数：
  + Missing revevant retrieval result: 1
  + Incomplete course-specific instruction: 1
  + Correct and grounded answer: 1

## 変更と前後の比較

<!-- 実装・発展で書きます。基礎でも、演習の STEP 3 を行ったときは書いてかまいません。 -->

- 変えた 1 か所：I modified the _ANSWER_RULES section in pydantic_ai_engine.py to explicitly label commands, steps, recommendations that is not supported by retrieved material as general-knowledge answer
- 比べた質問：According to Lecture 7, what commands should I run to delete the AWS resources and Terraform state bucket after completing the homework? Please answer in English.
- 変更前の回答（要点）とトレースの `prompt=`：Quri suggested the terraform destroy and generic AWS CLI commands. It acknowledge that the cleanup procedure is based on general knowledge
- 変更後の回答（要点）とトレースの `prompt=`：Quri more prominently label the cleanup commands as general-knowledge supplement, recommend checking lectures/07/problem.md for course-specific answer. prompt=657aa0594389
- 違い（変わらなかった場合も、そのまま書く）：The distinction between retrieved information and general knowledge become clearer. But neither the answer include the course-specific cleanup script or citation. The evaluation remained △. Response time decrease from 19.4s to 14.0s in this comparison, although a single trial is insufficient to establish a consistent improvement

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：発展
- 仮説（実装・発展）：I completed all levels.
  + For basic level, Not applicable
  + For implementation level, I hypothesise that using Japanese lecture labels, keywords when the initial search fails would improve retrieval accuracy because most course materials are writeen in Japanese. I chose retrieval because it accounted for two of the three × ratings. Q1 returned the Student Guide and Lecture 8 instead of Lectures 3 and 5. Q6 returned only Lectures 7 and 8. Q11 retrieved a Lecture 1 announcement but not the homework instructions. All three used English-only queries. In contrast, Q17 found Lecture 5 material after queries using Japanese terms. I expect a targeted Japanese retry to improve retrieval when English terms miss the requested material.
  + For advanced level, I hypothesized that reducing the number of retrieved results in vector search from five to two would decrease response time and token consumption while maintaining answer quality.

- 結果（発展は、秒数かトークン数の前後も）：
  + For basic level, I evaluate 10 questions, using open-quri. 4 answers are correct, 5 one are partially correct and one is incorrect. The main issue is retrieving irrelevant lecture materials, missing specific instructions, misinterpreting information, citation problems 
  + For implementation level, after modifying the system prompt, Q6 improved from △ to ○, while Q9 remained ○. Quri retrieved relevant Lec05 materials, provied more accurate explanation of 4 retrieval methods. The 20 original answers included 9 ○, 8 △ and 3 ×. Only Q6 and Q9 were repeated for Implementation. Both were correct after the change. For this pair, total time rose from 13.9 to 25.9 seconds, input tokens from 48,073 to 91,718 and output tokens from 1,075 to 1,124.
  + For advanced level, After evaluating the same 20 questions, total response time decreased from 184.6 to 146.8 seconds (20.48%). Input tokens decreased from 583,184 to 578,304, while output tokens increased from 7,059 to 7,079. Total token consumption decreased by 0.82%. However, the evaluation results changed from 9 ○, 8 △ and 3 × to 8 ○, 7 △ and 5 ×. Therefore, the quality preservation objective was not achieved.
- 気づき・疑問：
  + For basic level, I notice that retrieving relevant materials does not always ensure correct answer. Like Q10 included 3 accepted citations but incorrect explained how stage 1 evaluate answers. Q6 and Q9 produce different retrieval results despite referring to the same lecture. I wonder whether using Japanese keyword could improve the accuracy rather than English
  + For implementation level, The Japanese lecture label helped locate the right material in Q6, but Q9 found the relevant exercise excerpts on a later English query. I realize that matching the search language to the course material can improve retrieval accuracy. But, additional searches increase response time and token consumption. So I wonder how to balance quanlity and efficiency.
  + For advanced level, I learned that improving response speed does not necessarily maintain answer quality. Although the system responded faster, the number of incorrect answers increased. Since retrieval behavior also varied between runs, I cannot attribute every error directly to the change. I would like to investigate whether an intermediate value, such as top_k=3, could provide a better balance between efficiency and accuracy.
    
Appendix: Here is question list (implementation result)
| # | 質問 | 判定（○・△・×） | 一言メモ |
|---|---|---|---|
| 1 | What are the main differences between the practical exercises in Lecture 3 and Lecture 5? Please answer in English. | × | The search returned the student guide and lec08 materials. The chatbot provide general comparision instead of identifying the differences between 2 exercise. |
| 2 | According to Lecture 7, what commands should I run to delete the AWS resources and Terraform state bucket after completing the homework? Please answer in English. | △ | It answer correctly and mention teraform destroy but suggest AWS CLI command instead of the course provided delete-state-bucket.sh sceipt. It label the instruction as general knowledge. |
| 3 | According to Lecture 8, what are the four rules used to evaluate the three regression cases in Stage 1 of the quality gate? Please answer in English. | ○ | It fully correct and identify all 4 rules, it also cite the relevant lec08 exercise material. |
| 4 | According to Lecture 8, which environment variable selects the backup model, and what exact command runs the quality gate three times with that model? Please answer in English. | △ | 	It identified AIE_MODEL and --repeat 3 correctly, but omitted --name backup-model from the English homework command. The flag is optional, but I asked for the exact command. |
| 5 | According to Lecture 3, what are the three main components of an AI agent, and what is the role of each component? Please answer in English. | △ | A Lecture 3 transcript discussed tools, memory and context, but the exercise uses model, loop and tools. The cited ID was rejected as not_visible. |
| 6 | According to Lecture 5, how do vector search, Tree search, Graph search, and full-context input differ in retrieving information? Please answer in English. | △ | The results came from Lectures 7 and 8. The answer explained vector search and full input but missed Tree navigation via the table of contents and Graph expansion from vector hits. |
| 7 | According to Lecture 7, what is the difference between terraform plan and terraform apply, and why should we run them in that order? Please answer in English. | ○ | Lecture 7 supported previewing changes with plan before apply, including checking for unintended deletions. |
| 8 | According to Lecture 3, what is the purpose of the make_quiz tool, and what should happen when an invalid lecture number is provided? Please answer in English. | ○ | The Lecture 3 exercise and Lecture 6 review supported generating a glossary quiz and returning a helpful message for an invalid lecture number. |
| 9 | 	According to Lecture 5, how many pages are included in the retrieval database and the full-context input respectively? Why does this difference matter when comparing their performance? Please answer in English. | ○ | The Lecture 5 excerpts confirmed 214 versus 438 pages and explained why a fair comparison needs the same material. |
| 10 | A	According to Lecture 8, what is the difference between Stage 0 and Stage 1 of the quality gate? Which stage requires an API key and why? Please answer in English. | △ | It identified Stage 1 as requiring the API key, but said the LLM also grades the answers. The LLM generates answers; code checks the four rules. |
| 11 | 	According to the Lecture 1 Basic homework, how many times should I ask the same question for each setting, and which two settings can I vary? Please answer in English. | × | Three searches returned 15 results, but none of the excerpts gave the homework settings. The answer missed three runs per setting and the choice of model or temperature. |
| 12 | 	In the Lecture 2 FAQ exercise, what are the two required JSON fields, and what should the model return if the FAQ does not cover the question? Please answer in English. | ○ | 	It correctly identified answer and needs_review, setting needs_review to true when the FAQ has no answer. |
| 13 | 	According to Lecture 2, how do format compliance and content accuracy differ? Can a response pass one check and fail the other? Please answer in English. | △ | It distinguished valid JSON from correct content, but replied in Japanese despite the English request. Its missing-key example also contradicted its own explanation. |
| 14 | In the Lecture 3 exercise, what does the requests count under [usage] measure, and what does a [tool call] line show? Please answer in English. | ○ | It correctly distinguished the number of model calls per question from a tool name and its arguments. |
| 15 | 	According to the Lecture 4 exercise, which four criteria determine the overall pass or fail decision, and which criterion is only for reference? Please answer in English. | × | 	It reversed the decisive distinction: lecture indication is required even though code checks it. Clarity is for reference only. |
| 16 | In Lecture 4, how are unsure judgments handled when calculating agreement for each criterion? Please answer in English. | △ | It described human review and said unsure was neither a match nor a mismatch, but did not explicitly exclude unsure cases from the agreement denominator. |
| 17 | According to the Lecture 5 exercise, which retrieval methods require the bundled SQLite search database and which do not? Please answer in English. | ○ | 	It correctly grouped vector and Graph as requiring SQLite, unlike Tree and full-context input. Japanese searches returned Lecture 5 exercise material. |
| 18 | A	In the Lecture 6 exercise, which configuration file lists the MCP servers, and what command shows the tools available to the MCP agent? Please answer in English. | ○ | 	It identified app/mcp_servers.json and the command uv run python -m app.mcp_agent --list-tools. |
| 19 | 	According to the Lecture 7 advanced homework, how does canary_weight affect the traffic sent to the latest Lambda version, and what happens when it is set to zero? Please answer in English. | △ | 	It described the traffic fraction correctly, but zero removes the split. All traffic goes to the primary alias target, which can be the new version after promotion. |
| 20 | 	According to the Lecture 8 exercise, what do exit codes 0 and 1 mean for the quality gate, and how does CI use the result? Please answer in English. | ○ | 	It explained that 0 means pass, 1 means fail, and a failed gate causes the CI check to fail.|
