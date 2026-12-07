# LLM rerank of the hybrid shortlist with bge-m3

Hybrid search keeps the top 50 of the 15 papers plus M distractor abstracts, and sonnet picks 3 from their titles and abstracts (numbered, no paper short names). 28 text-involving development questions, one random sample of distractors (seed 0). 'Papers retrieved' is the share of a question's required papers selected, 'all needed' the share of questions with every required paper selected, and 'gold pages' the share of the workbook's evidence pages inside the selected papers.

| Distractors | Selection | Papers retrieved | All needed | Gold pages |
|---|---|---|---|---|
| 1,000 | hybrid top 3 | 0.85 | 0.75 | 0.86 |
| 1,000 | hybrid top 50 | 0.99 | 0.96 | 0.99 |
| 1,000 | reranked 3 | 0.99 | 0.96 | 0.99 |
| 9,777 | hybrid top 3 | 0.69 | 0.61 | 0.69 |
| 9,777 | hybrid top 50 | 0.89 | 0.86 | 0.90 |
| 9,777 | reranked 3 | 0.89 | 0.86 | 0.90 |

Papers retrieved by question type at 9,777 distractors:

| Selection | conceptual (n=6) | cross-paper (n=9) | cross-source (n=7) | factual (n=4) | insufficient-evidence (n=2) |
|---|---|---|---|---|---|
| hybrid top 3 | 0.67 | 0.59 | 0.57 | 1.00 | 1.00 |
| hybrid top 50 | 0.83 | 0.89 | 0.86 | 1.00 | 1.00 |
| reranked 3 | 0.83 | 0.89 | 0.86 | 1.00 | 1.00 |

Cost of the rerank calls (list price, new calls only):

| Distractors | Calls | Cost |
|---|---|---|
| 1,000 | 28 | $2.56 |
| 9,777 | 28 | $2.62 |
