---
id: DOCS-README-ROWS
type: docs
author_role: writer
milestone: M4.8
version: 2
status: draft
owner: team
inputs: ["D-0022 (Writer task item 2: README rows)", "SPEC-COMP-M4.8-DOCS (v1: section 6)", "SPEC-TECH-001 (v7.6: 12)", "DOCS-FRAG-M4.10-package (v4: Part 3)", "TEST-RES-DOC-CHECKS (v2: 3a.8, the README Quick Start at 500046e)", "README.md (repository root, as of the repository head, read only)"]
visible_to: [team-lead, liaison, architect, planner, engineer, test-engineer, qa-reviewer, writer, researcher, beta-tester, release-manager]
---

> **Notes (v1, D-0022).** The text below is the change to `README.md` in the repository root, written against the README as it is now. I cannot edit the repository (read only for me), so whoever owns the M4.8 README change applies it on the team branch. The README may name `ssga` (SPEC-COMP-M4.8-DOCS section 6). The v2 alias text (an optional `toybwr` that imports `ssga`) is not in the current README, so there is nothing to remove. The `docs/` paths assume the user guide is committed at `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` and the manual stays at `docs/bwr-toy/manual/bwr-toy-manual.md`.

> **v2 (D-0027, F-0333 B-1 and B-5).** The whole Quick Start block now ends with the `run_cpga.py` line that the README at `c477d3b` has (from the Beta Tester's report; I did not see the README, so the line's position at the end is assumed). The `docs/bwr-toy/report.md` row gets "coarse-mesh finite-difference diffusion" in place of "nodal" (I did not see `report.md`; the term is the manual's and the user guide's).

# README rows

## Contents table

**Add this row,** after the `ssga/` row:

| Path | Contents |
|---|---|
| [toybwr/](toybwr/) | The toy BWR core model, separate from the GA code: the package `toybwr`, its three data files, its tests and its command line (`python -m toybwr`) |

**Change the `ssga/` row** to:

| Path | Contents |
|---|---|
| [ssga/](ssga/) | The SSGA, seven baselines (including NSGA-II and feasibility-first ranking) and four test problems. The BWR problems reach the toy BWR model through `ssga.bwr_toy` |

**Add these two rows** for the documents, after the `docs/bwr-toy/report.md` row:

| Path | Contents |
|---|---|
| [docs/bwr-toy/manual/bwr-toy-manual.md](docs/bwr-toy/manual/bwr-toy-manual.md) | Manual of the toy BWR model: physics, interface, where each input comes from, known limits |
| [docs/bwr-toy/user-guide/bwr-toy-user-guide.md](docs/bwr-toy/user-guide/bwr-toy-user-guide.md) | User guide of the toy BWR model: how to build it, score loadings, read the results and check that it is healthy, with code that runs, and the way in from GA code |

**Change the `docs/bwr-toy/report.md` row:** replace "2D one-group nodal solution" with "2D one-group coarse-mesh finite-difference diffusion solution".  The solve has no nodal correction, and the manual (section 4.4) and the user guide call it a coarse-mesh finite-difference diffusion solve.  Leave the rest of the row as it is.

## Quick Start

**Add these two lines** after `python -m pytest tests`:

```
python -m pytest toybwr/tests
python -m toybwr --reference
```

The whole block then reads:

```
pip install -r requirements.txt
python -m pytest tests
python -m pytest toybwr/tests
python -m toybwr --reference
python -c "from ssga import PROBLEMS, run; print(run(PROBLEMS['T1'], 'SSGA', seed=0)[0])"
python -c "from ssga import run; from ssga.bwr_toy import BWR_PROBLEMS; print(run(BWR_PROBLEMS['BWR-cost'], 'SSGA', seed=0)[0])"
python benchmarks/run_reference_ga.py --seed 0
python benchmarks/run_cpga.py --seeds 0 1 2 3 4
```

Both new lines ran from the repository root of the 1.0.0 candidate `b1f1c6f`: `python -m pytest toybwr/tests` ended with passed and skipped tests only, and `python -m toybwr --reference` printed one table row and exited with code 0.
