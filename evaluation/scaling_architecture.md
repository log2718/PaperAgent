# Scaling PaperAgent to a large corpus

This page proposes a design for corpora of thousands to millions of papers and ties each choice to our measurements or to published work. It is a proposal. Nothing here beyond the measured numbers has been built or tested, and no run used the held-out questions.

## Implications of the current results

The runs on 35 development questions (`README.md`) point to three design rules.

- **Read more of the right papers.** Three whole papers score 82.9% to 85.7%. Top-5 token chunks score 65.7%, and 20 chunks (about 14k tokens) score 77.1%. The remaining gap between 20 chunks and whole papers is within noise (+0.11, interval -0.09 to +0.34).
- **Embedding quality is not the bottleneck at this scale.** bge-m3 and Qwen3-Embedding-0.6B cover slightly more gold pages than nomic at K=5 (0.63 against 0.59) and still score 61.4% each, no better than the 65.7% baseline.
- **Picking papers is easy, picking passages inside them is not.** Choosing 3 papers from a title and abstract index covers 0.97 of gold pages. Restricting chunk search to those 3 papers and keeping K=5 still covers 0.59, the same as searching all papers (`runs/two_stage_metrics.md`). The loss happens inside the paper.

## Limits of the current design

- **The paper router does not scale.** `no_embedding` puts every title and abstract in one prompt. That is about 3.5k tokens for 15 papers by our estimate of 200 tokens per paper, and it passes a million tokens near 5,000 papers.
- **A flat chunk index grows with the corpus.** Our index holds 498 chunks in 1.5 MB, about 3 KB per vector. At 33 chunks per paper this is about 10 GB for 100,000 papers and about 100 GB for 1 million. The paper-level index is 3 GB at 1 million papers.
- **Whole-paper context is a per-question cost.** Reading 3 papers costs $0.28 to $0.47 per question and does not depend on corpus size. What grows is the chance that the right 3 papers are not in the top 3.
- **Picking the right papers gets harder with corpus size.** With 9,777 arXiv abstracts added, the share of needed papers found in the top 3 falls from 0.97 to 0.46 for dense search and 0.53 for hybrid search (next section). Chunk search over full text at that scale is still untested.

## Proposed architecture

1. **Structured path unchanged.** Table questions keep the SQL route. Only text questions use the stages below.
2. **Paper candidates by hybrid search.** Combine dense search over title and abstract with keyword search (BM25) over full text, and merge the rankings. In LitSearch, the best dense retriever beat BM25 by 24.8 points of recall@5 on literature queries ([Ajith et al., 2024](https://arxiv.org/abs/2407.18940)). Anthropic reports that contextual embeddings combined with contextual BM25 cut failed top-20 retrievals by 49%, from 5.7% to 2.9% ([Anthropic, 2024](https://www.anthropic.com/engineering/contextual-retrieval)). Dense search should lead, with BM25 for exact terms such as "Table 7".
3. **Rerank 50 to 100 candidates down to 3 to 5 papers.** A model reads the shortlist of abstracts, which is the step `no_embedding` already performs at 15 papers, here on 20k tokens instead of the whole corpus. LitSearch found GPT-4o reranking added 4.4 points of recall@5 to the best dense retriever. Anthropic reports a 67% reduction in failed retrievals with contextual embeddings, BM25 and reranking together.
4. **Read papers whole when they fit.** Three papers is 30k to 59k tokens in our corpus. This is the configuration that scored best. When papers do not fit, replace whole papers with section-level summaries or extracts. RAPTOR builds a tree of cluster summaries over chunks and reports a 20-point accuracy gain on QuALITY with GPT-4 ([Sarthi et al., 2024](https://arxiv.org/abs/2401.18059)). Our two-stage result argues for wide reading inside a paper, not a narrow top-K.
5. **One sub-question per paper for cross-paper questions.** Pooled top-K failed on cross-paper questions (44.4% in the baseline). IRCoT alternates retrieval with reasoning steps and reports retrieval gains of up to 21 points on multi-hop questions ([Trivedi et al., 2023](https://arxiv.org/abs/2212.10509)). PaperQA2 gives an agent search, gather-evidence and answer tools and reports 85.2% precision on LitQA2 ([Skarlinski et al., 2024](https://arxiv.org/abs/2409.13740)).
6. **Escalate only when needed.** Self-Route answers from retrieval first and falls back to long context when the model says "unanswerable". It cut cost by 39% to 65% at comparable accuracy ([Li et al., 2024](https://arxiv.org/abs/2407.16833)).
7. **Index infrastructure by size.** Exact flat search is enough for the paper-level index up to a few million vectors. An in-memory graph index (HNSW) gives the best recall when vectors fit in RAM, and a disk-based index (DiskANN) or product quantisation is the usual choice beyond that. Product quantisation lowers the recall ceiling unless candidates are reranked.

## A test of paper selection as the corpus grows

`src/distractor_scaling.py` adds arXiv papers to our 15 and checks whether the needed papers stay in the top N. The distractors are 9,777 titles and abstracts from cs.LG, cs.CV and cs.CL (2017 to 2025), fetched with `src/fetch_arxiv.py`. The 28 text-involving development questions are used and no answer model is called. Dense search embeds the title and the first 300 abstract words. Hybrid search merges dense and BM25 rankings by reciprocal rank fusion. Full tables are in `runs/distractor_scaling.md` and `runs/distractor_scaling_bge-m3.md`.

Share of needed papers found in the top 3 (single run at 9,777 distractors, mean of 5 samples at 1,000):

| Method | 0 | 1,000 | 9,777 |
|---|---|---|---|
| dense, nomic | 0.97 | 0.71 | 0.46 |
| dense, bge-m3 | 0.99 | 0.88 | 0.50 |
| BM25 | 0.90 | 0.72 | 0.53 |
| hybrid, nomic | 0.97 | 0.75 | 0.53 |
| hybrid, bge-m3 | 0.97 | 0.81 | 0.69 |

At the top 10 instead of the top 3, hybrid search with bge-m3 keeps 0.79 of the needed papers at 9,777 distractors and nomic keeps 0.72.

- **Paper selection degrades quickly.** Every method loses 29% to 53% of the needed papers at the top 3 by 10,000 papers (best: hybrid with bge-m3, 0.97 to 0.69), so the 0.97 coverage at 15 papers does not carry over.
- **Hybrid search helps at moderate size, less at the largest.** It beats dense alone at 1,000 papers by 0.04 (nomic) and is ahead at 9,777, but the gaps come from single samples and 28 questions.
- **Cross-source and cross-paper questions suffer most.** At 9,777 distractors, cross-source questions fall to 0.14 (dense, nomic) from 1.00, because these questions need two named papers and both must rank in the top 3.
- **Many misses are topical look-alikes, not errors a reader would call wrong.** For Q01, which asks about the ResNet paper, the top 3 held three papers on residual networks and gradient problems. A distractor on the same topic is not an answer source here, but it shows that abstracts of a crowded field are close in embedding space. Questions that name a paper ("In the ResNet paper") give a lookup on the title a cheap advantage that this test does not use.
- **A reranker over a wider shortlist has room to help.** The top 10 holds 0.72 to 0.79 against 0.46 to 0.69 for the top 3. The next test measures how much of that a model recovers.

Limits of this test: abstracts only, so it measures paper selection and not passage search. Random arXiv papers in the same three categories are harder than random papers from other fields and easier than a corpus built around our 15 topics. The 28 questions are a small sample, and the 9,777 setting is a single sample.

### LLM rerank of the hybrid shortlist

`src/rerank_scaling.py` keeps the hybrid top 50 and lets the answer model (Sonnet) pick 3 papers from their numbered titles and abstracts. Paper short names are hidden, so a corpus paper has no label advantage over a distractor. Tables are in `runs/rerank_scaling.md` and `runs/rerank_scaling_bge-m3.md`. Each setting is one random sample of distractors (seed 0), so the hybrid rows differ slightly from the 5-sample means above.

Share of needed papers selected (28 questions):

| Embedder | Distractors | Hybrid top 3 | Hybrid top 50 | Reranked 3 |
|---|---|---|---|---|
| nomic | 1,000 | 0.76 | 0.99 | 0.99 |
| nomic | 9,777 | 0.53 | 0.88 | 0.88 |
| bge-m3 | 1,000 | 0.85 | 0.99 | 0.99 |
| bge-m3 | 9,777 | 0.69 | 0.89 | 0.89 |

- **The reranker recovers everything the shortlist holds.** Its 3 picks match the share found anywhere in the top 50 in all four settings, so at 9,777 distractors it lifts the top 3 from 0.53 to 0.88 (nomic) and from 0.69 to 0.89 (bge-m3).
- **The remaining loss is shortlist recall.** About 11% of needed papers are not in the top 50 at 9,777 distractors. A longer shortlist is the lever. With nomic, a top-100 shortlist lifts the share selected at 9,777 distractors from 0.88 to 0.97, at $0.18 per question (twice the cost of top 50). Top 200, and top 100 with bge-m3, are not run yet.
- **Cross-source questions recover most.** With nomic they go from 0.00 in the hybrid top 3 to 0.71, and with bge-m3 from 0.57 to 0.86.
- **The cost is one extra call per question.** Each setting of 28 calls cost $2.56 to $2.63 at list price, about $0.09 per question, with 50 abstracts (roughly 20k tokens) per prompt. That is more than the $0.05 of a top-5 chunk answer and less than reading 3 whole papers.
- **Limits.** One sample of distractors, 28 questions, and the reranker is the same model family as the answerer and the graders. Many questions name their paper ("the ResNet paper"), which helps a model that reads titles, so questions that do not name a paper would likely do worse.

## A test of the Self-Route idea on our runs

This offline simulation uses existing answers and costs, with the 28 text-involving questions, and no new model calls. The trigger is the keyword heuristic for abstention wording in `src/evaluate.py`.

| Policy | Text-involving score | Mean cost per question | Escalated |
|---|---|---|---|
| Always top-5 chunks (`baseline_repeat`) | 62.5% | $0.051 | 0 of 28 |
| Top-5 chunks, escalate to `no_embedding` | 80.4% | $0.227 | 17 of 28 |
| Always `no_embedding` | 87.5% | $0.276 | 28 of 28 |

The trigger fires on 61% of questions. Four of the 17 escalated answers already scored 2, and 6 of the 11 kept answers did not. The simulation saves 18% of cost and loses 7 points, so the crude trigger does not make escalation worthwhile here. A better signal, such as a verifier that checks whether the cited pages support each claim, is untested.

## Proposed experiments

1. **LLM rerank at paper level.** On the distractor corpus, take the top 50 from hybrid search and let a model pick 3, then measure papers retrieved at N=3. The hybrid top 10 already holds 0.72 of the needed papers at 9,777 distractors, so the reranker has room to help.
2. **Chunk search over distractor full text.** The test above used abstracts only. Downloading and chunking a few thousand PDFs would show how flat top-K behaves at scale.
3. **Per-paper sub-questions** on the 9 cross-paper questions, against the 83.3% of whole-paper reading.
4. **A verifier-based escalation trigger**, compared with the keyword trigger above.

## Evidence quality

Literature figures are as the authors report them, checked against each paper's abstract or summary. LitSearch's +4.4 for GPT-4o reranking may be points or a relative gain, and IRCoT's "up to 21 points" is from the final ACL version (v1 said 22 and 16). The Anthropic and index-comparison figures come from vendor posts and are not independent. The comparisons that matter here come from `README.md` and the files in `runs/`.
