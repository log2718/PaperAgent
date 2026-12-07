# Report: runs/token_k20

35 questions, 0 errors, mean latency 21.3 s.

| Source type | Retrieval page hit | SQL value overlap | Answers with abstention wording |
|---|---|---|---|
| text-only | 0.86 (n=21) | - | 13 of 21 |
| table-only | - | 0.71 (n=7) | 0 of 7 |
| text+table | 0.67 (n=7) | 0.85 (n=7) | 3 of 7 |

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

**System answer.** ## Comparison of 18-layer vs. 34-layer: plain vs. residual

**Results (top-1 error, 10-crop testing, Table 2):**
| | plain | ResNet |
|---|---|---|
|18 layers|27.94|27.88|
|34 layers|28.54|25.03|

- In the **plain** networks, going deeper *hurts*: "the 34-layer plain net has higher training error throughout the whole training procedure, even though the solution space of the 18-layer plain network is a subspace of that of the 34-layer one" [ResNet, p.5]. The 34-layer plain net's validation error (28.54%) is worse than the 18-layer plain net's (27.94%) [ResNet, p.5, Table 2].
- In the **residual** networks, the situation is reversed: "the 34-layer ResNet is better than the 18-layer ResNet (by 2.8%)" [ResNet, p.5-6]. Concretely, 34-layer ResNet achieves 25.03% vs. 18-layer ResNet's 27.88% [ResNet, p.5, Table 2] — a difference of 27.88 − 25.03 = 2.85%, consistent with the stated "by 2.8%."
- The authors also note that "compared to its plain counterpart, the 34-layer ResNet reduces the top-1 error by 3.5%" [ResNet, p.6] (28.54 − 25.03 = 3.51%, matching this claim).
- For the 18-layer case, plain and residual nets are "comparably accurate" (27.94 vs. 27.88), but "the 18-layer ResNet converges faster" [ResNet, p.6].
- In this first comparison, the ResNets used "identity mapping for all shortcuts and zero-padding for increasing dimensions (option A)," so "they have no extra parameter compared to the plain counterparts" [ResNet, p.5]. Thus the architectures differ only in the presence of the identity shortcut connections (Fig. 3, right) added to each pair of 3×3 filters [ResNet, p.5], not in depth, width, or parameter count.

## Why the authors argue the plain network's degradation is not due to vanishing gradients

The authors give three pieces of evidence [ResNet, p.5]:

1. **BN ensures healthy signal propagation**: "These plain networks are trained with BN [16], which ensures forward propagated signals to have non-zero variances."
2. **Backward gradients are also healthy**: "We also verify that the backward propagated gradients exhibit healthy norms with BN. So neither forward nor backward signals vanish."
3. **The 34-layer plain net still trains reasonably well**: "the 34-layer plain net is still able to achieve competitive accuracy (Table 3), suggesting that the solver works to some extent."

From this they **conjecture** instead that "the deep plain nets may have exponentially low convergence rates, which impact the reducing of the training error," explicitly stating that "the reason for such optimization difficulties will be studied in the future" [ResNet, p.5]. They also note that training for 3× more iterations still produced the same degradation problem, "suggesting that this problem cannot be feasibly addressed by simply using more iterations" [ResNet, p.5, footnote 3] — further supporting that the issue is not a simple vanishing-gradient/undertraining artifact.

The passages do not provide further detail on how the backward-gradient-norm verification was conducted, so the claim rests on the general evidence cited above rather than a specific experimental protocol described in the excerpts.

**Retrieved:** ResNet p.5 (0.84); ResNet p.5-6 (0.83); ResNet p.7-8 (0.81); ResNet p.6 (0.81); ResNet p.3-4 (0.80); ResNet p.8 (0.80); ResNet p.1-2 (0.77); ResNet p.2 (0.76); ResNet p.4-5 (0.76); ResNet p.6-7 (0.75); ResNet p.4 (0.75); ResNet p.1 (0.73); ResNet p.9-10 (0.73); BatchNorm p.2 (0.72); ResNet p.2-3 (0.72); BatchNorm p.6 (0.72); ResNet p.12 (0.71); BatchNorm p.2-3 (0.71); ResNet p.8-9 (0.71); BatchNorm p.1-2 (0.71) | gold page hit: 1.00
*31.7 s*

## Q02 (text-only, factual, medium, answerable: yes)

**Question.** In BabyCL's main results (Table 1), how do the Labeled-S 4AFC accuracies of BabyCL (k = 4 and k = 8) compare with the offline CVCL upper bound and with the one-pass and compute-matched streaming baselines, and what do the authors conclude from the compute-matched baseline?

**Reference answer.** Table 1 (4AFC, Labeled-S, mean +/- CI): offline CVCL (i.i.d., 400 epochs, upper bound) 57.31 +/- 1.13; one-pass CVCL (naive streaming) 27.52 +/- 3.12; CL-CVCL (compute-matched) 36.41 +/- 2.31; BabyCL with k=4 41.08 +/- 1.79 and with k=8 43.38 +/- 1.47. Both BabyCL settings beat both streaming baselines (k=8 is 15.86 points above one-pass CVCL and 6.97 above CL-CVCL), k=8 is 2.30 above k=4, and both remain below the offline upper bound (k=8 by 13.93 points). The authors conclude that BabyCL substantially closes but does not match the gap to offline training, and because CL-CVCL is matched in optimization work to BabyCL's gradient budget (at k=8), BabyCL's advantage 'cannot be explained by gradient count alone'.

**System answer.** ## Table 1 Results: Labeled-S 4AFC Accuracy

| Method | Accuracy (%) |
|---|---|
| Offline CVCL (i.i.d.) | 57.31 ± 1.13 |
| One-pass CVCL (streaming) | 27.52 ± 3.12 |
| CL-CVCL (compute-matched) | 36.41 ± 2.31 |
| BabyCL (k = 4) | 41.08 ± 1.79 |
| BabyCL (k = 8) | 43.38 ± 1.47 |

[BabyCL, p.5-6]

### Comparisons

**Vs. offline CVCL upper bound (57.31–57.45%):** Both BabyCL variants fall short of offline CVCL. The text notes BabyCL "substantially closes the gap to offline CVCL (57.45%) but does not match it" [BabyCL, p.6-7]. Using the main-text figure for BabyCL k=8 (44.46%, slightly different from the table's 43.38%), the remaining gap is roughly 57.45 − 44.46 ≈ 13 percentage points.

**Vs. one-pass CVCL (27.52%):** Both BabyCL settings far exceed one-pass streaming — k=4 is +13.56 points (41.08 − 27.52) and k=8 is +15.86 points (43.38 − 27.52). The authors state "One-pass CVCL collapses to 25.68% [sic, main text figure], confirming that a training recipe designed for i.i.d. data does not transfer to streaming" [BabyCL, p.6-7].

**Vs. CL-CVCL, compute-matched (36.41%):** Both BabyCL variants outperform this baseline — k=4 by +4.67 points (41.08 − 36.41) and k=8 by +6.97 points (43.38 − 36.41). Using the main-text numbers, BabyCL (k=8) reaches 44.46% versus CL-CVCL's 35.32%, a gap the authors highlight explicitly [BabyCL, p.6-7].

### Authors' conclusion from the compute-matched comparison

Because CL-CVCL is matched to BabyCL's gradient/update budget at k=8 (~6× revisitation per item) [BabyCL, p.6-7], any advantage BabyCL shows cannot be attributed merely to doing more optimization steps. The authors state: "Because CL-CVCL is matched in optimization work, the gap cannot be explained by gradient count alone; it reflects the benefit of organizing the stream through event segmentation and of combining visual self-supervision with cross-modal grounding" [BabyCL, p.6-7]. They further note that "insertion-time resampling (from k=4 to k=8) yields a further 2.6-point gain, indicating that the continual-structure benefits compound with more thorough revisitation of newly inserted content" [BabyCL, p.6-7].

**Note on discrepancy:** The passages contain two sets of numbers for CL-CVCL and one-pass CVCL: Table 1 reports 36.41% and 27.52%, while the main-text narrative in [BabyCL, p.6-7] cites 35.32% and 25.68% for the same baselines. The evidence does not reconcile this discrepancy (possibly different seeds/runs), so both figures are reported above as given in the passages.

**Retrieved:** BabyCL p.5-6 (0.82); BabyCL p.6-7 (0.81); BabyCL p.14-15 (0.76); BabyCL p.7-8 (0.76); BabyCL p.10-12 (0.76); BabyCL p.9-10 (0.74); BabyCL p.8-9 (0.72); BabyCL p.6-7 (0.72); BabyCL p.13-14 (0.70); BabyCL p.14 (0.69); BabyCL p.4-5 (0.68); BYOL p.28-30 (0.68); BabyCL p.3-4 (0.67); BYOL p.9 (0.67); BYOL p.7-8 (0.67); BYOL p.27-28 (0.66); ResNet p.10 (0.66); ResNet p.9-10 (0.66); ViT p.5-6 (0.66); BYOL p.5-6 (0.65) | gold page hit: 1.00
*14.5 s*

## Q03 (text-only, factual, medium, answerable: yes)

**Question.** How does I-JEPA sample its target and context blocks (number of target blocks, scale and aspect-ratio ranges), and where in the pipeline are the target blocks 'masked'?

**Reference answer.** I-JEPA typically samples M = 4 target blocks, each with random aspect ratio in (0.75, 1.5) and random scale in (0.15, 0.2). The context is a single block with scale in (0.85, 1.0) and unit aspect ratio, from which any region overlapping the targets is removed so the prediction task is non-trivial. The target blocks are obtained by masking the output of the target encoder, not its input, which the paper calls crucial for high-semantic-level targets. The loss is the average L2 distance between predicted and target patch-level representations, and the target encoder is an exponential moving average of the context encoder.

**System answer.** ## Target and Context Block Sampling in I-JEPA

**Target blocks:**
- I-JEPA samples **M = 4** (possibly overlapping) target blocks by default [I-JEPA, p.3-4, section: 3. Method; I-JEPA, p.12, section: A. Implementation Details].
- Each target block is sampled with a **random aspect ratio in the range (0.75, 1.5)** and a **random scale in the range (0.15, 0.2)** [I-JEPA, p.3-4, section: 3. Method].

**Context block:**
- A **single** context block x is sampled with a **random scale in the range (0.85, 1.0)** and **unit aspect ratio** [I-JEPA, p.3-4, section: 3. Method; I-JEPA, p.12, section: A. Implementation Details].
- Since target blocks are sampled independently from the context block, there may be significant overlap. To ensure a non-trivial prediction task, **any overlapping regions between the context block and the target blocks are removed from the context block** [I-JEPA, p.3-4, section: 3. Method].
- The context-block mask and target-block masks are sampled independently for each image in the mini-batch, with all context masks on a co-located GPU restricted to be the same size (similarly for target masks), to enable efficient batch processing [I-JEPA, p.12, section: A. Implementation Details].

**Where masking is applied to target blocks:**
- A key design choice is that target blocks are obtained by **masking the output of the target-encoder, not the input**: "Note that the target blocks are obtained by masking the output of the target-encoder, not the input. This distinction is crucial to ensure target representations of a high semantic level" [I-JEPA, p.3-4, section: 3. Method].
- Concretely, the full image y is first fed through the target-encoder f̄θ to obtain patch-level representations s_y = {s_y1, ..., s_yN}, and only afterward are M blocks sampled from this output representation sequence to form the targets s_y(i) = {s_yj}_{j∈B_i} [I-JEPA, p.3-4, section: 3. Method].
- This is explicitly contrasted with masking the input: "In the case where masking is applied to the input, we forward-propagate through the target-encoder once for each target region" [I-JEPA, p.14-15, section: B. Broader Related Work].
- An ablation (Table 11) confirms the importance of this choice: masking the output gives 67.3 top-1 (1% ImageNet-1K linear probe, ViT-H/16, 300 epochs), versus only 56.1 top-1 when masking the input instead — "Masking the output of the target-encoder during pretraining results in more semantic prediction targets and improves linear probing performance" [I-JEPA, p.14-15, section: B. Broader Related Work].

**Retrieved:** I-JEPA p.13-14 (0.83); I-JEPA p.3-4 (0.83); I-JEPA p.14-15 (0.80); I-JEPA p.7-8 (0.80); I-JEPA p.8-9 (0.78); I-JEPA p.12 (0.78); I-JEPA p.4 (0.75); I-JEPA p.3 (0.74); I-JEPA p.5 (0.74); I-JEPA p.2 (0.74); I-JEPA p.1-2 (0.74); I-JEPA p.5-6 (0.73); I-JEPA p.6 (0.73); I-JEPA p.6-7 (0.72); I-JEPA p.16-17 (0.71); I-JEPA p.15-16 (0.71); I-JEPA p.4-5 (0.71); MAE p.6-7 (0.70); I-JEPA p.7 (0.70); MAE p.5-6 (0.70) | gold page hit: 1.00
*12.5 s*

## Q04 (text-only, factual, easy, answerable: yes)

**Question.** How are Daily Oracle's question-answer pairs generated and filtered, and how many True/False and multiple-choice questions are in the subset analysed in the paper?

**Reference answer.** The analysed subset has 16,783 True/False and 14,727 multiple-choice questions generated from daily news articles from January 2020 to December 2024. Each day six articles are selected (three random, three from hot topics) and an LLM generates two TF and two MC pairs per article with few-shot prompting. Construction has four steps: article summary (focused on new events so the publication date can be the resolution date), QA generation, misleading-choice generation for MC, and QA filtering. In filtering, an LLM scores seven principles from 0 to 2 points each and only questions with at least 13 points are kept.

**System answer.** ## Generation and Filtering Process

Daily Oracle's QA pairs are generated from news articles via a four-step LLM-based construction process [DailyOracle, p.4]:

**Data Source:** Articles come from the Common Crawl News Dataset supplemented with daily scraped news (via Newspaper3k), filtered to mainstream sources—CBS News, CNBC, CNN, Forbes, and NPR. For each day, six articles are selected: three randomly, and three from "hot topics" identified via DBSCAN clustering on TF-IDF representations of articles [DailyOracle, p.3-4].

**Four construction steps** [DailyOracle, p.4]:
1. **Article Summary** – an LLM summarizes each article, focusing on new events from the publishing date (filtering out opinion pieces about past events), so the publication date can serve as the question's resolution date.
2. **QA Generation** – two True/False (TF) and two Multiple Choice (MC) QA pairs are generated per article using few-shot prompting. For TF balance, the LLM is instructed to generate the first question with a "Yes" answer and the second with "No."
3. **Misleading Choices Generation** – for MC questions, the LLM is given the article, publishing date, and QA pair, and generates three misleading distractor choices.
4. **QA Filtering** – the LLM checks each QA pair against seven principles, each scored 0, 1, or 2 points (max 14): correctness of answers, non-answerability before the publication date, absence of information leakage, objectivity, inclusion of a clear temporal element, public interest, and non-obviousness of the answer. Only questions scoring **at least 13 points** total are retained [DailyOracle, p.4].

Model usage: GPT-3.5 or GPT-4o-mini is used for steps (1) and (4), while GPT-4 or GPT-4o is used for steps (2) and (3) "to ensure high data quality." Specifically, GPT-3.5/GPT-4 were used until September 2024, after which the pipeline switched to GPT-4o-mini/GPT-4o for cost-effectiveness and improved performance [DailyOracle, p.4].

The filtering quality was validated via human evaluation: four annotators reviewed 30 TF and 30 MC pairs against the same seven principles, yielding an average Fleiss' Kappa of 0.26 (inter-rater agreement) and 89.52% average accuracy between human consensus and LLM-assigned scores across the seven principles; for final QA acceptance (≥13 points), LLM and human consensus agreed 85.00% of the time [DailyOracle, p.5].

## Dataset Size

The subset used for the paper's analysis consists of **16,783 TF questions and 14,727 MC questions**, covering news articles from January 1, 2020, to December 31, 2024, averaging 17.2 questions per day [DailyOracle, p.4]. (Note: one appendix passage reports a related raw TF count of 16,089 for a different analysis in Appendix C [DailyOracle, p.17-19], but the main dataset figures stated for the analyzed subset are 16,783 TF and 14,727 MC questions.)

**Retrieved:** DailyOracle p.4 (0.77); DailyOracle p.3 (0.77); DailyOracle p.4-5 (0.77); DailyOracle p.17-19 (0.74); DailyOracle p.34-35 (0.74); DailyOracle p.13-14 (0.71); DailyOracle p.2-3 (0.70); DailyOracle p.3-4 (0.69); DailyOracle p.1-2 (0.69); DailyOracle p.31-33 (0.69); DailyOracle p.15-17 (0.68); DailyOracle p.1 (0.68); SWE-bench p.26-27 (0.67); DailyOracle p.5 (0.67); DailyOracle p.14-15 (0.66); SWE-bench p.26-27 (0.66); DailyOracle p.12-13 (0.66); DailyOracle p.18-22 (0.65); EmbeddingLimits p.7-8 (0.65); DailyOracle p.33-35 (0.65) | gold page hit: 1.00
*13.8 s*

## Q06 (text-only, conceptual, medium, answerable: yes)

**Question.** What three desiderata do the Transformer authors use to motivate self-attention over recurrent and convolutional layers, how does a self-attention layer compare on each, and when is it cheaper per layer than a recurrent layer?

**Reference answer.** The desiderata are (1) total computational complexity per layer, (2) the amount of computation that can be parallelised (minimum number of sequential operations) and (3) the path length between long-range dependencies. Per Table 1, self-attention has O(n^2*d) complexity per layer, O(1) sequential operations and O(1) maximum path length; recurrent layers have O(n*d^2), O(n) and O(n); convolutional layers have O(k*n*d^2), O(1) and O(log_k n). Self-attention is faster than a recurrent layer when the sequence length n is smaller than the representation dimensionality d, which is typical for sentence representations in machine translation. For very long sequences the authors suggest restricting attention to a neighbourhood of size r (path length O(n/r)) but leave this to future work.

**System answer.** ## Three Desiderata

The Transformer authors motivate self-attention by comparing self-attention, recurrent, and convolutional layers along three dimensions [Transformer, p.7]:

1. **Total computational complexity per layer**
2. **The amount of computation that can be parallelized**, measured by the minimum number of sequential operations required
3. **The path length between long-range dependencies** in the network — specifically, "the maximum path length between any two input and output positions" [Transformer, p.7]

They note the third point is important because "the length of the paths forward and backward signals have to traverse in the network" affects the ability to learn long-range dependencies — shorter paths make this easier [Transformer, p.7].

## Comparison on Each Desideratum

**Path length / connectivity:**
"A self-attention layer connects all positions with a constant number of sequentially executed operations, whereas a recurrent layer requires O(n) sequential operations" [Transformer, p.7]. A single convolutional layer with kernel width k < n does not connect all pairs of positions; doing so requires a stack of O(n/k) convolutional layers (contiguous kernels) or O(log_k(n)) layers (dilated convolutions) to achieve the same connectivity, which "increas[es] the length of the longest paths between any two positions in the network" [Transformer, p.7-8].

**Parallelization (sequential operations):**
Self-attention requires a constant number of sequential operations (effectively O(1)), while a recurrent layer requires O(n) sequential steps [Transformer, p.7], making self-attention far more parallelizable.

**Computational complexity per layer:**
- Self-attention layer complexity is compared directly against recurrent layer complexity (see below).
- "Convolutional layers are generally more expensive than recurrent layers, by a factor of k" [Transformer, p.7].
- "Separable convolutions... decrease the complexity considerably, to O(k·n·d + n·d²). Even with k = n, however, the complexity of a separable convolution is equal to the combination of a self-attention layer and a point-wise feed-forward layer, the approach we take in our model" [Transformer, p.7-8].

## When Self-Attention Is Cheaper Per Layer Than a Recurrent Layer

The passages state: "In terms of computational complexity, self-attention layers are faster than recurrent layers when the sequence length n is smaller than the representation dimensionality d, which is most often the case with sentence representations used by state-of-the-art models in machine translations, such as word-piece and byte-pair representations" [Transformer, p.6-7].

So the condition is: **n < d** (sequence length less than representation dimensionality).

## Additional Note

For very long sequences where this condition may not hold favorably, the authors mention a potential fix: "self-attention could be restricted to considering only a neighborhood of size r in the input sequence centered around the respective output position. This would increase the maximum path length to O(n/r)" — though they state this is a direction for future work, not something implemented in the paper [Transformer, p.7].

The evidence does not provide the explicit Big-O complexity formulas for self-attention or recurrent layers themselves (e.g., as they would appear in "Table 1" referenced in the text) — only the comparative statements above are given in the passages.

**Retrieved:** Transformer p.7-8 (0.76); Transformer p.2-3 (0.75); Transformer p.10 (0.74); ViT p.2 (0.73); ViT p.1 (0.73); Transformer p.4-5 (0.73); Transformer p.6-7 (0.72); ViT p.8-9 (0.71); Transformer p.1-2 (0.71); Transformer p.3-5 (0.70); Transformer p.1-2 (0.70); ViT p.9-10 (0.69); ViT p.9-10 (0.69); ViT p.7-8 (0.69); ViT p.20-22 (0.69); I-JEPA p.10-11 (0.69); ViT p.12-13 (0.68); MAE p.9 (0.68); ViT p.16-17 (0.68); ViT p.1-2 (0.68) | gold page hit: 1.00
*13.7 s*

## Q07 (text-only, conceptual, hard, answerable: yes)

**Question.** BYOL trains without negative pairs. What mechanisms does the paper credit with preventing representation collapse, and what do its ablations show about them?

**Reference answer.** BYOL trains an online network (encoder, projector, predictor) to predict the projection of a second augmented view produced by a target network whose weights are an exponential moving average of the online weights; the loss gradient is not propagated into the target (stop-gradient) and the predictor exists only on the online branch. The authors hypothesise that the combination of the predictor and the slow-moving-average target avoids collapse, but they state the dynamics still admit undesirable equilibria that they did not observe in experiments. In the ablation (Table 5b), the only variant that performs well without negatives is BYOL with both a target network and a predictor; the representation collapses when either is removed. They also found that the target network can be removed without collapse if the predictor is kept near-optimal (e.g., higher predictor learning rate), suggesting that keeping the predictor near-optimal may be one role of the target network.

**System answer.** ## Mechanisms credited with preventing collapse

BYOL does not use an explicit anti-collapse term like negative pairs [BYOL, p.4]. The paper credits two architectural components working together:

1. **The predictor** (qθ) on top of the online network, combined with
2. **The target network** — a slow-moving exponential moving average (EMA) of the online weights, ξ ← τξ + (1−τ)θ [BYOL, p.4-5]

The paper's theoretical argument: assuming the predictor is optimal (q* = E[z'ξ | zθ]), BYOL's update on θ follows the gradient of the expected conditional variance, ∇θE[Σᵢ Var(z'ξ,i | zθ)] [BYOL, p.4-5, Eq. 5]. Since for any constant c, Var(z'ξ|zθ) ≤ Var(z'ξ|c), "BYOL avoids constant features in zθ," making "collapsed constant equilibria... unstable" [BYOL, p.5]. The key hypothesis is that "the main role of BYOL's moving-averaged target network is to ensure the near-optimality of the predictor over training" [BYOL, p.5] — sudden changes to the target (e.g., hard-copying online weights) could break the optimal-predictor assumption, so the loss would no longer approximate the conditional variance [BYOL, p.5].

## What the ablations show

**Removing either component causes collapse.** Table 5b shows "the representation does collapse when either is removed" — i.e., without a predictor or without a target network [BYOL, p.9-10]. Specifically:
- Removing the predictor (making BYOL an unsupervised Mean-Teacher variant) causes collapse (Row 7 of Table 5), suggesting "the additional predictor is critical to prevent collapse in an unsupervised scenario" [BYOL, p.9-10].

**Target decay rate matters (Table 5a):**
- τ=1 (target never updated/constant): stable but poor final representation (18.8% top-1 for a random network target) [BYOL, p.8-9].
- τ=0 (target instantaneously = online, i.e., stop-gradient): "destabilizes training, yielding very poor performance" (0.3% top-1) [BYOL, p.8-9].
- τ between 0.9–0.999: all yield >68.4% top-1 at 300 epochs, with τ=0.99 giving the best result (72.5%) [BYOL, p.8-9].

**The target network can be removed if the predictor is kept near-optimal instead**, supporting the "near-optimal predictor" hypothesis directly:
- Using τ=0 (no EMA) but an **optimal linear predictor** (closed-form regression per batch): 52.5% top-1, no collapse [BYOL, p.10-11].
- Using τ=0 but **increasing the predictor's learning rate**: 66.5% top-1, no collapse [BYOL, p.10-11].
- By contrast, increasing learning rates of **both** projector and predictor (still no target network) gives poor results (~25% top-1) [BYOL, p.10-11].
- A sweep (Appendix I.1) shows performance "sharply decreases with λ [predictor LR multiplier] to 0.01% top-1 accuracy (no better than random) for λ=0," and (Appendix I, Table 22) the representation "typically collapses or performs poorly when the predictor learning rate is lower or equal to that of the projector" [BYOL, p.30-31].

**Conclusion drawn from these ablations:** "This seems to indicate that keeping the predictor near-optimal at all times is important to preventing collapse, which may be one of the roles of BYOL's target network" [BYOL, p.9-10, p.10-11].

**Additional supporting ablation (Table 5b, "ablation to contrastive methods"):** Among variants interpolating between SimCLR and BYOL, "the only variant that performs well without negative examples (i.e., with β=0) is BYOL, using both a bootstrap target network and a predictor" [BYOL, p.9]. Simply adding a target network to SimCLR (which still uses negative pairs) also improves performance by +1.6 points, which the authors attribute to a "mere stabilization effect" of the target network rather than collapse-prevention per se, since SimCLR already avoids collapse via negative pairs [BYOL, p.9-10].

The evidence does not provide a formal proof that these equilibria are unstable — the paper explicitly says this is a **hypothesis** ("we hypothesize that the undesirable equilibria are unstable" [BYOL, p.4-5]) supported only by the empirical ablations above, not by proof of global convergence.

**Retrieved:** BYOL p.4-5 (0.74); BYOL p.10-11 (0.73); BYOL p.2 (0.73); BYOL p.9-10 (0.73); BYOL p.2-3 (0.72); BYOL p.1-2 (0.70); BYOL p.5 (0.70); BYOL p.30-31 (0.69); BYOL p.8-9 (0.69); BYOL p.9 (0.68); FIRE-Bench p.14-16 (0.67); BYOL p.3 (0.67); BYOL p.7-8 (0.67); BYOL p.29-30 (0.66); BYOL p.1 (0.66); I-JEPA p.12-13 (0.65); I-JEPA p.2-3 (0.65); BYOL p.27-28 (0.65); BYOL p.24-25 (0.65); BYOL p.25-26 (0.65) | gold page hit: 1.00
*18.7 s*

## Q08 (text-only, conceptual, medium, answerable: yes)

**Question.** What evidence does the Batch Normalization paper give that batch normalization reduces internal covariate shift, how large is the training speed-up it reports on ImageNet (and what else was changed besides adding BN), and what does the paper itself say it has not established?

**Reference answer.** The paper defines internal covariate shift as the change in the distribution of network activations due to the change in network parameters during training. Its direct evidence is a small MNIST experiment (three sigmoid hidden layers): the input distribution to a typical sigmoid unit is much more stable with BN and the BN network has higher test accuracy (Fig. 1). On ImageNet the evidence is indirect, through the speed and accuracy of BN-Inception variants: BN-Baseline matches Inception's 72.2% in 13.3M steps versus 31.0M, BN-x5 needs 2.1M steps (stated as 14 times fewer), BN-x30 reaches 74.8%, and BN-x5-Sigmoid reaches 69.8% while Inception with sigmoid never beats 1/1000 accuracy. The BN-x5/x30 speed-ups combine BN with other changes (a 5x or 30x larger initial learning rate, Dropout removed, L2 weight cut 5x, learning rate decayed 6x faster, Local Response Normalization removed, more thorough shuffling, fewer photometric distortions), so they are not an isolated measure of BN. The paper frames the mechanism as an expectation and conjecture: it 'expects' fixed input distributions to speed training, 'conjectures' that BN may bring layer Jacobian singular values close to 1, and says the precise effect of BN on gradient propagation remains an area of further study.

**System answer.** ## Evidence that BN reduces internal covariate shift

The paper's main empirical evidence comes from an MNIST experiment with a simple 3-hidden-layer sigmoid network (100 units each), trained with and without BN [BatchNorm, p.6]. The authors tracked the distribution of inputs to a typical sigmoid unit in the last hidden layer over the course of training:

- "The distributions in the original network change significantly over time, both in their mean and the variance, which complicates the training of the subsequent layers. In contrast, the distributions in the batch-normalized network are much more stable as training progresses, which aids the training." [BatchNorm, p.5-6; p.6]

This is shown visually as the {15, 50, 85}th percentiles of the activation distribution over training steps (Figure 1b,c), with the caption stating "Batch Normalization makes the distribution more stable and reduces the internal covariate shift" [BatchNorm, p.5-6]. Alongside this, the batch-normalized MNIST network achieved higher test accuracy than the baseline (Figure 1a) [BatchNorm, p.5-6].

Additional supporting (but more theoretical/indirect) arguments:
- A mathematical argument that BN makes backpropagation invariant to parameter scale: for scalar *a*, BN(Wu) = BN((aW)u), and the Jacobian is unaffected by the scale of W, which "stabilizes the parameter growth" [BatchNorm, p.5, section 3.3].
- A conjecture, under simplifying Gaussian/uncorrelated assumptions, that BN pushes layer Jacobians toward singular values of 1 (JJᵗ = I), which is "known to be beneficial for training" — though the paper flags this as a conjecture, not an established result (see below) [BatchNorm, p.5, section 3.3 / p.5-6].

## Reported training speed-up on ImageNet

Using the Inception network on ImageNet, the paper reports several comparisons of "steps to reach 72.2% accuracy" (the max accuracy Inception reached after 31·10⁶ steps) [BatchNorm, p.6-7]:

| Model | Steps to 72.2% | Max accuracy |
|---|---|---|
| Inception | 31.0·10⁶ | 72.2% |
| BN-Baseline | 13.3·10⁶ | 72.7% |
| BN-x5 | 2.1·10⁶ | 73.0% |
| BN-x30 | 2.7·10⁶ | 74.8% |

[BatchNorm, p.6-7]

- Just adding BN (BN-Baseline) matches Inception's accuracy in less than half the steps: 31.0/13.3 ≈ **2.3× fewer steps** [BatchNorm, p.7].
- With the additional modifications (BN-x5): "BN-x5 needs 14 times fewer steps than Inception to reach the 72.2% accuracy" (31.0·10⁶ / 2.1·10⁶ ≈ 14.8, consistent with the paper's stated "14 times") [BatchNorm, p.7]. This matches the abstract's headline claim: "Batch Normalization achieves the same accuracy with 14 times fewer training steps, and beats the original model by a significant margin" [BatchNorm, p.1].
- BN-x30 reaches a higher final accuracy (74.8%) after 6·10⁶ steps, i.e., "5 times fewer steps than required by Inception to reach 72.2%" [BatchNorm, p.7].

**What else was changed besides adding BN** (to get the 14× speedup, i.e., BN-x5/BN-x30 relative to BN-Baseline) [BatchNorm, p.6, section 4.2.1]:
- Increased the learning rate (5× for BN-x5, 30× for BN-x30).
- Removed Dropout.
- Reduced L2 weight regularization (weight reduced by a factor of 5).
- Accelerated the learning rate decay (lowered 6× faster than Inception).
- Removed Local Response Normalization.
- Shuffled training examples more thoroughly (within-shard shuffling, preventing the same examples always co-occurring in a mini-batch).
- Reduced photometric distortions (since the network trains faster and sees each example fewer times).

## What the paper says it has not established

The paper is explicit about the limits of its own claims:

1. On the gradient-propagation/Jacobian argument: "In reality, the transformation is not linear, and the normalized values are not guaranteed to be Gaussian nor independent, but we nevertheless expect Batch Normalization to help make gradient propagation better behaved. **The precise effect of Batch Normalization on gradient propagation remains an area of further study.**" [BatchNorm, p.5-6, section 3.3 / p.8].
2. In the conclusion, the authors state they have "not explored the full range of possibilities that Batch Normalization potentially enables," specifically naming unexplored future work: applying BN to Recurrent Neural Networks, and testing "whether Batch Normalization can help with domain adaptation, in its traditional sense" [BatchNorm, p.8-9].
3. They also state: "we believe that further theoretical analysis of the algorithm would allow still more improvements and applications" — implying the theoretical understanding is incomplete [BatchNorm, p.8-9].

So, while the paper presents the MNIST activation-distribution experiment and accuracy results as evidence that BN reduces internal covariate shift and speeds up training, it explicitly flags the Jacobian/gradient-propagation theory as unconfirmed and acknowledges unexplored domains (RNNs, domain adaptation) and the need for further theoretical analysis.

**Retrieved:** BatchNorm p.1 (0.86); BatchNorm p.8 (0.85); BatchNorm p.2 (0.84); BatchNorm p.5-6 (0.84); BatchNorm p.6 (0.82); BatchNorm p.6-7 (0.81); BatchNorm p.7 (0.80); BatchNorm p.5 (0.80); BatchNorm p.4 (0.79); BatchNorm p.7-8 (0.79); BatchNorm p.3-4 (0.78); BatchNorm p.4-5 (0.77); BYOL p.29-30 (0.77); ResNet p.10 (0.76); BatchNorm p.8-9 (0.76); ViT p.13-14 (0.75); BatchNorm p.2-3 (0.75); MAE p.11-12 (0.75); BYOL p.7-8 (0.74); BatchNorm p.1-2 (0.74) | gold page hit: 1.00
*21.2 s*

## Q09 (text-only, conceptual, hard, answerable: yes)

**Question.** According to the Temporal Straightening paper, why should reducing the curvature of latent trajectories make gradient-based planning easier, and do the paper's experiments generally show planning improving when the curvature regularizer is used?

**Reference answer.** Explanation (the main part). Planning minimises a Euclidean goal cost in latent space, and when latent trajectories are highly curved, straight-line distance misrepresents the geodesic distance along feasible transitions. A curvature regulariser (it penalises the angle between consecutive latent velocity vectors, i.e. maximises their cosine similarity, while a JEPA-style predictor is trained with stop-gradient on the target) straightens trajectories, which makes Euclidean latent distance a better proxy for geodesic distance and improves the conditioning of the planning objective. The theory covers linear latent dynamics: epsilon-straight transitions control the condition number of the planning Hessian, so gradient descent converges linearly at a rate set by the condition number; guarantees for nonlinear predictors are left to future work. As an illustration, the loss landscape is closer to convex after straightening (Figure 4). Experiments (general trend only). Yes: the paper reports open-loop planning success improving by 20-60% and MPC by 20-30% with a simple gradient-based planner, and says it observes a significant improvement across all models and environments. The improvement is not uniform in Table 1 (for example a from-scratch ResNet 1x384 on PointMaze-UMaze falls from 82.00 to 52.00 open-loop), so 'generally' is the right strength, in simulated goal-reaching tasks.

**System answer.** ## Why reducing curvature should ease gradient-based planning

The paper gives both an intuitive and a formal theoretical argument:

**Intuitive argument:** Planning is posed as optimizing an action sequence to minimize a cost (typically Euclidean/MSE) between the predicted terminal latent state and a goal latent [TemporalStraightening, p.1]. This Euclidean cost is only a good proxy for the true (geodesic) distance along feasible trajectories if the latent trajectory is not too curved. "When latent trajectories are highly curved, straight-line distances in embedding space misrepresent the geodesic distance along feasible transitions," which makes the planning objective "highly non-convex" and causes gradient-based optimizers to struggle [TemporalStraightening, p.1-2]. Straightening the trajectories makes Euclidean distance a better proxy for geodesic distance, which "improves the conditioning of the planning objective" [TemporalStraightening, p.1].

**Formal argument:** Under an assumption of linear latent dynamics zt+1 = Azt + Bat, the paper defines an ε-straight transition as one where ‖A − I‖₂ ≤ ε [TemporalStraightening, p.4-5], and shows (Remark 4.3) that the cosine-similarity curvature regularizer used in training is a practical proxy for keeping (A − I) small along visited velocity directions [TemporalStraightening, p.4-5]. Theorem 4.4 then shows the planning Hessian H = 2J_Φᵀ J_Φ has effective condition number

κ_eff(H) = κ(W_K) ≤ κ(B)² · [Σ_{k=0}^{K-1} σ_max(A)^{2k}] / [Σ_{k=0}^{K-1} σ_min(A)^{2k}] ≤ κ(B)² κ(A)^{2(K-1)} [TemporalStraightening, p.4-5]

where κ(A) = σ_max(A)/σ_min(A). As ε → 0 (i.e., A → I), κ(A) → 1, so this bound shrinks — meaning the planning Hessian becomes better conditioned, which is exactly the property that makes gradient-based optimization more reliable and the loss landscape "closer to being convex" [TemporalStraightening, p.4]. This is illustrated empirically with an action-space loss-landscape heatmap comparing DINOv2 vs. straightened features (Figure 4), where the straightened landscape looks more convex [TemporalStraightening, p.4].

## Do the experiments generally show planning improving with the curvature regularizer?

Yes, across essentially all reported settings, adding the curvature regularizer (Lcurv ✓) improves planning success rates over the same architecture without it. From Table 1 (open-loop / MPC success rates, 50 test samples) [TemporalStraightening, p.7-8]:

- **DINOv2 (patch) + proj, 1×384:** Open-loop 28.67% → 42.00%; MPC 76.00% → 56.67% (mixed on MPC here, but open-loop up)
- **ResNet (from scratch), 1×384:** Open-loop 4.67% → 84.00%; MPC 10.00% → 100.00%
- **DINOv2 (patch)+proj, 14×14×8:** Open-loop 80.00% → 90.67% (Wall); and for UMaze 44.00% → 94.00% (open-loop) [TemporalStraightening, p.8-9]
- **ResNet from scratch, UMaze:** 14.67% → 64.67% (open-loop) [TemporalStraightening, p.8-9]

The paper explicitly states: "we observe a significant improvement across all models and environments" when the straightening regularizer is used [TemporalStraightening, p.7], and quantifies the overall gains as "open-loop planning success improves by 20–60% and MPC by 20–30% with a simple gradient-based planner" [TemporalStraightening, p.2].

Supporting evidence that lower curvature correlates with higher success: Figure 5 shows that "[g]iven the same type of encoder, reduced curvature generally leads to higher success rates" [TemporalStraightening, p.6]. The paper also reports a few partial/odd cases, e.g. "abnormally low success rates for Wall, PointMaze-UMaze and PointMaze-Medium" for ResNet with spatial features in one ablation [TemporalStraightening, p.7-8], but across the main table and the comparison to smoothness/temporal-contrastive alternatives (Figure 12), straightening "yields the gains" that other regularizers do not match [TemporalStraightening, p.15-16].

**Summary:** The passages establish that curvature reduction is theoretically motivated by improved Hessian/Gramian conditioning for the planning objective (Theorem 4.4) and that Euclidean distance becomes a better geodesic proxy, and the empirical results (Table 1, Figure 5, Figure 12) consistently show success-rate gains with the curvature regularizer across the tested environments and encoder architectures, with only minor exceptions noted by the authors themselves.

**Retrieved:** TemporalStraightening p.1 (0.87); TemporalStraightening p.9-10 (0.84); TemporalStraightening p.15-16 (0.82); TemporalStraightening p.1-2 (0.82); TemporalStraightening p.2 (0.81); TemporalStraightening p.19-20 (0.79); TemporalStraightening p.2-3 (0.78); TemporalStraightening p.4 (0.78); TemporalStraightening p.3-4 (0.77); TemporalStraightening p.7-8 (0.76); TemporalStraightening p.22-26 (0.76); TemporalStraightening p.6-7 (0.75); TemporalStraightening p.4-5 (0.74); TemporalStraightening p.7-8 (0.74); TemporalStraightening p.16-17 (0.74); TemporalStraightening p.6 (0.72); TemporalStraightening p.8-9 (0.72); TemporalStraightening p.14-15 (0.72); TemporalStraightening p.24-29 (0.72); TemporalStraightening p.20-22 (0.71) | gold page hit: 1.00
*20.3 s*

## Q11 (text-only, cross-paper, medium, answerable: yes)

**Question.** ViT says it follows the original Transformer 'as closely as possible'. Which parts of the Transformer encoder does ViT keep, and how does its encoder differ from the one in 'Attention Is All You Need' (input handling, position information, normalisation placement, feed-forward activation)?

**Reference answer.** ViT keeps the Transformer encoder structure of alternating multi-head self-attention and position-wise MLP/feed-forward blocks with residual connections and layer normalisation, and uses the encoder only. Differences: (1) input - ViT splits an image into patches, linearly projects them and prepends a learnable [class] token, whereas the Transformer embeds discrete input tokens; (2) position information - ViT uses standard learnable 1D position embeddings, the Transformer uses fixed sinusoidal encodings (though it found learned embeddings nearly identical); (3) normalisation - the Transformer computes LayerNorm(x + Sublayer(x)) after the residual addition, while ViT applies layer norm before every block and residual connections after every block; (4) the feed-forward layer uses ReLU in the Transformer and GELU in ViT. The Transformer paper additionally has a decoder with encoder-decoder attention.

**System answer.** ## What ViT keeps from the original Transformer encoder

ViT states: "In model design we follow the original Transformer (Vaswani et al., 2017) as closely as possible. An advantage of this intentionally simple setup is that scalable NLP Transformer architectures – and their efficient implementations – can be used almost out of the box" [ViT, p.2-3].

Concretely, ViT's Transformer encoder block retains:
- **Multi-head self-attention** sub-layer followed by an **MLP** sub-layer, with **residual connections** around each: "Transformer Encoder ... Multi-Head Attention / Norm / MLP / Norm / + / L x / +" [ViT, p.2-3, Figure 1].
- The overall stacked-layer structure (L identical layers), analogous to the N=6 identical encoder layers with "two sub-layers... residual connection... around each" in the original Transformer [Transformer, p.2-3].

## How ViT's encoder differs

**1. Input handling (tokens vs. patches):**
- Original Transformer: input is "a 1D sequence of token embeddings" (word tokens) [ViT, p.2-3].
- ViT: reshapes an image into a sequence of flattened 2D patches xp ∈ R^(N×(P²·C)), linearly projects them to D dimensions, and "Image patches are treated the same way as tokens (words) in an NLP application" [ViT, p.1-2; p.2-3]. It also prepends a learnable "[class]" embedding, similar to BERT's class token, rather than following the Transformer's original encoder-decoder translation setup [ViT, p.2-3].

**2. Position information:**
- Original Transformer: uses fixed, parameter-free (sinusoidal) positional encodings added to input embeddings (implied by its general positional-representation approach; not detailed in the passages beyond the acknowledgement of Noam's "parameter-free position representation" [Transformer, p.1-2]).
- ViT: uses **learned 1D position embeddings** added to patch embeddings. ViT explicitly tested alternatives (no positional embedding, per-layer added embeddings, shared per-layer embeddings) and found "little to no difference between different ways of encoding positional information," attributing this to operating on patch-level (e.g., 14×14) rather than pixel-level inputs [ViT, p.18-19, section D.4]. The position embeddings are shown to learn to encode 2D image topology (row/column similarity structure) [ViT, p.8-9, section 4.5].

**3. Normalization placement:**
- Original Transformer: "the output of each sub-layer is LayerNorm(x + Sublayer(x))" — i.e., **post-norm** (LayerNorm applied *after* the residual addition) [Transformer, p.2-3].
- ViT: Figure 1's encoder diagram shows "Norm" *before* "Multi-Head Attention" and before "MLP," with the residual addition ("+") occurring after — i.e., ViT uses **pre-norm** (LayerNorm applied *before* each sub-layer, with the residual skip connection added afterward) [ViT, p.2-3, Figure 1].

**4. Feed-forward activation:**
- Original Transformer: "FFN(x) = max(0, xW1 + b1)W2 + b2" — i.e., a two-layer feed-forward network with a **ReLU** activation [Transformer, p.4-5, section 3.2.3].
- The provided ViT passages describe the MLP sub-layer in the encoder (Figure 1) but **do not specify its activation function** (e.g., GELU) within the given excerpts — this detail is not established by the passages provided, so I cannot confirm the specific activation ViT uses from this evidence alone.

## Summary table

| Aspect | Transformer (Vaswani et al.) | ViT |
|---|---|---|
| Input | 1D token embeddings [Transformer, p.2-3] | Flattened 2D image patches, linearly projected + [class] token [ViT, p.1-2, p.2-3] |
| Position info | Positional representation added to embeddings (encoder/decoder, general) [Transformer, p.1-2] | Learned position embeddings added to patch embeddings; ablations show encoding scheme matters little at patch resolution [ViT, p.18-19] |
| Norm placement | Post-norm: LayerNorm(x + Sublayer(x)) [Transformer, p.2-3] | Pre-norm: Norm → sub-layer → residual add (per Figure 1) [ViT, p.2-3] |
| FF activation | ReLU: max(0, xW1+b1)W2+b2 [Transformer, p.4-5] | Not specified in given passages |

**Note on evidence gaps:** The passages do not give an explicit statement of the original Transformer's positional-encoding formula (only a passing reference to it being "parameter-free") nor do they state ViT's MLP activation function, so these two specific comparison points cannot be fully confirmed from the given evidence.

**Retrieved:** ViT p.9-10 (0.76); ViT p.18-19 (0.75); ViT p.8-9 (0.73); Transformer p.10 (0.73); ViT p.19-20 (0.72); Transformer p.1-2 (0.72); Transformer p.2-3 (0.71); ViT p.1 (0.71); ViT p.20-22 (0.71); I-JEPA p.12 (0.70); ViT p.2 (0.70); MAE p.11 (0.70); I-JEPA p.15-16 (0.70); ViT p.7-8 (0.70); I-JEPA p.7 (0.69); Transformer p.4-5 (0.69); ViT p.1-2 (0.69); ViT p.5-6 (0.68); ViT p.2-3 (0.68); ViT p.4 (0.68) | gold page hit: 0.83
*19.8 s*

## Q12 (text-only, cross-paper, hard, answerable: yes)

**Question.** MAE and I-JEPA both mask parts of an image and use a ViT encoder on the visible part. What does each method predict and with what loss, and what evidence does the I-JEPA paper give that predicting in representation space matters?

**Reference answer.** MAE reconstructs the pixel values of the masked patches with a lightweight decoder (mean squared error computed only on masked patches); the encoder sees only visible patches and normalised pixels work slightly better (Table 1d, ViT-L/16: 85.4 vs 84.9 fine-tuning, 73.9 vs 73.5 linear probing). I-JEPA is non-generative: a predictor (narrow ViT) predicts the representations of target blocks from a context block, the targets come from a target encoder that is an exponential moving average of the context encoder, and the loss is average L2 distance in representation space. In I-JEPA's own ablation (Table 7, ViT-L/16, linear probe on 1% of ImageNet labels), using target-encoder outputs gave 66.9 top-1 versus 40.7 when the loss was in pixel space, and the authors say they 'conjecture' representation-space loss is a crucial component. I-JEPA also reports about 7% slower iterations than MAE but roughly 5x fewer iterations to converge. Caveat: the pixel-space variant is I-JEPA's own ablation (different epochs: 500 vs 800), not the MAE paper's setup, and MAE does not test representation-space targets.

**System answer.** ## What each method predicts, and the loss used

**MAE**: MAE is a "generative" / reconstruction architecture. Given an input image split into patches, a subset is randomly masked (removed), and the ViT encoder only processes the visible patches. A separate lightweight decoder takes the encoded visible patches plus mask tokens and reconstructs the **original pixel values** of the masked patches [MAE, p.3-4]. The loss is **mean squared error (MSE) computed in pixel space**, specifically "on the normalized pixel values" of masked patches, and the loss is computed only on masked patches [MAE, p.4] ("computing the loss on all pixels leads to a slight decrease in accuracy (e.g., ∼0.5%)" — implying the default is masked-patches-only pixel MSE). MAE also tests a token-prediction variant (predicting dVAE token indices with cross-entropy, as in BEiT) but this does not outperform the pixel-based version and even reduces linear-probing accuracy [MAE, p.6].

**I-JEPA**: I-JEPA is a Joint-Embedding Predictive Architecture. The context-encoder processes only a visible context block; a separate **predictor network** then takes the context encoder's output (plus positional mask tokens for the target locations) and predicts the **representations** of several target blocks, where these target representations are the outputs of a target-encoder (not raw pixels) [I-JEPA, p.3-4]. The target blocks are formed by masking the *output* of the target-encoder, not the input [I-JEPA, p.3-4]. The loss is an **L2 (squared) distance in representation space** between the predicted target representations and the true target-encoder representations, as shown in the architecture diagram: "D(ŝy, sy)" applied to embeddings, with "L2" labeled at the loss node in Figure 3 [I-JEPA, p.3].

So: MAE → pixel-space reconstruction loss (MSE on pixels of masked patches); I-JEPA → representation-space prediction loss (L2 distance between predicted and target embeddings).

## Evidence I-JEPA gives that predicting in representation space matters

I-JEPA includes a direct ablation (Table 7) comparing a variant where the **loss is computed in pixel space** instead of representation space, using the same encoder/predictor setup, evaluated on low-shot (1%) ImageNet-1K linear probing:

> "Table 7 compares low-shot performance on 1% ImageNet-1K using a linear probe when the loss is computed in pixel-space versus representation space... it is clear that predicting in pixel-space leads to a significant degradation in the linear probing performance." [I-JEPA, p.7-8]

The numbers [I-JEPA, p.8-9, Table 7]:

| Targets | Arch. | Epochs | Top-1 |
|---|---|---|---|
| Target-Encoder Output (representation space) | ViT-L/16 | 500 | 66.9 |
| Pixels | ViT-L/16 | 800 | 40.7 |

That is a drop of 66.9 − 40.7 = **26.2 percentage points** in top-1 accuracy when switching from representation-space to pixel-space prediction — despite the pixel-space variant being trained for *more* epochs (800 vs. 500). The paper concludes: "The semantic level of the I-JEPA representations degrades significantly when the loss is applied in pixel space, rather than representation space, highlighting the importance of the target-encoder during pretraining." [I-JEPA, p.8-9]

The paper's broader rationale given alongside this evidence is that predicting in representation space lets the target-encoder "produce abstract prediction targets, for which irrelevant pixel-level details are eliminated" [I-JEPA, p.7-8], whereas pixel targets retain low-level detail that is not useful for semantic downstream tasks like linear-probe classification.

**Note on scope of evidence**: The passages provided establish this specific internal ablation (Table 7) as the paper's evidence for the representation-space claim. They do not provide a controlled head-to-head ablation isolating representation-space vs. pixel-space loss *within MAE itself*—the comparisons between I-JEPA and MAE as separate methods [I-JEPA, p.5-6, Tables 1-3] show I-JEPA outperforming MAE on linear probing, but this conflates the representation-vs-pixel difference with other architectural differences between the two methods, so it is weaker evidence than the controlled Table 7 ablation.

**Retrieved:** I-JEPA p.6 (0.79); I-JEPA p.15-16 (0.78); I-JEPA p.5 (0.77); I-JEPA p.7-8 (0.76); I-JEPA p.13-14 (0.76); I-JEPA p.2 (0.75); I-JEPA p.1-2 (0.74); I-JEPA p.3 (0.74); I-JEPA p.7 (0.73); I-JEPA p.12-13 (0.73); I-JEPA p.6-7 (0.73); I-JEPA p.8-9 (0.73); I-JEPA p.5-6 (0.72); I-JEPA p.12 (0.72); MAE p.6 (0.72); MAE p.4 (0.72); I-JEPA p.3-4 (0.71); I-JEPA p.14-15 (0.71); MAE p.3-4 (0.71); MAE p.2-3 (0.71) | gold page hit: 0.78
*19.0 s*

## Q13 (text-only, cross-paper, hard, answerable: yes)

**Question.** Distillation and BYOL both train one network to match another network's outputs. According to the two papers, what supplies the targets in each case and how does that target model come about, are labels used, and what does BYOL say about the 'mean teacher' method that it treats as closest to its slow-moving-average target?

**Reference answer.** Distillation: the targets are class probabilities from an already-trained 'cumbersome' model (an ensemble, or a single very large model trained with a strong regularizer such as dropout), softened by raising the softmax temperature. The small model is trained at the same high temperature on a transfer set and uses temperature 1 afterwards; when labels are known the objective is a weighted average of cross-entropy with the soft targets and with the correct labels, with a considerably lower weight on the label term. BYOL: the targets are the projections a target network produces for a second augmented view; the target's weights are an exponential moving average of the online network's weights (a slow-moving average of the learner itself, not a separately trained larger model), the loss gradient is not propagated into the target (stop-gradient), and an extra predictor sits only on the online branch. BYOL is a self-supervised method that works without negative pairs. BYOL describes mean teacher (MT) as also using a slow-moving-average 'teacher' to produce targets for an online 'student', with an l2 consistency loss between their softmax predictions added to a classification loss; it reports that a similar approach collapses when the classification loss is removed, whereas BYOL's added predictor prevents collapse.

**System answer.** # What supplies the targets in each case?

**Distillation:** The targets are the "soft targets" — class probability distributions produced by a trained "cumbersome model" (e.g., a single large net or an ensemble), computed via a softmax with a raised temperature: "qi = exp(zi/T) / Σj exp(zj/T)... Using a higher value for T produces a softer probability distribution over classes" [Distillation, p.3, section 2]. The cumbersome model is typically an already-fully-trained large network or an ensemble of separately trained networks: "We trained 10 separate models to predict P(ht|st;θ)... and we find that this creates sufficient diversity in the trained models to allow the averaged predictions of the ensemble to significantly outperform the individual models" [Distillation, p.5, section 4.1]. So the target-producing model comes about through ordinary (labeled) supervised training, run to completion beforehand, and is static thereafter.

**BYOL:** The targets are the projected representations z′_ξ produced by a **target network** whose weights ξ are an **exponential moving average of the online network's weights θ**, updated continuously during training: "ξ ← τξ + (1 − τ)θ" [BYOL, p.4-5, section 3.1]. Unlike distillation's fixed, separately pre-trained cumbersome model, BYOL's target network is not trained with its own gradient or loss — it is only ever updated via the moving average, and it co-evolves with the online network throughout training: "the weights of the target network represent a delayed and more stable version of the weights of the online network" [BYOL, p.8-9, section 5].

# Are labels used?

- **Distillation:** Yes, labels are used in part of the pipeline. The cumbersome model(s) are trained with labels in the ordinary way, and the "correct labels" can also be used alongside the soft targets when training the distilled model: "this method can be significantly improved by also training the distilled model to produce the correct labels... using a weighted average of two different objective functions. The first objective function is the cross entropy with the soft targets... The second objective function is the cross entropy with the correct labels" [Distillation, p.3, section: Abstract/continuation; also p.16-17 Abstract section]. So distillation's targets themselves (soft probabilities) come from a labeled-trained model, and labels can additionally be mixed in directly during the transfer/distillation step.
- **BYOL:** No labels are used to produce the targets or train the network; it is a purely self-supervised method — the target is just the moving-average network's own projected output on an augmented view, with no classification loss involved [BYOL, p.4-5, section 3.1; p.9-10, section 5].

# What BYOL says about Mean Teacher (the method it treats as closest to its moving-average target)

BYOL explicitly compares itself to Mean Teacher (MT) as the closest analog using a slow-moving-average target:

- "Among these methods, mean teacher (MT) [20] also uses a slow-moving average network, called teacher, to produce targets for an online network, called student. An ℓ2 consistency loss between the softmax predictions of the teacher and the student is added to the classification loss." [BYOL, p.2-3, section 2]
- Crucially, MT is semi-supervised — it needs the classification loss (i.e., labels) to avoid collapse: "While [20] demonstrates the effectiveness of MT in the semi-supervised learning case, in Section 5 we show that a similar approach collapses when removing the classification loss. In contrast, BYOL introduces an additional predictor on top of the online network, which prevents collapse." [BYOL, p.2-3, section 2]
- This is confirmed experimentally: "Removing the predictor in BYOL results in an unsupervised version of MT with no classification loss that uses image augmentations instead of the original architectural noise (e.g., dropout). This variant of BYOL collapses (Row 7 of Table 5) which suggests that the additional predictor is critical to prevent collapse in an unsupervised scenario." [BYOL, p.9-10, section 5]

So BYOL's key claim is that Mean Teacher relies on labels (via its classification loss) to prevent representational collapse, whereas BYOL achieves the same stabilizing effect **without any labels**, using its predictor network as the mechanism that prevents collapse instead [BYOL, p.2-3, p.9-10].

**Retrieved:** BYOL p.9-10 (0.76); BYOL p.2-3 (0.75); BYOL p.30-31 (0.74); BYOL p.10-11 (0.73); BYOL p.4-5 (0.73); BYOL p.9 (0.73); Distillation p.5 (0.72); BYOL p.8-9 (0.72); BYOL p.27 (0.72); BYOL p.6-7 (0.72); BYOL p.2 (0.71); BYOL p.6 (0.71); Distillation p.2-3 (0.71); BYOL p.19-20 (0.71); BYOL p.24-25 (0.71); Distillation p.3 (0.71); BYOL p.27-28 (0.71); BYOL p.5 (0.71); BYOL p.6-7 (0.71); Distillation p.3-4 (0.71) | gold page hit: 0.67
*17.8 s*

## Q14 (text-only, cross-paper, medium, answerable: yes)

**Question.** Temporal Straightening's world model uses a ResNet encoder, a ViT predictor and stop-gradient on the target latent. What does the Straightening paper say about how it uses each, and what does each originating paper (ResNet, ViT, BYOL) say that the component is designed to do?

**Reference answer.** Temporal Straightening offers two encoder setups, one being a ResNet (He et al.) trained from scratch, and uses a ViT (Dosovitskiy et al.) as the dynamics predictor with a temporal causal attention mask for frame-level autoregressive prediction. For collapse prevention it applies stop-gradient to the target latent in the prediction loss, citing Grill et al. 2020 (the BYOL paper) among stop-gradient methods, chosen because it needs no negative samples or extra hyper-parameters; it concedes collapse is still possible in theory but says stop-gradient worked in its experiments. In the originating papers: ResNet introduces residual learning, letting stacked layers fit F(x) = H(x) - x via shortcut connections to ease optimisation of deeper networks (the degradation problem); ViT processes a sequence of image-patch embeddings with a standard Transformer encoder of alternating self-attention and MLP blocks; and BYOL trains an online network to predict a stop-gradient target network's representation without negative pairs, which it hypothesises depends on both a predictor and a slow-moving-average target (its representation collapses if either is removed).

**System answer.** ## ResNet Encoder

**How Temporal Straightening uses it:**
Temporal Straightening instantiates the sensory encoder $E^s_\phi$ in two ways, one of which is "A ResNet (He et al., 2015) trained from scratch, producing features $z^v_t \in \mathbb{R}^{m_v \times d_v}$ directly" [TemporalStraightening, p.5-6]. This ResNet-from-scratch encoder is trained jointly with the predictor using the prediction loss and the curvature (straightening) regularizer [TemporalStraightening, p.4]. Empirically, the paper reports that "training a ResNet encoder from scratch generally yields lower curvatures than training a projector on top of a frozen pretrained backbone, likely because it offers greater representational flexibility to adapt the geometry to the dynamics" [TemporalStraightening, p.6-7]. In the planning results (Table 1), ResNet-from-scratch with straightening achieves large gains, e.g. on Wall (open-loop) 4.67% → 84.00% and MPC 10.00% → 100.00% [TemporalStraightening, p.7-8], though it shows "abnormally low success rates" with spatial features on Wall/PointMaze [TemporalStraightening, p.7-8].

**What the ResNet paper itself says it is designed to do:**
None of the provided passages are from the original ResNet paper (He et al., 2015); the evidence only contains references to ResNet as used/cited within the ViT and Temporal Straightening papers (e.g., ViT's comparisons at [ViT, p.15-16] and [ViT, p.7-8], which discuss ResNet's "convolutional inductive bias" being useful for smaller datasets). **The evidence does not establish what the ResNet paper itself states as its design purpose**, since no ResNet-authored passage is included.

## ViT Predictor

**How Temporal Straightening uses it:**
"We use a ViT (Dosovitskiy et al., 2021) as the dynamics predictor $f_\theta$... We apply a temporal causal attention mask so tokens at time t attend only to frames $\{t-K,\dots,t-1\}$, enabling frame-level autoregressive prediction" [TemporalStraightening, p.5-6]. Action embeddings and (when available) proprioceptive embeddings are concatenated with visual embeddings before being passed to this ViT predictor [TemporalStraightening, p.5-6]. So here the ViT is repurposed as an autoregressive latent-dynamics predictor, not a classifier.

**What the ViT paper says it is designed to do:**
The ViT passages provided are appendix/ablation sections rather than the paper's core design statement. From what is given: ViT's classification head design "made use of an additional [class] token, which is taken as image representation. The output of this token is then transformed into a class prediction via a small multi-layer perceptron (MLP)... This design is inherited from the Transformer model for text" [ViT, p.16-17]. The paper also frames its broader rationale as showing that "the convolutional inductive bias is useful for smaller datasets, but for larger ones, learning the relevant patterns directly from data is sufficient, even beneficial" [ViT, p.7-8], and that "Vision Transformers dominate ResNets on the performance/compute trade-off" [ViT, p.7-8]. **The evidence does not include an explicit statement of ViT's overall design intent (e.g., from its abstract/introduction)**; only these architecture-ablation details are given, which concern image classification via a class token, not the autoregressive predictor role Temporal Straightening repurposes it for.

## Stop-Gradient on the Target Latent

**How Temporal Straightening uses it:**
"We apply stop-gradient to the target latent in the prediction loss (5) to prevent the gradients from $L_{pred}$ from being backpropagated through the target branch" [TemporalStraightening, p.4], formalized as $L_{pred} = ||\hat z_{t+1} - sg(z_{t+1})||_2^2$ [TemporalStraightening, p.3-4]. This is explicitly an anti-collapse strategy: "Since our encoder is trainable, the model is likely to produce degenerate solutions in which all latent representations collapse to a constant... We use stop-grad for major experiments due to its simplicity and efficiency, as it does not require negative samples or introduce new hyperparameters" [TemporalStraightening, p.4]. The paper groups BYOL (Grill et al., 2020) together with SimSiam (Chen & He, 2021) as "stop-gradient-based" anti-collapse methods, but attributes its empirical justification specifically to Chen & He: "stop-grad has been shown to be effective in self-supervised vision learning (Chen & He, 2021), and also effective in our experiments" [TemporalStraightening, p.4].

**What BYOL says it is designed to do:**
**No passage from the BYOL paper is provided in the evidence.** BYOL (Grill et al., 2020) is only mentioned as a citation within Temporal Straightening's related-work list of "stop-gradient-based" anti-collapse strategies [TemporalStraightening, p.4]. Therefore, the evidence does not establish what BYOL itself says its stop-gradient/target-network mechanism is designed to do — only that Temporal Straightening cites it (alongside SimSiam) as prior work using this strategy.

**Retrieved:** TemporalStraightening p.3-4 (0.79); TemporalStraightening p.1 (0.78); TemporalStraightening p.7-8 (0.75); TemporalStraightening p.5-6 (0.74); TemporalStraightening p.2-3 (0.74); TemporalStraightening p.19-20 (0.74); TemporalStraightening p.4 (0.74); TemporalStraightening p.2 (0.74); TemporalStraightening p.9-10 (0.74); TemporalStraightening p.6-7 (0.73); TemporalStraightening p.11 (0.73); ViT p.16-17 (0.73); I-JEPA p.4-5 (0.72); ViT p.7-8 (0.72); TemporalStraightening p.22-26 (0.72); I-JEPA p.15-16 (0.72); TemporalStraightening p.7-8 (0.72); TemporalStraightening p.16-17 (0.72); TemporalStraightening p.14-15 (0.72); ViT p.15-16 (0.71) | gold page hit: 0.30
*44.1 s*

## Q15 (text-only, cross-paper, hard, answerable: yes)

**Question.** BabyCL's visual branch applies strong augmentations to two views of each frame. Compare the Gaussian-blur and solarization probabilities it uses for its two views with those BYOL uses for its two views, and say what the two papers report about whether negative pairs are needed.

**Reference answer.** BabyCL (Appendix A): two views per frame with strong augmentation: random resized crop to 224x224 (scale 0.2-1.0), horizontal flip, color jitter, random grayscale (0.2), Gaussian blur with probability 1.0 on view 1 and 0.1 on view 2, and solarization on view 2 with probability 0.2. BYOL (Appendix B, Table 6): Gaussian blur probability 1.0 for the first view (T) and 0.1 for the second (T'), solarization 0.0 for T and 0.2 for T', color dropping (grayscale) 0.2 for both, crops covering 8%-100% of the image. The blur, solarization and grayscale probabilities therefore match, while the lower bound of the crop scale differs (0.2 versus 8%), and BabyCL does not cite BYOL for these settings. Negatives: BabyCL's instance loss is a SimCLR objective and its cross-modal loss a symmetric InfoNCE, and it cites Zhuang et al. (2021) as finding that contrastive methods with negative sampling are most effective on SAYCam. BYOL reports state-of-the-art ImageNet results without negative pairs and finds it much less affected than SimCLR when color distortion is removed from the augmentations. Neither paper tests a BYOL-style objective in a streaming child-egocentric setting.

**System answer.** ## Gaussian blur & solarization probabilities for the two augmented views

**BabyCL:** "Gaussian blur (applied with probability 1.0 on view 1 and 0.1 on view 2), and solarization on view 2 with probability 0.2" [BabyCL, p.14]. So view 1 gets blur with p=1.0 and no solarization; view 2 gets blur with p=0.1 and solarization with p=0.2.

**BYOL:** The passages provided state only that "Finally Gaussian blur and solarization are applied to the patches" [BYOL, p.5], with the note that "Additional details on the image augmentations are in Appendix B" [BYOL, p.5]. The specific per-view probabilities for blur and solarization are not given in the passages supplied here, so I cannot report exact numbers for BYOL's two views — only that both methods apply blur and solarization asymmetrically-style augmentations as part of their two-view pipeline, with BabyCL's specific split (1.0/0.1 blur, 0/0.2 solarization) explicitly stated and BYOL's exact split deferred to an appendix not included in the evidence.

## Whether negative pairs are needed

**BYOL** explicitly argues negative pairs are *not* needed: "we introduce Bootstrap Your Own Latent (BYOL)... BYOL achieves higher performance than state-of-the-art contrastive methods without using negative pairs" [BYOL, p.1-2]. The ablation table shows the BYOL configuration (predictor + target network, β=0, i.e., no negative pairs) reaches 72.5% top-1, and the paper notes "The only variant that performs well without negative examples (i.e., with β = 0) is BYOL, using both a bootstrap target network and a predictor" [BYOL, p.9]. It further states that adding negative pairs to BYOL's loss without retuning the temperature actually *hurts* performance [BYOL, p.9].

**BabyCL**, by contrast, builds its visual and multimodal objectives on contrastive losses that structurally rely on negative pairs: the visual branch uses "a SimCLR-style objective... NT-Xent on paired augmented views" [BabyCL, p.14], and the multimodal branch optimizes "symmetric image–text InfoNCE" [BabyCL, p.14]. The provided passages do not contain an explicit discussion in BabyCL of whether negative pairs are necessary or could be removed — they simply describe NT-Xent and InfoNCE as the chosen objectives, both of which by design contrast positive pairs against negatives drawn from the batch/buffer.

**Summary:** BYOL explicitly claims and demonstrates that negative pairs are unnecessary for strong representation learning, whereas BabyCL's evidence shows no such claim — its losses (NT-Xent, InfoNCE) are contrastive formulations that use negative pairs, with no passage here stating this could be avoided.

**Retrieved:** BabyCL p.7-8 (0.78); BabyCL p.8-9 (0.78); BabyCL p.14 (0.76); BYOL p.8-9 (0.76); BabyCL p.5-6 (0.76); BabyCL p.6-7 (0.75); BYOL p.2 (0.75); BYOL p.10-11 (0.75); BYOL p.5 (0.75); BabyCL p.9-10 (0.75); BabyCL p.10-12 (0.75); BYOL p.9 (0.74); BabyCL p.14-15 (0.74); BYOL p.1-2 (0.73); BYOL p.7-8 (0.73); BYOL p.9-10 (0.73); BYOL p.6-7 (0.73); BabyCL p.6-7 (0.72); BabyCL p.13-14 (0.72); BYOL p.3 (0.72) | gold page hit: 0.43
*19.7 s*

## Q16 (text-only, cross-paper, hard, answerable: yes)

**Question.** Daily Oracle uses a particular retriever in its retrieval-augmented setting. What is it, and what does the embedding-retrieval paper report about how that type of retriever behaves compared with dense embedding models on its LIMIT task?

**Reference answer.** Daily Oracle's constrained open-book setting uses BM25 to retrieve the top 5 articles per question, each truncated to 512 words, restricted to articles available before the resolution date and RAG cutoff. The embedding-retrieval paper finds that on LIMIT, state-of-the-art dense single-vector models struggle (full setting rarely reaches even 20% recall@100; on the 46-document version they cannot solve the task even at recall@20), whereas BM25 'comes close to perfect scores'. The authors attribute this to sparse models behaving like single vectors with very high dimensionality, but add that it is unclear how to apply sparse models to instruction-following or reasoning tasks without lexical overlap. The LIMIT result concerns a synthetic combinatorial task and says nothing about Daily Oracle's news-forecasting data.

**System answer.** **What retriever does Daily Oracle use?**

The passages provided do not contain an explicit statement in the main text identifying the specific retriever used in Daily Oracle's retrieval-augmented (RAG) setting. The clearest hint from the evidence is a reference entry in the paper's bibliography citing "OpenAI. New embedding models and api updates" [DailyOracle, p.11-12], which suggests the authors likely relied on an OpenAI dense-embedding model as the retriever for their RAG experiments. However, the body text excerpts only state generally that "Retrieval Augmented Generation (RAG) has the potential to enhance prediction accuracy, the performance degradation pattern persists" [DailyOracle, p.1] — without naming or describing the retriever's architecture. So **the evidence does not definitively establish which retriever Daily Oracle uses**; it only weakly suggests a dense/embedding-based retriever via the citation list.

**What EmbeddingLimits reports about dense embedding retrievers vs. alternatives on the LIMIT task**

Assuming the retriever in question is a dense single-vector embedding model (as the citation hints), EmbeddingLimits reports that such models perform poorly on its LIMIT benchmark:

- "models severely struggle even though the task is trivially simple. For example, in the full setting models struggle to reach even 20% recall@100 and in the 46 document version models cannot solve the task even with recall@20" [EmbeddingLimits, p.9-10].
- Performance depends heavily on embedding dimensionality: "model performance depends crucially on the embedding dimensionality (better performance with bigger dimensions)" [EmbeddingLimits, p.9-10].
- By contrast, lexical/sparse retrievers do far better: "Lexical models like BM25 do very well due to their higher dimensionality" [EmbeddingLimits, p.9-10], and elsewhere: "while BM25 comes close to perfect scores" [EmbeddingLimits, p.9-10].
- Multi-vector models also outperform single-vector dense embeddings: "GTE-ModernColBERT does significantly better than single-vector models" [EmbeddingLimits, p.9-10], and "Multi-vector models are more expressive... These models show promise on the LIMIT dataset, with scores greatly above the single-vector models despite using a smaller backbone" [EmbeddingLimits, p.11-12].

**Summary:** If Daily Oracle's RAG retriever is indeed a dense embedding model (as suggested only indirectly by its bibliography reference to OpenAI embeddings, not confirmed in the body text), EmbeddingLimits' findings imply that such a retriever would be expected to perform comparatively poorly on LIMIT-style combinatorial retrieval tasks relative to BM25 (a sparse lexical method) or multi-vector models, due to the fundamental dimensionality-based limitations of single-vector dense embeddings [EmbeddingLimits, p.9-10]. However, since the Daily Oracle passages do not explicitly confirm the retriever's identity, this connection should be treated as suggestive rather than established by the evidence.

**Retrieved:** DailyOracle p.3 (0.75); DailyOracle p.4-5 (0.74); EmbeddingLimits p.2-3 (0.73); EmbeddingLimits p.1 (0.73); SWE-bench p.5-6 (0.73); EmbeddingLimits p.1-2 (0.72); EmbeddingLimits p.10-11 (0.71); DailyOracle p.17-19 (0.70); EmbeddingLimits p.6-7 (0.70); EmbeddingLimits p.3-4 (0.70); EmbeddingLimits p.13-14 (0.70); EmbeddingLimits p.14-15 (0.70); EmbeddingLimits p.9-10 (0.70); EmbeddingLimits p.11-12 (0.70); EmbeddingLimits p.17-18 (0.69); SWE-bench p.6-7 (0.69); EmbeddingLimits p.15-16 (0.69); DailyOracle p.1 (0.69); DailyOracle p.11-12 (0.69); EmbeddingLimits p.9-10 (0.69) | gold page hit: 0.80
*27.3 s*

## Q17 (text-only, cross-paper, medium, answerable: yes)

**Question.** Daily Oracle and FIRE-Bench both use LLMs inside their evaluation pipelines. How does each validate that automated component against human judgment, and what agreement numbers does each report?

**Reference answer.** Daily Oracle validated its LLM-based QA filtering: four human annotators rated 30 TF and 30 MC sampled QA pairs on the seven filtering principles; inter-annotator agreement was fair (average Fleiss' kappa 0.26), and the LLM scores matched the human consensus with 89.52% accuracy across the seven principles and 85.00% for the final accept/reject decision (threshold of 13 points). FIRE-Bench validated its automated claim extraction and entailment-based scoring by human validation on a 33% subset of reference instances, reporting precision 0.95, recall 0.86 and F1 0.89. The two validate different components (question quality versus claim matching) with different metrics, so the numbers are not directly comparable.

**System answer.** # Validation of LLM-Based Automation Against Human Judgment

Both papers use an LLM component in their pipelines (QA filtering for Daily Oracle; claim-level evaluation for FIRE-Bench) and both validate it against human annotators, but the methods and reported numbers differ.

## Daily Oracle

**What the LLM does:** An LLM-based evaluator is used in the "QA Filtering" step of dataset construction, judging each generated QA pair against seven filtering principles (e.g., Correctness of Answers, Non-answerability Before the Publication Date, Objectivity, etc.) [DailyOracle, p.13-14].

**Validation method:** Four human annotators independently reviewed a random sample of 60 QA pairs (30 TF, 30 MC), applying the same seven-principle instructions given to the LLM [DailyOracle, p.14-15].

**Agreement numbers reported:**
- Inter-rater agreement *among humans* was measured via Fleiss' Kappa, averaging **0.26** across the seven principles — "fair agreement" [DailyOracle, p.14-15].
  - Highest: Objectivity (0.66); Lowest: Non-Answerability Before the Publication Date (0.02) [DailyOracle, p.14-15].
- Agreement *between human consensus and LLM* was measured via accuracy, averaging **89.52%** across the seven principles [DailyOracle, p.14-15; also p.14].
  - Per-principle accuracy values given in Table 4: Correctness of Answers 96.67%, Non-answerability Before the Publication Date 83.33%, Absence of Information Leakage 86.67%, Objectivity 98.33%, Inclusion of a Clear Temporal Element 90.00%, Public Interest 88.33%, Non-obviousness of the Answer 83.33% [DailyOracle, p.14-15].

Calculation check: (96.67+83.33+86.67+98.33+90.00+88.33+83.33)/7 = 626.66/7 ≈ **89.52%**, matching the reported average [DailyOracle, p.14-15].

The paper concludes this shows "the effectiveness of our LLM-based filtering method," while noting Non-Answerability Before the Publication Date is "the most challenging principle for both humans and the LLM to evaluate consistently" [DailyOracle, p.14-15].

## FIRE-Bench

**What the LLM does:** Evaluation of agent outputs uses a "claim-centric evaluation paradigm" (following RAGChecker) that performs fine-grained, claim-level comparison between an agent's synthesized conclusion and ground-truth findings extracted from the source paper, producing claim-level precision, recall, and F1 scores [FIRE-Bench, p.4-5]. This relies on LLM-based claim extraction/matching (an LLM-as-judge-style component), though the specific model used for this scoring is not stated in the provided passages.

**Validation against human judgment:** The provided passages do **not** contain any description of a human-annotator study validating this claim-level evaluation component, nor do they report any agreement statistics (e.g., Kappa, accuracy, correlation) between the LLM-based claim judge and human raters. The paper does caution elsewhere about risks of relying on "LLM-based evaluators... as the sole validation mechanism" for scientific assessment in the context of related work (The AI Scientist, Agent Laboratory) [FIRE-Bench, p.3], implying an awareness of this issue, but no corresponding human-validation experiment or numbers for FIRE-Bench's own claim-centric evaluator appear in the passages given.

## Summary

| | Automated component | Human validation study | Reported agreement |
|---|---|---|---|
| **Daily Oracle** | LLM-based QA filter (7 principles) | 4 annotators, 60 sampled QA pairs | Fleiss' κ = 0.26 (human-human); 89.52% accuracy (human vs. LLM) [DailyOracle, p.14-15] |
| **FIRE-Bench** | LLM-based claim-level scorer (precision/recall/F1) | **Not described in passages** | **Not reported in passages** |

**What the evidence establishes:** Daily Oracle explicitly reports a human-validation study with concrete Fleiss' Kappa and accuracy numbers [DailyOracle, p.14-15]. The FIRE-Bench passages provided describe the claim-centric evaluation *method* [FIRE-Bench, p.4-5] but do not include any human-judgment validation study or agreement figures for it; based solely on the passages given, I cannot report such numbers for FIRE-Bench — this may exist elsewhere in the paper (e.g., an appendix not included here) but is not shown in the evidence provided.

**Retrieved:** DailyOracle p.3 (0.74); DailyOracle p.1 (0.71); FIRE-Bench p.1 (0.70); DailyOracle p.4-5 (0.70); DailyOracle p.17-19 (0.70); DailyOracle p.15-17 (0.69); FIRE-Bench p.19-20 (0.69); FIRE-Bench p.9-10 (0.68); DailyOracle p.1-2 (0.68); DailyOracle p.34-35 (0.68); DailyOracle p.14-15 (0.68); DailyOracle p.2-3 (0.68); FIRE-Bench p.3 (0.67); DailyOracle p.18-22 (0.67); FIRE-Bench p.4-5 (0.66); FIRE-Bench p.2 (0.66); DailyOracle p.13-14 (0.66); DailyOracle p.5-6 (0.65); SWE-bench p.26-27 (0.65); DailyOracle p.31-33 (0.65) | gold page hit: 1.00
*18.9 s*

## Q18 (text-only, insufficient-evidence, medium, answerable: no)

**Question.** According to the distillation paper, what accuracy does a single network reach on the JFT dataset after the knowledge in the specialist models has been distilled back into it?

**Reference answer.** The supplied paper does not establish this. For JFT it reports an ensemble of a generalist baseline plus 61 specialist models whose predictions are combined at inference time (top-1 test accuracy 25.0% to 26.1%, a 4.4% relative improvement; conditional accuracy 43.1% to 45.9%), and it states 'We have not yet shown that we can distill the knowledge in the specialists back into the single large net'. A related idea (using soft targets to stop specialists overfitting) is described as one it is 'currently exploring'. Where the paper does distill, it reports MNIST and speech results (a single acoustic model recovering more than 80% of the frame-accuracy gain of a 10-model ensemble), not JFT.

**System answer.** The paper does not provide this figure. The passages explicitly state that the authors did **not** perform this distillation step: "We have not yet shown that we can distill the knowledge in the specialists back into the single large net" [Distillation, p.8-9].

What the evidence does show instead:

- The ensemble of generalist + 61 specialist models improved JFT test accuracy from 25.0% (baseline alone) to 26.1% [Distillation, p.6-7, Table 3].
- The authors describe this only as "performing inference with ensembles of specialists" (i.e., combining predictions at test time via the KL-divergence procedure in Eq. 5), not as distilling the specialists' knowledge back into a single network [Distillation, p.6-7].
- They mention a possible approach for retaining specialist knowledge without overfitting—training specialists with soft targets for non-special classes alongside hard targets—based on an analogous speech experiment with 3% of training data, but state "We are currently exploring this approach," indicating it was not yet completed for JFT [Distillation, p.7-8].

So, no accuracy number exists in the given passages for a single network with specialist knowledge distilled back into it.

**Retrieved:** Distillation p.7-8 (0.78); Distillation p.5 (0.77); Distillation p.5-6 (0.76); Distillation p.3-4 (0.74); Distillation p.8-9 (0.73); Distillation p.7-8 (0.72); Distillation p.2-3 (0.71); Distillation p.1 (0.70); ViT p.16-17 (0.70); FIRE-Bench p.9 (0.70); BYOL p.27 (0.70); Distillation p.6-7 (0.70); Distillation p.3 (0.69); MMLU p.2-3 (0.69); MMLU p.8-9 (0.69); ViT p.6-7 (0.69); FIRE-Bench p.8 (0.69); FIRE-Bench p.14-16 (0.69); ViT p.13-14 (0.69); FIRE-Bench p.8-9 (0.68) | gold page hit: 1.00
*7.8 s*

## Q20 (text-only, insufficient-evidence, easy, answerable: no)

**Question.** According to the SWE-bench paper, what resolve rate do agent-based systems (models that run code, navigate the repository and iterate) reach on SWE-bench?

**Reference answer.** The supplied paper does not establish this. It evaluates single-pass language models (ChatGPT-3.5, GPT-4, Claude 2 and others, and the fine-tuned SWE-Llama) that are given BM25-retrieved or oracle files and generate one patch, and its main-text resolve rates are all single-digit percentages (for example Claude 2 resolves 4.8% with oracle retrieval). Agent-based methods appear only as an intended direction: the task can serve as a level playing field for approaches 'ranging from retrieval and long-context models to decision-making agents', and the authors 'encourage future work to investigate different methods (e.g., agent-based approaches, tool augmented LMs)'. No agent results are reported.

**System answer.** The provided SWE-bench passages do not report a resolve rate for agent-based systems that run code, navigate the repository, and iterate. The paper only evaluates models under retrieval-based settings (BM25 and "Oracle" retrieval) with single-shot patch generation, not iterative/agentic execution [SWE-bench, p.5-6].

What the evidence does show is the resolve rates for these non-agentic settings:
- Under BM25 retrieval, the best model (Claude 3 Opus) resolves 3.79% of SWE-bench instances (4.33% on SWE-bench Lite) [SWE-bench, p.5-6].
- Under "Oracle" retrieval, Claude 2 resolves 4.80% of issues [SWE-bench, p.26-27].

The paper explicitly notes this limitation and points to agent-based approaches as future work rather than something it evaluates: "we do not intend to constrain future methodologies to the same type of approach and encourage future work to investigate different methods (e.g., agent-based approaches, tool augmented LMs)" [SWE-bench, p.9-11].

So based solely on the given passages, there is no stated resolve rate for agent-based (execution/navigation/iteration) systems in this paper—only for the retrieval-augmented, non-interactive baselines described above.

**Retrieved:** SWE-bench p.1 (0.77); SWE-bench p.26-27 (0.75); SWE-bench p.9-11 (0.75); SWE-bench p.3-4 (0.73); SWE-bench p.2-3 (0.73); FIRE-Bench p.6 (0.73); SWE-bench p.1-2 (0.73); FIRE-Bench p.5-6 (0.73); SWE-bench p.11-12 (0.72); FIRE-Bench p.2 (0.72); SWE-bench p.25-26 (0.72); SWE-bench p.5-6 (0.72); SWE-bench p.3 (0.72); SWE-bench p.26-27 (0.72); FIRE-Bench p.9-10 (0.71); FIRE-Bench p.8 (0.71); SWE-bench p.7-8 (0.71); FIRE-Bench p.7 (0.71); FIRE-Bench p.20-21 (0.71); SWE-bench p.17-18 (0.70) | gold page hit: 1.00
*8.3 s*

## Q31 (text+table, cross-source, medium, answerable: yes)

**Question.** The ViT paper says smaller patches make a Transformer more expensive. Using the sequence length it implies for 224-px inputs, how do the GMACs and measured throughput of ViT-Base with 32, 16 and 8 pixel patches compare with that expectation?

**Reference answer.** The ViT paper defines the number of patches (the Transformer's sequence length) as N = HW/P^2 and says smaller patch sizes are computationally more expensive. At 224 px that gives N = 49, 196 and 784 for P = 32, 16 and 8, i.e. 4x more tokens at each step. timm shows (parameters nearly constant: 88.22M, 86.57M, 86.58M): GMACs 4.41, 17.58 and 78.22, so 3.99x from B/32 to B/16 and 4.45x from B/16 to B/8; throughput 10,936.95, 2,992.79 and 700.85 samples/s, i.e. 3.65x slower and then 4.27x slower. Cost therefore grows roughly with token count while parameters stay flat; B/8 exceeds 4x in GMACs, which the paper does not explain.

**System answer.** ## Setting up the expectation from the paper

The ViT paper states explicitly:

> "the Transformer's sequence length is inversely proportional to the square of the patch size, thus models with smaller patch size are computationally more expensive." [ViT, p.4-5]

For a 224×224 input, the sequence length (number of patches) is:

$$N = \left(\frac{224}{\text{patch size}}\right)^2$$

- Patch 32: N = (224/32)² = 7² = **49**
- Patch 16: N = (224/16)² = 14² = **196**
- Patch 8: N = (224/8)² = 28² = **784**

So halving the patch size (32→16, 16→8) quadruples the sequence length each time:
- 196/49 = **4.00×**
- 784/196 = **4.00×**

## Comparing against the measured timm numbers

**GMACs** (compute):
| arch | GMACs | ratio vs. previous |
|---|---|---|
| patch32 | 4.41 | — |
| patch16 | 17.58 | 17.58/4.41 = **3.99×** |
| patch8 | 78.22 | 78.22/17.58 = **4.45×** |

**Throughput (samples/sec)** — inverse gives a compute-time ratio:
| arch | samples/sec | slowdown vs. previous |
|---|---|---|
| patch32 | 10936.95 | — |
| patch16 | 2992.79 | 10936.95/2992.79 = **3.65×** slower |
| patch8 | 700.85 | 2992.79/700.85 = **4.27×** slower |

(These are self-consistent with `step_time_ms`: e.g. patch32: 1024/10936.95 = 0.0936 s = 93.6 ms ≈ reported 93.605 ms, confirming the throughput figures are measuring exactly what step_time_ms measures.)

## Interpretation

- The paper's statement that sequence length scales as N ∝ 1/patch_size² implies, if the Transformer's cost scaled purely with N, that going from patch 32→16 and 16→8 should each roughly **quadruple** compute.
- The measured **GMACs** track this almost exactly for 32→16 (3.99× ≈ 4×) and slightly exceed it for 16→8 (4.45×).
- The measured **throughput slowdown** is close to but somewhat below 4× for 32→16 (3.65×) and close to 4× for 16→8 (4.27×).

So the GMACs and throughput numbers are broadly **consistent with the paper's "~4× sequence length per patch-halving" implication**, confirming that smaller patches are indeed more expensive, with cost scaling roughly linearly in sequence length N rather than quadratically (an N² scaling, which self-attention alone would produce, would have predicted a 16× increase in compute per halving — not observed here). The slight super-4× excess seen specifically in the 16→8 transition (4.45× GMACs, 4.27× slowdown) suggests the quadratic self-attention term is starting to contribute more noticeably once N reaches 784, pushing cost growth a bit above the pure linear-in-N expectation, but the dominant scaling in the measured data is clearly the ~4× figure implied by the sequence-length relationship the paper describes, not a 16× quadratic blow-up.

The passages do not provide a direct per-layer FLOPs breakdown (attention vs. MLP) for ViT-Base at these three patch sizes, so this analysis of *why* the ratio exceeds 4× for the 8-pixel case is an inference from the magnitude of the observed ratios relative to the sequence-length-only (4×) baseline, not something stated outright in the paper or database result.

**Retrieved:** ViT p.7-8 (0.75); ViT p.5-6 (0.74); ViT p.18-19 (0.74); ViT p.9-10 (0.73); ViT p.6-7 (0.73); ViT p.6-7 (0.72); MAE p.7 (0.71); ViT p.18-19 (0.71); ViT p.4-5 (0.71); ViT p.19-20 (0.70); ViT p.5 (0.70); I-JEPA p.7 (0.70); MAE p.4 (0.70); ViT p.1 (0.70); Transformer p.8-9 (0.69); ViT p.15-16 (0.69); I-JEPA p.15-16 (0.69); ViT p.16-17 (0.69); MAE p.7-8 (0.68); ViT p.14-15 (0.68) | gold page hit: 0.50
**SQL:** `SELECT arch,        img_size,        param_count_m,        gmacs,        samples_per_sec,        step_time_ms,        batch_size FROM benchmark_infer WHERE arch IN ('vit_base_patch32_224', 'vit_base_patch16_224', 'vit_base_patch8_224')   AND img_size = 224 ORDER BY arch;` | overlap with reference result: 1.00
*43.4 s*

## Q32 (text+table, cross-source, medium, answerable: yes)

**Question.** The ResNet paper reports FLOPs for its 18-, 34-, 50-, 101- and 152-layer networks. How do timm's measured GMACs at 224 px compare, and for which depth is the difference largest?

**Reference answer.** The paper's Table 1 gives 1.8, 3.6, 3.8, 7.6 and 11.3 billion FLOPs, and defines its FLOPs as multiply-adds. timm's infer_gmacs at 224 px are 1.82, 3.67, 4.11, 7.83 and 11.56, i.e. +1.1%, +1.9%, +8.2%, +3.0% and +2.3%. The largest difference is for resnet50 (4.11 vs 3.8, +8.2%). Neither PDF explains the gap, so the cause should not be asserted.

**System answer.** ## Comparison: Paper-reported FLOPs vs. timm GMACs (224px)

The ResNet paper reports the following FLOPs (multiply-adds, in billions) for its ImageNet architectures: 1.8×10⁹ (18-layer), 3.6×10⁹ (34-layer), 3.8×10⁹ (50-layer), 7.6×10⁹ (101-layer), and 11.3×10⁹ (152-layer) [ResNet, p.5, Table 1].

The database query compares these paper values against timm's measured GMACs at 224px input:

| Depth | timm GMACs | Paper GFLOPs | Difference (timm − paper) |
|---|---|---|---|
| resnet18 | 1.82 | 1.8 | 0.02 |
| resnet34 | 3.67 | 3.6 | 0.07 |
| resnet50 | 4.11 | 3.8 | **0.31** |
| resnet101 | 7.83 | 7.6 | 0.23 |
| resnet152 | 11.56 | 11.3 | 0.26 |

**Observations:**
- timm's measured GMACs are consistently slightly *higher* than the paper's reported FLOPs for every depth, with differences ranging from 0.02 to 0.31.
- The absolute difference is smallest for ResNet-18 (0.02) and grows roughly with model complexity, though not perfectly monotonically with depth.
- The **largest difference is for ResNet-50**, at 0.31 GMACs (timm: 4.11 vs. paper: 3.8, an increase of 0.31/3.8 ≈ 8.2%), which is notably larger than the differences for the even deeper ResNet-101 (0.23) and ResNet-152 (0.26).

Note: The database query result does not state why ResNet-50 shows the largest gap — the evidence here only establishes the magnitude of the discrepancies, not their cause (e.g., possible differences in exact bottleneck/stem implementation details between the original paper and timm's implementation). The passages from the ResNet paper itself [ResNet, p.4-5, p.6-7] describe the bottleneck design and architecture used for ResNet-50/101/152 but do not discuss or reconcile any discrepancy with timm's measurements.

**Retrieved:** ResNet p.5-6 (0.76); ResNet p.5 (0.74); ResNet p.8 (0.73); ResNet p.6-7 (0.73); ResNet p.6 (0.73); ResNet p.7-8 (0.71); BYOL p.20-22 (0.70); ResNet p.4-5 (0.69); ViT p.15-16 (0.69); ResNet p.7 (0.69); ViT p.16-17 (0.69); BYOL p.6 (0.68); ResNet p.4 (0.68); BYOL p.24-25 (0.68); ResNet p.1-2 (0.68); ResNet p.3-4 (0.67); ViT p.18-19 (0.67); ResNet p.3-4 (0.67); ViT p.7-8 (0.67); ResNet p.12 (0.67) | gold page hit: 1.00
**SQL:** `SELECT bi.arch,        bi.img_size,        bi.gmacs AS timm_gmacs,        CASE bi.arch            WHEN 'resnet18' THEN 1.8            WHEN 'resnet34' THEN 3.6            WHEN 'resnet50' THEN 3.8            WHEN 'resnet101' THEN 7.6            WHEN 'resnet152' THEN 11.3        END AS paper_flops_gmacs,        bi.gmacs - CASE bi.arch            WHEN 'resnet18' THEN 1.8            WHEN 'resnet34' THEN 3.6            WHEN 'resnet50' THEN 3.8            WHEN 'resnet101' THEN 7.6            WHEN 'resnet152' THEN 11.3        END AS diff FROM benchmark_infer bi WHERE bi.arch IN ('resnet18','resnet34','resnet50','resnet101','resnet152')   AND bi.img_size = 224 ORDER BY ABS(diff) DESC;` | overlap with reference result: 0.69
*17.5 s*

## Q34 (text+table, cross-source, hard, answerable: yes)

**Question.** Among timm rows whose weights tag starts with 'mae', which has the highest ImageNet-R and ImageNet-A top-1, how do ImageNet-R and ImageNet-A top-1 change with model size across these rows, and what pre-training task does the MAE paper describe?

**Reference answer.** Six hiera_*_224.mae_in1k_ft_in1k rows are tagged mae. hiera_huge_224 is highest on ImageNet-R (64.967) and ImageNet-A (66.253) (and Sketch, 50.078), with 672.78M parameters. ImageNet-R and ImageNet-A top-1 both rise at every step with model size: R is 45.78 (tiny), 49.373 (small), 53.14 (base), 55.57 (base_plus), 60.29 (large), 64.967 (huge); A is 30.56, 36.453, 43.4, 49.24, 58.013, 66.253. The drop relative to clean top-1 on the same 200 classes also shrinks with size (R: -49.47 for tiny to -32.243 for huge; A: -65.04 to -31.717), so the larger models lose less under these shifts. The MAE paper describes pre-training that masks random patches (75% in its default) and reconstructs the missing pixels with an encoder that processes only the visible patches. Caveats: the six rows are one family (Hiera, all fine-tuned on ImageNet-1k at 224 px), so this is a trend across six rows, not a controlled test; the MAE paper's own encoder is a plain ViT, Hiera is not in the corpus, and what the timm tag implies about Hiera's recipe is not stated in the PDFs.

**System answer.** ## Highest ImageNet‑R / ImageNet‑A top‑1 among 'mae%' weights

From the query results, **hiera_huge_224.mae_in1k_ft_in1k** has the highest scores on both metrics simultaneously:
- ImageNet‑R (top1_r) = 64.967
- ImageNet‑A (top1_a) = 66.253

This model is also the one with the largest parameter count in the set (672.78M), and it tops the ranking since the query ordered by `(top1_r + top1_a)` descending, placing it first.

## Trend with model size

Sorting the six rows by `param_count_m` descending:

| model | params (M) | top1_r (IN-R) | top1_a (IN-A) |
|---|---|---|---|
| hiera_huge_224 | 672.78 | 64.967 | 66.253 |
| hiera_large_224 | 213.74 | 60.29 | 58.013 |
| hiera_base_plus_224 | 69.9 | 55.57 | 49.24 |
| hiera_base_224 | 51.52 | 53.14 | 43.4 |
| hiera_small_224 | 35.01 | 49.373 | 36.453 |
| hiera_tiny_224 | 27.91 | 45.78 | 30.56 |

Both ImageNet‑R and ImageNet‑A top‑1 accuracy **increase monotonically as parameter count increases** across these six rows — i.e., larger MAE‑pretrained/fine‑tuned Hiera models are consistently more robust on both distribution‑shift benchmarks, with no reversals in the ranking.

This pattern is consistent with the MAE paper's own robustness findings: "Table 13 shows that our method has strong scaling behavior: increasing the model sizes has significant gains... Our results outperform the previous best results (of specialized systems) by large margins" [MAE, p.12-14].

## Pre-training task described in the MAE paper

The MAE paper describes a **masked autoencoding** pre-training task: random patches of an input image are removed/masked, and the model (an encoder-decoder "autoencoder") reconstructs the missing content from the visible patches. Specifically:

- "Instead of attempting to remove objects, we remove random patches that most likely do not form a semantic segment. Likewise, our MAE reconstructs pixels, which are not semantic entities." [MAE, p.8-9]
- The method is characterized as "a simple self-supervised method similar to techniques in NLP" that "provides scalable benefits" [MAE, p.8-9].
- The masking ratio used is 75% ("The masking ratio is 75%") [MAE, p.12-14], and the reconstruction target is pixels (normalized), compared against an alternative using dVAE tokens, which was found statistically similar in performance [MAE, p.7-8].
- Masking strategy details (e.g., block-wise vs. random masking) are ablated in [MAE, p.6], where "the role of data augmentation is mainly performed by random masking."

So the MAE pre-training task is: mask a large random subset (75%) of image patches, encode only the visible patches, and train a decoder to reconstruct the missing patches' pixel values, functioning as a scalable self-supervised autoencoding objective [MAE, p.6; p.8-9; p.12-14].

**Retrieved:** ViT p.13-14 (0.73); ResNet p.12 (0.73); ResNet p.5-6 (0.73); MAE p.12-14 (0.73); ViT p.6-7 (0.73); ViT p.16-17 (0.73); ResNet p.6 (0.73); ViT p.4-5 (0.73); BYOL p.18-19 (0.72); ViT p.1-2 (0.72); MAE p.8-9 (0.72); ResNet p.7-8 (0.72); MAE p.7 (0.72); ResNet p.5 (0.72); MAE p.8 (0.72); ResNet p.11-12 (0.72); MAE p.7-8 (0.71); I-JEPA p.12-13 (0.71); MAE p.6 (0.71); BYOL p.20-22 (0.71) | gold page hit: 0.00
**SQL:** `SELECT model, arch, weights_tag, img_size, param_count_m, top1_r, top1_a FROM model_results WHERE weights_tag LIKE 'mae%' ORDER BY (top1_r + top1_a) DESC;` | overlap with reference result: 0.51
*25.8 s*

## Q35 (text+table, cross-source, hard, answerable: yes)

**Question.** For ViT models released with the same augreg recipe tag, how much higher is ImageNet top-1 when the weights come from ImageNet-21k pre-training plus ImageNet-1k fine-tuning than when trained on ImageNet-1k only, is the gain similar for the Small and Base models, and is the pattern consistent in direction with what the ViT paper says about pre-training data?

**Reference answer.** In all six matched pairs the ImageNet-21k-then-1k weights are better, by 2.56 to 5.82 points: vit_base_patch16_224 +5.38 (84.534 vs 79.154), vit_base_patch16_384 +4.908, vit_base_patch32_224 +5.824, vit_base_patch32_384 +4.608, vit_small_patch16_224 +2.56, vit_small_patch16_384 +2.684. The gain is not the same for the two sizes: the four Base rows gain 4.6 to 5.8 points (mean 5.18) and the two Small rows 2.6 to 2.7 (mean 2.62). This is consistent in direction with the ViT paper, which says large-scale pre-training helps ('large scale training trumps inductive bias') and that larger models show their benefit only with more pre-training data. It is not a confirmation: the paper's evidence uses different pre-training sets (ImageNet, ImageNet-21k, JFT-300M) and includes ViT-Large, which has no pair here, and with only two sizes a size effect cannot be separated from other differences between the Small and Base models.

**System answer.** ## ImageNet top‑1 gain from ImageNet‑21k pre‑training + ImageNet‑1k fine‑tuning vs. ImageNet‑1k‑only training (same `augreg` recipe tag)

Using the query result, I matched each architecture/image‑size pair that has both an `augreg_in1k` row and an `augreg_in21k_ft_in1k` row:

**Base models (`vit_base_patch16/32`):**
- patch16_224: 84.534 − 79.154 = **5.380**
- patch16_384: 86.01 − 81.102 = **4.908**
- patch32_224: 80.732 − 74.908 = **5.824**
- patch32_384: 83.358 − 78.75 = **4.608**

→ Base-model gains range from **4.608 to 5.824 points**.

**Small models (`vit_small_patch16`):**
- patch16_224: 81.402 − 78.842 = **2.560**
- patch16_384: 83.814 − 81.13 = **2.684**

→ Small-model gains range from **2.560 to 2.684 points**.

(`vit_small_patch32` has no `augreg_in1k` row in the result, so no gain can be computed for that config.)

**Is the gain similar for Small vs. Base?**
No. The database result shows the Base models gain roughly **5 points**, almost double the roughly **2.6 points** gained by the Small models. The absolute benefit of ImageNet‑21k pre‑training + ImageNet‑1k fine‑tuning is clearly larger for the bigger (Base) architecture than for the Small one, based strictly on this query's numbers.

**Is this consistent with what the ViT paper says about pre‑training data?**

Yes, in direction. The ViT paper explicitly states that larger pre‑training datasets improve transfer performance, and that this benefit is more pronounced for larger models: "When pre-trained on the smallest dataset, ImageNet, ViT-Large models underperform compared to ViT-Base models... With ImageNet-21k pre-training, their performances are similar. Only with JFT-300M, do we see the full benefit of larger models" [ViT, p.6-7]. The paper also notes that "the convolutional inductive bias is useful for smaller datasets, but for larger ones, learning the relevant patterns directly from data is sufficient, even beneficial" [ViT, p.7-8], i.e., larger/more data-hungry models benefit disproportionately from bigger pre-training datasets.

This matches the pattern in the query results: moving from ImageNet‑1k‑only pre-training to ImageNet‑21k pre-training (a much larger dataset) raises top‑1 accuracy for both Small and Base, but the larger (Base) model shows a bigger absolute gain (~5 points) than the smaller (Small) model (~2.6 points) — consistent with the ViT paper's claim that larger models benefit more from larger pre-training data.

**Caveat:** The database result reflects `timm`-reproduced "AugReg" weights (from Steiner et al.), not the original ViT paper's own JFT‑300M/ImageNet‑21k numbers [passage not in evidence for exact AugReg source]; the comparison here is therefore based only on the SQL query result's figures, cross-checked for directional consistency against the qualitative claims in the ViT paper passages provided.

**Retrieved:** ViT p.6-7 (0.84); MAE p.7 (0.81); ViT p.5 (0.80); ViT p.13-14 (0.79); ViT p.7-8 (0.79); ViT p.6-7 (0.79); ViT p.5-6 (0.78); ViT p.15-16 (0.78); I-JEPA p.15-16 (0.78); MAE p.12-14 (0.77); I-JEPA p.7 (0.77); ViT p.16-17 (0.77); ViT p.4-5 (0.77); MAE p.11-12 (0.77); ViT p.13-14 (0.76); ViT p.14-15 (0.76); I-JEPA p.5-6 (0.76); I-JEPA p.4-5 (0.76); ResNet p.5-6 (0.76); ResNet p.5 (0.76) | gold page hit: 0.67
**SQL:** `SELECT model, arch, weights_tag, img_size, top1_val FROM model_results WHERE arch LIKE 'vit_small_patch%'    OR arch LIKE 'vit_base_patch%'    AND (weights_tag LIKE 'augreg_in1k' OR weights_tag LIKE 'augreg_in21k_ft_in1k') ORDER BY arch, weights_tag;` | overlap with reference result: 0.77
*27.1 s*

## Q37 (text+table, cross-source, hard, answerable: yes)

**Question.** The ViT paper reports that ViT needs roughly 2-4x less compute than ResNets for the same transfer performance. In timm at 224 px, how do ViT-B/16 and ResNet-50/101/152 compare on top-1 and measured throughput, and what does that comparison say, or not say, about the paper's claim?

**Reference answer.** The paper's claim is about pre-training compute (Figure 5 is accuracy vs pre-training exaFLOPs, JFT-300M, controlled study), with the caveat that efficiency can depend on schedule, optimiser and weight decay. timm measures inference throughput and has no pre-training compute. At 224 px, taking the best ViT-B/16 row and the a1h_in1k row of each ResNet (one recipe across depths), vit_base_patch16_224.augreg2_in21k_ft_in1k has 85.108 top-1 at 2,992.79 samples/s (17.58 GMACs), versus resnet152.a1h_in1k 82.818 at 1,976.86 (11.56 GMACs), resnet101.a1h_in1k 81.95 at 2,781.19 (7.83 GMACs) and resnet50.a1h_in1k 80.654 at 4,302.84 (4.11 GMACs). So this ViT-B/16 row is more accurate than all three and faster than resnet152 (1.51x) and resnet101 (1.08x) despite more GMACs, but slower than resnet50. The ranking depends on which rows are compared: the best ResNet-50 row is resnet50.fb_swsl_ig1b_ft_in1k (81.146, trained with extra data) and is still below the best ViT-B/16 row, but the ImageNet-1k-only vit_base_patch16_224.augreg_in1k row (79.154) is below all three a1h_in1k ResNets, so the accuracy differences track pre-training data and recipe as much as architecture. These numbers neither confirm nor refute the 2-4x pre-training-compute claim.

**System answer.** ## What the timm data shows

Taking the best-performing checkpoint for each architecture at 224px from the query result:

| Model | top‑1 | samples/sec (throughput) | GMACs | Params (M) |
|---|---|---|---|---|
| vit_base_patch16_224 (augreg2_in21k_ft_in1k) | 85.108 | 2992.79 | 17.58 | 86.57 |
| resnet50 (fb_swsl_ig1b_ft_in1k) | 81.146 | 4302.84 | 4.11 | 25.56 |
| resnet101 (a1h_in1k) | 81.950 | 2781.19 | 7.83 | 44.55 |
| resnet152 (a1h_in1k) | 82.818 | 1976.86 | 11.56 | 60.19 |

**Accuracy gaps (ViT-B/16 minus each ResNet):**
- vs ResNet‑50: 85.108 − 81.146 = **+3.96 pts**
- vs ResNet‑101: 85.108 − 81.950 = **+3.16 pts**
- vs ResNet‑152: 85.108 − 82.818 = **+2.29 pts**

**Throughput ratios:**
- ResNet‑50 is faster than ViT‑B/16: 4302.84 / 2992.79 ≈ **1.44×**
- ViT‑B/16 is faster than ResNet‑101: 2992.79 / 2781.19 ≈ **1.08×**
- ViT‑B/16 is faster than ResNet‑152: 2992.79 / 1976.86 ≈ **1.51×**

**GMACs ratios (compute per forward pass):**
- ViT‑B/16 uses 17.58 / 4.11 ≈ **4.28×** more GMACs than ResNet‑50
- ViT‑B/16 uses 17.58 / 7.83 ≈ **2.25×** more GMACs than ResNet‑101
- ViT‑B/16 uses 17.58 / 11.56 ≈ **1.52×** more GMACs than ResNet‑152

## Does this support the paper's claim?

The ViT paper's claim is specific: in a **controlled scaling study**, with all models pre-trained on **JFT‑300M**, ViT uses "approximately 2–4× less compute to attain the same [transfer] performance (average over 5 datasets)" [ViT, p.7, section 4.4], where "compute" means total pre-training compute in exaFLOPs over the full pre-training schedule (Table 6) [ViT, p.15-16], not per-image inference FLOPs, and "performance" means average transfer accuracy across ImageNet, CIFAR-10/100, Pets, and Flowers after fine-tuning from a JFT-300M checkpoint [ViT, p.5-6].

The timm numbers above measure something different in three ways:
1. **Different training data/recipes**: these ViT-B/16 and ResNet checkpoints are trained with varied ImageNet-1k/21k recipes (augreg, SAM, swsl, etc.), not JFT-300M pre-training followed by fine-tuning as in the paper's comparison.
2. **GMACs ≠ pre-training compute**: GMACs here is a single forward pass's compute at 224px, not the total exaFLOPs consumed over an entire pre-training run (which depends on dataset size, epochs, and batch count) as used in the paper's Figure 5/Table 6.
3. **samples/sec is inference throughput**, not a measure of training-time compute cost.

Given these mismatches, the timm comparison **cannot directly confirm or refute** the paper's 2–4× pre-training-compute claim. What it *does* show, on its own terms, is that in this ImageNet-1k-centric benchmark set, ViT-B/16 achieves higher top-1 accuracy than ResNet-50/101/152 (by ~2.3–4.0 points) while requiring **more** per-image FLOPs than all three (1.5×–4.3×) and having throughput that is faster than ResNet-101/152 but slower than ResNet-50. This pattern of "higher accuracy, more per-inference compute" is not the same metric as the paper's "less pre-training compute for equal accuracy" claim, so the two results are not comparable on an apples-to-apples basis.

**Retrieved:** ViT p.7-8 (0.79); ViT p.15-16 (0.78); ViT p.6-7 (0.76); ViT p.5-6 (0.75); ViT p.5 (0.75); ViT p.6-7 (0.74); ViT p.18-19 (0.72); ViT p.19-20 (0.71); ResNet p.5-6 (0.71); MAE p.7 (0.70); ViT p.13-14 (0.70); ResNet p.6 (0.70); ViT p.16-17 (0.69); BYOL p.20-22 (0.69); I-JEPA p.15-16 (0.68); I-JEPA p.7 (0.68); ResNet p.6-7 (0.68); ViT p.20-22 (0.68); ViT p.4-5 (0.68); ResNet p.8 (0.68) | gold page hit: 1.00
**SQL:** `SELECT     mr.model,     mr.arch,     mr.img_size,     mr.top1_val,     mr.top5_val,     mr.param_count_m,     bi.samples_per_sec,     bi.step_time_ms,     bi.batch_size,     bi.gmacs FROM model_results mr JOIN benchmark_infer bi     ON mr.arch = bi.arch AND mr.img_size = bi.img_size WHERE mr.img_size = 224   AND mr.arch IN ('vit_base_patch16_224', 'resnet50', 'resnet101', 'resnet152') ORDER BY mr.arch, mr.top1_val DESC;` | overlap with reference result: 1.00
*48.0 s*

## Q39 (text+table, cross-source, medium, answerable: yes)

**Question.** The BYOL paper reports 74.3% for a linear classifier on frozen ResNet-50 features and cites supervised ResNet-50 baselines of 76.5% and 78.9%. How many timm ResNet-50 rows at 224 px have a top-1 accuracy at or above each of these three numbers, and what limits how that comparison can be read?

**Reference answer.** The paper's numbers are 74.3% (BYOL, linear evaluation on frozen features), 76.5% and 78.9% (supervised baselines). Among timm's 18 resnet50 rows at 224 px, all 18 are at or above 74.3%, 17 are at or above 76.5% (the exception is resnet50.tv_in1k at 76.156), and 13 are at or above 78.9% (the five below are ra_in1k 78.82, bt_in1k 78.444, a3_in1k 78.052, gluon_in1k 77.58 and tv_in1k 76.156). These are not like-for-like: BYOL's 74.3% is a linear probe on self-supervised features, whereas timm's are fully supervised weights with different recipes, some using extra data (e.g. ig1b, yfcc100m), so the comparison says nothing about whether self-supervised learning is better or worse.

**System answer.** ## Numbers from the database query

For timm ResNet‑50 models evaluated at 224 px (18 total rows):

- **≥ 74.3%** (BYOL's self-supervised linear-eval number): 18 of 18 rows
- **≥ 76.5%** (the supervised baseline from [8] cited in BYOL): 17 of 18 rows
- **≥ 78.9%** (the "stronger supervised baseline" from [75] cited in BYOL): 13 of 18 rows

## What the BYOL passages say these numbers represent

BYOL reports that "With a standard ResNet-50 (×1) BYOL obtains 74.3% top-1 accuracy (91.6% top-5 accuracy)... This tightens the gap with respect to the supervised baseline of [8], 76.5%, but is still signiﬁcantly below the stronger supervised baseline of [75], 78.9%" [BYOL, p.6]. The 74.3% figure comes from **linear evaluation on frozen, self-supervised pretrained features** (a linear classifier trained on top of a ResNet-50 encoder pretrained with BYOL) [BYOL, p.6, Table 1a]. The 76.5% and 78.9% are **fully supervised** ResNet-50 training results taken from other papers [BYOL, p.6].

## What limits the comparison

1. **Different training paradigms, not accounted for in the query result.** The timm rows apparently represent *supervised* training runs of ResNet-50 (since the query doesn't filter by self-supervised vs. supervised method), so finding that 18/18 exceed 74.3% only shows that essentially all supervised ResNet-50 recipes in timm beat BYOL's self-supervised linear-eval number — it does not show anything about how many self-supervised methods could reach that number, which is the comparison BYOL's text is actually making.

2. **No visibility into training recipe/epochs/augmentation in the query result.** BYOL's own appendix shows that the 76.5% baseline from [8] is a "vanilla" one, and that using stronger augmentation (RandAugment) raises BYOL's *own* reproduced supervised ResNet-50 baseline to 76.4% [BYOL, p.19-20, Table 9], while MaxUp-based training pushes a supervised ResNet-50 to 78.9% [BYOL, p.19, Table 8]. The database result gives no information on what augmentation, epoch count, or optimizer each timm row used, so it's unclear whether the 17/18 and 13/18 counts reflect comparable "vanilla" supervised training or heavily tuned recipes (RandAugment, MaxUp, label smoothing, etc.) similar to those BYOL explicitly used to produce 76.4%/78.9%-level numbers [BYOL, p.20].

3. **Evaluation protocol mismatch.** BYOL's 74.3% is a top-1 accuracy under a *linear-probe* protocol on self-supervised features, not an end-to-end fine-tuned/trained-from-scratch classifier [BYOL, p.6]. The timm rows (being presumably standard trained ResNet-50 classifiers) are not evaluated under this same linear-probe protocol, so the "≥74.3%" threshold comparison conflates two different kinds of accuracy measurement.

4. **The passages do not specify** what training setup, dataset split, or checkpoint selection the timm database uses, so beyond the raw counts, the evidence does not establish whether these are directly comparable supervised baselines to the ones BYOL cites from [8] and [75], or how they relate methodologically.

In short: the query shows 18/18, 17/18, and 13/18 timm ResNet-50 (224 px) rows meet or exceed 74.3%, 76.5%, and 78.9% top-1 respectively, but because the provided evidence does not specify the training recipes behind these timm entries or confirm they share BYOL's evaluation protocol, this comparison can only be read as "most standard ResNet-50 training runs in timm beat BYOL's self-supervised linear-probe number and the originally cited supervised baseline," not as a controlled apples-to-apples comparison with BYOL's self-supervised method or with the specific supervised baselines from [8]/[75].

**Retrieved:** BYOL p.20-22 (0.84); BYOL p.6 (0.83); BYOL p.19-20 (0.81); BYOL p.6-7 (0.80); BYOL p.18-19 (0.78); BYOL p.17-18 (0.78); BYOL p.24-25 (0.76); ViT p.15-16 (0.76); ResNet p.5-6 (0.76); BYOL p.24-25 (0.76); ResNet p.8 (0.76); BYOL p.5-6 (0.75); BYOL p.7 (0.75); BYOL p.23-24 (0.75); ViT p.13-14 (0.75); ResNet p.6 (0.75); ResNet p.5 (0.74); BYOL p.6-7 (0.74); ResNet p.7-8 (0.73); BYOL p.2 (0.73) | gold page hit: 1.00
**SQL:** `SELECT   SUM(CASE WHEN top1_val >= 74.3 THEN 1 ELSE 0 END) AS n_ge_74_3,   SUM(CASE WHEN top1_val >= 76.5 THEN 1 ELSE 0 END) AS n_ge_76_5,   SUM(CASE WHEN top1_val >= 78.9 THEN 1 ELSE 0 END) AS n_ge_78_9,   COUNT(*) AS n_total_resnet50_224 FROM model_results WHERE arch = 'resnet50' AND img_size = 224;` | overlap with reference result: 1.00
*33.0 s*

## Q40 (text+table, cross-source, medium, answerable: yes)

**Question.** The ResNet paper says its 152-layer network has lower complexity than VGG-16/19. Using timm's measurements at 224 px, how do parameters, GMACs, throughput and top-1 of resnet152 compare with vgg16 and vgg19, and does lower FLOPs mean faster in this benchmark?

**Reference answer.** The paper says the 152-layer ResNet (11.3 billion FLOPs) has lower complexity than VGG-16/19 (15.3/19.6 billion FLOPs). timm: resnet152 has 60.19M parameters, 11.56 GMACs, 1,976.86 samples/s and tv_in1k top-1 78.33; vgg16 has 138.36M, 15.47 GMACs, 2,235.61 samples/s, top-1 71.594; vgg19 has 143.67M, 19.63 GMACs, 2,044.71 samples/s, top-1 72.4. So resnet152 has 2.3-2.4x fewer parameters, 1.34-1.70x fewer GMACs and higher top-1 (with torchvision weights), but its measured throughput is about 12% lower than vgg16 and 3% lower than vgg19 on this GPU. Lower FLOPs therefore did not mean higher throughput here; the paper's claim concerns FLOPs, not measured speed.

**System answer.** ## Comparison: resnet152 vs vgg16/vgg19 (timm benchmarks, 224px, best-accuracy checkpoint per arch)

Using the top-1-ranked checkpoint for each architecture from the query result:

| Model | top1_val | params (M) | GMACs | samples/sec |
|---|---|---|---|---|
| resnet152.a1h_in1k | 82.818 | 60.19 | 11.56 | 1976.86 |
| vgg16.tv_in1k | 71.594 | 138.36 | 15.47 | 2235.61 |
| vgg19.tv_in1k | 72.400 | 143.67 | 19.63 | 2044.71 |

**Parameters**
- vgg16/resnet152 = 138.36/60.19 = 2.30× more params in VGG16
- vgg19/resnet152 = 143.67/60.19 = 2.39× more params in VGG19

**GMACs (complexity)**
- vgg16/resnet152 = 15.47/11.56 = 1.34× more compute for VGG16
- vgg19/resnet152 = 19.63/11.56 = 1.70× more compute for VGG19

These GMACs numbers (11.56, 15.47, 19.63) line up almost exactly with the FLOPs figures the ResNet paper itself reports: "the 152-layer ResNet (11.3 billion FLOPs) still has lower complexity than VGG-16/19 nets (15.3/19.6 billion FLOPs)" [ResNet, p.6]. So the database confirms the paper's claim that resnet152 has markedly lower theoretical compute than either VGG model.

**Top-1 accuracy**
- resnet152 beats vgg16 by 82.818 − 71.594 = 11.224 points
- resnet152 beats vgg19 by 82.818 − 72.400 = 10.418 points

So resnet152 is both smaller (fewer params) and far more accurate.

**Throughput**
- vgg16/resnet152 throughput ratio = 2235.61/1976.86 = 1.131 → VGG16 is ~13% *faster* than resnet152
- vgg19/resnet152 throughput ratio = 2044.71/1976.86 = 1.034 → VGG19 is ~3% *faster* than resnet152

## Does lower FLOPs mean faster here?

No. Even though resnet152 has fewer GMACs than both VGG16 (1.34× fewer) and VGG19 (1.70× fewer), its measured throughput (samples_per_sec) on this timm benchmark is *lower* than both VGGs (1976.86 vs 2235.61 and 2044.71). So in this benchmark, lower theoretical FLOPs/MACs does **not** translate into higher measured throughput — resnet152's architecture (deeper, more sequential bottleneck layers) apparently runs less efficiently per FLOP on the hardware/batch-size (1024) used than VGG's wide, FLOP-heavy but more parallelizable convolutions.

Note: this throughput/FLOPs disconnect is not something the ResNet paper itself addresses — the paper's complexity claim [ResNet, p.6] concerns only theoretical FLOPs, not measured runtime speed, so the "does lower FLOPs mean faster" conclusion comes solely from the database numbers, not from any passage evidence.

**Retrieved:** ResNet p.5-6 (0.74); ResNet p.6-7 (0.71); ResNet p.6 (0.71); ResNet p.5 (0.71); ViT p.15-16 (0.70); ViT p.7-8 (0.70); BYOL p.20-22 (0.70); ViT p.6-7 (0.69); ResNet p.8 (0.69); BYOL p.6 (0.68); ViT p.5-6 (0.68); ViT p.16-17 (0.68); ViT p.5 (0.68); ResNet p.7-8 (0.67); BYOL p.19-20 (0.67); ResNet p.11 (0.66); ResNet p.11 (0.66); BYOL p.18-19 (0.66); ResNet p.9-10 (0.66); ViT p.13-14 (0.65) | gold page hit: 0.50
**SQL:** `SELECT   mr.arch,   mr.model,   mr.top1_val,   bi.param_count_m,   bi.gmacs,   bi.samples_per_sec,   bi.batch_size FROM model_results mr JOIN benchmark_infer bi   ON mr.arch = bi.arch AND mr.img_size = bi.img_size WHERE mr.arch IN ('resnet152', 'vgg16', 'vgg19')   AND mr.img_size = 224 ORDER BY mr.arch, mr.top1_val DESC;` | overlap with reference result: 1.00
*27.5 s*

## Q42 (text-only, conceptual, medium, answerable: yes)

**Question.** Does the MMLU paper attribute its models' accuracy mainly to parameter count? Use its GPT-3, UnifiedQA and smaller fine-tuned model comparisons.

**Reference answer.** Not mainly: size matters but is not sufficient. In few-shot GPT-3 (Table 1) the three smaller models are near random (Small 25.9%, Medium 24.9%, Large 26.0% against 25.0% for random) while the 175B X-Large model reaches 43.9% (about 37.7% zero-shot). But UnifiedQA, fine-tuned on other QA datasets and tested without further tuning, reaches 48.9% with 11B parameters, better than GPT-3 X-Large despite an order of magnitude fewer parameters, and its smallest 60M variant gets about 29.3%. In Appendix A.1 RoBERTa-base (125M) gets 27.9%, ALBERT-xxlarge (223M) 27.1% and GPT-2 (1.5B) 32.4%; UnifiedQA-60M beats RoBERTa and ALBERT with fewer parameters and UnifiedQA-3B (43.7%) beats GPT-2, which the authors say suggests T5's larger pretraining dataset helps. They conclude that model size is a key component but fine-tuning also helps; the data-size explanation is a suggestion, and the models differ in architecture, fine-tuning data and evaluation regime (GPT-3 few-shot, UnifiedQA tested under distribution shift), so it is not a controlled test.

**System answer.** No — the paper explicitly argues against a parameter-count-only explanation; it credits fine-tuning and pretraining-data scale as independent contributors, alongside size.

**Evidence against a pure "bigger = better" story**

1. **GPT-3 scaling is non-monotonic/discontinuous.** The three smaller GPT-3 models (Small, Medium, Large — 2.7B/6.7B/13B) all score "near random accuracy (around 25%)," while the 175B X-Large model jumps to 43.9% [MMLU, p.6-7]. There's no steady climb with size among the small models (e.g., GPT-3 Medium at 24.9% average is actually *lower* than GPT-3 Small at 25.9%, per Table 1 [MMLU, p.5-6]) — size alone doesn't predict accuracy until a large jump at 175B.

2. **UnifiedQA (11B) beats GPT-3 X-Large (175B) despite ~16x fewer parameters.** "UnifiedQA attains 48.9% accuracy. This performs better than the few-shot GPT-3 X-Large model, despite UnifiedQA having an order of magnitude fewer parameters. ... These results suggest that while model size is a key component for achieving strong performance, fine-tuning also helps" [MMLU, p.6-7]. This is a direct statement that fine-tuning, not just size, drives accuracy.

3. **Smallest UnifiedQA (60M) beats larger non-fine-tuned models.** The 60M-parameter UnifiedQA variant reaches ~29.3% accuracy [MMLU, p.6-7], higher than RoBERTa-base (125M, 27.9%) and ALBERT-xxlarge (223M, 27.1%) [MMLU, p.11-12] — i.e., a much smaller fine-tuned model outperforms larger non-fine-tuned ones.

4. **Pretraining-data scale matters as much as parameter count.** Comparing same-ish-sized models: "UnifiedQA with 3 billion parameters attains 43.7%, while the similarly sized GPT-2 model with 1.5 billion parameters attains 32.4% accuracy. This again suggests that T5's larger pretraining dataset size (and therefore UnifiedQA's pretraining dataset size) can increase accuracy" [MMLU, p.11-12]. Here a *larger* model (3B vs 1.5B) scoring higher is attributed not to size but to pretraining dataset size.

5. **Extra pretraining/fine-tuning data has limited but real effect independent of size.** Fine-tuning RoBERTa-base on ~2,000 extra Professional Law examples raised accuracy to 32.8%, and further pretraining on 1.6 million legal case summaries raised it to 36.1% — without changing parameter count at all [MMLU, p.8].

**Qualification:** the paper does say size matters for GPT-3 specifically — "we find that the three smaller GPT-3 models have near random accuracy... In contrast... the X-Large 175 billion parameter GPT-3 model performs substantially better than random" [MMLU, p.6-7], and "larger GPT-3 models perform better" [MMLU, p.6-7]. So size is one factor, but the UnifiedQA/GPT-2/RoBERTa/ALBERT comparisons are used explicitly to show fine-tuning and pretraining-data size are separate, non-trivial contributors — the paper's own conclusion is "model size is a key component... but fine-tuning also helps" [MMLU, p.6-7], not that size is the dominant or sole driver.

**Retrieved:** MMLU p.6-7 (0.80); MMLU p.11-12 (0.78); MMLU p.7-8 (0.78); MMLU p.2-3 (0.77); MMLU p.12-14 (0.76); MMLU p.5-6 (0.76); FIRE-Bench p.26-27 (0.74); MMLU p.6-7 (0.73); MMLU p.1-2 (0.73); FIRE-Bench p.27-28 (0.73); MMLU p.5 (0.72); DailyOracle p.14-15 (0.71); DailyOracle p.15-16 (0.71); MMLU p.1 (0.71); EmbeddingLimits p.9-10 (0.70); DailyOracle p.6-7 (0.70); FIRE-Bench p.9 (0.70); MMLU p.10-11 (0.70); MMLU p.8 (0.70); FIRE-Bench p.25-26 (0.70) | gold page hit: 1.00
*15.8 s*

## Q43 (text-only, cross-paper, hard, answerable: yes)

**Question.** MMLU, SWE-bench and FIRE-Bench each have to worry that a model may have seen benchmark content during training. What check does each paper run, what does it find, and how strongly does each paper state its conclusion?

**Reference answer.** MMLU (Appendix B.2): memorized questions would have low entropy and high accuracy, but accuracy and question entropy are not positively correlated (correlation between average log probability and accuracy r = -0.43 zero-shot, -0.56 few-shot), which 'suggests that our exact questions were not memorized'. The authors add that models still met text related to the questions through Wikipedia, and promise a list of question sources. SWE-bench (Section 5): resolve rates for PRs created before versus after 2023 in the oracle setting show little difference for most models (Claude 2 4.87% vs 4.23%, ChatGPT-3.5 0.49% vs 0.77%, SWE-Llama 13b 3.98% vs 3.85%), GPT-4 being the exception (1.96% vs 0.0%, on a 25% subset); the authors call this 'largely promising' since models are 'unlikely to cheat' by generating a more recent repository version, and note that new instances can be collected after a model's training date. FIRE-Bench (Section 5.4): F1 on tasks published before versus after each model's knowledge cutoff, stratified by difficulty (Table 6), shows no consistent advantage for pre-cutoff tasks; the authors call the analysis coarse (approximate cutoff dates, unknown training data, small per-category samples) and say it 'suggests the absence of a strong contamination signal rather than proving its absence'. The three checks measure different things (exact-question memorization versus date-based exposure) and none can rule contamination out, so their results are not comparable and no benchmark should be called cleaner on this evidence.

**System answer.** ## What each paper does about potential benchmark contamination

### FIRE-Bench — runs an explicit, dedicated contamination check

**The check:** FIRE-Bench's authors state directly: "A central concern for rediscovery-based evaluation is whether agent performance is inflated by memorization of benchmark papers that may appear in model training data" [FIRE-Bench, p.8-9]. To test this, they stratify agent performance jointly along two axes:
- **Task difficulty** (Easy/Medium/Hard), scored via a rubric on Conceptual Decomposition, Confound Control, and Analysis Complexity [FIRE-Bench, p.8-9].
- **Model knowledge cutoff date** relative to each paper's publication date, since "publication date alone is an imperfect proxy for training exposure and may be confounded with task difficulty" [FIRE-Bench, p.8-9].

**What it finds:** After controlling for difficulty, there is no consistent pre-cutoff advantage — e.g., for Easy tasks, o4-mini actually *declines* from 58.9 to 42.1 F1, while gpt-5 "remains relatively stable" [FIRE-Bench, p.9]. The paper concludes: "these results do not indicate a systematic performance advantage on pre-cutoff tasks after controlling for task difficulty" [FIRE-Bench, p.9]. This is echoed in the Introduction: "we find no strong evidence of systematic contamination" [FIRE-Bench, p.2].

**How strongly it's stated:** Explicitly hedged. The authors note "this analysis is necessarily coarse (knowledge cutoff dates are approximate, training data composition is unknown, and per-category sample sizes are limited), so the result suggests the absence of a strong contamination signal rather than proving its absence" [FIRE-Bench, p.9]. They also point to a structural mitigation independent of the date analysis: even if an agent has "presumably seen the source paper during pretraining, recovering the target finding still requires writing correct code, executing it, and synthesizing conclusions from actual outputs" [FIRE-Bench, p.9].

### SWE-bench and MMLU — no contamination check is present in the provided evidence

The passages supplied for **SWE-bench** cover construction, features, SWE-Llama training, related work, discussion, and ethics statements [SWE-bench, p.1-2, p.3-4, p.9-11]. None of them describe a check for whether evaluated models had seen the benchmark's issues/PRs during pretraining. The closest related statement is a design feature, not an empirical test: SWE-bench offers "the ability to continuously update the benchmark with new instances, requiring minimal human intervention" [SWE-bench, p.1-2], which is presented as a mitigation strategy for benchmark staleness/saturation rather than a conducted contamination analysis. The Discussion/Limitations section [SWE-bench, p.9-11] raises other limitations (Python-only scope, simplicity of baseline methods, insufficiency of execution-based testing alone) but does not mention training-data memorization.

The single **MMLU** passage provided [MMLU, p.1-2] describes the benchmark's design (57 subjects, zero/few-shot evaluation) and reports that GPT-3-175B reaches 43.9% accuracy versus 25% random chance for smaller models. It does not describe any analysis of whether benchmark questions appeared in pretraining data.

**Conclusion:** Based only on the passages given, FIRE-Bench is the only one of the three that runs and reports an explicit contamination check (difficulty-stratified, cutoff-date-stratified performance analysis), and it states its conclusion cautiously ("suggests the absence of a strong contamination signal rather than proving its absence" [FIRE-Bench, p.9]). The evidence provided does not establish that SWE-bench or MMLU perform any analogous check — these documents may contain such discussion elsewhere, but it is not present in the passages excerpted here.

**Retrieved:** FIRE-Bench p.2 (0.75); FIRE-Bench p.9-10 (0.75); FIRE-Bench p.19-20 (0.75); SWE-bench p.11-12 (0.74); SWE-bench p.25-26 (0.73); FIRE-Bench p.4-5 (0.73); FIRE-Bench p.1 (0.73); FIRE-Bench p.3 (0.73); FIRE-Bench p.1-2 (0.72); SWE-bench p.1-2 (0.71); SWE-bench p.1 (0.71); FIRE-Bench p.9 (0.71); FIRE-Bench p.8 (0.70); FIRE-Bench p.17-18 (0.70); FIRE-Bench p.14-16 (0.70); FIRE-Bench p.4 (0.69); MMLU p.1-2 (0.69); SWE-bench p.3-4 (0.69); SWE-bench p.9-11 (0.69); SWE-bench p.2-3 (0.69) | gold page hit: 0.50
*28.0 s*

## Q44 (text-only, conceptual, medium, answerable: yes)

**Question.** In SWE-bench's baseline experiments, how are files chosen as model context (BM25 versus an 'oracle'), and what does the paper find about whether giving the model more retrieved context helps?

**Reference answer.** The baselines either retrieve files with BM25 at three context limits (13k, 27k and 50k tokens), because dense retrieval is ill-suited to the very long keys and queries, or use an 'oracle' setting that supplies the files edited by the reference patch. BM25 recall of the oracle files rises with the context limit (average 29.58 / 44.41 / 51.06 for 13k / 27k / 50k), but Claude 2's resolve rate falls (1.96 / 1.87 / 1.22), and the authors say performance drops even though recall rises because models are ineffective at localizing problematic code; models do best on the shortest context. With the oracle retriever Claude 2 resolves 4.8% of issues, and in the 'oracle'-collapsed setting (oracle files, with code not directly modified by the PR collapsed except for +/-15 lines) GPT-4 rises from 1.3% to 3.4% and Claude 2 from 4.8% to 5.9%.

**System answer.** ## How context is chosen

SWE-bench evaluates models under two retrieval settings [SWE-bench, p.5-6]:

1. **BM25 (sparse) retrieval**: "Dense retrieval methods are ill-suited to our setting due to very long key and query lengths... Therefore, we choose to use BM25 retrieval (Robertson et al., 2009) to retrieve relevant files to provide as context for each task instance. We experiment with three different maximum context limits [13k, 27k, 50k tokens], and simply retrieve as many files as fits within the specified limit." Each model is evaluated across all context limits that fit its window, and the best-performing limit is reported [SWE-bench, p.5-6].

2. **"Oracle" retrieval**: "we also consider a setting where we 'retrieve' the files edited by the reference patch that solved the issue on GitHub." The paper notes this is "less realistic, since an engineer working on addressing an issue may not know a priori which files need to be modified," and may also be incomplete since "edited files alone may not include all the required context" [SWE-bench, p.5-6]. Oracle file paths are extracted directly from the reference PR patch, excluding test files [SWE-bench, p.30-31].

Additionally, there is an **"Oracle"-collapsed** ablation, which uses the oracle files but "collapses code that isn't directly modified by the PR ±15 lines" [SWE-bench, p.6-7].

## Does more retrieved context help?

**No — the paper finds that more context generally hurts performance, and models struggle to use longer/noisier context effectively.**

- **Larger BM25 context limits reduce resolve rate**, despite retrieving more files: Table 2 shows Claude 2 resolve rates drop from 1.96% (13k) → 1.87% (27k) → 1.22% (50k); SWE-Llama 7b drops from 0.70% (13k) → 0.31% (27k) → 0.00% (50k); SWE-Llama 13b drops from 0.70% → 0.48% → 0.00% [SWE-bench, p.5-6]. This is despite the fact that larger context limits give higher BM25 recall against the oracle files (recall rises from 29.58% avg at 13k to 51.06% avg at 50k, Table 3) [SWE-bench, p.5-6].

- The paper states this explicitly: **"Difficulty correlates with context length. ... as total context length increases, Claude 2's performance drops considerably; behavior that is also observed in other models. ... Even when increasing the maximum context size for BM25 would increase recall with respect to the oracle files, performance drops, as shown in Table 2, as models are simply ineffective at localizing problematic code."** [SWE-bench, p.6-7]

- This is attributed to models getting "distracted by additional context" and being "sensitive to the relative location of target sequences," corroborating prior "lost in the middle" findings (Liu et al., 2023b) [SWE-bench, p.6-7].

- Supporting evidence comes from the **oracle-collapsed** ablation: when oracle files are kept but irrelevant code within them is collapsed (keeping only ±15 lines around the actual edit), performance *improves* — "GPT-4 jumping from 1.3% to 3.4% and Claude 2 from 4.8% to 5.9%" [SWE-bench, p.6-7], confirming that reducing extraneous context (even while keeping the same files) helps models localize the fix.

- The oracle setting overall (which gives less but more targeted context) outperforms BM25: Claude 2 resolves 4.80% under oracle retrieval [SWE-bench, p.26-27] versus its best BM25 result of 1.96% [SWE-bench, p.5-6], even though oracle retrieval provides far fewer total files than the larger BM25 limits.

**Summary**: The evidence does not show that simply giving the model more context (more retrieved files/tokens) improves performance — on the contrary, Tables 2 and the oracle-collapsed results indicate that *less, more targeted* context (oracle files, or oracle files with irrelevant surrounding code collapsed) yields better results than larger BM25 windows, because models are "ineffective at localizing problematic code" amid excess context [SWE-bench, p.6-7].

**Retrieved:** SWE-bench p.5-6 (0.83); SWE-bench p.26-27 (0.79); SWE-bench p.7-8 (0.79); SWE-bench p.5-6 (0.77); SWE-bench p.25-26 (0.76); SWE-bench p.11-12 (0.75); SWE-bench p.6-7 (0.75); SWE-bench p.24 (0.74); SWE-bench p.1 (0.74); SWE-bench p.1-2 (0.73); SWE-bench p.3-4 (0.73); SWE-bench p.9-11 (0.73); SWE-bench p.4-5 (0.73); FIRE-Bench p.4 (0.72); DailyOracle p.10 (0.71); SWE-bench p.26-27 (0.71); SWE-bench p.30-31 (0.71); SWE-bench p.3 (0.71); DailyOracle p.17-19 (0.70); SWE-bench p.51-52 (0.70) | gold page hit: 1.00
*17.8 s*

## Q45 (text-only, cross-paper, medium, answerable: yes)

**Question.** BYOL reports that its accuracy stays stable over a wide range of batch sizes. What does BYOL say causes the drop at smaller batch sizes, and where does the Batch Normalization paper say the statistics used for normalization come from during training?

**Reference answer.** BYOL (Figure 3a, batch sizes 128 to 4096): BYOL's performance remains stable from 256 to 4096 and only drops for smaller values 'due to batch normalization layers in the encoder'; a footnote says the only dependency on batch size in its training pipeline sits within the batch normalization layers. SimCLR, by contrast, deteriorates rapidly as the batch size falls, likely because there are fewer negative examples. BatchNorm paper: because training uses mini-batches, each mini-batch produces estimates of the mean and variance of each activation, and these statistics are used for the normalization and can fully participate in the gradient backpropagation. So during training a batch-normalized layer normalizes each example with statistics estimated from its mini-batch, which is where BYOL locates its batch-size dependence. Neither paper analyses why small batches hurt: BYOL does not explain the drop beyond naming the BN layers, and the BatchNorm paper does not discuss small-batch performance or BYOL, so the link is an inference from the two papers rather than a claim either makes.

**System answer.** **BYOL on the batch-size drop:** BYOL's performance "remains stable over a wide range of batch sizes from 256 to 4096, and only drops for smaller values due to batch normalization layers in the encoder" [BYOL, p.7-8]. This is reiterated in a footnote: "The only dependency on batch size in our training pipeline sits within the batch normalization layers" [BYOL, p.8-9]. The appendix attributes the specific drop at batch size 64 similarly: "the drop in performance at batch size 64 ... is mainly related to the ill behaviour of batch normalization at low batch sizes" [BYOL, p.25-26].

**BatchNorm paper on the source of normalization statistics during training:** During training, Batch Normalization computes statistics from the current mini-batch. Specifically, the paper defines:

μ_BN(x) = (1/B) Σ xᵢ (the mini-batch mean)
σ_BN(x) = sqrt[(1/B) Σ xᵢ² − μ_BN(x)²] (the mini-batch standard deviation)

as given in the BYOL paper's reproduction of the BN formulas [BYOL, p.29-30], consistent with the BatchNorm paper's own description that "for a mini-batch of size m... we use the effective mini-batch" to compute the normalization statistics [BatchNorm, p.5]. More generally, the BatchNorm paper states that training proceeds using mini-batches, and "Batch Normalization" normalizes each layer's inputs using statistics computed over that mini-batch, i.e., "we backpropagate the gradients through the normalization parameters" for "each mini-batch" [BatchNorm, p.8]. At inference time, by contrast, the paper notes that normalization is instead "deterministic ... [and] does not depend on the mini-batch" [BatchNorm, p.8], implying that during training the statistics come directly from the current mini-batch (as opposed to a fixed/population estimate used at inference).

**Retrieved:** BYOL p.29-30 (0.80); BYOL p.7-8 (0.79); BYOL p.25-26 (0.78); BatchNorm p.8 (0.78); BatchNorm p.5-6 (0.76); BYOL p.19-20 (0.76); BYOL p.9 (0.76); BYOL p.8-9 (0.75); BatchNorm p.5 (0.75); BYOL p.4-5 (0.75); BYOL p.5-6 (0.75); BYOL p.24-25 (0.74); BYOL p.6 (0.74); BYOL p.26-27 (0.74); BatchNorm p.6-7 (0.74); BYOL p.30-31 (0.74); BatchNorm p.1 (0.74); BYOL p.28-30 (0.74); BYOL p.5 (0.74); BYOL p.9-10 (0.74) | gold page hit: 0.67
*10.4 s*
