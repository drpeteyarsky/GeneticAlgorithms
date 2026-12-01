---
id: QA-RERUN-CALC-011
type: review
author_role: qa-reviewer
milestone: M3.3
version: 2
status: draft
owner: team
inputs: [CALC-011 (v1; v3 for the addendum), SPEC-TECH-001 (v4, section 11; v5.1 11.1 and 11.6.1 for the addendum), F-0157, D-0010 (notes section 3), build/prototypes/solver/, build/calcs/CALC-011-timing-calibration/ (calc011-raw.json, calc011-raw-s3.json), _runs/D-0009-qaWTQ/calc011-raw-qa-rerun.json]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, planner]
---

# QA review QA-RERUN-CALC-011 of CALC-011 v1 (T-M3.3-21, window WT-Q)
Verdict: pass with fixes

The notebook reproduces as a calculation: it ran end to end from a clean kernel with no errors, and every deterministic item repeats exactly. Its statistical conclusions do not all repeat. The A/A acceptance of rule 2a fails on my run, and the flag list differs. I raise F-0177 for both. The "pass with fixes" verdict means: the notebook itself is sound, but CALC-011 v2 and T-M3.3-18 must not rely on the within-series 2 × RSE alone (F-0177).

## What I ran
- **Copy.** I copied `build/calcs/CALC-011-timing-calibration.ipynb` unchanged to my run folder as `_runs/D-0009-qaWTQ/CALC-011-rerun.ipynb`. SHA-256 of the copy before the run: `a8eb404010e5191a9f4f22fba006c68d919c6ac5a83b9daa341ab07c29a33fdf` (identical to the workspace file).
- **Raw-times file.** The notebook writes its raw file to a fixed workspace path. So that the original `calc011-raw.json` was never touched, I ran the kernel in a private mount namespace (`unshare -m`) with my run folder's file bind-mounted over that path. The original's SHA-256 was `d698ff87…660ac` before and after the run. My raw file is `_runs/D-0009-qaWTQ/calc011-raw-qa-rerun.json` (SHA-256 `6adeee14…dbbe53`).
- **Command.** `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1`, `CALC011_SMOKE` unset. It ran 15:17:31 to 15:32:15 UTC (884 s).
- **Comparison.** I compared the two raw files with the notebook's own definitions (worker `describe`, the reference-reading prefix rule, rerun and flag rules).

## Idle machine and BLAS threads
| When | 1-min | 5-min | 15-min |
|---|---|---|---|
| Before I started (15:16:59) | 0.09 | 0.11 | 0.59 |
| Just before launch (15:17:30) | 0.05 | 0.10 | 0.57 |
| Notebook start (kernel running) | 0.13 | 0.11 | 0.57 |
| During, per series (1-min, before / after) | 0.13–1.15 | | |
| Notebook end (15:32:15) | 1.01 | 0.99 | 0.88 |
| After (15:32:53) | 0.52 | 0.86 | 0.84 |

The load stayed below the notebook's limit of 1.5 throughout; about 1 is the run's own child. Only reading-and-writing agents ran alongside. All 28 series and 56 children reported **1 OpenBLAS thread**, with the three thread variables set to 1; no series is void. Same machine record (Xeon 2.10 GHz, 4 logical CPUs, Python 3.13.18, numpy 2.5.3, scipy 1.18.1, scipy-openblas 0.3.34), same commit `2de313f9`, same key-file and worker hashes, same arguments.

## Does each item repeat?

| Item | Repeats? | Note |
|---|---|---|
| Export check, file hashes, commit, worker hash | yes, exactly | 674 files each, identical |
| Number of series (24 + 2 reruns + 2) and children (56) | yes, exactly | |
| CALC-002 recomputation (item 3) | yes, exactly | 1.1% to 22.5%, median 9.8%, 45.0 / 54.3 / 65.7% |
| Budget arithmetic (423 s per side) | yes, exactly | this session's medians give 375 s (CALC-011: 373 s) |
| Wall time | yes, closely | 884 s against 876 s |
| Pair (call) counts per series | no, not expected | set by a 10 s time rule, so they track speed: e.g. headline 63 / 63, 240 / P = 1 309 / 301, 560 / P = 1 105 / 96; equal at every configuration where the 7-pair floor binds |
| Iteration counts | cannot check | the paired series records times only; neither run records solve or iteration counts (rule 7 asks that these repeat) |
| Headline and 560 / P = 64 A/A medians, within CALC-011's 2 × RSE | yes, 7 of 8 | fails at 560 / P = 64 pass 2 (see below) |
| δ within CALC-011's 2 × RSE | yes at judged pass 1; no at pass 2 | see below |
| Rule 2a acceptance | **no** | fails at 3 of 4 reference-reading series; F-0177 |
| Flag list | **no** | 240 / P = 16 flagged (v4 and v3), 240 / P = 1 flagged (v3); F-0177 |

## A/A statistics at the headline and 560 / P = 64 (judged series)

| Case, reading | CALC-011: n, median, Q1, Q3, δ, 2 × RSE | QA rerun: n, median, Q1, Q3, δ, 2 × RSE | \|Δ median\| vs CALC-011 2 × RSE | \|Δ δ\| | 2a on rerun |
|---|---|---|---|---|---|
| 240 / P75 / 1, pass 1, ref | 63, 1.016, 0.945, 1.144, 0.144, 4.6% | 63, 1.031, 0.949, 1.108, 0.108, 3.6% | 0.015 ≤ 0.046 yes | 0.036 ≤ 0.046 yes | fails (median) |
| same, both | 66, 1.006, 0.939, 1.138, 0.138, 4.5% | 65, 1.021, 0.941, 1.107, 0.107, 3.8% | 0.015 ≤ 0.045 yes | 0.031 yes | fails (median) |
| 240 / P75 / 1, pass 2, ref | 64, 1.002, 0.946, 1.086, 0.086, 3.2% | 63, 1.031, 0.917, 1.170, 0.170, 5.7% | 0.029 ≤ 0.032 yes | 0.084 > 0.032 **no** | fails |
| 560 / P64 / 1, pass 1, ref | 10, 0.987, 0.952, 1.070, 0.070, 7.0% | 10, 1.023, 0.970, 1.067, 0.067, 5.6% | 0.036 ≤ 0.070 yes | 0.003 yes | fails |
| same, both | 10, 0.987, 0.952, 1.070, 0.070, 7.0% | 11, 0.999, 0.967, 1.063, 0.063, 5.4% | 0.012 yes | 0.007 yes | passes |
| 560 / P64 / 1, pass 2, ref | 11, 1.004, 0.972, 1.028, 0.028, 3.2% | 11, 0.962, 0.918, 1.016, 0.082, 5.7% | 0.042 > 0.032 **no** | 0.054 > 0.032 **no** | fails |

The two-sample limit 2 × √(RSE₁² + RSE₂²) holds at all eight rows. The pass 1 / pass 2 check within my run (item 2) agrees for the A/A median ratio at both cases, and misses for v0-aa's own median at 560 / P = 64 (6.41% against 3.91%), as CALC-011 missed one of six. The bootstrap RSE is 1% to 35% larger than the formula's at seven of the eight rows (headline pass 1: 1.80% against 2.09%; 560 / P = 64 "both": 2.68% against 3.62%), so the 0.93 formula is somewhat optimistic on this run.

What I conclude: medians and δ repeat within the scatter one series shows, but that scatter is larger than one series' 2 × RSE says. Over all 28 A/A series, 7 have a median more than 2 × RSE from 1, in CALC-011's data and in mine alike (about 1.4 expected). This is the root of the rule 2a failure and of the flag difference, and it bears on F-0157's ruling. I record it as **F-0177** (major, to the Architect).

Resolution over the grid on my run (judged, reference): the band resolves 0.10 at 17 of 24 and 0.05 at 5 of 24; the median resolves 0.10 at 24 of 24 and 0.05 at 14 of 24 (CALC-011: 14, 3, 24, 13). The D-0008 5% trigger holds on both runs.

## Flag list
| Reading | CALC-011 | QA rerun |
|---|---|---|
| v4, ref (ratio, after rerun) | none | 240 / P16 / 1 (30.9%) |
| v4, both | none | 240 / P16 / 1 (33.4%) |
| v3 (v0 own, after rerun) | none | 240 / P1 / 1 (37.1%), 240 / P16 / 1 (28.0%) |
| Configurations rerun | 560 / P1 / 1, 764 / P1 / 1 | 240 / P1 / 1, 240 / P16 / 1 |

Rule 8's "more than 3 of 24" trigger does not hold on either run, and the headline is not flagged on either. The differences are at short-call configurations (0.03 to 0.07 s per call), where both runs show the largest per-series offsets; I explain them by the between-series scatter of F-0177, not by a fault in the notebook.

## Record for F-0157: every configuration on my run, reference reading
A/A ratio statistics. "p1" is the first pass-1 series, "rerun" its rule 3 rerun (judged where present), "p2" pass 2.

| Configuration | Series | n | median | Q1 | Q3 | δ | 2 × RSE |
|---|---|---|---|---|---|---|---|
| 240 / P1 / 1 | p1 | 309 | 1.006 | 0.920 | 1.095 | 0.095 | 1.8% |
| 240 / P1 / 1 | rerun | 316 | 1.009 | 0.968 | 1.057 | 0.057 | 0.9% |
| 240 / P16 / 1 | p1 | 152 | 1.007 | 0.952 | 1.137 | 0.137 | 2.8% |
| 240 / P16 / 1 | rerun | 140 | 1.108 | 0.923 | 1.265 | 0.265 | 4.9% |
| 240 / P64 / 1 | p1 | 67 | 0.993 | 0.915 | 1.074 | 0.085 | 3.6% |
| 240 / P75 / 1 | p1 | 63 | 1.031 | 0.949 | 1.108 | 0.108 | 3.6% |
| 240 / P75 / 1 | p2 | 63 | 1.031 | 0.917 | 1.170 | 0.170 | 5.7% |
| 240 / P256 / 1 | p1 | 23 | 1.016 | 0.929 | 1.146 | 0.146 | 8.3% |
| 560 / P1 / 1 | p1 | 105 | 0.964 | 0.839 | 1.061 | 0.161 | 4.2% |
| 560 / P16 / 1 | p1 | 34 | 0.947 | 0.917 | 0.989 | 0.083 | 2.4% |
| 560 / P64 / 1 | p1 | 10 | 1.023 | 0.970 | 1.067 | 0.067 | 5.6% |
| 560 / P64 / 1 | p2 | 11 | 0.962 | 0.918 | 1.016 | 0.082 | 5.7% |
| 560 / P75 / 1 | p1 | 9 | 1.004 | 0.943 | 1.031 | 0.057 | 5.5% |
| 560 / P256 / 1 | p1 | 7 | 1.006 | 0.984 | 1.007 | 0.016 | 1.6% |
| 764 / P1 / 1 | p1 | 68 | 1.031 | 0.989 | 1.076 | 0.076 | 1.9% |
| 764 / P16 / 1 | p1 | 19 | 1.027 | 1.005 | 1.076 | 0.076 | 2.9% |
| 764 / P64 / 1 | p1 | 7 | 0.969 | 0.961 | 1.007 | 0.039 | 3.3% |
| 764 / P75 / 1 | p1 | 7 | 1.015 | 0.987 | 1.042 | 0.042 | 3.8% |
| 764 / P256 / 1 | p1 | 7 | 0.998 | 0.980 | 1.015 | 0.020 | 2.5% |
| 240 / P1 / 8 | p1 | 45 | 1.009 | 0.873 | 1.108 | 0.127 | 6.4% |
| 240 / P16 / 8 | p1 | 21 | 1.032 | 0.935 | 1.052 | 0.065 | 4.6% |
| 240 / P64 / 8 | p1 | 10 | 0.942 | 0.916 | 0.977 | 0.084 | 3.8% |
| 240 / P75 / 8 | p1 | 8 | 1.046 | 1.018 | 1.107 | 0.107 | 5.6% |
| 240 / P256 / 8 | p1 | 7 | 1.030 | 0.957 | 1.040 | 0.043 | 5.7% |
| 560 / P1 / 8 | p1 | 13 | 0.946 | 0.926 | 1.020 | 0.074 | 5.1% |
| 560 / P16 / 8 | p1 | 7 | 1.016 | 0.979 | 1.067 | 0.067 | 6.1% |
| 764 / P1 / 8 | p1 | 9 | 1.100 | 1.013 | 1.184 | 0.184 | 9.6% |
| 764 / P16 / 8 | p1 | 7 | 1.007 | 0.972 | 1.064 | 0.064 | 6.4% |

The "both" reading and every raw time are in the raw file, and in the executed copy's output cells.

## Notebook audit (House standards)
All C13 sections are present; inputs have sources and units; assumptions are stated; each code cell has a Markdown lead-in; functions have docstrings. Two readability points, not raised as separate findings:
- The raw-file path is fixed to the workspace, so a rerun of the unchanged notebook overwrites the original raw record. A path taken from an environment variable (default unchanged) would make QA reruns safe without a mount trick. This is for the Engineer's v2.
- "How to reproduce" says pair counts repeat "only roughly", while the T-M3.3-21 check asks for call and iteration counts to repeat exactly. Pair counts are time-set and cannot; iteration counts are not recorded. v2 should say which counts are meant to repeat, and record solve and iteration counts if rule 7 is to be checked here.

## Findings
- **F-0177** (design-concern, major, to the Architect): A/A acceptance fails on the rerun, and A/A medians scatter between series far beyond 2 × RSE (7 of 28 series beyond 2 × RSE in both runs); the flag list changed. Bears on the F-0157 ruling and on CALC-011 v2's "pairs needed".

---

# Addendum (v2): re-execution of CALC-011 v3 from raw times (T-M3.3-23, extended; D-0010, window after WT-AA)
Verdict on CALC-011 v3: pass with fixes

Every number the Architect will set in v6 reproduces exactly from the stored raw times. That covers σ_b, σ_p, σ_c, the order and path effects, the case verdict, k, n_s and the session times, for both the v2 "pairs needed" section and the new S3 section. I also recomputed the key numbers with my own code, written from SPEC-TECH-001 v5.1 11.6.1 and not from the notebook's code, and they agree. The formulas in the notebook are those of 11.6.1. One point needs a fix before v6 relies on the verdict. The case (i) / (iii) split depends on how "the upper 90% bound" of σ_c is read, and the notebook does not state its reading. I raise this as **F-0190**.

## What I ran
- **Copy.** I copied `build/calcs/CALC-011-timing-calibration.ipynb` (v3) unchanged to `_runs/D-0010-qa011/CALC-011-rerun-v3.ipynb`. SHA-256 of the copy before the run: `4a20d5f7c329b1f2bdde685bcbe8c22436c723b0743093b1de1d4c5fc5c48495`. This is identical to the workspace file. After execution the copy's SHA-256 is `56b1b4d3…62c433` (new execution metadata only; see the comparison below).
- **Raw files (read only), SHA-256 before and after my run, unchanged:**
  - S1 `build/calcs/CALC-011-timing-calibration/calc011-raw.json`: `d698ff87…660ac`;
  - S2 `_runs/D-0009-qaWTQ/calc011-raw-qa-rerun.json`: `6adeee14…dbbe53`;
  - S3 `build/calcs/CALC-011-timing-calibration/calc011-raw-s3.json`: `80a17aad5e7d5fb72003b9d993b637b38708f68d8625e77daa74f25ea8f990e7`. The notebook's own check in S3 step 1 passed.

  In raw-times mode the notebook writes nothing. Its `save()` returns early, and the S3 cell writes only in timing mode. So no mount trick was needed this time.
- **Command.** From the workspace root: `CALC011_FROM_RAW=1 jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 _runs/D-0010-qa011/CALC-011-rerun-v3.ipynb`, with a fresh kernel. `CALC011_S3_TIME` and `CALC011_SMOKE` were unset. It ran from 17:12:52 to 17:13:16 UTC (24 s), with no errors. Nothing was timed.
- **Comparison.** I compared the text of every code-cell output in my executed copy with the recorded v3 notebook. All 71 cells have identical sources. **Every code-cell output is identical in text, in the v1, v2 and v3 sections alike (0 of 31 code cells differ).** The fixed seeds (0, 11, 12, 13, 14) make the bootstraps and permutations repeat exactly.
- **Independent recomputation.** I wrote short scripts from 11.6.1 and the raw files only: the reference prefix, (1), (7), the v2 split, the OLS effects, the F tests, the permutation test with my own seed, and the (9) design search by brute force over k and n_s. They are kept in my run folder as `indep.py`, `design_chk.py` and `up.py`.

## Do the v6 numbers repeat?

| Item | Notebook v3 (recorded) | My clean-kernel rerun | My independent code |
|---|---|---|---|
| v2: pooled σ_b, S1 + S2 (N = 56) | 0.0351 (90%: 0.0227 to 0.0436) | identical | 0.0351 |
| v2: σ_p, σ_c (S1 + S2) | 0.0238, 0.0257 | identical | 0.0238, 0.0257 |
| v2: session per candidate, pooled point, option A / B / A with k ≥ 3 | 1915 / 1835 / 1957 s; 11.7: 3 × 81, 81 s | identical | 1915 / 1835 / 1957 s; 3 × 81 |
| v2: S1 alone, S2 alone (option A) | 2120 s, 1407 s | identical | 2120 s, 1407 s |
| v2: judged designs, pooled, option A | 240/P75 1 × 63; 560/P16 3 × 34; 560/P64 4 × 11; 560/P75 3 × 11; 560/P256 3 × 7; 764/P16 4 × 19; 764/P64 4 × 8; 764/P75 3 × 7; 764/P256 3 × 7; 560/P16/8 5 × 7; 764/P16/8 4 × 7 | identical | identical |
| S3: series, children, BLAS threads, void | 40, 80, [1], none | identical | 40 series; 2 per configuration × cell; every pair of positions sums to 39 (mirror order holds) |
| S3: order effect (R first − C first) | −0.0137, SE 0.0149 (0.92 SE), perm. p 0.237 | identical | −0.0137, SE 0.0149 |
| S3: path effect (R from v0 − R from v0-aa) | −0.0289, SE 0.0149 (1.94 SE), perm. p 0.068 | identical | −0.0289, SE 0.0149 |
| S3: interactions o×p, o×cfg, p×cfg | p 0.79, 0.67, **0.0005** | identical | identical (F 0.07, 0.60, 6.91) |
| S3: path effect at 560 / P = 16 / 1 | −0.147 (SE 0.025) | identical | −0.1470 |
| S3: configuration effect under alternation | perm. p 0.9488; F(4, 33) 0.18, p 0.945 | identical | perm. p 0.9485 (own seed); F p 0.9451 |
| S3 alone: σ_b, σ_p, σ_c | 0.0389, 0.0417, 0 | identical | 0.0389, 0.0417, 0 |
| Pooled S1–S3 (N = 96): b̂, σ_b, σ_p, σ_c | +0.0018, 0.0371, 0.0372, 0 | identical | identical |
| Pooled σ_c, upper end of the 90% interval (p95 of 4000 cluster resamples, seed 11) | 0.0188; 2 × = 0.0377 | identical | 0.018846 (seed 11); 0.0188 and 0.0186 with seeds 101 and 202 |
| Case verdict | (iii), by the final `else` branch | identical | identical **under the notebook's reading** (see F-0190) |
| S3 step 5, k ≥ 3, case (iii) model (σ_p 0.0372, σ_c 0) | 240/P75 (g 0.10) 3 × 65; 11.7 PL 4 × 65, 86 s; 560/P16 5 × 34; 560/P64 5 × 13; 560/P75 4 × 9; 560/P256 3 × 7; 764/P16 4 × 21; 764/P64 4 × 9; 764/P75 3 × 9; 764/P256 3 × 9; 560/P16/8 5 × 8; 764/P16/8 4 × 7 | identical | identical, with the same 2 × SE to 0.01% |
| Session per candidate, case (iii) model / σ_c = 0 model / σ_c upper | 2292 s / 2279 s / 4521 s (cap 2500 s) | identical | 2292 / 2279 / 4521 s (exact upper bound) |

The conclusions text of v3 (items 1 to 8) matches these outputs. I checked every number in it against the outputs, including the 560 / P = 16 path halves (0.912 to 0.949 against 1.020 to 1.133). There is one exception: the pre-window load average of 0.00 at 16:48 UTC is not in any output or in the raw file (the recorded start value is 0.237). I cannot check it. It does not affect a result.

## Are the formulas those of 11.6.1?
- **(1) RSE** = 0.93 × (IQR / m) / √n: yes. `rse_formula` asserts it against the worker's own value for every series.
- **(7) σ_b** = √max(0, Σ[(m_j − 1 − b̂)² − (RSE_j m_j)²] / (N − 1)): yes (`sigma_b_hat`). In v3 the pool is extended to S1 to S3, as (7)'s last sentence asks.
- **(8) b̂ and its SE** √[(σ_b² + w̄²) / N], with w̄² the mean of (RSE_j m_j)², and the acceptance |b̂| ≤ 2 SE: yes (`bias_test`). The S3 bias line uses the S1 + S2 σ_b (0.0351), not the S1-to-S3 one. It is for information only, and is labelled so.
- **(9) design:** SE(k, n_s) = √[(σ_b² + (0.93 q_r / √n_s)²) / k], 2 × SE < g strictly, and k > (2σ_b / g)². The search is exact: I matched it by brute force at every judged row. Three departures are stated in the notebook and ruled in D-0010:
  - the time minimised includes the per-series overhead;
  - k ≥ 3 at the threshold-judged configurations (F-0181);
  - in case (iii) a term σ_c that does not average down, SE² = σ_c² + (σ_p² + w̄²) / k (D-0010 section 3, F-0180 option 2).

  The pooled σ_b is used, not the per-class values, as the F-0181 ruling asks.
- **(10) χ² check** s_k² > (σ_b² + w̄²) χ²_{k−1, 0.99} / (k − 1): yes (v2 Step 6).
- **σ_p / σ_c split** (v2 Step 6): this is not an 11.6.1 formula. D-0010 uses it by name. I checked that its bias correction is right: for independent within-series errors, E[Σ_j (e_j − ē)²] = ((k − 1) / k) Σ_j w_j².

## What the reproduction shows that v6 should know
- **The verdict is (iii) only by the default branch, and it is fragile.** The configuration effect does not survive alternation (p = 0.95), and the pooled σ_c is 0 at its point value. Case (i) fails only on its second condition, 2 × 0.0377 against 0.035. Case (ii) fails because the path main effect is 1.94 SE, not 2. The case (iii) model therefore gives almost the v5.1 numbers: 2292 s against 2279 s. The Engineer has raised F-0187 on the case reading and the path effect. I did not have F-0186 or F-0187 among my inputs, so I have not reviewed them.
- **The bound's reading decides the case (F-0190).** The notebook takes "the upper 90% bound" to be the 95th percentile of the cluster bootstrap, that is the upper end of a two-sided 90% interval. Read as a one-sided 90% upper bound, which is the 90th percentile, it is 0.0163, so 2 × = 0.0327 < 0.035, and **case (i) holds** (0.0323 to 0.0329 over three seeds). The p95 reading gives 0.0371 to 0.0377 over the same seeds. So each reading is stable under Monte Carlo error, and they disagree. Also, 53% of the bootstrap resamples give σ_c = 0 exactly, so the bound comes from a distribution piled up at zero.
- **The σ_c-upper session time also depends on that reading.** It is 4521 s with p95 and 3551 s with p90, and both exceed the 2500 s cap. If v6 plans on an upper σ_c rather than the point value, the cap fails either way.
- **Path × configuration (p = 0.0005) does not bias the verdict's test.** Each configuration's S3 mean averages both paths equally, so the interaction cancels there. It does raise the within-configuration σ_p (0.024 in S1 + S2 against 0.037 pooled), and through it every k above. This bears on F-0187.

## Readability points (not raised as findings)
- "How to reproduce" lists the seeds as 0, 11, 12 and 13. v3 also uses 14 (the Inputs table says so).
- The v2 text and code still call any new timing-mode run of the v1 cells "sample S3". `SAMPLES["S3"] = RAW` in Step 1 would now clash with v3's S3 label in `POOL3` if someone ran the v1 cells in timing mode. This is harmless in raw-times mode, but it should be renamed.

## Findings (addendum)
- **F-0190** (spec-gap-technical, major, to the Team Lead): D-0010 section 3 does not say which "upper 90% bound" of σ_c it means. The notebook's reading (p95) gives case (iii). The one-sided reading (p90) gives case (i). The notebook should state its reading, and the Team Lead should confirm which one the rule meant.
