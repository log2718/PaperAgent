# LLM rerank of the hybrid shortlist (top 100)

Hybrid search keeps the top 100 of the 15 papers plus M distractor abstracts, and sonnet picks 3 from their titles and abstracts (numbered, no paper short names). 28 text-involving development questions, one random sample of distractors (seed 0). 'Papers retrieved' is the share of a question's required papers selected, 'all needed' the share of questions with every required paper selected, and 'gold pages' the share of the workbook's evidence pages inside the selected papers.

| Distractors | Selection | Papers retrieved | All needed | Gold pages |
|---|---|---|---|---|
| 9,777 | hybrid top 3 | 0.53 | 0.43 | 0.52 |
| 9,777 | hybrid top 100 | 0.97 | 0.93 | 0.97 |
| 9,777 | reranked 3 | 0.97 | 0.93 | 0.97 |

Papers retrieved by question type at 9,777 distractors:

| Selection | conceptual (n=6) | cross-paper (n=9) | cross-source (n=7) | factual (n=4) | insufficient-evidence (n=2) |
|---|---|---|---|---|---|
| hybrid top 3 | 0.67 | 0.55 | 0.00 | 1.00 | 1.00 |
| hybrid top 100 | 1.00 | 0.91 | 1.00 | 1.00 | 1.00 |
| reranked 3 | 1.00 | 0.91 | 1.00 | 1.00 | 1.00 |

Cost of the rerank calls (list price, new calls only):

| Distractors | Calls | Cost |
|---|---|---|
| 9,777 | 28 | $5.01 |
