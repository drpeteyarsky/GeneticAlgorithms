---
id: QA-REVIEW-M4.10
type: review
author_role: qa-reviewer
milestone: M4.10
version: 1
status: in-review
owner: team
inputs: [D-0018, REL-BRANCH-001, SPEC-COMP-M4.10-SPLIT, "SPEC-TECH-001 (v7.4 file as given; 3, 9, 10)", "build/prototypes/split/ (split.patch, review-qa.md R-M3.5-6, review-optimizer-neutral.md R-M3.5-9, optimizer-neutral-review.md, run_neutral_review.py, neutral-review.log)", TEST-RES-M4.10, F-0173, F-0274, "commits 431eee6 and d693b95 on toybwr-hardening"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# QA review QA-REVIEW-M4.10 of the package split on the team branch (T-M4.10-11, T-M4.10-15)
Verdict: pass with fixes

**T-M4.10-11 (code review): pass.**
- The Engineer's commit `431eee6` is `split.patch` exactly, minus the two B0 files. The model code moved without change.
- The adapter meets 9.3, including its "must not" list.
- The tests cover every 9.4 row.
- All five items of F-0173 are fixed, and I close that finding.
- The full suite reproduces: 142 passed, 8 skipped.

**T-M4.10-15 (optimizer-neutral review): pass with fixes.**
- There are no GA terms in the model code, no GA state, and every frozen name is unchanged.
- Two 9.11 rows do not hold yet. 9.11 asks M4.10 to apply the docstring wording for `decode`, `encode` and `reference_keys`, and to define P in each method docstring. Neither commit does this. I raised F-0278 (major, routed to the Engineer). The fix is a docstring-only change.

**How I worked.** I changed no git state in either checkout. I read the commits with `git show` and `git diff`, and ran everything on `git archive` exports of `2de313f` (v0), `ed029b8` (lock), `431eee6` and `d693b95`, in my scratch folder. The worktree was clean before and after (`git status --short` prints nothing). I wrote nothing to the repository.

**Spec version.** The assignment names SPEC-TECH-001 v7.3. The file I was given is v7.4. In sections 3, 9 and 10, v7.4 changes only 9.5 (`tests/test_cpga.py` on the checked list) and a pointer in 9.9. Neither affects this review.

**Terms.**
- *Bit-identical:* same dtype, shape and raw bytes.
- *Post-image blob id:* the git hash, in the patch's `index` line, of a file after the patch is applied.
- *Frozen name:* a name existing GA code uses. It must keep working unchanged (AC-2).

## 1. T-M4.10-11: the code moved without change

| Check | How | Result |
|---|---|---|
| The patch is the reviewed one | `sha256sum split.patch` | `e14189d3…2aa1f`, as the component note says |
| The commit is the patch | `git rev-parse 431eee6:<path>` for all 17 paths in the patch, against the post-image ids | 17 of 17 equal. This includes the two B0 files, which the branch already had from `ed029b8` with the same blobs |
| Nothing else changed | `git diff --name-status ed029b8 431eee6` | 15 paths: `M ssga/bwr_toy.py` and 14 new files, as the note's 5.1 check 1 says |
| Base of the adapter hunk | `git rev-parse 2de313f:ssga/bwr_toy.py` | `486bab0…`, the patch's pre-image |
| Model code moved without change | `diff` of v0 `ssga/bwr_toy.py` lines 34 to 611 against `toybwr/model.py` from `DATA_PATH =` (line 33) to the end | no difference |
| New header of `toybwr/model.py` | read it | only a new neutral docstring and `import json`, `os`, `numpy` |
| CLI moved without change | v0 `main` against `toybwr/cli.py::main` | the same body, except for `prog` and the `--data` default (9.7). The docstring gained Args, Returns and Raises |
| GA glue unchanged except one line | v0 lines 612 to 716 against the adapter from `_MODEL` on | the only code change is `_MODEL = ToyBWR(DATA_PATH)`. `main` now delegates to `toybwr.cli.main(argv, default_data=DATA_PATH)` (9.3 item 7) |
| Data copies | `cmp` of v0 `ssga/data/*` with the branch's `ssga/data/*` and `toybwr/data/*` | 3 of 3 byte-identical. `ssga/data/` is untouched |
| Lock files | `sha256sum toybwr/tests/data/*` at `d693b95` | the four M4.1 files, each with the hash QA-REVIEW-M4.1-lock records. No other file is there |
| The test commit is tests only | `git diff --name-only 431eee6 d693b95` | 10 test files (5 new, 5 edited). `toybwr/model.py`, `cli.py`, `__init__.py` and the adapter are unchanged |

## 2. T-M4.10-11: the adapter against 9.3

| 9.3 item | At `d693b95` | OK? |
|---|---|---|
| 1 Docstring | It says the module is the GA's way in, holds the glue, and that rebinding here does not reach the model (9.5). The harness paragraph moved here from v0 | yes |
| 2 `json`, `os`, `np` | All present. `json` has a `noqa` comment that says why it is kept | yes |
| 3 Re-exports | `ToyBWR`, the five physics functions and `_albedo_coeff`, imported from `toybwr.model`. The 1.0.0 names arrive at M4.3 and M4.4 | yes, for M4.10 |
| 4 `Problem` | `from .problems import Problem` | yes |
| 5 `DATA_PATH` | the same line as v0 | yes |
| 6 GA glue | unchanged except `model()` → `ToyBWR(DATA_PATH)` | yes |
| 7 `main` | `return toybwr.cli.main(argv, default_data=DATA_PATH)`, with v0's first docstring line | yes |
| 8 `__main__` block | the same as v0 | yes |
| Must not | It holds no model code, wraps nothing, copies nothing and emits no warning. Its only data read is through `model()` | yes |

**Frozen names.** In a fresh process I dumped the top-level names of `ssga.bwr_toy`, the signatures of every callable, the method signatures of `ToyBWR`, the attributes of `model()` and the result keys, on v0 and on `d693b95`. I found two differences:
- the default of `ToyBWR(path=...)` now names `toybwr/data/`, which the 9.4 row allows;
- the adapter has an extra name, `toybwr`, left by `import toybwr.cli`. R-M3.5-6 noted it, and 9.3 does not forbid it.

Nothing else differs.

## 3. T-M4.10-11: the tests against the spec

**Rerun** (Python 3.13.18, numpy 2.5.3, 4 cores, no thread variables set, `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`):

| Command, on the `d693b95` export | Result | Test Engineer's record |
|---|---|---|
| `python -m pytest -rs toybwr/tests` | 88 passed, 10 skipped, 6.8 s | 88 passed, 10 skipped |
| `python -m pytest -rs tests` | 142 passed, 8 skipped, 25.5 s | 142 passed, 8 skipped, 24.9 s |

I ran no timing window. The 25.5 s is not a WT-s figure; it is far inside B-5.1 (300 s) either way.

**Coverage against 9.4, 9.7, 9.8 and 10.**
- Every 9.4 row has a test (R-M3.5-6 section 3 still holds; the files are the patch's, plus the edits below).
- 9.7 now has a `ValueError` case.
- 9.8 checks 1 to 4 are in place.
- 10.1 now has `test_physics.py`, `test_cycle.py`, `test_data_files.py` (labels part), `test_cli.py` and `test_batch_dependence.py`.
- `test_isolation.py` adds a TP-03 import scan (standard library, numpy and scipy only) and a TP-43 GA-word scan of names and strings.
- `test_batch_dependence.py` holds the B-8.2 ceiling on every result key, and it fails if a new key appears without a ceiling. That is a good guard for the 1.0.0 diagnostic keys.

Coverage limits I accept, because each is recorded:
- `test_physics.py` uses analytic and dense-solver references, not the V-01 to V-15 values of 6.4. The Test Engineer raised this as F-0275.
- `test_errors.py` and `test_version.py` are not written. Their content is M4.3 and M4.4 work.

**Every skip names a 1.0.0 item.** All but one also name the milestone. The diagnostic-keys skip in `test_cycle.py` does not (F-0278 item 4).

**F-0173.** I confirm all five items and close the finding. The details are in `findings/F-0173.md`. In brief:
- Item 1: the three skips are conditional. I added a stub `--version` to a scratch copy, and two of the three tests then ran by themselves.
- Item 2: the `ValueError` case runs through both commands.
- Item 3: I planted a module-level `ToyBWR` in a scratch copy. The wider `model` check caught it and named it.
- Item 4: `_b0_cli()` fails when the file is missing, and a test proves it.
- Item 5: the citation is now 9.3 item 3.

One new weak point: the carried body of `test_released_hashes` passes a path to `data_sha256`, but 3.1 defines its argument as a loaded data dict. It will fail at M4.4 rather than hide anything (F-0278 item 3).

**F-0274.** The Engineer is the finder, so I do not confirm it. My unpinned 4-core run of `toybwr/tests` (88 passed) agrees with its resolution note. Two things back the fix:
- The report header states the pin.
- The `test_case_bit_identical` message names the thread setting.

**Bit-identity and callers (component note 8.5).** I did not rerun `run_bit_identity.py` or `run_callers_check.py`. They read `build/prototypes/regression/` and the CPGA export, which are outside my inputs. Two passing tests cover the claim on the branch:
- the model-side lock `toybwr/tests/test_regression.py`, which checks every B0 result, `solve_core` and CLI case at bit-identity through `toybwr`;
- the GA-side lock (19 of 19).

My own line `diff` of the moved code adds to this. I take the four-route result from TEST-RES-M4.10.

## 4. T-M4.10-15: 9.11 row by row on the branch

| 9.11 row | At `d693b95` | Status |
|---|---|---|
| Module docstring | `toybwr/model.py` is neutral: "vectorised over a batch of loadings (P loadings per call, P = 1 or more)", and the encoding is "for optimizers that search a continuous space". The harness paragraph is in the adapter | holds |
| `decode`, `encode`, `reference_keys` | Names frozen, unchanged. The docstrings are still v0's ("Random keys (P, n_cand) -> loading patterns"); the 9.11 wording is not applied | **does not hold (F-0278 item 1a)** |
| `evaluate_patterns`, `evaluate_loading`, P | Names neutral; "population" appears nowhere. P is used undefined in eight method docstrings | **does not hold (F-0278 item 1b)** |
| Result keys | unchanged (the dump in section 2) | holds |
| GA state or caches | No `model()`, `_MODEL` or module-level `ToyBWR` (also guarded now by the F-0173 item 3 test). Importing opens no data file | holds |
| Generational batches | The batch-wide stopping test stays (decision #16). `test_batch_dependence.py` bounds it by the B-8.2 ceiling | holds (documented and tested) |
| Command line | "Evaluate random-key vectors …", prog `python -m toybwr`, frozen header "pattern …" | holds |
| Objective scalars | none in `toybwr`. `test_objectives_equal_result_keys_bit_for_bit` passes | holds |
| One-loading evaluation | A batch of one gives all 20 keys, and a repeat is bit-identical. 1D input to `decode` and `evaluate_loading` is M4.3; the test skips until then | holds for M4.10 |
| Version identifier | M4.4 | not in M4.10 |
| Optimizer features | none added | holds |

**Evidence.**
- I ran `run_neutral_review.py` (unchanged, pointed at the export). Its output is identical to the M3.5 `neutral-review.log`: 0 GA terms, no file opened at import, no glue names, no `ssga` module imported.
- My own search of `toybwr/*.py` (names, strings and comments; the terms of R-M3.5-9 plus `ssga`) finds no hit.
- In `toybwr/tests/`, the only hits are "GA" and "ssga" in `conftest.py`, `test_isolation.py` and `test_regression.py`. They name the GA package to block it, scan for it or skip the GA problem triples. 9.8 check 3 allows this, and it is not model text.
- The new TP-43 test passes.

**Frozen names unchanged:** see section 2. Every name listed in R-M3.5-9 "Frozen names" is present with the same signature.

## 5. House standards

- **Docstrings.** Every new module, class and function has one. Two exceptions are nested helpers: `T` inside moved v0 code (frozen) and `counting` in the adapter test. I accept both.
- **Comments.** They say why, for example on the conftest BLAS pin, the `json` import and `prog`.
- **Voice.** The text is plain. One stale word: `toybwr/__init__.py` still says "this prototype" (F-0278 item 2).

## Findings

- **F-0173** (finder): confirmed and closed.
- **F-0278** (new; major overall, routed to the Engineer; items 3 and 4 are for the Test Engineer):
  1. the 9.11 docstring items are missing (major);
  2. a stale word, "prototype" (polish);
  3. `test_released_hashes` passes the wrong argument to `data_sha256` (minor);
  4. one skip names no milestone (polish).

  The Team Lead may split it.
- **F-0274**: not mine to confirm. My run agrees with the fix.

## Proposed glossary entries

- **Post-image blob id:** the git object hash, in a patch's `index` line, of a file after the patch is applied. Equal ids mean equal bytes.
