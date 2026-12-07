# Adjudication of grader disagreements

Every one of the 35 development questions was graded blind by two graders: Opus (`grades.jsonl`) and Sonnet with fresh context (`grades_second.jsonl`). They gave the same score for 160 of 182 candidates (`agreement.md`). The 22 disagreements, all of one point, were settled against the rubric by reading the reference, the notes and the candidate answers. The settling was done by the model that ran this session, not by a person. `grades_adjudicated.jsonl` is `grades.jsonl` with the 7 changes, which take the second grader's record. The first ten rows were settled in the earlier pass on 9 questions and are unchanged.

| Candidate | Opus | Sonnet | Final | Reason |
|---|---|---|---|---|
| Q01 B, C, E | 2 | 1 | 2 | The missing points (zero-padded identity shortcuts, the 3x longer training check) are asides in the reference, not what the question asks. |
| Q13 A, B, D | 2 | 1 | 2 | The missing details (lower weight on the label term, temperature 1 afterwards, stop-gradient) go beyond the asked points. A states the label use loosely but not wrongly. |
| Q20 E | 2 | 1 | 2 | Calls Claude 2 at 1.96% the best BM25 result, which is the paper's own wording and is cited. Candidates B and F make the same statement and score 2. |
| Q32 E | 1 | 2 | 2 | Floats a bottleneck explanation but marks it unconfirmed. The reference only forbids asserting a cause. Candidate C asserts it more strongly and stays at 1. |
| Q45 A, D | 1 | 2 | 2 | The mini-batch-statistics claim is correct and supported by the retrieved p.8 text they quote. The BYOL half is complete. |
| Q02 E | 2 | 1 | 1 | Says the 2.30 table gain "matches" the text's 2.6-point gain. The notes say the two sources disagree, and the answer itself listed the differing text figures. A wrong peripheral claim caps the score at 1. |
| Q06 B, D | 1 | 0 | 1 | Both retrieved only p.7-8 and mostly abstain, but they report correct convolution facts from the passage (cost and path length), and B names the three desiderata. That is something toward the key points, so not a full abstention. |
| Q07 E | 1 | 2 | 1 | The closing summary says either component "can substitute for the other", but only the target network can be replaced (by a near-optimal predictor). A loose peripheral claim caps the score at 1. |
| Q08 A | 1 | 2 | 1 | Omits the higher test accuracy on MNIST, the 13.3M against 31.0M step counts, and the gradient-propagation caveat on p.5. Its "not established" part comes only from the conclusion. |
| Q08 C | 1 | 2 | 1 | Complete except the ImageNet sigmoid result (BN-x5-Sigmoid 69.8% against Inception never above 1/1000), which the reference lists as evidence. |
| Q09 A | 2 | 1 | 2 | The notes say the explanation is graded mainly and the "not uniform" concern is no longer graded in detail. A gives the Euclidean-versus-geodesic point, conditioning, the linear-dynamics analysis and the loss landscape, and quotes the paper's own "consistently improves". |
| Q29 B | 1 | 2 | 2 | The question asks for three top-1 values and how they compare. All values and differences are correct. The model names and parameter counts are in the reference but not asked for, and the query returned only maxima. |
| Q37 A | 2 | 1 | 1 | Calls the ResNet rows "standard ImageNet-1k-trained" although its own best ResNet-50 row (fb_swsl_ig1b_ft_in1k) uses extra data. It also never says the accuracy gap tracks pre-training data and recipe. |
| Q37 C | 2 | 1 | 2 | Names the rows with correct values and ratios, says the data compare inference with pre-training compute on different checkpoints and recipes, and says it neither confirms nor refutes the claim. Candidate E does the same and scores 2 under both graders. |
| Q40 C | 1 | 2 | 1 | Says the paper's main classification table only compares plain against residual nets and ResNet depths. Table 3 lists VGG-16 error rates. A wrong peripheral claim caps the score at 1. |
| Q43 C | 1 | 2 | 2 | Gives all three checks, findings and hedges, including the r values, the pre- and post-2023 split with the GPT-4 exception, and the "rather than proving its absence" wording. The missing items (the promised list of question sources, collecting new instances later) are asides, as in Q01. |

Summary: of 22 disagreements, Opus scored higher in 13 and Sonnet in 9. The final score matches Opus in 15 and Sonnet in 7.

## Correction after the grader validation test

The test in `runs/_grading/validation_test/` found one grading error that both graders had missed, so it is not one of the 22 disagreements. The answer shared by `baseline`, `chunk_paragraph`, `chunk_paragraph_matched`, `chunk_paper` and `no_embedding` on Q24 (label B) ends by saying `a3_in1k` has "the lowest mean top-1 of the five tags". Its mean (75.94) is fourth of five, and `tv_in1k` is lowest (74.99). The rubric caps an answer with a wrong peripheral claim at 1, so Q24 B changed from 2 to 1 in `grades_adjudicated.jsonl` (flagged `"adjudicated": true`). `baseline_repeat` answered Q24 without that claim and keeps its 2. This lowers the "All" score of the five runs by 1.4 points and leaves the ordering unchanged.

## Added runs: `token_k20`, `token_bge-m3`, `token_qwen3`

Three runs were added after the first nine-run grading (2026-12-06). `token_k20` takes the top 20 token chunks. `token_bge-m3` and `token_qwen3` are the baseline configuration with bge-m3 and Qwen3-Embedding-0.6B in place of nomic. The grading used the same rubric, two graders and blind packets, with one difference: the packets held only the new answers that differ from every earlier answer to the same question (84 candidates on 28 questions, labels G to I). An identical answer keeps its earlier label and grade. The graders therefore saw three candidates per question and not the earlier six, so scores of the new runs were not calibrated against the earlier answers in the same packet.

Opus (`grades_new.jsonl`) and a fresh Sonnet (`grades_second_new.jsonl`) agreed on 75 of 84 candidates (89.3%, quadratic-weighted kappa 0.833, `agreement_new.md`). Over all 266 candidates the figures are 235 (88.3%) and 0.825. The 9 disagreements were each one point and were settled against the rubric the same way as above. `grades_adjudicated.jsonl` now holds all 266 grades, and the new records are appended unchanged except where the final score follows the second grader.

| Candidate | Opus | Sonnet | Final | Reason |
|---|---|---|---|---|
| Q07 I | 1 | 2 | 1 | Lists the target network's +1.6 SimCLR stabilisation as a separate anti-collapse mechanism and says the predictor keeps the regression target non-trivial. The ablation shows the target network alone does not prevent collapse. A wrong peripheral claim caps the score at 1, as for Q07 E. |
| Q08 G | 1 | 2 | 1 | Omits the ImageNet sigmoid result (BN-x5-Sigmoid 69.8% against Inception never above 1/1000), which the reference lists as evidence. Q08 C was settled the same way. |
| Q08 H | 1 | 2 | 1 | Same omission as Q08 G. |
| Q12 I | 1 | 2 | 2 | Gives what each method predicts, both losses, Table 7 with the 500 against 800 epoch caveat, and the normalised pixels. The missing exponential-moving-average detail and the 7% and 5x figures go beyond what the question asks, as in Q01. |
| Q18 G | 1 | 2 | 2 | Abstains, quotes the paper's "we have not yet shown" sentence, and separates the 4.4% relative ensemble gain with a citation. That is the ensemble result the reference lists, in relative form. Candidates H and I score 2 without the speech result. |
| Q32 H | 2 | 1 | 2 | Values, differences and the largest gap are exact. It floats projection shortcuts as a cause and says the evidence does not confirm it, which the reference allows (compare Q32 E). The missing multiply-add definition is not asked. |
| Q34 H | 2 | 1 | 1 | Omits that the MAE encoder processes only the visible patches, which the reference includes in the pre-training task the question asks for. Candidate I includes it. |
| Q40 H | 1 | 2 | 2 | Names the resnet152.a1h_in1k row for top-1. Q40 D names the same row and scores 2. The page cited for the paper quote is supported by a retrieved passage. |
| Q40 I | 1 | 2 | 1 | A bullet lists vgg16 as having the highest GMACs, which is wrong, and a later paragraph corrects it. A garbled wrong claim caps the score at 1, as for Q40 A. |

Summary: of 9 disagreements, Sonnet scored higher in 7 and Opus in 2. The final score matches Opus in 5 and Sonnet in 4.
