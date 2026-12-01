---
id: QA-RERUN-CALC-007
type: review
author_role: qa-reviewer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [CALC-007 (v5), "build/prototypes/solver/ (v0, L4, Lv, slots, timing_worker.py; read in place)", "SPEC-TECH-001 (v6.3)", "log/decisions.md (row 14)"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, planner]
---

# QA review QA-RERUN-CALC-007 of CALC-007 v5 (rerun and re-timing, T-M3.3-15 reduced)
Verdict: pass with fixes

**Everything repeats.** Every number from the clean-kernel rerun is the same as recorded. Both timed readings, taken again in my own window WT-4, fall within 2 × SE of the recorded ones, in both directions. Neither verdict changes: L4 is still clearly slower than v0, and Lv's cost is still within the 5% limit. The selection ("keep the v0 method", 11.5 step 4) follows from the recorded outputs. I raise one polish finding (F-0249). It changes no result.

No verdict changed, so I did not need to alert the Liaison or the Team Lead early.

## 1. Clean-kernel rerun of the non-timing cells

**What I ran.**
- **Copy.** I copied `build/calcs/CALC-007-solver-candidates.ipynb` v5 byte for byte to my scratch folder.
- **SHA-256 before the run:** `10ca9cc6da6644c2ff25e53f3e212e2382d3234cc7f9c5c086a29d25c75b01ff`. This matches the workspace file and my input copy, both before and after my work.
- **Command.** `PYTHONDONTWRITEBYTECODE=1 jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1800 <copy>`, with a fresh kernel.
- **When.** 2026-12-01, 22:04:05 UTC. It took 8.4 s and exited 0, with no cell errors. The 1-minute load average was 0.16 at the start.
- **SHA-256 after the run:** `b17e9d8cdc184a808075642ea413925489eb667f02b4fedb628d74e0d150241a`. The file hash changes because the run writes new execution timestamps. I compared the output text, not the file hash.
- **The run made no new solve.** `RUN_PIPELINE` and `RUN_M36` are False and every saved output exists. No notebook cell writes a file.
- **No side effects.** After the run, no file in the workspace outside my run folder was newer than my inputs. No bytecode was written.
- **Archived.** The executed copy is in `_runs/D-0013-qaWT4/rerun/exec.ipynb`.

**How I compared.** I checked all 103 cells. Every cell's source is unchanged. For each of the 43 code cells, I joined its output text and compared it with the recorded output text, character for character. All 43 are identical. In three cells (18, 32 and 42), Jupyter split the printed text into chunks at different points. The joined text is still identical.

The timing cells only read raw files. They were run too, and they repeat as well. That includes the raw-file hashes printed in the D-0013 setup cell.

| Kind of number | Where | Repeats? |
|---|---|---|
| Input and export hashes, build-note checks, code-review copy checks | setup cells 6, 8, 38, 58 | yes, exactly |
| Control: cheb-v0 bit-identical to v0; v0 under class_check v3; lean-export identity | cells 14, 60, 62, 64 | yes, exactly |
| Class verdicts under all five modes, class N, float32 rule (M3.3, M3.6, L4) and final verdicts (T-M3.6-9) | cells 16, 28, 44, 68, 70 | yes, exactly (C1 N; C1a, C1b, C4, C1a+C1b S; L4 S final; pl-cheb-v0 and pl-c1 S final; pl-c1a and pl-c1a+c1b not final) |
| Largest changes, worst ratios, outside-class-S lists, counts and costs | cells 18, 20, 22, 24, 46, 48 | yes, exactly |
| Robustness: cap hits, maximum iterations, lost searches | cells 26, 50, 66 | yes, exactly (0 everywhere for c4 and L4) |
| V-13 results | cells 30, 52, 68 | yes, exactly. Only c4 and L4 pass. v0, c1 and c1b each fail 1 map (764 hot rodded); c1a and c1a+c1b fail 19 maps |
| Rank figures (Kendall tau, top-10% overlap, largest change in F) | cells 32, 34, 68 | yes, exactly (all tau 1.0000, overlap 1.00; for L4, the largest \|F(L4) − F(c4)\| is 3.21e-11) |
| Timing statistics from the raw files (pre-check, WT-AA, WT-2, WT-P) | cells 74 to 96 | yes, exactly |
| Selection, speed table, M3.6 facts | cell 99 | yes, exactly; its closing asserts hold |

## 2. Re-timing in window WT-4

**Window.**
- **Machine state.** I was alone on the machine (4 logical processors). The workspace was committed. The 1-minute load average was 0.13 to 0.15 before the window, and nothing else was running (I checked `ps`).
- **When.** L4 ran 22:04:55 to 22:08:52 UTC (236 s), then Lv 22:08:52 to 22:10:21 UTC (89 s). This was after the rerun in section 1 had finished.
- **Load.** The load average rose to about 1.0 during the window. That comes from the window's own worker pair.

**Tool.**
- **Worker.** I used `timing_worker.py` with SHA-256 `fce00986…ac421a`, the reviewed hash that CALC-007 checks against. I ran it from the same `slot-a/` and `slot-b/` copies as the recorded windows. The slot tree digests are the same: v0 `9ae9360f…`, L4 `873ff4ac…`, Lv `7b977b73…`.
- **Plan.** A short driver (`_runs/D-0013-qaWT4/rerun/wt4.py`) calls the worker's own `d0013_plan` and `run_session`. It keeps only the 240 / P = 75 / 1-cycle configuration of the WT-2 and WT-P plans, and it drops the information series. So k, n_s, the cycle of four, the spawn order, the slots and the stopping and stability rules are the worker's own.

**Analysis.**
- **Statistics.** `_runs/D-0013-qaWT4/rerun/analyse.py` executes CALC-007's own cell-74 functions (`series_stats`, `judged_reading`) on both the recorded and the new raw files. So every statistic is computed by the 11.6.1 code the notebook uses.
- **Raw files.** `_runs/D-0013-qaWT4/WT-4-L4.json` (SHA-256 `00496256…85ce7e`) and `WT-4-Lv.json` (`42675f73…37ed7b23`).
- **Window record.** Every child ran at 1 BLAS thread. No series was void, replaced or flagged. The highest IQR / median was 15.9%, against the 25% limit.

### L4 against v0, headline, 3 × 65 (11.3 (a), class S bar 1.3x)

| | Series medians r | M | SE | M ± 2 × SE | (10) check | D (SE) |
|---|---|---|---|---|---|---|
| Recorded (WT-2) | 0.1503, 0.1558, 0.1513 | 0.1525 | 0.0215 | [0.1094, 0.1955] | passed | −0.0050 (0.0456) |
| QA rerun (WT-4) | 0.1531, 0.1546, 0.1462 | 0.1513 | 0.0215 | [0.1083, 0.1943] | passed | −0.0049 (0.0456) |

- **Each M lies within the other run's 2 × SE.** The two M values differ by 0.0012. Each run's 2 × SE is 0.0430. **This repeats.**
- **Verdict unchanged.** M is far below 1.3, so L4 does not meet the bar. M + 2 × SE < 1.0, so L4 is clearly slower than v0. L4 takes 6.6 times v0's time (median calls 0.934 s against 0.142 s). The assignment's stop rule is not triggered.

### Lv against v0, headline, 4 × 65 (11.7 item 1, cost rule)

| | Series medians c | M = c | SE | [c_lo, c_hi] | (10) check | D (SE) |
|---|---|---|---|---|---|---|
| Recorded (WT-P) | 1.0449, 1.0485, 1.0318, 1.0266 | 1.0380 | 0.0202 | [0.9975, 1.0784] | passed | +0.0008 (0.0404) |
| QA rerun (WT-4) | 0.9973, 1.0388, 1.0479, 1.0574 | 1.0354 | 0.0197 | [0.9960, 1.0747] | passed | −0.0255 (0.0394) |

- **Each M lies within the other run's 2 × SE.** The two M values differ by 0.0026. The recorded run's 2 × SE is 0.0404 and the rerun's is 0.0394. **This repeats.**
- **Verdict unchanged.** c = 1.035 ≤ 1.05, so the cost is within the 5% limit, and no rerun is needed.
- **The limitation also repeats.** The interval still reaches above 1.05 (to 1.075). So, as CALC-007 states in its M3.6 cost conclusions, item 2, these runs show only that the cost is not clearly over 1.05, not that it is below it. F-0246 already covers how the WT-AA bound on g (0.055) is to be used. I add nothing new on it.
- **Slot difference.** The rerun's D is larger than the recorded one, at −0.026. It is still within 2 × SE(D) (0.079), so no report is triggered. Because k = 4 completes the cycle, a slot offset cancels in M.

## 3. Does the selection follow from the recorded outputs (11.5, decision #14)?

**Yes.** I checked each step against SPEC-TECH-001 v6.3 and decision #14 (row 14), using the numbers that repeated in section 1:

1. **Admissibility (decision #14; 11.3 (c) and (d); 11.4).** Only c4 and L4 pass V-13 outright on every core and solve type. C1 and C1b fail 1 map; C1a and C1a+C1b fail 19 maps. This matches row 14: "C1 and C1b are not admissible; C4 is the only admissible candidate". C4's class is S, final under all five modes (L4, `class_check.py` v3). C4 is robust: 0 cap hits, 0 lost rod searches, and every seam solve flagged. So C4 is the only admissible candidate.
2. **Headline bar (11.3 (a)).** C4 is class S, so its bar is 1.3x. M = 0.1525 (and 0.1513 in my rerun) is far below 1.3. r_lo > 1.0 also fails. C4 does not proceed. Rule (b) is not needed once (a) fails.
3. **11.5 steps 1 and 4.** No candidate passes the proceed rule, so the model keeps the v0 method. This is the outcome 11.3 "Under decision #14" foresees. The cell asserts `ADMISSIBLE == ["C4"]`, `SELECTED is None` and `L4R["hi"] < 1.0`, and these asserts hold.
4. **Lv, under decision #15.** The facts the Conclusions give for the adoption call repeat: cost within the limit; class S final; V-13 the same as v0's. I do not judge the adoption itself; that call is the Team Lead's.

**What I could not check.** The CALC-012 R2/R3 verdicts are typed into the selection cell by hand, citing CALC-012 v3 and F-0193. CALC-012 is not among my inputs, so I could not confirm them. **The selection does not depend on them.** If C4 failed R2, it would be inadmissible, and the result would still be "keep v0". Lv's "R3 met" is also cited, not checked by me. It matters to the M3.6 adoption call, not to the selection.

**Finding.** The cell's Markdown says it applies 11.3 (c) and (d). Its code checks V-13, R2 and whether the class verdict is final. It never checks the robustness half of (d) (cap hits and lost rod searches). C4 is robust in the cells I name above, so the result stands. Raised as **F-0249** (calc-notebook, polish, routed to the Engineer).

## 4. Fixes

- **F-0249 (polish).** Make the selection cell check the robustness condition of 11.3 (d), or say where it is taken from.

## How to reproduce this review

1. Copy the notebook and run it as in section 1. Compare the joined output text of each code cell with the recorded output text.
2. Only on an idle machine, from the scratch folder, run:
   `PYTHONDONTWRITEBYTECODE=1 python3 -B _runs/D-0013-qaWT4/rerun/wt4.py <out_dir>`
   It writes `WT-4-L4.json` and `WT-4-Lv.json` and never overwrites them.
3. Run `python3 -I _runs/D-0013-qaWT4/rerun/analyse.py`. It reads the notebook's cell 74 and the recorded and new raw files. Its `RUN` path is my run folder, so change it if you write the raw files elsewhere.

Wall times differ between machines. Only the ratios are compared (11.1 rule 7).
