---
id: QA-RERUN-CALC-012
type: review
author_role: qa-reviewer
milestone: M3.2
version: 1
status: in-review
owner: team
inputs: [CALC-012 v1, build/prototypes/adversarial/, build/prototypes/v0/ (commit 2de313f9), SPEC-TECH-001 (6.4, 6.6, 6.9), F-0144, D-0009 (T-M3.2-9)]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, planner]
---

# QA review QA-RERUN-CALC-012 of CALC-012 v1 (rerun) and its batch set
Verdict: pass

**Every table of CALC-012 v1 repeats exactly.** That includes the per-key largest changes, the absence of rank flips, Kendall tau, and the R1 verdict. The numbers behind Decision 2 (F-0144) reproduce. Only the total scoring time differs. I raised no finding.

## What I ran

- **Copy.** I copied `build/calcs/CALC-012-batch-dependence.ipynb` (as given to me in my run folder) unchanged to `_runs/D-0009-qaB1/rerun/`. SHA-256 of the copy before the run: `1ec9177a83011d47340f0edb8d727408a559d0f6a7bf428d060f2ec81e3b8075` (equal to my input copy).
- **Command.** From a clean kernel, in the run folder, with `BWR_WORKSPACE` set to the workspace root, one BLAS thread per process, the default 3 workers and seam option `cheb-v0`:
  `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 CALC-012-batch-dependence.ipynb`
  It finished with exit 0. Scoring took 19.7 minutes (11.8 in v1), because it shared the machine with the CALC-006 rerun and the set regeneration. No bytecode was written into `build/prototypes/v0/`.
- **Inputs the run used** (printed by its Setup cell, identical to v1): v0 commit `2de313f9…6b52`; adversarial set SHA-256 `a746c233…bc5ff`; the three data files with the same hashes; Python 3.13.18, numpy 2.5.3, scipy 1.18.1.
- **Comparison.** I extracted the text output of every code cell of v1 and of the rerun and diffed them line by line.

## The batch set

CALC-012 v1 **stores no batch set on disk**. There is no `build/prototypes/batch/`, and the notebook writes nothing but itself. It builds every batch in memory from the adversarial set and fixed seeds: 71000 for the random loadings, 72000, 73000 and 74000 for the GA batches, place and shuffles, and 75000 for the set shuffles. So I checked that this construction is deterministic. I ran the notebook's own Setup, Models, Selection and Contexts cells (no scoring) twice, each in a fresh process. I hashed all 2,055 batches (3 cores × 685), their row maps and the 40 loadings' keys and patterns of each core. Both runs gave the same SHA-256, `a643ed67fa2441c8e894154486f285122943e2fd05ed2c9d6ca39ceb6dc5f090`. Since the adversarial set also regenerates identically (QA-RERUN-CALC-006), the whole batch set can be rebuilt from seeds.

## Does each kind of number repeat?

| Kind of number | Cell | Repeats? |
|---|---|---|
| The 20 fixed loadings per core: set index, reason, DRs, iteration counts, labels | The 40 loadings | yes, exactly |
| Contexts and batches (22 contexts, 685 batches per core) | The contexts | yes |
| Sanity checks 1 to 4 (GA triples, cache, alone repeated bit for bit, `n_lim` = 8) | Sanity checks | yes, all OK |
| **Largest change of every key, fixed and random, with context and loading, and every within/EXCEEDS mark; "keys over their B-8.2 limit, all cores: 10"** | Largest change of every key | **yes, every digit** |
| **Headline numbers by context family (GA batches, reversed/shuffled, set of 40)** | Headline numbers | **yes, every digit** |
| **Rank flips (0 everywhere, both objectives, lex and weighted, fixed and random) and smallest Kendall tau (1.000000 everywhere)** | Rank flips | **yes** |
| Which loadings move most (top five by `keff_rod` change, medians) | Which loadings move most | yes |
| **Summary per core and the B-8.2 (R1) verdict: 240 none; 560 `rpf_states`; 764 `rpf_states`, `pbpr`, `rpf_max`, `E_states`, `violations`, `cv`, BWR-cost cv, BWR-margin s, BWR-margin cv** | Results | **yes, exactly** |
| Scoring time | Scoring | no (11.8 min then, 19.7 min now); a wall-clock time, not a result |

The R1 verdict (SPEC-TECH-001 6.9 rule R1: v0 fails B-8.2 on power-shape keys of the 560 and 764 cores, and passes on the 240 core) therefore repeats.

## Numbers in F-0144 checked against the rerun

The CALC-012 values that F-0144 quotes are in the rerun output: 764 set of 40 `rpf_states` 1.022e-3, `pbpr`/`cv` 5.225e-4, `E_states` 2.062e-3; 764 GA batches `rpf_states` 1.850e-4, `pbpr`/cv 9.455e-5, `E_states` 3.549e-4; 560 GA batches `rpf_states` 1.225e-4, `E_states` 1.435e-4; 560 set `rpf_states` 3.190e-4, `E_states` 2.176e-4; BWR-cost c at most 3.062e-4 (560); loading 16 on the 764 core with hot rodded DR 0.99922; no rank flips; Kendall tau 1.

## Observations for the Team Lead (not reproducibility failures; no finding raised)

1. **Two labels in F-0144's table are loose.** The numbers repeat, but Pete may read these rows literally:
   - The rows "20 slowest loadings, all in one batch" are CALC-012's `set` contexts, which hold **all 40 loadings** (20 slow and 20 random) in one batch.
   - In the 560 "all in one batch" row, `pbpr` 1.4e-5, `rpf_max` 2.7e-5 and `violations`/`cv` 1.4e-5 are the largest values over **all contexts** (they occur in `ga6`). The set-of-40 value of `pbpr` and cv is 1.151e-5. No verdict changes. The Liaison may want to fix the wording before Pete reads it.
2. **What "no rank flips" covers.** CALC-012 v1 counts flips only among the 20 fixed loadings, and separately among the 20 random ones, each compared with its own alone order. It does not rank the 75 loadings of a GA batch against each other. SPEC-TECH-001 v5 6.9 item 3 asks for that per-batch ranking, with the best-loading change and the top-10% overlap. So "no GA ranking moved" in F-0144 holds for those 20-loading groups, not for whole GA populations.
3. **CALC-012 v1 follows SPEC-TECH-001 v3, not v5 6.9.** v5 asks for up to 8 seeds per core, batches from `default_rng(4240 + b)` and similar seeds, the stored file `toybwr/tests/data/bwr_toy_batch_set.json`, iteration counts per seed, and median differences. v1 uses 20 fixed loadings, other seeds, no stored batch set and no medians. The notebook's change note says these differences go into v2. I note it because the dispatch also lists v4, while my copy of the spec is v5.
4. **Reproduce note.** As in CALC-006, a copy run outside `build/calcs/` needs `BWR_WORKSPACE` set. Polish only.

## Files

- Rerun notebook: `_runs/D-0009-qaB1/rerun/CALC-012-batch-dependence.ipynb` (SHA-256 after the run `e24e303b…aa86`); extracted outputs `rerun/012.txt` against `orig/012.txt`.
- Hashes before the run: `_runs/D-0009-qaB1/hashes-before.txt`.
