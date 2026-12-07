# Retrieval-only metrics with qwen3 (Qwen/Qwen3-Embedding-0.6B)

28 text-involving development questions. Gold evidence = the workbook's (paper, page) pairs. A whole paper covers all its pages, so for paper-level configurations 'gold pages covered' equals the share of gold pairs whose paper was retrieved. `no_embedding` uses the router's logged choices.

| Configuration | Questions | Gold pages covered | Papers retrieved | MRR | Mean context tokens |
|---|---|---|---|---|---|
| token K=1 | 28 | 0.27 | 0.79 | 0.61 | 700 |
| token K=3 | 28 | 0.57 | 0.87 | 0.75 | 2,087 |
| token K=5 | 28 | 0.63 | 0.89 | 0.75 | 3,469 |
| token K=10 | 28 | 0.76 | 0.91 | 0.75 | 6,905 |
| token K=20 | 28 | 0.89 | 0.96 | 0.76 | 13,830 |
| paragraph K=1 | 28 | 0.21 | 0.79 | 0.57 | 138 |
| paragraph K=3 | 28 | 0.44 | 0.82 | 0.68 | 421 |
| paragraph K=5 | 28 | 0.53 | 0.86 | 0.71 | 679 |
| paragraph K=10 | 28 | 0.63 | 0.87 | 0.71 | 1,398 |
| paragraph K=20 | 28 | 0.76 | 0.93 | 0.71 | 2,741 |
| paper N=1 | 28 | 0.83 | 0.82 | 1.00 | 20,964 |
| paper N=2 | 28 | 0.96 | 0.95 | 1.00 | 41,758 |
| paper N=3 | 28 | 0.98 | 0.98 | 1.00 | 61,538 |
| paper N=5 | 28 | 0.99 | 0.99 | 1.00 | 97,034 |
| paragraph budget | 28 | 0.85 | 0.96 | 0.72 | 3,524 |

Gold pages covered by question type, at the default settings:

| Configuration | conceptual (n=6) | cross-paper (n=9) | cross-source (n=7) | factual (n=4) | insufficient-evidence (n=2) |
|---|---|---|---|---|---|
| token K=5 | 0.85 | 0.33 | 0.62 | 1.00 | 0.62 |
| paragraph K=5 | 0.64 | 0.24 | 0.55 | 1.00 | 0.46 |
| paragraph budget | 0.98 | 0.68 | 0.88 | 1.00 | 0.88 |
| paper N=3 | 1.00 | 0.94 | 1.00 | 1.00 | 1.00 |

Gold pages covered per question at the default settings:

| ID | Type | token K=5 | paragraph K=5 | paragraph budget | paper N=3 |
|---|---|---|---|---|---|
| Q01 | factual | 1.00 | 1.00 | 1.00 | 1.00 |
| Q02 | factual | 1.00 | 1.00 | 1.00 | 1.00 |
| Q03 | factual | 1.00 | 1.00 | 1.00 | 1.00 |
| Q04 | factual | 1.00 | 1.00 | 1.00 | 1.00 |
| Q06 | conceptual | 1.00 | 0.50 | 1.00 | 1.00 |
| Q07 | conceptual | 0.80 | 0.80 | 1.00 | 1.00 |
| Q08 | conceptual | 0.75 | 0.50 | 1.00 | 1.00 |
| Q09 | conceptual | 0.57 | 0.29 | 0.86 | 1.00 |
| Q11 | cross-paper | 0.50 | 0.17 | 1.00 | 1.00 |
| Q12 | cross-paper | 0.33 | 0.33 | 0.56 | 1.00 |
| Q13 | cross-paper | 0.33 | 0.33 | 0.67 | 1.00 |
| Q14 | cross-paper | 0.30 | 0.10 | 0.40 | 0.80 |
| Q15 | cross-paper | 0.14 | 0.14 | 0.57 | 1.00 |
| Q16 | cross-paper | 0.20 | 0.60 | 0.60 | 1.00 |
| Q17 | cross-paper | 0.50 | 0.00 | 1.00 | 1.00 |
| Q18 | insufficient-evidence | 1.00 | 0.67 | 1.00 | 1.00 |
| Q20 | insufficient-evidence | 0.25 | 0.25 | 0.75 | 1.00 |
| Q31 | cross-source | 0.50 | 1.00 | 1.00 | 1.00 |
| Q32 | cross-source | 0.67 | 0.33 | 0.67 | 1.00 |
| Q34 | cross-source | 0.00 | 0.00 | 0.50 | 1.00 |
| Q35 | cross-source | 0.67 | 0.33 | 1.00 | 1.00 |
| Q37 | cross-source | 1.00 | 0.67 | 1.00 | 1.00 |
| Q39 | cross-source | 1.00 | 1.00 | 1.00 | 1.00 |
| Q40 | cross-source | 0.50 | 0.50 | 1.00 | 1.00 |
| Q42 | conceptual | 1.00 | 1.00 | 1.00 | 1.00 |
| Q43 | cross-paper | 0.00 | 0.17 | 0.33 | 0.67 |
| Q44 | conceptual | 1.00 | 0.75 | 1.00 | 1.00 |
| Q45 | cross-paper | 0.67 | 0.33 | 1.00 | 1.00 |

Questions with no gold page retrieved under every default configuration: none.
