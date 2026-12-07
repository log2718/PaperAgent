# Report: runs/token_bge-m3

35 questions, 0 errors, mean latency 21.3 s.

| Source type | Retrieval page hit | SQL value overlap | Answers with abstention wording |
|---|---|---|---|
| text-only | 0.65 (n=21) | - | 11 of 21 |
| table-only | - | 0.71 (n=7) | 0 of 7 |
| text+table | 0.55 (n=7) | 0.82 (n=7) | 3 of 7 |

Insufficient-evidence questions (Q18, Q20): 2 of 2 answers use abstention wording (keyword heuristic, check by reading).

Diagnostics are heuristics, not grades. *Retrieval page hit*: share of the workbook's gold evidence pages covered by retrieved chunks. *SQL value overlap*: share of cells of the workbook's reference SQL result that also appear in the system's result. Grade answers by reading them against the reference.

## Q21 (table-only, tabular, medium, answerable: yes)

**Question.** Among result rows with at most 30 million parameters, which three have the highest ImageNet-Sketch top-1, and what is each one's ImageNet validation top-1?

**Reference answer.** 1) resnext50_32x4d.fb_swsl_ig1b_ft_in1k (224 px, 25.03M params): Sketch 50.532, validation 82.162. 2) resnet50.fb_swsl_ig1b_ft_in1k (224 px, 25.56M): Sketch 49.516, validation 81.146. 3) tiny_vit_21m_512.dist_in22k_ft_in1k (512 px, 21.27M): Sketch 47.238, validation 86.444. The model with the highest Sketch score is not the one with the highest validation accuracy.

**System answer.** Based on the database query results, among models with ≤30M parameters, the three with the highest ImageNet-Sketch top-1 accuracy are:

1. **resnext50_32x4d.fb_swsl_ig1b_ft_in1k** — ImageNet-Sketch top-1: 50.532; ImageNet validation top-1: 82.162
2. **resnet50.fb_swsl_ig1b_ft_in1k** — ImageNet-Sketch top-1: 49.516; ImageNet validation top-1: 81.146
3. **tiny_vit_21m_512.dist_in22k_ft_in1k** — ImageNet-Sketch top-1: 47.238; ImageNet validation top-1: 86.444

**SQL:** `SELECT model, top1_sketch, top1_val FROM model_results WHERE param_count_m <= 30 ORDER BY top1_sketch DESC LIMIT 3;` | overlap with reference result: 0.64
*9.0 s*

## Q23 (table-only, tabular, medium, answerable: yes)

**Question.** Among rows with ImageNet validation top-1 of at least 85%, which three lose the least accuracy when moving from ImageNet validation to ImageNet-Sketch?

**Reference answer.** 1) vit_so400m_patch14_siglip_gap_378.webli_ft_in1k (378 px): validation 89.056, Sketch 71.717, change -17.339. 2) vit_so400m_patch14_siglip_378.webli_ft_in1k (378 px): 89.41 to 71.489, change -17.921. 3) eva_giant_patch14_336.clip_ft_in1k (336 px): 89.462 to 71.2, change -18.262.

**System answer.** Based on the database query results, among models with ImageNet validation top-1 ≥ 85%, the three with the smallest accuracy drop (least negative top1_diff_sketch) moving to ImageNet-Sketch are:

| Rank | Model | Img Size | top1_val | top1_sketch | Drop (top1_diff_sketch) |
|---|---|---|---|---|---|
| 1 | vit_so400m_patch14_siglip_gap_378.webli_ft_in1k | 378 | 89.056 | 71.717 | -17.339 |
| 2 | vit_so400m_patch14_siglip_378.webli_ft_in1k | 378 | 89.41 | 71.489 | -17.921 |
| 3 | eva_giant_patch14_336.clip_ft_in1k | 336 | 89.462 | 71.2 | -18.262 |

So the ranking (least to slightly more loss) is:

1. **vit_so400m_patch14_siglip_gap_378.webli_ft_in1k** — drops 17.339 points (89.056 → 71.717)
2. **vit_so400m_patch14_siglip_378.webli_ft_in1k** — drops 17.921 points (89.41 → 71.489)
3. **eva_giant_patch14_336.clip_ft_in1k** — drops 18.262 points (89.462 → 71.2)

Interestingly, the model with the lowest absolute top1_val (89.056%) actually has the *smallest* drop to ImageNet-Sketch among these three, while the model with the highest top1_val (89.462%) has the largest drop — i.e., higher clean accuracy doesn't guarantee better sketch robustness in this top-tier group.

**SQL:** `SELECT model, img_size, top1_val, top1_sketch, top1_diff_sketch FROM model_results WHERE top1_val >= 85 AND top1_sketch IS NOT NULL ORDER BY top1_diff_sketch DESC LIMIT 3;` | overlap with reference result: 1.00
*12.8 s*

## Q24 (table-only, tabular, medium, answerable: yes)

**Question.** Consider the five ResNet depths (resnet18, 34, 50, 101, 152) at 224 px. Among weight tags that exist for all five depths, which tag has the highest mean ImageNet top-1, and which has the largest gap between resnet152 and resnet18?

**Reference answer.** Five tags exist for all five depths. Highest mean top-1: a1_in1k (78.36; depths 71.504, 76.42, 80.382, 81.494, 81.998), then a2_in1k 77.818, gluon_in1k 76.403, a3_in1k 75.936, tv_in1k 74.988. Largest resnet152-minus-resnet18 gap: a3_in1k at 12.298 points (68.25 to 80.548); the smallest is tv_in1k at 8.578.

**System answer.** Based on the database query results across the five weight tags that have entries for all five ResNet depths (18, 34, 50, 101, 152) at 224 px:

**Highest mean top-1 accuracy:** `a1_in1k`, with a mean top-1 of **78.3596%** across the five depths.

**Largest resnet152 − resnet18 gap:** `a3_in1k`, with a gap of **12.298** percentage points.

Supporting values from the query:

| weights_tag | mean_top1 | gap_152_18 |
|---|---|---|
| a1_in1k | 78.3596 | 10.494 |
| a2_in1k | 77.818 | 11.130 |
| gluon_in1k | 76.4032 | 8.868 |
| a3_in1k | 75.9364 | **12.298** |
| tv_in1k | 74.988 | 8.578 |

So `a1_in1k` is best on average accuracy, while `a3_in1k` shows the steepest improvement from resnet18 to resnet152, despite having the lowest mean top-1 of the five tags.

**SQL:** `WITH tagged AS (   SELECT     CASE       WHEN arch = 'resnet18' THEN 18       WHEN arch = 'resnet34' THEN 34       WHEN arch = 'resnet50' THEN 50       WHEN arch = 'resnet101' THEN 101       WHEN arch = 'resnet152' THEN 152     END AS depth,     weights_tag,     top1_val   FROM model_results   WHERE img_size = 224     AND arch IN ('resnet18','resnet34','resnet50','resnet101','resnet152') ), valid_tags AS (   SELECT weights_tag   FROM tagged   GROUP BY weights_tag   HAVING COUNT(DISTINCT depth) = 5 ), agg AS (   SELECT     t.weights_tag,     AVG(t.top1_val) AS mean_top1,     MAX(CASE WHEN t.depth = 152 THEN t.top1_val END) -     MAX(CASE WHEN t.depth = 18 THEN t.top1_val END) AS gap_152_18   FROM tagged t   JOIN valid_tags v ON t.weights_tag = v.weights_tag   GROUP BY t.weights_tag ) SELECT weights_tag, mean_top1, gap_152_18,   (SELECT weights_tag FROM agg ORDER BY mean_top1 DESC LIMIT 1) AS best_mean_tag,   (SELECT weights_tag FROM agg ORDER BY gap_152_18 DESC LIMIT 1) AS best_gap_tag FROM agg ORDER BY mean_top1 DESC;` | overlap with reference result: 0.94
*13.4 s*

## Q25 (table-only, tabular, hard, answerable: yes)

**Question.** For the ResNet depths with the a1_in1k weights at 224 px, going from each depth to the next one, how many ImageNet top-1 points are gained per added GMAC, and which step gives the least?

**Reference answer.** Ordering by GMACs gives resnet18 (1.82), resnet34 (3.67), resnet50 (4.11), resnet101 (7.83), resnet152 (11.56). Top-1 gain per added GMAC: 18 to 34: +4.916 for +1.85 GMACs = 2.657; 34 to 50: +3.962 for +0.44 = 9.005; 50 to 101: +1.112 for +3.72 = 0.299; 101 to 152: +0.504 for +3.73 = 0.135. The least is resnet101 to resnet152 (0.135 points per GMAC).

**System answer.** Based on the query over the `timm` database (ResNet architectures, `a1_in1k` weights, 224 px), here is the top‑1 gain per added GMAC for each consecutive depth transition (ordered ascending by top1_per_gmac):

| depth_from → depth_to | top1_gain (pts) | gmac_gain | top1 pts per GMAC |
|---|---|---|---|
| 101 → 152 | 0.504 | 3.73 | **0.1351** |
| 50 → 101 | 0.764 | 3.48 | 0.2195 |
| 50 → 101 | 1.112 | 3.72 | 0.2989 |
| 18 → 34 | 4.916 | 1.85 | 2.6573 |
| 34 → 50 | 4.310 | 0.68 | 6.3382 |
| 34 → 50 | 3.962 | 0.44 | 9.0045 |

(0.504/3.73 = 0.1351, 0.764/3.48 = 0.2195, 1.112/3.72 = 0.2989, 4.916/1.85 = 2.6573, 4.310/0.68 = 6.3382, 3.962/0.44 = 9.0045 — matching the `top1_per_gmac` column returned.)

**Least efficient step:** 101 → 152, at only ≈0.135 top‑1 points gained per added GMAC. This is the smallest value in the result set, meaning the jump from ResNet‑101 to ResNet‑152 buys the least accuracy improvement per unit of added compute among all the depth transitions in the table.

Note: the 50→101 and 34→50 transitions each appear twice with slightly different gains/GMACs — this is a direct artifact of the SQL result (likely from multiple matching architecture variants whose name encodes the same leading depth digits, e.g. different resnet50/resnet34 variants being grouped by `CAST(SUBSTR(arch,7) AS INTEGER)`), not something resolvable from the data given. The ranking and the identification of the worst step (101→152) are unaffected by this duplication.

**SQL:** `WITH r AS (   SELECT     mr.arch,     CAST(SUBSTR(mr.arch, 7) AS INTEGER) AS depth,     mr.top1_val,     bi.gmacs   FROM model_results mr   JOIN benchmark_infer bi     ON mr.arch = bi.arch AND mr.img_size = bi.img_size   WHERE mr.weights_tag = 'a1_in1k'     AND mr.img_size = 224     AND mr.arch LIKE 'resnet%'     AND SUBSTR(mr.arch, 7) GLOB '[0-9]*' ), steps AS (   SELECT     r1.depth AS depth_from,     r2.depth AS depth_to,     r2.top1_val - r1.top1_val AS top1_gain,     r2.gmacs - r1.gmacs AS gmac_gain,     (r2.top1_val - r1.top1_val) / (r2.gmacs - r1.gmacs) AS top1_per_gmac   FROM r r1   JOIN r r2     ON r2.depth = (       SELECT MIN(depth) FROM r r3 WHERE r3.depth > r1.depth     ) ) SELECT   depth_from,   depth_to,   top1_gain,   gmac_gain,   top1_per_gmac FROM steps ORDER BY top1_per_gmac ASC;` | overlap with reference result: 0.75
*23.5 s*

## Q27 (table-only, tabular, medium, answerable: yes)

**Question.** For the torchvision-style weights (tag tv_in1k) of the five ResNet depths at 224 px, how does the accuracy drop from ImageNet validation to ImageNet-V2 change with depth, and which depth has the largest drop?

**Reference answer.** ImageNet-V2 change (V2 top-1 minus validation top-1) by depth: resnet18 -12.402 (69.752 to 57.35), resnet34 -12.088, resnet50 -12.966, resnet101 -11.464, resnet152 -11.29. The largest drop is resnet50 (-12.966); the smallest is resnet152 (-11.29). The trend with depth is downward overall but not monotonic (resnet50 is worse than resnet34 and resnet18).

**System answer.** ## Accuracy drop (val → ImageNet‑V2) across ResNet depths (tv_in1k, 224 px)

| Depth | top1_val | top1_v2 | Drop (top1_diff_v2) |
|---|---|---|---|
| resnet18 | 69.752 | 57.35 | **‑12.402** |
| resnet34 | 73.298 | 61.21 | **‑12.088** |
| resnet50 | 76.156 | 63.19 | **‑12.966** |
| resnet101 | 77.404 | 65.94 | **‑11.464** |
| resnet152 | 78.33 | 67.04 | **‑11.290** |

(Values from the SQL query result on the `model_results` table, filtered to `weights_tag='tv_in1k'`, `img_size=224`, for the five `resnet*` architectures.)

### How the drop changes with depth
Ordering the rows by actual network depth (18 → 34 → 50 → 101 → 152), the magnitude of the val→V2 drop is **not monotonic**:

- 18 → 34: drop shrinks slightly (12.402 → 12.088)
- 34 → 50: drop jumps up (12.088 → 12.966), the biggest single‑step increase
- 50 → 101 → 152: drop shrinks steadily and substantially (12.966 → 11.464 → 11.290)

So the pattern is: a dip at resnet34, a peak at resnet50, and then a consistent decline for the two deepest models (101, 152), which have the smallest drops of the group.

### Largest drop
**resnet50** has the largest accuracy drop from ImageNet val to ImageNet‑V2: **76.156% → 63.19%, a fall of 12.966 percentage points** — larger than any of the other four depths (18, 34, 101, 152) in this result set.

**Caveat:** This is based only on the five rows returned by the query (single `tv_in1k` checkpoint per depth); the result does not explain *why* resnet50 shows the largest drop, since no additional passage evidence was provided beyond this table.

**SQL:** `SELECT model, arch, img_size, top1_val, top1_v2, top1_diff_v2 FROM model_results WHERE weights_tag = 'tv_in1k'   AND img_size = 224   AND arch IN ('resnet18', 'resnet34', 'resnet50', 'resnet101', 'resnet152') ORDER BY arch;` | overlap with reference result: 0.68
*19.0 s*

## Q29 (table-only, tabular, easy, answerable: yes)

**Question.** What is the highest ImageNet top-1 among rows with fewer than 10 million parameters, and how does it compare with the best row at 25 million parameters or fewer and the best row overall?

**Reference answer.** Under 10M parameters: mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k (384 px), 82.776 top-1, 9.72M params. At most 25M: tiny_vit_21m_512.dist_in22k_ft_in1k (512 px), 86.444, 21.27M (+3.668 points). Overall: eva02_large_patch14_448.mim_m38m_ft_in22k_in1k (448 px), 90.056, 305.08M params. Relative to the overall best, the under-10M model gives up 7.28 top-1 points with about 31x fewer parameters.

**System answer.** Based on the database query results:

- **Best under 10M parameters:** 82.776 top-1
- **Best under 25M parameters:** 86.444 top-1
- **Best overall:** 90.056 top-1

**Comparison:**
- Moving from the <10M to the ≤25M parameter tier, top-1 accuracy increases by 86.444 − 82.776 = **3.668 points**.
- Moving from the <10M tier to the best overall model, accuracy increases by 90.056 − 82.776 = **7.28 points**.
- The ≤25M tier is still 90.056 − 86.444 = **3.612 points** below the best overall result, indicating the top-performing model(s) in the database have more than 25M parameters.

So there is a clear trend of increasing top-1 accuracy with larger parameter budgets in this dataset, with the largest jump occurring between the sub-25M tier and the unrestricted best model.

**SQL:** `SELECT   (SELECT MAX(top1_val) FROM model_results WHERE param_count_m < 10) AS best_under_10m,   (SELECT MAX(top1_val) FROM model_results WHERE param_count_m <= 25) AS best_under_25m,   (SELECT MAX(top1_val) FROM model_results) AS best_overall;` | overlap with reference result: 0.20
*12.0 s*

## Q30 (table-only, tabular, hard, answerable: yes)

**Question.** At 224 px, using each model's listed ImageNet top-1 and its architecture's measured inference throughput (samples/s), which models are on the accuracy-throughput Pareto frontier (no other 224-px model has both higher-or-equal top-1 and higher-or-equal throughput, with at least one strictly higher), how many are there, and how many of them have top-1 of at least 85%?

**Reference answer.** There are 26 frontier rows out of 783 result rows at 224 px, running from eva_giant_patch14_224.clip_ft_in1k (88.896 top-1, 240.83 samples/s) to efficientvit_m0.r224_in1k (63.304, 77,772.14 samples/s). Eleven have top-1 of at least 85%: eva_giant_patch14_224.clip_ft_in1k, beitv2_large_patch16_224.in1k_ft_in22k_in1k, beit_large_patch16_224.in22k_ft_in22k_in1k, deit3_large_patch16_224.fb_in22k_ft_in1k, convnextv2_base.fcmae_ft_in22k_in1k, mambaout_base_plus_rw.sw_e150_in12k_ft_in1k, convnext_large.fb_in22k_ft_in1k, coatnet_2_rw_224.sw_in12k_ft_in1k, beitv2_base_patch16_224.in1k_ft_in22k_in1k, vit_base_patch16_clip_224.laion2b_ft_in12k_in1k, tiny_vit_21m_224.dist_in22k_ft_in1k.

**System answer.** Based on the SQL query result (timm database), there are **26 models** on the accuracy-throughput Pareto frontier at 224 px, and **11 of them** have top-1 ≥ 85%.

**Full frontier list (sorted by top1_val descending):**

| Model | top1_val | samples/sec |
|---|---|---|
| eva_giant_patch14_224.clip_ft_in1k | 88.896 | 240.83 |
| beitv2_large_patch16_224.in1k_ft_in22k_in1k | 88.406 | 875.21 |
| beit_large_patch16_224.in22k_ft_in22k_in1k | 87.486 | 877.09 |
| deit3_large_patch16_224.fb_in22k_ft_in1k | 86.99 | 881.59 |
| convnextv2_base.fcmae_ft_in22k_in1k | 86.752 | 961.39 |
| mambaout_base_plus_rw.sw_e150_in12k_ft_in1k | 86.642 | 1186.01 |
| convnext_large.fb_in22k_ft_in1k | 86.612 | 1214.27 |
| coatnet_2_rw_224.sw_in12k_ft_in1k | 86.582 | 1307.99 |
| beitv2_base_patch16_224.in1k_ft_in22k_in1k | 86.494 | 2714.29 |
| vit_base_patch16_clip_224.laion2b_ft_in12k_in1k | 86.204 | 3355.89 |
| tiny_vit_21m_224.dist_in22k_ft_in1k | 85.088 | 3790.67 |
| deit3_medium_patch16_224.fb_in22k_ft_in1k | 84.55 | 4876.31 |
| hgnetv2_b4.ssld_stage2_ft_in1k | 83.7 | 6126.27 |
| vit_base_patch32_clip_224.laion2b_ft_in12k_in1k | 83.304 | 12150.93 |
| levit_256.fb_dist_in1k | 81.506 | 13220.48 |
| levit_conv_192.fb_dist_in1k | 79.86 | 18017.24 |
| levit_conv_128.fb_dist_in1k | 78.488 | 20143.06 |
| shvit_s3.in1k | 77.356 | 25254.66 |
| levit_conv_128s.fb_dist_in1k | 76.534 | 30016.26 |
| levit_128s.fb_dist_in1k | 76.52 | 30353.33 |
| shvit_s2.in1k | 75.184 | 38960.54 |
| efficientvit_m3.r224_in1k | 73.394 | 40863.87 |
| shvit_s1.in1k | 72.78 | 48051.75 |
| efficientvit_m1.r224_in1k | 68.34 | 49531.88 |
| mobilenetv4_conv_small_050.e3000_r224_in1k | 64.778 | 57208.51 |
| efficientvit_m0.r224_in1k | 63.304 | 77772.14 |

**Count check:** 26 rows returned → `total_frontier_models = 26`.

**≥85% top-1 check (manual recount of the 11 flagged rows, each ≥85):**
88.896, 88.406, 87.486, 86.99, 86.752, 86.642, 86.612, 86.582, 86.494, 86.204, 85.088 → that's 11 models (all values ≥ 85), matching `frontier_models_top1_ge_85 = 11`.

The next model, tiny_vit_21m at 85.088, is the lowest-accuracy model still ≥85%; deit3_medium at 84.55 is just below the threshold.

This answer is based solely on the provided SQL query result from the timm database (no paper passages were supplied for this question).

**SQL:** `WITH data AS (     SELECT         mr.model,         mr.top1_val,         bi.samples_per_sec     FROM model_results mr     JOIN benchmark_infer bi         ON mr.arch = bi.arch        AND mr.img_size = bi.img_size     WHERE mr.img_size = 224       AND mr.top1_val IS NOT NULL       AND bi.samples_per_sec IS NOT NULL ), frontier AS (     SELECT d1.model, d1.top1_val, d1.samples_per_sec     FROM data d1     WHERE NOT EXISTS (         SELECT 1         FROM data d2         WHERE d2.top1_val >= d1.top1_val           AND d2.samples_per_sec >= d1.samples_per_sec           AND (d2.top1_val > d1.top1_val OR d2.samples_per_sec > d1.samples_per_sec)     ) ) SELECT     model,     top1_val,     samples_per_sec,     COUNT(*) OVER () AS total_frontier_models,     SUM(CASE WHEN top1_val >= 85 THEN 1 ELSE 0 END) OVER () AS frontier_models_top1_ge_85 FROM frontier ORDER BY top1_val DESC;` | overlap with reference result: 0.74
*33.0 s*

## Q01 (text-only, factual, medium, answerable: yes)

**Question.** In the ResNet paper's ImageNet comparison of 18-layer and 34-layer networks, how did the plain and residual versions differ, and why do the authors argue the plain network's problem is not caused by vanishing gradients?

**Reference answer.** The 34-layer plain net had higher error than the 18-layer plain net (top-1 validation error 28.54% vs 27.94%, Table 2) and higher training error throughout training; the authors call this the degradation problem. With identity shortcuts (zero-padded, so no extra parameters) the order reversed: the 34-layer ResNet reached 25.03% vs 27.88% for the 18-layer ResNet (2.8 points better). The authors argue the plain-net difficulty is unlikely to be vanishing gradients because the plain nets are trained with batch normalization, which keeps forward signals at non-zero variance, and they verified that backward gradients have healthy norms; they only conjecture that deep plain nets may have exponentially low convergence rates. Training 3x longer still showed degradation.

**System answer.** ## Difference between plain and residual networks

For the 18-layer and 34-layer comparison, the residual networks (ResNets) used "the same baseline architectures" as the plain nets, "expect that a shortcut connection is added to each pair of 3×3 filters" [ResNet, p.5]. Specifically, in this first comparison they "use identity mapping for all shortcuts and zero-padding for increasing dimensions (option A). So they have no extra parameter compared to the plain counterparts" [ResNet, p.5]. In other words, the two versions were identical in depth, width, and parameter count — the only structural change was the addition of identity shortcut connections.

## Results that motivate the question

With plain networks, "the deeper 34-layer plain net has higher validation error than the shallower 18-layer plain net" [ResNet, p.4-5], and "the 34-layer plain net has higher training error throughout the whole training procedure, even though the solution space of the 18-layer plain network is a subspace of that of the 34-layer one" [ResNet, p.5]. Numerically (10-crop testing), plain-18 top-1 error = 27.94% vs. plain-34 = 28.54% [ResNet, p.5, Table 2].

With residual learning, "the situation is reversed... the 34-layer ResNet is better than the 18-layer ResNet (by 2.8%)" [ResNet, p.5-6], with ResNet-18 = 27.88% and ResNet-34 = 25.03% top-1 error [ResNet, p.5, Table 2].

## Why the authors argue it's not vanishing gradients

The authors give two pieces of evidence against the vanishing-gradient explanation for the plain network's degradation:

1. **BN ensures healthy signal propagation.** "These plain networks are trained with BN [16], which ensures forward propagated signals to have non-zero variances. We also verify that the backward propagated gradients exhibit healthy norms with BN. So neither forward nor backward signals vanish" [ResNet, p.5].

2. **The 34-layer plain net still achieves competitive accuracy.** "the 34-layer plain net is still able to achieve competitive accuracy (Table 3), suggesting that the solver works to some extent" [ResNet, p.5] — if gradients had truly vanished, the optimizer would not be able to find a reasonably good solution at all.

Based on this, they instead conjecture that "the deep plain nets may have exponentially low convergence rates, which impact the reducing of the training error," noting that "the reason for such optimization difficulties will be studied in the future" [ResNet, p.5]. They also note in a footnote that training with 3× more iterations still showed the degradation problem, implying it "cannot be feasibly addressed by simply using more iterations" [ResNet, p.5-6], further supporting that this is an optimization-difficulty issue rather than a simple vanishing-gradient issue solvable by more training.

**Retrieved:** ResNet p.5 (0.69); ResNet p.5-6 (0.66); ResNet p.3-4 (0.64); ResNet p.7-8 (0.63); ResNet p.4-5 (0.62) | gold page hit: 1.00
*24.6 s*

## Q02 (text-only, factual, medium, answerable: yes)

**Question.** In BabyCL's main results (Table 1), how do the Labeled-S 4AFC accuracies of BabyCL (k = 4 and k = 8) compare with the offline CVCL upper bound and with the one-pass and compute-matched streaming baselines, and what do the authors conclude from the compute-matched baseline?

**Reference answer.** Table 1 (4AFC, Labeled-S, mean +/- CI): offline CVCL (i.i.d., 400 epochs, upper bound) 57.31 +/- 1.13; one-pass CVCL (naive streaming) 27.52 +/- 3.12; CL-CVCL (compute-matched) 36.41 +/- 2.31; BabyCL with k=4 41.08 +/- 1.79 and with k=8 43.38 +/- 1.47. Both BabyCL settings beat both streaming baselines (k=8 is 15.86 points above one-pass CVCL and 6.97 above CL-CVCL), k=8 is 2.30 above k=4, and both remain below the offline upper bound (k=8 by 13.93 points). The authors conclude that BabyCL substantially closes but does not match the gap to offline training, and because CL-CVCL is matched in optimization work to BabyCL's gradient budget (at k=8), BabyCL's advantage 'cannot be explained by gradient count alone'.

**System answer.** ## Summary of Table 1 comparisons

**Peak ("Best") accuracies reported in the main text [BabyCL, p.6]:**

| Model | 4AFC Best (%) |
|---|---|
| Offline CVCL (i.i.d., 400 epochs) | 57.45 |
| One‑pass CVCL (streaming, no replay) | 25.68 |
| CL‑CVCL (compute‑matched streaming + replay) | 35.32 |
| BabyCL (k = 8) | 44.46 |

**Final mean ± 95% CI accuracies given in the table excerpt [BabyCL, p.5‑6]:**

| Model | Final mean ± CI (%) |
|---|---|
| One‑pass CVCL (streaming) | 27.52 ± 3.12 |
| CL‑CVCL (compute‑matched) | 36.41 ± 2.31 |
| BabyCL (k = 4) | 41.08 ± 1.79 |
| BabyCL (k = 8) | 43.38 ± 1.47 |

(Note: the passage also shows a truncated row reading "31 ± 1.13" immediately before the One‑pass CVCL row [BabyCL, p.5]; this is presumably the final‑mean figure for Offline CVCL, but the leading digits are cut off in the provided text, so its exact value cannot be confirmed from the evidence given.)

### Ordering and gaps

1. **BabyCL vs. offline CVCL (upper bound):** BabyCL (k = 8) reaches 44.46% (Best), still well below Offline CVCL's 57.45% (Best) — a gap of
 57.45 − 44.46 = **10.99 percentage points**.
 The authors state directly: "BabyCL substantially closes the gap to offline CVCL (57.45%) but does not match it... we view this remaining gap as an honest reminder that i.i.d. training with hundreds of epochs remains a strong reference point" [BabyCL, p.6].

2. **BabyCL vs. one‑pass CVCL (naive streaming):** One‑pass CVCL "collapses to 25.68%" (Best) [BabyCL, p.6], far below BabyCL (k = 8) at 44.46% (Best):
 44.46 − 25.68 = **18.78 percentage points** higher for BabyCL.
 Using the final‑mean figures: 43.38 − 27.52 = **15.86 points** higher.
 This "confirm[s] that a training recipe designed for i.i.d. data does not transfer to streaming" [BabyCL, p.6].

3. **BabyCL vs. CL‑CVCL (compute‑matched baseline):** CL‑CVCL "reaches only 35.32%" (Best), "well below BabyCL at 44.46% (k = 8)" [BabyCL, p.6]:
 44.46 − 35.32 = **9.14 percentage points** (Best).
 Using final‑mean values: 43.38 − 36.41 = **6.97 points**.

4. **Effect of k (4 → 8):** Final mean rises from 41.08% (k = 4) to 43.38% (k = 8), i.e. +2.30 points; the text reports this as "a further 2.6‑point gain" [BabyCL, p.6], indicating "the continual‑structure benefits compound with more thorough revisitation of newly inserted content" [BabyCL, p.6].

### Authors' conclusion from the compute‑matched comparison

CL‑CVCL is explicitly designed to match BabyCL's gradient/update budget at k = 8 (≈6× revisitation per item) but omits BabyCL's continual‑learning machinery [BabyCL, p.6]. Since CL‑CVCL still trails BabyCL by about 9 points (Best) / 7 points (final mean) despite equal optimization work, the authors conclude:

> "Because CL‑CVCL is matched in optimization work, the gap cannot be explained by gradient count alone; it reflects the benefit of organizing the stream through event segmentation and of combining visual self‑supervision with cross‑modal grounding." [BabyCL, p.6]

In other words, BabyCL's advantage over the compute‑matched baseline is attributed to its *structural* continual‑learning design (event‑segmented replay plus joint visual/cross‑modal objectives), not merely to doing more gradient updates.

**Retrieved:** BabyCL p.5-6 (0.72); BabyCL p.6-7 (0.71); BabyCL p.7-8 (0.68); BabyCL p.10-12 (0.64); BabyCL p.14-15 (0.64) | gold page hit: 1.00
*38.5 s*

## Q03 (text-only, factual, medium, answerable: yes)

**Question.** How does I-JEPA sample its target and context blocks (number of target blocks, scale and aspect-ratio ranges), and where in the pipeline are the target blocks 'masked'?

**Reference answer.** I-JEPA typically samples M = 4 target blocks, each with random aspect ratio in (0.75, 1.5) and random scale in (0.15, 0.2). The context is a single block with scale in (0.85, 1.0) and unit aspect ratio, from which any region overlapping the targets is removed so the prediction task is non-trivial. The target blocks are obtained by masking the output of the target encoder, not its input, which the paper calls crucial for high-semantic-level targets. The loss is the average L2 distance between predicted and target patch-level representations, and the target encoder is an exponential moving average of the context encoder.

**System answer.** ## Target and Context Block Sampling

**Target blocks:**
- I-JEPA typically samples **M = 4** (possibly overlapping) target blocks [I-JEPA, p.3-4].
- Default scale range: **(0.15, 0.2)** [I-JEPA, p.3-4; p.12].
- Default aspect ratio range: **(0.75, 1.5)** [I-JEPA, p.3-4; p.12].

**Context block:**
- A **single** context block is sampled, with random scale in the range **(0.85, 1.0)** [I-JEPA, p.3-4; p.12].
- Unit aspect ratio (i.e., aspect ratio = 1) [I-JEPA, p.3-4; p.12].
- Since target blocks are sampled independently and may overlap with the context block, **any overlapping regions are removed from the context block** to ensure a non-trivial prediction task [I-JEPA, p.3-4]. The implementation details confirm: "We subsequently eliminate any regions in the context block mask that overlap with any of the 4 target block masks" [I-JEPA, p.12].

## Where the Target Blocks Are "Masked"

The masking of target blocks happens **after** the target-encoder has processed the full image — not before, as is done with pixel-reconstruction methods (e.g., masking the raw input). Specifically:

- The full image y is converted into non-overlapping patches and fed entirely through the target-encoder $f_{\bar\theta}$ to obtain patch-level representations $s^y = \{s^y_1, \ldots, s^y_N\}$ [I-JEPA, p.3-4].
- Only afterward are M target blocks sampled from these output representations, denoted $s^y(i) = \{s^y_j\}_{j \in B_i}$ — i.e., the masking is applied to the **target-encoder's output**, not to the input image [I-JEPA, p.3-4].
- The paper explicitly emphasizes: "Note that the target blocks are obtained by masking the output of the target-encoder, not the input. This distinction is crucial to ensure target representations of a high semantic level" [I-JEPA, p.3-4].

In contrast, the **context block** *is* masked at the input level: the context block x is sampled from the image (scale (0.85,1.0), unit aspect ratio), overlapping target regions are removed, and only then is this masked input fed through the context encoder $f_\theta$ [I-JEPA, p.3-4].

**Summary:** Context masking occurs on the raw input image before encoding; target masking occurs on the target-encoder's output representations after encoding the full image — a design choice the authors state is crucial for producing high-semantic-level targets [I-JEPA, p.3-4].

**Retrieved:** I-JEPA p.3-4 (0.73); I-JEPA p.13-14 (0.69); I-JEPA p.8-9 (0.68); I-JEPA p.7-8 (0.66); I-JEPA p.12 (0.64) | gold page hit: 1.00
*14.6 s*

## Q04 (text-only, factual, easy, answerable: yes)

**Question.** How are Daily Oracle's question-answer pairs generated and filtered, and how many True/False and multiple-choice questions are in the subset analysed in the paper?

**Reference answer.** The analysed subset has 16,783 True/False and 14,727 multiple-choice questions generated from daily news articles from January 2020 to December 2024. Each day six articles are selected (three random, three from hot topics) and an LLM generates two TF and two MC pairs per article with few-shot prompting. Construction has four steps: article summary (focused on new events so the publication date can be the resolution date), QA generation, misleading-choice generation for MC, and QA filtering. In filtering, an LLM scores seven principles from 0 to 2 points each and only questions with at least 13 points are kept.

**System answer.** ## Generation and Filtering Process

Daily Oracle's QA pairs are generated through a four-step LLM-based pipeline [DailyOracle, p.4]:

1. **Question Generation (TF)**: The LLM generates True/False question pairs from news articles — "the first question with a 'Yes' answer and the second with a 'No'" [DailyOracle, p.4].

2. **Misleading Choices Generation (MC)**: For multiple-choice questions, the LLM is given "the article, its publishing date, and the QA pair" and generates three misleading/distractor choices [DailyOracle, p.4].

3. **QA Filtering**: The LLM checks each QA pair against seven principles, detailed in Appendix A.3 [DailyOracle, p.4, p.13]:
   - Correctness of Answers
   - Non-answerability Before the Publication Date
   - Absence of Information Leakage
   - Objectivity
   - Inclusion of a Clear Temporal Element
   - Public Interest
   - Non-obviousness of the Answer

   "Each principle is scored with 0, 1, or 2 points, and we selected the questions that received at least 13 points in total" [DailyOracle, p.4] (out of a maximum possible 14, since 7 principles × 2 points each).

**Models used**: "We use GPT-3.5 (OpenAI, 2024a) or GPT-4o-mini (OpenAI, 2024b) for steps (1) and (4), while GPT-4 (OpenAI, 2023) or GPT-4o (OpenAI, 2024b) is utilized for steps (2) and (3) to ensure high data quality" [DailyOracle, p.4]. Note the step numbering here follows the paper's internal references — step (1) is TF question generation and step (4) is QA Filtering (using the lighter GPT-3.5/4o-mini models), while steps (2) and (3) correspond to higher-quality generation stages (using GPT-4/GPT-4o) [DailyOracle, p.4].

The paper also validated this LLM-based filtering against human judgment: "the exact-match accuracy between the human consensus and LLM evaluations averages 89.52% across the seven principles" [DailyOracle, p.14].

## Dataset Size (Subset Analyzed)

The subset used for analysis in the paper consists of:
- **16,783 True/False (TF) QA pairs**
- **14,727 Multiple-Choice (MC) QA pairs**

"the subset dataset we use from Daily Oracle consists of 16,783 TF and 14,727 MC QA pairs, covering the period from January 1st, 2020, to December 31st, 2024, with an average of 17.2 questions per day" [DailyOracle, p.4].

This is also consistent with the Related Work section, which states: "we utilize a subset of the data consisting of 16,783 TF questions and 14,727 MC questions, covering a diverse range of forecasting topics, which are generated using daily news articles from January 2020 up until December 2024" [DailyOracle, p.3].

**Total**: 16,783 + 14,727 = 31,510 QA pairs, matching the overall dataset size reported in Table 1 [DailyOracle, p.3].

**Retrieved:** DailyOracle p.4 (0.68); DailyOracle p.17-19 (0.65); DailyOracle p.3 (0.63); DailyOracle p.2-3 (0.62); DailyOracle p.13-14 (0.62) | gold page hit: 1.00
*14.2 s*

## Q06 (text-only, conceptual, medium, answerable: yes)

**Question.** What three desiderata do the Transformer authors use to motivate self-attention over recurrent and convolutional layers, how does a self-attention layer compare on each, and when is it cheaper per layer than a recurrent layer?

**Reference answer.** The desiderata are (1) total computational complexity per layer, (2) the amount of computation that can be parallelised (minimum number of sequential operations) and (3) the path length between long-range dependencies. Per Table 1, self-attention has O(n^2*d) complexity per layer, O(1) sequential operations and O(1) maximum path length; recurrent layers have O(n*d^2), O(n) and O(n); convolutional layers have O(k*n*d^2), O(1) and O(log_k n). Self-attention is faster than a recurrent layer when the sequence length n is smaller than the representation dimensionality d, which is typical for sentence representations in machine translation. For very long sequences the authors suggest restricting attention to a neighbourhood of size r (path length O(n/r)) but leave this to future work.

**System answer.** ## Three Desiderata Motivating Self-Attention

The Transformer authors consider three desiderata when comparing self-attention layers to recurrent and convolutional layers [Transformer, p.6-7]:

1. **Total computational complexity per layer**
2. **The amount of computation that can be parallelized**, measured by the minimum number of sequential operations required
3. **The path length between long-range dependencies** in the network — "the length of the paths forward and backward signals have to traverse" [Transformer, p.6-7], since shorter paths make long-range dependencies easier to learn [12]

## Comparison on Each Criterion

**1. Parallelization / sequential operations:**
"a self-attention layer connects all positions with a constant number of sequentially executed operations, whereas a recurrent layer requires O(n) sequential operations" [Transformer, p.6-7].

**2. Path length (maximum path length between any two positions):**
Per Table 1 referenced in the text, self-attention has a constant (O(1)) maximum path length between any two input/output positions, because it connects all positions directly. Recurrent layers require O(n) sequential steps to connect distant positions. The passage notes that "in the Transformer this is reduced to a constant number of operations, albeit at the cost of reduced effective resolution due to averaging attention-weighted positions, an effect we counteract with Multi-Head Attention" [Transformer, p.2-3].

For convolutional layers: "A single convolutional layer with kernel width k < n does not connect all pairs of input and output positions. Doing so requires a stack of O(n/k) convolutional layers in the case of contiguous kernels, or O(logk(n)) in the case of dilated convolutions" [Transformer, p.6-7] — i.e., path lengths grow with sequence length (linearly for contiguous kernels, logarithmically for dilated convolutions), making it "more difficult to learn dependencies between distant positions" [Transformer, p.1-2].

**3. Computational complexity per layer:**
The passage states self-attention's complexity is compared directly to recurrent layers: "self-attention layers are faster than recurrent layers when the sequence length n is smaller than the representation dimensionality d" [Transformer, p.6-7].

For convolutions: "Convolutional layers are generally more expensive than recurrent layers, by a factor of k" [Transformer, p.6-7/p.7-8]. Separable convolutions reduce this to O(k·n·d + n·d²), and "even with k = n... the complexity of a separable convolution is equal to the combination of a self-attention layer and a point-wise feed-forward layer, the approach we take in our model" [Transformer, p.7-8].

## When Is Self-Attention Cheaper Per Layer Than a Recurrent Layer?

Self-attention is cheaper per layer than a recurrent layer **when the sequence length n is smaller than the representation dimensionality d**: "self-attention layers are faster than recurrent layers when the sequence length n is smaller than the representation dimensionality d, which is most often the case with sentence representations used by state-of-the-art models in machine translations, such as word-piece [38] and byte-pair [31] representations" [Transformer, p.6-7].

The authors also note a mitigation for very long sequences where this condition fails: "To improve computational performance for tasks involving very long sequences, self-attention could be restricted to considering only a neighborhood of size r in the input sequence centered around the respective output position. This would increase the maximum path length to O(n/r)" [Transformer, p.6-7] — though they state "we plan to investigate this approach further in future work," indicating it was not implemented in this paper.

**Retrieved:** Transformer p.6-7 (0.64); Transformer p.1-2 (0.63); Transformer p.7-8 (0.62); Transformer p.2-3 (0.61); Transformer p.1-2 (0.60) | gold page hit: 1.00
*14.9 s*

## Q07 (text-only, conceptual, hard, answerable: yes)

**Question.** BYOL trains without negative pairs. What mechanisms does the paper credit with preventing representation collapse, and what do its ablations show about them?

**Reference answer.** BYOL trains an online network (encoder, projector, predictor) to predict the projection of a second augmented view produced by a target network whose weights are an exponential moving average of the online weights; the loss gradient is not propagated into the target (stop-gradient) and the predictor exists only on the online branch. The authors hypothesise that the combination of the predictor and the slow-moving-average target avoids collapse, but they state the dynamics still admit undesirable equilibria that they did not observe in experiments. In the ablation (Table 5b), the only variant that performs well without negatives is BYOL with both a target network and a predictor; the representation collapses when either is removed. They also found that the target network can be removed without collapse if the predictor is kept near-optimal (e.g., higher predictor learning rate), suggesting that keeping the predictor near-optimal may be one role of the target network.

**System answer.** # Mechanisms Credited with Preventing Collapse in BYOL

The paper hypothesizes that collapse is avoided through the **combination of two architectural elements**:

> "we hypothesize that the combination of (i) the addition of a predictor to the online network and (ii) the use of a slow-moving average of the online parameters as the target network encourages encoding more and more information within the online projection and avoids collapsed solutions." [BYOL, p.1-2]

## Theoretical intuition

With an optimal predictor assumption, BYOL's update on θ follows (in expectation) the gradient of the expected conditional variance of the target projection given the online projection:

$$\nabla_\theta \mathbb{E}\left[\|q^\star(z_\theta) - z'_\xi\|_2^2\right] = \nabla_\theta \mathbb{E}\left[\sum_i \text{Var}(z'_{\xi,i}|z_\theta)\right]$$

[BYOL, p.4-5]

Since for any variables Var(X|Y,Z) ≤ Var(X|Y), adding extra variability (e.g., from stochastic augmentation) to the online projection can only decrease this conditional variance — meaning the online network is pushed to encode more information to reduce the gap, rather than collapsing. The paper notes the predictor must be **near-optimal** for this dynamic to hold [BYOL, p.4-5].

Note: the paper also states that BYOL's dynamics are *not* a joint gradient descent over (θ, ξ) on any single loss (analogous to GANs), so there is "no a priori reason" BYOL's parameters would converge to a minimum of the loss — collapse is not strictly ruled out theoretically, only argued to be an unstable equilibrium not observed empirically [BYOL, p.4-5].

## What the ablations show (Section 5)

**1. Removing the predictor → collapse.**
Removing the predictor turns BYOL into an unsupervised version of Mean Teacher (consistency loss between student and temporally-averaged teacher, using augmentations instead of dropout noise). This variant **collapses** (Row 7, Table 5), leading the authors to conclude: "the additional predictor is critical to prevent collapse in an unsupervised scenario." [BYOL, p.9-10]

**2. Removing either predictor or target network → collapse.**
"Table 5b already shows the importance of combining a predictor and a target network: the representation does collapse when either is removed." [BYOL, p.9-10]

**3. Target network can be removed *if* predictor is made near-optimal.**
The authors found collapse can still be avoided *without* a target network, provided the predictor is kept near-optimal, via either:
- (i) an optimal linear predictor (closed-form linear regression on the current batch) before backpropagating error through the network — **52.5% top-1 accuracy**, or
- (ii) increasing the predictor's learning rate — **66.5% top-1 accuracy**
[BYOL, p.9-10]

**4. Increasing learning rates of both predictor and projector (without target network) → poor results.**
This yields only **≈25% top-1 accuracy** [BYOL, p.9-10], suggesting it's specifically the predictor's near-optimality (not just faster learning generally) that matters.

**Conclusion drawn from ablations:** "keeping the predictor near-optimal at all times is important to preventing collapse, which may be one of the roles of BYOL's target network." [BYOL, p.9-10] — i.e., the target network's main functional role may be to help keep the predictor near-optimal, rather than being independently essential.

**Additional stabilization note:** Separately, the ablations also show that adding a target network to SimCLR (a contrastive method) improves performance by +1.6 points even with the same number of negatives, attributed to a "mere stabilization effect" of the target network [BYOL, p.9-10] — though this is about performance in a contrastive setting, not collapse prevention in BYOL specifically.

**Retrieved:** BYOL p.4-5 (0.59); BYOL p.9-10 (0.58); BYOL p.2 (0.58); BYOL p.10-11 (0.57); BYOL p.1-2 (0.56) | gold page hit: 0.80
*16.7 s*

## Q08 (text-only, conceptual, medium, answerable: yes)

**Question.** What evidence does the Batch Normalization paper give that batch normalization reduces internal covariate shift, how large is the training speed-up it reports on ImageNet (and what else was changed besides adding BN), and what does the paper itself say it has not established?

**Reference answer.** The paper defines internal covariate shift as the change in the distribution of network activations due to the change in network parameters during training. Its direct evidence is a small MNIST experiment (three sigmoid hidden layers): the input distribution to a typical sigmoid unit is much more stable with BN and the BN network has higher test accuracy (Fig. 1). On ImageNet the evidence is indirect, through the speed and accuracy of BN-Inception variants: BN-Baseline matches Inception's 72.2% in 13.3M steps versus 31.0M, BN-x5 needs 2.1M steps (stated as 14 times fewer), BN-x30 reaches 74.8%, and BN-x5-Sigmoid reaches 69.8% while Inception with sigmoid never beats 1/1000 accuracy. The BN-x5/x30 speed-ups combine BN with other changes (a 5x or 30x larger initial learning rate, Dropout removed, L2 weight cut 5x, learning rate decayed 6x faster, Local Response Normalization removed, more thorough shuffling, fewer photometric distortions), so they are not an isolated measure of BN. The paper frames the mechanism as an expectation and conjecture: it 'expects' fixed input distributions to speed training, 'conjectures' that BN may bring layer Jacobian singular values close to 1, and says the precise effect of BN on gradient propagation remains an area of further study.

**System answer.** ## Evidence that BN reduces internal covariate shift

The paper's main empirical evidence comes from an MNIST experiment with a simple network (3 fully-connected hidden layers, 100 sigmoid activations each). The authors compared the distribution of inputs to a typical sigmoid, over the course of training, in the original network vs. the batch-normalized network, plotting the {15, 50, 85}th percentiles [BatchNorm, p.5-6]. They report:

> "The distributions in the original network change significantly over time, both in their mean and the variance... Batch Normalization makes the distribution more stable and reduces the internal covariate shift." [BatchNorm, p.5-6]

This same experiment also showed the batch-normalized network achieving higher test accuracy than the unnormalized one on held-out MNIST data [BatchNorm, p.5-6].

## Training speed-up on ImageNet

Applied to their best-performing ImageNet classification model (Inception), the paper reports (with changes):

- In the abstract: BN "achieves the same accuracy with 14 times fewer training steps, and beats the original model by a significant margin" [BatchNorm, p.1].
- Elsewhere (Sec. 4.2 intro), the figure given is slightly different: "we can match its performance using only 7% of the training steps" [BatchNorm, p.2] — note 7% corresponds to a 1/0.07 ≈ 14.3-fold speed-up, consistent with the "14 times fewer" figure.
- The detailed results table shows, e.g., BN-x5 reaching Inception's maximum accuracy (72.2%) in 2.1·10⁶ steps vs. Inception's 31.0·10⁶ steps — a speed-up of 31.0/2.1 ≈ 14.76× — and going on to a higher max accuracy of 73.0%. BN-x30 reached 72.2% in 2.7·10⁶ steps (31.0/2.7 ≈ 11.5×) and a higher max accuracy of 74.8% [BatchNorm, p.6-7].

**What else was changed besides adding BN:** The paper is explicit that the "BN-x5"/"BN-x30" networks are not just Inception with BN inserted before each nonlinearity — several other modifications were made on top of BN (Sec. 4.2.1, "Accelerating BN Networks") [BatchNorm, p.6-7]:
- Increased the learning rate (5× or 30×, e.g. BN-x5's initial rate raised to 0.0075 from 0.0015) [BatchNorm, p.6-7].
- Removed Dropout [BatchNorm, p.6-7].
- Reduced the L2 weight regularization loss by a factor of 5 [BatchNorm, p.6-7].
- Accelerated the learning rate decay (6 times faster) [BatchNorm, p.6-7].
- Removed Local Response Normalization [BatchNorm, p.6-7].
- Shuffled training examples more thoroughly (within-shard shuffling), reportedly adding ~1% validation accuracy improvement [BatchNorm, p.6-7].
- Reduced photometric distortions to the training images [BatchNorm, p.6-7].
- For the final ensemble (reaching 4.9%/4.82% top-5 error), additional changes per network included increased initial weights in convolutional layers, varying Dropout probability (5% or 10% vs. 40% in original Inception), and using non-convolutional, per-activation BN in the last hidden layers [BatchNorm, p.7-8].

So the "14x" / "7%" speed-up figures describe the combined effect of BN plus these accompanying hyperparameter/architecture changes, not BN in isolation (the one *isolated* BN comparison is "BN-Baseline" — Inception with BN inserted before each nonlinearity but no other changes — which reached 72.2%-level performance in 13.3·10⁶ steps vs. Inception's 31.0·10⁶, a ≈2.3× speed-up, and a max accuracy of 72.7% [BatchNorm, p.6-7]).

## What the paper says it has *not* established

The paper explicitly flags an open question about the mechanism: in discussing why BN helps gradient propagation, it states:

> "In reality, the transformation is not linear, and the normalized values are not guaranteed to be Gaussian nor independent, but we nevertheless expect Batch Normalization to help make gradient propagation better behaved. The precise effect of Batch Normalization on gradient propagation remains an area of further study." [BatchNorm, p.5-6]

So the authors themselves acknowledge that the precise mechanism by which BN affects gradient propagation (and, by extension, the rigorous theoretical link between BN and reduced internal covariate shift) is not established — their internal-covariate-shift claims rest on the qualitative percentile-distribution visualization and accuracy improvement on MNIST, not a formal proof, and they explicitly leave the underlying mechanism as "an area of further study" [BatchNorm, p.5-6].

**Retrieved:** BatchNorm p.5-6 (0.70); BatchNorm p.1 (0.67); BatchNorm p.7-8 (0.66); BatchNorm p.2 (0.65); BatchNorm p.6-7 (0.65) | gold page hit: 1.00
*20.7 s*

## Q09 (text-only, conceptual, hard, answerable: yes)

**Question.** According to the Temporal Straightening paper, why should reducing the curvature of latent trajectories make gradient-based planning easier, and do the paper's experiments generally show planning improving when the curvature regularizer is used?

**Reference answer.** Explanation (the main part). Planning minimises a Euclidean goal cost in latent space, and when latent trajectories are highly curved, straight-line distance misrepresents the geodesic distance along feasible transitions. A curvature regulariser (it penalises the angle between consecutive latent velocity vectors, i.e. maximises their cosine similarity, while a JEPA-style predictor is trained with stop-gradient on the target) straightens trajectories, which makes Euclidean latent distance a better proxy for geodesic distance and improves the conditioning of the planning objective. The theory covers linear latent dynamics: epsilon-straight transitions control the condition number of the planning Hessian, so gradient descent converges linearly at a rate set by the condition number; guarantees for nonlinear predictors are left to future work. As an illustration, the loss landscape is closer to convex after straightening (Figure 4). Experiments (general trend only). Yes: the paper reports open-loop planning success improving by 20-60% and MPC by 20-30% with a simple gradient-based planner, and says it observes a significant improvement across all models and environments. The improvement is not uniform in Table 1 (for example a from-scratch ResNet 1x384 on PointMaze-UMaze falls from 82.00 to 52.00 open-loop), so 'generally' is the right strength, in simulated goal-reaching tasks.

**System answer.** ## Why reducing curvature should ease gradient-based planning

The paper's core argument is that curved latent trajectories make Euclidean distance a poor stand-in for the true geodesic (feasible-path) distance, and this mismatch is what makes planning objectives hard to optimize:

- "In particular, when latent trajectories are highly curved, straight-line distances in embedding space misrepresent the geodesic distance along feasible transitions. These challenges call for better representations that facilitate latent planning." [TemporalStraightening, p.1-2]
- The paper's stated goal is "a representation space where the Euclidean distance provides a more reliable proxy for the geodesic distance and gradient-based planning is better conditioned" [TemporalStraightening, p.9-10].
- Mechanistically, they formalize planning as minimizing a terminal Euclidean cost L(a) = ‖zK − zg‖² over a rolled-out latent trajectory zK = Φ(a) [TemporalStraightening, p.4], and present "a theoretical analysis on the effect of straightening in the case of a linear dynamical system and show that straightened latent dynamics lead to better convergence in gradient-based planning" [TemporalStraightening, p.4].
- Empirically, they visualize the action-space loss landscape for a PushT planning problem and report: "The loss landscape is closer to being convex after straightening" when comparing DINOv2 embeddings to their straightened embeddings [TemporalStraightening, p.4, Figure 4 caption]. A more convex/better-conditioned landscape is easier for gradient-based (as opposed to search-based) optimizers to navigate without getting stuck or needing expensive sampling-based methods like CEM/MPPI [TemporalStraightening, p.1-2].

So the causal chain claimed is: straightening → Euclidean distance better approximates geodesic distance → the induced planning cost surface is less curved/better-conditioned → gradient-based optimization converges more reliably.

## Do the experiments show planning actually improves with the curvature regularizer?

Yes, the reported quantitative results are consistent with this claim, though the evidence provided here is limited to one results table (Section 5.3, Planning):

From the table in [TemporalStraightening, p.9-10]:
- For a "ResNet" encoder without the regularizer (✗): success-like metrics across four conditions are 13.33 ± 3.77, 29.33 ± 9.43, 14.67 ± 6.80, 48.00 ± 9.80.
- For "ResNet" **with** the regularizer (✓): 10.67 ± 4.99, 33.33 ± 4.99, 76.00 ± 6.53, 98.67 ± 1.89.

Comparing matched columns: the first metric is roughly flat/slightly lower (13.33 → 10.67), but the other three show large increases (29.33 → 33.33; 14.67 → 76.00; 48.00 → 98.67). The two largest columns in particular show dramatic improvement (14.67→76.00, roughly a 5× increase, and 48.00→98.67, more than doubling).

This pattern is summarized qualitatively in the paper's own conclusion: "Across a range of 2D goal-reaching tasks, this leads to significant and consistent gains over baselines" and that straightening "makes gradient-based planning more stable and yields significantly higher success rates across a suite of goal-reaching tasks" [TemporalStraightening, p.1; p.9-10].

**Caveat on the evidence provided:** The passages given only show one table row-pair (ResNet ± regularizer, plus one additional "+Proj ✓" row) rather than the full suite of baselines/tasks referenced in the abstract and conclusion. Within this specific slice of data, three of four metrics improve substantially and one is roughly unchanged (slightly lower), so the local evidence is "generally supportive but not uniformly improving on every single metric." The passages do not provide a full breakdown across all tasks/baselines, so I cannot confirm from this evidence alone that *every* experimental condition in the paper shows improvement—only that the paper claims consistent gains overall, and the one table excerpt given here is largely consistent with that claim.

**Retrieved:** TemporalStraightening p.1 (0.70); TemporalStraightening p.9-10 (0.68); TemporalStraightening p.4 (0.68); TemporalStraightening p.2-3 (0.66); TemporalStraightening p.1-2 (0.65) | gold page hit: 0.57
*19.0 s*

## Q11 (text-only, cross-paper, medium, answerable: yes)

**Question.** ViT says it follows the original Transformer 'as closely as possible'. Which parts of the Transformer encoder does ViT keep, and how does its encoder differ from the one in 'Attention Is All You Need' (input handling, position information, normalisation placement, feed-forward activation)?

**Reference answer.** ViT keeps the Transformer encoder structure of alternating multi-head self-attention and position-wise MLP/feed-forward blocks with residual connections and layer normalisation, and uses the encoder only. Differences: (1) input - ViT splits an image into patches, linearly projects them and prepends a learnable [class] token, whereas the Transformer embeds discrete input tokens; (2) position information - ViT uses standard learnable 1D position embeddings, the Transformer uses fixed sinusoidal encodings (though it found learned embeddings nearly identical); (3) normalisation - the Transformer computes LayerNorm(x + Sublayer(x)) after the residual addition, while ViT applies layer norm before every block and residual connections after every block; (4) the feed-forward layer uses ReLU in the Transformer and GELU in ViT. The Transformer paper additionally has a decoder with encoder-decoder attention.

**System answer.** Based on the provided passages, here is what can be established and what is not covered:

**What ViT keeps from the original Transformer**

- ViT explicitly states: "In model design we follow the original Transformer (Vaswani et al., 2017) as closely as possible. An advantage of this intentionally simple setup is that scalable NLP Transformer architectures – and their efficient implementations – can be used almost out of the box." [ViT, p.2-3]
- The core repeated block retained is the standard Transformer encoder layer containing **Multi-Head Attention** and an **MLP** (feed-forward) sub-layer, stacked "L x" times, each wrapped in a residual ("+") connection, as shown in the Figure 1 encoder diagram [ViT, p.2-3].

**How ViT's encoder differs**

1. **Input handling**: Instead of a 1D sequence of token embeddings (as the standard Transformer receives), ViT reshapes a 2D image x ∈ R^(H×W×C) into flattened 2D patches xₚ ∈ R^(N×(P²·C)), then maps these patches to the model's constant latent dimension D via a trainable linear projection, producing "patch embeddings" as the input sequence [ViT, p.2-3].

2. **Extra token for classification**: ViT prepends a learnable "[class]" token to the sequence, explicitly described as modeled on "BERT's [class] token" rather than part of the original Vaswani et al. Transformer [ViT, p.2-3]. Its final-layer state serves as the image representation.

3. **Position information**: ViT adds a **learned** position embedding to each patch representation [ViT, p.8-9]. The passages show this embedding ends up encoding 2D image topology (row/column structure, distance similarity) [ViT, p.8-9], but the passages do not state what positional-encoding scheme the original "Attention Is All You Need" Transformer used, so a direct comparison on this point is **not established** by the given evidence.

4. **Normalization placement**: Figure 1's encoder diagram (as described in the passage) shows the block structure "Norm → Multi-Head Attention → (+) residual" followed by "Norm → MLP → (+) residual," i.e., normalization applied before each sub-layer (pre-norm), repeated L times [ViT, p.2-3]. The passages do not explicitly state how this differs from the normalization placement in the original Vaswani et al. Transformer, so I cannot confirm a direct contrast from this evidence alone — only ViT's own structure is described.

5. **Feed-forward activation function**: None of the provided passages mention the activation function used in ViT's MLP (e.g., GELU vs. ReLU) or make any comparison to the original Transformer's feed-forward activation. **The evidence does not establish this point.**

**Summary**: The passages confirm ViT keeps the Multi-Head Attention + MLP encoder block structure with residual connections, repeated across layers, "almost out of the box" from NLP Transformers [ViT, p.2-3]. Clear differences documented in the passages are in **input handling** (patch flattening + linear projection instead of token embeddings) and the **addition of a learned position embedding** to patches [ViT, p.2-3; p.8-9], plus a BERT-style class token not present in the original Transformer. However, the passages do not give enough detail to confirm specific contrasts for **normalization placement** or **feed-forward activation function** relative to "Attention Is All You Need" — only ViT's own design choices on these points are shown.

**Retrieved:** ViT p.8-9 (0.64); ViT p.9-10 (0.62); ViT p.7-8 (0.62); ViT p.1-2 (0.61); ViT p.2-3 (0.60) | gold page hit: 0.33
*28.7 s*

## Q12 (text-only, cross-paper, hard, answerable: yes)

**Question.** MAE and I-JEPA both mask parts of an image and use a ViT encoder on the visible part. What does each method predict and with what loss, and what evidence does the I-JEPA paper give that predicting in representation space matters?

**Reference answer.** MAE reconstructs the pixel values of the masked patches with a lightweight decoder (mean squared error computed only on masked patches); the encoder sees only visible patches and normalised pixels work slightly better (Table 1d, ViT-L/16: 85.4 vs 84.9 fine-tuning, 73.9 vs 73.5 linear probing). I-JEPA is non-generative: a predictor (narrow ViT) predicts the representations of target blocks from a context block, the targets come from a target encoder that is an exponential moving average of the context encoder, and the loss is average L2 distance in representation space. In I-JEPA's own ablation (Table 7, ViT-L/16, linear probe on 1% of ImageNet labels), using target-encoder outputs gave 66.9 top-1 versus 40.7 when the loss was in pixel space, and the authors say they 'conjecture' representation-space loss is a crucial component. I-JEPA also reports about 7% slower iterations than MAE but roughly 5x fewer iterations to converge. Caveat: the pixel-space variant is I-JEPA's own ablation (different epochs: 500 vs 800), not the MAE paper's setup, and MAE does not test representation-space targets.

**System answer.** ## What each method predicts, and the loss used

**MAE** is described in the I-JEPA paper as a "generative masked autoencoder" method [I-JEPA, p.3]. I-JEPA's authors note that although their encoder/predictor architecture is "reminiscent of" MAE, "one key difference is that the I-JEPA method is non-generative and the predictions are made in representation space" [I-JEPA, p.3] — implying MAE's predictions (and loss) are made in **pixel/input space**, i.e., MAE reconstructs the missing patches as pixels.

**I-JEPA** is a Joint-Embedding Predictive Architecture: "a key difference is that the loss function is applied in embedding space, not input space. JEPAs learn to predict the embeddings of a signal y from a compatible signal x, using a predictor network that is conditioned on an additional (possibly latent) variable z" [I-JEPA, p.3]. Concretely, given an input image split into non-overlapping patches, a target-encoder f̄θ produces patch-level target representations, and the predictor (conditioned on positional mask tokens) must predict the **target-encoder's representations** of masked target blocks from the context-encoder's output of the visible context block [I-JEPA, p.3]. The loss is an **L2 loss computed in representation space** between the predictor's output and the target encoder's output (shown as "L2" in the architecture diagram, Figure 3) [I-JEPA, p.3].

So: MAE predicts masked pixels with a pixel-space reconstruction loss; I-JEPA predicts the target encoder's embeddings of masked blocks with an L2 loss in embedding space.

## Evidence that predicting in representation space matters

The paper directly tests this with an ablation (Table 7, referenced in the "Predicting in representation space" section):

> "Table 7 compares low-shot performance on 1% ImageNet-1K using a linear probe when the loss is computed in pixel-space versus representation space... From Table 7, it is clear that predicting in pixel-space leads to a significant degradation in the linear probing performance." [I-JEPA, p.7]

The authors' stated rationale: "a crucial component of I-JEPA is that the loss is computed entirely in representation space, thereby giving the target encoder the ability to produce abstract prediction targets, for which irrelevant pixel-level details are eliminated" [I-JEPA, p.7].

**Caveat:** the actual numeric Top-1 values from Table 7 are not included in the provided passages — only the qualitative conclusion ("significant degradation") is given. So while the paper's text explicitly supports representation-space prediction being important for low-shot linear-probe performance, the evidence here does not give the exact magnitude of that degradation.

**Retrieved:** I-JEPA p.3 (0.72); I-JEPA p.5 (0.71); I-JEPA p.7-8 (0.70); I-JEPA p.7 (0.70); I-JEPA p.6 (0.70) | gold page hit: 0.44
*15.4 s*

## Q13 (text-only, cross-paper, hard, answerable: yes)

**Question.** Distillation and BYOL both train one network to match another network's outputs. According to the two papers, what supplies the targets in each case and how does that target model come about, are labels used, and what does BYOL say about the 'mean teacher' method that it treats as closest to its slow-moving-average target?

**Reference answer.** Distillation: the targets are class probabilities from an already-trained 'cumbersome' model (an ensemble, or a single very large model trained with a strong regularizer such as dropout), softened by raising the softmax temperature. The small model is trained at the same high temperature on a transfer set and uses temperature 1 afterwards; when labels are known the objective is a weighted average of cross-entropy with the soft targets and with the correct labels, with a considerably lower weight on the label term. BYOL: the targets are the projections a target network produces for a second augmented view; the target's weights are an exponential moving average of the online network's weights (a slow-moving average of the learner itself, not a separately trained larger model), the loss gradient is not propagated into the target (stop-gradient), and an extra predictor sits only on the online branch. BYOL is a self-supervised method that works without negative pairs. BYOL describes mean teacher (MT) as also using a slow-moving-average 'teacher' to produce targets for an online 'student', with an l2 consistency loss between their softmax predictions added to a classification loss; it reports that a similar approach collapses when the classification loss is removed, whereas BYOL's added predictor prevents collapse.

**System answer.** **Important caveat:** The passages provided are all from the BYOL paper; no passage from a "Distillation" paper is included. So I can only answer the distillation half of the question to the extent the evidence does not establish it — none of the excerpts discuss knowledge distillation directly, so I cannot state what supplies the targets in distillation, how that target model arises, or whether labels are used in that setting. I can only answer fully for BYOL and for the Mean Teacher comparison that BYOL itself makes.

**What supplies the targets in BYOL, and how does that target model arise**

- The targets come from a **target network**, which has the "same architecture as the online network, but uses a different set of weights ξ" [BYOL, p.3-4]. Given an augmented view v′, the target network produces y′ξ = fξ(v′) and target projection z′ξ = gξ(y′ξ) [BYOL, p.3-4].
- The target weights ξ are **not learned by gradient descent**; they are an **exponential moving average (EMA) of the online weights θ**: 
 ξ ← τξ + (1−τ)θ, for decay rate τ ∈ [0,1] [BYOL, p.3-4].
- Only the online network θ is updated by the optimizer (via stop-gradient on the target branch); ξ is updated purely by this EMA rule after each step [BYOL, p.3-4].
- **No labels are used.** BYOL operates on "a set of images D" with x sampled uniformly from D and two augmentations t, t′ producing views v, v′ — there is no mention of class labels in constructing the loss or targets [BYOL, p.3-4]. (Labels only appear later, separately, for linear evaluation, not in training BYOL itself.)
- The ablations show the decay rate τ matters: at τ=0 (target instantaneously equal to online network) training destabilizes to near-chance performance (0.3%), while at τ=1 (target frozen at initialization) training is stable but representation quality is poor (18.8%); intermediate values (0.9–0.999) give good results (>68.4% top‑1) [BYOL, p.8-9].

**What BYOL says about Mean Teacher (its closest analog)**

- BYOL explicitly identifies Mean Teacher (MT) as the semi-supervised approach whose slow-moving-average mechanism is closest to its own: "mean teacher (MT) [20] also uses a slow-moving average network, called teacher, to produce targets for an online network, called student" [BYOL, p.2-3].
- In MT, the target-producing mechanism is paired with supervision: "An ℓ2 consistency loss between the softmax predictions of the teacher and the student is added to the classification loss" — i.e., MT combines the consistency (teacher-student) loss with a **supervised classification loss over a handful of labels** [BYOL, p.2-3].
- BYOL contrasts itself with MT on collapse: "[20] demonstrates the effectiveness of MT in the semi-supervised learning case," but BYOL shows "a similar approach collapses when removing the classification loss. In contrast, BYOL introduces an additional predictor on top of the online network, which prevents collapse" [BYOL, p.2-3].
- This is elaborated in the ablations: "Removing the predictor in BYOL results in an unsupervised version of MT with no classification loss that uses image augmentations instead of the original architectural noise (e.g., dropout). This variant of BYOL collapses (Row 7 of Table 5) which suggests that the additional predictor is critical to prevent collapse in an unsupervised scenario" [BYOL, p.9-10].

**Summary of the contrast (per BYOL's own framing):**
- BYOL's target network supplies targets via EMA of the online network's weights, trained with **no labels**, and relies on an added **predictor** (plus the target network) to avoid collapse [BYOL, p.3-4, p.9-10].
- Mean Teacher's teacher network similarly supplies targets via a slow-moving average, but MT relies on a **supervised classification loss over a few labels** to ground training and prevent collapse; without that classification loss (i.e., made fully unsupervised, as BYOL tests by removing its predictor), the mechanism collapses [BYOL, p.2-3, p.9-10].

I do not have evidence in the provided passages describing how "Distillation" (as a separate paper) supplies its targets, whether that target model is learned or fixed, or whether labels are used in that method — this would require a passage from that paper, which was not supplied.

**Retrieved:** BYOL p.9-10 (0.69); BYOL p.8-9 (0.69); BYOL p.3-4 (0.68); BYOL p.2-3 (0.67); BYOL p.9 (0.66) | gold page hit: 0.33
*25.3 s*

## Q14 (text-only, cross-paper, medium, answerable: yes)

**Question.** Temporal Straightening's world model uses a ResNet encoder, a ViT predictor and stop-gradient on the target latent. What does the Straightening paper say about how it uses each, and what does each originating paper (ResNet, ViT, BYOL) say that the component is designed to do?

**Reference answer.** Temporal Straightening offers two encoder setups, one being a ResNet (He et al.) trained from scratch, and uses a ViT (Dosovitskiy et al.) as the dynamics predictor with a temporal causal attention mask for frame-level autoregressive prediction. For collapse prevention it applies stop-gradient to the target latent in the prediction loss, citing Grill et al. 2020 (the BYOL paper) among stop-gradient methods, chosen because it needs no negative samples or extra hyper-parameters; it concedes collapse is still possible in theory but says stop-gradient worked in its experiments. In the originating papers: ResNet introduces residual learning, letting stacked layers fit F(x) = H(x) - x via shortcut connections to ease optimisation of deeper networks (the degradation problem); ViT processes a sequence of image-patch embeddings with a standard Transformer encoder of alternating self-attention and MLP blocks; and BYOL trains an online network to predict a stop-gradient target network's representation without negative pairs, which it hypothesises depends on both a predictor and a slow-moving-average target (its representation collapses if either is removed).

**System answer.** ## What Temporal Straightening says about its own usage

**ResNet encoder.** Temporal Straightening uses two possible visual-encoder setups, one of which is "A ResNet (He et al., 2015) trained from scratch, producing features zᵛₜ ∈ Rᵉᵉ×ᵉᵃ directly" [TemporalStraightening, p.5-6]. I.e., it is used as a from-scratch, trainable sensory encoder Eˢᵬ that maps observations directly to latent spatial features, as an alternative to the frozen DINOv2+projector setup.

**ViT predictor.** "We use a ViT (Dosovitskiy et al., 2021) as the dynamics predictor fθ" [TemporalStraightening, p.5-6]. Concretely, proprioceptive states and action embeddings are concatenated with visual spatial features before being passed to the ViT, and "We apply a temporal causal attention mask so tokens at time t attend only to frames {t−K,…,t−1}, enabling frame-level autoregressive prediction" [TemporalStraightening, p.5-6]. So the ViT's attention mechanism is repurposed to model latent transition dynamics fθ (Eq. 2) rather than to classify images.

**Stop-gradient on target latent.** "We use stop-grad for major experiments due to its simplicity and efficiency, as it does not require negative samples or introduce new hyperparameters. We apply stop-gradient to the target latent in the prediction loss (5) to prevent the gradients from Lₚᵣₑ𝒹 from being backpropagated through the target branch" [TemporalStraightening, p.4]. This is explicitly framed as a **collapse-prevention** mechanism for the trainable JEPA-style encoder, grouped with other "stop-gradient-based" anti-collapse strategies, citing "(Chen & He, 2021; Grill et al., 2020)" [TemporalStraightening, p.4] — the latter being BYOL.

## What the originating papers say the component is designed to do

**ViT (Dosovitskiy et al., 2021), as given in passage [5]:** The ViT paper states its goal is to "experiment with applying a standard Transformer directly to images, with the fewest possible modifications," by splitting "an image into patches and provid[ing] the sequence of linear embeddings of these patches as an input to a Transformer," treating "Image patches... the same way as tokens (words) in an NLP application," trained "on image classification in supervised fashion" [ViT, p.1-2]. Its broader finding/design intent is that "large scale training trumps inductive bias," so that ViT, lacking CNN-specific inductive biases like translation equivariance and locality, nonetheless "attains excellent results when pre-trained at sufficient scale and transferred to tasks with fewer datapoints" [ViT, p.1-2]. So ViT was designed as a general sequence-modeling architecture for image classification/representation learning at scale, not specifically for dynamics prediction — Temporal Straightening repurposes it as a latent-dynamics predictor.

**ResNet (He et al., 2015) and BYOL (Grill et al., 2020):** The provided passages do not include any content from the original ResNet paper or the original BYOL paper. Passage [3] only cites Grill et al. (2020) and Chen & He (2021) parenthetically as examples of "stop-gradient-based" anti-collapse methods, without quoting what those papers themselves claim their stop-gradient/architectural design is for. Similarly, passage [2] only cites He et al. (2015) as the source of the ResNet architecture, without any passage from that paper describing its intended design purpose (e.g., residual connections for easing optimization in deep networks).

**Therefore, the evidence does not establish what the ResNet paper or the BYOL paper themselves say their respective components are designed to do** — only that Temporal Straightening uses a from-scratch ResNet as an encoder and uses stop-gradient (citing BYOL and SimSiam as precedents) to prevent latent collapse. To answer the ResNet/BYOL half of the question fully, passages from He et al. (2015) and Grill et al. (2020) would be needed.

**Retrieved:** TemporalStraightening p.3-4 (0.69); TemporalStraightening p.5-6 (0.66); TemporalStraightening p.4 (0.63); TemporalStraightening p.1 (0.63); ViT p.1-2 (0.62) | gold page hit: 0.30
*30.4 s*

## Q15 (text-only, cross-paper, hard, answerable: yes)

**Question.** BabyCL's visual branch applies strong augmentations to two views of each frame. Compare the Gaussian-blur and solarization probabilities it uses for its two views with those BYOL uses for its two views, and say what the two papers report about whether negative pairs are needed.

**Reference answer.** BabyCL (Appendix A): two views per frame with strong augmentation: random resized crop to 224x224 (scale 0.2-1.0), horizontal flip, color jitter, random grayscale (0.2), Gaussian blur with probability 1.0 on view 1 and 0.1 on view 2, and solarization on view 2 with probability 0.2. BYOL (Appendix B, Table 6): Gaussian blur probability 1.0 for the first view (T) and 0.1 for the second (T'), solarization 0.0 for T and 0.2 for T', color dropping (grayscale) 0.2 for both, crops covering 8%-100% of the image. The blur, solarization and grayscale probabilities therefore match, while the lower bound of the crop scale differs (0.2 versus 8%), and BabyCL does not cite BYOL for these settings. Negatives: BabyCL's instance loss is a SimCLR objective and its cross-modal loss a symmetric InfoNCE, and it cites Zhuang et al. (2021) as finding that contrastive methods with negative sampling are most effective on SAYCam. BYOL reports state-of-the-art ImageNet results without negative pairs and finds it much less affected than SimCLR when color distortion is removed from the augmentations. Neither paper tests a BYOL-style objective in a streaming child-egocentric setting.

**System answer.** **What the passages show about augmentation probabilities**

- **BabyCL:** None of the provided passages (BabyCL, p.5-6 or p.8-9) specify Gaussian-blur or solarization probabilities for the two views used by its visual branch (ℒ_I, ℒ_S) or its cross-modal branch (ℒ_C). The method description only gives the loss-weighting formula (Eq. 1: ℒ = 0.5(ℒ_I + ℒ_S) + 0.5ℒ_C) and ablations on multimodal-pair fraction and replay-buffer policy — no augmentation hyperparameters are reported in these excerpts [BabyCL, p.5-6; BabyCL, p.8-9].

- **BYOL:** The only concrete blur/solarization probabilities given are from an ablation condition, not necessarily the main baseline: "we use a Gaussian blurring w.p. of 0.5 and a solarization w.p. of 0.2 for both T and T′" for the "Symmetric blurring/solarization" variant, which the paper reports gives results very similar to the baseline (Top-1 72.5 vs. baseline 72.5) [BYOL, p.26-27]. The table also lists baseline ablations such as "Remove blur in T′" (72.4) and "Remove solarize in T′" (72.3) versus the full Baseline (72.5), implying the default T′ normally includes some blur and solarize probability, but the exact baseline (non-symmetric) percentages for T and T′ are not stated in the given passage — only that the symmetric 0.5/0.2 setting recovers nearly identical performance [BYOL, p.26-27].

**Conclusion on the comparison:** Because the BabyCL passages do not report any blur/solarization probability values, a direct numeric comparison between BabyCL's and BYOL's per-view blur/solarization probabilities cannot be made from the given evidence. The evidence only establishes BYOL's ablation value (0.5 blur / 0.2 solarize, symmetric) and does not establish BabyCL's corresponding values at all.

**What the papers report about negative pairs**

- **BYOL:** BYOL explicitly does **not** use negative examples. "BYOL does not use negative examples and we expect it to be more robust to smaller batch sizes" [BYOL, p.7-8]. Its ablations formalize this: BYOL corresponds to setting β = 0 (no negative-pair term) in the generalized InfoNCE objective, using a predictor and target network, and "the only variant that performs well without negative examples (i.e., with β = 0) is BYOL." Adding negative pairs to BYOL's loss without retuning the temperature "hurts its performance," though with proper temperature tuning negative pairs can be added back while matching BYOL's performance [BYOL, p.9].

- **BabyCL:** The provided passages do not contain any statement about whether BabyCL's losses (ℒ_I, ℒ_S, ℒ_C) require or avoid negative pairs. No discussion of negative-pair necessity appears in the BabyCL excerpts given [BabyCL, p.5-6; BabyCL, p.8-9], so this aspect cannot be addressed from the evidence provided.

**Retrieved:** BYOL p.26-27 (0.64); BYOL p.7-8 (0.62); BYOL p.9 (0.60); BabyCL p.5-6 (0.60); BabyCL p.8-9 (0.59) | gold page hit: 0.14
*23.9 s*

## Q16 (text-only, cross-paper, hard, answerable: yes)

**Question.** Daily Oracle uses a particular retriever in its retrieval-augmented setting. What is it, and what does the embedding-retrieval paper report about how that type of retriever behaves compared with dense embedding models on its LIMIT task?

**Reference answer.** Daily Oracle's constrained open-book setting uses BM25 to retrieve the top 5 articles per question, each truncated to 512 words, restricted to articles available before the resolution date and RAG cutoff. The embedding-retrieval paper finds that on LIMIT, state-of-the-art dense single-vector models struggle (full setting rarely reaches even 20% recall@100; on the 46-document version they cannot solve the task even at recall@20), whereas BM25 'comes close to perfect scores'. The authors attribute this to sparse models behaving like single vectors with very high dimensionality, but add that it is unclear how to apply sparse models to instruction-following or reasoning tasks without lexical overlap. The LIMIT result concerns a synthetic combinatorial task and says nothing about Daily Oracle's news-forecasting data.

**System answer.** The provided passages do not mention "Daily Oracle" or specify what retriever it uses in its retrieval-augmented setting. None of the five passages from the embedding-limitations paper ("On the Theoretical Limitations of Embedding-Based Retrieval") reference Daily Oracle at all.

What the passages **do** establish about retriever types on the LIMIT task is the following, which may be relevant if Daily Oracle's retriever falls into one of these categories:

- **If it uses BM25** (a sparse/lexical retriever): On LIMIT, BM25 "unintuitively... would do well on LIMIT since it does not rely on embedding documents into a single vector" [EmbeddingLimits, p.19-21, Table 2 context]. The table data confirm this: BM25 scores 96.1 (Random), 93.0 (Dense), 96.0 (Cycle), 96.6 (Disjoint) recall — far above dense embedding models like E5-Mistral 7B, which score as low as 0.6 (Dense, dim 32) up to only 4.8 (Dense, dim 4096) [EmbeddingLimits, p.19-21].

- **If it uses a cross-encoder/reranker**: The paper reports that a long-context reranker (Gemini-2.5-Pro) "can successfully solve (100%) all 1000 queries in one forward pass," in contrast to "even the best embedding models with a recall@2 of less than 60%" [EmbeddingLimits, p.11-12]. However, "they still have the limitation of being more computationally expensive than embedding models and thus cannot be used for first stage retrieval when there are large numbers of documents" [EmbeddingLimits, p.11-12].

- **If it uses a multi-vector model** (e.g., GTE-ModernColBERT): "These models show promise on the LIMIT dataset, with scores greatly above the single-vector models despite using a smaller backbone" [EmbeddingLimits, p.11-12]. Table data: GTE-ModernColBERT scores 71.1 (Random), 61.8 (Dense), 65.3 (Cycle), 70.1 (Disjoint) — much higher than dense single-vector embedding models [EmbeddingLimits, p.19-21].

**I cannot answer the first part of your question** (what retriever Daily Oracle uses) because no passage discusses Daily Oracle. Please provide a passage describing Daily Oracle's retrieval-augmented setup, or clarify which retriever type is used, so I can match it to the corresponding LIMIT findings above.

**Retrieved:** EmbeddingLimits p.11-12 (0.64); EmbeddingLimits p.10-11 (0.64); EmbeddingLimits p.19-21 (0.64); EmbeddingLimits p.2-3 (0.62); EmbeddingLimits p.3-4 (0.62) | gold page hit: 0.40
*12.1 s*

## Q17 (text-only, cross-paper, medium, answerable: yes)

**Question.** Daily Oracle and FIRE-Bench both use LLMs inside their evaluation pipelines. How does each validate that automated component against human judgment, and what agreement numbers does each report?

**Reference answer.** Daily Oracle validated its LLM-based QA filtering: four human annotators rated 30 TF and 30 MC sampled QA pairs on the seven filtering principles; inter-annotator agreement was fair (average Fleiss' kappa 0.26), and the LLM scores matched the human consensus with 89.52% accuracy across the seven principles and 85.00% for the final accept/reject decision (threshold of 13 points). FIRE-Bench validated its automated claim extraction and entailment-based scoring by human validation on a 33% subset of reference instances, reporting precision 0.95, recall 0.86 and F1 0.89. The two validate different components (question quality versus claim matching) with different metrics, so the numbers are not directly comparable.

**System answer.** The provided passages do not contain enough information to fully answer this question.

For **Daily Oracle**, the passages mention that the paper conducts "a human [evaluation]" as part of their dataset construction/analysis — Section 3.3 is described as containing a human evaluation step [DailyOracle, p.3, section: 2. Related Work / 3. The Daily Oracle Dataset]. However, the actual content of Section 3.3 (including any agreement numbers between the LLM-based QA generation and human judgment) is not included in the passages provided, so I cannot report specific agreement figures for Daily Oracle.

For **FIRE-Bench**, none of the provided passages describe a validation step comparing an automated/LLM-based evaluation component against human judgment, nor any agreement statistics. The FIRE-Bench passage [FIRE-Bench, p.18-19, section: 13 Space–Time Representations] only lists a table of benchmark research questions/short names and a comparison of task counts across research-agent benchmarks — it does not discuss human-LLM agreement validation.

**Summary:** Based on the evidence given, I cannot state what agreement numbers either paper reports for validating their automated/LLM components against human judgment. The passages only indicate that Daily Oracle *includes* a human evaluation section (Section 3.3, title not given in full) [DailyOracle, p.3], but no agreement statistics or methodology details are present in the supplied text. No corresponding human-validation discussion appears in the FIRE-Bench passages at all. To answer this fully, additional passages from Daily Oracle Section 3.3 and from the relevant FIRE-Bench methodology/validation section would be needed.

**Retrieved:** DailyOracle p.3 (0.66); DailyOracle p.1-2 (0.65); DailyOracle p.1 (0.64); FIRE-Bench p.18-19 (0.63); DailyOracle p.2-3 (0.62) | gold page hit: 0.00
*11.0 s*

## Q18 (text-only, insufficient-evidence, medium, answerable: no)

**Question.** According to the distillation paper, what accuracy does a single network reach on the JFT dataset after the knowledge in the specialist models has been distilled back into it?

**Reference answer.** The supplied paper does not establish this. For JFT it reports an ensemble of a generalist baseline plus 61 specialist models whose predictions are combined at inference time (top-1 test accuracy 25.0% to 26.1%, a 4.4% relative improvement; conditional accuracy 43.1% to 45.9%), and it states 'We have not yet shown that we can distill the knowledge in the specialists back into the single large net'. A related idea (using soft targets to stop specialists overfitting) is described as one it is 'currently exploring'. Where the paper does distill, it reports MNIST and speech results (a single acoustic model recovering more than 80% of the frame-accuracy gain of a 10-model ensemble), not JFT.

**System answer.** The evidence does not establish this. The paper explicitly states that distilling the specialists' knowledge back into a single large net was not demonstrated: "We have not yet shown that we can distill the knowledge in the specialists back into the single large net" [Distillation, p.8-9].

What the passages do show instead are results for the *ensemble* of specialists combined with the generalist (not a distilled single network):
- Baseline alone: 25.0% test accuracy on JFT [Distillation, p.6-7]
- Baseline + 61 specialist models (as an ensemble, using the KL-divergence combination procedure): 26.1% test accuracy, a 4.4% relative improvement [Distillation, p.6-7]

So no number is given for a single distilled network's accuracy on JFT, because that experiment was not performed according to the paper.

**Retrieved:** Distillation p.5 (0.69); Distillation p.8-9 (0.63); Distillation p.7-8 (0.61); Distillation p.6-7 (0.61); Distillation p.5-6 (0.61) | gold page hit: 1.00
*7.3 s*

## Q20 (text-only, insufficient-evidence, easy, answerable: no)

**Question.** According to the SWE-bench paper, what resolve rate do agent-based systems (models that run code, navigate the repository and iterate) reach on SWE-bench?

**Reference answer.** The supplied paper does not establish this. It evaluates single-pass language models (ChatGPT-3.5, GPT-4, Claude 2 and others, and the fine-tuned SWE-Llama) that are given BM25-retrieved or oracle files and generate one patch, and its main-text resolve rates are all single-digit percentages (for example Claude 2 resolves 4.8% with oracle retrieval). Agent-based methods appear only as an intended direction: the task can serve as a level playing field for approaches 'ranging from retrieval and long-context models to decision-making agents', and the authors 'encourage future work to investigate different methods (e.g., agent-based approaches, tool augmented LMs)'. No agent results are reported.

**System answer.** The provided passages do not establish a resolve rate for agent-based systems that run code, navigate the repository, and iterate.

The passages only report results for retrieval-based pipelines (BM25 and "Oracle" retrieval) combined with models that generate a single patch, with resolve rates ranging from 0.17% to 4.80% [SWE-bench, p.5-6; SWE-bench, p.26-27]. For example:
- Best BM25-retrieval result: Claude 2 at 1.97% (SWE-bench full) / 3.00% (Lite) [SWE-bench, p.5-6]
- Best "Oracle"-retrieval result: Claude 2 at 4.80% [SWE-bench, p.26-27]

None of these settings involve models running code, navigating the repository, or iterating — they are static retrieve-then-generate pipelines. The passages do not mention or report any dedicated "agent-based" evaluation condition or its resolve rate, so I cannot answer the question from this evidence.

**Retrieved:** SWE-bench p.26-27 (0.66); SWE-bench p.27-28 (0.65); SWE-bench p.3-4 (0.62); SWE-bench p.5-6 (0.61); SWE-bench p.24 (0.61) | gold page hit: 0.75
*8.7 s*

## Q31 (text+table, cross-source, medium, answerable: yes)

**Question.** The ViT paper says smaller patches make a Transformer more expensive. Using the sequence length it implies for 224-px inputs, how do the GMACs and measured throughput of ViT-Base with 32, 16 and 8 pixel patches compare with that expectation?

**Reference answer.** The ViT paper defines the number of patches (the Transformer's sequence length) as N = HW/P^2 and says smaller patch sizes are computationally more expensive. At 224 px that gives N = 49, 196 and 784 for P = 32, 16 and 8, i.e. 4x more tokens at each step. timm shows (parameters nearly constant: 88.22M, 86.57M, 86.58M): GMACs 4.41, 17.58 and 78.22, so 3.99x from B/32 to B/16 and 4.45x from B/16 to B/8; throughput 10,936.95, 2,992.79 and 700.85 samples/s, i.e. 3.65x slower and then 4.27x slower. Cost therefore grows roughly with token count while parameters stay flat; B/8 exceeds 4x in GMACs, which the paper does not explain.

**System answer.** ## What the evidence actually contains

The retrieved ViT passages (pp. 6–9, 18–19) discuss the **scaling study** across patch sizes B/32, B/16, L/32, L/16 (and H/14) and show that "Vision Transformers dominate ResNets on the performance/compute trade‑off" [ViT, p.7], but **none of the passages given explicitly states or quantifies the claim that smaller patches make the Transformer more expensive** — that specific statement/number is not present in the supplied text. What the passages do give is the general ViT patch‑embedding setup referenced in Figure 1/Eq. 1 (patches are linearly projected, Figure 7 shows per‑patch position embeddings) [ViT, p.8‑9], which lets us derive the sequence length for a given patch size. The quantitative comparison below is therefore a calculation using the database numbers plus the architecture fact that an image is split into non‑overlapping P×P patches, not a quote from the paper's prose.

## Step 1 — Sequence length implied by patch size (224‑px image)

N = (224/P)²

| Patch P | N (tokens) | Ratio to previous |
|---|---|---|
| 32 | (224/32)² = 7² = **49** | — |
| 16 | (224/16)² = 14² = **196** | 196/49 = 4.00× |
| 8 | (224/8)² = 28² = **784** | 784/196 = 4.00× |

So halving the patch side length always **quadruples** the token count N, each step.

## Step 2 — What that implies for compute

A Transformer block's cost is roughly:
- MLP / QKV projections: O(N·d²) — linear in N
- Self‑attention: O(N²·d) — quadratic in N

ViT‑Base has hidden size d = 768. Since N = 49 and 196 are both < 768, the linear (projection) term should dominate for the 32→16 step, so GMACs should scale **about 4×** (tracking N). Since N = 784 for patch 8 now **exceeds** d = 768, the quadratic attention term starts to matter, so the 16→8 step should scale **more than 4×**.

## Step 3 — Compare with the measured DB values

GMACs (database result):

| arch | GMACs | Ratio to previous |
|---|---|---|
| vit_base_patch32_224 | 4.41 | — |
| vit_base_patch16_224 | 17.58 | 17.58/4.41 = **3.99×** |
| vit_base_patch8_224 | 78.22 | 78.22/17.58 = **4.45×** |

This matches the expectation closely: the 32→16 jump is almost exactly the ~4× predicted by the linear/N‑scaling regime (N<d), while the 16→8 jump (4.45×) is noticeably **more than 4×**, consistent with crossing into the regime where N(784) > d(768) and the quadratic attention term begins to add extra cost.

Throughput (samples_per_sec), which should fall roughly in inverse proportion to compute if the hardware is compute‑bound:

| arch | samples/sec | Ratio to previous |
|---|---|---|
| vit_base_patch32_224 | 10936.95 | — |
| vit_base_patch16_224 | 2992.79 | 2992.79/10936.95 = **0.274** (≈1/3.65) |
| vit_base_patch8_224 | 700.85 | 700.85/2992.79 = **0.234** (≈1/4.27) |

The throughput drop from patch32→patch16 (÷3.65) is slightly gentler than the 4× rise in GMACs — plausible given batch size differs (1024 vs 768 at patch 8) and small models may be partly memory‑/overhead‑bound rather than purely compute‑bound. The patch16→patch8 throughput drop (÷4.27) is steeper than 4×, mirroring the >4× GMACs increase (4.45×) at that step.

## Conclusion

- The token‑count math (N ∝ 1/P²) predicts a clean 4× compute increase at each patch halving as long as N stays below the hidden size (768); once N exceeds 768 (patch 8, N=784), an extra super‑linear penalty from quadratic self‑attention is expected.
- The measured GMACs from the timm benchmark follow this almost exactly: ~4.0× for 32→16 (in the linear regime) and ~4.45× for 16→8 (in the regime where attention's N² term starts to bite), and throughput falls correspondingly (0.274× then 0.234×).
- So the data **are consistent with** the general "smaller patches → more expensive" intuition, and even reproduce the specific refinement that the cost increase is not uniformly 4× per halving but gets *worse than 4×* once sequence length passes the model's hidden dimension — though this exact mechanism/claim is not stated verbatim in the supplied ViT passages, which only describe the scaling-study comparison across model variants without this cost breakdown [ViT, p.6‑7; ViT, p.18‑19].

**Retrieved:** ViT p.7-8 (0.64); ViT p.6-7 (0.61); ViT p.8-9 (0.61); MAE p.7 (0.61); ViT p.18-19 (0.61) | gold page hit: 0.00
**SQL:** `SELECT   mr.arch,   mr.img_size,   bi.gmacs,   bi.samples_per_sec,   bi.batch_size FROM model_results mr JOIN benchmark_infer bi   ON mr.arch = bi.arch AND mr.img_size = bi.img_size WHERE mr.arch IN ('vit_base_patch32_224', 'vit_base_patch16_224', 'vit_base_patch8_224')   AND mr.img_size = 224 GROUP BY mr.arch, mr.img_size ORDER BY mr.arch;` | overlap with reference result: 0.80
*57.7 s*

## Q32 (text+table, cross-source, medium, answerable: yes)

**Question.** The ResNet paper reports FLOPs for its 18-, 34-, 50-, 101- and 152-layer networks. How do timm's measured GMACs at 224 px compare, and for which depth is the difference largest?

**Reference answer.** The paper's Table 1 gives 1.8, 3.6, 3.8, 7.6 and 11.3 billion FLOPs, and defines its FLOPs as multiply-adds. timm's infer_gmacs at 224 px are 1.82, 3.67, 4.11, 7.83 and 11.56, i.e. +1.1%, +1.9%, +8.2%, +3.0% and +2.3%. The largest difference is for resnet50 (4.11 vs 3.8, +8.2%). Neither PDF explains the gap, so the cause should not be asserted.

**System answer.** ## Comparison: Paper-reported FLOPs vs. timm GMACs (224 px)

The ResNet paper reports the following FLOPs for its ImageNet architectures: 1.8×10⁹ (18-layer), 3.6×10⁹ (34-layer), 3.8×10⁹ (50-layer), 7.6×10⁹ (101-layer), and 11.3×10⁹ (152-layer) [ResNet, p.5], consistent with the statement that "the 152-layer ResNet (11.3 billion FLOPs) still has lower complexity than VGG-16/19 nets" [ResNet, p.6-7].

From the database query, timm's measured GMACs at 224 px for each architecture, compared to these paper values:

| Depth | Paper FLOPs (×10⁹) | timm GMACs | Difference (timm − paper) |
|---|---|---|---|
| ResNet-18 | 1.8 | 1.82 | 0.02 |
| ResNet-34 | 3.6 | 3.67 | 0.07 |
| ResNet-50 | 3.8 | 4.11 | **0.31** |
| ResNet-101 | 7.6 | 7.83 | 0.23 |
| ResNet-152 | 11.3 | 11.56 | 0.26 |

**Observations:**
- In every case, timm's measured GMACs are slightly higher than the paper's reported FLOPs (all differences are positive).
- The absolute gap grows roughly with depth from 18→101 layers, but is not perfectly monotonic — ResNet-152's gap (0.26) is actually smaller than ResNet-50's (0.31) and ResNet-101's (0.23).
- **The largest absolute difference occurs at ResNet-50** (0.31), and it is also the largest in relative terms: 0.31 / 3.8 ≈ 8.2%, versus roughly 1–3% for the other depths (18-layer: 0.02/1.8 ≈ 1.1%; 34-layer: 0.07/3.6 ≈ 1.9%; 101-layer: 0.23/7.6 ≈ 3.0%; 152-layer: 0.26/11.3 ≈ 2.3%).

Note: The passages establish only the paper's reported FLOPs values; they do not explain the source of the discrepancy with timm's measurements (e.g., differences in how MACs vs. FLOPs are counted, or architectural details like the specific downsampling implementation). That explanation is not present in the provided evidence.

**Retrieved:** ResNet p.6-7 (0.65); ResNet p.5 (0.65); ResNet p.4-5 (0.63); ResNet p.5-6 (0.63); ResNet p.7-8 (0.62) | gold page hit: 0.67
**SQL:** `SELECT   bi.arch,   bi.img_size,   bi.gmacs AS timm_gmacs_224,   CASE bi.arch     WHEN 'resnet18' THEN 1.8     WHEN 'resnet34' THEN 3.6     WHEN 'resnet50' THEN 3.8     WHEN 'resnet101' THEN 7.6     WHEN 'resnet152' THEN 11.3   END AS paper_flops_ga,   bi.gmacs - CASE bi.arch     WHEN 'resnet18' THEN 1.8     WHEN 'resnet34' THEN 3.6     WHEN 'resnet50' THEN 3.8     WHEN 'resnet101' THEN 7.6     WHEN 'resnet152' THEN 11.3   END AS diff FROM benchmark_infer bi WHERE bi.arch IN ('resnet18','resnet34','resnet50','resnet101','resnet152')   AND bi.img_size = 224 ORDER BY diff DESC;` | overlap with reference result: 0.69
*20.6 s*

## Q34 (text+table, cross-source, hard, answerable: yes)

**Question.** Among timm rows whose weights tag starts with 'mae', which has the highest ImageNet-R and ImageNet-A top-1, how do ImageNet-R and ImageNet-A top-1 change with model size across these rows, and what pre-training task does the MAE paper describe?

**Reference answer.** Six hiera_*_224.mae_in1k_ft_in1k rows are tagged mae. hiera_huge_224 is highest on ImageNet-R (64.967) and ImageNet-A (66.253) (and Sketch, 50.078), with 672.78M parameters. ImageNet-R and ImageNet-A top-1 both rise at every step with model size: R is 45.78 (tiny), 49.373 (small), 53.14 (base), 55.57 (base_plus), 60.29 (large), 64.967 (huge); A is 30.56, 36.453, 43.4, 49.24, 58.013, 66.253. The drop relative to clean top-1 on the same 200 classes also shrinks with size (R: -49.47 for tiny to -32.243 for huge; A: -65.04 to -31.717), so the larger models lose less under these shifts. The MAE paper describes pre-training that masks random patches (75% in its default) and reconstructs the missing pixels with an encoder that processes only the visible patches. Caveats: the six rows are one family (Hiera, all fine-tuned on ImageNet-1k at 224 px), so this is a trend across six rows, not a controlled test; the MAE paper's own encoder is a plain ViT, Hiera is not in the corpus, and what the timm tag implies about Hiera's recipe is not stated in the PDFs.

**System answer.** ## Highest ImageNet‑R / ImageNet‑A top‑1 among `mae%`‑tagged rows

Sorting the SQL result by `top1_r` (ImageNet‑R) then `top1_a` (ImageNet‑A), the top row is:

- **hiera_huge_224.mae_in1k_ft_in1k**: top1_r = 64.967, top1_a = 66.253

This is also the row with the largest parameter count (672.78 M), so it is simultaneously the best on both metrics.

## How ImageNet‑R and ImageNet‑A top‑1 change with model size

Listing the six rows by increasing `param_count_m`:

| model | params (M) | top1_r (ImageNet‑R) | top1_a (ImageNet‑A) |
|---|---|---|---|
| hiera_tiny_224 | 27.91 | 45.78 | 30.56 |
| hiera_small_224 | 35.01 | 49.373 | 36.453 |
| hiera_base_224 | 51.52 | 53.14 | 43.4 |
| hiera_base_plus_224 | 69.9 | 55.57 | 49.24 |
| hiera_large_224 | 213.74 | 60.29 | 58.013 |
| hiera_huge_224 | 672.78 | 64.967 | 66.253 |

Both metrics increase **monotonically** as parameter count grows:
- ImageNet‑R top‑1: 45.78 → 49.373 → 53.14 → 55.57 → 60.29 → 64.967
- ImageNet‑A top‑1: 30.56 → 36.453 → 43.4 → 49.24 → 58.013 → 66.253

So larger `mae`‑tagged Hiera models yield consistently higher robustness accuracy on both ImageNet‑R and ImageNet‑A, with no reversals in this set.

## MAE pre‑training task (from the paper passages)

The provided MAE passages describe the pretext task as **reconstructing masked image content**: patches of the input image are masked, and the model (an encoder–decoder) is trained to reconstruct the missing content, either as **pixels** or, in a variant, as **discrete tokens** from a pre-trained dVAE tokenizer, via a prediction loss. Specifically:
- "This tokenization improves fine-tuning accuracy by 0.4% vs. unnormalized pixels... Here the MAE decoder predicts the token indices using cross-entropy loss" [MAE, p.6].
- The paper compares "pixels vs. tokens as the MAE reconstruction target," testing "unnormalized pixels," "normalized pixels," and "dVAE tokens" as reconstruction targets, concluding "tokenization is not necessary for our MAE" [MAE, p.8].
- Random masking is central to the task: "The masks are different for each iteration and so they generate new training samples regardless of data augmentation. The pretext task is made difficult by masking and requires less augmentation to regularize training" [MAE, p.6]. Masking strategies (e.g., block-wise vs. random) are compared as part of this masking-based reconstruction task [MAE, p.6].

So, per the passages, MAE pre-trains a ViT encoder/decoder by randomly masking patches of an image and training the model to reconstruct the masked patches (predominantly as raw/normalized pixel values, though token-based reconstruction was also tested and found unnecessary) [MAE, p.6; MAE, p.8].

**Retrieved:** MAE p.8 (0.62); BYOL p.20-22 (0.61); MAE p.6 (0.60); MAE p.7 (0.60); I-JEPA p.5-6 (0.60) | gold page hit: 0.00
**SQL:** `SELECT model, arch, img_size, param_count_m, top1_r, top1_a FROM model_results WHERE weights_tag LIKE 'mae%' ORDER BY top1_r DESC, top1_a DESC;` | overlap with reference result: 0.51
*25.5 s*

## Q35 (text+table, cross-source, hard, answerable: yes)

**Question.** For ViT models released with the same augreg recipe tag, how much higher is ImageNet top-1 when the weights come from ImageNet-21k pre-training plus ImageNet-1k fine-tuning than when trained on ImageNet-1k only, is the gain similar for the Small and Base models, and is the pattern consistent in direction with what the ViT paper says about pre-training data?

**Reference answer.** In all six matched pairs the ImageNet-21k-then-1k weights are better, by 2.56 to 5.82 points: vit_base_patch16_224 +5.38 (84.534 vs 79.154), vit_base_patch16_384 +4.908, vit_base_patch32_224 +5.824, vit_base_patch32_384 +4.608, vit_small_patch16_224 +2.56, vit_small_patch16_384 +2.684. The gain is not the same for the two sizes: the four Base rows gain 4.6 to 5.8 points (mean 5.18) and the two Small rows 2.6 to 2.7 (mean 2.62). This is consistent in direction with the ViT paper, which says large-scale pre-training helps ('large scale training trumps inductive bias') and that larger models show their benefit only with more pre-training data. It is not a confirmation: the paper's evidence uses different pre-training sets (ImageNet, ImageNet-21k, JFT-300M) and includes ViT-Large, which has no pair here, and with only two sizes a size effect cannot be separated from other differences between the Small and Base models.

**System answer.** ## ImageNet Top‑1 Gain: ImageNet‑21k→1k Fine‑tuning vs. ImageNet‑1k‑Only (augreg recipe)

Using the query results, I matched each architecture/image‑size pair across the two weight tags and subtracted:

| arch | img_size | augreg_in1k | augreg_in21k_ft_in1k | Gain (pp) |
|---|---|---|---|---|
| vit_base_patch16 | 224 | 79.154 | 84.534 | **5.380** |
| vit_base_patch16 | 384 | 81.102 | 86.010 | **4.908** |
| vit_base_patch32 | 224 | 74.908 | 80.732 | **5.824** |
| vit_base_patch32 | 384 | 78.750 | 83.358 | **4.608** |
| vit_small_patch16 | 224 | 78.842 | 81.402 | **2.560** |
| vit_small_patch16 | 384 | 81.130 | 83.814 | **2.684** |

(No `augreg_in1k` row exists for `vit_small_patch32`, so no comparison is possible for that config.)

**Is the gain similar for Small vs. Base?**
No. Base models gain roughly **4.6–5.8 percentage points**, while Small models gain only about **2.6–2.7 percentage points** — Base's gain is roughly double Small's. So the benefit of ImageNet‑21k pre‑training + fine‑tuning over ImageNet‑1k‑only training is clearly larger for the bigger (Base) model than for the smaller (Small) model in this result set.

**Is this consistent in direction with the ViT paper?**
Yes, in direction. The ViT paper reports that pre‑training on a larger dataset improves downstream ImageNet accuracy, and that this benefit is more pronounced for larger models: *"When pre-trained on the smallest dataset, ImageNet, ViT-Large models underperform compared to ViT-Base models... With ImageNet-21k pre-training, their performances are similar. Only with JFT-300M, do we see the full benefit of larger models"* [ViT, p.6-7]. The paper's Figure 3 and Table 5 results show the same qualitative pattern — moving from ImageNet-only to ImageNet-21k pre-training raises ImageNet top‑1 accuracy, e.g. for ViT-L/16 going from ImageNet pre-training to ImageNet-21k ("the full benefit of larger models" appears only with larger pre-training data) [ViT, p.15, Table 5].

So:
- **Direction** (more pre-training data → higher ImageNet top-1) matches the timm/augreg results exactly.
- **Magnitude pattern** (bigger models benefiting more from more pre-training data) is also qualitatively consistent — in the timm data, Base (86M-ish param model) gains more than Small, mirroring the paper's statement that larger models need/benefit more from larger pre-training data to reach or exceed smaller models' performance.

**Caveat:** The evidence does not provide a direct head-to-head "ImageNet vs. ImageNet-21k pre-training" comparison for the exact same timm architectures as in the ViT paper's Table 5 (which uses ViT-B/16, ViT-L/16, etc., trained under ViT's own regularization regime, not the "augreg" recipe). The timm query results use a different training recipe ("augreg") than the original ViT paper's Table 5 numbers, so this is a directional corroboration rather than an identical replication.

**Retrieved:** ViT p.6-7 (0.70); ViT p.6-7 (0.68); ViT p.5-6 (0.66); ViT p.15 (0.66); MAE p.7 (0.65) | gold page hit: 0.67
**SQL:** `SELECT   arch,   weights_tag,   img_size,   top1_val FROM model_results WHERE arch IN (   SELECT DISTINCT arch FROM model_results WHERE arch LIKE 'vit_small_patch%' OR arch LIKE 'vit_base_patch%' ) AND (weights_tag LIKE 'augreg_in1k' OR weights_tag LIKE 'augreg_in21k_ft_in1k') ORDER BY arch, weights_tag, img_size;` | overlap with reference result: 0.77
*26.3 s*

## Q37 (text+table, cross-source, hard, answerable: yes)

**Question.** The ViT paper reports that ViT needs roughly 2-4x less compute than ResNets for the same transfer performance. In timm at 224 px, how do ViT-B/16 and ResNet-50/101/152 compare on top-1 and measured throughput, and what does that comparison say, or not say, about the paper's claim?

**Reference answer.** The paper's claim is about pre-training compute (Figure 5 is accuracy vs pre-training exaFLOPs, JFT-300M, controlled study), with the caveat that efficiency can depend on schedule, optimiser and weight decay. timm measures inference throughput and has no pre-training compute. At 224 px, taking the best ViT-B/16 row and the a1h_in1k row of each ResNet (one recipe across depths), vit_base_patch16_224.augreg2_in21k_ft_in1k has 85.108 top-1 at 2,992.79 samples/s (17.58 GMACs), versus resnet152.a1h_in1k 82.818 at 1,976.86 (11.56 GMACs), resnet101.a1h_in1k 81.95 at 2,781.19 (7.83 GMACs) and resnet50.a1h_in1k 80.654 at 4,302.84 (4.11 GMACs). So this ViT-B/16 row is more accurate than all three and faster than resnet152 (1.51x) and resnet101 (1.08x) despite more GMACs, but slower than resnet50. The ranking depends on which rows are compared: the best ResNet-50 row is resnet50.fb_swsl_ig1b_ft_in1k (81.146, trained with extra data) and is still below the best ViT-B/16 row, but the ImageNet-1k-only vit_base_patch16_224.augreg_in1k row (79.154) is below all three a1h_in1k ResNets, so the accuracy differences track pre-training data and recipe as much as architecture. These numbers neither confirm nor refute the 2-4x pre-training-compute claim.

**System answer.** ## Data pulled from the timm query

Taking the best-performing (highest top‑1) checkpoint for each architecture at img_size=224:

| Model | top1_val | samples_per_sec | gmacs | param_count_m |
|---|---|---|---|---|
| vit_base_patch16_224.augreg2_in21k_ft_in1k | 85.108 | 2992.79 | 17.58 | 86.57 |
| resnet50.fb_swsl_ig1b_ft_in1k | 81.146 | 4302.84 | 4.11 | 25.56 |
| resnet101.a1h_in1k | 81.950 | 2781.19 | 7.83 | 44.55 |
| resnet152.a1h_in1k | 82.818 | 1976.86 | 11.56 | 60.19 |

## Pairwise comparison

- **ViT‑B/16 vs ResNet‑50:** ResNet‑50 is faster (4302.84 vs 2992.79 samples/sec → ResNet‑50 is 4302.84/2992.79 ≈ 1.44× the throughput of ViT‑B/16), but it trails on accuracy by 85.108 − 81.146 = 3.96 points.
- **ViT‑B/16 vs ResNet‑101:** ViT‑B/16 is slightly faster (2992.79/2781.19 ≈ 1.08×) *and* more accurate (85.108 vs 81.950, +3.16 points).
- **ViT‑B/16 vs ResNet‑152:** ViT‑B/16 is clearly faster (2992.79/1976.86 ≈ 1.51×) *and* more accurate (85.108 vs 82.818, +2.29 points).

So in this timm snapshot, ViT‑B/16 dominates ResNet‑101 and ResNet‑152 on both axes (higher top‑1 and higher measured throughput), and only loses on raw throughput to the much-smaller, less-accurate ResNet‑50.

## What this does and doesn't say about the paper's claim

The ViT paper's "2–4× less compute for the same transfer performance" claim is based on a **controlled scaling study**: multiple ResNet, ViT, and hybrid models all pre-trained on JFT‑300M (7 or 14 epochs), compared by **total pre-training compute in exaFLOPs** against downstream transfer accuracy (Figure 5, averaged over 5 datasets and on ImageNet) — "Vision Transformers dominate ResNets on the performance/compute trade-off. ViT uses approximately 2−4× less compute to attain the same performance (average over 5 datasets)" [ViT, p.6-7, section 4.3/Figure 5 discussion].

The timm numbers above measure something different:
- **samples_per_sec / step_time_ms / gmacs** here are **inference-time throughput and FLOPs**, not pre-training compute cost. The paper's claim is specifically about pre-training compute (Appendix D.5), not inference speed.
- The timm checkpoints come from varied, non-matched training recipes (e.g., `augreg2_in21k_ft_in1k`, `fb_swsl_ig1b_ft_in1k`, `a1h_in1k`) rather than the paper's controlled JFT‑300M pre-training setup used across models in Figure 5.

So this comparison **does not test or verify** the paper's specific pre-training-compute-vs-accuracy claim. It **does** show a broadly consistent qualitative pattern — ViT‑B/16 reaching higher top‑1 than ResNet‑101/152 while also being faster at inference in this dataset — which is directionally in line with the paper's general finding that "Vision Transformers dominate ResNets on the performance/compute trade-off" [ViT, p.6-7], but the metrics (inference throughput vs. pre-training FLOPs) and training conditions differ, so it is not direct evidence for or against the specific "2–4×" pre-training-compute figure reported in the paper.

**Retrieved:** ViT p.7-8 (0.73); ViT p.6-7 (0.71); ViT p.5-6 (0.69); ViT p.4-5 (0.67); ViT p.5 (0.66) | gold page hit: 1.00
**SQL:** `SELECT   mr.model,   mr.arch,   mr.img_size,   mr.param_count_m,   mr.top1_val,   bi.samples_per_sec,   bi.step_time_ms,   bi.batch_size,   bi.gmacs FROM model_results mr JOIN benchmark_infer bi   ON mr.arch = bi.arch AND mr.img_size = bi.img_size WHERE mr.img_size = 224   AND mr.arch IN ('vit_base_patch16_224', 'resnet50', 'resnet101', 'resnet152') ORDER BY mr.arch, mr.top1_val DESC;` | overlap with reference result: 1.00
*39.8 s*

## Q39 (text+table, cross-source, medium, answerable: yes)

**Question.** The BYOL paper reports 74.3% for a linear classifier on frozen ResNet-50 features and cites supervised ResNet-50 baselines of 76.5% and 78.9%. How many timm ResNet-50 rows at 224 px have a top-1 accuracy at or above each of these three numbers, and what limits how that comparison can be read?

**Reference answer.** The paper's numbers are 74.3% (BYOL, linear evaluation on frozen features), 76.5% and 78.9% (supervised baselines). Among timm's 18 resnet50 rows at 224 px, all 18 are at or above 74.3%, 17 are at or above 76.5% (the exception is resnet50.tv_in1k at 76.156), and 13 are at or above 78.9% (the five below are ra_in1k 78.82, bt_in1k 78.444, a3_in1k 78.052, gluon_in1k 77.58 and tv_in1k 76.156). These are not like-for-like: BYOL's 74.3% is a linear probe on self-supervised features, whereas timm's are fully supervised weights with different recipes, some using extra data (e.g. ig1b, yfcc100m), so the comparison says nothing about whether self-supervised learning is better or worse.

**System answer.** ## Answer

**BYOL's reported numbers:** The paper reports 74.3% top-1 accuracy for a linear classifier on frozen ResNet‑50 (1×) BYOL features, and cites supervised ResNet‑50 baselines of 76.5% [8] and 78.9% [75] [BYOL, p.6].

**timm query result (ResNet‑50, img_size = 224, n_total = 18):**

| Threshold | Rows meeting/exceeding it | Fraction |
|---|---|---|
| ≥ 74.3% | 18 | 18/18 = 100% |
| ≥ 76.5% | 17 | 17/18 ≈ 94% |
| ≥ 78.9% | 13 | 13/18 ≈ 72% |

So **all 18** timm ResNet‑50@224 entries beat BYOL's linear-probe number, **17 of 18** beat the first supervised baseline (76.5%), and **13 of 18** beat the stronger supervised baseline (78.9%).

## What limits how this comparison can be read

1. **Different training objectives/protocols are being compared.** The 74.3% figure is a *linear evaluation* result — a linear classifier trained on frozen features from a self-supervised (BYOL) encoder [BYOL, p.6]. The timm `model_results` rows (per the query) are standard `top1_val` entries for the `resnet50` architecture, which are presumably fully end‑to‑end supervised models. Comparing a frozen-feature linear probe to fully fine‑tuned supervised networks is not an apples-to-apples test of representation quality; the SQL result only tells us how many timm ResNet-50 entries exceed these numbers, not why.

2. **The query gives no information on training recipe, augmentation, schedule length, or epoch count** for the timm rows. BYOL's own appendix shows that supervised accuracy is highly sensitive to such choices: their own ResNet‑50 (1×) supervised reproduction using RandAugment reached 76.4% top‑1 [BYOL, p.20‑22, Table 9], versus the 76.5% baseline from [8] cited in the main text — i.e., different supervised recipes for the *same* architecture already span a measurable range. Without knowing what recipes/epochs/augmentations produced the timm numbers, we cannot say whether the timm models are more comparable to [8]'s baseline, to [75]'s baseline, or to neither.

3. **img_size = 224 does not guarantee identical evaluation protocol.** BYOL's own evaluation (p.17-18, Table 7) shows that even small protocol changes (pre-train augmentations, logits regularization) shift ResNet‑50 top‑1 by up to ~0.5 points (74.3% → 74.8%). The timm rows filtered only by `img_size = 224` could include models trained/evaluated with different crop strategies, test-time resolution tricks, or longer training than either [8] or [75] used, so matching img_size alone does not establish a controlled, like-for-like comparison.

4. **The query only reports counts, not which specific models exceed which threshold**, so we cannot verify whether the models beating 78.9% use techniques unrelated to representation learning (e.g., distillation, extended schedules, modern augmentation stacks) that would make them incomparable to the original supervised baselines cited in the BYOL paper.

**In short:** the data shows that essentially all 18 timm ResNet‑50@224 entries surpass BYOL's 74.3% linear-probe accuracy, most (17/18) surpass 76.5%, and a majority (13/18) surpass 78.9%. But because the SQL result contains no information about training protocol, augmentation, or whether these are linear-probe vs. fully fine-tuned models, this comparison cannot be used to directly evaluate BYOL's self-supervised representation quality against the supervised baselines in the way the paper itself attempts (same-protocol supervised reproduction, e.g., 76.4% for their own ResNet-50 baseline [BYOL, p.20-22]). The evidence establishes only the raw counts, not the comparability of training conditions.

**Retrieved:** BYOL p.20-22 (0.77); BYOL p.6 (0.74); BYOL p.6-7 (0.73); BYOL p.19-20 (0.71); BYOL p.17-18 (0.71) | gold page hit: 1.00
**SQL:** `SELECT   SUM(CASE WHEN top1_val >= 74.3 THEN 1 ELSE 0 END) AS n_ge_74_3,   SUM(CASE WHEN top1_val >= 76.5 THEN 1 ELSE 0 END) AS n_ge_76_5,   SUM(CASE WHEN top1_val >= 78.9 THEN 1 ELSE 0 END) AS n_ge_78_9,   COUNT(*) AS n_total_resnet50_224 FROM model_results WHERE arch = 'resnet50'   AND img_size = 224;` | overlap with reference result: 1.00
*34.3 s*

## Q40 (text+table, cross-source, medium, answerable: yes)

**Question.** The ResNet paper says its 152-layer network has lower complexity than VGG-16/19. Using timm's measurements at 224 px, how do parameters, GMACs, throughput and top-1 of resnet152 compare with vgg16 and vgg19, and does lower FLOPs mean faster in this benchmark?

**Reference answer.** The paper says the 152-layer ResNet (11.3 billion FLOPs) has lower complexity than VGG-16/19 (15.3/19.6 billion FLOPs). timm: resnet152 has 60.19M parameters, 11.56 GMACs, 1,976.86 samples/s and tv_in1k top-1 78.33; vgg16 has 138.36M, 15.47 GMACs, 2,235.61 samples/s, top-1 71.594; vgg19 has 143.67M, 19.63 GMACs, 2,044.71 samples/s, top-1 72.4. So resnet152 has 2.3-2.4x fewer parameters, 1.34-1.70x fewer GMACs and higher top-1 (with torchvision weights), but its measured throughput is about 12% lower than vgg16 and 3% lower than vgg19 on this GPU. Lower FLOPs therefore did not mean higher throughput here; the paper's claim concerns FLOPs, not measured speed.

**System answer.** ## Paper's claim

The ResNet paper states that despite having many more layers, "the 152-layer ResNet (11.3 billion FLOPs) still has lower complexity than VGG-16/19 nets (15.3/19.6 billion FLOPs)" [ResNet, p.6-7].

## What the timm benchmark (224 px) shows

| Model | Params (M) | GMACs | Throughput (samples/sec, bs=1024) | Top‑1 (best variant) |
|---|---|---|---|---|
| resnet152 | 60.19 | 11.56 | 1976.86 | 82.818 (a1h_in1k) |
| vgg16 | 138.36 | 15.47 | 2235.61 | 71.594 |
| vgg19 | 143.67 | 19.63 | 2044.71 | 72.400 |

(Note: timm reports GMACs, not FLOPs; FLOPs is commonly ≈2×MACs, so the absolute numbers differ from the paper's "11.3/15.3/19.6 billion FLOPs," but the *relative ordering* — ResNet-152 < VGG-16 < VGG-19 — matches the paper's claim.)

**Parameters:**
- resnet152/vgg16 = 60.19/138.36 ≈ 0.435 → ResNet‑152 has about 2.3× fewer parameters than VGG‑16.
- resnet152/vgg19 = 60.19/143.67 ≈ 0.419 → about 2.4× fewer than VGG‑19.

**GMACs (complexity):**
- resnet152/vgg16 = 11.56/15.47 ≈ 0.747 → ResNet‑152 uses ~25% fewer MACs than VGG‑16.
- resnet152/vgg19 = 11.56/19.63 ≈ 0.589 → ~41% fewer MACs than VGG‑19.
This confirms the paper's qualitative claim: ResNet‑152 has lower computational complexity than both VGG nets.

**Throughput (samples/sec):**
- resnet152/vgg16 = 1976.86/2235.61 ≈ 0.884 → ResNet‑152 is about 11.6% **slower** than VGG‑16.
- resnet152/vgg19 = 1976.86/2044.71 ≈ 0.967 → ResNet‑152 is about 3.3% **slower** than VGG‑19.

**Top‑1 accuracy:**
- ResNet‑152 best variant − VGG‑16 = 82.818 − 71.594 = 11.224 points higher.
- ResNet‑152 best variant − VGG‑19 = 82.818 − 72.400 = 10.418 points higher.

## Does lower FLOPs mean faster here?

No. In this benchmark, lower GMACs does **not** translate into higher throughput: ResNet‑152 has ~25–41% fewer GMACs than VGG‑16/19 (consistent with the paper's complexity claim [ResNet, p.6-7]), yet it runs *slower* on this hardware/batch setting (1976.86 samples/sec vs. 2235.61 for VGG‑16 and 2044.71 for VGG‑19). This indicates that raw FLOP/MAC count is not a reliable proxy for real-world throughput — likely because ResNet‑152's depth (many sequential bottleneck blocks) and its structure incur more latency/overhead (e.g., sequential dependency, memory-bound operations) than VGG's wider, shallower, more parallelizable convolutions, even though VGG does more total multiply-adds and has far more parameters. The accuracy picture, however, strongly favors ResNet‑152, which beats both VGG models by ~10–11 top‑1 points despite its parameter and compute advantage.

**Retrieved:** ResNet p.5-6 (0.64); ResNet p.6-7 (0.62); ResNet p.3-4 (0.61); ResNet p.5 (0.60); ViT p.16-17 (0.60) | gold page hit: 0.50
**SQL:** `SELECT   mr.arch,   mr.model,   mr.img_size,   mr.param_count_m,   bi.gmacs,   bi.samples_per_sec,   bi.batch_size,   mr.top1_val FROM model_results mr JOIN benchmark_infer bi   ON mr.arch = bi.arch AND mr.img_size = bi.img_size WHERE mr.arch IN ('resnet152', 'vgg16', 'vgg19')   AND mr.img_size = 224 ORDER BY mr.arch;` | overlap with reference result: 1.00
*31.2 s*

## Q42 (text-only, conceptual, medium, answerable: yes)

**Question.** Does the MMLU paper attribute its models' accuracy mainly to parameter count? Use its GPT-3, UnifiedQA and smaller fine-tuned model comparisons.

**Reference answer.** Not mainly: size matters but is not sufficient. In few-shot GPT-3 (Table 1) the three smaller models are near random (Small 25.9%, Medium 24.9%, Large 26.0% against 25.0% for random) while the 175B X-Large model reaches 43.9% (about 37.7% zero-shot). But UnifiedQA, fine-tuned on other QA datasets and tested without further tuning, reaches 48.9% with 11B parameters, better than GPT-3 X-Large despite an order of magnitude fewer parameters, and its smallest 60M variant gets about 29.3%. In Appendix A.1 RoBERTa-base (125M) gets 27.9%, ALBERT-xxlarge (223M) 27.1% and GPT-2 (1.5B) 32.4%; UnifiedQA-60M beats RoBERTa and ALBERT with fewer parameters and UnifiedQA-3B (43.7%) beats GPT-2, which the authors say suggests T5's larger pretraining dataset helps. They conclude that model size is a key component but fine-tuning also helps; the data-size explanation is a suggestion, and the models differ in architecture, fine-tuning data and evaluation regime (GPT-3 few-shot, UnifiedQA tested under distribution shift), so it is not a controlled test.

**System answer.** No — the paper treats parameter count as important but explicitly not the main driver, since fine-tuning and pretraining data size also matter a great deal, and parameter count alone fails to explain several of its comparisons.

**Evidence for size mattering:**
- Among GPT-3 variants, only the 175B X-Large model does much better than random: "the three smaller GPT-3 models have near random accuracy (around 25%)... the X-Large 175 billion parameter GPT-3 model performs substantially better than random, with an accuracy of 43.9%" [MMLU, p.6-7].

**Evidence that size is not the main/only factor — fine-tuning matters:**
- UnifiedQA (11B params, far smaller than GPT-3 X-Large's 175B) beats few-shot GPT-3 X-Large: "it attains 48.9% accuracy. This performs better than the few-shot GPT-3 X-Large model, despite UnifiedQA have an order of magnitude fewer parameters" [MMLU, p.6-7]. The paper draws the explicit conclusion: "These results suggest that while model size is a key component for achieving strong performance, fine-tuning also helps" [MMLU, p.6-7].
- The tiny UnifiedQA variant (60M params) still beats two much larger GPT-3 models and the small fine-tuned baselines: "the smallest UnifiedQA variant, with just 60 million parameters, has approximately 29.3% accuracy" [MMLU, p.6-7], compared to GPT-3 Small/Medium/Large (24.4–26.0% range per the 43.9%-context table) [MMLU, p.5-6, Table 1].

**Evidence that pretraining data size, not just parameters, matters:**
- Comparing similarly-sized fine-tuned models: "UnifiedQA's smallest variant, which has just 60 million parameters and approximately 29.3% accuracy... obtains higher accuracy than RoBERTa and ALBERT, even though it has fewer parameters [RoBERTa-base: 125M, ALBERT-xxlarge: 223M]. This suggests that its larger pretraining dataset enables higher accuracy" [MMLU, p.11-12]. Numerically: UnifiedQA 60M → 29.3% vs. RoBERTa 125M → 27.9% vs. ALBERT 223M → 27.1% [MMLU, p.11-12] — accuracy here is inversely related to parameter count among these three models, directly contradicting a pure size-based explanation.
- Similarly, "UnifiedQA with 3 billion parameters attains 43.7%, while the similarly sized GPT-2 model with 1.5 billion parameters attains 32.4% accuracy. This again suggests that T5's larger pretraining dataset size (and therefore UnifiedQA's pretraining dataset size) can increase accuracy" [MMLU, p.11-12]. Here GPT-2 (1.5B) and UnifiedQA (3B) differ by roughly 2x in parameters but by 11.3 percentage points in accuracy, which the paper attributes to pretraining data rather than scale alone.

**Conclusion:** The evidence shows the MMLU paper treats parameter count as *a* key component ("model size is a key component for achieving strong performance" [MMLU, p.6-7]) but not the primary explanatory factor overall — it repeatedly highlights cases where smaller fine-tuned models (UnifiedQA) outperform much larger few-shot models (GPT-3 X-Large) and where models with fewer parameters outperform larger ones among the small fine-tuned baselines, attributing these gaps to fine-tuning and pretraining dataset size rather than parameter count [MMLU, p.6-7; p.11-12].

**Retrieved:** MMLU p.6-7 (0.69); MMLU p.11-12 (0.68); MMLU p.5-6 (0.65); MMLU p.12-14 (0.64); MMLU p.10-11 (0.61) | gold page hit: 1.00
*16.4 s*

## Q43 (text-only, cross-paper, hard, answerable: yes)

**Question.** MMLU, SWE-bench and FIRE-Bench each have to worry that a model may have seen benchmark content during training. What check does each paper run, what does it find, and how strongly does each paper state its conclusion?

**Reference answer.** MMLU (Appendix B.2): memorized questions would have low entropy and high accuracy, but accuracy and question entropy are not positively correlated (correlation between average log probability and accuracy r = -0.43 zero-shot, -0.56 few-shot), which 'suggests that our exact questions were not memorized'. The authors add that models still met text related to the questions through Wikipedia, and promise a list of question sources. SWE-bench (Section 5): resolve rates for PRs created before versus after 2023 in the oracle setting show little difference for most models (Claude 2 4.87% vs 4.23%, ChatGPT-3.5 0.49% vs 0.77%, SWE-Llama 13b 3.98% vs 3.85%), GPT-4 being the exception (1.96% vs 0.0%, on a 25% subset); the authors call this 'largely promising' since models are 'unlikely to cheat' by generating a more recent repository version, and note that new instances can be collected after a model's training date. FIRE-Bench (Section 5.4): F1 on tasks published before versus after each model's knowledge cutoff, stratified by difficulty (Table 6), shows no consistent advantage for pre-cutoff tasks; the authors call the analysis coarse (approximate cutoff dates, unknown training data, small per-category samples) and say it 'suggests the absence of a strong contamination signal rather than proving its absence'. The three checks measure different things (exact-question memorization versus date-based exposure) and none can rule contamination out, so their results are not comparable and no benchmark should be called cleaner on this evidence.

**System answer.** **Short answer: the provided passages do not contain evidence of a data‑contamination/memorization check for any of the three papers.**

Here is what the evidence actually shows for each:

**MMLU**
No passages from an MMLU paper were provided at all. I have no evidence about any check it runs for training-data contamination, its findings, or how strongly it states a conclusion.

**SWE-bench**
The SWE-bench passages supplied cover the abstract/introduction [SWE-bench, p.1], the benchmark-construction intro [SWE-bench, p.1-2], and the ethics/reproducibility/acknowledgements sections [SWE-bench, p.11-12]. None of these explicitly describe a test for whether models had seen the benchmark's GitHub issues/PRs during pretraining, nor any resulting finding. The closest related statement is a design feature rather than an empirical check: SWE-bench is built to allow "the ability to continuously update the benchmark with new instances, requiring minimal human intervention" [SWE-bench, p.1-2], which is framed as a mitigation strategy for benchmark staleness/saturation, not as a reported contamination test with results.

**FIRE-Bench**
The FIRE-Bench passages supplied cover a benchmark-scale comparison table (Table 9) and paper-release details (Appendix B/C) [FIRE-Bench, p.19-20], and a list of the 30 core papers with their venues/references (Appendix list, Table 8 intro) [FIRE-Bench, p.15-17]. Neither passage discusses checking whether an evaluated model had prior exposure to the research papers or their findings during training, nor reports any such finding.

**Conclusion**
Based strictly on the passages given, none of the three papers' contamination/memorization checks, findings, or strength of conclusion can be determined. To answer this question properly, passages specifically addressing data contamination (e.g., an MMLU section on benchmark leakage, a SWE-bench section on training-data decontamination, or a FIRE-Bench section on prior exposure to the selected papers) would be needed.

**Retrieved:** FIRE-Bench p.19-20 (0.61); SWE-bench p.11-12 (0.59); SWE-bench p.1-2 (0.59); SWE-bench p.1 (0.58); FIRE-Bench p.15-17 (0.58) | gold page hit: 0.00
*17.9 s*

## Q44 (text-only, conceptual, medium, answerable: yes)

**Question.** In SWE-bench's baseline experiments, how are files chosen as model context (BM25 versus an 'oracle'), and what does the paper find about whether giving the model more retrieved context helps?

**Reference answer.** The baselines either retrieve files with BM25 at three context limits (13k, 27k and 50k tokens), because dense retrieval is ill-suited to the very long keys and queries, or use an 'oracle' setting that supplies the files edited by the reference patch. BM25 recall of the oracle files rises with the context limit (average 29.58 / 44.41 / 51.06 for 13k / 27k / 50k), but Claude 2's resolve rate falls (1.96 / 1.87 / 1.22), and the authors say performance drops even though recall rises because models are ineffective at localizing problematic code; models do best on the shortest context. With the oracle retriever Claude 2 resolves 4.8% of issues, and in the 'oracle'-collapsed setting (oracle files, with code not directly modified by the PR collapsed except for +/-15 lines) GPT-4 rises from 1.3% to 3.4% and Claude 2 from 4.8% to 5.9%.

**System answer.** ## How context files are chosen

SWE-bench's baselines use two methods to select which files from a repository are provided as context to the model when generating a patch:

1. **BM25 ("sparse") retrieval**: Since codebases are far too large to fit in a model's context window (438K lines on average, vs. issue text averaging only 195 words) [SWE-bench, p.4-5], the benchmark uses BM25 (Robertson et al., 2009) to retrieve relevant files using the issue text as a natural-language query. The authors note that "dense retrieval methods are ill-suited to our setting due to very long key and query lengths, and especially the unusual setting of retrieving code documents with natural language queries" [SWE-bench, p.4-5]. Three different maximum context limits (13k, 27k, 50k tokens) are tried, retrieving as many files as fit within each limit, and the best-performing limit per model is reported [SWE-bench, p.5-6].

2. **"Oracle" retrieval**: This setting directly uses the files edited by the reference (gold) patch that actually solved the issue on GitHub. The paper calls this "less realistic, since an engineer working on addressing an issue may not know a priori which files need to be modified," and also notes it "is not necessarily comprehensive since edited files alone may not include all the required context" [SWE-bench, p.5-6 / p.4-5].

## Does more context help?

The paper finds that **more retrieved context does not help — and often hurts** performance:

- **"From observation, models perform best on the shortest context window"** [SWE-bench, p.5-6], confirmed by Table 2 resolve rates with BM25:
 - Claude 2: 1.96% (13k) → 1.87% (27k) → 1.22% (50k)
 - SWE-Llama 7b: 0.70% (13k) → 0.31% (27k) → 0.00% (50k)
 - SWE-Llama 13b: 0.70% (13k) → 0.48% (27k) → 0.00% (50k)
 [SWE-bench, p.5-6]

- **"Difficulty correlates with context length"**: longer contexts correspond to harder/worse performance, consistent with models being "typically asked to generate shorter code snippets with limited context provided" [SWE-bench, p.5-6].

- Even the "oracle" retrieval — which gives presumably the *most relevant* (though not necessarily complete) context — substantially outperforms BM25: Claude 2 resolves 4.80% under oracle vs. 1.96%–1.97% under BM25 [SWE-bench, p.26-27; p.5-6]. This suggests the issue is not "more context" per se, but relevance/precision of context — oracle retrieval gives fewer but more precisely correct files, while BM25 with larger limits adds more files that are not necessarily useful or edited.

- Relatedly, BM25 recall relative to oracle files actually improves with larger context windows (e.g., "Any" file recall: 34.77% at 13k → 51.27% at 27k → 58.38% at 50k; Table 3) [SWE-bench, p.5-6], yet resolve rates still drop as context grows — meaning retrieving more of the right files along with more noise does not translate into better task performance.

- The paper also notes finetuned SWE-Llama models are particularly sensitive to this: since they were "fine-tuned using the 'oracle' retrieval as context," the shift to BM25-retrieved (and especially longer, noisier) context "makes it difficult for the model to perform reliably," since "SWE-Llama was trained to edit every file included as context whereas in the BM25 setting many files provided in context are not expected to be changed" [SWE-bench, p.7-8].

**Conclusion**: The paper's finding is that adding more retrieved context (larger token budgets) generally does **not** help and tends to **decrease** resolve rates across models, while a smaller, more precisely targeted context (oracle, or the shortest BM25 limit) yields better results — implying relevance of context matters more than quantity.

**Retrieved:** SWE-bench p.5-6 (0.74); SWE-bench p.7-8 (0.67); SWE-bench p.5-6 (0.66); SWE-bench p.26-27 (0.64); SWE-bench p.4-5 (0.63) | gold page hit: 1.00
*18.4 s*

## Q45 (text-only, cross-paper, medium, answerable: yes)

**Question.** BYOL reports that its accuracy stays stable over a wide range of batch sizes. What does BYOL say causes the drop at smaller batch sizes, and where does the Batch Normalization paper say the statistics used for normalization come from during training?

**Reference answer.** BYOL (Figure 3a, batch sizes 128 to 4096): BYOL's performance remains stable from 256 to 4096 and only drops for smaller values 'due to batch normalization layers in the encoder'; a footnote says the only dependency on batch size in its training pipeline sits within the batch normalization layers. SimCLR, by contrast, deteriorates rapidly as the batch size falls, likely because there are fewer negative examples. BatchNorm paper: because training uses mini-batches, each mini-batch produces estimates of the mean and variance of each activation, and these statistics are used for the normalization and can fully participate in the gradient backpropagation. So during training a batch-normalized layer normalizes each example with statistics estimated from its mini-batch, which is where BYOL locates its batch-size dependence. Neither paper analyses why small batches hurt: BYOL does not explain the drop beyond naming the BN layers, and the BatchNorm paper does not discuss small-batch performance or BYOL, so the link is an inference from the two papers rather than a claim either makes.

**System answer.** **What causes the drop at smaller batch sizes (BYOL):**
BYOL states that its performance "remains stable over a wide range of batch sizes from 256 to 4096, and only drops for smaller values due to batch normalization layers in the encoder" [BYOL, p.7-8]. This is reiterated in the appendix ablation, which attributes the drop at batch size 64 to "the ill behaviour of batch normalization at low batch sizes" [BYOL, p.25-26].

**Source of normalization statistics in the Batch Normalization paper:**
The provided passages do not include any excerpt from the original Batch Normalization paper itself — all five passages are from BYOL. Therefore, the evidence given does not establish where the Batch Normalization paper says the training-time normalization statistics come from (e.g., whether they are computed per mini-batch). I cannot answer that part of the question based on the passages provided.

**Retrieved:** BYOL p.29-30 (0.71); BYOL p.7-8 (0.67); BYOL p.25-26 (0.67); BYOL p.28-30 (0.66); BYOL p.5-6 (0.65) | gold page hit: 0.67
*7.1 s*
