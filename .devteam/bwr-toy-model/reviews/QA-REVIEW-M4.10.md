---
id: QA-REVIEW-M4.10
type: review
author_role: qa-reviewer
milestone: M4.10
version: 2
status: in-review
owner: team
inputs: [D-0018, REL-BRANCH-001, SPEC-COMP-M4.10-SPLIT, "SPEC-TECH-001 (v7.4 file as given; 3, 9, 10)", "build/prototypes/split/ (split.patch, review-qa.md R-M3.5-6, review-optimizer-neutral.md R-M3.5-9, optimizer-neutral-review.md, run_neutral_review.py, neutral-review.log)", TEST-RES-M4.10, F-0173, F-0274, "commits 431eee6 and d693b95 on toybwr-hardening", "v2 (D-0019): F-0278, F-0270, F-0275; commits db04f95, 7038417, 785b7af and b14e211 on toybwr-hardening; _runs/D-0019-eng/astproof.py; SPEC-TECH-001 v7.4 (6.4, 9.11); CALC-001 v3; DOCS-FRAG-M4.7-provenance-and-rationale v3; RES-LIT-001 v3.1; RES-LIT-002 v4.3"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# QA review QA-REVIEW-M4.10 of the package split on the team branch (T-M4.10-11, T-M4.10-15)
Verdict: pass

**Version 2 (D-0019).** The fixes for F-0278 are on the branch, and I confirmed them. Every 9.11 row that applies at M4.10 now holds, so T-M4.10-15 passes. I closed F-0278. In the same pass I confirmed and closed F-0270 (citations in the M4.7 fragment) and F-0275 (V-check rows in `test_physics.py`). Section 6 has the details. Sections 1 to 5 are the version 1 record (verdict then: pass with fixes), and I have left them as they were.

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

## 6. Version 2 (D-0019): confirmation of F-0278, F-0270 and F-0275

**How I worked.** I changed no git state. I exported `d693b95`, `db04f95`, `7038417`, `785b7af` and `b14e211` with `git archive` into my scratch folder and ran everything there. The environment was Python 3.13.18, 4 cores, no thread variables set, `PYTHONDONTWRITEBYTECODE=1` and `-p no:cacheprovider`. I wrote nothing to the repository. The branch was still moving while I worked: the Test Engineer's `910afe1`, `afba95a`, `aa27be7` and `b14e211` came after the commits I was asked to check. I read those commits only where they touch `test_physics.py`.

### 6.1 F-0278: confirmed, closed

| Item | What I checked | Result |
|---|---|---|
| 1a: 9.11 wording for `decode`, `encode`, `reference_keys` | I read the docstrings at `7038417`, and I searched `toybwr/*.py` for "random key", "key vector", "population", "genome", "fitness", "generation" and "prototype" | Each of the three docstrings says "an encoding of a loading as a real vector, for optimizers that search a continuous space". Only `toybwr/cli.py` has hits: "random-key vectors" and "key vector". 9.11 says that command-line text stays unchanged, so these are allowed |
| 1b: P defined in each method docstring | I parsed `toybwr/model.py` with `ast` and listed every docstring that uses P, with whitespace collapsed | All eight methods F-0278 names define P as "the number of loadings in the batch, 1 or more": `decode`, `rod_fraction`, `haling_shape`, `critical_search`, `state_solve`, `evaluate_patterns`, `evaluate_loading` and `_exposure_at_target`. The module functions `power_iteration` and `solve_core` also use P. `solve_core` defines it as the number of maps. In `power_iteration`, P is the number of rows of `kinf` ("batched over rows"), not necessarily a number of loadings. The module docstring defines P as well. F-0278 did not cover these two functions, and I accept them as they are |
| 2: stale word in `toybwr/__init__.py` | `git diff db04f95 7038417` | "this prototype does not have them" now reads "this version of the package does not have them yet" |
| Proof that only docstrings changed | I wrote my own script with the method the commit message describes (remove module, class and function docstrings, then `ast.dump(include_attributes=False)`). I ran it on `db04f95` against `7038417`, and on `d693b95` against `7038417`. I also read `_runs/D-0019-eng/astproof.py` | The dumps are equal in both comparisons. `toybwr/model.py` gives `136e92b1…085c27` and `toybwr/__init__.py` gives `a82d48fc…fc5962`, the hashes the commit records. `git diff --stat d693b95 7038417` shows only the four expected files. `toybwr/model.py` and `__init__.py` are unchanged from `7038417` to `b14e211` |
| 3: `test_released_hashes` passes a loaded dict | I read the diff. Then, in a scratch copy of `7038417`, I gave `toybwr` a stub `data_sha256(data)` written from SPEC-TECH-001 5.3, and a `RELEASED_DATA_SHA256` holding the three files' hashes | The test opens each file with `json.load` and passes the dict, as 3.1 defines it. With the stub, all 6 tests in the file passed. When I changed one hash, the test failed and named `ssga/data/bwr_toy_data_560.json`. So the check is right, and it will catch a wrong file at M4.4 |
| 4: the skip names its milestone | `pytest -rs` | "… 1.0.0 items (SPEC-TECH-001 3.4) that arrive at M4.4". Every skip in `toybwr/tests` now names M4.3 or M4.4. The exceptions are the two GA-glue skips in `test_regression.py`, which are not 1.0.0 items |
| Suite at `7038417` | `python -m pytest -rs toybwr/tests`; `python -m pytest tests` | 88 passed, 10 skipped (6.4 s); 142 passed, 8 skipped (26.1 s). These match the commit message |

**9.11 at `7038417`.** The two rows that failed in section 4 now hold:
- the `decode`, `encode` and `reference_keys` row;
- the `evaluate_patterns`, `evaluate_loading` and P row.

None of the other rows changed, because the only code change was to docstrings (the `ast` proof above). Those rows still hold as section 4 records them. The version identifier is still M4.4 work. **The T-M4.10-15 verdict is pass.**

### 6.2 F-0270: confirmed, closed

I read the fragment (`docs/fragments/M4.7-provenance-and-rationale.md` v3; the Writer's fixes went in at v2), RES-LIT-001 v3.1 and RES-LIT-002 v4.3. I did not re-fetch the sources. My own reading of them is recorded in F-0270, and I checked each fix against it.

| Item | Fragment v3 | RES-LIT-001 v3.1 / RES-LIT-002 v4.3 | OK? |
|---|---|---|---|
| 1. Row 13b | Cites R47 sec. 5.2.2 (p. 62) and Table 5.1 (p. 64), with the "Table 6.1" misprint note, and R48 sec. 2.2 (p. 6). Verdict Supports, as a vendor design limit and not a technical-specification limit. Grade Moderate (one vendor family). It notes the 1.3% target of Table 5.2 and keeps the R32 and R31 comparison. "Assumed, no published source found" is gone | New RES-LIT-002 sec. 3.1 gives the same locators, verdict and grade, and says why Table 2-2 is not cited (its row is redacted). The sec. 6 access notes for R47 and R48 are updated. RES-LIT-001 sec. 8 has a pointer to it | yes |
| 2. R17 and the reflector | Row 4 and Part 3.4 cite R16 alone. Row 11 keeps R17 for the void branches | Secs. 3 and 9 (albedo row) cite R16 alone. The R17 access note records that "reflector" does not appear in it | yes |
| 3. "Lowest cold" | Part 5.1: "Both R8 and R9 show that blade worth rises with void; R8 also shows that it is lowest cold." | Secs. 4 and 10 say the same. Sec. 4 adds that R9 has no cold case | yes |
| 4. The speed-up reading | Part 5.2: "As the developers read them, the published speed-ups …" | RES-LIT-002 sec. 4 still labels it "My reading" | yes |
| 5. R50 | Reference: January 1993, pp. 51 to 53. Row 7: an S-shaped curve "follows from R50's description", as context only | RES-LIT-002 sec. 6 gives the same, with a note on where each copy puts the page break | yes |
| 6. R12, R29 | Row 9: "R11, R13 (… R12 consistent)". Row 15, Part 2 and Part 3.4 attribute "fitted to plant data" to R28 and use R29 only to identify FLARE. One node per assembly is given as the developers' description | RES-LIT-001 secs. 3, 5, 7.1 and 9 say the same. The sec. 5 grade for the peak drops to Moderate without R12, and the change note says why | yes |
| 7. Reference-list header | "R35 to R50 in its addendum (RES-LIT-002 v4.3; R50 was added there in version 4.1)". The frontmatter names the current versions | RES-LIT-002 sec. 6 and RES-LIT-001 sec. 12 say the same | yes |
| 8. R48 in row 12 | Part 4.4: 0.90 is the midpoint of 0.874 and 0.93 (0.902), and R48's 10% margin (about 1 / 1.1 = 0.91) is consistent with it. Row 12 says what each of R30, R47, R48 and R49 contributes | RES-LIT-002 sec. 3 says 0.90 was not chosen on R48's basis and that R48 is consistent with it | yes |

The old RES-PROV-SRC-001 wording is now F-0277's matter: the fragment notes say that F-0277 is closed and that RES-PROV-SRC-001 is superseded for these rows. It is not part of this confirmation.

### 6.3 F-0275: confirmed, closed

**Rerun on `785b7af`.**
- `python -m pytest toybwr/tests/test_physics.py`: 45 passed, 1 skipped (V-13 (b)), 6.7 s.
- `python -m pytest toybwr/tests`: 119 passed, 11 skipped (12.6 s).
- `python -m pytest tests`: 142 passed, 8 skipped (30.7 s).

All three match the resolution note.

**Rerun on `b14e211`** (the branch head when I worked).
- `test_physics.py`: 45 passed, 7 skipped, 6.7 s. The 7 skips are the seam tests.
- `toybwr/tests`: 156 passed, 210 skipped.
- `tests`: 144 passed, 41 skipped.

The larger skip counts come from the Test Engineer's M4.3 and M4.4 test commits. I did not review those commits; that is not part of this assignment.

**Rows against 6.4 and CALC-001 v3.** I checked every constant in the test file against the CALC-001 v3 outputs: the BM-02/BM-06 values (analytic and FD at m = 1, 2 and 4), BM-03, BM-04, BM-05, BM-07-2D (FD at m = 1, 2 and 4, analytic, and the +8.1e-4 m = 1 error), the BM-08 shapes and centre/average ratios, and the BM-09 dominance ratios. All are equal at the digits CALC-001 states. I also checked each test's tolerance against its 6.4 row.

| Check | Measured on my rerun | Rule met? |
|---|---|---|
| V-01 | four cores, both symmetries, hot and cold | yes (1e-9, 1e-8) |
| V-02 | code − FD ≈ −1.1e-11 to −1.2e-11 for all four cases; error vs analytic +6.285e-5 (BM-02), +4.857e-5, +5.669e-6, +4.312e-6 | yes (1e-6). The rebuilt FD scheme first reproduces CALC-001's BM-02 (8 digits) and BM-03 (6 dp) values, so it can supply BM-04 |
| V-03 | R(2, 4) − analytic between −2.2e-16 and +1.95e-9; strictly rising in α; α = 1 gives 1.10 | yes (2e-6), in the documented R(2, 4) form |
| V-04 | observed order 1.9981; R(2, 4) = 1.07725983 | yes ([1.8, 2.2]; 2e-6) |
| V-05 | k at m = 1, 2 and 4 equals the FD values; order 1.9658; m = 1 error +8.135e-4 | yes (rules 1, 3 and 4) |
| V-06 | shape difference 4.28e-4 (hot) and 4.24e-4 (cold); centre/average 1.72422 and 1.78788 | yes (5e-4; 2e-3) |
| V-07, V-08, V-09, V-14 (a) | as the resolution note states | yes |
| V-11 | fit − estimate +0.00007 (hot) and +0.00019 (cold); estimate − analytic +0.00201 and +0.00161 | yes (0.005; 0.01) |
| V-13 (a) | 36 maps at `785b7af` and 44 at `b14e211`. Largest iteration count 765 (764 core, index 330, hot rodded). No reference at its cap. Every \|Δφ\| ≤ 2.7e-5, except the known exception at 1.008e-4 | yes. The exception is allowed only on that map and only up to 1.0085e-4 |

**Do the tests bite?** In a scratch copy of `785b7af`, I multiplied the half-node term `d` in `_albedo_coeff` by 1.001. Nine tests failed: V-02 (BM-02 and BM-03), V-04, V-05, V-09, V-13 (a) on all three cores, and the closed-form albedo test. So the rows detect a small change in the boundary treatment.

**Departures from the 6.4 wording.** The note and the module docstring both record these, and I accept them.
- V-03 and V-04 use R(2, 4) instead of R(4, 8) or m = 8. The m = 8 forms stay in CALC-006, under the m ≤ 4 limit of 6.1 and 10.1.
- The V-05 rule (2) and the V-06 m = 8 rule are left to CALC-006 for the same reason.
- V-11 uses `tol = 5e-324` instead of 0 (F-0280).

I also note two places where the tests are stricter than 6.4, which I accept:
- V-02 asserts that the error against the analytic k is positive, and that the BM-02 error rounds to 6.3e-5.
- V-05 asserts that its rule (4) error rounds to 8.1e-4.

6.4 only asks for these values to be reported. Both are fixed by the FD rule that is already judged, so the extra asserts cannot fail on their own.

**After `785b7af`.** The Test Engineer's addendum in F-0275 describes `afba95a` and `b14e211`:
- the fast set no longer uses scipy;
- V-13 (a) uses labelled loadings, plus the top-DR loading that a label misses;
- V-13 (b) is now written.

I read the `test_physics.py` diff from `785b7af` to `b14e211`. The tolerances and expected values are unchanged, and the rows still pass. The V-13 (a) set grew to include set index 350 on the 560 and 764 cores. The seam tests belong to the M4.4 review, and I did not judge them here.

## Findings

- **F-0173** (finder): confirmed and closed.
- **F-0278** (new; major overall, routed to the Engineer; items 3 and 4 are for the Test Engineer):
  1. the 9.11 docstring items are missing (major);
  2. a stale word, "prototype" (polish);
  3. `test_released_hashes` passes the wrong argument to `data_sha256` (minor);
  4. one skip names no milestone (polish).

  The Team Lead may split it.
- **F-0274**: not mine to confirm. My run agrees with the fix.

**Version 2 (D-0019):**
- **F-0278:** confirmed and closed (6.1).
- **F-0270:** confirmed and closed (6.2).
- **F-0275:** confirmed and closed (6.3).
- No new finding. I did not use F-0284.

## Proposed glossary entries

- **Post-image blob id:** the git object hash, in a patch's `index` line, of a file after the patch is applied. Equal ids mean equal bytes.
