---
id: NOTE-T-M4.9-3
type: test-results
author_role: test-engineer
milestone: M4
version: 1
status: draft
owner: team
inputs: [EXT-CPGA-001, SPEC-COMP-M4.12-FINAL v1.1, REL-BRANCH-001 v3, build/prototypes/cpga/ (COMMIT.txt), D-0025 item 3]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# T-M4.9-3 note: the CPGA's calls run on 2.0.0 (prototype, on commit B `4871a68`)

## Result in one paragraph

I integrated against the CPGA commit **`8f657667efee7e564e8d437bc19a70f54c65aa90`** (branch `claude/project-thread-iijlec`, PR 10). Both parts run on 2.0.0 with no change to the CPGA code or the model:

- the **shim test draft** of EXT-CPGA-001 passes 26 of 26 through `ssga.bwr_toy` at `MODEL_VERSION` 2.0.0;
- the **CPGA branch's real calls** (its own tests, one full seed and the five-seed run of its README) run to the end on 2.0.0 from a fresh export.

Neither changes a number of the model. The CPGA's results move at 2.0.0, as the hot worth 0.22 (decision #3) predicts. The CPGA's result files carry no model identifier, so its v0 and 2.0.0 results cannot be told apart from the files alone. I raised that as F-0317.

## Terms

- **Shim:** the module `ssga.bwr_toy`. It re-exports the model's own names from `toybwr`, so code written against the old module keeps working (SPEC-TECH-001 9.3).
- **Fresh export:** a folder made with `git archive <commit> | tar -x`. It holds exactly the committed files, with no working-tree edits and no ignored files.
- **Real calls:** the CPGA code itself (`ssga/cpga.py`, `ssga/pairlog.py`, `ssga/reference_ga.py`, `benchmarks/run_cpga.py`, `tests/test_cpga.py`) calling the model, rather than a test that imitates those calls.

## Which CPGA commit, and why

- I was not given the Engineer's T-M4.9-11 record, so I could not read the commit it records. I used the commit that the prototype folder's `COMMIT.txt` records (T-M3.5-1, D-0008): `8f657667efee`.
- I checked that it is still the branch tip: `git ls-remote origin` (read only) prints `8f657667efee7e564e8d437bc19a70f54c65aa90` for both `refs/heads/claude/project-thread-iijlec` and `refs/pull/10/head` (2026-12-02). The local remote-tracking ref still points at `89e4ec6`, the spec-only commit, as `COMMIT.txt` explains.
- **If T-M4.9-11 records a different commit, the run below must be repeated at that commit.** The Team Lead should compare.

## How I built the run folder

All in a scratch folder; nothing in either repository changed.

1. `git -C /home/user/ga-team archive c477d3b | tar -x -C team/`: the team branch at 2.0.0. `c477d3b` is commit B `4871a68` plus two later commits, `5bba80a` (the manual's figure scripts) and `c477d3b` (my metadata test). Neither changes model code or data, so the model is commit B's.
2. `git -C /home/user/ga archive 8f657667efee | tar -x -C cpga/`: the CPGA commit.
3. `int/` = `team/`, then the CPGA's own files copied over from `cpga/`: `ssga/cpga.py`, `ssga/pairlog.py`, `ssga/reference_ga.py`, `tests/test_cpga.py`, `tests/test_reference_ga.py`, `benchmarks/run_cpga.py`.
   - I compared every CPGA file with the team branch's copy first (`cmp`). All are byte-identical, including `ssga/__init__.py`, `problems.py`, `operators.py`, `algorithms.py` and `metrics.py`. Only `benchmarks/run_reference_ga.py` (not used by the CPGA) and the three `ssga/data` files (the hot worth 0.22) differ. So the overlay changes nothing; it makes the source of each file explicit.
4. Check: in `int/`, `ssga.bwr_toy.MODEL_VERSION` is `2.0.0`, `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR` is `True`, and `ToyBWR().version` and `model().version` are both `bwr-toy-2.0.0+data.4b40e548443b`.

No `BWR_*` variables were set. Python 3.13.18, numpy 2.5.3, scipy 1.18.1, Linux x86_64.

## Part 1: the shim test draft

**File:** `tests/draft-T-M4.9-3/test_cpga_usage_shim.py` in the workspace (SHA-256 `dd43802c…14fb`). It is a draft: it is not on the team branch. It is a GA-side test (it imports `ssga`), so if it is adopted it goes under the repository's `tests/`, never under `toybwr/tests`.

It turns each line of EXT-CPGA-001 into a check:

| EXT-CPGA-001 line | Test |
|---|---|
| CPGA imports `ToyBWR` from `ssga.bwr_toy` | `test_shim_names_are_the_model_objects` |
| (T-M4.9-3) runs on 2.0.0 | `test_running_version_and_identifier`: `MODEL_VERSION` 2.0.0, released identifier, no `.local` |
| Data file `ssga/data/bwr_toy_data.json` only | `test_cpga_data_file` |
| ToyBWR attributes, directly and via `reference_ga` (18 names) | `test_cpga_attributes_present` (18 cases), `test_cpga_attribute_values` |
| `evaluate_loading`: one loading as (1, 60), never 1D | `test_evaluate_loading_one_loading_as_1_by_60` |
| `evaluate_loading`: (P, 60), P up to 75, repeated pairs, fresh at 0.0, types 0 or 1, no NaN | `test_evaluate_loading_population_with_repeats` (P = 75) |
| The eight result keys the CPGA reads | checked in both `evaluate_loading` tests (keys, batch axis, finite) |
| `kinf_hot` once with 1D (60,) arrays | `test_kinf_hot_accepts_1d` |
| `reference_ga.Layout`, `fitness_terms`; `cpga.CLayout` | `test_reference_ga_and_cpga_build_on_the_shim` |

**Runs:**

| Where | Command | Result |
|---|---|---|
| `int/` (2.0.0) | `python -m pytest -q -p no:cacheprovider tests/test_cpga_usage_shim.py` | **26 passed** |
| `int/` (2.0.0), whole GA side with the draft | `python -m pytest -q -p no:cacheprovider tests` | 224 passed, 1 skipped (198 + 1 skip as at `5bba80a`, plus the draft's 26) |
| export of tag `2.0.0-dev.1` (control) | the same draft | 25 passed, 1 failed: only `test_running_version_and_identifier`, as intended. So the version check is the only part tied to 2.0.0 |

## Part 2: the CPGA branch's real calls on 2.0.0

| What | Command (in `int/`) | Result |
|---|---|---|
| CPGA's own tests and the reference GA's | `python -m pytest -q -p no:cacheprovider tests/test_cpga.py tests/test_reference_ga.py` | **30 passed** |
| Short run | `python benchmarks/run_cpga.py --seed 0 --pop 10 --gen 3 --out <scratch>` | ran to the end, 1.8 s |
| One full run (75 × 75, 8 cycles, D_max frozen at 2) | `python benchmarks/run_cpga.py --seed 0 --out <scratch>` | ran to the end, 52 s; re-decoding the written-back genome gives the same map: True |
| The README's five-seed run | `python benchmarks/run_cpga.py --seeds 0 1 2 3 4 --workers 2 --out <scratch>` | ran to the end, 212 s on 2 workers |

**Control on the CPGA's own commit.** In `cpga/` (the v0 model of the CPGA commit), `python benchmarks/run_cpga.py --seed 0` reproduces the CPGA branch's recorded `results/cpga/run_seed0.json`: every value is equal, except that the rerun's history has one extra key, `best_dmax`, which the recorded file lacks (the recorded file came from an earlier state of the script). So the export and the commands are the CPGA thread's own, and the differences below come from the model version only.

**What moves at 2.0.0 (for information; not a defect).** Best design of the five-seed run, v0 (recorded by the CPGA branch) against 2.0.0 (this run):

| Output | v0: mean (min to max) | 2.0.0: mean (min to max) |
|---|---|---|
| F | 800.719 (800.411 to 800.985) | 800.484 (799.705 to 801.010) |
| PBPR | 0.9831 (0.9630 to 0.9980) | 0.9562 (0.8741 to 1.0000) |
| SDM (Δk) | 0.0144 (0.0101 to 0.0215) | 0.0203 (0.0102 to 0.0381) |
| Cycle length (EFPD) | 675.3 (599.6 to 764.2) | 667.1 (501.2 to 790.7) |
| Fresh cost (M$) | 33.88 (32.5 to 34.5) | 34.20 (31.0 to 36.3) |
| Fresh count | 28.4 (27 to 29) | 28.8 (26 to 31) |

Seed 0 alone: cycle length 653.9 → 511.2 EFPD, SDM 0.0146 → 0.0318. A GA run is a search, so one changed model value can change the path and the best design. I do not judge these numbers: the CPGA is the CPGA thread's code, and CALC-014 is where the team states how 2.0.0 moves the model's outputs. The point for the Liaison is that the CPGA's published numbers were made on v0 and will change when the CPGA thread reruns on 2.0.0.

## What I did not do

- I did not change, commit or push any CPGA file, and I made no change in `/home/user/ga`.
- I did not read the Engineer's T-M4.9-11 record (not given) or `01-spec/components/integration.md` (named in the assignment, but it does not exist at the repository root or in the workspace's `01-spec/components/`).
- I did not compare any CPGA number with a bound: no spec I was given sets one.

## Findings

- **F-0317** (minor, design-concern, owner team): the CPGA's result files carry no model identifier, so v0 and 2.0.0 CPGA results cannot be told apart from the files.

## Proposed glossary entries

- **Shim (`ssga.bwr_toy`):** the GA-side module that re-exports the model's names from `toybwr`, so code written for the old single module keeps working.
- **Fresh export:** a folder made with `git archive <commit> | tar -x`, holding exactly the committed files of one commit.
