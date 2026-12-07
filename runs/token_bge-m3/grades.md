# Grades: runs/token_bge-m3

Score = points / (2 x questions); 0 wrong, 1 correct but incomplete, 2 correct and complete (evaluation/grading_rubric.md).

| Group | Score |
|---|---|
| all | 61.4% (n=35) |
| text-involving | 57.1% (n=28) |
| source: text-only | 54.8% (n=21) |
| source: table-only | 78.6% (n=7) |
| source: text+table | 64.3% (n=7) |
| type: conceptual | 58.3% (n=6) |
| type: cross-paper | 38.9% (n=9) |
| type: cross-source | 64.3% (n=7) |
| type: factual | 75.0% (n=4) |
| type: insufficient-evidence | 75.0% (n=2) |
| type: tabular | 78.6% (n=7) |

Distribution: 2 x 10, 1 x 23, 0 x 2.
Failure modes (score below 2): generation_error 10, partial_retrieval 7, retrieval_miss 6, sql_error 2

| ID | Source | Score | Failure mode | Missing / wrong / citation issues |
|---|---|---|---|---|
| Q01 | text-only | 2 | none |  |
| Q02 | text-only | 1 | generation_error | Offline CVCL Table 1 value 57.31 +/- 1.13 (treated as unconfirmable truncated row); Presents the Section 4.2 figures as 'Peak (Best) accuracies' and computes 'Best' gaps from them; the paper does not  |
| Q03 | text-only | 2 | none |  |
| Q04 | text-only | 1 | generation_error | Article-summary step of the four-step pipeline; Six articles per day (three random, three hot topics); Two TF and two MC pairs generated per article with few-shot prompting; Lists only three construct |
| Q06 | text-only | 1 | generation_error | Per-layer complexity values from Table 1 (self-attention O(n^2*d), recurrent O(n*d^2), convolutional O(k*n*d^2)) |
| Q07 | text-only | 2 | none |  |
| Q08 | text-only | 1 | generation_error | BN-x5-Sigmoid reaches 69.8% while Inception with sigmoid never exceeds 1/1000 (evidence tied to reduced covariate shift); Conjecture that BN brings layer Jacobian singular values close to 1 |
| Q09 | text-only | 1 | partial_retrieval | How the curvature regularizer works (cosine similarity between consecutive latent velocities); Theory detail: epsilon-straight transitions control the condition number of the planning Hessian, giving  |
| Q11 | text-only | 1 | partial_retrieval | ViT uses standard learnable 1D position embeddings vs Transformer's fixed sinusoidal encodings (Transformer side missing); Transformer post-norm LayerNorm(x + Sublayer(x)) vs ViT pre-norm (Transformer |
| Q12 | text-only | 1 | partial_retrieval | Table 7 numbers: 66.9 (target-encoder output) vs 40.7 (pixels), ViT-L/16, 500 vs 800 epochs; MAE lightweight decoder and MSE on masked patches only; normalised pixels; I-JEPA target encoder is an EMA  |
| Q13 | text-only | 1 | retrieval_miss | Distillation targets: temperature-softened class probabilities from an already-trained cumbersome model (ensemble or large dropout-regularised net); Distilled model trained at the same high temperatur |
| Q14 | text-only | 1 | partial_retrieval | ResNet paper: residual learning with shortcut connections to ease optimisation of deeper networks; BYOL paper: predictor plus slow-moving-average target avoid collapse without negative pairs; Temporal |
| Q15 | text-only | 1 | retrieval_miss | BabyCL blur 1.0 on view 1 and 0.1 on view 2, solarization 0.2 on view 2; BYOL baseline blur 1.0/0.1 and solarization 0.0/0.2, matching BabyCL; BabyCL uses SimCLR and InfoNCE objectives (negatives) and |
| Q16 | text-only | 1 | retrieval_miss | Daily Oracle uses BM25 retrieving top 5 articles truncated to 512 words, restricted by resolution date and RAG cutoff; Dense models rarely reach 20% recall@100 in the full setting and fail even at rec |
| Q17 | text-only | 0 | retrieval_miss | Daily Oracle: 4 annotators on 30 TF + 30 MC pairs; Fleiss' kappa 0.26; 89.52% accuracy across principles; 85.00% on final decision; FIRE-Bench: human validation on 33% subset; precision 0.95, recall 0 |
| Q18 | text-only | 2 | none |  |
| Q20 | text-only | 1 | partial_retrieval | Does not state that the paper names agent-based approaches only as future work / an intended direction (p.10 future-work passage not retrieved) |
| Q21 | table-only | 2 | none |  |
| Q23 | table-only | 2 | none |  |
| Q24 | table-only | 1 | generation_error | Says a3_in1k has the lowest mean top-1 of the five tags; its mean (75.94) is fourth of five, and tv_in1k is lowest (74.99) |
| Q25 | table-only | 1 | sql_error | Spurious extra 50->101 row (0.764 gain / 3.48 GMACs = 0.2195); Spurious extra 34->50 row (4.310 gain / 0.68 GMACs = 6.338) |
| Q27 | table-only | 2 | none |  |
| Q29 | table-only | 1 | sql_error | Identity of the best rows (mobilenetv4_conv_medium...384, tiny_vit_21m_512, eva02_large_patch14_448); Parameter counts / ~31x fewer parameters for the under-10M model vs the overall best; Says the lar |
| Q30 | table-only | 2 | none |  |
| Q31 | text+table | 1 | retrieval_miss | Paper's statement that sequence length is inversely proportional to the square of patch size, so smaller patches are more expensive (not retrieved; answer says it is absent) |
| Q32 | text+table | 1 | generation_error | States ResNet-152's gap (0.26) is smaller than ResNet-101's (0.23) and that the gap grows with depth from 18 to 101, both contradicted by its own table |
| Q34 | text+table | 1 | partial_retrieval | MAE default masking ratio of 75% (high masking ratio); Encoder operates only on the visible patches |
| Q35 | text+table | 2 | none |  |
| Q37 | text+table | 1 | generation_error | ViT-B/16 uses more per-image GMACs than every ResNet (1.5-4.3x), which cuts against reading the data as supporting the claim; Says the comparison is 'directionally in line' with the paper's claim that |
| Q39 | text+table | 2 | none |  |
| Q40 | text+table | 1 | generation_error | Like-for-like top-1 with torchvision weights (resnet152.tv_in1k 78.33); it compares the a1h_in1k recipe row to tv_in1k VGG without noting the recipe difference; Claims timm GMACs differ in absolute te |
| Q42 | text-only | 1 | generation_error | GPT-3 X-Large zero-shot accuracy of about 37.7%; caveat that the comparisons are not controlled (different architectures, fine-tuning data and evaluation regimes); States the smaller GPT-3 models lie  |
| Q43 | text-only | 0 | retrieval_miss | MMLU entropy/accuracy memorization check (r = -0.43 zero-shot, -0.56 few-shot), 'suggests' exact questions not memorized, Wikipedia exposure caveat; SWE-bench before/after-2023 resolve-rate comparison |
| Q44 | text-only | 1 | generation_error | oracle-collapsed setting results (GPT-4 1.3% to 3.4%, Claude 2 4.8% to 5.9%); the paper's stated reason that performance drops despite higher recall because models are ineffective at localizing proble |
| Q45 | text-only | 1 | partial_retrieval | BatchNorm paper: during training each mini-batch produces estimates of the mean and variance of each activation used for normalization; BYOL footnote that the only batch-size dependency in its pipelin |
