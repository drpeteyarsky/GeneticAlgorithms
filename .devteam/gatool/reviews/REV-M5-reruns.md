---
id: REV-M5-reruns
type: review
author_role: qa-reviewer
milestone: M5
version: 1
status: draft
owner: team
inputs: [D-0010 (M5.3, A2), TEST-PLAN-001 v4 (P-12, P-8, C-3, FZ-2a to FZ-4, C-1), SPEC-TECH-001 v9 Section 5, CALC-TOYBWR-IDENTITY, CALC-PRESET-MATCH, CALC-run_matrix v2, BN-M4.4 with its addendum, BN-M4.5a, BN-M4.5, the other build notes (Known limitations), REV-M4.4, REV-M4.5, F-0148, F-0154, commits 88d908d, 73bf5bc and 981212c (my own worktrees), /home/user/gatool-proto/m3.4b-work/rows210/ (read only)]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison, release-manager]
---
# QA review REV-M5-reruns of the M5 notebook reruns (P-12) and the shortcut register (C-3)
Verdict: **pass with fixes**

Every rerun reproduces its notebook exactly. The fixes are to text: one notebook's "How to reproduce" and the shortcut register's bookkeeping. None changes a number or a verdict.

**Items:**
1. FZ-2a, FZ-2b (`specpga` case), FZ-2c, FZ-3b and FZ-4: **match.** Every printed figure equals the notebooks' and BN-M4.4's.
2. C-1, one cell per core (240 `cp+spe`; 560 `cp+af` and 764 `cp+ss+spe`, parts 1 to 5): **match.** Every figure is equal at its printed digits. In fact all of Section 7.5 is byte-identical. Finding **F-0183** (minor): Section 9 names a commit that holds no run files.
3. F-0148: **match; F-0148 closed.** Part 1 is a plain pass on all 10 seeds of all 24 cells, and the verdict table agrees.
4. C-3, the shortcut register against the build notes and the markers at 73bf5bc: **findings F-0173 (minor), F-0182 (minor), F-0174 (polish).** Every other row matches.

## Summary (first person)

I made two detached worktrees under `/home/user/gatool-proto/qa-m5/`, outside the repo tree:
- `wt-88d` at the freeze commit 88d908d (for item 1);
- `wt-981` at the results commit 981212c (for item 2). Its `gatool/`, `ssga/`, `toybwr/`, `tests/` and `benchmarks/` equal 73bf5bc's (`git diff --stat` is empty).

Both stayed clean (`git status --porcelain` empty). I changed nothing in the repo or in `results/`. I wrote only this review, F-0173, F-0174, F-0182, F-0183 and F-0148's closing line.

I did not open the Engineers' script folders. Instead I took every script from the code blocks of the notebooks' Section 6, with a small extractor (`/home/user/gatool-proto/qa-m5/tools/extract.py`). So the reruns also check that the notebooks stand alone. They do, apart from F-0183.

I used at most 2 compute processes at a time, with the BLAS thread variables at 1. The long steps ran under `nohup` (`tools/match.sh` and `tools/after.sh`, logs in `qa-m5/logs/`). Outputs are in `qa-m5/out/` and `qa-m5/m44/match/`. The notebooks' printed outputs, cut out for `diff`, are in `qa-m5/expected/`. Progress is in `qa-m5/PROGRESS.md` and in the run folder's `PROGRESS.md`.

## Spec compliance

### Item 1: the freeze notebooks (match)

I followed each notebook's Section 9 at 88d908d, with my worktree in place of `/home/user/GeneticAlgorithms`.

| Check | What I ran | Compared with | Result |
|---|---|---|---|
| FZ-2b first part (F-0106): the recordings | SHA-256 of the four files in `rows210/{cpga,specpga}/`; call and row counts from each `rows_seed0.json` | Cell R0 | all four hashes equal; 547 and 547 calls; 32,110 and 32,250 rows: **match** |
| FZ-2a (Cell R2) | `extrap_check.py` | Cell R2's printed text | `diff` empty (every line, PASS): **match** |
| FZ-2b, one case: `specpga` seed 0 (Cell R3b) | `replay_rows_220.py` on the frozen toybwr | Cell R3b's JSON | every printed field equal (31,198 rows below the old cap, all bit-identical; 1,052 at the cap, all flagged, `L_efpd` the only key that moves, 880.49 to 1194.48 EFPD). The two key lists the notebook leaves out equal its stated lists (21 keys; frozen side plus `L_extrap_efpd` and `L_extrapolated`): **match** |
| FZ-2c (Cell R4) | `count_extrap_220.py`, seed 0 of the four presets | Cell R4's table | `n_eval`, calls, rows, past the window (9, 250, 8, 11), last cycle (1, 26, 1, 2), at the old cap (0 in all four), largest `L_extrap_efpd` and `L_efpd`, 0 disagreements, reported design not flagged: all equal: **match** |
| FZ-3b and FZ-4 (Cell R1) | `jobs.sh match` (seeds 0 to 9, `afga` 0 to 4; 2 workers instead of 4), then `preset_match.py` | Cell R1's printed text | `diff` empty: **match** |
| Per seed (Cell R2) | `seed_table.py` | Cell R2's tables | `diff` shows only the notebook's two prose lines: **match** |

I chose the `specpga` case for FZ-2b because it is the one with at-cap rows. REV-M4.4 already replayed `cpga`.

Against BN-M4.4 (test plan P-2 (c)):
- `reference`, `cpga`, `afga` and `ssga`: every t is +0.00 and every generation is +0.00 SE.
- `specpga`: t −0.90, +0.78, +0.85, +0.68, −0.63; generations +0.10, −0.23, −0.37, −1.43 SE; no rerun; 9 of 10 reported designs extrapolated.
- Verdicts: pass for all five presets.

All 45 run files carry `git_commit` 88d908d with no `-dirty` and the frozen 240 identifier. They are `verified` with no warning. The worker count changes nothing, since each seed is evaluated alone.

Not rerun, because the task does not ask for them: Cell R0's `cmp_rerun220.py` against M3.4b's `runs/` and `rows210_rerun/`, which are outside my listed paths (I checked the hashes instead), FZ-1, FZ-3a and test 16.

### Item 2: `run_matrix` version 2, C-1, one cell per core (match)

I followed Section 9 on `wt-981`: `matrix_check.py`, `c10_table.py`, version 2's `s92.py` for 560 and 764 (2 workers, one core after the other), `s92_report.py`, and `gatool compare` for block 240 into a scratch folder.

| Cell | Compared | Result |
|---|---|---|
| 240 `cp+spe`, C-1.0 line | `c10_table.py`'s row against Section 7.2's row | identical: 10 files, 10 complete, all pass, 7 of 10 extrapolated, summary 7 of 10, 10 W4 files, waves [0,1,2,3] [4,5,6,7] [8,9], 1.84 (1.78 to 1.94) min. The other 40 rows are identical too; 410 run files, all OK |
| 240 `cp+spe`, compare row | my `comparison.txt` against the committed `results/gatool/240/comparison/comparison.txt` | `diff` empty. The `cp+spe` row reads F_ref 799.838 ± 0.677; extrapolated 7 of 10, the same as the C-1.0 count |
| 560 `cp+af`, parts 1 to 5 | `s92_report.py` output against Section 7.5 | identical. Part 1: 10 checked, 10 valid, 10 equal to stored, 1 not converged, pass. Part 2: 10 consistent, 0 settled, largest \|ΔF\| 2.3807, largest \|ΔEFPD\| 3.02, residuals 2.7140 and 0.0000, FAIL. All 10 unsettled rows equal, seed 7 included (+0.6310, −3.02). Parts 3 to 5 equal |
| 764 `cp+ss+spe`, parts 1 to 5 | the same | identical, the changed maximum included (largest residual at 8 cycles 2.7838). Seeds 0 and 3 are in the tables with their own figures (−1.2483, −3.27; +1.4875, −6.23) |

In fact, the whole of my `s92_tables.md` is byte-identical to Section 7.5, apart from the notebook's version note above it. That covers both cores, all 12 combinations, every part and the verdict table.

All 240 designs are consistent, with difference 0.0. All 240 re-applied records equal the stored ones, and all 160 CP maps round trip. The six F-0154 seeds are valid and unsettled. The run took 2.8 minutes (560) and 3.9 minutes (764).

**F-0183 (minor, calc-notebook, Engineer).** Section 9 tells the reader to use a worktree at 73bf5bc, but `results/gatool/` exists only from 981212c on. A clean worktree at 73bf5bc has no run files, so the first command fails. The fix is one sentence naming 981212c.

### Item 3: F-0148 (match; closed)

In Section 7.5 of version 2:
- Every part 1 row of both cores reads "pass", with 10 seeds checked and none left out.
- The string "pass*" does not occur anywhere in the section.
- The verdict table's part 1 column reads "pass" in all 24 cells.

So the verdict table and the part 1 tables agree. My rerun's output is the same, byte for byte, so this is not only what the text says.

I closed F-0148 with a dated line. I recorded one residual there: `s92_report.py` version 2 still prints `w(a)` in the verdict table. So the mismatch would come back only if a future run left a seed out. That is not a defect today, and I did not reopen the finding for it.

### Item 4: C-3, the shortcut register (findings)

I ran `git grep -n "shortcut:" 73bf5bc -- gatool ssga benchmarks tests`, which gives 11 markers. I checked every row of technical v9 Section 5 against those markers, the build notes' "Known limitations", and the tests at 73bf5bc.

**"Keep" rows.** Each needs a marker that names its limit and a reason in a build note.

| Row | Marker at 73bf5bc | Build-note reason | Result |
|---|---|---|---|
| 1a defaults equal the modules | `gatool/settings.py:77` | BN-M4.1; BN-M4.2b (updated for decision #17) | match |
| 1c appeal floor 1e-6 | `gatool/fom.py:92` | BN-M4.1 | match |
| 1d reference cost rounded to 1e-9 | `gatool/fom.py:67` | BN-M4.1 | match |
| 2a presets on 240 only | `gatool/settings.py:39` | BN-M4.1 | match |
| 2c frozen-shuffle repairs, generation 0 only | none | none | **F-0173**: no product code, so no marker is possible |
| 3d E9 reads `run_seed*.json` only (kept, extended) | `gatool/settings.py:641` | BN-M3.3, BN-M4.1 | match |
| 4 made-up three-type data | `tests/gatool/data/fuel3.toml:2` | BN-M4.1 | **F-0182**: the file is used by no test, and the marker's trigger ("M4.2b adds a four-type file") is past |
| 6c SPE on the CP genome only | `gatool/settings.py:493` | BN-M4.1 | match |
| 6d `debut_parent = both`, first half rounded up | `gatool/loop.py:119` | BN-M4.1 | match (the user-guide statement is outside my inputs) |
| 6f figures from the design alone | `gatool/runner.py:131` | BN-M4.1, BN-M4.3a | match |
| 6g `frozen_move_repairs.py` not ported | none | none | **F-0173**: no product code |
| 5 mocks: none | – | – | nothing to do |

**"Replace" rows.** Each needs a plan test id that checks it, and no marker claiming the old shortcut. No marker at 73bf5bc claims an old shortcut: there is no `GENS` marker, no matplotlib marker, and no "0.1.0-poc".

| Row | Built at 73bf5bc | Plan test | Result |
|---|---|---|---|
| 1b one PBPR limit | `fom.PBPR_LIMIT`, with its reason in a comment; `test_hardening.py::test_one_pbpr_limit` | no id names it (T29 checks the block's values only) | **F-0174** |
| 1e compare's generation columns | `compare.generation_columns`; `test_outputs.py::test_compare_generation_columns_follow_runs` | T15 | match |
| 1f version string | `__version__ = "1.0.0.dev0"`; asserted in `test_hardening.py::test_version_and_git_flag` | T19 covers that test's git part, but no id names the version | **F-0174** |
| 2b runs on every core | the M4.5 matrix | C-1 | match |
| 3a E13, E14, E16 | – | T1.a | match |
| 3b file and TOML messages | – | T1.c | match |
| 3c compare's unreadable file | – | T1.c | match |
| 3e worker failure | – | T13 | match |
| 3f full validity checker | – | T5, ED-8, C-1.1 | match |
| 6a two descriptors (superseded) | – | T1.b, T3, T9b, ED-7 | match |
| 6b descriptors read and cross-checked | – | T9a | match |
| 6e untried options | – | T12 | match |
| 7 batch-map rule 3 (a statement) | – | T5, T27 | match |
| 8 the figure | – | T15 | match |
| 9 the feasibility count | – | T2, T28 | match |
| 10 compare's stored A and B reader | – | T15 | match |
| 11 each warning printed once | – | T1.b, T1.c | match |

**Markers that are not a row.**
- `gatool/runner.py:290` (no lock against two runs into one folder) maps to BN-M3.3, BN-M4.1 and BN-M4.3a.
- `tests/gatool/test_presets.py:131` (the `ssga` selection F to 1e-9) maps to F-0122 and BN-M4.3b.

Nine of the 11 markers name their limit and an upgrade trigger. There are two exceptions:
- `fuel3.toml:2`: its trigger has already happened (F-0182).
- `gatool/loop.py:119` (row 6d): it names the limit and says "the user guide states it (M4.6)", but gives no upgrade trigger. Technical Section 5 makes row 6d a permanent "keep, documented" rule, so no upgrade is planned, and I did not raise a finding. Strictly, the house rule calls a marker without a trigger a minor finding. All four finding ids I was given are used, so I leave this to the Team Lead. If wanted, the fix is to add "change only if the spec defines the split" to the marker.

## Quality and security

The reruns ran from worktrees outside the repo and wrote only to `/home/user/gatool-proto/qa-m5/`. The notebook scripts read the run folders and do not write to them. My one extra script, `extract.py`, only reads the notebooks. I found no secrets and no side effects on the repo.

## House standards (docstrings, voice, terms)

Every extracted script has a module docstring and docstrings on its functions. All three notebooks have the C13 sections 1 to 9, in the first person. Section 9 of `run_matrix` has the gap of F-0183. The other two notebooks' Section 9 worked as written, with my worktree in place of the repo path.

## Notebook audit (reproduced: yes)

- `toybwr_identity.md`: Cells R0 (hashes and counts), R2, R3b and R4 reproduced from a clean start.
- `preset_match.md`: Cells R1 and R2 reproduced from 45 new runs.
- `run_matrix.md` version 2: Sections 7.2 and 7.5 reproduced in full, and the block 240 compare table.

Every figure is equal at its printed digits. The only notebook finding is F-0183, a reproduction instruction; no result failed to reproduce.

## Test coverage

C-3 relies on the plan's test ids. Rows 1b and 1f are tested in the code but have no plan id (F-0174). Every other "replace" row maps to a plan test. P-12's reruns cover what the plan assigns to me.

## Load and lean (the load I assumed; lean findings)

The load I assumed: one reviewer or Engineer runs these notebook scripts by hand, a few at a time, on a 4-core machine. Nothing here runs for many users. The time each step took fits its notebook's figure: the match runs took 33 minutes with 2 workers, and `s92.py` took 3 to 4 minutes per core.

Lean: F-0182 is the one lean item. `fuel3.toml` is test data that nothing reads. I found no other dead code or near-copies in what I checked.

## Findings raised

- **F-0173** (minor, spec-gap-technical, Architect): register rows 2c and 6g are "keep" rows with no product code, so the C-3 and P-8 rule ("a marker and a build-note reason") cannot hold for them.
- **F-0182** (minor, defect, Engineer): the only row 4 marker is on `tests/gatool/data/fuel3.toml`, which no test uses, and its trigger is past.
- **F-0183** (minor, calc-notebook, Engineer): `run_matrix` Section 9 names 73bf5bc, which holds no `results/gatool/`; use 981212c.
- **F-0174** (polish, docs-gap, Test Engineer): rows 1b and 1f are tested (`test_one_pbpr_limit`, `test_version_and_git_flag`), but no plan test id names them.
- **F-0148**: closed by me (finder).
