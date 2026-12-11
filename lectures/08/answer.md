# 第8回 解答

## 演習

<!-- 終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1〜3 の判定（合格／不合格）：step 1 pass (3/3), Step 2 fail (0/3, exit code 1), step 3 pass (3/3, exit code 0). After I restores the citation instruction, the rate returned 100%.
- STEP 2 で不合格になった原因（run の比較とトレースから分かったこと）： I compare the original run with no-citation-retry. Removing the citation instruction change its fingerprint from b922c00126d0 to f5b3ae3f5037. All 28 test passed but none of the 3 answers cited a source in the required format. I also checked on MLflow the search trace for lec03 question. Both runs retrieved Lec03, PDF p.12 (`lec03-main-p012`), which may explains the agent loop.
- 気づき・疑問：I realize that the answer could mention the correct lecture and still fail the citation check.

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：発展
- やったこと：I completed 3 levels.
In basic, I test gemini-3.1-flash-lite as a possible fallback for it. I start the evaluation 3 times, each time requesting 3 rounds with repeat 3. For the final attempt, I use the original gate from commit `87233dc` and confirmed the instruction fingerprint matched STEP 1 (`b922c00126d0`). The model only changed.
In implementation, I add rule to check_answer in app/gate.py (“Cited pages”). It check whether every lecture and page cited in an answer appears in the search results. I test it with valid and invalid citation then ran the full gate with the primary model
In advance, I figured Github actions to run the quality gate on pull requests. I open test PR from lec08-gate-test to lec08. remove the citation instructions and revert change on the same PR. Then I could prepare them.
- 結果：
In basic, all 28 test passed on each attempt but the backup model returned HTTP 503 during first round every time. The final attempt stop after 2 automatic retries with exit code 2. The primary model had passed 3 questions in step 1 but the backup is not completed the evaluation round. Therefore, I could not compare its answer quality , response time and token usage with the benchmark.
In implementation, when the search return only lec2 p52 the rule accept it and reject the p99. It also reject the answer p52 and p99: one valid page did not excuse the unsupported page. In MLflow, run with new rule, all 28 test and all 3 regression cases passed. The new one check pass for each case.
In advance, wwithout the citation instruction, 28 local test all pass but 3 regression cases fails. Search succeeded in every case, yet none of the answer meet the citation requirement. The gate exited with the code 1, the PR check (x), then I restored the instructions, all three case pass include the cite-page check I add. The rate increase to 100% (from 0%) and the PR check green color
- 気づき・疑問：For basic level, I understand that my concern is availability. I wwould not rely on this model because the only fallback rely on these attempts. I could not test it and give the lesson learn from that due to the 503 error. Moreover, I realize that the answer could cite the correct lecture but give a page the search never returned -> it is hallucination. But the new rule catch the mistake. Finally, the advance level help me clear the local tests pass both before and after revert, they could not tell me whether readers could trace an answer back to its source. The usseful lesson is seeing that search till wworked in the failure run, so be careful with this.
