# Analysis notes

Detail behind the README's Results section. Every number comes from the files linked in each section. The scores are one answer model (Sonnet through the Claude Code CLI) on the 35 development questions, so differences below about 0.2 points on the 0-2 scale are within noise.

## Run-to-run noise

Re-running the baseline changed 4 of 35 scores (3 up, 1 down). The mean difference is +0.06 with a 95% bootstrap interval of -0.06 to +0.17. Retrieval was identical for all 35 questions, so the changes come from the answer model. The seven table-only questions use no retrieval. The variants copy the baseline's answers to them and score 78.6%, while `baseline_repeat` answered them again and scores 92.9% (Q24 and Q29 each went from 1 to 2).

## Failure modes

Source: `runs/_grading/comparison.md`. Answers scoring below 2 are labelled by the graders as retrieval failures (`retrieval_miss` plus `partial_retrieval`) or as something else.

| Run | Retrieval failures | Generation errors | SQL errors |
|---|---|---|---|
| baseline | 14 | 6 | 2 |
| baseline_repeat | 14 | 4 | 1 |
| chunk_paragraph | 18 | 7 | 2 |
| chunk_paragraph_matched | 9 | 11 | 2 |
| chunk_paper | 1 | 8 | 2 |
| no_embedding | 1 | 7 | 2 |
| token_k20 | 4 | 9 | 2 |
| token_bge-m3 | 13 | 10 | 2 |
| token_qwen3 | 13 | 9 | 3 |

Whole-paper context removes almost all retrieval failures, and top-20 chunks remove most of them (14 to 4). Generation and SQL errors do not fall with either. The two other embedding models leave retrieval failures at 13, close to the baseline's 14. Two questions score 1 in all nine runs: Q25 fails on SQL and Q15 stays incomplete under every configuration.

## Baseline retrieval on cross-paper questions

Cross-paper questions score 44.4% in the baseline. The cause is one pooled query with top 5 over all 498 chunks, not the embedding model: the papers a question names compete for five slots in a single ranking. Two failure modes appear:

- *A paper never appears* (Q12 no MAE, Q13 no Distillation, Q14 no ResNet, ViT or BYOL, Q43 no MMLU). One paper's chunks crowd out the rest.
- *Right paper, wrong page* (Q11, Q15, Q16, Q17). Several papers are reached but the passage that holds the answer is not in the top 5.

Candidate fixes, to be tried on development questions only: per-paper retrieval for the papers a question names, an LLM step that splits the question into one sub-query per paper or claim, and keyword search added to embeddings (for terms such as "BM25" or "Table 7").

## Retrieval-only metrics

Source: `runs/retrieval_metrics.md`. Gold pages covered is the share of the workbook's evidence (paper, page) pairs inside the retrieved units, over the 28 text-involving questions. Coverage orders the runs correctly but is not enough alone. The paragraph budget covers more gold pages than the baseline (0.77 against 0.59) and scores the same. At K=20 token chunks cover 0.81 of gold pages, still below whole papers at N=2 (0.93). The answer run at K=20 scores 77.1% (`token_k20`), +0.23 over the baseline (interval +0.09 to +0.40), and 0.11 to 0.17 below the whole-paper runs, a gap within noise on 35 questions.

Other embedding models (`runs/retrieval_metrics_bge-m3.md`, `runs/retrieval_metrics_qwen3.md`) raise gold pages covered at token K=5 from 0.59 to 0.63 and at K=20 to 0.87 and 0.89, and for N=3 whole papers from 0.97 to 0.99 and 0.98. The answer runs at K=5 score 61.4% each. A small coverage gain did not become an answer gain.

A two-stage check (`runs/two_stage_metrics.md`) picks N papers from the title and abstract index and then takes the top K chunks inside those papers only. At N=3 and K=5 it covers 0.59 of gold pages, the same as flat search, and at K=20 it covers 0.86 against 0.81. Choosing the papers is not the limit. Choosing passages within them is.

The corpus-size test (`runs/distractor_scaling.md`, `runs/distractor_scaling_bge-m3.md`) adds 100, 1,000 and 9,777 arXiv abstracts to the 15 papers and checks whether the needed papers stay in the top N. At the top 3, the share found falls from 0.97 to 0.71 at 1,000 distractors and 0.46 at 9,777 for dense search with nomic. Hybrid search (dense plus BM25) gives 0.75 and 0.53, and bge-m3 gives 0.88 and 0.50 dense, 0.81 and 0.69 hybrid. At the top 10, hybrid search keeps 0.72 (nomic) and 0.79 (bge-m3) at 9,777 distractors. Cross-source questions fall most, to 0.14 for dense nomic. Several misses are topical look-alikes, for example three residual-network papers ahead of the ResNet paper for Q01. The test covers paper selection from abstracts only, uses a single sample at 9,777, and has 28 questions.

An LLM rerank (`runs/rerank_scaling.md`, `runs/rerank_scaling_bge-m3.md`) takes the hybrid top 50 and lets Sonnet pick 3 papers from numbered titles and abstracts. At 9,777 distractors it selects 0.88 of the needed papers with nomic and 0.89 with bge-m3, against 0.53 and 0.69 for the hybrid top 3. At 1,000 distractors it selects 0.99 for both. In every setting it equals the share found anywhere in the top 50, so the remaining loss is shortlist recall and not the reranker. With nomic and a top-100 shortlist at 9,777 distractors the reranker selects 0.97 (`runs/rerank_scaling_top100.md`, about $0.18 per question). The other shortlist runs were cut off by a usage limit. Cost is about $0.09 per question at list price. One sample of distractors, 28 questions, and the reranker shares a model family with the answerer and the graders.

## Cost and context size

Source: `runs/cost_table.md`. Cost is the CLI's API list-price equivalent, not a bill. Top-20 chunks cost $0.136 per question, about 2.7 times the repeated baseline ($0.051) and about 0.5 times `no_embedding` ($0.276). `no_embedding` costs about 59% of `chunk_paper` per question because the router often picks fewer than three papers (mean context 30,431 tokens against 59,069), even though it adds a second call. Both whole-paper runs fit the model's 1M-token context window at this corpus size (297k embedding-tokenizer tokens in total). They would not fit a larger corpus.

## Grader agreement and adjudication

Opus graded all 35 questions and a Sonnet grader with fresh context graded all 35 again (182 candidates for the first six runs). Exact agreement is 87.9% (160 of 182) and quadratic-weighted kappa is 0.819. Every disagreement was one point. Opus scored higher in 13 of the 22 disagreements and Sonnet in 9.

The three added runs (`token_k20`, `token_bge-m3`, `token_qwen3`) were graded the same way, but in separate packets holding only their answers that differ from earlier ones (84 candidates). The two graders agreed on 75 (89.3%, kappa 0.833, `runs/_grading/agreement_new.md`). Over all 266 candidates the figures are 235 (88.3%) and 0.825. Of the 9 new disagreements Sonnet scored higher in 7 and Opus in 2.

The 22 disagreements were settled against the rubric (`runs/_grading/adjudication.md`), which changed 7 scores, and the 9 new ones changed 4. The README tables use the adjudicated grades. A language model settled them, not a person.

## Grader validation test

Source: `runs/_grading/validation_test/`. The test checks whether the grading catches planted errors. It has 14 answers on five questions (Q01, Q17, Q20, Q21, Q24): five untouched and nine deliberately corrupted from answers that scored 2. A fresh Sonnet grader scored them blind with the real rubric and `grade.py check` passed. The planted problems were a wrong central number (three cases), swapped model names and values, a wrong tag, a confident answer to an unanswerable question, half of an answer missing, a wrong value the question does not ask for, and an invented claim with a citation.

- Every wrong central claim and the abstention failure scored 0. The missing half scored 1.
- A wrong value that the question does not ask for (the mean of the top tag, when the question asks which tag) scored 1, not 0.
- The invented side claim was not penalised. The grader could not check a claim that the gold evidence does not cover, and the answer scored 1 only because it left out an aside, as its untouched copy did.
- Three of the five untouched answers scored 2. Two scored 1 for peripheral reasons. One of them exposed a real error in the original grades: the answer shared by five runs on Q24 says `a3_in1k` has the lowest mean, which is false. Both original graders had scored it 2. It is now 1 (`runs/_grading/adjudication.md`), which lowers those five runs' "All" score by 1.4 points and leaves the ordering unchanged.

## Limits of the evaluation

- The graders and the adjudicator are language models from one family, so shared blind spots are not measured. The validation test shows they can miss a wrong side claim, as they did on Q24 before the correction. A human read of the 31 disagreements is the next check.
- The 35 questions give wide intervals. Seven of them are table-only and identical across eight of the nine runs.
- Q39 no longer separates the configurations, because all six runs give the right counts. Its wording changed after development runs (from "reach" to "at or above"), because four of the six first runs read "reach" as an exact match. The reference answer is unchanged. Q39 is a development question.
- The first-pass Opus graders saw the reference SQL result cut at 800 characters and, for Q30 and Q39, the wrong variant. Q30 and Q39 were regraded on corrected packets, and the second grader saw the full result. Two first-pass graders also opened chunk files under `data/` to check pages, which the grader brief now forbids.
- The added runs were graded in packets with three candidates per question, not alongside the earlier six, so their scores were not calibrated against those answers in one packet.
- Only two alternative embedding models were tried, both open and of similar size. Gemini was not run because no API key was set.
- The corpus-size test uses abstracts only, so it says nothing about chunk search over full text at scale.
- No run used the held-out questions. There is no held-out score yet.
- The whole-paper runs depend on a 1M-token context window.
