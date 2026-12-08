---
id: BN-D-0011-engW
type: build-note
author_role: engineer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [build/prototypes/solver/timing_worker.py (pre-D-0011, SHA-256 88fa881d…0c29), build/prototypes/solver/ (exports v0, c1, c1b, c4, pl-cheb-v0, pl-c1; build-note-D-0009.md), CALC-011 (v3, s3_series), SPEC-TECH-001 (v6; 11.1, 11.3, 11.6.1, 11.7), F-0186, F-0187, D-0011]
visible_to: [team-lead, engineer, test-engineer, architect, qa-reviewer, planner]
---

# Build note D-0011-worker: the rule-2c timing worker, export slots and the dry run (F-0186, F-0187)

Nothing in this dispatch was a timing run. The dry run's times are not results. It used 2 pairs per series, and I did not check that the machine was idle.

## Outputs

| Path | What it is |
|---|---|
| `build/prototypes/solver/timing_worker.py` | The worker, changed for rule 2c (SHA-256 `23631eef75bab90c5dff6a7ce3e6b36b66e6e2f33dc06741a55afc392a33a7fe`) |
| `build/prototypes/solver/test_timing_worker.py` | 21 unit tests from a recorded call trace, with no timing |
| `build/prototypes/solver/slot-a/<name>/`, `slot-b/<name>/` | Two byte copies each of `v0`, `c1`, `c1b`, `c4`, `pl-cheb-v0` and `pl-c1` |
| `build/prototypes/solver/slot-hashes-D-0011.tsv` | The hash list: one line per file, with the SHA-256 in the source export, in slot a and in slot b |
| `build/prototypes/solver/dryrun-D-0011/` | Dry-run raw files, logs, plans, the slot record and `check_dryrun.py` (the rule checker) |
| `build/prototypes/solver/timing_worker-pre-D-0011.py` | A byte copy of the worker before this change (SHA-256 `88fa881d246eb67a9222b3bb40271b6cd2ee867a9220aecb9a6deb8761460c29`), kept for CALC-011 (F-0209) |
| `findings/F-0186.md` | Resolution filled in, status `fixed-pending-confirmation` |
| `findings/F-0208.md`, `findings/F-0209.md` | New findings |

## Worker changes (F-0186 option 1, F-0187 option 1)

- **`paired_series(ref, cand, cfg, args, first="R", r_slot=None, n_s=None, slot_root=None)`.**
  - `first` ("R" or "C") names the worker that is started first. That worker is also loaded (model and population) first and warms up first (v6 11.1 rule 2). The order is start, load and population for the first worker, then the same for the second, then both warm-ups in start order. This is the order of CALC-011 v3's `s3_series`.
  - The pairs are as before: R first in odd pairs.
  - The workers close in reverse start order.
  - `r_slot` ("a" or "b") runs R from `slot-<r_slot>/<name>` and C from the other slot. With `None`, both run from the exports next to the worker, as before.
  - `n_s` is the series' pair count. The series stops when both n_s and rule 2's own rule (7 pairs and 10 s on R) are met (v6 rule 2).
  - Each record adds `spawn_first`, `r_slot`, `c_slot`, `export_reference`, `export_candidate`, `pid_reference`, `pid_candidate`, `n_s`, `wall_s` and `events`. `events` is the order of every start, load, population, warm-up, timed call and close.
- **The cycle.** `series_cell(j)` returns cell j mod 4 of `SERIES_CYCLE`: (R first, R in a), (C first, R in b), (C first, R in a), (R first, R in b). This is the order that v6 rule 2c states.
- **`run_session(plan, args, raw_path, slot_root)`** is the one engine for `paired` and the new `session` subcommand. It works through the plan as follows:
  - **Order.** It goes configuration by configuration. Inside a configuration it runs series 1 of every comparison in the plan's order, then series 2 of every comparison, and so on.
  - **Workers.** Each series runs in its own fresh pair of workers.
  - **Slots.** Before the first series it checks that both slot copies of every version exist and are byte-identical (`check_slots`).
  - **Raw file.** It rewrites the raw file after every series, through a temporary file and a rename.
  - **Replacement.** After the planned series of the window, it replaces once each series whose IQR / median of the ratios is above the limit. The replacement takes the same cell as the series it replaces (see F-0208 item 1).
  - **Flag.** If a replacement is also above the limit, the configuration is flagged for that comparison.
  - **Record.** Every series stays in the record.
- **`paired`** now takes `--k` (series per configuration, default 1), `--slots`, `--slot-root` and `--window`. Before D-0011 it reran a whole configuration under rule 3. It now replaces one series under rule 2c.
- **`session`** runs one window of the v6 plan:
  - `--window WT-2`: the 24 configurations of 11.3, with k × n_s from the rule 2b table at the 11 threshold-judged ones and one series at the other 13.
  - `--window WT-P`: the 11.7 headline series, 4 × 65, for every comparison. The five item-3 information configurations, one series each, run for the comparisons named in `--info` (the first by default; F-0208 item 3).
  - It always runs from the slots and needs `--out`. It never overwrites a raw file.
  - `--plan-only` prints the plan and its planned length.
  - `--dry-run` with `--k`, `--n-s`, `--configs` and `--limit-at` runs a tiny copy of the plan.
- **`slots`** makes the slot copies with `shutil.copytree` (symbolic links kept as links) and writes the hash list. It never replaces a slot copy or a hash list.
- **`Worker`** takes an optional `label`, so a slot copy is reported under its version's name. The folder it ran from is recorded in `export`.
- **What the worker does not compute.** It does not compute M, SE, the χ² check or the slot difference D (11.6.1 (3), (10), (12)). The raw file holds each series' median, quartiles, RSE, spawn order and slot, which is what the notebook needs for them.
- **Unchanged.** The child process, the `time` and `profile` subcommands, `prepared` and `describe` are unchanged.

### Raw-file layout (layout 1)

The top level holds:
- `layout`, `mode` and `window`;
- `tool_sha256`, `machine` and `session_start`;
- `comparisons` (a list of [R, C]), `series_cycle`, `plan` and `threads`;
- `slots`: for each version, the two slot folders, the tree digest and the file count;
- `series`;
- `configurations`;
- at the end: `args`, `planned_length`, `dry_run`, `session_end` and `wall_s`.

Each entry of `series` holds:
- its place in the plan: `id`, `window`, `cfg`, `comparison`, `series_index`, `cycle_position`, `role` ("planned" or "replacement") and `replaces`;
- rule 2c: `spawn_first`, `r_slot`, `c_slot`, both export folders, both pids, both environments and `events`;
- the times: `warmup_s`, `times_reference`, `times_candidate`, `first_in_pair` and `ratios`;
- the statistics: `ratio`, `cost_ratio`, `reference_stats` and `candidate_stats`;
- the rest: `void`, `hit_max_pairs`, `n_s`, the load averages, `wall_s` and `utc_end`.

Each entry of `configurations` holds `k`, `n_s`, the judged rule, `planned_s`, `stability_limit`, the planned, replaced and judged series ids, `flagged`, `void` and the judged series' cells.

## Export slots

I made the copies with `timing_worker.py slots --versions v0 c1 c1b c4 pl-cheb-v0 pl-c1 --hash-list slot-hashes-D-0011.tsv`. The copies sit at equal depth (`build/prototypes/solver/slot-a/<name>` and `slot-b/<name>`). For each version the two paths have equal length, because the slot names have equal length. `diff -rq --no-dereference` also finds each copy identical to its source. Every `ssga/bwr_toy.py` hash in the list matches the D-0009 build note.

| Version | Files | Mismatches (source, a, b) | Tree SHA-256 (source = slot a = slot b) |
|---|---|---|---|
| v0 | 675 | 0 | `9ae9360fb4c0107e3e93f6dc234a392d9b67426f11c96e980dc76bf1ab27419e` |
| c1 | 676 | 0 | `5e73540477aa23b62e98c21dfa3217f4b9fe503c6367999b4fe3bd8d783e4671` |
| c1b | 676 | 0 | `64a0ccc8c8ac9be02ce9f363207dd58170685f1721568e28032ff6aeebf6fa0d` |
| c4 | 676 | 0 | `144cb7c80da051669417c66f91d68d6d65127738f9476a9a502c61e5e38f6691` |
| pl-cheb-v0 | 676 | 0 | `f7d77c0ffbc1c183d6f03f1ab64995926077e14e124302ca8f4442e4d57bdc34` |
| pl-c1 | 676 | 0 | `f8af30ff6724ff16a0b78eb3a7c90ff1c8c48297d071748d73f0574272960003` |

The hash list `slot-hashes-D-0011.tsv` (SHA-256 `4bdd1db4c6366b3c1216819736bee963e766f90748e774e94a2db739c194a71b`) has 4,055 file lines, all "ok".

**Not exported by `git archive`.** The slot copies are byte copies of the workspace exports, not `git archive` exports. Only `v0` is a plain commit. The other five are patched copies that exist in no commit (D-0009 build note), so `git archive` cannot make them. The assignment also says not to write to the repository (F-0208 item 2).

C1a, C1a+C1b, their PL variants and `pl-c1b` have no slot copies. They are not timed in this dispatch (F-0193 ruling).

## Tests

I ran `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider test_timing_worker.py` in `build/prototypes/solver/`, on Python 3.13.18 with pytest 9.1.1. Result: **21 passed**.

| Test | What it checks |
|---|---|
| `test_start_load_warmup_follow_first[R-C]`, `[C-R]` | Start, load and population of the first worker, then the second; warm-ups in start order; pairs R, C then C, R; close in reverse. The record's `events` say the same |
| `test_first_must_be_r_or_c`, `test_first_worker_closed_when_second_fails` | Bad `first` is refused. A failed second start closes the first worker |
| `test_n_s_floor_and_rule_2_stop` | The series stops at max(7, n_s) pairs and 10 s on R |
| `test_series_cycle_is_the_spec_cycle`, `test_slot_assignment_in_a_session` | Over 8 series, the cells follow the four-series cycle. R's export is `slot-<r>/v0` and C's is the other slot |
| `test_slot_version_paths`, `test_tree_digest_sees_any_byte` | Slot paths. The tree digest detects a one-byte change |
| `test_each_series_has_fresh_workers` | 2 new workers per series. No command goes to another series' worker. Both close before the next series starts. All pids are distinct |
| `test_comparisons_interleave_series_by_series` | Series 1 of each comparison, then series 2. The same comparison order in every configuration |
| `test_trace_matches_calc011_s3_series[...]` (4 cases: C first and R first, R from `v0` and from `v0-aa`) | The test runs the notebook's own `s3_series`, read from the CALC-011 cell with `ast`, against the same fake worker. Every event matches, and so do the times, ratios, pair order and warm-ups |
| `test_replacement_same_cell_then_passes`, `test_replacement_also_above_flags` | Replacement runs once, after the planned series, in the same cell. A flag is set only when the replacement is also above the limit |
| `test_v6_plan_wt2`, `test_v6_plan_wtp` | The plan's k × n_s and the planned lengths below |
| `test_raw_file_written_after_each_series`, `test_session_refuses_existing_raw_file` | The raw file is written after each series and holds every layout key. An existing raw file is never overwritten |

## Dry run (untimed, n_s = 2, k = 2; RCR-002 cause E)

I ran each window's whole v6 plan once through the new worker. Every version in this dispatch took part. Each window used one configuration per core and the run used the slots. I set `--min-pairs 2 --min-time 0`. To make the replacement rule run, I set the stability limit to 0 at one configuration per window.

```
python3 -B timing_worker.py session --window WT-2 --compare v0=c1 v0=c1b v0=c4 --dry-run --k 2 --n-s 2 \
    --min-pairs 2 --min-time 0 --configs 240/75/1 560/16/1 764/16/1 --limit-at 240/75/1=0.0 \
    --out dryrun-D-0011/dryrun-WT-2.json          # 80 s wall, 24 series (18 planned + 6 replacements)
python3 -B timing_worker.py session --window WT-P --compare v0=pl-cheb-v0 c1=pl-c1 --dry-run --k 2 --n-s 2 \
    --min-pairs 2 --min-time 0 --configs 240/75/1 560/1/1 764/1/1 --limit-at 560/1/1=0.0 \
    --out dryrun-D-0011/dryrun-WT-P.json          # 18 s wall, 10 series (8 planned + 2 replacements)
python3 -I dryrun-D-0011/check_dryrun.py dryrun-D-0011/dryrun-WT-<W>.json slot-hashes-D-0011.tsv
```

The 1-minute load average before the runs was 0.14 (WT-2) and 0.66 (WT-P, right after WT-2). Both runs exited with status 0. Neither has a void series.

### Checker log (`check_dryrun.py`, reads the raw files only)

```
dryrun-WT-2.json: window WT-2, 24 series, 9 configuration x comparison summaries; dry run True
  ok    raw-file layout: layout id, plan, slots, machine, tool hash, every series key  (29/29)
  ok    rule 1: every child at 1 OpenBLAS thread, thread variables 1, no void series  (24/24)
  ok    rule 2c: fresh worker pair per series (2 new pids each, none reused in the window)  (25/25)
  ok    rule 2c: spawn order and R's slot follow the cycle (series j -> cell j mod 4); C in the other slot  (24/24)
  ok    rule 2c: both spawn orders and both slots occur in every configuration and comparison  (9/9)
  ok    rules 2 and 2c: events = start/load/pop of the first worker, then the second, warm-ups in start order, R first in odd pairs, close in reverse  (24/24)
  ok    rule 2 (v6): each series stops at max(min pairs, n_s) pairs (min time 0 in the dry run)  (24/24)
  ok    export slots: each child imported ssga from its cell's slot folder; bwr_toy.py SHA-256 = source export's  (48/48)
  ok    export slots: slot-a and slot-b tree digests equal for every version in the window  (5/5)
  ok    rule 2c windows: series 1 of each comparison, then series 2 of each; same comparison order everywhere  (3/3)
  ok    rule 2c stability: series above the limit replaced once, after the planned series, in the same cell (6 replacements)  (19/19)
  ok    rule 2c / rule 3: flag set exactly when a replacement is also above the limit (3 flagged)  (9/9)
result: all checks pass
dryrun-WT-P.json: window WT-P, 10 series, 4 configuration x comparison summaries; dry run True
  ok    raw-file layout: layout id, plan, slots, machine, tool hash, every series key  (15/15)
  ok    rule 1: every child at 1 OpenBLAS thread, thread variables 1, no void series  (10/10)
  ok    rule 2c: fresh worker pair per series (2 new pids each, none reused in the window)  (11/11)
  ok    rule 2c: spawn order and R's slot follow the cycle (series j -> cell j mod 4); C in the other slot  (10/10)
  ok    rule 2c: both spawn orders and both slots occur in every configuration and comparison  (4/4)
  ok    rules 2 and 2c: events = start/load/pop of the first worker, then the second, warm-ups in start order, R first in odd pairs, close in reverse  (10/10)
  ok    rule 2 (v6): each series stops at max(min pairs, n_s) pairs (min time 0 in the dry run)  (10/10)
  ok    export slots: each child imported ssga from its cell's slot folder; bwr_toy.py SHA-256 = source export's  (20/20)
  ok    export slots: slot-a and slot-b tree digests equal for every version in the window  (5/5)
  ok    rule 2c windows: series 1 of each comparison, then series 2 of each; same comparison order everywhere  (3/3)
  ok    rule 2c stability: series above the limit replaced once, after the planned series, in the same cell (2 replacements)  (9/9)
  ok    rule 2c / rule 3: flag set exactly when a replacement is also above the limit (1 flagged)  (4/4)
result: all checks pass
```

### Which rule each check covers (v6 11.1 rules 2 to 2c)

| Rule | Exercised by |
|---|---|
| 2: fresh R and C workers at one thread, one warm-up each, pairs R first in odd pairs, stop at n_s and rule 2's floor | the events check, the stop check and the rule 1 check |
| 2: warm-up follows start order (v6, F-0186) | the events check: 34 of 34 series |
| 2a: values | Nothing to exercise. The dry run is not an A/A run and judges nothing |
| 2b: k × n_s per configuration | The plan comes from the rule 2b table (`--plan-only` output below). The dry run overrode k and n_s to 2 and 2, as the assignment says |
| 2c: fresh pair per series | the pid check: 2 new pids per series, none reused within a window (34 series) |
| 2c: alternated spawn order | Both orders occur in every configuration and comparison. Cycle positions 3 and 4 (C first in a, R first in b) need k ≥ 3, so only the unit tests cover them |
| 2c: export slots | Each child reported importing `ssga` from its cell's slot folder, and that file's hash is the source's. Slot trees were checked before the first series |
| 2c: series replacement and flag | 8 replacements, every one in its series' cell and after the planned series; 4 flags |
| 2c: windows, interleaving, same comparison order | the order check |
| 2c: reported per configuration | The raw-file layout check. M, s_k, SE, the check of (10) and D are the notebook's to compute |

### Dry-run summary (from `dryrun-WT-2.txt` and `dryrun-WT-P.txt`, abridged)

```
WT-2 (R / C, cell of series 1 and 2):           WT-P:
240/75/1  v0/c1 v0/c1b v0/c4  R-a, C-b  FLAG    240/75/1  v0/pl-cheb-v0  c1/pl-c1  R-a, C-b
560/16/1  v0/c1 v0/c1b v0/c4  R-a, C-b          560/1/1   v0/pl-cheb-v0            R-a, C-b  FLAG
764/16/1  v0/c1 v0/c1b v0/c4  R-a, C-b          764/1/1   v0/pl-cheb-v0            R-a, C-b
(FLAG = forced by the limit 0 set for the dry run)
```

**Observed, not judged.** In every dry-run series that pairs v0 with a seam export, the series' median ratio t_R / t_C was between 0.16 and 0.60. That covers c1, c1b, c4 and pl-cheb-v0, at P = 1 too. In the c1 / pl-c1 series it was 0.98 and 1.02. The dry run used 2 pairs per series, and I did not check that the machine was idle. I did not investigate this, and I raise no finding on it: no finding ids were left.

## Planned window lengths (v6 numbers; `session --plan-only`)

The worker copies the rule 2b table and 11.3's judged-grid figure into `V6_RULE_2B` and `V6_GRID_S`. `planned_length` adds them up, and `test_v6_plan_wt2` and `test_v6_plan_wtp` check the sums. No new calculation is made, so there is no calc notebook.

| Window | Contents | Planned length |
|---|---|---|
| WT-2 (C1, C1b, C4) | For each candidate, the 11 rule 2b rows, 1884 s: 65 + 109 + 140 + 98 + 171 + 103 + 155 + 136 + 418 + 211 + 278. The 13 one-series configurations bring it to 2206 s, the 11.3 judged grid (322 s by difference) | **6618 s (110.3 min)** for the three candidates |
| WT-2, as 11.3 counts it | 2292 s per candidate includes the candidate's own 11.7 headline series (86 s). Adding the instrumented profile run (40 s) gives 2332 s | 3 × 2292 = 6876 s; with profiles 3 × 2332 = 6996 s (F-0208 item 4) |
| v0 | v0 has no series of its own in WT-2: it is R in every series. Its 11.7 item 1 series is v0 against `pl-cheb-v0`, 4 × 65, in WT-P | 86 s (in WT-P) |
| WT-P | v0 / pl-cheb-v0 at 4 × 65 (86 s) + c1 / pl-c1 at 4 × 65 (86 s). Information series of 11.7 item 3, for v0 / pl-cheb-v0: 560/75/1 at 98/4 = 24.5 s and 764/75/1 at 136/3 = 45.3 s per series. The three P = 1 series have no planned time in v6. C1b has no WT-P series, because `pl-c1b` is not timed, and C4 has none, because C4 is its own PL variant | **242 s** + 3 P = 1 information series not costed in v6 (F-0208 item 3) |

The two windows together come to 6618 + 242 = 6860 s (1.9 h) of planned series time. On top of that come the per-series replacements and the rule 3 reruns, which are unplanned (11.3 Budget).

## Changes that affect other work

- **CALC-011 no longer reruns from its record (F-0209).** In `CALC011_FROM_RAW=1` mode, its cell 10 asserts that `timing_worker.py`'s SHA-256 equals the recorded `88fa881d…0c29`. The worker has changed, so that assertion now fails. The pre-change worker is kept byte for byte at `build/prototypes/solver/timing_worker-pre-D-0011.py`. I did not edit CALC-011, because it is not an output of this task.
- **F-0187 against v6.** I read v6 11.1 rule 2c ("Export slots") and 11.6.1 (12) against F-0187 option 1. The text matches the option and the Architect's Resolution, except for the `git archive` wording in F-0208 item 2. I did not edit F-0187, because it is not an output of this task.

## How to reproduce

From `build/prototypes/solver/`, with Python 3.13.18, numpy 2.5.3, scipy 1.18.1 and pytest 9.1.1, run:
1. `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider test_timing_worker.py`
2. `python3 -B timing_worker.py session --window WT-2 --compare v0=c1 v0=c1b v0=c4 --plan-only --out <new file>`, and the same with `--window WT-P --compare v0=pl-cheb-v0 c1=pl-c1`
3. the two dry-run commands above, each with a new `--out`, then `check_dryrun.py` on each raw file.

The `slots` step cannot be rerun in place, because it refuses to replace existing slot copies. To check the copies, use `check_dryrun.py` or `diff -rq`.
