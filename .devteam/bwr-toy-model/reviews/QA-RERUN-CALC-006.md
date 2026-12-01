---
id: QA-RERUN-CALC-006
type: review
author_role: qa-reviewer
milestone: M3.2
version: 1
status: in-review
owner: team
inputs: [CALC-006 v1, build/prototypes/adversarial/, build/prototypes/v0/ (commit 2de313f9), SPEC-TECH-001 (6.4, 6.6, 6.9), F-0142, F-0143, F-0144, D-0009 (T-M3.2-6)]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, planner]
---

# QA review QA-RERUN-CALC-006 of CALC-006 v1 (rerun) and the adversarial set (regeneration)
Verdict: pass

**Every number of CALC-006 v1 repeats exactly, and the adversarial set regenerates identically.** The numbers behind Decision 1 (F-0142, F-0143) and the CALC-006 V-14 numbers behind Decision 2 (F-0144) all reproduce. Only wall-clock times differ. I raised no finding.

## What I ran

- **Copy.** I copied `build/calcs/CALC-006-diffusion-verification.ipynb` (as given to me in my run folder) unchanged to `_runs/D-0009-qaB1/rerun/`. SHA-256 of the copy before the run: `8fd2ca5db4b51760d8e2f5450702dda2fc9042a10d2f309cf91e01594c5502b6` (equal to my input copy).
- **Command.** From a clean kernel, in the run folder, with `BWR_WORKSPACE` set to the workspace root (the default would resolve the wrong folder from the run folder), one BLAS thread, `PYTHONDONTWRITEBYTECODE=1`:
  `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 CALC-006-diffusion-verification.ipynb`
  It finished with exit 0 in about 4 minutes, alongside the CALC-012 rerun and the set regeneration. No bytecode was written into `build/prototypes/v0/`.
- **Inputs the run used** (printed by its Setup cell, identical to v1): v0 commit `2de313f9fd1ecc6d00c83d6e9f746afc47066b52`; adversarial set SHA-256 `a746c233…bc5ff`; the three data files with the same hashes; Python 3.13.18, numpy 2.5.3, scipy 1.18.1.
- **Comparison.** I extracted the text output of every code cell of v1 and of the rerun and diffed them line by line.

## Does each kind of number repeat?

| Kind of number | Cell | Repeats? |
|---|---|---|
| V-02 (BM-02, BM-03, BM-04 against the FD reference; error against analytic) | V-02 | yes, every digit |
| V-05 (BM-07-2D m = 1 to 8, Richardson R(4, 8), observed orders 1.9658 and 1.9914, 81.3 pcm) | V-05 | yes; only the time of the m = 8 solve differs (4.9 s then, 7.0 s now) |
| Recorder sanity check (120 calls, rodded k-eff 1.0000802352472005) | Recorders | yes |
| V-10 on the three cores | V-10 | yes |
| V-13(a): solves per core (1,494; 4,482 in all) | V-13(a) | yes; only the cumulative times differ |
| V-13(a): DRs equal the stored set diagnostics; plain reference against exact | V-13(a) verdicts | yes |
| V-13(a): max \|Δk\|, max \|Δφ\|, most iterations per core, and every PASS/FAIL | V-13(a) verdicts | yes |
| **The V-13(a) failure: 764 core, set index 330 (`search:hot_rod[0]`), hot rodded, DR 0.99934, β 0.9950, 765 iterations, \|Δk\| 6.88e-10, \|Δφ\| 1.008e-4** | V-13(a) verdicts | **yes, exactly** |
| **DR table: β, largest DR, loading, β − DR, loadings above β, by kind, per core and solve type; total 242** | Largest DR against beta | **yes, exactly** |
| Random loadings above β (240 hot rodded 19; 764 hot rodded 3; 0 elsewhere) | same | yes |
| Reference loading, every state, max DRs | same | yes |
| **"V-13 against DR" table: counts, max \|Δk\|, max \|Δφ\|, max iterations per DR − β band** | V-13 against DR | **yes, exactly** |
| Supplement: replay of one GA-path evaluation | Supplement | yes |
| **V-14 (i) and (ii): every key, every case, every within/EXCEEDS mark** | V-14 | **yes, exactly** |
| Results: 89 checks, 83 pass, 6 fail; V-02, V-05, V-10 PASS; V-13(a) FAIL (8 of 9); V-14 FAIL (58 of 63) | Results | yes |

So every pass/fail verdict repeats.

## Adversarial set: regeneration

- **Command.** `python3 make_bwr_adversarial_set.py --repo build/prototypes/v0 --out _runs/D-0009-qaB1/regen` on an unchanged copy of the generator (SHA-256 `899bd686…a9a86e`, as the sidecar note states), one BLAS thread, in a fresh process. Exit 0, 5.2 minutes of search.
- **Result: identical.** All 46 array names are the same, and all 45 data arrays (everything except `meta/json`) are byte-equal to the stored set. In `meta/json` only `date`, `search_minutes`, `total_minutes` and the per-search `seconds` differ. Seeds, patterns, labels, kinds, `found_by`, `v0_dr`, `v0_iters` and `v0_dr_cold_maps` are all equal.
- As the sidecar note says, the file hash differs (`7595934d…c9f4` now) because numpy stores a time in each zip entry. That is expected and is not a reproducibility failure.

## Numbers in the findings checked against the rerun

I checked each figure that F-0142 and F-0143 quote, and the CALC-006 row of F-0144, against the rerun output. They all match within the rounding shown: the nine-row DR table of F-0142; 4,482 solves; largest \|Δk\| 1.1e-7 overall and 1.8e-8 above β; most iterations 833; the F-0143 failure line; the trend (2.4e-5 below β, 6.2e-5 for 0.002 to 0.004 above, 1.0e-4 beyond); and the 764 V-14 values 3.5e-4, 1.8e-4, 3.9e-4 and 7.1e-7.

## Observations for the Team Lead (not reproducibility failures; no finding raised)

1. **Spec version.** The dispatch names `01-spec/technical.md` v4. The copy I was given is v5 (frontmatter `version: 5`). I read 6.4, 6.6 and 6.9 from v5. CALC-006 v1 was written against v3.
2. **V-14 (b) is measured twice.** SPEC-TECH-001 v5 6.4 and 6.9 item 7 say CALC-006 cites CALC-012 for V-14 (b) and does not measure it again. CALC-006 v1 still runs v3's 100-random-loadings recipe and judges it. This matches v3, which CALC-006 v1 states as its input. The Test Engineer may want to align it in v2.
3. **Reproduce note.** The notebook's default workspace path (`Path.cwd().parents[1]`) is only right when it runs from `build/calcs/`. Anyone rerunning a copy elsewhere must set `BWR_WORKSPACE`. The "How to reproduce" cell could say so. This is polish.

## Files

- Rerun notebook: `_runs/D-0009-qaB1/rerun/CALC-006-diffusion-verification.ipynb` (SHA-256 after the run `9475f17e…a9af`); extracted outputs `rerun/006.txt` against `orig/006.txt`.
- Regenerated set and log: `_runs/D-0009-qaB1/regen/`.
- Hashes before the run: `_runs/D-0009-qaB1/hashes-before.txt`.
