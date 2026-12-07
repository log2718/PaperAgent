# Grades: runs/token_qwen3

Score = points / (2 x questions); 0 wrong, 1 correct but incomplete, 2 correct and complete (evaluation/grading_rubric.md).

| Group | Score |
|---|---|
| all | 61.4% (n=35) |
| text-involving | 57.1% (n=28) |
| source: text-only | 52.4% (n=21) |
| source: table-only | 78.6% (n=7) |
| source: text+table | 71.4% (n=7) |
| type: conceptual | 50.0% (n=6) |
| type: cross-paper | 38.9% (n=9) |
| type: cross-source | 71.4% (n=7) |
| type: factual | 75.0% (n=4) |
| type: insufficient-evidence | 75.0% (n=2) |
| type: tabular | 78.6% (n=7) |

Distribution: 2 x 10, 1 x 23, 0 x 2.
Failure modes (score below 2): generation_error 9, partial_retrieval 7, retrieval_miss 6, sql_error 3

| ID | Source | Score | Failure mode | Missing / wrong / citation issues |
|---|---|---|---|---|
| Q01 | text-only | 2 | none |  |
| Q02 | text-only | 1 | generation_error | Labels the Section 4.2 text figures (e.g. 44.46, 35.32) as 'best-accuracy level' values and implies Table 1 has a Best column holding them; the paper does not explain the text/table discrepancy, so th |
| Q03 | text-only | 2 | none |  |
| Q04 | text-only | 1 | generation_error | Article-summary step of the four-step pipeline; Six articles per day (three random, three hot topics); Two TF and two MC pairs generated per article with few-shot prompting; Model assignment is garble |
| Q06 | text-only | 1 | generation_error | Per-layer complexity values from Table 1 sourced to the paper (mentioned only as outside knowledge not in the passages); Recurrent maximum path length O(n); Restricted self-attention over a neighbourh |
| Q07 | text-only | 1 | generation_error | Lists the target network's SimCLR stabilization effect (+1.6 points) as a separate mechanism credited with preventing collapse; the paper ties that gain to stabilization in a contrastive setting, and  |
| Q08 | text-only | 1 | partial_retrieval | Step counts (BN-Baseline 13.3M, BN-x5 2.1M vs Inception 31.0M) and BN-x30 74.8%; BN-x5-Sigmoid 69.8% result; Learning-rate decay, LRN removal, shuffling and photometric-distortion changes; Conjecture  |
| Q09 | text-only | 1 | partial_retrieval | Theory detail: epsilon-straight transitions control the condition number of the planning Hessian, giving linear convergence of gradient descent |
| Q11 | text-only | 1 | retrieval_miss | Transformer input: embeds discrete tokens (contrast not stated); Transformer uses fixed sinusoidal position encodings (learned nearly identical); Transformer post-norm LayerNorm(x + Sublayer(x)); Tran |
| Q12 | text-only | 1 | partial_retrieval | MAE uses a lightweight decoder and MSE loss computed only on masked patches; MAE normalised-pixel target (85.4 vs 84.9 FT, 73.9 vs 73.5 LP); I-JEPA target encoder is an EMA of the context encoder; pre |
| Q13 | text-only | 1 | retrieval_miss | Distillation targets: temperature-softened class probabilities from an already-trained cumbersome model (ensemble or large dropout-regularised net); Distilled model trained at the same high temperatur |
| Q14 | text-only | 1 | retrieval_miss | Stop-gradient is used for collapse prevention, citing Grill et al. 2020 (BYOL), chosen because it needs no negatives or extra hyper-parameters; collapse still possible in theory; ResNet paper: residua |
| Q15 | text-only | 1 | retrieval_miss | BYOL baseline probabilities: blur 1.0 (T) / 0.1 (T'), solarization 0.0 / 0.2, which match BabyCL; Crop-scale difference (0.2 vs 8%) and matching grayscale 0.2; BYOL achieves state of the art without n |
| Q16 | text-only | 0 | retrieval_miss | Daily Oracle uses BM25 retrieving top 5 articles truncated to 512 words; BM25 comes close to perfect scores on LIMIT; Dense single-vector models rarely reach 20% recall@100 (full) and fail even at rec |
| Q17 | text-only | 1 | generation_error | Average Fleiss' kappa 0.26 (fair agreement); 85.00% LLM-human agreement on the final accept/reject decision (threshold 13); FIRE-Bench validation on a 33% subset of reference instances |
| Q18 | text-only | 2 | none |  |
| Q20 | text-only | 1 | partial_retrieval | Does not state that the paper names agent-based approaches only as future work / an intended direction |
| Q21 | table-only | 2 | none |  |
| Q23 | table-only | 2 | none |  |
| Q24 | table-only | 1 | generation_error | Says a3_in1k has the lowest mean top-1 of the five tags; its mean (75.94) is fourth of five, and tv_in1k is lowest (74.99) |
| Q25 | table-only | 1 | sql_error | Spurious extra 50->101 row (0.764 gain / 3.48 GMACs = 0.2195); Spurious extra 34->50 row (4.310 gain / 0.68 GMACs = 6.338) |
| Q27 | table-only | 2 | none |  |
| Q29 | table-only | 1 | sql_error | Identity of the best rows (mobilenetv4_conv_medium...384, tiny_vit_21m_512, eva02_large_patch14_448); Parameter counts / ~31x fewer parameters for the under-10M model vs the overall best; Says the lar |
| Q30 | table-only | 2 | none |  |
| Q31 | text+table | 1 | generation_error | Claims the smaller B/8 batch size (768 vs 1024) means the real equal-batch slowdown would be even larger; a smaller batch would if anything lower per-sample throughput, so the claim is unsupported |
| Q32 | text+table | 2 | none |  |
| Q34 | text+table | 1 | partial_retrieval | Encoder processes only the visible patches not stated |
| Q35 | text+table | 1 | sql_error | Gains for vit_base_patch16_384 (+4.908), vit_base_patch32_224 (+5.824), vit_base_patch32_384 (+4.608) and vit_small_patch16_384 (+2.684); query restricted to two architectures |
| Q37 | text+table | 2 | none |  |
| Q39 | text+table | 2 | none |  |
| Q40 | text+table | 1 | generation_error | Lists vgg16 as having the 'highest GMACs (15.47)'; vgg19 has the highest (19.63), which the answer itself corrects in the next paragraph |
| Q42 | text-only | 1 | generation_error | individual few-shot averages of the three smaller GPT-3 models (25.9 / 24.9 / 26.0) beyond 'around 25%'; GPT-3 X-Large zero-shot accuracy of about 37.7%; caveat that the comparisons are not controlled |
| Q43 | text-only | 0 | retrieval_miss | MMLU entropy/accuracy memorization check (r = -0.43 zero-shot, -0.56 few-shot), 'suggests' exact questions not memorized, Wikipedia exposure caveat; SWE-bench before/after-2023 resolve-rate comparison |
| Q44 | text-only | 1 | partial_retrieval | reason for BM25: dense retrieval ill-suited to very long keys and queries; the paper's stated reason that performance drops despite higher recall because models are ineffective at localizing problemat |
| Q45 | text-only | 1 | partial_retrieval | BatchNorm paper's explicit statement that each mini-batch produces estimates of the mean and variance of each activation used for normalization and in backpropagation (p.3); BYOL footnote that the onl |
