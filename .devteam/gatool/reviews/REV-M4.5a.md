---
id: REV-M4.5a
type: review
author_role: qa-reviewer
milestone: M4.5a
version: 1
status: draft
owner: team
inputs: [D-0008 (QA task B, REV-M4.5a), PLAN-MS-001 v9 (M4.5a), SPEC-TECH-001 v8 (Sections 3.11, 7.3, 8 item 3), BN-M4.5a, BN-M4.4 (with its addendum), REV-M4.4, F-0122, F-0138, F-0139, F-0140, `git diff 88d908d 73bf5bc` and `git show` of both commits (read only), /home/user/gatool-proto/m4.5a/item7_cmp.txt and item7.log]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison, release-manager]
---
# QA review REV-M4.5a of the M4.5 commit 73bf5bc against the freeze commit 88d908d
Verdict: pass with fixes

## Summary (first person)
I read `git diff 88d908d 73bf5bc` in full for `gatool/`, `ssga/`, `toybwr/`, `tests/` and `benchmarks/`. I also read the code each changed line touches, at 73bf5bc: `CPGenome.genome_record` and `report`, `runner._seed`, `PRESETS` and `VERIFIED_240`, the readers of `hof` and `all_combinations`, and the driver. I read the Engineer's leaf-by-leaf comparison output. This was a reading-only review. I ran no tool and no test (D-0008: group C may be computing).

**No change can move a number.** I found no major and no blocker, so M4.5 need not stop.
- `ssga/` and `toybwr/` do not change at all. `git diff --stat 88d908d 73bf5bc -- ssga toybwr` lists nothing.
- `gatool/` changes in three files only:
  - `runner.py`: the hall-of-fame record (F-0125);
  - `settings.py`: `all_combinations()`'s status text (F-0139);
  - `cli.py`: `help=` strings (F-0140).
  No default, preset, verification rule, fitness, GA step or toybwr call changes.
- The comparison output shows "differences not allowed: 0" over eight run pairs. The only differences are the allowed ones: `git_commit`, `time_s`, `config.run.out`, the commit and run-time lines of the reports, and the hall-of-fame genomes of the five CP runs, in R12's form with the same values.

F-0138 is confirmed and closed. One new polish finding: F-0145. BN-M4.4's addendum and BN-M4.5a say that 73bf5bc is "not pushed", but it is on `origin/claude/project-thread-7dl3lh`. The fix is a dated line, so the verdict is pass with fixes.

## Spec compliance
Checked against technical v8 Section 8 item 3 and plan v9's M4.5a done-when.

| Check | Result |
|---|---|
| `ssga/` and `toybwr/` unchanged | pass. The diff is empty for both. |
| `gatool/` differs only by F-0125's record, F-0139's text and F-0140's help | pass. 25 insertions and 13 deletions, as BN-M4.4's addendum states. |
| `runner.py` (F-0125) | pass. Each hall-of-fame genome is written with `comp.genome_record(g)` when the component has it (the CP genome), and with `g.as_dict()` otherwise. `genome_record` is unchanged since 88d908d. It moves `u` and `d` under `fresh`'s two gene names, the form `report` already used for the reported and fittest designs. It is pure reshaping: no evaluation, no random draw. The hall of fame is built by `loop.run_seed` before this line runs, so the line cannot feed back into the GA. `git grep` finds no reader of a run file's `hof` in `gatool/`, `benchmarks/` or `tests/` other than the new test. So compare, the summary, resume and test 10 are not touched. |
| `settings.py` (F-0139) | pass. Only `all_combinations()`'s status string changes. `old_gene` comes from `PRESETS` entries whose `changes` set `cp` (`cpga` → `cp`, `specpga` → `cp+spe`). The `valid` flag is unchanged, so the driver's `VALID` list (rows 1 to 12) is unchanged. `DEFAULTS`, `PRESETS`, `VERIFIED_240` and `VERIFIED_240_IDS` are untouched. |
| `cli.py` (F-0140) | pass. Only `help=` arguments are added. No `default`, `type` or `action` changes. Each help text agrees with the code: `--seeds` defaults to 0-9, `--workers` to 1, `--core` to 240, and `--out` to `runs/<variant>-<core>-<date>`; `--set` values are read as TOML. No string contains `%`, so argparse's help formatting cannot fail. |
| The comparison (BN-M4.5a item 7; `item7_cmp.txt`) | pass. It covers eight pairs: the five presets' seed 0, `cp`, `cp+ss+spe`, and `cp` on 560 for 3 generations. That is 3,354 to 7,423 leaves per file, and every run exited 0 (`item7.log`). The only differences are the allowed ones listed in the Summary. Every configuration hash, every `n_eval` ("distinct designs evaluated") and the "verified combination" line are equal. |
| Tests in the diff | The new `test_genome_record_in_run_file` checks, `test_list_old_gene_rows` and `test_matrix_driver.py` test the changes. The F-0138 docstring is test-only. No existing assertion is weakened. |
| `benchmarks/gatool_matrix.py` (new) | Not numeric code under the freeze. It runs `gatool.run` with each block's configurations at the defaults (the unit test asserts `set(u) == {"run"}` for the 12-combination blocks). Its waves change only `config.run.seeds` and `config.run.workers`, which the configuration hash leaves out (F-0141, pending with the Team Lead). |

### F-0138 (mine): closed
Item 1: the docstring of `tests/gatool/test_preset_match.py` now reads "about 31 minutes with 4 workers, about an hour with 2; measured in M4.4, F-0138". Items 2 and 3 are dated lines in BN-M4.4's addendum. The suite takes about 20 minutes, plus 31 or 60 minutes for test 16, which gives the stated 50 and 80 minutes. 88d908d is on origin.

### For the finder of F-0139 and F-0140 (the Team Lead)
- **F-0139:** fixed as asked. `list` now gives `cp` and `cp+spe` the status "verified on 240 as the cpga (specpga) preset (old gene, 10 seeds); new with the default loading gene". It is text only. The validity flags, `VERIFIED_240` and the run-file `verified` field are unchanged, and a test checks both rows and the 16-row count. You can close it.
- **F-0140:** fixed as asked. All ten options of `check` and `run` have one `help=` each, and each text agrees with the code's defaults and parsing. Only `help=` was added. You can close it.

## Quality and security
- No secrets. No new trust boundary: the help strings and status text are constants.
- The driver writes only under its own checkout's `results/gatool/`. It forks one process per configuration in a wave, and no two processes share a folder. That matches the runner's one-writer-per-folder shortcut.

## House standards (docstrings, voice, terms)
- `all_combinations()`'s docstring was extended and says why (F-0139; technical Section 8 item 4). The `runner.py` change has a one-line comment naming R12 and F-0125. The new driver and test functions all have docstrings, and the driver's module docstring gives usage, blocks, the wave rule and exit codes. Pass.
- BN-M4.4's addendum and BN-M4.5a say "not pushed" for 73bf5bc, which is no longer true (F-0145, polish).

## Notebook audit (reproduced: not assigned)
No notebook was in scope. I did not rerun the comparison. I did not read the Engineer's script `cmp_m45.py`, which is not among my inputs. I relied on its output for "same values". I separately confirmed by reading that the only changed line on the run path, the hall-of-fame record, only reshapes the dictionary.

## Test coverage
- The hall-of-fame record, the `list` rows and the driver's block lists and wave rule are each tested. The help text has no test, which is acceptable for constant strings.
- The comparison covers every preset and three non-preset CP configurations, including a 560-core case. That is enough for a change whose only run-path effect is a record's form.

## Load and lean (the load I assumed; lean findings)
- **Load assumed.** One person runs the M4.5 matrix with up to 4 worker processes on one machine, in chunks under 2 hours (plan v9; technical Section 7.3).
- **Lean.** No finding. The record reuses `genome_record` (rung 2) with one conditional. The status text reuses `PRESETS`. The help uses argparse (rung 3). The driver reuses `gatool.config`, `gatool.run`, `runner.prepare` and `settings.seed_state`.

## Findings raised

| Id | Severity | Owner | Routed to | Summary | Status after this review |
|---|---|---|---|---|---|
| F-0138 (mine) | polish | team | engineer | Docstring and the two BN-M4.4 lines fixed | closed |
| F-0145 (new) | polish | team | engineer | BN-M4.4's addendum and BN-M4.5a say 73bf5bc is "not pushed"; it is on `origin/claude/project-thread-7dl3lh` | open |
| F-0139, F-0140 | minor, polish | team | — | Fixed as asked; text and help only (lines above for the finder) | unchanged (fixed-pending-confirmation; the finder closes them) |

No major and no blocker: no change in 73bf5bc can move a number.
