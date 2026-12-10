---
id: REV-M4.3a
type: review
author_role: qa-reviewer
milestone: M4.3a
version: 1
status: draft
owner: team
inputs: [SPEC-TECH-001 v6 (Section 4 row M4.3a; Sections 3.5, 3.6, 3.7, 7, 8 item 4, 9 tests 1, 2, 7, 11, 12, 15), spec.md, BN-M4.3a, F-0014, F-0015, F-0023, F-0048, PLAN-MS-001 v7 (decisions #9, #10 as quoted), commit 0b4b57b (detached worktree), commit 436fc20, results/]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer]
---
# QA review REV-M4.3a of M4.3a (commit 0b4b57b)
Verdict: **pass**

## Summary (first person)
I reviewed M4.3a at 0b4b57b in a detached worktree (`/home/user/gatool-proto/qa-d0006/wt-0b4`, removed afterwards). I checked it against the technical spec's M4.3a row; Sections 3.5 to 3.7, 7 and 8 item 4; tests 1, 2, 7, 11, 12 and 15 (without the extrapolation counts, which are M4.3b's); and decisions #9 and #10. My input is technical v6. The dispatch names v5, and v6's M4.3a row says "nothing in version 6 changes it".

I ran the full suite once at 0b4b57b: **482 passed, 9 skipped, 1 deselected** (271 s). I deselected `test_workers_same_result` because it starts 4 workers, over my 2-process budget. Without it the count matches the build note's 483. I then ran `GATOOL_SLOW=1 python3 -m pytest -q tests/gatool/test_presets.py` once: **5 passed**. As the dispatch asked, I did not judge timings.

Everything the row lists is built and tested:
- resume over the five seed states;
- per-type counts in run files, summaries and compare;
- the stored-run reader with its sum check;
- generation columns that follow the runs;
- the figure;
- the Delta 10 feasibility count;
- the summary's two times (decision #10);
- each run file's own commit, with resume allowed across a code change (decision #9).

I raise one polish finding, **F-0110**: `fom.f_floor` has no wiring test. No major is open, so the verdict is pass.

## Spec compliance
- **Section 7.1, seed states.**
  - Each seed of the command gets `settings.seed_state`.
  - **Complete:** skipped with one printed line, its row read back from its run file, and its leftover `.tmp` and `.error.txt` removed.
  - **Partial (a) and (b):** the seed's files are removed (its JSON too in case (b)) and the seed runs from scratch.
  - **Absent:** runs.
  - **Foreign and unreadable:** refused by E9 in `validate` before any file is touched (M4.1, unchanged).

  A complete seed that the command does not ask for stays and is counted in the summary, because `write_summary` covers every complete seed in the folder.
- **Section 7.2.** The atomic writes from M4.1 are unchanged.
- **Section 7.3 item 5, decision #9.** No warning and no refusal on a resume after a commit change; each run file keeps its own `git_commit` (tested with a stubbed commit). Complete seeds are never rewritten, so their commit stays.
- **Decision #10 (Section 3.6).** `wall_time_last_command_s` is the wall time of this command, from before validation to the end. `compute_time_s` is the sum of `time_s` over every seed the summary covers. `summary.txt` labels both ("wall time of the last command", "total compute time ... (sum of the seeds' run times)"). `wall_time_s` is gone, and nothing else in `gatool/`, `tests/` or `benchmarks/` reads it.
- **Section 3.6, per-type statistics.** `n_fresh_<type>` mean, std, min and max for each fresh type of the problem, in the JSON and in the text.
- **Section 3.5.** The history's `n_feasible` counts `f_pbpr == 0 and f_sdm == 0`, with the `f_k` term gone (Delta 10). I checked what this changes: `cpga` seed 0 at 0b4b57b differs from the same run at 436fc20 only in `history[].n_feasible` (33 of 76 generations), the output folder, the commit and the time. Its `best_F` and `mean_F` history still equal the stored run's. So M4.3a changes no number other than the count Delta 10 redefines. (Note for M4.4: a run-file comparison against the stored runs must now leave out `n_feasible`, as F-0109's fix says.)
- **Section 3.7, compare.**
  - Per-type columns are the union of types in order of first appearance (`dict.fromkeys`), with 0 where a configuration lacks a type.
  - The Delta 8.1 reader uses `n_fresh_by_type`, else every capitalised `n_<Name>` key. If the counts do not sum to `n_fresh`, it raises a `CompareError` that names the file and seed (exit code 2).
  - `generation_columns` gives every 10th generation, the last one, and each debut −1, 0 and +1; at 76 history entries with a debut at 25 this is the stored columns plus 70.
  - Debuts come from the history entries flagged `debut`.
  - The figure is written when matplotlib imports (3.11.2 here).
  - The `GENS` constant is gone from `gatool/`; `benchmarks/specpga_compare.py` keeps its own, which the build note states is out of scope.
- **Section 8 item 4 (W1 and `verified`, test 1's M4.3a part).** A preset on an identifier in `VERIFIED_240_IDS` gives no W1 and is verified. On 2.1.0's identifier or on the 560 core it gives W1 and is not verified. The F-0048 case (W3 alone: no W1, `verified` false) is tested, and so is `cp+ss` giving W1 on a verified identifier. The per-combination mapping and the gene condition are M4.4's and M4.2b's.

## Quality and security
- I read the callers and callees of the changed functions: `run` (CLI and `gatool.run`), `write_summary` (`run`, tests), `_row`, `settings.seed_state`, `compare.load` and `_load_folder` (CLI, tests), and `loop.run_seed`'s history.
- Files are removed only after E9 has refused foreign and unreadable seeds, and only the seed's own names are removed (`glob.escape` on the folder, F-0046). No secrets, and no writes outside the output folder.
- Rows of skipped seeds are read back from their own run files. A failed seed still has its error row and exit code 1.
- The existing `shortcut:` marker "no lock against two runs writing into one folder at once" names its limit and trigger. The expected load (one command per folder; the M4.5 driver gives each configuration its own folder, Section 7.3 item 3) does not cross it.
- The compare sum check is the guard Section 3.7 names against a capitalised `n_` key that is not a fuel type; tested with `n_X`.

## House standards (docstrings, voice, terms)
- `run`, `write_summary`, `compare`, `generation_columns`, `by_type_counts`, `_debuts`, `_load_folder` and `load` have docstrings with Args, Returns and Raises where they apply. The runner's module docstring explains resume and the two times.
- Comments explain why: Delta 10's criterion in `loop.py`, the glob escape, the leftover removal.
- Two `shortcut:` markers are removed with the code they covered (`GENS`, and the no-matplotlib note).
- BN-M4.3a is in the first person and plain. It says the README §4 register and the user documentation are not updated; plan v7 routes those to F-0100 (M4.6).

## Notebook audit (reproduced: not assigned)
M4.3a has no calculation notebook, and none is needed. The generation columns are checked by tests against the stored table.

## Test coverage
- **Test 1:** every error and warning code in `gatool/` (E0 to E17, W1 to W5) has at least one test, as I checked by search. The 12 new error cases (E6, E7, E10, E11) and the W1 and `verified` cases above pass.
- **Test 2:** 30 parameters each change a short run's signature, and `cp.sig_fresh` and `cp.sig_dmax` scale the Gaussian step exactly. Every parameter of `DEFAULTS` is covered except `fom.f_floor` (**F-0110**, polish). I checked that a short-run signature would not catch it: `fom.f_floor = 1000` gives the same `ref` history as the default, so the test has to look at the roulette weights.
- **Test 7:** reported = fittest = hall-of-fame best without `ss` (4 variants). With `ss`, the reported design is the last generation's appeal pick and the fittest is the hall-of-fame best (3 variants).
- **Test 11:** a stop during seed 2's write, then a resume:
  - the complete seeds are skipped once each and their bytes unchanged;
  - every file equals the unbroken run's apart from the run-time fields and `run.out`;
  - a real SIGKILL of the CLI, then the same command, gives the same result;
  - the leftovers of a complete seed are removed;
  - the two summary times are checked after a command that adds one seed;
  - the resume after a code change is covered.

  The five states and E9 are in `test_hardening.py` (M4.1).
- **Test 12:** `n_elite = 3` (including the rank order of the kept three), `debut_parent = both`, `debut_mode = random` and `cp.mutation = gaussian` all run with every design valid.
- **Test 15 (without extrapolation):**
  - the stored A and B reader on `results/cpga`;
  - the stored generation columns plus 70;
  - union columns in order of first appearance;
  - three bad-sum cases and mixed identifiers, each giving exit code 2;
  - columns that follow a 12-generation run with a debut at 5;
  - table and PNG written.
- The Delta 10 count is checked against the evaluated population with an independent criterion (`sdm >= SDM_min`), for `ref` and `cp`.
- `test_killed_process_resumes` kills the CLI once seed 0's JSON exists and asserts that the summary is not yet written. On a much faster machine the run could finish first and the test would fail, not pass wrongly. It passed here.

## Load and lean (the load I assumed; lean findings)
I assumed one person running a script or the M4.5 batches: at most 4 worker processes, one command per output folder, a local file system (plan v7, Section 7.3).
- Resume reads each complete seed's run file once.
- `write_summary` reads every run file in the folder once. That is linear in seeds (at most 20 per folder).
- Compare's column union is linear.

Lean: the reader and the union are one comprehension each, `generation_columns` replaces a constant, and resume reuses `seed_state`, `_row` and the atomic writes. I found nothing dead, duplicated or new as a dependency. No lean findings.

## Findings raised
- **F-0110** (defect, polish, Engineer): `fom.f_floor` has no wiring test (test 2). A break that ignores it passes the suite. Fix: record the roulette weights in a short `ref` run with `fom.f_floor = 1000` and check that they equal `max(F, 1000)`.
