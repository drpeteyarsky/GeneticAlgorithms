---
id: QA-RERUN-CALC-009
type: review
author_role: qa-reviewer
milestone: M4
version: 1
status: in-review
owner: team
inputs: [D-0023, CALC-009 v1, CALC-006 v4.2, CALC-004 v2.1, SPEC-TECH-001 v7.7, SPEC-COMP-M4.5-HOTWORTH v1, SPEC-COMP-M4.2-VERIF v1.2, F-0296, F-0304, REL-BRANCH-001 v2]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# QA review QA-RERUN-CALC-009 of CALC-009 v1 (rerun), the F-0296 confirmation and the F-0304 changes

Verdicts:
- **Part 1, CALC-009 v1 rerun (T-M4.5-9): pass with fixes.** It reproduces exactly, counts included. The fixes are wording only (F-0302 items 2 and 3).
- **Part 2, F-0296 items 1, 3 and 4: confirmed (closed as finder).** Item 2 stays open for decision #17.
- **Part 3, the F-0304 changes. Overall: pass with fixes.**
  - (a) `6fbda29`: pass.
  - (b) `9eacede`: pass with fixes (F-0302 items 4 and 5).
  - (c) `52232a0` plus `94cc5e7`: pass.
  - The match with v7.8 is still open: v7.8 has not returned, so I cannot yet check (a) and (c) against v7.8 7.4 and 6.6.1.

New finding: **F-0302** (minor; five items, routed per item).

## Part 1: rerun of CALC-009 v1

### What I ran

- **Notebook.** `build/calcs/CALC-009-before-after-hot-worth.ipynb` v1, from my input copy. It is byte-identical to the workspace file (SHA-256 `c2cffa2e8271f909…`).
- **Clean start.** I ran a copy in my scratch folder with `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1200`. That gives a fresh kernel and a fresh worker process per version. Wall time was 2 min 10 s, which is inside the notebook's "2 to 3 minutes".
- **Revisions.** The notebook compared tag `1.0.0` (`b1f1c6f`) with commit A, `7ec93ef`. It fell back to commit A because the `2.0.0-dev.1` tag does not exist yet: `git tag -l` lists only `1.0.0`. This matches the assignment ("1.0.0 against `2.0.0-dev.1` commit A `7ec93ef`").
- **Side effects.** The notebook runs only read-only git commands (`rev-parse`, `diff`, `archive`). It deleted its temporary exports, and it changed nothing in `/home/user/ga-team`.
- **Environment.** Python 3.13.18, numpy 2.5.3, scipy 1.18.1. The notebook's own run printed the same versions.

### Result: it reproduces

I compared the text output of every code cell (9 cells) between the committed notebook and my rerun. **All 9 are identical character for character, and no cell differs.** That covers:
- Step 1: the revisions, and the list of changed files (only the six data files and `toybwr/version.py`);
- Step 2: `cheb-v0` on both sides, and predictor line 867;
- Step 3: the data-file diffs (only `control.rod_worth_hot_dk_inf`, 0.16 → 0.22, in all six files), the identifiers and the data hashes;
- Steps 4 to 7: every reference-loading number, the item 3 table, the rank agreements and the core maps;
- **Step 8, the counts section (7.7 item 9):** all 18 entry-point tables and all 504 counts. 180 counts change by more than 2%, and 85 of those are at the judged entry points. The recorder check passes, and no solve hits its cap at any entry point;
- the summary, and all 9 sanity checks (PASS).

The counts are exact, so this confirms the 11.1 rule 7 claim on this machine.

### Audit against C13, HOTWORTH 5 and 6, and SPEC-TECH-001 7.7

- **Sections.** All present: the frontmatter table, Purpose, Inputs and sources (with units and sources), Assumptions and limitations, Method, Steps 1 to 8, Results, Conclusions and How to reproduce.
- **Order.** Items 1 to 7 and 9 of 7.7 appear in the order that HOTWORTH 5 sets. Item 6 is stated in one line, as asked.
- **Counts section (HOTWORTH 6).**
  - It counts per call site, at the 11.2 entry points.
  - It uses the same counting instrument as CALC-006 and `test_physics.py`.
  - It checks that the recorder changes nothing, with `np.array_equal` (NaN equal to NaN, with the reason stated).
  - It applies the 2% wording rule and names the rows.
  - It adds the information rows P = 1, 10 and 300, and row iterations. These are clearly labelled as information.
- **Departures from the spec, all stated with a reason:**
  - It uses `git archive` exports instead of worktrees.
  - It adds a tie-break on s in the 7.7 item 4 (a) ordering.
- **Code.** Every function in the worker has a docstring. The inline comments explain why.
- **My checks of the conclusions against the outputs.** These figures match the outputs:
  - the ranges in conclusion 6: total row iterations +0.4% to +2.9%, +3.3% to +4.5% and +1.6% to +7.8%; solves up to +15.4%; iterations up to +14.2%; ARO iterations −15.4% to +1.9%;
  - "180 of 504";
  - the 56 → 32 rodded nodes and the 0.96 → 0.84 and 0.14 → 0.22 insertion fractions;
  - the feasibility and crossing counts.

### Problems (in F-0302)

- **Item 2 (polish, Engineer). Conclusion 4 gives the wrong reason why BWR-cost and BWR-margin rank alike.**
  - The text says that cv alone decides the order because almost every loading has cv > 0.
  - On the 240 core, 32 loadings (1.0.0) and 21 loadings (`2.0.0-dev.1`) are feasible, so they tie at cv = 0. Among those, c (the shortfall) decides the order. I checked this in a separate run of the same 300 loadings.
  - The real reason is that no two loadings tie on both (cv, c). None of the feasible loadings has a shortfall of 0, so s never decides. The result itself is correct.
- **Item 3 (polish, Engineer). Conclusion 6 omits two larger site changes.**
  - It calls the predictor-search iterations at 764 / P = 300 (+30%) "the largest site change". At that row the row iterations change by +32.3%, and at 764 / P = 1 the predictor-search solves change by −21.9%.
  - At the judged rows, the search-site row iterations reach +17.3% (764 / P = 75). The text gives only the 14% iteration figure.
  - Name the measure, or give these figures too. No number changes.

### Note (not a defect)

HOTWORTH 4 says to tag `2.0.0-dev.1` on commit B (`74505f6`). That tag does not exist yet. The notebook handles this and says so. When the tag lands, Step 1 checks it against commit A. A rerun on the tag should give the same text, apart from the revision line in Step 1.

## Part 2: confirmation of F-0296 items 1, 3 and 4 (finder)

| Item | Where | What I checked | Result |
|---|---|---|---|
| 1.1 | CALC-006 v4.2, Assumptions cell | The "Not in this version: V-13 (b)" text is gone. The last bullet now says V-13 (b) is in this version (added in v4). The first bullet now reads "v4 and v4.1 ran on 1.0.0. v4.2 runs on the hot worth step" | fixed |
| 1.2 | CALC-006 v4.2, `V13B_LINE` | It prints "measured in this version (CALC-006 v4.2)", which matches the version field | fixed |
| 1.3 | CALC-006 v4.2, title and `inputs` | Both say SPEC-TECH-001 **v7.6**, and the inputs row points to 6.4 V-13 and 6.6 for the warm-start bound, marked provisional on #17 | fixed |
| 1.4 | CALC-006 v4.2, Results table | The known-exception rows now print their bound in the limit column: `1.0080e-04` (flat) and `2.2234e-04` (warm, `2.0.0-dev.1`). The format is `{limit:11.4e}`, with a comment that gives the reason | fixed |
| 3.1 | CALC-004 v2.1, Inputs row "Version under test C" | It now says the tag is at `b1f1c6f`, names what `aabce6a` changed, and explains why no timed call runs the changed line. I checked the claim: `git log 9f31095..b1f1c6f` gives 6 commits, and a non-test diff touches only `toybwr/checks.py`, `toybwr/model.py` and `toybwr/version.py` | fixed |
| 3.2 | CALC-004 v2.1, Results (Step 7) | The 560 / 75 checks-alone row reads "pass (rule-3 flag; information)". The last line now ends "rule-3 flag (information): 560 / 75". Conclusions item 5 says the flag goes to the Team Lead | fixed |
| 4.1 | `d20c92d`, `tests/test_bwr_toy_adapter.py::test_lock_metadata_check_names_both` | It now has 9 cases. The identifier-only case is added. The case list matches `toybwr/tests/test_version.py::METADATA_CASES` case for case and in the same order | fixed |
| 4.2 | `d20c92d`, `::test_lock_cites_no_v5` | It now also reads `tests/make_bwr_regression_baseline.py`, for the "SPEC-TECH-001 v5" string only. **Mutation check:** on an export of `d20c92d`, both tests pass (10 passed). After I appended `# SPEC-TECH-001 v5` to the generator in the export, `test_lock_cites_no_v5` fails, as it should | fixed |

Items 1, 3 and 4 are **confirmed** and closed for the finder. Item 2 stays open until decision #17. I added the confirmation to `findings/F-0296.md`.

**One problem I found while checking item 1 is not part of the finding (F-0302 item 1).** CALC-006 v4.2's "How to reproduce" cell ends with a broken bullet: "**v4.2 run:** . For the 1.0.0 record,  reproduces v4.1 …". The command or commit that should come after "v4.2 run:" and before "reproduces" is missing. A reader cannot repeat the v4.2 run, or the 1.0.0 record run, from this cell alone.

## Part 3: review of the F-0304 changes

**Spec status.** SPEC-TECH-001 v7.8 has not returned: `01-spec/technical.md` is still v7.7, and HOTWORTH v1.1 has not returned either. So I reviewed (a) against the Team Lead's D-0023 ruling ("exact tolerance (0)"). I cannot yet confirm that it matches v7.8 7.4. **When v7.8 lands, I need to recheck that 7.4 lists `n_solve_unconverged` and `search_converged` at 0.** The code comment already cites "v7.8".

Branch heads: `9eacede` when I reviewed (a) and (b), and `94cc5e7` when I reviewed (c). The worktree was clean at `94cc5e7`.

### (a) `6fbda29`: exact lock tolerance for `n_solve_unconverged` and `search_converged`: pass

- **The change.** `TOLERANCES` in `tests/test_bwr_toy_regression.py` gains both keys at 0. The comment says why: a count and a flag, exact like `n_fresh`. It also says that B0 has neither key.
- **How the reader compares them.** `largest_difference` casts to float, so booleans compare as 0 and 1. The reader compares with `diff > tol`, so 0 means exact. The reader loops over the keys in the baseline, so B0 (without the keys) is not affected.
- **The model-side reader** needs no change. It compares bit for bit (9.9), which is already exact.
- **The new test**, `test_lock_diagnostic_keys_are_exact`, checks that the tolerance is 0, that equal arrays pass, and that one changed count or flag fails at the right loading.
- **Lock run.** On a `git archive` export of `9eacede`, the GA-side lock passes **19 of 19** against `_2.0.0-dev.1`. Before this change it raised KeyError (F-0304 (a)).
- **On 1.0.0 code.** On an export of tag `1.0.0` with the new `tests/test_bwr_toy_adapter.py` and `tests/test_bwr_toy_regression.py` copied in, the two files pass: 127 passed.

### (b) `9eacede`: the CLI tests compare to the running version's baseline: pass with fixes

**What changed:**
- `toybwr/tests/test_cli.py`: the table test (3 cases) and `test_module_entry_point` now read `BASELINE_CLI` from the file that `_baseline_tag(MODEL_VERSION)` selects. These are the 4 tests that F-0304 names.
- `tests/test_bwr_toy_adapter.py::test_cli_equivalence` (7 cases) reads `_baseline_cli()`, which uses the GA-side lock's `_baseline_tag`.
- Both sides gain `test_cli_baseline_follows_running_version`.

**B0 stays pinned where B0 itself is checked:**
- `test_b0_cli_fails_when_baseline_missing` still reads `_v0` and asserts it holds CLI text;
- `toybwr/tests/test_step_baseline_metadata.py` still pins the SHA-256 of both B0 files;
- `test_version.py` still reads `_v0`'s metadata;
- no B0 check was moved onto the version baseline.

**Runs (each reader in its own process, SPEC-TECH-001 9.8):**
- At `9eacede`:
  - `toybwr/tests/test_cli.py`: 18 passed;
  - the CLI, lock, metadata and v5 tests of `tests/test_bwr_toy_adapter.py`: 25 passed;
  - the `_2.0.0-dev.1` CLI text differs from B0 for all three cores, so these tests really follow the version.
- On tag `1.0.0` code with the new test files copied in:
  - `toybwr/tests/test_cli.py`: 18 passed, with the selected tag `v0`;
  - GA side: 127 passed.

**Problems (in F-0302):**
- **Item 4 (minor, Test Engineer).** `toybwr/tests/test_cli.py` calls `_baseline_tag` at import time.
  - On a version with no baseline of its own, `_baseline_tag` raises LookupError, so the whole module fails at collection. Commit A of HOTWORTH 4 is such a version. I checked: on an export of `7ec93ef` with the new `test_cli.py`, I get "1 error during collection".
  - So 13 of the module's 18 tests are lost along with the 5 that use the baseline. The 13 do not use it: they include the error-handling, `--version` and default-data tests.
  - The GA side does this correctly: it calls `_baseline_cli()` inside the tests, so only the comparisons fail.
  - **Fix.** Make the model side lazy too. For example, use a module-scoped fixture, so that only the 4 baseline tests fail with the rule-5 message.
- **Item 5 (polish, Test Engineer). Two small differences between the two sides:**
  1. The GA-side `_baseline_cli` repeats `_lock()`'s `sys.path.insert` and import, once per call. It could call `_lock()`.
  2. The model-side `test_cli_baseline_follows_running_version` lacks the GA side's check that a non-`v0` baseline's text differs from B0's. Without that check, the test would not notice a step baseline that holds B0's CLI text.

### (c) `52232a0` plus `94cc5e7`: the fast V-13 set re-picked on the version under test: pass

**What changed in `52232a0` (F-0304 (c)):**
- `_v13_picks(core, m)` ranks by the DRs of the version under test (`_version_drs`).
- On 2.x, the hot rodded column comes from one batch evaluation, stopped after its first critical search (`_state0_rod_maps`).
- The ARO and cold columns stay the stored ones. That is correct, because the hot worth does not change them: CALC-009 shows that state-0 ARO k-eff is unchanged and the cold site's counts are unchanged.
- The set is still the first loading of each search plus the top-DR loading of each type where it differs (VERIF 5).
- The new test, `test_v13_picks_dr_matches_loading_alone`, checks two things: each type's top-DR loading is in the set, and the batch DR of the top hot rodded loading agrees to 1e-8 with the DR of that loading evaluated alone.

**What changed in `94cc5e7` (the bounds that the ruling ties to decision #17, provisionally option (0)):**
- `V13_MAP_RECORD` lists each map's own flat and warm bound, per MAJOR version:
  - 1.x: set 330 only, at 1.008e-4 flat and 1.0296e-4 warm;
  - 2.x: the eight 764 maps 330 to 335, 339 and 340. These are the known exception plus the seven F-0300 maps of the ruling.
- `_v13_picks` adds every recorded map to the set.
- A bound is the recorded value plus half a unit of its last digit, and never below 1e-4. Every other map keeps 1e-4.
- The new test, `test_v13_map_record_rule`, pins all of this.

**Checks I made:**
- **Picks on the 764 core at `2.0.0-dev.1`:** 310, 330, 350, 333 and 313 by rule, plus 331, 332, 334, 335, 339 and 340 from the record.
  - In my own ranking, the 2.x top hot rodded DR is set 333 (0.99964), and it is picked.
  - The rule alone would add only 333, and the record adds the rest. So the "seven 764 maps" of the ruling are covered.
- **Recorded values.**
  - Sets 330 (flat 1.4665e-4, warm 2.2234e-4) and 333 (flat 1.9026e-4, warm 1.9158e-4) match CALC-006 v4.2.
  - The other six cite CALC-006 v4.3, which I was not given.
  - For all eight maps, the flat |Δφ| that the fast (a) test prints at `94cc5e7` agrees with the recorded flat value to the 4 significant figures it prints. For example, set 340 prints 1.129e-04 against 1.1289e-4 recorded.
  - I could not check the six warm values against a source.
- **Runs on an export of `94cc5e7`:**
  - `toybwr/tests`: 390 passed, 7 skipped;
  - `tests`: 198 passed, 1 skipped. This includes `test_toybwr_suite_passes_in_own_process`, which failed at `9eacede` (V-13 on 764).
- **On tag `1.0.0` code** with the new `test_physics.py` copied in, the V-13 tests pass: 10 passed. There the set and bounds are the 1.x ones.

**Things for the Team Lead to know (no finding):**
- At 1.x, the (b) flat bound of set 330 moves from 1.008e-4 to 1.0085e-4. That is the same half-unit form that (a) and CALC-006 already used. The measured value is 1.0076e-4, so no verdict changes, and the commit says so.
- On 2.x the eight bounds are the measured values, so V-13 on those maps passes by construction. That is what decision #17 option (0) means. It is PROVISIONAL, and it is the customer's call (F-0299).
- Both commits cite "SPEC-TECH-001 v7.8 6.4 V-13 and 6.6.1". v7.8 has not returned yet. When it does, I need to check that 6.6.1 names the same eight maps, the same half-unit rule and the same pick rule, and that 7.4 gives (a)'s two keys a tolerance of 0.

## Reruns I need when inputs return

1. SPEC-TECH-001 v7.8 7.4 and 6.6.1 against (a) and (c).
2. CALC-006 v4.3 against the six recorded warm values in `V13_MAP_RECORD`.
3. F-0302 items 1 to 5 once fixed.
