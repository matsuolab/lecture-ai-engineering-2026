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
In advance,
- 結果：
In basic, all 28 test passed on each attempt but the backup model returned HTTP 503 during first round every time. The final attempt stop after 2 automatic retries with exit code 2. The primary model had passed 3 questions in step 1 but the backup is not completed the evaluation round. Therefore, I could not compare its answer quality , response time and token usage with the benchmark.
In implementation, when the search return only lec2 p52 the rule accept it and reject the p99. It also reject the answer p52 and p99: one valid page did not excuse the unsupported page. In MLflow, run with new rule, all 28 test and all 3 regression cases passed. The new one check pass for each case.
In advance,
- 気づき・疑問：
