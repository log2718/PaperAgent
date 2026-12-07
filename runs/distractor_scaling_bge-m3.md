# Distractor scaling with bge-m3 (BAAI/bge-m3)

15 papers plus M distractor arXiv papers (title and abstract only, cs.LG, cs.CV and cs.CL, 2017-2025, 9777 fetched). 28 text-involving development questions, no answer-model calls. Paper-level retrieval over title and the first 300 abstract words. A distractor never counts as a hit. Sizes 100 and 1,000 are means over 5 random samples (range in brackets); 0 and the full set are single samples. 'Papers retrieved' is the share of a question's required papers in the top N, 'all needed' the share of questions with every required paper in the top N, and 'gold pages' the share of the workbook's evidence pages inside the retrieved papers (a whole paper covers all its pages).

| Method | Distractors | Papers retrieved, N=3 | All needed, N=3 | Gold pages, N=3 | Papers retrieved, N=10 | All needed, N=10 |
|---|---|---|---|---|---|---|
| dense | 0 | 0.99 | 0.96 | 0.99 | 1.00 | 1.00 |
| dense | 100 | 0.97 [0.95-0.99] | 0.95 [0.93-0.96] | 0.98 [0.95-0.99] | 0.99 [0.99-0.99] | 0.96 [0.96-0.96] |
| dense | 1,000 | 0.88 [0.85-0.90] | 0.81 [0.79-0.82] | 0.89 [0.87-0.91] | 0.98 [0.97-0.99] | 0.95 [0.93-0.96] |
| dense | 9,777 | 0.50 | 0.39 | 0.52 | 0.82 | 0.75 |
| bm25 | 0 | 0.90 | 0.86 | 0.90 | 0.99 | 0.96 |
| bm25 | 100 | 0.82 [0.81-0.85] | 0.74 [0.71-0.79] | 0.82 [0.81-0.85] | 0.93 [0.90-0.97] | 0.89 [0.86-0.93] |
| bm25 | 1,000 | 0.72 [0.69-0.74] | 0.60 [0.57-0.64] | 0.71 [0.68-0.74] | 0.82 [0.81-0.83] | 0.74 [0.71-0.75] |
| bm25 | 9,777 | 0.53 | 0.46 | 0.53 | 0.69 | 0.57 |
| hybrid | 0 | 0.97 | 0.93 | 0.97 | 1.00 | 1.00 |
| hybrid | 100 | 0.95 [0.92-0.97] | 0.91 [0.86-0.93] | 0.96 [0.92-0.97] | 0.99 [0.99-0.99] | 0.96 [0.96-0.96] |
| hybrid | 1,000 | 0.81 [0.77-0.85] | 0.71 [0.68-0.75] | 0.82 [0.79-0.86] | 0.96 [0.93-0.98] | 0.92 [0.89-0.93] |
| hybrid | 9,777 | 0.69 | 0.61 | 0.69 | 0.79 | 0.68 |

Papers retrieved at N=3 by question type, with 0 and 9,777 distractors:

| Method | Distractors | conceptual (n=6) | cross-paper (n=9) | cross-source (n=7) | factual (n=4) | insufficient-evidence (n=2) |
|---|---|---|---|---|---|---|
| dense | 0 | 1.00 | 0.97 | 1.00 | 1.00 | 1.00 |
| dense | 9,777 | 0.67 | 0.45 | 0.29 | 0.75 | 0.50 |
| bm25 | 0 | 0.83 | 0.91 | 0.86 | 1.00 | 1.00 |
| bm25 | 9,777 | 0.67 | 0.43 | 0.29 | 0.75 | 1.00 |
| hybrid | 0 | 1.00 | 0.91 | 1.00 | 1.00 | 1.00 |
| hybrid | 9,777 | 0.67 | 0.59 | 0.57 | 1.00 | 1.00 |
