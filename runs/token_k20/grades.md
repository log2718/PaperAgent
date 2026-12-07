# Grades: runs/token_k20

Score = points / (2 x questions); 0 wrong, 1 correct but incomplete, 2 correct and complete (evaluation/grading_rubric.md).

| Group | Score |
|---|---|
| all | 77.1% (n=35) |
| text-involving | 76.8% (n=28) |
| source: text-only | 69.0% (n=21) |
| source: table-only | 78.6% (n=7) |
| source: text+table | 100.0% (n=7) |
| type: conceptual | 75.0% (n=6) |
| type: cross-paper | 50.0% (n=9) |
| type: cross-source | 100.0% (n=7) |
| type: factual | 87.5% (n=4) |
| type: insufficient-evidence | 100.0% (n=2) |
| type: tabular | 78.6% (n=7) |

Distribution: 2 x 20, 1 x 14, 0 x 1.
Failure modes (score below 2): generation_error 9, partial_retrieval 3, sql_error 2, retrieval_miss 1

| ID | Source | Score | Failure mode | Missing / wrong / citation issues |
|---|---|---|---|---|
| Q01 | text-only | 2 | none |  |
| Q02 | text-only | 1 | generation_error | States the gap 57.45 - 44.46 is 'roughly 13 percentage points'; that difference is 10.99 (the Table 1 gap is 13.93). |
| Q03 | text-only | 2 | none |  |
| Q04 | text-only | 2 | none |  |
| Q06 | text-only | 1 | generation_error | Per-layer complexity values from Table 1 (self-attention O(n^2*d), recurrent O(n*d^2), convolutional O(k*n*d^2)); Explicit maximum path lengths O(1) for self-attention vs O(n) for recurrent |
| Q07 | text-only | 2 | none |  |
| Q08 | text-only | 1 | generation_error | BN-x5-Sigmoid reaches 69.8% while Inception with sigmoid never exceeds 1/1000 (evidence tied to reduced covariate shift) |
| Q09 | text-only | 2 | none |  |
| Q11 | text-only | 1 | generation_error | ViT MLP uses GELU (answer says not specified although ViT p.4 was retrieved); Transformer's sinusoidal positional encoding is asserted from outside knowledge; the cited Transformer p.1-2 passage (an a |
| Q12 | text-only | 2 | none |  |
| Q13 | text-only | 1 | generation_error | Distilled model trained at the same high temperature and uses T=1 afterwards; Considerably lower weight on the hard-label cross-entropy term; BYOL stop-gradient on the target branch and predictor only |
| Q14 | text-only | 1 | partial_retrieval | ResNet paper: residual learning with shortcut connections to ease optimisation of deeper networks; ViT paper: image-patch embeddings fed to a standard Transformer encoder of alternating self-attention |
| Q15 | text-only | 1 | retrieval_miss | BYOL per-view probabilities: blur 1.0/0.1, solarization 0.0/0.2, matching BabyCL; Crop-scale difference (0.2 vs 8%) and matching grayscale 0.2; BabyCL cites Zhuang et al. finding negative-sampling con |
| Q16 | text-only | 0 | generation_error | Daily Oracle uses BM25 retrieving top 5 articles truncated to 512 words; Unclear how to apply sparse models to instruction-following or reasoning tasks; Suggests Daily Oracle's retriever is an OpenAI  |
| Q17 | text-only | 1 | generation_error | FIRE-Bench human validation on a 33% subset: precision 0.95, recall 0.86, F1 0.89; Daily Oracle 85.00% accuracy on the final accept/reject decision |
| Q18 | text-only | 2 | none |  |
| Q20 | text-only | 2 | none |  |
| Q21 | table-only | 2 | none |  |
| Q23 | table-only | 2 | none |  |
| Q24 | table-only | 1 | generation_error | Says a3_in1k has the lowest mean top-1 of the five tags; its mean (75.94) is fourth of five, and tv_in1k is lowest (74.99) |
| Q25 | table-only | 1 | sql_error | Spurious extra 50->101 row (0.764 gain / 3.48 GMACs = 0.2195); Spurious extra 34->50 row (4.310 gain / 0.68 GMACs = 6.338) |
| Q27 | table-only | 2 | none |  |
| Q29 | table-only | 1 | sql_error | Identity of the best rows (mobilenetv4_conv_medium...384, tiny_vit_21m_512, eva02_large_patch14_448); Parameter counts / ~31x fewer parameters for the under-10M model vs the overall best; Says the lar |
| Q30 | table-only | 2 | none |  |
| Q31 | text+table | 2 | none |  |
| Q32 | text+table | 2 | none |  |
| Q34 | text+table | 2 | none |  |
| Q35 | text+table | 2 | none |  |
| Q37 | text+table | 2 | none |  |
| Q39 | text+table | 2 | none |  |
| Q40 | text+table | 2 | none |  |
| Q42 | text-only | 1 | generation_error | GPT-3 X-Large zero-shot accuracy of about 37.7%; caveat that the data-size explanation is only a suggestion and the comparisons are not controlled (different architectures, fine-tuning data, few-shot  |
| Q43 | text-only | 1 | partial_retrieval | MMLU entropy/accuracy memorization check (r = -0.43 zero-shot, -0.56 few-shot), 'suggests' exact questions not memorized, Wikipedia exposure caveat, promised list of question sources; SWE-bench before |
| Q44 | text-only | 2 | none |  |
| Q45 | text-only | 1 | partial_retrieval | BatchNorm paper's explicit statement that each mini-batch produces estimates of the mean and variance of each activation, which are used for normalization and participate in backpropagation (p.3); The |
