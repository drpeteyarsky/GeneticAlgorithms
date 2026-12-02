---
id: QA-REVIEW-M4.9
type: review
author_role: qa-reviewer
milestone: M4.9
version: 1
status: in-review
owner: team
inputs: ["D-0025 (T-M4.9-7; the Liaison's notes on the phase 3 ruling)", "REL-BRANCH-001 (v3)", "SPEC-COMP-M4.9-INTEG (v1)", "SPEC-COMP-M4.3-CHECKS (v1.1: 8.2, 8.4)", "SPEC-TECH-001 (v7.11: 11.2 'Basis on 2.0.0')", "CALC-004 (v3: part B, Steps 7 to 10; part A Step 5 for the checks-alone row)", "NOTE-T-M4.9-4 (v1)", "NOTE-T-M4.9-6 (v1)", "TEST-RESULTS-WT-g (v1) and tests/logs-WT-g/", "build/prototypes/integration/ (tests and logs)", "build/prototypes/solver/wth-T-M4.9-6/", "F-0323", "team branch toybwr-hardening at c477d3b, read through git archive exports only"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# QA review QA-REVIEW-M4.9 of the M4.9 integration (T-M4.9-4, T-M4.9-6 and T-M4.9-12 readings, WT-g)

Verdict: **pass with fixes**

## 1. Summary

I reviewed three pieces of work, all done on the 2.0.0 build `c477d3b769c110826707e58f1c3e891a25f1bb75` before the 2.0.0 tag:

1. the integration tests of T-M4.9-4, against SPEC-COMP-M4.9-INTEG;
2. the judged readings of CALC-004 v3 (WT-h and the pre-check), against SPEC-COMP-M4.3-CHECKS 8.2 and 8.4. This was a reading check: I did not rerun the notebook;
3. WT-g, the full suite and its time budget (T-M4.9-5).

| Area | Verdict | Why |
|---|---|---|
| Integration tests (S-1 to S-6, I-1 to I-7) | pass with fixes | Every item met its pass rule on one tested pair. I reran I-1, I-2, I-3, I-6 and I-7 (as `pytest tests`) on a fresh export: 228 passed, 1 skipped. The fixes are text only (section 6). |
| CALC-004 v3 judged readings | pass | All nine WT-h rows pass B_h = 1.10. I recomputed every c and SE from the raw file myself, and they match to four decimals. The designs match 8.2. The checks-alone row of 8.4 is carried over from part A with a sound, stated reason. |
| WT-g | pass with fixes | 397 passed, 8 skipped (model side) and 198 passed, 1 skipped (GA side), in 91.4 s against a 300 s limit. One sentence in the record is wrong (section 6, item Q-2). |

**Condition on the timings (the Team Lead's validity rule).** The WT-h and pre-check readings count for 2.0.0 only if `toybwr/`, `ssga/`, `benchmarks/` and the scripts are byte-identical between `c477d3b` and the tag commit. The Release Manager checks this at the tag. Until that check is recorded, the readings stand for `c477d3b` only. The same condition decides whether I-1 to I-7 need to run again (SPEC-COMP-M4.9-INTEG 7.2 item 1).

**Terms.**
- *Fresh export:* a folder made with `git archive <commit> | tar -x`. It holds only the committed files of that commit.
- *Reading check:* I checked the notebook's recorded outputs against the spec and recomputed key numbers from the raw files with my own code. I did not run the notebook again.
- *Overlay:* copying six CPGA files from the CPGA export over the team export (SPEC-COMP-M4.9-INTEG S-3).

## 2. How I checked

All my work ran in a scratch folder outside the workspace and both repositories. I made no git writes. I ran only these git commands: `archive`, `log`, `diff`, `ls-tree`, `rev-parse`, `tag -l`, `status` and `ls-remote` (all read only).

| Check | What I ran | Result |
|---|---|---|
| Team head | `git -C /home/user/ga-team rev-parse HEAD`; `git tag -l` | `c477d3b769c1…`; tags `1.0.0` and `2.0.0-dev.1` only, so `2.0.0` does not exist yet. Worktree clean |
| Fresh exports | `git archive` of `c477d3b` (team), `8f657667` (CPGA) and `2de313f9` (main before hardening) | made |
| S-4 again | `cmp` of every file under `ssga/`, `tests/` and `benchmarks/` of the CPGA export against the team export | differ: `ssga/bwr_toy.py`, the three `ssga/data/*.json`, `benchmarks/analyze.py`, `benchmarks/run_benchmark.py`, `benchmarks/run_reference_ga.py`. No file is only in the CPGA export. **The six overlay files are byte-identical on both sides.** This matches the build note exactly |
| 7.2 item 2 (CPGA tip) | `git -C /home/user/ga ls-remote origin refs/heads/claude/project-thread-iijlec refs/pull/10/head` at 06:36 UTC | both `8f657667efee7e564e8d437bc19a70f54c65aa90`: unchanged since the run |
| Test file identity | `sha256sum` of `build/prototypes/integration/tests/*` | `d2ee75d7…6ebd28` and `e5757a50…793a9f`, as the build note and WT-g record list |
| I-2 rerun (holds I-1, I-3, I-6, I-7) | the two workspace test files copied into the plain team export (**no overlay**), then `python -m pytest -q -p no:cacheprovider -rs tests` from its root, no `BWR_*` set | **228 passed, 1 skipped**, exit 0, 74.9 s. The skip is `tests/test_bwr_toy_adapter.py:691`, as recorded. The run wrote no stray file into the export |
| WT-h slots | `diff -r` of `wth-T-M4.9-6/slot-{a,b}/v2/{ssga,toybwr}` against my fresh export of `c477d3b`, and of `slot-{a,b}/v0/ssga` against `2de313f9` | identical, so the timings are of the named commits |
| WT-h readings | my own script on `precheck.jsonl` and `wth.jsonl`, using 11.6.1: series median, RSE = 0.93 × (IQR / median) / √n, M = mean of medians, SE = √[(σ_p² + w̄²) / k], σ_p = 0.0372 | equal to Step 8 and Step 9 to four decimals (section 4) |
| Product-path diffs | `git diff --name-only` for `2.0.0-dev.1..c477d3b`, `1.0.0..c477d3b` and `4871a68..c477d3b` | see section 4.3 and section 5 |

## 3. Integration tests against SPEC-COMP-M4.9-INTEG

### 3.1 Item by item

| Item | Spec pass rule | Evidence | My verdict |
|---|---|---|---|
| S-1 to S-6 | set-up rules | Build note, run folder table. I repeated S-4 and S-2 (section 2). S-5: `MODEL_VERSION` 2.0.0, identifier `bwr-toy-2.0.0+data.4b40e548443b`, no `.local`. S-6 versions recorded | met |
| I-1 | all pass | `I-1.log`: 26 passed. My rerun includes it | met |
| I-2 | no failure; every skip named | `I-2.log`: 228 passed, 1 skipped, with the skip named and explained as version-gated. This closes the spec's open point 12.3 | met |
| I-3 | all pass | `I-3.log`: 30 passed | met |
| I-4 (a), (b), (c) | exit 0, no traceback, result files; numbers recorded | logs `I-4a/b/c.log`, `I-4-I-5-summary.log`; best-design table in the note | met |
| I-5 | every recorded value equal in the rerun | 3281 of 3282 equal. The one that differs is `time_s`, the run's wall time | met in substance. The rule as written cannot pass. **F-0325** |
| I-6 | both start methods exit 0; stamps right; `analyze` writes `model_versions.json` and the version line | `I-6-direct.log` (by hand, default method); `I-6-I-7-pytest.log` (both methods, as tests) | met. Settings are pop 10, gens 5, not "the smallest RB accepts". The reason is recorded (F-0323, an old `analyze` fault). I accept the departure |
| I-7 | exit 0; `model_version` in each JSON and row; `model: <id>` at the end of each text and of stdout | `I-7-direct.log`; tests | met |

**The shim test (8.1, 8.2).** Both 8.2 changes are in place: no version literal (`MODEL_VERSION is toybwr.MODEL_VERSION`, released identifier of that version), and the `is not None` assertion comes before the shape. Every EXT-CPGA-001 line in the 8.1 table has its test. It lives under `tests/`, not `toybwr/tests/` (9.8).

**`test_integration_workers.py`.** It tests the spec's I-6 and I-7 pass rules closely. Each run is a fresh process, both start methods are covered, and it checks exit code, no traceback, stamps on BWR rows, no stamp on T rows, the top-level map, `model_versions.json`, the `results.md` line, and the last line of every text file and of stdout. `run_benchmark.py` and `run_reference_ga.py` both use a default-context `Pool`, so the wrapper's `set_start_method` does reach them. I checked this in the `c477d3b` export.

### 3.2 Done-when of SPEC-COMP-M4.9-INTEG section 11

| Item | State |
|---|---|
| 1. S-1 to S-6 and I-1 to I-7 met on one tested pair, recorded with both hashes, versions and skips | **met** |
| 2. The 7.2 checks pass at the tag commit and before the Liaison's notice | **open**. 7.2 item 2 held at 05:38 and again at 06:36 UTC (my check). 7.2 item 1 waits for the tag |
| 3. If the shim test is adopted: the 8.2 version in `tests/`, and the 7.3 run passes | **open**. By the Team Lead's ruling, the two files are committed after the tag. 7.3 then asks for I-1 and I-2 once on that commit |

### 3.3 Edge cases and safety

- The tests write only to pytest's temporary folders. My rerun left no new file in the export.
- The wrapper removes every `BWR_*` variable from the child's environment. It caps subprocesses at 600 s.
- The committed shim test does not need the overlay on the team branch. `ssga/cpga.py` and `ssga/reference_ga.py` are already in `c477d3b`, byte-identical to the CPGA's. So committing both files to `tests/` keeps `pytest tests` passing (my rerun shows it).
- No secrets, no network use, no writes outside temporary folders.

## 4. CALC-004 v3: judged readings against SPEC-COMP-M4.3-CHECKS 8.2 and 8.4

### 4.1 8.2: the judged paired configurations

| 8.2 requirement | What CALC-004 v3 shows | Met |
|---|---|---|
| k = 3 series and n_s ≥ n_rule from the F-0179 rule, recomputed in code before timing; the notebook's own numbers hold if they differ | Step 2 reruns the 8.2 appendix: the nine designs 3 × 54, 3 × 43 and 3 × 7, and the borrowed configurations under both readings, equal to the note's table. Step 7 asserts that `wth_run.JUDGED` equals that plan | yes |
| Stopping rule: at least max(7, n_s) pairs, and R's calls add up to ≥ 10 s | Step 11 sanity check asserts it for every series. I confirmed it from the raw file: pairs 57/58/58, 51/49/50, 10, 8, 7, 64/65/64, 9 and 7; R sums 10.0 s to 19.1 s | yes |
| Gap 0.10; planned 2 × SE 5.1% to 6.6% | Achieved 2 × SE 4.5% to 5.8% | yes, better than planned |
| Pass when c ≤ 1.10; clear fail when c − 2 × SE > 1.10; otherwise unresolved (8.2; SPEC-TECH-001 11.2 "Basis on 2.0.0") | The `judge` function applies exactly this rule with B_h = 1.10 | yes |
| One BLAS thread; fresh worker pair per series; slot and spawn-order cycle; idle machine; pre-check first | Asserted per worker (`blas == 1`); cycle (a, R), (b, C), (a, C) recorded; WINDOW-OPEN present at each stage start; load 0.27 at the pre-check | yes |

**My recomputation of WT-h from `wth.jsonl`** (my own code, the 11.6.1 formulas above):

| Row | c | SE | c ± 2 × SE | Verdict (B_h = 1.10) | Same as CALC-004 Step 9 |
|---|---|---|---|---|---|
| `evaluate_patterns` 240 / 75 | 1.0084 | 0.0234 | [0.9616, 1.0553] | pass | yes |
| `evaluate_patterns` 240 / 100 | 1.0598 | 0.0225 | [1.0147, 1.1048] | pass | yes |
| `evaluate_patterns` 560 / 75 | 1.0372 | 0.0232 | [0.9907, 1.0836] | pass | yes |
| `evaluate_patterns` 560 / 100 | 1.0270 | 0.0256 | [0.9759, 1.0781] | pass | yes |
| `evaluate_patterns` 764 / 75 | 1.0692 | 0.0292 | [1.0108, 1.1277] | pass | yes |
| `evaluate_patterns` 764 / 100 | 1.0620 | 0.0254 | [1.0111, 1.1129] | pass | yes |
| `evaluate_population` 240 / 75 | 1.0423 | 0.0227 | [0.9969, 1.0876] | pass | yes |
| `evaluate_population` 560 / 75 | 1.0625 | 0.0234 | [1.0158, 1.1093] | pass | yes |
| `evaluate_population` 764 / 75 | 1.0209 | 0.0292 | [0.9626, 1.0793] | pass | yes |

Pre-check: t_ref / t_test = 0.9448 from the 25 + 25 pooled calls, equal to Step 8; it passes the 0.80 bar.

Four upper ends lie above 1.10 (764 / 75, 764 / 100, `evaluate_population` 560 / 75, 240 / 100). Under 8.2 and 11.2, the verdict judges c itself, and every c is at most 1.069. So all nine rows pass, and none is unresolved. Conclusion 2 says this plainly.

**The hot-worth wording (SPEC-TECH-001 11.2).** Every work change above 2% gets the wording the spec asks for. The Purpose section and Conclusion 3 say that B_h covers the hot-worth work change as well as the hardening, and that c / (1 + w) is information only. The counts are copied from CALC-009 v1.2, and the notebook says so. Step 7 asserts that between `2.0.0-dev.1` and `c477d3b` only `toybwr/version.py` differs among the product files, so the counts apply to the build timed. I confirmed that diff myself.

### 4.2 8.4: the checks-alone row (judged, ≤ 2%)

Part B does not re-time this row. Instead, part A's WT-d result on 1.0.0 is carried to 2.0.0 (Assumptions of part B; Conclusion 7). I checked both the part A reading and the reason.

**Part A against 8.4 (Step 5).** Six configurations (each core at P = 75 and 100), k = 3 series each, at least 7 pairs, and evaluation calls adding up to ≥ 10 s (asserted). F is the mean of the series medians. SE = √[((σ_p F)² + w̄²) / k]: I recomputed 240 / 75 by hand and got 0.0013%, as printed. F runs from 0.0088% to 0.0557% against 2%. Every row passes by more than 30 times. The decode and diagnostics shares are reported, not judged, as 8.4 asks. The 560 / 75 rule-3 flag is reported to the Team Lead and is not dropped. The part A reading **meets 8.4**.

**The carry-over to 2.0.0.** The notebook's reason: `toybwr/checks.py` is the same at 1.0.0 and `c477d3b`, and the row is a share of one version's own time. I checked this further. Between `1.0.0` and `c477d3b`, the product paths that differ are `toybwr/version.py`, the six data files (the hot-worth values) and `toybwr/model.py`. All 15 changed lines of `model.py` are docstrings and comments. So the check code and its call path are unchanged. The data change makes an evaluation do more work (w from +0.4% to +7.8% at these rows), which can only lower the checks' share. With a margin of more than 30 times, I accept the carry-over. SPEC-TECH-001 11.2 says only that the checks-alone row is "unchanged" on 2.0.0. It does not say whether WT-h must re-time it. I flag that gap to the Team Lead as information (section 6, Q-5); it changes no verdict.

### 4.3 Notebook audit (House standard 4; reading only)

- All sections are present: frontmatter table, Purpose, Inputs (with sources and units), Assumptions (part B has its own), Method, Steps, Results, Conclusions and How to reproduce.
- Execution counts run 1 to 12 in order, so the saved outputs come from one clean top-to-bottom run.
- Every code cell has a docstring, and the asserts guard the data (slot digests, BLAS threads, released identifier, designs).
- The terms (c, B_h, w, c / (1 + w), unresolved) are defined in cell 0.
- Conclusion 8 states the validity condition in the Team Lead's words.

I did not rerun the notebook (not assigned).

## 5. WT-g

| Check | Result | Verdict |
|---|---|---|
| Full suite, model side, one core | 397 passed, 8 skipped, 33.5 s (`01-model-suite.log`) | pass |
| Full suite, GA side, separate process | 198 passed, 1 skipped, 57.9 s (`02-ga-suite.log`) | pass |
| Locks, each in its own process; each reader selects `_2.0.0` | 18 passed, 2 skipped; 19 passed; both print `bwr_toy_regression_baseline_2.0.0` | pass |
| Combined lock run refused | exit 2 at collection, blocker message (`08-…`) | pass, by design (9.8) |
| `ssga` absent from disk | `find_spec` None; 396 passed, 9 skipped | pass |
| Import isolation | 8 passed | pass |
| Time budget | 91.4 s against 300 s | pass |
| Skips | every skip is named with its line and reason, and each is gated on the version or GA glue. The one new skip since `2.0.0-dev.1` is explained | pass |
| Timing | WT-g ran 06:28:37 to 06:31:47 UTC, after the WT-h window closed at 06:23:27 | no clash |

The count story is consistent: the 198 committed GA-side tests plus the 30 new ones give the 228 of I-2.

## 6. Problems found

F-0325 is the one finding ID I was given. The items Q-1 to Q-5 below are real but small. I record them here with their locations. If the Team Lead wants them tracked as findings, they need IDs (see the hand-back).

| ID | Type, severity | Location | Problem | Suggested fix |
|---|---|---|---|---|
| **F-0325** | spec-gap-technical, minor, owner team, to the Architect | `01-spec/components/integration.md` 5, I-5; section 6 | The I-5 rule asks for "every value equal", but the recorded file holds `time_s`, a wall time no rerun can match. The record passes I-5 "wall time aside". | State that wall-time keys are left out and listed. Text only; no re-run needed |
| Q-1 | readability, minor (Engineer) | `build/notes/T-M4.9-4.md`, Summary: "T-M4.9-4 was done at 06:03 UTC, before the timing window" | The final `I-6-I-7-pytest.log` (06:24) and `I-2.log` (06:26), and the last edit of `test_integration_workers.py` (06:24), all come after 06:03. They fall after the window closed (06:23:27), so the timings are not affected. But the sentence is not accurate, and the note does not say when the post-comment-fix reruns ran. | Say the work ran before 06:03 and the two final reruns ran at about 06:24 to 06:26, after the window closed |
| Q-2 | docs accuracy, minor (Test Engineer) | `tests/results-WT-g.md`, "Information only": "Without the overlay, the shim test cannot import the CPGA module" | Not so. `c477d3b` already holds `ssga/cpga.py` and the other five overlay files, byte-identical to the CPGA's. My rerun without the overlay passed (228 passed, 1 skipped). The sentence could make readers think the committed shim test would fail on the team branch. | Strike the sentence, or say the overlay is a no-op at `c477d3b` |
| Q-3 | polish (Engineer) | `build/prototypes/integration/tests/test_integration_workers.py`, module docstring, "The tests take about a minute" | The logs show 16 to 17 s, and 28 s on one core with the shim test. | Correct the time before the file is committed |
| Q-4 | test coverage, polish (Engineer) | `test_integration_workers.py::test_i7_reference_ga_two_workers` | The I-6 test asserts that the wrapper printed "start method spawn"; the I-7 test does not, so the spawn case is not confirmed in its own output. The wrapper does set it, so this is defence in depth. | Add the same assertion to I-7 |
| Q-5 | spec gap, information (Team Lead) | SPEC-TECH-001 v7.11, 11.2 "Basis on 2.0.0": "The checks-alone row … is unchanged" | It does not say whether WT-h re-times the checks-alone row. CALC-004 v3 does not re-time it, and gives a sound reason (section 4.2). | A ruling or a one-line spec note; no re-run needed in my view |

**Not a new problem:** F-0323 (`analyze` fails on all-infinite BWR medians) is real and old (at B0), and I-6's settings work around it. It is correctly kept out of 2.0.0 by the validity rule.

**Stale text, information only.** SPEC-COMP-M4.9-INTEG v1 7.2 still says the tag place is open (F-0315). SPEC-TECH-001 v7.11 records the ruling (option (A)). The 7.2 checks stay as written; only the wording is out of date.

## 7. Conditions before 2.0.0 is accepted on these results

1. **Byte-identity at the tag (Team Lead's validity rule; Release Manager).** `toybwr/`, `ssga/`, `benchmarks/` and the scripts must be byte-identical between `c477d3b` and the tag commit. Otherwise the WT-h and pre-check readings do not count for 2.0.0, and the Team Lead decides what reruns. "The scripts" is not defined in the ruling. SPEC-TECH-001 v7.11 asks the tag record to name the paths it checked. Note: the commits from `4871a68` to `c477d3b` changed `docs/bwr-toy/manual/make_figures.py` and `make_variants.py`. So if the tag were placed before `c477d3b` and "the scripts" covered those files, the rule would fail. With the tag on `c477d3b` or later, as ruled, this does not arise.
2. **SPEC-COMP-M4.9-INTEG 7.2 item 1**, at the tag: no product-path change from `c477d3b` (ignoring `toybwr/tests/`), or I-1 to I-4, I-6 and I-7 run again.
3. **7.2 item 2, just before the Liaison's notice to the CPGA thread:** both CPGA refs still at `8f657667…`. They were at 06:36 UTC today.
4. **7.3, after the tag:** when the two test files are committed to `tests/`, I-1 and I-2 run once on that commit. Q-3 and Q-4 should be fixed before that commit.

## 8. Proposed glossary entries

- **Reading check:** a review of a notebook's recorded outputs against the spec, with key numbers recomputed from the raw files, without rerunning the notebook.
- **Validity rule (2.0.0 timings):** the Team Lead's rule that readings taken on `c477d3b` count for 2.0.0 only if the product paths and the scripts are byte-identical at the tag commit.
