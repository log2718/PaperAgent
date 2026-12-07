# Two-stage retrieval check

28 text-involving development questions; no answer-model calls. Stage 1 picks N papers from the title + abstract index, stage 2 takes the top K token chunks inside those papers. 'flat' is the baseline: top K over all chunks of all papers.

| Stage 1 | K chunks | Gold pages covered | Papers retrieved | MRR | Mean context tokens |
|---|---|---|---|---|---|
| flat | 3 | 0.48 | 0.82 | 0.71 | 2,091 |
| flat | 5 | 0.59 | 0.93 | 0.72 | 3,460 |
| flat | 10 | 0.67 | 0.94 | 0.72 | 6,929 |
| flat | 20 | 0.81 | 0.98 | 0.72 | 13,925 |
| 1 paper | 3 | 0.39 | 0.68 | 0.58 | 2,100 |
| 1 paper | 5 | 0.49 | 0.68 | 0.59 | 3,482 |
| 1 paper | 10 | 0.60 | 0.68 | 0.59 | 6,964 |
| 1 paper | 20 | 0.69 | 0.68 | 0.59 | 13,243 |
| 2 papers | 3 | 0.45 | 0.82 | 0.68 | 2,087 |
| 2 papers | 5 | 0.57 | 0.89 | 0.69 | 3,469 |
| 2 papers | 10 | 0.67 | 0.91 | 0.69 | 6,951 |
| 2 papers | 20 | 0.83 | 0.93 | 0.69 | 13,910 |
| 3 papers | 3 | 0.48 | 0.86 | 0.71 | 2,078 |
| 3 papers | 5 | 0.59 | 0.93 | 0.72 | 3,460 |
| 3 papers | 10 | 0.67 | 0.94 | 0.72 | 6,942 |
| 3 papers | 20 | 0.86 | 0.97 | 0.73 | 13,919 |
| 5 papers | 3 | 0.48 | 0.86 | 0.71 | 2,078 |
| 5 papers | 5 | 0.59 | 0.93 | 0.72 | 3,460 |
| 5 papers | 10 | 0.67 | 0.94 | 0.72 | 6,942 |
| 5 papers | 20 | 0.83 | 0.98 | 0.73 | 13,919 |
