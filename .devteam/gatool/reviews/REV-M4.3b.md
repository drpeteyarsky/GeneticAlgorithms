---
id: REV-M4.3b
type: review
author_role: qa-reviewer
milestone: M4.3b
version: 1
status: draft
owner: team
inputs: [SPEC-TECH-001 v7 (Section 4 row M4.3b; Sections 3.3, 3.6, 3.7, 3.8, 6; Section 9 tests 2, 10, 13, 14, 15, 20; Section 10 items 17, 19, 20), PLAN-MS-001 v8, BN-M4.3b, BN-M4.2b, BN-M4.3a, REV-M4.2a, REV-M4.2b, REV-M4.3a, F-0025, F-0063, F-0081, F-0109, F-0110, commit 3bee2b0 (detached worktree), results/]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer]
---
# QA review REV-M4.3b of M4.3b (commit 3bee2b0)
Verdict: **pass**

## Summary (first person)
I reviewed M4.3b at 3bee2b0 in a detached worktree (`/home/user/gatool-proto/qa-m4.3b`, removed afterwards). Technical v7 was back, so I reviewed against v7. Its M4.3b row and Sections 3.3, 3.6 to 3.8 and 6 are the same as v6's for this milestone.

What I ran, each once, with the three BLAS thread variables set to 1 before numpy loaded:

| Run | Result |
|---|---|
| Full suite, `test_workers_same_result` deselected | **547 passed, 11 skipped, 1 deselected** (527 s). This matches the build note. |
| `GATOOL_SLOW=1 tests/gatool/test_presets.py` (2 workers, toybwr 2.2.0) | **4 passed, 2 skipped**. The two `specpga` cases skip with the decision #16 reason. |
| `test_wiring.py::test_workers_same_result` (4 workers) | **passed**. The Liaison said that nothing else was computing. |
| `GATOOL_SLOW=1 tests/gatool/test_presets.py` on a copy of the tree with `toybwr/` from b1a28ca (toybwr 2.1.0) | **6 passed**, including `test_best_design_presets[specpga]` and `test_specpga_preset`. |
| `tests/gatool/test_extrapolation.py` on that 2.1.0 copy | 3 passed, 6 skipped, 1 failed. The failure is expected, as explained below. |
| Two mutation checks in a scratch copy | Both caught: one on the `f_floor` wiring and one on the fallback. Details are under Test coverage. |

One overlap to report: I ran `test_extrapolation.py` and `test_start_method.py` (19 s, up to 2 workers) while the 2-worker preset run was going. As the dispatch asked, I did not judge timings.

Everything the M4.3b row lists is built and tested:
- `efpd_extrapolated` comes from `L_extrapolated`, with the one-line k-eff fallback;
- `window_efpd` is in every run file;
- the summary and compare count the flags;
- `_NUMPY_FIRST` and the fork-or-spawn rule are in place;
- tests 13, 14, 15 and 20 exist and pass.

On the real toybwr 2.1.0, the fallback flags the 560 reference pattern: last k-eff 1.0574 ≥ `k_target` 1.0, with `L_efpd` 880.43 EFPD past the 684.78 window. I confirm F-0025, F-0109 and F-0110 and close them. I raise no finding, so the verdict is **pass**.

## Spec compliance
- **Section 3.3: the flag.**
  - `fom.EXTRAPOLATED_KEY = "L_extrapolated"`.
  - `fom.extrapolated(m, r)` is exactly the spec's one line, `r.get(EXTRAPOLATED_KEY, r["keff"][:, -1] >= m.k_target)`, as a bool array.
  - `make_fitness` returns it as `efpd_extrapolated` (1.0 or 0.0). The callable takes the model with each result, so `m` is the model that evaluated the cycle.
  - I read both evaluators. `ssga/cpga.py:645` and `ssga/reference_ga.py:400` call the fitness once, on the result `r` of the last cycle evaluated, and copy every extra (P,) key into the design's result as a float. So the flag is the one from the last scored cycle on the problem's model, as Section 6 item 1 requires.
  - `runner._design` writes `bool(...)` for both the reported and the fittest design. The flag is never null in a run file that this code writes.
- **Section 6.**
  - Item 1: `window_efpd = fom.window(model)` is recorded in `meta`, so it is in every run file. The text report prints it. On a 6-step synthetic file I saw "depletion window ends at 586.96 EFPD".
  - Item 2: the summary carries `n_efpd_extrapolated` and a per-seed "extrapolated" column. Compare prints "k of n" per configuration and adds `[x]` on each flagged seed.
  - `L_extrap_efpd` is not recorded (alternative 17).
  - Item 3, no cap: no key containing "cap" is in the run file or the summary, and test 14 checks this.
  - Item 4: the fitness uses `L_efpd` unchanged. I found no new limit.
- **Sections 3.6 and 3.8: start method.**
  - `gatool/__init__.py` reads `_NUMPY_FIRST = "numpy" in sys.modules` before it imports `os` and sets the variables. Only the docstring and `import sys` come first.
  - `runner.run`, with more than one worker, reads `_NUMPY_FIRST` at run time and uses `get_context("spawn" if _NUMPY_FIRST else "fork")`.
  - With one worker, the seeds still run in the calling process.
  - The `__main__` guard rule is written in the package docstring and in `run`'s docstring. The user guide part belongs to M4.6.
- **Section 3.7: compare.** The count and the marks are added. A configuration with any seed that carries no flag shows "n/a: k of n seeds carry no flag". That covers stored module runs and run files older than M4.3b. The Architect's ruling on that display is pending in F-0123, which is open and not mine. Until then, the summary text counts a `None` row as not extrapolated in its "k of n" line and shows "n/a" in the row. This is the case F-0123 describes, so I do not raise it again.
- **F-0081, option 2.** Built as triaged. On toybwr 2.1.0 (`toybwr/` of b1a28ca):
  - `test_fallback_stub_rows` and `test_fallback_run_matches` pass;
  - the 2.2.0 cases skip with their reason;
  - the 560 reference pattern is flagged by the fallback (numbers in the Summary).
- **On toybwr 2.1.0, `test_window_in_run_file_and_no_cap` fails with E12.** It runs `cp` with the default loading gene, which needs the loadings of a 2.2.0 data file. This is not a finding. Technical Section 9 says that every milestone from M4.2b on tests on toybwr 2.2.0, and test 14's data column names 2.2.0. The module docstring promises a run on any version only for the stub case.

## Quality and security
- **Edge cases.**
  - A result with the flag but no `keff` would raise `KeyError`, because the default of `r.get` is evaluated first. No toybwr version gives such a result (fact 4), so this has no concrete case.
  - A design evaluated alone (`comp.report`) gets its flag from that same evaluation, so the flag always agrees with the `L_efpd` it is written next to.
- **Spawn path.**
  - `_one` and the job tuples are module-level and picklable.
  - Spawned workers inherit `os.environ`, where gatool has set the three variables. Test 20 checks this with a probe in each worker.
  - Under pytest, the test modules import numpy before gatool. So the multi-worker tests in the suite now run on the spawn path, including test 6 and `test_workers_same_result`, which passed with 4 workers. The fork path is covered by test 13 (forced) and test 20.
- **Security.** No secrets. No new input crosses a trust boundary. No side effects beyond the run folder.

## House standards (docstrings, voice, terms)
- **Docstrings.** `fom.extrapolated` has a docstring with arguments, return value and errors. The docstrings of `runner.run`, `write_summary`, `_row`, the compare module and `compare` were updated, and so were the docstrings of every new test.
- **Comments.** Comments explain *why*: the float carry through the evaluators, reading `_NUMPY_FIRST` at run time for test 13, and the fork-or-spawn choice. The one new `shortcut:` marker, at the ssga history 1e-9 check, names its limit and its upgrade trigger (F-0122). So it is a recorded decision, not a finding.
- **Voice.** The build note is in the first person and in plain language.
- **Terms.** "Depletion window" and "extrapolated" are used as Section 6 defines them.

## Notebook audit (reproduced: not assigned)
None. M4.3b adds no calculation.

## Test coverage
- **Test 13.** `test_worker_error` sets `gatool._NUMPY_FIRST = False`. It passes in the suite.
- **Test 14.**
  - The flag equals `L_extrapolated` for the reported and fittest designs (560 core and a 6-step synthetic file, `ref` and `cp`).
  - The 560 reference pattern is flagged.
  - Over 40 random genomes, flag = `L_extrapolated` = the k-eff condition, and `L_extrap_efpd` = `L_efpd − window_efpd` within 1e-6 where flagged and exactly 0 elsewhere.
  - The stub rows at, above and below `k_target` give true, true, false.
  - A whole stub run gives the same run files as the real flag.
  - The window is checked for 7, 11 and 6 steps.
  - No cap key exists.
  - The "11 steps" case runs: `ToyBWR` has `fresh_types`, so its `hasattr` guard holds.
- **One gap in test 14.** `window(m)` is checked only by varying `n_steps`; `dE` is never varied. Section 9 says "follows `n_steps` and `dE`", but its parenthesis lists only step cases, and `window` dates from M4.2a. I note it and raise nothing.
- **Mutation check on the fallback.** I replaced the one line with `keff[:, -1] > m.k_target`, which ignores toybwr's flag and uses a strict comparison. `test_fallback_stub_rows` fails.
- **Test 15.** Covered: 0 of 2, 1 of 2, and n/a for a stored folder; `[x]` only on the flagged seed.
- **Test 20.**
  - Numpy first: `_NUMPY_FIRST` is true, the workers are spawned (probe: no parent mark, another pid) and see the three variables set to "1".
  - Gatool first: forked workers.
  - One worker: the seeds run in the parent process.
  - The three runs' files are equal apart from `time_s`, `workers` and `out`.
- **F-0110: test 2, `f_floor`.**
  - `test_f_floor_reaches_roulette_weights` spies on `loop.roulette_pick`. With `f_floor = 1000`, every weight array is all 1000. With the default floor, the weights are not uniform.
  - Mutation: I made `loop.run_seed` read `DEFAULTS["fom"]["f_floor"]`, the finding's concrete case. The test fails.
  - `f_floor` is named in `test_parameter_reaches_component`'s docstring.
- **F-0109: test 10.**
  - `test_best_design_presets` now includes `specpga`, skipped on anything but 2.1.0 (decision #16). It compares `best_F` and `mean_F` per generation exactly, with a length check, for `reference`, `afga`, `cpga` and `specpga`.
  - `test_ssga_preset` compares 10 history fields exactly and the selection F to 1e-9 (F-0122).
  - On 2.1.0 the `specpga` case passed. This covers its run file, genome, hall of fame and history.
  - What is still not compared: the other history columns that the stored files and gatool share, such as `pbpr`, `sdm`, `L_efpd`, `cost` and `n_fresh` of the best design, and `best_F_ref` for `afga`. The triage scoped the fix to the finding's smallest fix (`best_F` and `mean_F`). These columns come from the same arg-max design that `best_F` checks, so I accept the scope.

## Load and lean (the load I assumed; lean findings)
**Load I assumed:** one person running a script or the CLI on one machine with up to 4 workers, as in the brief's single-user tool and M4.5's driver. Nothing that this change adds grows with the run beyond one bool per design and one count per summary. No new races: the summary and the run files keep their atomic writes.

**Lean:**
- the flag is toybwr's own key plus one line (rung 4, then rung 5);
- the window reuses `fom.window` (rung 2);
- the start method uses the standard library's contexts (rung 3);
- `L_extrap_efpd` is not built (rung 1).

I found no dead code, unused option or duplicate helper. `compare` and `write_summary` each format the flag once, in their own table, which is not a near-copy.

## Findings raised
None. I used none of F-0131 to F-0133.

Confirmations as finder:
- **F-0025: closed.** The flags and counts of topic (h) are built as technical Sections 3.3 and 6 state: per-design `efpd_extrapolated` (never null), `window_efpd` in every run file, `n_efpd_extrapolated` and a per-seed column in the summary, the count and `[x]` marks in compare, and no cap.
- **F-0109: closed.** Test 10 compares `specpga`'s run file (on toybwr 2.1.0, where its two cases passed) and every preset's `best_F`/`mean_F` history per generation. `ssga`'s selection F is compared to 1e-9 under F-0122.
- **F-0110: closed.** The `fom.f_floor` wiring test exists, passes, and fails on the finding's concrete case.

Already open elsewhere and not raised again: F-0122 (ssga history to 1e-9) and F-0123 (the display for runs without a flag).
