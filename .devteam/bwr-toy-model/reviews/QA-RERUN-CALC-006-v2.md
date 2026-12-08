---
id: QA-RERUN-CALC-006-v2
type: review
author_role: qa-reviewer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [CALC-006 (v2), SPEC-TECH-001 (v6), build/prototypes/v0/, build/prototypes/adversarial/]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, planner]
---

# QA review QA-RERUN-CALC-006-v2 of CALC-006 v2 (diffusion solve verification), clean-kernel rerun
Verdict: pass

**Every number repeats exactly, including every Decision 1 number.** Only the run times printed in two cells differ.

## What I ran

- **Copy, unchanged.** `build/calcs/CALC-006-diffusion-verification.ipynb` v2, copied byte for byte to `_runs/D-0010-qaD/rerun/`. SHA-256 before the run: `9dd6713320fac61cefbea5b6919823c07e3e60cb34da35b9ba12d1025a40196e`. This equals the workspace file and my input copy.
- **Command.** From the run folder, with a clean kernel:
  `BWR_WORKSPACE=/home/user/ga/.devteam/bwr-toy-model jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 CALC-006-diffusion-verification.ipynb`
- **Run.** 2026-12-01, 18:51:55 to 18:54:34 UTC. Exit 0. The Results cell's assertion held, so no check failed that is not a reported finding. SHA-256 of the executed copy: `695da0dfe71693e8e488666c06d2e9a261bff625328786ad27bc8298c0de7234`.
- **Environment.** Linux x86_64, 4 logical processors, Python 3.13.18, numpy 2.5.3, scipy 1.18.1, one BLAS thread. CALC-012's rerun ran at the same time. That changes run time only.
- **Inputs used** (printed by the Setup cell, and the same as recorded): v0 commit `2de313f9fd1ecc6d00c83d6e9f746afc47066b52`; adversarial set sha256 `a746c233…75bc5ff`; the three data files with the recorded hashes and β values.
- **No side effects.** The hashes of every file under `build/prototypes/` were the same before and after both reruns (10,339 files).

## How I compared

I compared the text output of every code cell of my run with the recorded output of v2, line by line (12 code cells).
- 10 cells are identical.
- 2 cells differ only in timing. Cell "V-05" prints `(4.6 s)` against `(4.8 s)` for m = 8. Cell "V-13(a)" prints cumulative times (`63 s`/`142 s` against `68 s`/`150 s`). No number other than a time differs.

## Each kind of number

| Kind of number | Repeats? | Values (my run = recorded) |
|---|---|---|
| Setup: commit, data and set hashes, β per core | yes, exactly | β_hot 0.957003 / 0.993310 / 0.995000 |
| V-02 (BM-02, BM-03, BM-04) | yes, exactly | 4 of 4 pass |
| V-05 (BM-07-2D, m = 1 to 8, Richardson, orders) | yes, exactly | 7 of 7 pass |
| V-10 (solve_core against eigh) | yes, exactly | 6 of 6 pass |
| **Decision 1: DR table against β** | **yes, exactly** | largest DR 0.984298 (240), 0.997338 (560), 0.999345 (764), all hot rodded; **242** state-0 maps above β; every per-type count and every by-kind split the same |
| **Decision 1: V-13(a) validity** | **yes, exactly** | no reference at the 1,000,000 cap; most reference iterations 1,897 (240 cold), 7,673 (560 hot rodded), 28,204 (764 hot rodded) |
| **Decision 1: V-13(a) result** | **yes, exactly** | 4,482 solves; max \|Δk\| 1.058e-7, 7.279e-8, 6.849e-8; max \|Δφ\| 1.042e-5, 2.454e-5, **1.008e-4** (764); most iterations 125, 269, **833**; one failing solve: 764, set index 330, hot rodded, DR 0.99934 against β 0.9950, 765 iterations, \|Δφ\| 1.008e-4 |
| **Decision 1: V-13 against DR bands** | **yes, exactly** | all rows the same |
| Supplement (replay of one GA-path evaluation) | yes, exactly | — |
| V-14 (a) | yes, exactly | at most 1.581e-11 in k, 4.063e-9 in flux |
| Results cell | yes, exactly | 35 checks, 34 pass, 1 fail (V-13(a) on 764, F-0143) |
| Run times | no (expected) | wall times only |

## Audit of the notebook

- All C13 sections are present: frontmatter table, Purpose, Inputs and sources, Assumptions and limitations, Method, the code with explaining cells, Results, Conclusions, How to reproduce. Inputs have sources and units.
- The `BWR_WORKSPACE` note under How to reproduce works as written. A copy in a QA run folder found the v0 export and the set.
- "Writes nothing to disk except itself" holds.
- **V-14 (b) is cited from CALC-012 v2.** I checked the cited table against my CALC-012 rerun; see `reviews/QA-RERUN-CALC-012-v2.md`.

## Findings

None.
