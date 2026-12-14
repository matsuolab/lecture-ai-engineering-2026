# Lecture 02 Reference Results (Run by the Instructor on a T4)

The questions and model responses in these files are translations of the [instructor’s Japanese T4 run](https://github.com/matsuolab/lecture-ai-engineering-2026/tree/99750187aece75d2a3625a4eec77b657db54a0bd/lectures/02/reference). The `raw` fields preserve missing keys and incorrect answers. Timings, scores and classifications come from that run.

If you cannot get a GPU or cannot finish training in time, follow **4b** of the notebook (`notebooks/lora_format_tuning.ipynb`) and use these results for comparison and discussion.
When submitting, set `executed_training_myself` in section 7 to `False` and describe in `lectures/02/answer.md` how far you ran the notebook yourself.

| File | Contents |
|---|---|
| [`result.json`](result.json) | Settings (`config`), library versions, before/after summaries (`before` / `after`), regressed questions, and knowledge-question results |
| [`eval_before.json`](eval_before.json) | Translated outputs and original scores for the 21 questions before training |
| [`eval_after.json`](eval_after.json) | Translated outputs and original scores for the 21 questions after training |

In section 6, the original notebook checked whether each question appeared in the test set. That is why the last control question has `In FAQ: false` in the saved results. This notebook also checks the training and validation sets for questions supported by the FAQ.

- Open the files on GitHub or save them with "Download raw file"
- GPU training is not perfectly reproducible even with the same seed, so it is normal for your "remaining questions" to differ. Compare failure types
