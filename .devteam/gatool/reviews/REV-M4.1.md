---
id: REV-M4.1
type: review
author_role: qa-reviewer
milestone: M4.1
version: 2
status: draft
owner: team
inputs: [PLAN-MS-001 v4, SPEC-TECH-001 v2 (Sections 3, 5, 7.1, 7.2, 9), SPEC-BEH-001 v2, BN-M4.1, bundle README §4, docs/gatool/spec.md, F-0004, F-0013, F-0023, F-0027, F-0028, F-0039, F-0042, commit 09a58ef, results/cpga/run_seed0.json]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer]
---
# QA review REV-M4.1 of M4.1 (commit 09a58ef)
Verdict: **pass** (2026-12-09, D-0004, after M4.1c; version 1 at `09a58ef`: pass with fixes)

## Confirmation, 2026-12-09 (dispatch D-0004): M4.1c at `3cfbf1c`
I checked commit `3cfbf1c` (M4.1c) in a detached worktree, `/home/user/gatool-proto/qa-m4.1c`, removed afterwards; I never used the repo working tree. The commit changes only `gatool/compare.py`, `gatool/runner.py`, `gatool/settings.py` and `tests/gatool/test_hardening.py` against `bfc048f`. Every `glob.glob` call in `gatool/` now escapes its path. My `glob_case.py` gives E9 for both `plain` and `runs[1]`, and the foreign files stay unchanged. Short runs into `res [old]` and `a*b?c` write the summary, and `compare` reads both seeds. With `toybwr/__init__.py` changed, `git_commit()` returns the commit plus `-dirty`; a change under `docs/` alone does not set it. The `_seed` and `_json` docstrings now meet house standard 3. Full suite, including `test_workers_same_result` with 4 workers: **368 passed, 4 skipped** in 133 s (Python 3.13). I ran `test_workers_same_result` and `test_hardening.py` alone too: 22 passed. `toybwr/tests`: 499 passed, 9 skipped. `cpga` seed 0 (89 s) equals `results/cpga/run_seed0.json` in all 21 shared `best` fields: F_ref equals the stored F, `F_at_selection` equals `ga_best_F`, `n_eval`, the map, the genome, 76 generations of history and the hall-of-fame F values are equal. The model is now `bwr-toy-2.1.0+data.2516412fdf24` (M4.1b), so `verified` is false and W1 is printed once, as expected before the freeze; `git_commit` has no `-dirty`. The new tests would have caught both defects: the bracket folder is in all three E9 cases and in the summary and compare test, and the toybwr flag is checked in a temporary repository. **F-0046, F-0047, F-0049 and F-0052 are closed.** I raise no new finding on M4.1. One cosmetic note, not a finding and older than M4.1c: `compare`'s per-seed lines cut the folder label to 8 characters (`res [old`). **Verdict on M4.1 as a whole: pass.** Every M4.1 criterion I listed below is met, and no M4.1 finding is open.

## Summary (first person)
I reviewed commit `09a58ef` in a detached worktree of my own (`_runs/D-0003-qa-m4.1/wt`, removed afterwards), never in the repo working tree. I checked it against the M4.1 row of the milestone plan (version 4) and technical Sections 3, 5, 7.1, 7.2 and 9. I read every changed function, the callers of `seed_state`, `_write_atomic`, `_one` and `write_summary`, and the 19 new tests.

The work is sound. I reran the full suite (359 passed, 4 skipped, 1 deselected; see Test coverage). I also reran `cpga` seed 0, and it equals the stored run in every compared number. The five seed states, E9, the partial-seed rerun, atomic writes, worker errors with exit code 1, warnings printed once, strict JSON, the one PBPR limit and the two checkers all behave as specified. I also checked each of these by hand, beyond the Engineer's tests.

I raise two findings:
- **F-0046 (major):** E9 does not escape the folder path in its glob. In a folder whose path holds `[`, it misses another configuration's run files, and the run overwrites them. I reproduced this. The fix is one `glob.escape` per call.
- **F-0047 (minor):** the git dirty flag leaves out `toybwr/`, which technical Sections 3.6 and 4 require.

I confirm F-0027 and F-0028 on the code and added a line to each. With F-0046 fixed, I see no other obstacle to accepting M4.1.

## Spec compliance

| M4.1 criterion (plan v4; technical Section 4) | How I checked | Result |
|---|---|---|
| Every Section 5 row marked "replace" for M4.1 is done and tested | Rows 1b, 1f, 3b, 3c, 3e, 3f and 11 against the diff and the tests (table below) | pass |
| Every "keep" row has its reason in the build note and a `shortcut:` comment | Rows 1a, 1c, 1d, 2a, 3d, 4, 6c, 6d and 6f: I found a marker at each line the build note names, and each states its limit and when to upgrade. Rows 2c and 6g are not ported code, so no marker is possible; the build note says so. | pass |
| Warnings printed once on the CLI and the Python path (F-0027) | Code; both tests; my own CLI run (W1, W3 and W4 once each, all three stored) | pass, F-0027 confirmed |
| Worker errors captured, exit code 1 | `_one` catches every `Exception` and writes `run_seed<k>.error.txt` atomically; the other seeds go on in the pool or in serial; failed seeds go to stderr; `cmd_run` returns 1; the rerun cleans the partial seed and removes the error file (`test_worker_error`, 2 workers) | pass |
| Atomic writes (technical 7.2) | `_write_atomic`: `<name>.tmp`, fsync, `os.replace`; text file before JSON for seeds and summary; temporary file removed on failure (two tests) | pass |
| E9 refuses a foreign or unreadable `run_seed*.json` (other hash or model identifier), hash taken after `spe.frozen_design` is final (F-0004, F-0013, F-0023) | E9 is now the last step of `validate`, after `frozen_design` and the run name are set, and its hash equals the one `run` stores (`meta`). It reads every `run_seed*.json` and refuses foreign and unreadable files, naming them. My CLI check: an unreadable `run_seed5.json` gives E9, exit 2, and the folder listing (names, sizes, times) is unchanged. | pass, except **F-0046**: no escaping of the folder path |
| Five seed states, no deletion of foreign or unreadable files | `seed_state` follows technical 7.1, including partial (b). `run` removes files only for a `partial` seed, and only after E9 has passed. A foreign or unreadable seed never reaches that loop. | pass (same F-0046 caveat) |
| Partial-seed rerun | `test_partial_seeds_rerun`. My own case: one seed with only `.txt`, `.error.txt` and `.json.tmp` is cleaned and rerun, giving exactly `.json` and `.txt` | pass |
| PBPR limit in one place (`fom.PBPR_LIMIT`), with its reason (F-0028) | Search of `gatool/` | pass, F-0028 confirmed |
| Run files and summaries are strict JSON (F-0039) | `_finite` and `allow_nan=False` on every JSON write; `test_strict_json[ref, cp]`. My cpga seed 0 `run_seed0.json` and `summary.json` load with a `parse_constant` that refuses NaN. | pass |
| Repo tests and `tests/gatool` pass (AC-8) | Full suite rerun | pass (one test deselected; see Test coverage) |
| `cpga` seed 0 still bit-identical to the stored run | Rerun and compared (below) | pass |
| Technical 4 extras: specific TOML and file messages; git dirty flag over `gatool`, `ssga`, `toybwr`; version string | TOML file, line and column; unopenable file named with its reason; compare names the file and the bad field; `1.0.0.dev0` | pass, except **F-0047**: dirty flag leaves out `toybwr` |

**Section 5 rows marked "replace" for M4.1.**
- **1b:** done (see F-0028).
- **1f:** `__version__ = "1.0.0.dev0"`, tested.
- **3b:** `load_toml` raises `ValueError` naming the file. For a syntax error, `tomllib`'s text gives the line and column. For a file it cannot open, it gives `strerror`. Tested on the CLI with exit 2.
- **3c:** `compare._read` and `_field_error`, tested.
- **3e:** see worker errors above.
- **3f:** `check_ref` and `check_cp` cover every condition of technical 3.4 except the adjacency pairs. Leaving those out follows the decision recorded on **F-0042** (Team Lead triage, Architect's technical 3.4 change): adjacency is a decoder preference, not a validity condition. I treat this as decided, not as a defect. Each checker is tested on random designs and with one broken rule per check.
- **11:** see F-0027.

Row 9 (feasibility count) is "M4.3 (plan v3)" in my copy of technical Section 5, so leaving it to M4.3 agrees with the spec. The build note's remark that Section 5 says M4.1 is out of date.

**cpga seed 0.** I ran `python3 -m gatool run --preset cpga --seeds 0 --workers 1` into my scratch folder. I compared the output with `results/cpga/run_seed0.json` using my own script, `_runs/D-0003-qa-m4.1/scripts/cmp_cpga.py`. Results:
- All 21 keys of the stored `best` record that the gatool record also holds are exactly equal, and `F_ref` equals the stored `F`.
- `F_at_selection` equals `ga_best_F`, and `n_eval` is equal.
- The map (`dest`, `design`, `age`) and the genome (`dr`, `dth`, `u`, `d`, `dmax`) are equal.
- The history is equal in all 9 shared keys over 76 generations, and the hall-of-fame F values are equal.
- `valid` is true, the model is `bwr-toy-2.0.0+data.4b40e548443b`, `verified` is true, and W4 was printed once.
- The 19 other stored keys are module-only fields (decoder counts, `n_A` and `n_B`, cycle arrays) that the gatool record does not hold under those names.

## Quality and security
- **F-0046 (major).** E9 uses `glob.glob(os.path.join(out, "run_seed*.json"))` without `glob.escape`. I ran a short `ref` run into `runs[1]`, which held another configuration's seed 0. E9 passed, and the run overwrote that seed's JSON and text files; the same setup in a plain folder gives E9. The old E9 used `os.listdir` and was safe. `write_summary` and `compare._load_folder` carry the same unescaped pattern from before M4.1, so such a folder also gets no summary.
- **F-0047 (minor).** The `-dirty` flag ignores `toybwr/`. I changed `toybwr/__init__.py` in my worktree and called `git_commit()`: it returned the commit with no `-dirty`.
- Error handling otherwise holds:
  - A failure while writing the error file itself propagates and ends the run with a traceback, which is acceptable.
  - `KeyboardInterrupt` is not caught, so a stop leaves partial seeds, as designed.
  - The build note lists two known limits: a complete seed that fails on a rerun keeps its earlier files, and no summary is written when no seed is complete. Both are consistent with technical 7.1, where a complete seed of this run is valid.
- No secrets, no network use, no new dependency. Files are removed only for partial seeds of this run.

## House standards (docstrings, voice, terms)
- Every new or changed module, class and function has a docstring that says what it does, what it returns and what it raises. `seed_state`, `_json_state`, `_write_atomic`, `check_ref`, `check_cp`, `load_toml` and `_read` are complete and accurate. `seed_state`'s docstring matches technical 7.1 word for word in meaning.
- Two short docstrings fall below house standard 3, as polish. `runner._seed` does not name its parameters or say that it raises (its caller `_one` catches). `runner._json` does not say it raises `ValueError` only if `_finite` missed a value. I did not raise a finding for these because only two finding ids were given; I note them for the Team Lead.
- Comments explain why, for example: E9 runs last because of F-0013; the cleanup touches only this run's files; the PBPR reason.
- The build note is in the first person and uses plain words.
- Terms: the five seed states are defined in technical 7.1 and in the `seed_state` docstring.

## Notebook audit (reproduced: not assigned)
M4.1 has no calculation notebook, and it needs none: the preset identity is a verification run. I reran it as described above.

## Test coverage
- **Suite.** `python3 -m pytest -q -p no:cacheprovider tests --deselect tests/gatool/test_wiring.py::test_workers_same_result` at `09a58ef`: **359 passed, 4 skipped, 1 deselected in 227.6 s**. Python is 3.13.18. The 4 skips are toybwr adapter tests that wait for later milestones.
  - I deselected `test_workers_same_result` only because it uses 4 workers and my dispatch allows at most 2 worker processes. It passed in the Engineer's run (360 passed). M4.1 changed the pool path it uses, so I could not rerun it; `test_worker_error` runs that path with 2 workers and passes. With it, the count matches the build note: 360 passed, 4 skipped.
- **What the 19 new tests cover.** Technical Section 9 items 1 (both warning paths), 11 (all five states, partial (a) and (b), E9 for hash, identifier and unreadable, with the folder checked byte for byte; resume skipping is left to M4.3, as planned) and 13 (worker failure with 2 workers, exit 1, rerun), plus strict JSON and both checkers.
- **Gaps.**
  - No E9 test uses a folder name with a glob character (F-0046).
  - `test_version_and_git_flag` builds its expected value with the same command as the code, so it cannot catch a wrong path list (F-0047). The fixes for both findings should extend these two tests.
- The worker-error test patches `loop.run_seed` in the test process, so it relies on the `fork` start method of `multiprocessing`, which is Linux's default on Python 3.13. If the project moves to Python 3.14, where the default changes, this test needs another way to plant the error. This is not a finding today.

## Load and lean (the load I assumed; lean findings)
- **Load I assumed:** one person runs the tool from a script or the command line, with up to 4 worker processes on one machine, in chunks under 2 hours (technical 7.3). One command writes into a folder at a time; the user guide forbids two at once, and the `shortcut:` marker at `runner.py:213` records this with a trigger.
- Every file check is per seed: E9 reads each `run_seed*.json` once. There is no growing state and no quadratic work. The checkers are linear in bundles times cycles, and they run once per reported design.
- **Lean:**
  - No dead code. The old E9 block and the old copy of `runner.PBPR_LIMIT` are removed.
  - `_finite` is the minimum the standard library needs for this job.
  - `_fresh_type_ids` overlaps with `fuel.fresh_types_in_file_order`, which M4.2 brings. M4.2 should reuse one of them; I raise no finding now because `fuel.py` does not exist yet.
  - No new dependency.

## Findings raised
- **F-0046** (defect, major, to the Engineer): E9, the summary and compare glob the folder path without escaping it; a folder name with `[` loses another configuration's results.
- **F-0047** (defect, minor, to the Engineer): the `-dirty` flag leaves out `toybwr/` (technical 3.6, 4).
- **Confirmed on the code:** F-0027 and F-0028. I added a dated line to each; both stay closed.
- **Reviewed:**
  - F-0004 and F-0013: the port matches technical 7.1. Their confirmations belong to the Architect and the Engineer.
  - F-0039: already closed by the Team Lead; my strict-JSON checks agree.
  - F-0042: decided by the Architect and Team Lead, not a defect.
