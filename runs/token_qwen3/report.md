# Report: runs/token_qwen3

35 questions, 0 errors, mean latency 20.3 s.

| Source type | Retrieval page hit | SQL value overlap | Answers with abstention wording |
|---|---|---|---|
| text-only | 0.64 (n=21) | - | 13 of 21 |
| table-only | - | 0.71 (n=7) | 0 of 7 |
| text+table | 0.62 (n=7) | 0.75 (n=7) | 1 of 7 |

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

**System answer.** ## Difference between plain and residual 18/34-layer networks

**Results (Table 2, top-1 error, 10-crop testing):**
- 18 layers: plain = 27.94%, ResNet = 27.88%
- 34 layers: plain = 28.54%, ResNet = 25.03%

So for the **plain networks**, going from 18 to 34 layers made performance *worse* (27.94% → 28.54%). The authors state: "the 34-layer plain net has higher training error throughout the whole training procedure, even though the solution space of the 18-layer plain network is a subspace of that of the 34-layer one" [ResNet, p.5].

For the **residual networks**, "the situation is reversed with residual learning – the 34-layer ResNet is better than the 18-layer ResNet (by 2.8%). More importantly, the 34-layer ResNet exhibits considerably lower training error and is generalizable to the validation data" [ResNet, p.5-6]. Also, "compared to its plain counterpart, the 34-layer ResNet reduces the top-1 error by 3.5%" [ResNet, p.5-6] — calculation: 28.54% − 25.03% = 3.51% ≈ 3.5%.

Both the plain and residual 18/34-layer models in this first comparison have identical depth and width, with option A (zero-padding, parameter-free) shortcuts added for the ResNet, so the only structural difference is the presence of these identity shortcuts [ResNet, p.5].

## Why the authors argue it's not a vanishing-gradient problem

The paper gives three pieces of reasoning [ResNet, p.5]:

1. **BN ensures healthy signal propagation:** "These plain networks are trained with BN [16], which ensures forward propagated signals to have non-zero variances. We also verify that the backward propagated gradients exhibit healthy norms with BN. So neither forward nor backward signals vanish."

2. **The deep plain net still achieves competitive accuracy:** "the 34-layer plain net is still able to achieve competitive accuracy (Table 3), suggesting that the solver works to some extent."

3. **More training iterations don't fix it:** "We have experimented with more training iterations (3×) and still observed the degradation problem, suggesting that this problem cannot be feasibly addressed by simply using more iterations" (footnote 3, [ResNet, p.5]).

Instead, the authors **conjecture** that "the deep plain nets may have exponentially low convergence rates, which impact the reducing of the training error," and note that "the reason for such optimization difficulties will be studied in the future" [ResNet, p.5] — i.e., the evidence provided only rules out vanishing gradients as the cause and offers a tentative hypothesis (slow convergence), without a definitive explanation.

**Retrieved:** ResNet p.5 (0.83); ResNet p.3-4 (0.74); ResNet p.7-8 (0.71); ResNet p.4 (0.71); ResNet p.5-6 (0.67) | gold page hit: 1.00
*14.4 s*

## Q02 (text-only, factual, medium, answerable: yes)

**Question.** In BabyCL's main results (Table 1), how do the Labeled-S 4AFC accuracies of BabyCL (k = 4 and k = 8) compare with the offline CVCL upper bound and with the one-pass and compute-matched streaming baselines, and what do the authors conclude from the compute-matched baseline?

**Reference answer.** Table 1 (4AFC, Labeled-S, mean +/- CI): offline CVCL (i.i.d., 400 epochs, upper bound) 57.31 +/- 1.13; one-pass CVCL (naive streaming) 27.52 +/- 3.12; CL-CVCL (compute-matched) 36.41 +/- 2.31; BabyCL with k=4 41.08 +/- 1.79 and with k=8 43.38 +/- 1.47. Both BabyCL settings beat both streaming baselines (k=8 is 15.86 points above one-pass CVCL and 6.97 above CL-CVCL), k=8 is 2.30 above k=4, and both remain below the offline upper bound (k=8 by 13.93 points). The authors conclude that BabyCL substantially closes but does not match the gap to offline training, and because CL-CVCL is matched in optimization work to BabyCL's gradient budget (at k=8), BabyCL's advantage 'cannot be explained by gradient count alone'.

**System answer.** ## BabyCL Table 1 Results (Labeled‑S 4AFC)

**Offline CVCL (upper bound).** Trained on i.i.d. shuffled data for 400 epochs, Offline CVCL reaches **57.45%** [BabyCL, p.6‑7], with a final mean of **57.31 ± 1.13%** reported in the corresponding table row [BabyCL, p.5‑6] (inferred as the truncated first row of Table 1, consistent with the 57.45% figure cited in the main text).

**One‑pass CVCL (naive streaming, no replay).** This baseline "collapses to **25.68%**" [BabyCL, p.6‑7], with a final mean of **27.52 ± 3.12%** [BabyCL, p.5‑6]. The authors state this "confirm[s] that a training recipe designed for i.i.d. data does not transfer to streaming" [BabyCL, p.6‑7].

**CL‑CVCL (compute‑matched streaming + replay).** This baseline streams data in temporal order with replay calibrated to match BabyCL's gradient budget at k = 8 ("approximately 6× revisitation per item"). It reaches only **35.32%** [BabyCL, p.6‑7], with a final mean of **36.41 ± 2.31%** [BabyCL, p.5‑6] — "well below BabyCL at 44.46% (k = 8)" [BabyCL, p.6‑7].

**BabyCL.**
- k = 4: final mean **41.08 ± 1.79%** [BabyCL, p.5‑6]
- k = 8 (default): **44.46%** [BabyCL, p.6‑7], final mean **43.38 ± 1.47%** [BabyCL, p.5‑6]

So the ordering from lowest to highest is: One‑pass CVCL (25.68%) < CL‑CVCL (35.32%) < BabyCL k=4 (final mean 41.08%) < BabyCL k=8 (44.46%) < Offline CVCL (57.45%).

Numerically:
- BabyCL (k=8) exceeds CL‑CVCL by 44.46 − 35.32 = **9.14 percentage points** at the best‑accuracy level.
- Increasing BabyCL's insertion‑time resampling from k=4 to k=8 "yields a further 2.6‑point gain" [BabyCL, p.6‑7] (using final‑mean values, 43.38 − 41.08 = 2.30 points, consistent in direction).
- "BabyCL substantially closes the gap to offline CVCL (57.45%) but does not match it" [BabyCL, p.6‑7].

## Conclusion from the compute‑matched (CL‑CVCL) comparison

Because CL‑CVCL is explicitly matched to BabyCL's optimization/gradient budget at k=8, the authors argue that **the performance gap cannot be explained by gradient count alone**: "it reflects the benefit of organizing the stream through event segmentation and of combining visual self‑supervision with cross‑modal grounding" [BabyCL, p.6‑7]. In other words, BabyCL's continual‑learning machinery (segmentation + dual replay + combined visual/multimodal losses) — not simply more training updates — drives its advantage over naive and compute‑matched streaming baselines, while still leaving an "honest" residual gap to the fully offline, multi‑epoch i.i.d. upper bound [BabyCL, p.6‑7].

The evidence does **not** specify the exact Best‑accuracy value for BabyCL at k=4 in Table 1 (only its final mean ± CI of 41.08 ± 1.79% is given) [BabyCL, p.5‑6], so a precise k=4-vs-k=8 "Best" comparison cannot be fully reconstructed from the passages provided.

**Retrieved:** BabyCL p.6-7 (0.75); BabyCL p.5-6 (0.71); BabyCL p.10-12 (0.67); BabyCL p.14-15 (0.66); BabyCL p.7-8 (0.61) | gold page hit: 1.00
*28.7 s*

## Q03 (text-only, factual, medium, answerable: yes)

**Question.** How does I-JEPA sample its target and context blocks (number of target blocks, scale and aspect-ratio ranges), and where in the pipeline are the target blocks 'masked'?

**Reference answer.** I-JEPA typically samples M = 4 target blocks, each with random aspect ratio in (0.75, 1.5) and random scale in (0.15, 0.2). The context is a single block with scale in (0.85, 1.0) and unit aspect ratio, from which any region overlapping the targets is removed so the prediction task is non-trivial. The target blocks are obtained by masking the output of the target encoder, not its input, which the paper calls crucial for high-semantic-level targets. The loss is the average L2 distance between predicted and target patch-level representations, and the target encoder is an exponential moving average of the context encoder.

**System answer.** **Target blocks:**
- I-JEPA samples **M = 4** target blocks (typically) from the target representations [I-JEPA, p.3-4].
- Each block is sampled with a random **aspect ratio in the range (0.75, 1.5)** and a random **scale in the range (0.15, 0.2)** [I-JEPA, p.3-4].
- These blocks may be **possibly overlapping** with each other [I-JEPA, p.3-4].

**Context block:**
- A **single** context block x is sampled with a random **scale in the range (0.85, 1.0)** and a **unit aspect ratio** [I-JEPA, p.3-4].
- Since target and context blocks are sampled independently, any regions of the context block that overlap with the sampled target blocks are **removed**, ensuring a non-trivial prediction task [I-JEPA, p.3-4].

**Where target blocks are "masked":**
- The target blocks are obtained by masking the **output of the target-encoder**, not the input image. That is, the full (unmasked) image y is first passed through the target-encoder f̄θ to get patch-level representations sy = {sy1, …, syN}, and only afterward are M blocks Bi selected from this output representation to form the targets sy(i) = {syj}j∈Bi [I-JEPA, p.3-4].
- The paper explicitly states: "Note that the target blocks are obtained by masking the output of the target-encoder, not the input. This distinction is crucial to ensure target representations of a high semantic level" [I-JEPA, p.3-4].
- This design choice is validated by an ablation: masking the output (vs. the input) of the target-encoder during pretraining of a ViT-H/16 for 300 epochs raises Top-1 linear-probe accuracy on 1% ImageNet-1K from 56.1% (input masking) to 67.3% (output masking) [I-JEPA, p.14-15, Table 11].

The context block, by contrast, **is** masked at the input level: the masked context block x (with overlapping target regions removed) is fed through the context encoder fθ [I-JEPA, p.3-4].

**Retrieved:** I-JEPA p.3-4 (0.80); I-JEPA p.13-14 (0.74); I-JEPA p.8-9 (0.74); I-JEPA p.7-8 (0.70); I-JEPA p.14-15 (0.69) | gold page hit: 1.00
*10.7 s*

## Q04 (text-only, factual, easy, answerable: yes)

**Question.** How are Daily Oracle's question-answer pairs generated and filtered, and how many True/False and multiple-choice questions are in the subset analysed in the paper?

**Reference answer.** The analysed subset has 16,783 True/False and 14,727 multiple-choice questions generated from daily news articles from January 2020 to December 2024. Each day six articles are selected (three random, three from hot topics) and an LLM generates two TF and two MC pairs per article with few-shot prompting. Construction has four steps: article summary (focused on new events so the publication date can be the resolution date), QA generation, misleading-choice generation for MC, and QA filtering. In filtering, an LLM scores seven principles from 0 to 2 points each and only questions with at least 13 points are kept.

**System answer.** ## Generation and Filtering Process

Daily Oracle's QA pairs are constructed via an **LLM-based four-step pipeline** [DailyOracle, p.4]:

1. **Question Generation**: For True/False (TF) questions, the LLM generates a pair of questions from a news article — one with a "Yes" answer and one with a "No" answer [DailyOracle, p.4].
2. **Misleading Choices Generation**: For Multiple Choice (MC) questions, the LLM is given the article, its publishing date, and the TF-style QA pair, and generates three misleading choices to accompany the correct answer [DailyOracle, p.4].
3. **QA Filtering**: The LLM checks each candidate question against **seven quality principles**: correctness of answers, non-answerability before the publication date, absence of information leakage, objectivity, inclusion of a clear temporal element, public interest, and non-obviousness of the answer. Each principle is scored 0, 1, or 2 points, and only questions scoring **at least 13 points total** are retained [DailyOracle, p.4].

**Models used**: GPT-3.5 or GPT-4o-mini are used for the generation and filtering steps, while GPT-4 or GPT-4o are used for the misleading-choice generation and filtering steps "to ensure high data quality" — specifically GPT-3.5/GPT-4 were used until September 2024, after which the pipeline switched to GPT-4o-mini/GPT-4o for being "more cost-effective and more powerful" [DailyOracle, p.4].

## Dataset Size

The subset used for the paper's analysis contains:
- **16,783 TF questions**
- **14,727 MC questions**

covering news from **January 2020 to December 2024**, averaging **17.2 questions per day** [DailyOracle, p.3; p.4].

*Note*: Table 1 in the paper lists a combined total of **31,510** questions for Daily Oracle [DailyOracle, p.3], which is consistent with 16,783 + 14,727 = 31,510.

**Retrieved:** DailyOracle p.3 (0.71); DailyOracle p.4 (0.71); DailyOracle p.4-5 (0.66); DailyOracle p.2-3 (0.65); DailyOracle p.17-19 (0.63) | gold page hit: 1.00
*10.6 s*

## Q06 (text-only, conceptual, medium, answerable: yes)

**Question.** What three desiderata do the Transformer authors use to motivate self-attention over recurrent and convolutional layers, how does a self-attention layer compare on each, and when is it cheaper per layer than a recurrent layer?

**Reference answer.** The desiderata are (1) total computational complexity per layer, (2) the amount of computation that can be parallelised (minimum number of sequential operations) and (3) the path length between long-range dependencies. Per Table 1, self-attention has O(n^2*d) complexity per layer, O(1) sequential operations and O(1) maximum path length; recurrent layers have O(n*d^2), O(n) and O(n); convolutional layers have O(k*n*d^2), O(1) and O(log_k n). Self-attention is faster than a recurrent layer when the sequence length n is smaller than the representation dimensionality d, which is typical for sentence representations in machine translation. For very long sequences the authors suggest restricting attention to a neighbourhood of size r (path length O(n/r)) but leave this to future work.

**System answer.** ## The Three Desiderata

The authors state: "Motivating our use of self-attention we consider three desiderata" [Transformer, p.6-7]:

1. **Total computational complexity per layer**
2. **The amount of computation that can be parallelized**, "as measured by the minimum number of sequential operations required" [Transformer, p.6-7]
3. **The path length between long-range dependencies in the network** — "One key factor affecting the ability to learn such dependencies is the length of the paths forward and backward signals have to traverse in the network. The shorter these paths between any combination of positions in the input and output sequences, the easier it is to learn long-range dependencies" [Transformer, p.6-7]

## Comparison: Self-Attention vs. Recurrent Layers

**Parallelization / sequential operations:**
"a self-attention layer connects all positions with a constant number of sequentially executed operations, whereas a recurrent layer requires O(n) sequential operations" [Transformer, p.6-7].
- Self-attention: O(1) sequential operations
- Recurrent: O(n) sequential operations

**Path length:**
A self-attention layer "connects all positions" directly, implying a maximum path length of O(1) between any two positions, whereas the recurrent layer's sequential structure implies longer paths (not explicitly numbered in the passages, but the text frames self-attention as advantageous for learning long-range dependencies via shorter paths) [Transformer, p.6-7].

**Computational complexity per layer:**
The passage does not give explicit Big-O complexity formulas for self-attention and recurrent layers in the retrieved text (the complexity column of "Table 1" is referenced but its contents are not shown in the passages). However, the text does state the condition under which self-attention is faster:

> "In terms of computational complexity, self-attention layers are faster than recurrent layers when the sequence length n is smaller than the representation dimensionality d, which is most often the case with sentence representations used by state-of-the-art models in machine translations, such as word-piece [38] and byte-pair [31] representations." [Transformer, p.6-7]

## When Is Self-Attention Cheaper Per Layer?

Self-attention is cheaper per layer than a recurrent layer **when n < d**, i.e., when the sequence length n is smaller than the representation dimensionality d — a condition the authors say "is most often the case" for sentence representations in state-of-the-art machine translation models (e.g., using word-piece or byte-pair tokenization) [Transformer, p.6-7].

## Note on Convolutional Layers (additional context from the same comparison)

Though not asked directly, the passages also compare convolution: a single convolutional layer with kernel width k < n does not connect all positions, requiring a stack of O(n/k) layers (contiguous kernels) or O(log_k(n)) layers (dilated convolutions) to do so, and convolutional layers are "generally more expensive than recurrent layers, by a factor of k" [Transformer, p.7-8]. Separable convolutions reduce complexity to O(k·n·d + n·d²), which even at k=n equals the complexity of a self-attention layer combined with a point-wise feed-forward layer — "the approach we take in our model" [Transformer, p.7-8].

**Evidence gap:** The specific Big-O complexity expressions for self-attention (O(n²·d)) and recurrent layers (O(n·d²)) that are typically summarized in "Table 1" are referenced in the text but not reproduced in the provided passages, so I cannot cite exact complexity formulas beyond the n-vs-d comparison explicitly stated above.

**Retrieved:** Transformer p.2-3 (0.74); Transformer p.1-2 (0.72); Transformer p.6-7 (0.70); Transformer p.7-8 (0.68); Transformer p.10 (0.67) | gold page hit: 1.00
*14.6 s*

## Q07 (text-only, conceptual, hard, answerable: yes)

**Question.** BYOL trains without negative pairs. What mechanisms does the paper credit with preventing representation collapse, and what do its ablations show about them?

**Reference answer.** BYOL trains an online network (encoder, projector, predictor) to predict the projection of a second augmented view produced by a target network whose weights are an exponential moving average of the online weights; the loss gradient is not propagated into the target (stop-gradient) and the predictor exists only on the online branch. The authors hypothesise that the combination of the predictor and the slow-moving-average target avoids collapse, but they state the dynamics still admit undesirable equilibria that they did not observe in experiments. In the ablation (Table 5b), the only variant that performs well without negatives is BYOL with both a target network and a predictor; the representation collapses when either is removed. They also found that the target network can be removed without collapse if the predictor is kept near-optimal (e.g., higher predictor learning rate), suggesting that keeping the predictor near-optimal may be one role of the target network.

**System answer.** ## Mechanisms credited with preventing collapse

**1. The predictor combined with the target network (the core architecture)**

BYOL's two-network setup — an online network with an added predictor, and a target network updated via exponential moving average (EMA) — is the central anti-collapse design. The paper states that "the representation does collapse when either is removed" (predictor or target network) [BYOL, p.9-10]. The predictor's role is to keep the regression target non-trivial, and the target network provides a stable, slowly-changing version of the online network to predict against rather than predicting itself directly [BYOL, p.3].

**2. Near-optimality of the predictor is the deeper mechanism**

The paper argues that when the predictor $q_\theta$ is (near-)optimal, i.e. $q^\star(z_\theta) = \mathbb{E}[z'_\xi \mid z_\theta]$, BYOL's updates follow in expectation the gradient of the expected conditional variance:
$$\nabla_\theta \mathbb{E}\big[\|q^\star(z_\theta)-z'_\xi\|_2^2\big] = \nabla_\theta \mathbb{E}\Big[\sum_i \mathrm{Var}(z'_{\xi,i}\mid z_\theta)\Big]$$
[BYOL, p.4-5]. Using the fact that for any random variables, conditioning on more information cannot increase variance ($\mathrm{Var}(X\mid Y,Z)\le \mathrm{Var}(X\mid Y)$), the authors argue the undesirable (collapsed) equilibria are unstable, since additional variability induced by the online network's stochastic augmentation would otherwise reduce this variance term [BYOL, p.4-5].

**3. The slow-moving target network (EMA) as a stabilizer**

Even independent of the predictor, the target network's EMA update provides a stabilizing effect. The paper notes that "simply adding a target network to SimCLR already improves performance (+1.6 points)," attributing this to "mere stabilization effect, even when using the same number of negative examples" [BYOL, p.9-10].

## What the ablations show

- **Removing predictor or target network → collapse.** Table 5b (referenced) shows the representation collapses when either component is removed [BYOL, p.9-10].
- **Removing the predictor (keeping target network) recreates an unsupervised Mean Teacher variant, which collapses** (Row 7 of Table 5), "which suggests that the additional predictor is critical to prevent collapse in an unsupervised scenario" [BYOL, p.9-10].
- **Target network can be removed without collapse if the predictor is made near-optimal**, via either:
  - (i) an optimal linear predictor obtained by linear regression on the current batch before backpropagating → 52.5% top-1 accuracy, or
  - (ii) increasing the predictor's learning rate → 66.5% top-1 accuracy
  [BYOL, p.9-10].
- **By contrast, increasing learning rates of both projector and predictor together (still without a target network) yields poor results (≈25% top-1)** [BYOL, p.9-10], showing that it is specifically predictor near-optimality, not just faster learning overall, that matters.
- These results lead the authors to conclude: "keeping the predictor near-optimal at all times is important to preventing collapse, which may be one of the roles of BYOL's target network" [BYOL, p.9-10/p.10-11].
- **Negative pairs are not required for high performance**: adding negative pairs to BYOL's loss without re-tuning the temperature hurts performance, but with proper temperature tuning, performance can be matched — indicating negative pairs are not the mechanism preventing collapse in BYOL, merely an alternative/compatible one in other methods [BYOL, p.9-10].

## Caveat from the evidence

The paper is explicit that this is a hypothesis rather than a proof of convergence: "There is therefore no a priori reason why BYOL's parameters would converge to a minimum of $L^{BYOL}_{\theta,\xi}$... we did not observe convergence to such [collapsed] equilibria in our experiments" [BYOL, p.4-5]. So the ablations are described as supporting evidence/intuition, not formal guarantees against collapse.

**Retrieved:** BYOL p.9-10 (0.73); BYOL p.3 (0.72); BYOL p.10-11 (0.70); BYOL p.4-5 (0.68); BYOL p.1 (0.67) | gold page hit: 0.80
*18.3 s*

## Q08 (text-only, conceptual, medium, answerable: yes)

**Question.** What evidence does the Batch Normalization paper give that batch normalization reduces internal covariate shift, how large is the training speed-up it reports on ImageNet (and what else was changed besides adding BN), and what does the paper itself say it has not established?

**Reference answer.** The paper defines internal covariate shift as the change in the distribution of network activations due to the change in network parameters during training. Its direct evidence is a small MNIST experiment (three sigmoid hidden layers): the input distribution to a typical sigmoid unit is much more stable with BN and the BN network has higher test accuracy (Fig. 1). On ImageNet the evidence is indirect, through the speed and accuracy of BN-Inception variants: BN-Baseline matches Inception's 72.2% in 13.3M steps versus 31.0M, BN-x5 needs 2.1M steps (stated as 14 times fewer), BN-x30 reaches 74.8%, and BN-x5-Sigmoid reaches 69.8% while Inception with sigmoid never beats 1/1000 accuracy. The BN-x5/x30 speed-ups combine BN with other changes (a 5x or 30x larger initial learning rate, Dropout removed, L2 weight cut 5x, learning rate decayed 6x faster, Local Response Normalization removed, more thorough shuffling, fewer photometric distortions), so they are not an isolated measure of BN. The paper frames the mechanism as an expectation and conjecture: it 'expects' fixed input distributions to speed training, 'conjectures' that BN may bring layer Jacobian singular values close to 1, and says the precise effect of BN on gradient propagation remains an area of further study.

**System answer.** ## Evidence that BN reduces internal covariate shift

The paper's main empirical demonstration is the MNIST experiment in Section 4.1. Using a simple network (28×28 input, 3 fully-connected sigmoid hidden layers of 100 units, 10-way softmax output), trained for 50,000 steps with mini-batches of 60, they compared a baseline network to one with BN added at each hidden layer [BatchNorm, p.5-6].

They examined the distribution of inputs to a typical sigmoid unit in the last hidden layer over the course of training, plotting the {15th, 50th, 85th} percentiles:
- "The distributions in the original network change significantly over time, both in their mean and the variance, which complicates the training of the subsequent layers. In contrast, the distributions in the batch-normalized network are much more stable as training progresses, which aids the training." [BatchNorm, p.6]

This is shown in Figure 1(b,c), captioned: "Batch Normalization makes the distribution more stable and reduces the internal covariate shift" [BatchNorm, p.5-6]. Alongside this, Figure 1(a) shows the BN network achieving higher test accuracy faster than the baseline [BatchNorm, p.5-6].

So the evidence is qualitative/visual (stability of percentile plots over training) plus a correlated improvement in test accuracy — not a direct quantitative metric of "covariate shift" itself.

## Training speed-up on ImageNet and accompanying changes

The paper reports: "Merely adding Batch Normalization to a state-of-the-art image classification model yields a substantial speedup in training. By further increasing the learning rates, removing Dropout, and applying other modifications afforded by Batch Normalization, we reach the previous state of the art with only a small fraction of training steps – and then beat the state of the art in single-network image classification." [BatchNorm, p.8]

Quantitatively, the abstract states: "Applied to a state-of-the-art image classification model, Batch Normalization achieves the same accuracy with 14 times fewer training steps" [BatchNorm, p.1]. (Note: the Conclusion/p.8 passage gives a different figure — "match its performance using only 7% of the training steps" [BatchNorm, p.2] — which is roughly consistent, since 1/7% ≈ 14×.)

Besides simply adding BN, the additional changes made to get the full speed-up (described in Section 4.2.1) were:
- **Increase learning rate** — enabled by BN's beneficial effect on gradient flow [BatchNorm, p.6].
- **Remove Dropout** — since "Batch Normalization fulfills some of the same goals as Dropout. Removing Dropout from Modified BN-Inception speeds up training, without increasing overfitting." [BatchNorm, p.6]
- **Reduce the L2 weight regularization** (the passage is cut off here, listing this as a third change) [BatchNorm, p.6]

The experiments were done on a modified Inception network (5×5 convolutions replaced by two consecutive 3×3 convolutional layers, up to 128 filters), containing 13.6·10⁶ parameters, trained with SGD + momentum, mini-batch size 32, on a large-scale distributed architecture [BatchNorm, p.5-6].

## What the paper says it has not established

The paper is explicit about the limits of its own analysis in Section 3.3: "the transformation is not linear, and the normalized values are not guaranteed to be Gaussian nor independent, but we nevertheless expect Batch Normalization to help make gradient propagation better behaved. **The precise effect of Batch Normalization on gradient propagation remains an area of further study.**" [BatchNorm, p.5-6]

It also states in the Conclusion that future work includes testing BN on Recurrent Neural Networks, "which would allow us to more thoroughly test the hypothesis that normalization improves gradient propagation (Sec. 3.3)" — implying this hypothesis is not yet thoroughly tested in the current paper [BatchNorm, p.8]. Additionally, they note they have "not explored the full range of possibilities that Batch Normalization potentially enables," including whether it aids domain adaptation, and call for "further theoretical analysis of the algorithm" [BatchNorm, p.8].

**Summary of what the evidence does and does not show:** The paper demonstrates (via the MNIST percentile plots) that BN keeps layer-input distributions more stable during training, and it labels this as a reduction in internal covariate shift, correlating it with faster/higher test accuracy. However, it does not provide a direct, mechanistic proof that this stability reduction causes the training speed-up, explicitly flagging the effect on gradient propagation as unresolved and reserving deeper theoretical and RNN-based validation for future work.

**Retrieved:** BatchNorm p.5-6 (0.76); BatchNorm p.1 (0.75); BatchNorm p.2 (0.73); BatchNorm p.8 (0.72); BatchNorm p.6 (0.71) | gold page hit: 0.75
*18.9 s*

## Q09 (text-only, conceptual, hard, answerable: yes)

**Question.** According to the Temporal Straightening paper, why should reducing the curvature of latent trajectories make gradient-based planning easier, and do the paper's experiments generally show planning improving when the curvature regularizer is used?

**Reference answer.** Explanation (the main part). Planning minimises a Euclidean goal cost in latent space, and when latent trajectories are highly curved, straight-line distance misrepresents the geodesic distance along feasible transitions. A curvature regulariser (it penalises the angle between consecutive latent velocity vectors, i.e. maximises their cosine similarity, while a JEPA-style predictor is trained with stop-gradient on the target) straightens trajectories, which makes Euclidean latent distance a better proxy for geodesic distance and improves the conditioning of the planning objective. The theory covers linear latent dynamics: epsilon-straight transitions control the condition number of the planning Hessian, so gradient descent converges linearly at a rate set by the condition number; guarantees for nonlinear predictors are left to future work. As an illustration, the loss landscape is closer to convex after straightening (Figure 4). Experiments (general trend only). Yes: the paper reports open-loop planning success improving by 20-60% and MPC by 20-30% with a simple gradient-based planner, and says it observes a significant improvement across all models and environments. The improvement is not uniform in Table 1 (for example a from-scratch ResNet 1x384 on PointMaze-UMaze falls from 82.00 to 52.00 open-loop), so 'generally' is the right strength, in simulated goal-reaching tasks.

**System answer.** ## Why reducing curvature should ease gradient-based planning

The paper's core argument is that temporal straightening makes the Euclidean distance in latent space a better proxy for the true geodesic distance along feasible trajectories, which in turn improves the conditioning of the planning objective:

- "We show that reducing curvature this way makes the Euclidean distance in latent space a better proxy for the geodesic distance and improves the conditioning of the planning objective." [TemporalStraightening, p.1]
- The straightening objective works by minimizing the negative cosine similarity between successive latent transitions (i.e., minimizing curvature): `Lcurv = 1 − C` [TemporalStraightening, p.4], combined with the prediction loss in `Ltotal = Lpred + λLcurv` [TemporalStraightening, p.4].
- With straighter trajectories, the standard planning formulation—minimizing a simple Euclidean terminal cost `L(a) = ‖zK − zg‖²₂` where `zK = Φ(a)` [TemporalStraightening, p.4]—becomes a better-posed (closer to convex) optimization problem. The paper visualizes this directly: in the "Action-Space Loss Landscape" figure, the loss surface over actions is "closer to being convex after straightening" compared to using raw DINOv2 features [TemporalStraightening, p.4].
- The paper also states it formally proves this convergence benefit: "We prove that reducing curvature improves convergence of gradient-based planners" [TemporalStraightening, p.2], and frames Section 4 as "a theoretical analysis on the effect of straightening in the case of a linear dynamical system" showing "straightened latent dynamics lead to better convergence in gradient-based planning" [TemporalStraightening, p.4].

In short: curved latent trajectories mean Euclidean distance is a poor stand-in for the actual distance-to-goal along the dynamics manifold, which distorts/ill-conditions the gradient-based planning objective; straightening trajectories aligns these two notions of distance, making the loss landscape better conditioned (more convex-like) and thus easier for gradient-based optimizers to navigate.

## Do the experiments show planning improving with the curvature regularizer?

Yes, generally. The paper reports:

- A summary claim: "open-loop planning success improves by 20–60% and MPC by 20–30% with a simple gradient-based planner" [TemporalStraightening, p.2].
- In the planning results table (Section 5.3), comparing ResNet backbones without (✗) vs. with (✓) the straightening regularizer across the four reported task metrics:
  - Without regularizer: 13.33 ± 3.77, 29.33 ± 9.43, 14.67 ± 6.80, 48.00 ± 9.80
  - With regularizer: 10.67 ± 4.99, 33.33 ± 4.99, 76.00 ± 6.53, 98.67 ± 1.89 [TemporalStraightening, p.9-10]

  So three of the four metrics increase substantially with the regularizer (29.33→33.33, 14.67→76.00, 48.00→98.67), while one metric slightly decreases (13.33→10.67). This is consistent with "generally" improving rather than uniformly improving every single metric.
- A second combined-planning-cost configuration (`Lplan = Lspatial + 0.1·Lagg`) also shows high success rates with the regularizer applied (e.g., up to 98.67 ± 1.15 for ResNet with ✓) [TemporalStraightening, p.9-10], though the passage does not provide a corresponding ✗ (no-regularizer) row for this exact configuration to compare directly.

**Caveat from the evidence itself:** The authors note a limitation — their symmetric Euclidean goal cost "may be sub-optimal under asymmetric or irreversible dynamics," and while the curvature regularizer straightens observed transitions, it "does not itself assume reversibility," suggesting such settings "may require directional planning costs such as quasimetrics" [TemporalStraightening, p.9-10]. This indicates the authors acknowledge the straightening benefit may not generalize to all dynamics settings, even though the reported experiments show strong aggregate gains.

**Retrieved:** TemporalStraightening p.9-10 (0.80); TemporalStraightening p.1 (0.77); TemporalStraightening p.4 (0.77); TemporalStraightening p.2 (0.76); TemporalStraightening p.2-3 (0.75) | gold page hit: 0.57
*17.1 s*

## Q11 (text-only, cross-paper, medium, answerable: yes)

**Question.** ViT says it follows the original Transformer 'as closely as possible'. Which parts of the Transformer encoder does ViT keep, and how does its encoder differ from the one in 'Attention Is All You Need' (input handling, position information, normalisation placement, feed-forward activation)?

**Reference answer.** ViT keeps the Transformer encoder structure of alternating multi-head self-attention and position-wise MLP/feed-forward blocks with residual connections and layer normalisation, and uses the encoder only. Differences: (1) input - ViT splits an image into patches, linearly projects them and prepends a learnable [class] token, whereas the Transformer embeds discrete input tokens; (2) position information - ViT uses standard learnable 1D position embeddings, the Transformer uses fixed sinusoidal encodings (though it found learned embeddings nearly identical); (3) normalisation - the Transformer computes LayerNorm(x + Sublayer(x)) after the residual addition, while ViT applies layer norm before every block and residual connections after every block; (4) the feed-forward layer uses ReLU in the Transformer and GELU in ViT. The Transformer paper additionally has a decoder with encoder-decoder attention.

**System answer.** Based on the passages, here is what the evidence shows about ViT's encoder relative to the standard Transformer encoder.

## What ViT keeps from the standard Transformer encoder

ViT's Transformer encoder "consists of alternating layers of multiheaded self-attention (MSA...) and MLP blocks," with residual connections after every block [ViT, p.3-4]. This is the same basic macro-structure (stacked MSA + feed-forward blocks with residual connections) as the original Transformer encoder.

## Where ViT's encoder differs

**1. Input handling (patches, not tokens):**
Rather than a sequence of word tokens, ViT's input is formed by splitting the image into patches, flattening them, and mapping them "with a trainable linear projection" into patch embeddings [ViT, p.3-4]. It then "prepend[s] a learnable embedding to the sequence of embedded patches (z⁰₀ = x_class)," explicitly modeled on "BERT's [class] token," whose final-layer output serves as the image representation [ViT, p.3-4].

**2. Position information (learned, not the original scheme):**
"Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings" [ViT, p.3-4]. The appendix confirms this is an explicit learned design: an ablation compared no embedding, embeddings added once at the input, and embeddings added at the start of every layer (shared or not), finding "little to no difference between different ways of encoding positional information," though "the specific pattern of position embedding similarity learned by the network depends on the training hyperparameters" [ViT, p.18]. Separately, the paper shows the learned embeddings end up encoding 2D image topology (row/column structure, and sometimes a sinusoidal pattern for larger grids) [ViT, p.8-9].

**3. Normalisation placement:**
ViT states: "Layernorm (LN) is applied before every block, and residual connections after every block (Wang et al., 2019; Baevski & Auli, 2019)" [ViT, p.3-4], formalized as
z′_ℓ = MSA(LN(z_{ℓ−1})) + z_{ℓ−1}, z_ℓ = MLP(LN(z′_ℓ)) + z′_ℓ [ViT, p.3-4].
This is a pre-norm arrangement (LN before each sub-block), which the paper attributes to specific prior work (Wang et al., 2019; Baevski & Auli, 2019) rather than presenting it as the default/original scheme.

**4. Feed-forward activation:**
"The MLP contains two layers with a GELU non-linearity" [ViT, p.3-4].

## Caveat on the comparison

The provided passages are from the ViT and MAE papers only; none of the supplied passages are from "Attention Is All You Need" itself. So while the evidence clearly documents ViT's specific choices (learnable 1D position embeddings, pre-block LayerNorm, GELU activation, patch-based input with a class token), it does not directly quote or confirm the original Transformer's exact corresponding choices (e.g., sinusoidal fixed position encoding, post-block LayerNorm, ReLU activation). The citations ViT gives for its norm placement (Wang et al., 2019; Baevski & Auli, 2019) imply this is a deliberate deviation from a different (presumably the original) convention, but the passages do not state what that original convention was in detail.

**Retrieved:** ViT p.18-19 (0.72); ViT p.3-4 (0.69); ViT p.8-9 (0.65); ViT p.9-10 (0.65); MAE p.10-11 (0.64) | gold page hit: 0.50
*31.5 s*

## Q12 (text-only, cross-paper, hard, answerable: yes)

**Question.** MAE and I-JEPA both mask parts of an image and use a ViT encoder on the visible part. What does each method predict and with what loss, and what evidence does the I-JEPA paper give that predicting in representation space matters?

**Reference answer.** MAE reconstructs the pixel values of the masked patches with a lightweight decoder (mean squared error computed only on masked patches); the encoder sees only visible patches and normalised pixels work slightly better (Table 1d, ViT-L/16: 85.4 vs 84.9 fine-tuning, 73.9 vs 73.5 linear probing). I-JEPA is non-generative: a predictor (narrow ViT) predicts the representations of target blocks from a context block, the targets come from a target encoder that is an exponential moving average of the context encoder, and the loss is average L2 distance in representation space. In I-JEPA's own ablation (Table 7, ViT-L/16, linear probe on 1% of ImageNet labels), using target-encoder outputs gave 66.9 top-1 versus 40.7 when the loss was in pixel space, and the authors say they 'conjecture' representation-space loss is a crucial component. I-JEPA also reports about 7% slower iterations than MAE but roughly 5x fewer iterations to converge. Caveat: the pixel-space variant is I-JEPA's own ablation (different epochs: 500 vs 800), not the MAE paper's setup, and MAE does not test representation-space targets.

**System answer.** ## What each method predicts

**MAE:** Masks patches of an image and uses a ViT encoder on the visible patches; the stated comparison point in the I‑JEPA paper is explicitly "Methods without view data augmentations" where MAE is listed as a reconstruction‑based method that predicts in **pixel space**, in contrast to I‑JEPA's representation‑space predictions [I‑JEPA, p.5]. The ablation in Table 7 (discussed below) confirms this by using "Pixels" as the explicit alternative to I‑JEPA's representation‑space target, i.e. the pixel‑prediction variant mirrors the MAE‑style objective [I‑JEPA, p.8-9].

**I‑JEPA:** After masking, the context encoder processes only the visible (context) patches, and a predictor takes the context encoder's output plus positional mask tokens to predict the **representations** of target blocks — not pixels. Critically, the prediction targets are produced by a separate **target-encoder** operating on the full (unmasked) image, so "the loss is applied in representation space" rather than reconstructing pixels [I‑JEPA, p.7-8]. The paper states: "a crucial component of I‑JEPA is that the loss is computed entirely in representation space, thereby giving the target encoder the ability to produce abstract prediction targets, for which irrelevant pixel-level details are eliminated" [I‑JEPA, p.7-8].

## Evidence that predicting in representation space matters

The paper directly ablates this choice in **Table 7** ("Ablating targets"), comparing a ViT-L/16 I‑JEPA model trained with:
- **Target-Encoder Output** (representation-space loss), 500 epochs → **66.9** top‑1 (linear eval, ImageNet‑1% labels)
- **Pixels** (pixel-space loss, akin to MAE-style reconstruction), 800 epochs → **40.7** top‑1

[I‑JEPA, p.8-9]

That is a drop of 66.9 − 40.7 = **26.2 percentage points** in low-shot linear-probe accuracy when switching the target from representation space to pixel space — despite the pixel-space model being trained for *more* epochs (800 vs 500). The paper concludes: "the semantic level of the I‑JEPA representations degrades significantly when the loss is applied in pixel space, rather than representation space, highlighting the importance of the target-encoder during pretraining" [I‑JEPA, p.8-9], and reiterates: "predicting in pixel-space leads to a significant degradation in the linear probing performance" [I‑JEPA, p.7-8].

**Summary:** MAE masks patches, encodes the visible ones with a ViT, and predicts the raw pixels of the masked regions. I-JEPA masks patches similarly but predicts the *representations* of masked target blocks (produced by a target-encoder) rather than pixels. The I-JEPA paper's Table 7 ablation—showing a drop from 66.9% to 40.7% top‑1 when the prediction target is changed from representation-space to pixel-space—is the direct evidence that predicting in representation space is important for learning high-level semantic features [I‑JEPA, p.8-9].

**Retrieved:** I-JEPA p.8-9 (0.78); I-JEPA p.7-8 (0.77); I-JEPA p.6 (0.76); I-JEPA p.5 (0.75); I-JEPA p.15-16 (0.74) | gold page hit: 0.33
*16.5 s*

## Q13 (text-only, cross-paper, hard, answerable: yes)

**Question.** Distillation and BYOL both train one network to match another network's outputs. According to the two papers, what supplies the targets in each case and how does that target model come about, are labels used, and what does BYOL say about the 'mean teacher' method that it treats as closest to its slow-moving-average target?

**Reference answer.** Distillation: the targets are class probabilities from an already-trained 'cumbersome' model (an ensemble, or a single very large model trained with a strong regularizer such as dropout), softened by raising the softmax temperature. The small model is trained at the same high temperature on a transfer set and uses temperature 1 afterwards; when labels are known the objective is a weighted average of cross-entropy with the soft targets and with the correct labels, with a considerably lower weight on the label term. BYOL: the targets are the projections a target network produces for a second augmented view; the target's weights are an exponential moving average of the online network's weights (a slow-moving average of the learner itself, not a separately trained larger model), the loss gradient is not propagated into the target (stop-gradient), and an extra predictor sits only on the online branch. BYOL is a self-supervised method that works without negative pairs. BYOL describes mean teacher (MT) as also using a slow-moving-average 'teacher' to produce targets for an online 'student', with an l2 consistency loss between their softmax predictions added to a classification loss; it reports that a similar approach collapses when the classification loss is removed, whereas BYOL's added predictor prevents collapse.

**System answer.** The passages provided are all from the **BYOL** paper. No passage from a paper on knowledge **distillation** is included in the evidence, so I cannot describe how targets arise in a distillation setup, whether labels are used there, or how its target model comes about. I can only answer the BYOL-specific and Mean Teacher parts below from the given evidence.

## BYOL's targets

- BYOL's targets come from a **target network**, which "has the same architecture as the online network, but uses a different set of weights ξ. The target network provides the regression targets to train the online network, and its parameters ξ are an exponential moving average of the online parameters θ" [BYOL, p.3-4].
- The update rule is: ξ ← τξ + (1 − τ)θ, where τ is a decay rate [BYOL, p.3-4].
- This target network is not trained by gradient descent itself; it is only updated via this moving average, and gradients are stopped through it (sg = stop-gradient) when computing the loss [BYOL, p.3-4].
- **No labels are used.** BYOL is self-supervised: the loss is a mean-squared error between the online network's normalized prediction qθ(zθ) and the target network's normalized projection z′ξ of a differently-augmented view of the same image [BYOL, p.3-4]. The method is described as learning "its representation by predicting previous versions of its outputs, without using negative pairs" [BYOL, p.9-10], with no classification/label-based loss term.

## What BYOL says about Mean Teacher

BYOL identifies Mean Teacher (MT) as the closest semi-supervised precedent for its moving-average target idea:

- "Among these methods, mean teacher (MT) [20] also uses a slow-moving average network, called teacher, to produce targets for an online network, called student. An ℓ2 consistency loss between the softmax predictions of the teacher and the student is added to the classification loss" [BYOL, p.2-3]. So in MT, **labels are used** — the consistency loss (teacher/student matching) is combined with a supervised classification loss on labeled data.
- BYOL contrasts itself with MT: "While [20] demonstrates the effectiveness of MT in the semi-supervised learning case, in Section 5 we show that a similar approach collapses when removing the classification loss. In contrast, BYOL introduces an additional predictor on top of the online network, which prevents collapse" [BYOL, p.2-3].
- This is elaborated in the ablations section: "Removing the predictor in BYOL results in an unsupervised version of MT with no classification loss that uses image augmentations instead of the original architectural noise (e.g., dropout). This variant of BYOL collapses (Row 7 of Table 5) which suggests that the additional predictor is critical to prevent collapse in an unsupervised scenario" [BYOL, p.9-10].

So BYOL's key claim is that Mean Teacher's teacher–student slow-moving-average mechanism only avoids collapse because it is anchored by a supervised classification loss on labels; strip away that label-based loss (making it a purely self-supervised MT-like method) and it collapses, whereas BYOL avoids collapse in the fully unsupervised setting specifically via its added predictor network [BYOL, p.9-10].

**Note:** No passage on distillation was supplied, so the comparison requested with a distillation paper's target mechanism, label usage, or how its target model arises cannot be answered from the given evidence.

**Retrieved:** BYOL p.9-10 (0.71); BYOL p.2-3 (0.70); BYOL p.8-9 (0.68); BYOL p.3-4 (0.67); BYOL p.33-34 (0.64) | gold page hit: 0.33
*19.8 s*

## Q14 (text-only, cross-paper, medium, answerable: yes)

**Question.** Temporal Straightening's world model uses a ResNet encoder, a ViT predictor and stop-gradient on the target latent. What does the Straightening paper say about how it uses each, and what does each originating paper (ResNet, ViT, BYOL) say that the component is designed to do?

**Reference answer.** Temporal Straightening offers two encoder setups, one being a ResNet (He et al.) trained from scratch, and uses a ViT (Dosovitskiy et al.) as the dynamics predictor with a temporal causal attention mask for frame-level autoregressive prediction. For collapse prevention it applies stop-gradient to the target latent in the prediction loss, citing Grill et al. 2020 (the BYOL paper) among stop-gradient methods, chosen because it needs no negative samples or extra hyper-parameters; it concedes collapse is still possible in theory but says stop-gradient worked in its experiments. In the originating papers: ResNet introduces residual learning, letting stacked layers fit F(x) = H(x) - x via shortcut connections to ease optimisation of deeper networks (the degradation problem); ViT processes a sequence of image-patch embeddings with a standard Transformer encoder of alternating self-attention and MLP blocks; and BYOL trains an online network to predict a stop-gradient target network's representation without negative pairs, which it hypothesises depends on both a predictor and a slow-moving-average target (its representation collapses if either is removed).

**System answer.** Based on the passages provided, I can address how Temporal Straightening uses each component, but **the evidence does not establish what the originating papers (ResNet, ViT, BYOL) say their components are designed to do** — the passages only contain bibliography citations to He et al. (2015) for ResNet and Dosovitskiy et al. (2021) for ViT [TemporalStraightening, p.11; p.5-6], with no actual descriptive content from those papers. BYOL is not cited or referenced anywhere in the supplied passages at all, so no evidence exists here about BYOL's stated design purpose.

Here is what the evidence does show about Temporal Straightening's own usage of each component:

**1. ResNet encoder**
Temporal Straightening uses "A ResNet (He et al., 2015) trained from scratch, producing features zᵛₜ ∈ ℝ^(mv×dv) directly" [TemporalStraightening, p.5-6]. This is one of two interchangeable visual-encoder setups (the other being a frozen pretrained DINOv2 backbone with a trainable projector); the ResNet variant learns its spatial features end-to-end from scratch rather than relying on pretrained features [TemporalStraightening, p.5-6]. In the planning results table, "ResNet (from scratch)" is evaluated with and without the curvature loss (Lcurv), e.g., achieving 100.00 ± 0.00% MPC success on Wall when trained with the straightening loss vs. 10.00 ± 1.63% without it [TemporalStraightening, p.7-8].

**2. ViT predictor**
"We use a ViT (Dosovitskiy et al., 2021) as the dynamics predictor fθ" [TemporalStraightening, p.5-6]. Proprioceptive states and action embeddings are concatenated with visual spatial features before being passed into this ViT, and "We apply a temporal causal attention mask so tokens at time t attend only to frames {t−K, …, t−1}, enabling frame-level autoregressive prediction" [TemporalStraightening, p.5-6]. So the ViT's role in this paper is specifically to model latent transitions fθ: Rᴷˣᵃ × Rᴷˣᵃᵃ → Rᵃ, predicting ẑₜ from a history of K past latent states and actions [TemporalStraightening, p.3-4].

**3. Stop-gradient on target latent**
The prediction objective is defined as
Lpred = ||ẑₜ₊₁ − sg(zₜ₊₁)||²₂, where "sg denotes the stop-[gradient]" [TemporalStraightening, p.3-4] (the passage text is cut off at "stop-"). This is used to compute the MSE between the predicted latent state ẑₜ₊₁ and the target latent state zₜ₊₁, with the stop-gradient applied to the target so that gradients from this loss do not flow back through the target-state encoding, only through the predictor's output.

**Summary of the gap:** For all three components, the passages only establish *how Temporal Straightening deploys them* (ResNet as a from-scratch spatial encoder, ViT as a causally-masked autoregressive latent-dynamics predictor, stop-gradient as a target-freezing device in the MSE prediction loss). None of the supplied passages include content from the original ResNet, ViT, or BYOL papers describing the design intent of residual connections, vision transformers, or the stop-gradient/momentum-target mechanism — only a bare bibliographic citation for ResNet and ViT, and no citation at all for BYOL. I therefore cannot answer the "originating paper" portion of the question from this evidence.

**Retrieved:** TemporalStraightening p.7-8 (0.71); TemporalStraightening p.5-6 (0.70); TemporalStraightening p.11 (0.70); TemporalStraightening p.3-4 (0.68); TemporalStraightening p.1 (0.66) | gold page hit: 0.30
*24.9 s*

## Q15 (text-only, cross-paper, hard, answerable: yes)

**Question.** BabyCL's visual branch applies strong augmentations to two views of each frame. Compare the Gaussian-blur and solarization probabilities it uses for its two views with those BYOL uses for its two views, and say what the two papers report about whether negative pairs are needed.

**Reference answer.** BabyCL (Appendix A): two views per frame with strong augmentation: random resized crop to 224x224 (scale 0.2-1.0), horizontal flip, color jitter, random grayscale (0.2), Gaussian blur with probability 1.0 on view 1 and 0.1 on view 2, and solarization on view 2 with probability 0.2. BYOL (Appendix B, Table 6): Gaussian blur probability 1.0 for the first view (T) and 0.1 for the second (T'), solarization 0.0 for T and 0.2 for T', color dropping (grayscale) 0.2 for both, crops covering 8%-100% of the image. The blur, solarization and grayscale probabilities therefore match, while the lower bound of the crop scale differs (0.2 versus 8%), and BabyCL does not cite BYOL for these settings. Negatives: BabyCL's instance loss is a SimCLR objective and its cross-modal loss a symmetric InfoNCE, and it cites Zhuang et al. (2021) as finding that contrastive methods with negative sampling are most effective on SAYCam. BYOL reports state-of-the-art ImageNet results without negative pairs and finds it much less affected than SimCLR when color distortion is removed from the augmentations. Neither paper tests a BYOL-style objective in a streaming child-egocentric setting.

**System answer.** ## Augmentation probabilities for the two views

**BabyCL (visual branch):**
- Gaussian blur: probability **1.0 on view 1**, probability **0.1 on view 2**
- Solarization: applied **only on view 2, with probability 0.2** (no solarization mentioned for view 1)
[BabyCL, p.14, Implementation details]

**BYOL:**
The evidence gives explicit per-view numbers only for an *ablation* variant, not the baseline itself. The paper states: "we also include an ablation with symmetric parameters across both views; for this ablation, we use a Gaussian blurring w.p. of 0.5 and a solarization w.p. of 0.2 for both T and T′, and recover very similar results compared to our baseline choice of parameters" [BYOL, p.26-27]. The ablation table also contains separate rows for "Remove blur in T′," "Remove solarize in T′," and "Remove blur and solarize in T′," which implies the *baseline* (non-symmetric) setting treats view T and view T′ differently for blur/solarize — but the passage does not state the exact baseline probabilities for each view individually.

**Comparison:**
- BabyCL's view-2 solarization probability (0.2) matches the value BYOL uses in its symmetric ablation (0.2) for *both* views, but the passages don't confirm this is BYOL's actual asymmetric baseline value for either view specifically.
- BabyCL uses a stark blur asymmetry (1.0 vs. 0.1) between its two views, whereas the only quantified BYOL blur figure in the evidence (0.5 for both views, in the symmetric-ablation check) is not asymmetric — and the real BYOL baseline's view-specific blur probabilities are not given numerically in this passage.

So a full numeric side-by-side is only partly possible: BabyCL's values are fully specified (1.0/0.1 blur, 0/0.2 solarize across view1/view2), while BYOL's baseline view-specific values are not explicitly quantified in the supplied passage — only its symmetric-ablation values (0.5 blur, 0.2 solarize for both views) are given, and the paper reports these as yielding "very similar results" to the (unspecified) baseline [BYOL, p.26-27].

## Negative pairs

- **BabyCL**: explicitly uses "a SimCLR-style objective" with "NT-Xent on paired augmented views" at temperature 0.2 [BabyCL, p.14]. NT-Xent/SimCLR-style contrastive losses are defined over positive and negative pairs within a batch, so as described, BabyCL's visual self-supervised loss relies on negative pairs.
- **BYOL**: the supplied passages (batch-size and augmentation ablations) compare BYOL against "SimCLR (repro)" as a baseline but do **not** contain any statement in this evidence about whether BYOL itself requires or avoids negative pairs. The evidence does not establish BYOL's position on negative pairs — it only shows empirical robustness comparisons (batch size, augmentation removal) between "BYOL (ours)" and "SimCLR (repro)" [BYOL, p.26-27].

**Summary:** The evidence supports a clear contrast only on the SSL-loss side: BabyCL's visual branch is explicitly contrastive (NT-Xent, needing negative pairs) [BabyCL, p.14], while the given BYOL passages do not state explicitly whether BYOL needs negative pairs — they only report that BYOL is more robust than a reproduced SimCLR to batch-size and augmentation changes [BYOL, p.26-27]. On augmentation probabilities, BabyCL's numbers are fully specified, but BYOL's true per-view baseline probabilities are not numerically given in the passages — only a symmetric-ablation setting (0.5 blur, 0.2 solarize for both views) that the paper reports as comparable to its (unspecified) baseline.

**Retrieved:** BabyCL p.14 (0.63); BabyCL p.5-6 (0.63); BabyCL p.9-10 (0.63); BYOL p.26-27 (0.60); BabyCL p.14-15 (0.60) | gold page hit: 0.14
*48.9 s*

## Q16 (text-only, cross-paper, hard, answerable: yes)

**Question.** Daily Oracle uses a particular retriever in its retrieval-augmented setting. What is it, and what does the embedding-retrieval paper report about how that type of retriever behaves compared with dense embedding models on its LIMIT task?

**Reference answer.** Daily Oracle's constrained open-book setting uses BM25 to retrieve the top 5 articles per question, each truncated to 512 words, restricted to articles available before the resolution date and RAG cutoff. The embedding-retrieval paper finds that on LIMIT, state-of-the-art dense single-vector models struggle (full setting rarely reaches even 20% recall@100; on the 46-document version they cannot solve the task even at recall@20), whereas BM25 'comes close to perfect scores'. The authors attribute this to sparse models behaving like single vectors with very high dimensionality, but add that it is unclear how to apply sparse models to instruction-following or reasoning tasks without lexical overlap. The LIMIT result concerns a synthetic combinatorial task and says nothing about Daily Oracle's news-forecasting data.

**System answer.** The provided passages do not mention "Daily Oracle" at all, so there is no evidence here establishing what retriever Daily Oracle uses in its retrieval-augmented setting.

What the passages *do* establish about the embedding-retrieval paper (EmbeddingLimits) is a comparison between a long-context reranker (cross-encoder style, specifically Gemini-2.5-Pro) and dense embedding models on the LIMIT task:

- "We evaluate a long context reranker, Gemini-2.5-Pro [Comanici et al., 2025] on the small setting as a comparison. We give Gemini all 46 documents and all 1000 queries at once, asking it to output the relevant documents for each query with one generation. We find that it can successfully solve (100%) all 1000 queries in one forward pass. This is in contrast to even the best embedding models with a recall@2 of less than 60% (Figure 4)." [EmbeddingLimits, p.11-12]
- "Thus we can see that LIMIT is simple for state-of-the-art reranker models as they do not have the same limitations based on embedding dimension. However, they still have the limitation of being more computationally expensive than embedding models and thus cannot be used for first stage retrieval when there are large numbers of documents." [EmbeddingLimits, p.11-12]

The paper also notes multi-vector models (another non-single-vector-embedding approach) perform much better than single-vector dense embedding models on LIMIT: "Multi-vector models are more expressive through the use of multiple vectors per sequence combined with the MaxSim operator... These models show promise on the LIMIT dataset, with scores greatly above the single-vector models despite using a smaller backbone (ModernBERT...)." [EmbeddingLimits, p.11-12] This is also reflected in the results table, where "GTE-ModernColBERT" (a multi-vector model) scores 71.1/61.8/65.3/70.1 across settings, far exceeding the dense single-vector embedding models like E5-Mistral 7B at comparable or even larger dimensions (e.g., E5-Mistral 7B at dim 4096 scores only 40.4/4.8/36.6/38.8) [EmbeddingLimits, p.19-21].

**Summary:** I cannot answer the first part of the question (what retriever Daily Oracle uses) because none of the supplied passages reference Daily Oracle. If Daily Oracle uses a reranker or cross-encoder-style retriever, the EmbeddingLimits paper reports that such long-context rerankers (e.g., Gemini-2.5-Pro) solve 100% of LIMIT queries, vastly outperforming dense embedding models (which score below 60% recall@2), though rerankers are noted as more computationally expensive and unsuitable for first-stage retrieval at scale [EmbeddingLimits, p.11-12]. If Daily Oracle instead uses a multi-vector retriever, the paper reports such models score "greatly above" single-vector dense embedding models on LIMIT [EmbeddingLimits, p.11-12], consistent with the table data [EmbeddingLimits, p.19-21]. To confirm which applies, information about Daily Oracle's specific retriever (not present in these passages) would be needed.

**Retrieved:** EmbeddingLimits p.19-21 (0.71); EmbeddingLimits p.11-12 (0.70); EmbeddingLimits p.1-2 (0.70); EmbeddingLimits p.1 (0.70); EmbeddingLimits p.2-3 (0.70) | gold page hit: 0.20
*13.7 s*

## Q17 (text-only, cross-paper, medium, answerable: yes)

**Question.** Daily Oracle and FIRE-Bench both use LLMs inside their evaluation pipelines. How does each validate that automated component against human judgment, and what agreement numbers does each report?

**Reference answer.** Daily Oracle validated its LLM-based QA filtering: four human annotators rated 30 TF and 30 MC sampled QA pairs on the seven filtering principles; inter-annotator agreement was fair (average Fleiss' kappa 0.26), and the LLM scores matched the human consensus with 89.52% accuracy across the seven principles and 85.00% for the final accept/reject decision (threshold of 13 points). FIRE-Bench validated its automated claim extraction and entailment-based scoring by human validation on a 33% subset of reference instances, reporting precision 0.95, recall 0.86 and F1 0.89. The two validate different components (question quality versus claim matching) with different metrics, so the numbers are not directly comparable.

**System answer.** # How Daily Oracle and FIRE-Bench Validate Their LLM-Based Evaluation Components

Both papers use an LLM inside their evaluation pipeline and both validate it against human judgment, but with different methodologies and different components being validated.

## Daily Oracle: LLM-based QA Filtering

Daily Oracle uses an LLM to filter generated QA pairs according to **seven QA filtering principles** (e.g., Correctness of Answers, Non-answerability Before the Publication Date, Absence of Information Leakage, Objectivity, Inclusion of a Clear Temporal Element, Public Interest, Non-obviousness of the Answer) [DailyOracle, p.14-15].

To validate this, they ran a **human evaluation study** with **four human annotators** on a sample of **60 randomly selected QA pairs** [DailyOracle, p.14-15]. They report two types of agreement:

- **Human inter-rater agreement** (Fleiss' Kappa), ranging from 0.02 (Non-answerability Before the Publication Date) to 0.66 (Objectivity), averaging around the principles.
- **Human vs. LLM agreement** (Accuracy %), per principle:
  - Correctness of Answers: 96.67%
  - Non-answerability Before the Publication Date: 83.33%
  - Absence of Information Leakage: 86.67%
  - Objectivity: 98.33%
  - Inclusion of a Clear Temporal Element: 90.00%
  - Public Interest: 88.33%
  - Non-obviousness of the Answer: 83.33%

**Average accuracy across the seven principles: 89.52%**, which the paper states "show[s] the effectiveness of our LLM-based filtering method" [DailyOracle, p.14-15]. The paper also notes that Non-Answerability Before the Publication Date shows the lowest agreement (83.33%), "suggesting it is the most challenging principle for both humans and the LLM to evaluate consistently" [DailyOracle, p.14-15].

Calculation check: Average of the seven listed accuracy values = (96.67+83.33+86.67+98.33+90.00+88.33+83.33)/7 = 626.66/7 ≈ **89.52%**, matching the reported figure [DailyOracle, p.14-15].

## FIRE-Bench: RAGChecker Claim Extraction

FIRE-Bench uses **RAGChecker** to perform claim-level comparison between agent-generated conclusions and ground-truth findings [FIRE-Bench, p.4-5]. To validate RAGChecker's claim-extraction component against human judgment, they:

- Sampled agent-generated findings and had **both RAGChecker and a human annotator independently decompose each conclusion into atomic claims**, then matched the two sets to compute precision, recall, and F1 [FIRE-Bench, p.23-25].

Reported results: **precision = 0.95, recall = 0.86, F1 = 0.89**, which the paper states "show[s] that RAGChecker's claim extraction closely aligns with human decomposition and is reliable for our benchmark" [FIRE-Bench, p.23-25].

Separately (not part of the RAGChecker validation, but also a human-vs-LLM check within FIRE-Bench's pipeline), the paper reports a **human evaluation of LLM-generated problem-tree parsing** on a 1–5 scale across five criteria (Research Question Groundedness, Experiment Completeness, Hallucination Elimination, Structural Coherence, Question–Conclusion Alignment), with scores ranging from 4.8 to 5.0 [FIRE-Bench, p.23-25].

## Summary Comparison

| Aspect | Daily Oracle | FIRE-Bench |
|---|---|---|
| Component validated | LLM-based QA filtering (7 principles) | RAGChecker claim extraction (+ separately, LLM problem-tree parsing) |
| Validation method | Human annotators (n=4) vs. LLM on 60 QA pairs; Fleiss' Kappa + accuracy | Human annotator vs. RAGChecker on sampled agent conclusions; precision/recall/F1 (also 1-5 scale human scoring for problem-tree task) |
| Headline agreement number | 89.52% average accuracy (human vs. LLM) across 7 principles | 0.95 precision / 0.86 recall / 0.89 F1 (claim extraction); 4.8–5.0 avg scores (problem-tree parsing) |

The evidence does not indicate that either paper validates the *other's* type of component (Daily Oracle does not report precision/recall/F1-style claim-matching metrics, and FIRE-Bench does not report Fleiss' Kappa), so direct numeric comparison beyond listing both sets of figures is not supported by the passages given.

**Retrieved:** FIRE-Bench p.4-5 (0.66); FIRE-Bench p.19-20 (0.64); DailyOracle p.14-15 (0.63); DailyOracle p.34-35 (0.63); FIRE-Bench p.23-25 (0.61) | gold page hit: 0.50
*17.5 s*

## Q18 (text-only, insufficient-evidence, medium, answerable: no)

**Question.** According to the distillation paper, what accuracy does a single network reach on the JFT dataset after the knowledge in the specialist models has been distilled back into it?

**Reference answer.** The supplied paper does not establish this. For JFT it reports an ensemble of a generalist baseline plus 61 specialist models whose predictions are combined at inference time (top-1 test accuracy 25.0% to 26.1%, a 4.4% relative improvement; conditional accuracy 43.1% to 45.9%), and it states 'We have not yet shown that we can distill the knowledge in the specialists back into the single large net'. A related idea (using soft targets to stop specialists overfitting) is described as one it is 'currently exploring'. Where the paper does distill, it reports MNIST and speech results (a single acoustic model recovering more than 80% of the frame-accuracy gain of a 10-model ensemble), not JFT.

**System answer.** The passages do not establish this. The paper explicitly states that this experiment was not performed: "We have not yet shown that we can distill the knowledge in the specialists back into the single large net" [Distillation, p.8-9].

What the evidence does show is related but distinct results:
- With 61 specialist models combined with the baseline generalist model (not distilled back into a single net), there was "a 4.4% relative improvement in test accuracy overall" on JFT [Distillation, p.7-8].

So no single-network accuracy figure for distilling specialist knowledge back into one net is given in these passages—the authors indicate this had not yet been demonstrated at the time of writing.

**Retrieved:** Distillation p.8-9 (0.70); Distillation p.5 (0.69); Distillation p.7-8 (0.68); Distillation p.5-6 (0.64); Distillation p.3-4 (0.64) | gold page hit: 1.00
*6.7 s*

## Q20 (text-only, insufficient-evidence, easy, answerable: no)

**Question.** According to the SWE-bench paper, what resolve rate do agent-based systems (models that run code, navigate the repository and iterate) reach on SWE-bench?

**Reference answer.** The supplied paper does not establish this. It evaluates single-pass language models (ChatGPT-3.5, GPT-4, Claude 2 and others, and the fine-tuned SWE-Llama) that are given BM25-retrieved or oracle files and generate one patch, and its main-text resolve rates are all single-digit percentages (for example Claude 2 resolves 4.8% with oracle retrieval). Agent-based methods appear only as an intended direction: the task can serve as a level playing field for approaches 'ranging from retrieval and long-context models to decision-making agents', and the authors 'encourage future work to investigate different methods (e.g., agent-based approaches, tool augmented LMs)'. No agent results are reported.

**System answer.** The provided passages do not establish a resolve rate for agent-based systems (models that run code, navigate the repository, and iterate). The excerpts only report resolve rates for retrieval-based evaluation settings ("Oracle" and BM25 retrieval) with models like Claude 2, ChatGPT-3.5, GPT-4, and SWE-Llama, which generate patches directly rather than acting as agents that execute code and navigate the repo iteratively [SWE-bench, p.26-27].

For example, under "Oracle" retrieval:
- Claude 2: 4.80% resolved
- SWE-Llama 13b: 3.97% resolved
- SWE-Llama 7b: 3.01% resolved
- GPT-4: 1.74% resolved
- ChatGPT-3.5: 0.52% resolved
[SWE-bench, p.26-27, Table 18]

None of the passages mention an "agent-based" setup or distinguish such a system's performance from these retrieval-based results, so I cannot answer the specific question asked based on the given evidence.

**Retrieved:** SWE-bench p.3-4 (0.69); SWE-bench p.26-27 (0.67); SWE-bench p.11-12 (0.67); SWE-bench p.26-27 (0.65); SWE-bench p.2-3 (0.64) | gold page hit: 0.25
*8.0 s*

## Q31 (text+table, cross-source, medium, answerable: yes)

**Question.** The ViT paper says smaller patches make a Transformer more expensive. Using the sequence length it implies for 224-px inputs, how do the GMACs and measured throughput of ViT-Base with 32, 16 and 8 pixel patches compare with that expectation?

**Reference answer.** The ViT paper defines the number of patches (the Transformer's sequence length) as N = HW/P^2 and says smaller patch sizes are computationally more expensive. At 224 px that gives N = 49, 196 and 784 for P = 32, 16 and 8, i.e. 4x more tokens at each step. timm shows (parameters nearly constant: 88.22M, 86.57M, 86.58M): GMACs 4.41, 17.58 and 78.22, so 3.99x from B/32 to B/16 and 4.45x from B/16 to B/8; throughput 10,936.95, 2,992.79 and 700.85 samples/s, i.e. 3.65x slower and then 4.27x slower. Cost therefore grows roughly with token count while parameters stay flat; B/8 exceeds 4x in GMACs, which the paper does not explain.

**System answer.** ## What the paper claims

The ViT paper states explicitly: *"the Transformer's sequence length is inversely proportional to the square of the patch size, thus models with smaller patch size are computationally more expensive"* [ViT, p.4-5, section 3.2]. For a fixed 224-px image, this means sequence length = (224/patch_size)².

## Correcting the implied sequence lengths

Note: the SQL query's `seq_len_32` column is computed with a hardcoded `/32` for every row, so it returns 49 for all three archs regardless of their actual patch size — this is a bug in the query, not a real implication of the paper's formula. Applying the formula from [ViT, p.4-5] with each model's actual patch size gives:

- patch32: (224/32)² = 7² = **49**
- patch16: (224/16)² = 14² = **196**
- patch8: (224/8)² = 28² = **784**

So going from patch32→patch16 (patch size halved) increases sequence length by 4× (196/49=4), and patch32→patch8 (patch size quartered) increases it by 16× (784/49=16) — exactly the "inversely proportional to the square of patch size" relationship the paper describes.

## Comparing to GMACs

| arch | patch size | implied seq len | GMACs |
|---|---|---|---|
| vit_base_patch32_224 | 32 | 49 | 4.41 |
| vit_base_patch16_224 | 16 | 196 | 17.58 |
| vit_base_patch8_224 | 8 | 784 | 78.22 |

- GMACs ratio patch16/patch32 = 17.58/4.41 ≈ **3.99**, close to the sequence-length ratio of 4.
- GMACs ratio patch8/patch32 = 78.22/4.41 ≈ **17.74**, somewhat above the sequence-length ratio of 16.

This matches the paper's expectation (smaller patch → more compute) and even slightly exceeds a purely linear-in-sequence-length scaling at patch8, consistent with the quadratic cost of self-attention in sequence length (sequence length rising 16× would make attention-only cost rise ~16²=256×, so GMACs actually scale much closer to the linear MLP/embedding term, but the small excess over 16× is in the direction expected from attention's quadratic term).

## Comparing to measured throughput

| arch | samples_per_sec | batch_size |
|---|---|---|
| vit_base_patch32_224 | 10936.95 | 1024 |
| vit_base_patch16_224 | 2992.79 | 1024 |
| vit_base_patch8_224 | 700.85 | 768 |

- Throughput drop patch32→patch16 = 10936.95/2992.79 ≈ **3.65×ⁱ slower**, roughly tracking the 4× increase in sequence length.
- Throughput drop patch32→patch8 = 10936.95/700.85 ≈ **15.60× slower**, roughly tracking the 16× increase in sequence length (and this is despite patch8 using a smaller batch size of 768 vs. 1024, so the real per-equal-batch slowdown would be even larger).

## Conclusion

Both the GMACs and the (inverse) measured throughput increase with decreasing patch size at roughly the rate implied by the sequence-length formula in [ViT, p.4-5]: halving the patch size (32→16) roughly quadruples both sequence length and GMACs and cuts throughput by ~3.65–4×; quartering the patch size (32→8) roughly multiplies sequence length by 16 and GMACs by ~17.7, and cuts throughput by ~15.6×. The empirical numbers from the timm benchmark are consistent with — and for GMACs at patch8 slightly exceed — the paper's qualitative statement that smaller patches make the Transformer more computationally expensive, which the paper attributes to sequence length growing as the inverse square of patch size [ViT, p.4-5].

**Retrieved:** ViT p.4-5 (0.61); ViT p.9-10 (0.61); ViT p.18-19 (0.61); ViT p.1 (0.60); ViT p.4 (0.60) | gold page hit: 0.50
**SQL:** `SELECT   b.arch,   b.img_size,   (b.img_size / 32) * (b.img_size / 32) AS seq_len_32,   b.gmacs,   b.samples_per_sec,   b.batch_size FROM benchmark_infer b WHERE b.arch IN ('vit_base_patch32_224', 'vit_base_patch16_224', 'vit_base_patch8_224')   AND b.img_size = 224 ORDER BY   CASE b.arch     WHEN 'vit_base_patch32_224' THEN 32     WHEN 'vit_base_patch16_224' THEN 16     WHEN 'vit_base_patch8_224' THEN 8   END DESC;` | overlap with reference result: 0.80
*33.2 s*

## Q32 (text+table, cross-source, medium, answerable: yes)

**Question.** The ResNet paper reports FLOPs for its 18-, 34-, 50-, 101- and 152-layer networks. How do timm's measured GMACs at 224 px compare, and for which depth is the difference largest?

**Reference answer.** The paper's Table 1 gives 1.8, 3.6, 3.8, 7.6 and 11.3 billion FLOPs, and defines its FLOPs as multiply-adds. timm's infer_gmacs at 224 px are 1.82, 3.67, 4.11, 7.83 and 11.56, i.e. +1.1%, +1.9%, +8.2%, +3.0% and +2.3%. The largest difference is for resnet50 (4.11 vs 3.8, +8.2%). Neither PDF explains the gap, so the cause should not be asserted.

**System answer.** ## Comparison: Paper's reported FLOPs vs. timm's measured GMACs (224px)

The ResNet paper's Table 1 lists FLOPs for each ImageNet architecture: 1.8×10⁹ (18-layer), 3.6×10⁹ (34-layer), 3.8×10⁹ (50-layer), 7.6×10⁹ (101-layer), and 11.3×10⁹ (152-layer) [ResNet, p.5]. This is corroborated in the text, which separately states the 50-layer model "has 3.8 billion FLOPs" and the 152-layer model has "11.3 billion FLOPs" [ResNet, p.6-7].

| Depth | Paper FLOPs (×10⁹) | timm GMACs (224px) | Absolute diff (×10⁹) | Relative diff |
|---|---|---|---|---|
| 18 | 1.8 | 1.82 | 0.02 | (1.82−1.8)/1.8 = 1.11% |
| 34 | 3.6 | 3.67 | 0.07 | (3.67−3.6)/3.6 = 1.94% |
| 50 | 3.8 | 4.11 | 0.31 | (4.11−3.8)/3.8 = 8.16% |
| 101 | 7.6 | 7.83 | 0.23 | (7.83−7.6)/7.6 = 3.03% |
| 152 | 11.3 | 11.56 | 0.26 | (11.56−11.3)/11.3 = 2.30% |

**Observations:**

- The paper's reported "FLOPs" and timm's reported "GMACs" are numerically very close across all five depths (within ~1–8%), which suggests the paper's FLOPs figures [ResNet, p.5] are effectively counting multiply‑accumulate operations rather than the conventional 2×MACs definition of FLOPs — the passages given don't explicitly state this convention, so this is an interpretation based on the numeric closeness, not something the paper itself confirms.
- For the 18-, 34-, 101-, and 152-layer networks, timm's GMACs exceed the paper's FLOPs by only 1–3%, consistent with minor implementation differences (e.g., stem/downsampling details).
- **The largest difference is at the 50-layer depth**: both in absolute terms (0.31×10⁹) and relative terms (8.16%), far larger than the gap at any other depth.

The provided passages do not explain why ResNet-50 specifically shows the largest discrepancy; they only note that the 50-layer model "use[s] option B for increasing dimensions" [ResNet, p.6-7], which differs from the zero-padding "option A" used in the baseline 18/34-layer comparisons [ResNet, p.4-5] — this architectural difference (projection shortcuts instead of identity shortcuts) could plausibly account for some of the extra compute in a modern re-implementation, but the evidence here does not explicitly confirm this as the cause.

**Retrieved:** ResNet p.6-7 (0.62); ResNet p.5 (0.60); ResNet p.7-8 (0.58); ResNet p.4 (0.58); ViT p.16-17 (0.57) | gold page hit: 0.67
**SQL:** `SELECT arch, img_size, gmacs FROM benchmark_infer WHERE img_size = 224   AND arch IN ('resnet18', 'resnet34', 'resnet50', 'resnet101', 'resnet152') ORDER BY arch;` | overlap with reference result: 0.69
*28.2 s*

## Q34 (text+table, cross-source, hard, answerable: yes)

**Question.** Among timm rows whose weights tag starts with 'mae', which has the highest ImageNet-R and ImageNet-A top-1, how do ImageNet-R and ImageNet-A top-1 change with model size across these rows, and what pre-training task does the MAE paper describe?

**Reference answer.** Six hiera_*_224.mae_in1k_ft_in1k rows are tagged mae. hiera_huge_224 is highest on ImageNet-R (64.967) and ImageNet-A (66.253) (and Sketch, 50.078), with 672.78M parameters. ImageNet-R and ImageNet-A top-1 both rise at every step with model size: R is 45.78 (tiny), 49.373 (small), 53.14 (base), 55.57 (base_plus), 60.29 (large), 64.967 (huge); A is 30.56, 36.453, 43.4, 49.24, 58.013, 66.253. The drop relative to clean top-1 on the same 200 classes also shrinks with size (R: -49.47 for tiny to -32.243 for huge; A: -65.04 to -31.717), so the larger models lose less under these shifts. The MAE paper describes pre-training that masks random patches (75% in its default) and reconstructs the missing pixels with an encoder that processes only the visible patches. Caveats: the six rows are one family (Hiera, all fine-tuned on ImageNet-1k at 224 px), so this is a trend across six rows, not a controlled test; the MAE paper's own encoder is a plain ViT, Hiera is not in the corpus, and what the timm tag implies about Hiera's recipe is not stated in the PDFs.

**System answer.** ## Highest ImageNet‑R / ImageNet‑A top‑1 among `mae*` rows

From the query results, the row with the highest ImageNet‑R (`top1_r`) **and** ImageNet‑A (`top1_a`) top‑1 accuracy is:

**hiera_huge_224.mae_in1k_ft_in1k** — top1_r = 64.967, top1_a = 66.253 (param_count_m = 672.78)

## How top‑1 on ImageNet‑R/A changes with model size

Sorting the six `mae*` rows by parameter count (ascending) shows both metrics increase monotonically as model size grows:

| model | params (M) | top1_r | top1_a |
|---|---|---|---|
| hiera_tiny_224 | 27.91 | 45.780 | 30.560 |
| hiera_small_224 | 35.01 | 49.373 | 36.453 |
| hiera_base_224 | 51.52 | 53.140 | 43.400 |
| hiera_base_plus_224 | 69.90 | 55.570 | 49.240 |
| hiera_large_224 | 213.74 | 60.290 | 58.013 |
| hiera_huge_224 | 672.78 | 64.967 | 66.253 |

- ImageNet‑R top‑1 rises step‑by‑step: 45.78 → 49.37 → 53.14 → 55.57 → 60.29 → 64.97 (a gain of ~19.2 points from tiny to huge, roughly 24× more parameters).
- ImageNet‑A top‑1 rises even more steeply: 30.56 → 36.45 → 43.40 → 49.24 → 58.01 → 66.25 (a gain of ~35.7 points from tiny to huge).

So across these six Hiera/MAE checkpoints, both robustness benchmarks improve consistently (no reversals) as model capacity increases, with ImageNet‑A showing a larger absolute increase than ImageNet‑R over the size range. (This is purely a trend read from the SQL result table; the passages do not explain *why* this scaling occurs for these specific Hiera checkpoints.)

## Pre‑training task described in the MAE paper

The passages describe the MAE pre‑training task as a masked-image reconstruction (autoencoding) objective, not classification:

- Random patches of an input image are masked, and the model must reconstruct the missing pixels: "computing the loss on all pixels leads to a slight decrease in accuracy (e.g., ∼0.5%)" — implying the default loss is computed only on the masked (missing) patches [MAE, p.4].
- A notably high masking ratio works best: "A high masking ratio (75%) works well for both fine-tuning (top) and linear probing (bottom)" [MAE, p.4], which is much higher than typical masking ratios in prior vision work (20–50%) and than BERT's 15% [MAE, p.4].
- The reconstruction target is raw pixels rather than discrete tokens: "Our method reconstructs pixels, in contrast to BEiT that predicts tokens... we do not need dVAE pre-training" [MAE, p.7].
- This self-supervised pre-training is done on the ImageNet-1K training set, after which the learned representations are evaluated via fine-tuning or linear probing [MAE, p.4].

So the MAE pre-training task is: given a heavily masked (≈75%) image, reconstruct the missing pixel patches, learning representations through this pixel-level autoencoding objective.

**Retrieved:** I-JEPA p.15-16 (0.66); MAE p.7-8 (0.65); MAE p.12-14 (0.64); MAE p.4 (0.64); MAE p.7 (0.64) | gold page hit: 0.00
**SQL:** `SELECT model, arch, img_size, param_count_m, top1_r, top1_a FROM model_results WHERE weights_tag LIKE 'mae%' ORDER BY top1_r DESC, top1_a DESC;` | overlap with reference result: 0.51
*27.2 s*

## Q35 (text+table, cross-source, hard, answerable: yes)

**Question.** For ViT models released with the same augreg recipe tag, how much higher is ImageNet top-1 when the weights come from ImageNet-21k pre-training plus ImageNet-1k fine-tuning than when trained on ImageNet-1k only, is the gain similar for the Small and Base models, and is the pattern consistent in direction with what the ViT paper says about pre-training data?

**Reference answer.** In all six matched pairs the ImageNet-21k-then-1k weights are better, by 2.56 to 5.82 points: vit_base_patch16_224 +5.38 (84.534 vs 79.154), vit_base_patch16_384 +4.908, vit_base_patch32_224 +5.824, vit_base_patch32_384 +4.608, vit_small_patch16_224 +2.56, vit_small_patch16_384 +2.684. The gain is not the same for the two sizes: the four Base rows gain 4.6 to 5.8 points (mean 5.18) and the two Small rows 2.6 to 2.7 (mean 2.62). This is consistent in direction with the ViT paper, which says large-scale pre-training helps ('large scale training trumps inductive bias') and that larger models show their benefit only with more pre-training data. It is not a confirmation: the paper's evidence uses different pre-training sets (ImageNet, ImageNet-21k, JFT-300M) and includes ViT-Large, which has no pair here, and with only two sizes a size effect cannot be separated from other differences between the Small and Base models.

**System answer.** ## Computing the gains

**ViT-Base/16** (`vit_base_patch16_224`):
- augreg_in21k_ft_in1k: 84.534
- augreg_in1k: 79.154
- Gain = 84.534 − 79.154 = **5.380 points**

**ViT-Small/16** (`vit_small_patch16_224`):
- augreg_in21k_ft_in1k: 81.402
- augreg_in1k: 78.842
- Gain = 81.402 − 78.842 = **2.560 points**

## Is the gain similar across sizes?

No. The Base model's gain (5.38 pts) is more than double the Small model's gain (2.56 pts) — a difference of 5.380 − 2.560 = 2.82 percentage points. So within this same "augreg" recipe, the larger (Base) model benefits noticeably more from ImageNet-21k pre-training + ImageNet-1k fine-tuning than the smaller (Small) model does.

## Is this consistent with the ViT paper's statements on pre-training data?

The direction matches. The ViT paper reports that increasing pre-training data improves downstream ImageNet accuracy, and that this benefit is more pronounced for larger models: "When pre-trained on the smallest dataset, ImageNet, ViT-Large models underperform compared to ViT-Base models... With ImageNet-21k pre-training, their performances are similar. Only with JFT-300M, do we see the full benefit of larger models" [ViT, p.6-7]. It also states "the convolutional inductive bias is useful for smaller datasets, but for larger ones, learning the relevant patterns directly from data is sufficient" [ViT, p.6-7], reinforcing that more pre-training data helps, and helps larger-capacity models more.

The timm results show the same qualitative pattern: both Small and Base improve with ImageNet-21k pre-training (positive gain in both cases), and the larger model (Base) shows a bigger improvement than the smaller model (Small) — consistent in direction with the paper's claim that bigger models extract more benefit from additional pre-training data.

**Caveat:** The evidence provided (passages [1]–[5]) discusses pre-training dataset size effects mainly via comparisons among ImageNet, ImageNet-21k, and JFT-300M at fixed model scale, and does not explicitly quantify a Small-vs-Base gap in gain from ImageNet-21k pre-training the way the timm query does. So while the *direction* (more pre-training data → higher accuracy, with larger models benefiting more) matches the paper's stated trend, the paper passages do not directly confirm the specific ~2.8-point difference in gain magnitude between Small and Base computed above.

**Retrieved:** ViT p.6-7 (0.71); ViT p.6-7 (0.67); ViT p.5 (0.67); ViT p.4-5 (0.66); ViT p.15 (0.66) | gold page hit: 0.67
**SQL:** `SELECT arch,        weights_tag,        top1_val FROM model_results WHERE arch IN ('vit_small_patch16_224', 'vit_base_patch16_224')   AND weights_tag IN ('augreg_in1k', 'augreg_in21k_ft_in1k') ORDER BY arch, weights_tag;` | overlap with reference result: 0.23
*26.8 s*

## Q37 (text+table, cross-source, hard, answerable: yes)

**Question.** The ViT paper reports that ViT needs roughly 2-4x less compute than ResNets for the same transfer performance. In timm at 224 px, how do ViT-B/16 and ResNet-50/101/152 compare on top-1 and measured throughput, and what does that comparison say, or not say, about the paper's claim?

**Reference answer.** The paper's claim is about pre-training compute (Figure 5 is accuracy vs pre-training exaFLOPs, JFT-300M, controlled study), with the caveat that efficiency can depend on schedule, optimiser and weight decay. timm measures inference throughput and has no pre-training compute. At 224 px, taking the best ViT-B/16 row and the a1h_in1k row of each ResNet (one recipe across depths), vit_base_patch16_224.augreg2_in21k_ft_in1k has 85.108 top-1 at 2,992.79 samples/s (17.58 GMACs), versus resnet152.a1h_in1k 82.818 at 1,976.86 (11.56 GMACs), resnet101.a1h_in1k 81.95 at 2,781.19 (7.83 GMACs) and resnet50.a1h_in1k 80.654 at 4,302.84 (4.11 GMACs). So this ViT-B/16 row is more accurate than all three and faster than resnet152 (1.51x) and resnet101 (1.08x) despite more GMACs, but slower than resnet50. The ranking depends on which rows are compared: the best ResNet-50 row is resnet50.fb_swsl_ig1b_ft_in1k (81.146, trained with extra data) and is still below the best ViT-B/16 row, but the ImageNet-1k-only vit_base_patch16_224.augreg_in1k row (79.154) is below all three a1h_in1k ResNets, so the accuracy differences track pre-training data and recipe as much as architecture. These numbers neither confirm nor refute the 2-4x pre-training-compute claim.

**System answer.** ## Data from the timm query (best-performing checkpoint per architecture, 224px)

| Model | top‑1 | Params (M) | GMACs (single fwd pass) | Throughput (img/s, bs=1024) |
|---|---|---|---|---|
| vit_base_patch16_224 (augreg2_in21k_ft_in1k) | 85.108 | 86.57 | 17.58 | 2992.79 |
| resnet50 (fb_swsl_ig1b_ft_in1k) | 81.146 | 25.56 | 4.11 | 4302.84 |
| resnet101 (a1h_in1k) | 81.950 | 44.55 | 7.83 | 2781.19 |
| resnet152 (a1h_in1k) | 82.818 | 60.19 | 11.56 | 1976.86 |

**Accuracy:** ViT‑B/16's best timm checkpoint (85.108%) beats the best ResNet‑152 checkpoint (82.818%) by 85.108 − 82.818 = **2.29 points**, and beats ResNet‑50 and ResNet‑101 by even larger margins.

**Per‑image compute (GMACs):** ViT‑B/16 actually uses *more* MACs than every ResNet variant, not less:
- vs ResNet50: 17.58 / 4.11 ≈ **4.28× more**
- vs ResNet101: 17.58 / 7.83 ≈ **2.25× more**
- vs ResNet152: 17.58 / 11.56 ≈ **1.52× more**

**Measured throughput:** ViT‑B/16 is slower than ResNet50 (2992.79 vs 4302.84 img/s, i.e. ResNet50 is ≈1.44× faster) but faster than ResNet101 (2992.79/2781.19 ≈ 1.08×) and faster than ResNet152 (2992.79/1976.86 ≈ 1.51×).

## What this says (and doesn't say) about the paper's claim

The paper's "2–4× less compute for the same performance" claim is specifically about **total pre-training compute on JFT‑300M**, measured in exaFLOPs across a controlled scaling study of same-family models (e.g., ViT‑B/32…H/14 vs BiT ResNets R50x1…R200x3 at 7/14 epochs), plotted as transfer accuracy vs. pre-training exaFLOPs in Figure 5 [ViT, p.7, section 4.4; ViT, p.15, Table 6]. The paper states: "Vision Transformers dominate ResNets on the performance/compute trade-off. ViT uses approximately 2–4× less compute to attain the same performance" [ViT, p.7, section 4.4].

The timm numbers above measure something different:
1. **Inference GMACs and throughput at a fixed 224px input**, not total pre-training compute across a scaling sweep.
2. The ResNet checkpoints queried (e.g., `fb_swsl_ig1b_ft_in1k`, `a1h_in1k`) are standard timm training recipes on ImageNet-scale data, not the BiT-style ResNets pre-trained on JFT-300M that the paper compares against.
3. Per-image, ViT‑B/16 actually costs **1.5×–4.3× more** GMACs than the ResNets here — the opposite direction from the paper's 2–4× *less* compute claim — while its wall-clock throughput is mixed (slower than ResNet50, faster than ResNet101/152).

So this timm comparison **does not test** the paper's claim: it shows ViT‑B/16 achieving higher top‑1 accuracy than ResNet‑50/101/152 at 224px, but at higher per-image FLOPs (GMACs), using different training data/recipes than the JFT-300M pre-training scaling study the paper's 2–4× figure refers to. The data available here cannot confirm or refute the paper's specific pre-training-compute-vs-accuracy claim; it only shows a different metric (inference-time compute and throughput) under a different training setup.

**Retrieved:** ViT p.18-19 (0.68); ViT p.7-8 (0.68); ViT p.15-16 (0.68); ViT p.6-7 (0.67); ViT p.5 (0.67) | gold page hit: 1.00
**SQL:** `SELECT mr.model,        mr.arch,        mr.img_size,        mr.top1_val,        mr.param_count_m,        bi.samples_per_sec,        bi.gmacs,        bi.batch_size FROM model_results mr JOIN benchmark_infer bi   ON mr.arch = bi.arch AND mr.img_size = bi.img_size WHERE mr.img_size = 224   AND (        mr.arch = 'vit_base_patch16_224'        OR mr.arch IN ('resnet50', 'resnet101', 'resnet152')   ) ORDER BY mr.arch, mr.top1_val DESC;` | overlap with reference result: 1.00
*38.1 s*

## Q39 (text+table, cross-source, medium, answerable: yes)

**Question.** The BYOL paper reports 74.3% for a linear classifier on frozen ResNet-50 features and cites supervised ResNet-50 baselines of 76.5% and 78.9%. How many timm ResNet-50 rows at 224 px have a top-1 accuracy at or above each of these three numbers, and what limits how that comparison can be read?

**Reference answer.** The paper's numbers are 74.3% (BYOL, linear evaluation on frozen features), 76.5% and 78.9% (supervised baselines). Among timm's 18 resnet50 rows at 224 px, all 18 are at or above 74.3%, 17 are at or above 76.5% (the exception is resnet50.tv_in1k at 76.156), and 13 are at or above 78.9% (the five below are ra_in1k 78.82, bt_in1k 78.444, a3_in1k 78.052, gluon_in1k 77.58 and tv_in1k 76.156). These are not like-for-like: BYOL's 74.3% is a linear probe on self-supervised features, whereas timm's are fully supervised weights with different recipes, some using extra data (e.g. ig1b, yfcc100m), so the comparison says nothing about whether self-supervised learning is better or worse.

**System answer.** ## Results from the timm database query

Out of 18 total ResNet-50 rows at 224px resolution in the timm database:

| Threshold | Rows meeting/exceeding it |
|---|---|
| ≥ 74.3% (BYOL's own linear-eval number) | 18 / 18 |
| ≥ 76.5% (supervised baseline from [8]) | 17 / 18 |
| ≥ 78.9% (stronger supervised baseline from [75]) | 13 / 18 |

## What the BYOL paper says these numbers mean

BYOL reports that with a standard ResNet-50 (×1), it obtains **74.3%** top-1 accuracy under linear evaluation, which it describes as tightening "the gap with respect to the supervised baseline of [8], 76.5%, but is still significantly below the stronger supervised baseline of [75], 78.9%" [BYOL, p.6].

## What limits the comparison

1. **Different training paradigms are being conflated.** BYOL's 74.3% is a *linear-evaluation* number: a linear classifier trained on top of frozen features from a self-supervised ResNet-50 [BYOL, p.6]. The 76.5% and 78.9% baselines are *fully supervised* ResNet-50 training results from other papers ([8] and [75]) [BYOL, p.6]. The timm database rows, however, are a third category — they are presumably standard end-to-end supervised ImageNet training runs with modern recipes (the passages do not describe the timm database's methodology at all, so this must be inferred cautiously). Comparing timm's supervised top-1 numbers to BYOL's linear-evaluation number is not an apples-to-apples comparison of representation quality.

2. **The timm rows likely reflect training-recipe improvements, not representation-learning advances.** The BYOL paper itself notes that supervised baselines can vary substantially depending on augmentation and training technique — e.g., its own reproduced supervised ResNet-50 (1×) baseline reaches 76.4% top-1, and with RandAugment-style tricks and label smoothing it can go higher [BYOL, p.20-22, Table 9]. It also separately reports a supervised ResNet-50 with AutoAugment at 77.6% and with MaxUp at 78.9% [BYOL, p.18-19, Table 8]. This confirms that many of the 13-18 timm rows exceeding these thresholds plausibly reflect similar advances in supervised training recipes (augmentation, regularization, schedule, resolution/crop handling) rather than evidence that frozen self-supervised features are weaker than once thought.

3. **No information on timm's evaluation protocol is given.** The passages provide no detail on what architecture variant, parameter count, augmentation strategy, or evaluation protocol (linear probe vs. full fine-tuning) the timm rows used. Since BYOL's paper shows that its own results change substantially between linear evaluation (74.3%), semi-supervised fine-tuning (77.7% at 100% labels) [BYOL, p.18-19], and supervised baselines trained with different augmentations (76.4%–78.9% across Tables 8–9), without knowing whether timm rows are linear-probe or full-finetune, the raw count of rows exceeding a threshold cannot be interpreted as a direct ranking against BYOL's method.

4. **The comparison numbers themselves are reproduction-sensitive.** BYOL notes that its own reproduction of the SimCLR-related supervised baseline (76.5%) matched the original paper, while the AutoAugment baseline reached 77.6% and MaxUp reached 78.9% [BYOL, p.18-19, Table 8], indicating these supervised numbers are themselves sensitive to exact training setup — so the simple threshold counts from timm don't by themselves establish how BYOL's representation quality compares to current supervised training practice.

**In short:** the query confirms that most (17–18/18) timm ResNet-50@224 rows meet or exceed BYOL's linear-eval number and the weaker supervised baseline, while fewer (13/18) meet the strongest cited supervised baseline — but the evidence does not establish what training protocol produced the timm numbers, so this is a comparison across different evaluation settings (frozen-linear-probe self-supervised vs. presumably full supervised fine-tuning) that the passages explicitly show to be highly sensitive to augmentation and training-recipe choices, not a clean measure of representation quality.

**Retrieved:** BYOL p.20-22 (0.74); BYOL p.19-20 (0.73); BYOL p.6 (0.73); BYOL p.6-7 (0.72); BYOL p.18-19 (0.68) | gold page hit: 1.00
**SQL:** `SELECT   SUM(CASE WHEN top1_val >= 74.3 THEN 1 ELSE 0 END) AS n_ge_74_3,   SUM(CASE WHEN top1_val >= 76.5 THEN 1 ELSE 0 END) AS n_ge_76_5,   SUM(CASE WHEN top1_val >= 78.9 THEN 1 ELSE 0 END) AS n_ge_78_9,   COUNT(*) AS total_resnet50_224_rows FROM model_results WHERE arch = 'resnet50'   AND img_size = 224;` | overlap with reference result: 1.00
*25.7 s*

## Q40 (text+table, cross-source, medium, answerable: yes)

**Question.** The ResNet paper says its 152-layer network has lower complexity than VGG-16/19. Using timm's measurements at 224 px, how do parameters, GMACs, throughput and top-1 of resnet152 compare with vgg16 and vgg19, and does lower FLOPs mean faster in this benchmark?

**Reference answer.** The paper says the 152-layer ResNet (11.3 billion FLOPs) has lower complexity than VGG-16/19 (15.3/19.6 billion FLOPs). timm: resnet152 has 60.19M parameters, 11.56 GMACs, 1,976.86 samples/s and tv_in1k top-1 78.33; vgg16 has 138.36M, 15.47 GMACs, 2,235.61 samples/s, top-1 71.594; vgg19 has 143.67M, 19.63 GMACs, 2,044.71 samples/s, top-1 72.4. So resnet152 has 2.3-2.4x fewer parameters, 1.34-1.70x fewer GMACs and higher top-1 (with torchvision weights), but its measured throughput is about 12% lower than vgg16 and 3% lower than vgg19 on this GPU. Lower FLOPs therefore did not mean higher throughput here; the paper's claim concerns FLOPs, not measured speed.

**System answer.** ## Complexity claim in the paper

The ResNet paper states: "the 152-layer ResNet (11.3 billion FLOPs) still has lower complexity than VGG-16/19 nets (15.3/19.6 billion FLOPs)" [ResNet, p.6-7].

## timm measurements at 224 px (from query)

| Metric | resnet152 | vgg16 | vgg19 |
|---|---|---|---|
| Params (M) | 60.19 | 138.36 | 143.67 |
| GMACs | 11.56 | 15.47 | 19.63 |
| Samples/sec (bs=1024) | 1976.86 | 2235.61 | 2044.71 |
| Top‑1 (val) | 78.33 – 82.818 (6 variants) | 71.594 | 72.4 |

**Params and GMACs** confirm the directional claim in the paper: resnet152 has fewer MACs than vgg16 and vgg19 (11.56 < 15.47 < 19.63 GMACs), consistent with the paper's statement that the 152‑layer ResNet has lower computational complexity than VGG‑16/19 [ResNet, p.6-7]. ResNet152 also has far fewer parameters (60.19M) than vgg16 (138.36M) or vgg19 (143.67M) — roughly 2.3–2.4× fewer.

**Throughput**: Despite having the lowest GMACs, resnet152 is actually the *slowest* of the three in this benchmark: 1976.86 img/sec vs. 2235.61 (vgg16) and 2044.71 (vgg19) img/sec. So:

- vgg16: highest throughput (2235.61), highest GMACs (15.47)
- vgg19: middle throughput (2044.71), highest GMACs (19.63)
- resnet152: lowest throughput (1976.86), lowest GMACs (11.56)

**Top‑1 accuracy**: Every resnet152 checkpoint in the table (78.33–82.818) outperforms both vgg16 (71.594) and vgg19 (72.4), by roughly 6–11 points.

## Does lower FLOPs mean faster here?

No — in this benchmark, **lower theoretical GMACs does not translate to higher measured throughput**. resnet152 has the lowest GMACs (11.56) of the three but the lowest samples/sec (1976.86), while vgg16, with the highest GMACs among the three alternatives is not the case — actually vgg19 has higher GMACs (19.63) than vgg16 (15.47) yet vgg16 is faster than vgg19, so throughput ordering doesn't track GMACs ordering at all here (vgg16 > vgg19 > resnet152 in speed, while GMACs order is resnet152 < vgg16 < vgg19).

This mismatch is plausible because resnet152's compute is spread across many more, narrower, sequentially-dependent layers (depth/bottleneck structure) [ResNet, p.6-7], whereas VGG uses fewer, wider, more parallelizable conv layers — architectural/hardware-utilization factors that the GMACs/FLOPs count alone does not capture. The provided passages (ResNet, ViT) don't give a direct explanation for *why* the mismatch occurs on this specific TPU/GPU hardware; the ViT appendix notes a similar general point that "real-world speed... is not always well predicted by theoretical FLOPs due to details like lane widths and cache sizes" [ViT, p.18-19], which supports the same conclusion but for ViT vs. ResNet comparisons, not vgg vs. resnet152 specifically.

**Summary**: The GMACs figures support the paper's complexity claim (resnet152 < vgg16 < vgg19), and resnet152 gets much higher accuracy with far fewer parameters/MACs — but on this particular timm benchmark, lower FLOPs/MACs does not translate into faster measured inference throughput.

**Retrieved:** ResNet p.6-7 (0.63); ResNet p.4 (0.62); ViT p.15-16 (0.61); ResNet p.3-4 (0.61); ViT p.18-19 (0.60) | gold page hit: 0.50
**SQL:** `SELECT   mr.arch,   mr.model,   mr.param_count_m,   bi.gmacs,   bi.samples_per_sec,   bi.batch_size,   mr.top1_val FROM model_results mr JOIN benchmark_infer bi   ON mr.arch = bi.arch AND mr.img_size = bi.img_size WHERE mr.arch IN ('resnet152', 'vgg16', 'vgg19')   AND mr.img_size = 224 ORDER BY mr.arch, mr.model;` | overlap with reference result: 1.00
*27.4 s*

## Q42 (text-only, conceptual, medium, answerable: yes)

**Question.** Does the MMLU paper attribute its models' accuracy mainly to parameter count? Use its GPT-3, UnifiedQA and smaller fine-tuned model comparisons.

**Reference answer.** Not mainly: size matters but is not sufficient. In few-shot GPT-3 (Table 1) the three smaller models are near random (Small 25.9%, Medium 24.9%, Large 26.0% against 25.0% for random) while the 175B X-Large model reaches 43.9% (about 37.7% zero-shot). But UnifiedQA, fine-tuned on other QA datasets and tested without further tuning, reaches 48.9% with 11B parameters, better than GPT-3 X-Large despite an order of magnitude fewer parameters, and its smallest 60M variant gets about 29.3%. In Appendix A.1 RoBERTa-base (125M) gets 27.9%, ALBERT-xxlarge (223M) 27.1% and GPT-2 (1.5B) 32.4%; UnifiedQA-60M beats RoBERTa and ALBERT with fewer parameters and UnifiedQA-3B (43.7%) beats GPT-2, which the authors say suggests T5's larger pretraining dataset helps. They conclude that model size is a key component but fine-tuning also helps; the data-size explanation is a suggestion, and the models differ in architecture, fine-tuning data and evaluation regime (GPT-3 few-shot, UnifiedQA tested under distribution shift), so it is not a controlled test.

**System answer.** No — the paper does **not** attribute accuracy mainly to parameter count. While it finds that scale matters for GPT‑3 specifically, its comparisons across model families show that fine-tuning and pretraining-data size are also key factors, and in some cases outweigh raw parameter count.

**Evidence that size matters (within GPT‑3 alone):**
"We find that the three smaller GPT-3 models have near random accuracy (around 25%). In contrast, we find that the X-Large 175 billion parameter GPT-3 model performs substantially better than random, with an accuracy of 43.9%." [MMLU, p.6-7]

**Evidence that size alone is NOT sufficient — UnifiedQA vs. GPT-3:**
UnifiedQA's largest model (11B parameters) beats GPT-3's few-shot X-Large (175B parameters) despite having roughly an order of magnitude fewer parameters:
"The largest UnifiedQA model we test has 11 billion parameters, which is slightly smaller than GPT-3 Large. Nevertheless, we show in Table 1 that it attains 48.9% accuracy. This performs better than the few-shot GPT-3 X-Large model, despite UnifiedQA have an order of magnitude fewer parameters... These results suggest that while model size is a key component for achieving strong performance, fine-tuning also helps." [MMLU, p.6-7]

**Evidence from smaller fine-tuned models — pretraining data size, not parameter count, explains differences:**
"RoBERTa-base attains an overall accuracy of 27.9%... ALBERT-xxlarge attains an accuracy of 27.1%... GPT-2 attains an accuracy of 32.4%... Compare this to UnifiedQA's smallest variant, which has just 60 million parameters and approximately 29.3% accuracy. It obtains higher accuracy than RoBERTa and ALBERT, even though it has fewer parameters. This suggests that its larger pretraining dataset enables higher accuracy. Likewise, UnifiedQA with 3 billion parameters attains 43.7%, while the similarly sized GPT-2 model with 1.5 billion parameters attains 32.4% accuracy. This again suggests that T5's larger pretraining dataset size (and therefore UnifiedQA's pretraining dataset size) can increase accuracy." [MMLU, p.11-12]

**Calculation check from Table 1** [MMLU, p.5-6]:
- UnifiedQA (small, ~60M params, fine-tuned): 29.3% avg
- GPT-2 (1,558M params, not fine-tuned on QA task in main table but ~32.4% per Appendix): still below UnifiedQA's larger variants despite comparable or greater size
- UnifiedQA (11B): 48.9% average vs. GPT-3 X-Large (175B, few-shot): 43.9% average — UnifiedQA (16x fewer parameters) outperforms GPT-3 X-Large.

**Conclusion:** The passages show a nuanced picture: among GPT-3 variants, larger size clearly correlates with higher accuracy [MMLU, p.6-7]. But across model families, parameter count alone does not determine accuracy — UnifiedQA's smaller fine-tuned models (both its 60M-parameter and 11B-parameter versions) outperform larger non-fine-tuned or differently-pretrained models (RoBERTa, ALBERT, GPT-2, and even 175B-parameter GPT-3), which the paper attributes instead to "larger pretraining dataset" size and the benefit of fine-tuning [MMLU, p.11-12; p.6-7]. Thus the paper explicitly states "model size is a key component... but fine-tuning also helps" [MMLU, p.6-7], indicating it does **not** attribute accuracy mainly to parameter count alone.

**Retrieved:** MMLU p.11-12 (0.74); MMLU p.6-7 (0.69); MMLU p.10-11 (0.65); MMLU p.5-6 (0.65); MMLU p.12-14 (0.63) | gold page hit: 1.00
*18.8 s*

## Q43 (text-only, cross-paper, hard, answerable: yes)

**Question.** MMLU, SWE-bench and FIRE-Bench each have to worry that a model may have seen benchmark content during training. What check does each paper run, what does it find, and how strongly does each paper state its conclusion?

**Reference answer.** MMLU (Appendix B.2): memorized questions would have low entropy and high accuracy, but accuracy and question entropy are not positively correlated (correlation between average log probability and accuracy r = -0.43 zero-shot, -0.56 few-shot), which 'suggests that our exact questions were not memorized'. The authors add that models still met text related to the questions through Wikipedia, and promise a list of question sources. SWE-bench (Section 5): resolve rates for PRs created before versus after 2023 in the oracle setting show little difference for most models (Claude 2 4.87% vs 4.23%, ChatGPT-3.5 0.49% vs 0.77%, SWE-Llama 13b 3.98% vs 3.85%), GPT-4 being the exception (1.96% vs 0.0%, on a 25% subset); the authors call this 'largely promising' since models are 'unlikely to cheat' by generating a more recent repository version, and note that new instances can be collected after a model's training date. FIRE-Bench (Section 5.4): F1 on tasks published before versus after each model's knowledge cutoff, stratified by difficulty (Table 6), shows no consistent advantage for pre-cutoff tasks; the authors call the analysis coarse (approximate cutoff dates, unknown training data, small per-category samples) and say it 'suggests the absence of a strong contamination signal rather than proving its absence'. The three checks measure different things (exact-question memorization versus date-based exposure) and none can rule contamination out, so their results are not comparable and no benchmark should be called cleaner on this evidence.

**System answer.** Based on the passages provided, I can only address this for **SWE-bench** and **FIRE-Bench**. The provided passages contain **no information about MMLU** at all—no mention of data contamination checks, decontamination procedures, or related findings for MMLU appears anywhere in the supplied material. I cannot answer that portion.

## SWE-bench

**Check run:** The passages do not describe a direct contamination check (e.g., string-matching against pretraining corpora) in the excerpts provided. The closest related safeguard is temporal: for the **development set**, the authors "filter the development set to keep task instances that were created after January 1, 2019" [SWE-bench, p.24-25], which separates dev-set collection from the main evaluation set methodology but is described as a filter for the dev set, not an explicit contamination test against training data of the evaluated models.

**Finding:** No explicit contamination finding is reported in these passages.

**Strength of conclusion:** No conclusion about training-data contamination is stated in the provided passages. The paper's stated empirical finding is instead about difficulty: "The best-performing model, Claude 2, is able to solve a mere 1.96% of the issues" [SWE-bench, p.1], which the authors use to argue the benchmark is challenging, but this is not framed in the excerpts as evidence against contamination.

**Overall:** The supplied SWE-bench passages do not establish a contamination check, finding, or conclusion on this topic.

## FIRE-Bench

The provided FIRE-Bench passages (pp.19-20) only cover benchmark-scale comparisons (Table 9, listing executed task counts across agent benchmarks) and the cross-domain extension (Appendix D, listing CV/VLM and neural-network-analysis papers in Table 10). **No passage addresses training-data contamination, memorization checks, or related findings for FIRE-Bench.**

## Summary of what the evidence shows

- **MMLU:** No evidence provided at all.
- **SWE-bench:** No explicit contamination check or finding is in the passages; only a temporal filter on dev-set creation dates (post-Jan 1, 2019) is mentioned, and a low solve rate (1.96% for Claude 2) is reported as a general difficulty result, not a contamination test.
- **FIRE-Bench:** No evidence on this topic is present in the supplied passages.

**I cannot answer the question as posed** because the evidence does not establish contamination checks, findings, or stated conclusions for any of the three benchmarks in the way the question requires. To answer fully, passages from MMLU's paper and from SWE-bench/FIRE-Bench sections specifically discussing data contamination (if they exist elsewhere in those papers) would be needed.

**Retrieved:** SWE-bench p.11-12 (0.65); FIRE-Bench p.19-20 (0.61); SWE-bench p.25-26 (0.59); SWE-bench p.1 (0.59); SWE-bench p.24-25 (0.59) | gold page hit: 0.00
*14.3 s*

## Q44 (text-only, conceptual, medium, answerable: yes)

**Question.** In SWE-bench's baseline experiments, how are files chosen as model context (BM25 versus an 'oracle'), and what does the paper find about whether giving the model more retrieved context helps?

**Reference answer.** The baselines either retrieve files with BM25 at three context limits (13k, 27k and 50k tokens), because dense retrieval is ill-suited to the very long keys and queries, or use an 'oracle' setting that supplies the files edited by the reference patch. BM25 recall of the oracle files rises with the context limit (average 29.58 / 44.41 / 51.06 for 13k / 27k / 50k), but Claude 2's resolve rate falls (1.96 / 1.87 / 1.22), and the authors say performance drops even though recall rises because models are ineffective at localizing problematic code; models do best on the shortest context. With the oracle retriever Claude 2 resolves 4.8% of issues, and in the 'oracle'-collapsed setting (oracle files, with code not directly modified by the PR collapsed except for +/-15 lines) GPT-4 rises from 1.3% to 3.4% and Claude 2 from 4.8% to 5.9%.

**System answer.** ## How context files are selected

SWE-bench's baseline systems use two methods to pick which files from a repository are given to the model as context:

1. **BM25 retrieval**: Models are evaluated "on all limits that fit within its context window," using BM25 to retrieve files, at different maximum context lengths (13k, 27k, 50k tokens) [SWE-bench, p.5-6].

2. **"Oracle" retrieval**: Instead of retrieving files algorithmically, the paper "'retrieve[s]' the files edited by the reference patch that solved the issue on GitHub." The paper notes this is "less realistic, since an engineer working on addressing an issue may not know a priori which files need to be modified," and also "not necessarily comprehensive since edited files alone may not include all the required context" [SWE-bench, p.5-6].

The paper compares the two: at the 27,000-token limit, "BM25 retrieves a superset of the oracle files" in about 40% of instances, but "in almost half of the instances with the 27,000-token limit, it retrieves none of the files from the 'oracle' context" [SWE-bench, p.5-6]. BM25 recall relative to oracle files increases with context length — e.g., "Any" file recall is 34.77% at 13k, 51.27% at 27k, and 58.38% at 50k tokens [SWE-bench, p.5-6, Table 3].

## Does more retrieved context help?

No — the paper finds that **more context does not help, and in fact performance worsens** as the context limit increases:

- "From observation, models perform best on the shortest context window, as shown in Table 2" [SWE-bench, p.5-6].
- Table 2 resolve rates by max context length show a clear decline:
  - Claude 2: 1.96% (13k) → 1.87% (27k) → 1.22% (50k)
  - SWE-Llama 7b: 0.70% (13k) → 0.31% (27k) → 0.00% (50k)
  - SWE-Llama 13b: 0.70% (13k) → 0.48% (27k) → 0.00% (50k)
  [SWE-bench, p.5-6, Table 2]

This is despite the fact that larger context windows give strictly higher BM25 recall against the oracle files (e.g., "Avg." recall rises from 29.58% at 13k to 44.41% at 27k to 51.06% at 50k) [SWE-bench, p.5-6, Table 3] — so retrieving more of the "right" files does not translate into better resolve rates.

The paper also observes a related phenomenon: "Difficulty correlates with context length" — chat models, though pretrained on long code sequences, are typically asked to generate shorter snippets with limited framing context, implying longer/noisier contexts make the task harder [SWE-bench, p.3-4].

Additionally, comparing oracle vs. BM25 results elsewhere: Claude 2 resolves 4.8% of issues with "oracle" retrieval versus only 1.96% with BM25 at best [SWE-bench, p.5-6], showing that **having the actually-relevant files (quality of context) matters much more than quantity of retrieved context** — giving the model more tokens of imperfect, BM25-retrieved context does not help and tends to hurt performance, whereas giving exactly the oracle files (even though fewer) improves results substantially.

The evidence does not provide a mechanistic explanation beyond these observations (e.g., it doesn't quantify why longer contexts hurt beyond noting the correlation and the general observation about models being asked to generate shorter snippets).

**Retrieved:** SWE-bench p.5-6 (0.78); SWE-bench p.25-26 (0.65); SWE-bench p.7-8 (0.65); SWE-bench p.5-6 (0.65); SWE-bench p.3-4 (0.62) | gold page hit: 1.00
*16.3 s*

## Q45 (text-only, cross-paper, medium, answerable: yes)

**Question.** BYOL reports that its accuracy stays stable over a wide range of batch sizes. What does BYOL say causes the drop at smaller batch sizes, and where does the Batch Normalization paper say the statistics used for normalization come from during training?

**Reference answer.** BYOL (Figure 3a, batch sizes 128 to 4096): BYOL's performance remains stable from 256 to 4096 and only drops for smaller values 'due to batch normalization layers in the encoder'; a footnote says the only dependency on batch size in its training pipeline sits within the batch normalization layers. SimCLR, by contrast, deteriorates rapidly as the batch size falls, likely because there are fewer negative examples. BatchNorm paper: because training uses mini-batches, each mini-batch produces estimates of the mean and variance of each activation, and these statistics are used for the normalization and can fully participate in the gradient backpropagation. So during training a batch-normalized layer normalizes each example with statistics estimated from its mini-batch, which is where BYOL locates its batch-size dependence. Neither paper analyses why small batches hurt: BYOL does not explain the drop beyond naming the BN layers, and the BatchNorm paper does not discuss small-batch performance or BYOL, so the link is an inference from the two papers rather than a claim either makes.

**System answer.** **BYOL's explanation for the drop at smaller batch sizes:**
BYOL states that its performance "remains stable over a wide range of batch sizes from 256 to 4096, and only drops for smaller values due to batch normalization layers in the encoder" [BYOL, p.7-8]. This is reiterated in the appendix, where the authors write: "we think that the drop in performance at batch size 64 in table 16 is mainly related to the ill behaviour of batch normalization at low batch sizes" [BYOL, p.25-26].

**Source of normalization statistics in the Batch Normalization paper:**
The passage provided from the Batch Normalization paper [BatchNorm, p.8] does not directly state, in the excerpt given, where the normalization statistics come from during training (that detail would normally be in the main algorithm description, not in the provided conclusion/discussion section). What the passage does say is that "Batch Normalization... normalize[s] activations ... for each mini-batch, and backpropagate[s] the gradients through the normalization parameters" [BatchNorm, p.8], implying the statistics are computed per mini-batch, and that "deterministic inference... does not depend on the mini-batch" [BatchNorm, p.8] (indicating that at inference, unlike training, mini-batch statistics are not used).

**Conclusion:** The evidence establishes that BYOL attributes its batch-size-dependent performance drop to batch normalization layers in the encoder. For the Batch Normalization paper, the provided passage only shows that normalization during training is applied "for each mini-batch" [BatchNorm, p.8] and contrasts this with inference, which "does not depend on the mini-batch" [BatchNorm, p.8]; it does not contain the paper's explicit statement (typically found in the method section) that training statistics are computed as the mean and variance of the current mini-batch. If you need that explicit statement, a passage from the paper's method/algorithm section would be required.

**Retrieved:** BYOL p.29-30 (0.80); BatchNorm p.8 (0.65); BYOL p.7-8 (0.65); BYOL p.25-26 (0.65); BYOL p.28-30 (0.64) | gold page hit: 0.67
*10.0 s*
