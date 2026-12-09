---
id: QA-REVIEW-MC01
type: review
author_role: qa-reviewer
milestone: MC-01 (release 2.1.0)
version: 1
status: draft
owner: team
inputs: ["D-0042 (T-MC01-5b)", "SPEC-COMP-MC01-FUELLIB (v1.2)", "SPEC-BEH-001 (B-3.9, B-9.12, B-13.1 to B-13.9)", "SPEC-TECH-001", "CALC-017 (v1.2) with its JSON and table", "build/notes/T-MC01-3", "RES-LIT-003 (v1.1)", "DOCS-FRAG-MC01-LIB (v1.1)", "QA-CIT-005", F-0411, F-0430, "F-0449 to F-0454", F-0480, F-0486, "tests/test-plan-MC01", "repository: claude/project-thread-gibxdl at 5bd114a (code at ea9583a); base dbd6484"]
visible_to: [team-lead, qa-reviewer, engineer, architect, liaison]
---

# QA review QA-REVIEW-MC01 of the 2.1.0 build (fuel-type library and fresh-type selection)
Verdict: pass with fixes

## Summary (first person)
I reviewed `git diff dbd6484..HEAD` for `toybwr/`, `tests/`, `ssga/data/` and `make_listings.py` against SPEC-COMP-MC01-FUELLIB v1.2 sections 3 to 7 and B-3.9, B-9.12 and B-13.1 to B-13.9. I audited CALC-017 and reran it from a clean copy. I repeated the 3.7 lock check myself by regenerating `_2.1.0` from commit A. I confirmed and closed my six citation findings (F-0449 to F-0454).

The code is correct against v1.2 in every case I probed. Both test suites pass. The notebook reproduces byte for byte, and the default problem is bit-identical to 2.0.0. I raise two small findings. F-0500 (minor): the notebook still carries two research statements that RES-LIT-003 v1.1 corrected. F-0501 (polish): a stale comment in `cli.py`. Neither changes a number, so neither blocks the lock. I recommend fixing F-0500 before the docs commit, because the Writer takes text from CALC-017.

TEST-RESULTS-2.1.0 did not exist when I finished, so I did not read it.

## Spec compliance
- **3.1, 3.2 data.** The six files define A, B and the 40 `E<ee>G<g>` types in the 3.2 key order, with `library`, the descriptors, the `null` Gd2O3 for A and B, and the label rule. The `toybwr/data` and `ssga/data` copies are byte-identical. The format is `json.dumps(indent=1)` with no final newline (F-0429).
- **3.3 selection (E-L18).** `check_fresh_types` runs after `check_data` and before any table is built. I probed every row of the 3.3 table, plus `("all",)` in a list (reported as unknown name `'all'`, as 3.8.2 accepts), a `set` (wrong kind), a numpy `str_` element (accepted) and a duplicate unknown name (reported as unknown first). Every message matches 3.3 and 3.8.1, and the unknown-name list is written in full.
- **3.4 inventory.** Fresh candidates come first (F per selected type, in sorted order), then the burned entries in file order. `reference_pattern` is None under a selection. On a file whose inventory has no fresh entry, the selection is refused with the 3.3 message. With `fresh` given, E-E12 checks only problems built with a selection. On a 2.0.0-style file with `fresh_types=["A"]`, the model builds with `.types.` before `.local`, as the 3.6 grammar requires.
- **3.5 CLI.** I checked the empty name, `--reference` with `--fresh-types`, `--fresh-types X --version` (prints the selected identifier) and `all,E45G4` (E-L18 unknown `'all'`). All give the stated output and exit code. Note: the comment on the `--version` branch is now false (F-0501).
- **3.6 version.** `MODEL_VERSION` is 2.1.0. `RELEASED_DATA_SHA256` equals the canonical hashes of the three files that CALC-017 prints. The selection hash follows the 3.6 rule (T-11).
- **3.7 lock.** I checked this independently; see the section on the 3.7 check below.
- **3.8 checks.** E-L16 (a) to (h), with (f1), (f2) and (g1) to (g3), and E-L17 are in the stated order. E-L12 lists the allowed (non-library) types and refuses library types in the inventory. Bools are refused as numbers in (c), (d) and (e) (`_is_number` and `_is_int` exclude bool). A 2.0.0 file with no descriptor keys still loads and is marked `.local` (B-9.11).
- **Constraints.** `toybwr` imports nothing from `ssga` (grep, plus the isolation tests). No `ssga/*.py` file changed; the only `ssga/` changes are the three data copies.
- **F-0430 commit pin.** `make_listings.py` checks the full hash with `rev-parse --verify <COMMIT>^{commit}`. It reads every module with `git show <COMMIT>:`, keeps the SHA-256, `ast` split and rerun checks, and `--check` also fails when a listed module at HEAD differs from COMMIT. At 5bd114a, `--check` prints "8 files, 0 differ; 0 modules at HEAD differ from ea9583a" and exits 0. The workspace copy is byte-identical. The pin logic is sound. F-0430 itself stays with the Engineer and the Writer (`check_citations.py` is expected to fail until D-0043).
- **Staged findings.** F-0486 (polish, routed to the Engineer): I reproduced it. `ToyBWR(fresh_types=["E45G4"]).reference_keys()` raises "the data file has no reference_pattern". The spec accepts the existing message, so I agree it is polish and I do not raise a duplicate. F-0480 (docs) is outside this review (item 6); I will check it in D-0043.

## Quality and security
- Input checks at all three trust boundaries (data file, `fresh_types` argument, command line) fail closed, with one `ToyBWRInputError` each. I found no path that builds a model from an unchecked selection.
- No secrets. No new file writes in the model. CALC-017 writes the repository's data files and figures by design (spec 3.9), and its How-to-reproduce cell says so.
- The code is readable. Each new block cites its spec section, and the comments say why (for example, why E-L17 uses exact equality).

## House standards (docstrings, voice, terms)
- Every new or changed function (`check_fresh_types`, `_check_descriptors`, `_j`, `as_loading`, `_identifier`, `ToyBWR.__init__`, `main`) has a docstring covering arguments, return value, errors and assumptions. The module docstrings are updated. `stale_modules` in `make_listings.py` has a one-line docstring, which fits the rest of that script.
- The notebook is in the first person and plain. The terms are defined in spec section 2.
- One stale comment: F-0501.

## Notebook audit (reproduced: yes)
- **C13 sections.** CALC-017 v1.2 has all of them: header table, Purpose, Inputs and sources (value, units, source, grade and reason in each row), Assumptions and limitations, Method, explained code cells, Results with checks, Conclusions, How to reproduce. The header links F-0411 and spec 3.9. Assumed values are marked "assumed, no published source found": H12, the −0.002·w term, the cold swing, G, and n.
- **Wording.** The check-5 cell and the change note match spec v1.2 3.9 and RES-LIT-003 v1.1 (F-0453). Two statements still differ from RES-LIT-003 v1.1: the residual grade and the "BOL window" in the Conclusions (F-0500).
- **Rerun.** I put a fresh copy of the notebook in `build/calcs/` of a clean worktree at 5bd114a and ran it with `jupyter nbconvert --execute`. Results:
  - Checks 1 to 7 print PASS, then "all 7 checks pass".
  - Every printed output equals the stored output, except the absolute repository paths.
  - `CALC-017-fuel-library.json` and `CALC-017-library-table.md` are byte-identical to the workspace copies (and the JSON to the run-folder input).
  - The six data files and the eight `fig-library-e4*.png` figures were rewritten by the run (new modification times), and `git status` then showed no change against the committed files. So they are byte-identical to the notebook's output.
  - The two folders' copies are byte-identical to each other.
  - `fuel_types_sha256` = `c077752f…7665`, which equals the T-10 literal `FUEL_TYPES_SHA256`. The three printed data hashes equal `RELEASED_DATA_SHA256`.
- **Anchors.** The notebook reads A and B at `dbd6484` (no `2.0.0` tag exists). I checked that the three data files at `dbd6484` are byte-identical to those at `dbafa59` (the commit the old listings pinned as 2.0.0), and that `dbd6484` has `MODEL_VERSION = "2.0.0"`.

## The 3.7 lock check (reproduced independently)
- I compared the committed `_2.1.0` with `_2.0.0`. All 218 arrays have the same names, dtypes, shapes and `tobytes()`. The only metadata fields that differ are `identifier`, `model_version`, `data_files` (equal to `RELEASED_DATA_SHA256` and to the files' byte hashes), `commit` (8557ff9, commit A), `date_utc` and `decision`. `commit_source` is `"--commit"` in both, and the environment fields, seeds, cases and CLI text are equal (v1.2, F-0432).
- I regenerated `_2.1.0` with the unchanged `tests/make_bwr_regression_baseline.py` from a clean worktree of commit A (`--commit 8557ff9…`). My file's arrays are byte-identical to both the committed `_2.1.0` and `_2.0.0`. Its metadata differs from the committed file only in `date_utc`.

## Test coverage
- `python -m pytest -q -rs toybwr/tests` at 5bd114a: 471 passed, 9 skipped. `python -m pytest -q -rs tests`: 275 passed, 1 skipped (the known `test_bwr_toy_adapter.py` skip). Each suite ran in its own process, as the model-side conftest requires. These counts equal the build note's.
- Hooks T-1 to T-17 are present: T-11 is in `test_version.py`, T-17 in `test_isolation.py`, and the GA halves are in `tests/test_bwr_toy_fresh_types.py`. They test the spec: exact message texts for E-L18, E-L16 (a) to (h) including (f2), (g2) and (g3), E-L17, both E-L12 cases and E-E12; bit identity of a selection (T-12); and the permanent `_2.1.0` and `_2.0.0` identity (T-6). I found no gap that needs a finding.

## Load and lean (the load I assumed; lean findings)
- **Load assumed:** one person running a script or a GA on one machine (BRIEF-001, SPEC-TECH-001). The largest new structure is `fresh_types="all"` on the 764 core: 42 × 95 fresh plus 152 burned candidates. The `types.index` look-up per candidate is O(n_cand × 42), which is negligible at this size. I found no list that only grows, no race and no per-item query.
- **Lean:** the build reuses `_fail`, `_r`, `_is_number`, `_is_int`, the existing table lines and `_validate`, as spec section 8 says. I found no dead code, unused option or new dependency. Two trivial redundancies (`str(t)` on names already checked to be `str` in `check_fresh_types`, and the `np.bool_` branch of `_j` for values parsed from JSON) cost nothing and are not findings.

## Findings raised
| ID | Type | Severity | Routed to | Summary |
|---|---|---|---|---|
| F-0500 | calc-notebook | minor | engineer | CALC-017 still says the residual is "moderate size" and that the Gd-type `k0` is "near the published BOL window of 1.03 to 1.05"; RES-LIT-003 v1.1 says Weak to Moderate, BOC, and 19 of 32 below 1.03. Text-only fix. |
| F-0501 | defect | polish | engineer | `cli.py:73` comment says options other than `--data` are ignored with `--version`; `--fresh-types` is not. |

Confirmed and closed: F-0449, F-0450, F-0451, F-0452, F-0453, F-0454 (the Confirmation section of each is filled).
