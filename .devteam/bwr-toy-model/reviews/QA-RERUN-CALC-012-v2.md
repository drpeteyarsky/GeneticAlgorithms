---
id: QA-RERUN-CALC-012-v2
type: review
author_role: qa-reviewer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [CALC-012 (v2), build/prototypes/batch/bwr_toy_batch_set.json, SPEC-TECH-001 (v6), build/prototypes/v0/, build/prototypes/adversarial/, build/prototypes/solver/ (read by the notebook in place)]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, planner]
---

# QA review QA-RERUN-CALC-012-v2 of CALC-012 v2 (batch dependence), clean-kernel rerun
Verdict: pass with fixes

**Every number repeats exactly. That includes the whole-batch ranking verdict, every Decision 2 number and every R2 and R3 verdict.** Only run times differ. The one fix is a print (F-0202, minor), and it changes no number.

## What I ran

- **Copy, unchanged.** `build/calcs/CALC-012-batch-dependence.ipynb` v2, copied byte for byte to `_runs/D-0010-qaD/rerun/`. SHA-256 before the run: `cbd12cf659b61d872fcc019c2d9108332838eea9841ea66ac61261509561cb52`. This equals the workspace file and my input copy.
- **Stored batch set.** `build/prototypes/batch/bwr_toy_batch_set.json`, SHA-256 `c026c66f01761a182cbd44128f65f106f1582b896533e33d303778eac9289e87` before the run. I kept a backup first, because the notebook rewrites this file. After the run the file is byte-identical to the backup. So the rerun rebuilt the same seeds and batches, and wrote the same bytes.
- **Command.** From the run folder, with a clean kernel and 3 workers (the default):
  `BWR_WORKSPACE=/home/user/ga/.devteam/bwr-toy-model jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 CALC-012-batch-dependence.ipynb`
- **Run.** 2026-12-01, 18:51:55 to 19:37:35 UTC. Exit 0. Scoring took 43.9 min (the record says 76.5 min). SHA-256 of the executed copy: `44a1222ea20c10023b16574301f24b649c8386442d140ad4d2f783f3f3abd5cb`.
- **Environment.** Linux x86_64, 4 logical processors, Python 3.13.18, numpy 2.5.3, scipy 1.18.1, one BLAS thread per process. CALC-006's rerun ran at the same time for the first 3 minutes. That changes run time only.
- **Inputs used** (printed by the Setup cell, and the same as recorded): adversarial set `a746c233…75bc5ff`; the three data files; v0 commit `2de313f9fd1e`; and the 11 export hashes (`ssga/bwr_toy.py` and `_solvers.py`), each the same as recorded.
- **No side effects.** The hashes of every file under `build/prototypes/` (10,339 files) were the same before and after the run. No bytecode was written into any export.

## How I compared

I compared the text output of every code cell of my run with the recorded output of v2, line by line (24 code cells).
- 22 cells are identical, including all ten export sections and the summary of verdicts.
- 2 cells differ only in timing: the iteration-ranking time (2.0 against 1.5 min) and the scoring times per task (76.5 against 43.9 min in all). No number other than a time differs.

## Each kind of number

| Kind of number | Repeats? | Values (my run = recorded) |
|---|---|---|
| Setup hashes and methods | yes, exactly | as recorded |
| Seeds and iteration ranking (6.9 item 1) | yes, exactly | 8 seeds per core; most iterations in one solve alone 153 / 297 / 1,041 |
| Stored batch set (6.9 item 2) | yes, exactly (same bytes) | 10 batches of 75 per core, 678 distinct loadings each, sha256 `c026c66f…e87` |
| Sanity checks 1 to 5 | yes | all OK; `n_lim` 8 on every core and every export |
| **Decision 2: per-key table on v0 (R1)** | **yes, exactly** | 240 within every limit. 560 over on `rpf_states` only, 3.253e-4 (seeds), fillers 6.089e-5. 764 over on `pbpr`, `violations`, `cv` 1.598e-3; `rpf_states`, `rpf_max` 3.126e-3; `E_states` 3.197e-3; `E_target` 1.523e-3; and BWR-cost cv, BWR-margin s, BWR-margin cv. k-eff types at most 5.079e-6 (764 seed); `L_efpd` at most 7.049e-3 EFPD |
| **Decision 2: medians** | **yes, exactly** | `rpf_states` median 5.99e-5 (764 seeds), 7.97e-6 (764 fillers) |
| **Decision 2: headline rows** | **yes, exactly** | all 6 keys × 3 cores |
| **Decision 2: whole-batch ranking verdict** | **yes, exactly** | on every core, 30 contexts × 3 orderings: 0 flips, 0 beyond tolerance, best loading never changes, smallest tau 1.000000, smallest top-10% overlap 1.000. "Any whole-batch ranking moves on v0": False on all three cores |
| **Decision 2: seed iterations** | **yes, exactly** | in a batch 153 / 297 / 1,041; median total per batch evaluation 7,535 / 12,808 / 19,666; median filler alone 49 / 109 / 113 |
| v1 carry-over (set of 40) | yes, exactly | 560 `rpf_states` 3.190e-4; 764 `rpf_states` 1.022e-3, `pbpr` 5.225e-4, `E_states` 2.062e-3 |
| R2 and R3 per export, per key and core | yes, exactly | all ten sections identical |
| Export verdicts | yes, exactly | c1, c1a, c1b, c1a+c1b fail R2; c4 meets R2 and R3; pl-cheb-v0, pl-c1, pl-c1a meet R3; pl-c1b, pl-c1a+c1b fail R3. No export has a rank flip; no solve reaches the cap |
| Run times | no (expected) | wall times only |

## Audit of the notebook

- **Conclusions against the output.** I checked each number in the Conclusions and in the Part B table against the printed output (for example c1a 560 `keff` 1.161e-4 and `L_efpd` 0.2237 EFPD; c4 764 `L_efpd` 2.99e-11 and `rpf_states` 2.12e-11; pl-c1b 764 `rpf_states` 7.077e-4). They agree, with one exception:
  - **F-0202 (minor, routed to the Test Engineer).** "The three orders of every batch gave bit-identical results on every core and every export." The output shows this only for v0 (the "orders max" column is all zeros). The export sections do not print an order difference. The claim may be true, but the notebook does not show it. No Decision 2 number and no verdict depends on it.
- **CALC-006 v2 cites this notebook for V-14 (b).** I checked its cited table against my rerun. Every value agrees after rounding (for example 240 k-eff types ≤ 1.2e-7, `L_efpd` ≤ 1.7e-4 EFPD; 560 `rpf_states` 3.3e-4; 764 `E_target` 1.5e-3 GWd/t).
- All C13 sections are present. Inputs have sources and units. The assumptions are stated, including the use of 7.4's starting lock tolerances in place of CALC-003's.
- **`BWR_WORKSPACE`.** The note under How to reproduce works as written.
- **Spec version.** The notebook cites SPEC-TECH-001 v5.1. v6 does not change 6.9, 7.4 or 7.7 (its change table lists none of them), so the rules applied are still current.

## Scope note

The notebook reads `build/prototypes/solver/` (the ten exports) in place. That folder was not in my assignment's list of paths. A rerun cannot avoid reading it, so I let the notebook read it, and I opened no file there myself. Its hashes did not change.

## Findings

- F-0202 (minor, calc-notebook, routed to the Test Engineer).
