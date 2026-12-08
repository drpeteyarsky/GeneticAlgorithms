---
id: QA-REVIEW-M4.13
type: review
author_role: qa-reviewer
milestone: M4.13
version: 1
status: in-review
owner: team
inputs: ["D-0035 (T-M4.13-10)", "D-0034 (T-M4.13-10)", "SPEC-COMP-M4.13-CELLS (v1.1 at assignment; v1.2 read for the SDM wording)", "SPEC-TECH-001 (v7.18 at assignment; v7.19 read for the SDM wording)", "SPEC-BEH-001 v5.6 (B-7.6, the SDM wording only)", "log/decisions.md rows 18 to 20 and the note to row 20", "commits 37be9f9 (A) and bd7a810 (B) on toybwr-hardening; tag 2.0.0-dev.2", "commit 25ca531 (the base)", "build/calcs/: CALC-015 v1, CALC-014 v2, CALC-006 v5, CALC-012 v5, CALC-016 v1", tests/CHECK-CALC-015-D-0035.md, release/team-branch.md (REL-BRANCH-001 v5.1), findings/F-0377.md, findings/F-0378.md, findings/F-0385.md]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, writer, release-manager, planner]
---

# QA review QA-REVIEW-M4.13 of the control-cell step `2.0.0-dev.2` (T-M4.13-10)
Verdict: pass with fixes

**Summary.**
- **Commit A (`37be9f9`)** does what CELLS 3, 4 and 7 ask, and nothing else:
  - `cell_bladed` matches an independent full-core construction of the decision #18 rule on all three cores.
  - All four unrodded-node places behave as CELLS 4 says.
  - Only `toybwr/model.py` and `toybwr/version.py` change.
- **Commit B (`bd7a810`)** holds only test files and the step baseline:
  - No test keeps its own copy of the cell rule.
  - Both suites, both lock readers and TB pass.
- **No data value changed:** all six data files are byte-identical to `25ca531`, so only the `MODEL_VERSION` part of each identifier moves.
- **Tag:** the tag `2.0.0-dev.2` is annotated and on `bd7a810`.
- **Calcs:**
  - My reruns of CALC-015 and CALC-014 v2 reproduce (section 5).
  - CALC-006 v5 and CALC-012 v5 ran on the tag. Their records match CELLS 8 and the batch-effect rule.
- **The SDM wording fix has landed:** CELLS v1.2, SPEC-TECH v7.19 and SPEC-BEH v5.6 now say what CALC-015 measured.
- **"With fixes"** is for F-0387 (polish), which lists four small records that lag the step. None of them changes a number or a test.
- **F-0377 and F-0378** were not handed to me, so I leave them open.

**How I worked.**
- I changed no git state in `/home/user/ga-team`. `HEAD` is `bd7a810` and `git status --short` prints nothing.
- I read the commits with `git diff`, `git show` and `git cat-file`, and ran everything on `git archive` exports of `25ca531`, `37be9f9` and `bd7a810` in my scratch folder.
- The notebooks ran on copies in my scratch folder, not in `build/calcs/`.
- I wrote only this review and F-0387.

**Spec versions.** The assignment names CELLS v1.1 and SPEC-TECH v7.18. While I worked, the Architect issued CELLS v1.2, SPEC-TECH v7.19 and SPEC-BEH v5.6. Each one is text only: it changes the SDM wording and nothing else (section 6). I reviewed the code against v1.1/v7.18. Nothing the code relies on differs between those versions and the new ones.

## 1. Commit A against CELLS 3, 4 and 7

| Check | How | Result |
|---|---|---|
| Files changed | `git diff --stat 25ca531 37be9f9` | `toybwr/model.py`, `toybwr/version.py` only. No data file, no other product file |
| `MODEL_VERSION` | `version.py` diff | `2.0.0` → `2.0.0-dev.2`, its only change |
| Cell rule (CELLS 3) | Read `model.py` | block = ((i + cs//2)//cs, (j + cs//2)//cs), with cs = `geometry.control_cell` = 2 |
| Bladed cells (CELLS 3) | My own script builds the full core from `quarter_row_lengths`, puts the blades on the even assembly corners, and keeps a blade only where all four of its assemblies are fuel. I then compared that map with the model on each core | Partition of nodes into cells: equal (up to numbering). `cell_bladed`: equal. Counts cells / bladed / rod groups / unrodded nodes: 22/17/10/11 (240), 44/39/22/11 (560), 62/52/29/14 (764), as decision #18 and CELLS 3 give. The centre cell has 1 quarter node |
| `cell_group`, `group_onehot` (CELLS 4) | Same script | `cell_group` is −1 exactly on the unbladed cells. The groups are numbered 0..n−1, each a bladed cell and its diagonal mirror. `group_onehot` has zero rows on unbladed cells |
| Place 1: `rod_fraction` | Same script, random x in both rod modes | It multiplies by `_node_bladed`. It is 0 on every unrodded node in sequence and ceiling mode, and octant symmetric. Hot rodding happens only through `rod_fraction` (lines 714, 737, 757) |
| Place 2: critical-search keys | Read `critical_search` | The group means go through `cell_onehot @ group_onehot`, so unbladed cells enter no key. `xmax` is `n_groups` (sequence) or `1 + ceiling_width` (ceiling) |
| Place 3: cold rodded map | My script rebuilds the two cold stuck-rod maps per core | `rodded = kc − W·_node_bladed`: unrodded nodes stay at k∞_cold, and every other node except the stuck cell is at k∞_cold − W. 2 cold solves per loading |
| Place 4: stuck-rod choice | Read and checked by the same script | `score[:, ~cell_bladed] = −inf`, so only a bladed cell can be stuck. The symmetric set is unchanged (decision #20) |
| Docstrings (CELLS 7) | Read the module, class and changed functions | Module, class, `rod_fraction`, `critical_search` and the SDM code say what CELLS 4 says |
| The lock fails on purpose at A | — | `37be9f9`'s `model.py` is byte-identical to `bd7a810`'s, so commit B adds the baseline and tests alone |

## 2. Commit B against CELLS 7

| Check | How | Result |
|---|---|---|
| Files changed | `git diff --stat 37be9f9 bd7a810` | Only the baseline `_2.0.0-dev.2` (`.npz`, `.json`), the new `toybwr/tests/test_control_cells.py`, `test_physics.py` and `test_cycle.py` |
| Baseline metadata | Read the `.json` | Identifier `bwr-toy-2.0.0-dev.2+data.4b40e548443b`, `model_version` `2.0.0-dev.2`, commit `37be9f9eae49…`, decision "#18 …" |
| No test keeps a copy of the cell rule | Grep of `toybwr/tests`, `tests`, `ssga`, `benchmarks` for `// cs`, `+ cs // 2`, `control_cell`, block arithmetic and pinned cell counts | `test_physics.py::_state0_maps` takes `cell` and `cell_bladed` from the model. The only other cell map is the independent full-core construction in `test_control_cells.py` (CELLS 7 asks for it). That construction does not use the model's rule: it starts from blade corners in the full core. No GA-side test pins `n_cells` |
| Independent cell-map test | Read `test_control_cells.py` | Checks the partition, `cell_bladed`, `cell_group` and `rod_fraction`, and the counts `{240: (22, 17, 10, 11), 560: (44, 39, 22, 11), 764: (62, 52, 29, 14)}`. Skips before `2.0.0-dev.2` |
| V-13 records (CELLS 8) | Read `test_physics.py`; CALC-006 v5's own check | `V13_MAP_RECORD[2]` holds {330, 331, 332, 333, 340}. `V13_FAST_SET[2]` is re-stored per core. CALC-006 v5 reports both PASS against its measurements |
| F-0385 lock entry (CELLS v1.1, 7) | Read `test_cycle.py` | `LOCK_CTL_UNCONVERGED = {("mode", "sequence"): {(17, 2): (5.4e-5, 16)}}`. The test now asks that `search_converged` be truthful (it matches the STAMP 5 rule computed in the test). It no longer asks that every search converge. `search_tol_dk` and `max_iter` are unchanged |
| Suites at B | `pytest` on the `bd7a810` export, one BLAS thread | `toybwr/tests`: 399 passed, 15 skipped. `tests`: 228 passed, 1 skipped. Every skip is a version gate whose reason fits `2.0.0-dev.2` |
| Both lock readers and TB, alone | `tests/test_bwr_toy_regression.py`, `toybwr/tests/test_regression.py`, `tests/test_bwr_toy.py`, one call each | 19 passed; 18 passed, 2 skipped (the GA-only cases); 15 passed. TB is unchanged (B-2.3) |

**Note, not a finding.** No test in the suite pins the `_2.0.0-dev.2` metadata: `test_step_baseline_metadata.py` pins `_2.0.0-dev.1` and skips at `-dev.2`. CELLS 7 does not ask for such a test. The final commit B (T2) moves the metadata pin to `_2.0.0`, checked against `_2.0.0-dev.2`. I checked the `.json` by hand (above).

## 3. Data: no change at all

- All six data files (`toybwr/data/*.json`, `ssga/data/*.json`) at `bd7a810` are byte-identical to those at `25ca531` (`cmp`).
- The data hashes are unchanged: the identifiers read `bwr-toy-2.0.0-dev.2+data.4b40e548443b` (240), `…563ac062b072` (560) and `…7aee4f6596df` (764). Each has the same hash as `2.0.0`, with only the version part changed.

## 4. The tag

- `2.0.0-dev.2` is an annotated tag: tag object `fe2e536ac59356362ade41896ca0e6da2aa0e8f7`, on `bd7a8107cf139d6f5fe258f352f919afd15e2013`.
- Its message names commits A and B, cites decisions #18 to #20, and says it is local.
- REL-BRANCH-001 v5.1 has no entry for it yet: F-0387 item 3.

## 5. The calcs

### 5.1 CALC-015 v1: rerun

**Reproduces.**
- **What I ran:** the stored notebook (as saved 06:16Z), copied to my scratch folder, with `jupyter nbconvert --execute`. It made its own `git archive` exports of the two tags. Run time: 36 min 52 s, exit 0.
- **How I compared:** I compared every code cell's printed output with the stored outputs, line by line, with temporary paths masked. Every cell except cell 29 matches the stored outputs.
- **The only differences** are two timing rows of the F-0312 table (cell 29): "Cost per pattern, first call" and "median of 5 more". They depend on the machine, and the notebook does not compare them.
- **Everything else is equal to the last printed digit**, including:
  - the reference table;
  - the regression and random-loading changes;
  - rank agreement;
  - the call-site counts;
  - the binding-limits table (cell 33);
  - the 5-seed searches;
  - the repeat checks against CALC-016 (30 of 30 reference rows, 17 of 17 deterministic F-0312 rows).
- **Facts I used from it:**
  - Item 1: only `model.py` and `version.py` change, and the data hashes are unchanged.
  - Item 8: on `2.0.0-dev.2`, bundle power binds on every core, and SDM is violated only together with bundle power.

### 5.2 CALC-014 v2: rerun

**Reproduces.**
- **What I ran:** the stored notebook (as saved 06:35Z), with `jupyter nbconvert --execute`, in a scratch copy of the workspace layout. The notebook reads two kinds of sibling files by relative path, so the copy had to hold them:
  - the stored step reports CALC-009 and CALC-015, which it hashes;
  - `../../docs/bwr-toy/manual/` (`make_variants.py`, `variants_*.json`).
  Run time: 19 min 12 s, exit 0.
- **How I compared:** I compared every code cell's printed output with the stored outputs, line by line, with temporary paths masked.
- **The only differences** are in cell 37 (Step 12, the F-0312 method on v0 and 2.0.0). They are the timing rows: cost per pattern, the 2.0.0/v0 cost ratio and the spread of the 5 repeats. They depend on the machine, and the notebook does not compare them.
- **Every other number is equal to the last printed digit**, including:
  - item 1 (cell counts 22/17/11, 44/39/11, 62/52/14);
  - the reference table;
  - the regression and random changes;
  - rank agreement;
  - the item 8 bound over the two steps;
  - item 9;
  - the bit-for-bit checks against `_v0` (200 of 200 arrays) and `_2.0.0-dev.2` (218 of 218).
- **Item 11** (`_2.0.0` against `_2.0.0-dev.2`) is pending until T2, as its Conclusions say.

**Two failed starts, for the record.** My first two attempts stopped with `FileNotFoundError`:
- the first ran from a folder without the manual's files beside it;
- the second ran without the sibling notebooks.
Both are my setup, not the notebook's fault. Its Method says it runs in `build/calcs/`. Those two runs stopped before their clean-up, and I removed the two temporary exports they left (`/tmp/calc014-*`).

### 5.3 CALC-006 v5: read

- It ran on `bd7a810` (code `/tmp/calc006-…`, commit printed in the Setup cell).
- All 156 checks pass, V-01 to V-14.
- The 764 maps above 1e-4 are exactly {330, 331, 332, 333, 340}. The flat (V-13 (b)) and largest warm values equal CELLS 8 and NOTE-T-M4.13-4 at five figures:

  | set | flat | warm |
  |---|---|---|
  | 330 | 1.1041e-4 | 1.0991e-4 |
  | 331 | 1.2543e-4 | 1.2594e-4 |
  | 332 | 9.8649e-5 | 1.0061e-4 |
  | 333 | 1.1012e-4 | 1.2693e-4 |
  | 340 | 1.0978e-4 | 1.3416e-4 |

- Its own check of the export's `test_physics.py` reports `V13_FAST_SET` PASS and `V13_MAP_RECORD` PASS.
- It removes its temporary export.

### 5.4 CALC-012 v5: read

- Part C ran on `bd7a810` with `MODEL_VERSION` `2.0.0-dev.2` and the three `2.0.0-dev.2+data.` identifiers.
- Parts A and B repeat v4.1 (the change note says to the last digit).
- On the tag, the keys over B-8.2 are:
  - none (240);
  - `rpf_max`, `rpf_states` (560);
  - `rpf_max`, `rpf_states`, `E_states` (764).

  On 764 this is 3 keys, where the old `2.0.0` (v4.1) had 10. On 560 it is the same two keys as the old `2.0.0`, by smaller amounts (power shape 1.9e-4 against 5.7e-4).
- Whole-batch rankings: 0 rank flips, 0 beyond tolerance and 0 best-loading changes in 90 contexts × orderings, smallest top-10% overlap 1.000, on all three cores.
- Its export trees are unchanged by the run.
- The v5 change note says Part C's labels still read "2.0.0" and mean the tag `2.0.0-dev.2`. That is clear enough.

- No solve reaches its cap, and `n_lim` is 8 in every evaluation.
- CALC-012's Conclusions say that the option C text of SPEC-TECH-001 12 and the manual's batch-effect table must use these v5 numbers. That is for the Writer (D-0035). I raise no finding on it.

### 5.5 The Test Engineer's check of CALC-015

`tests/CHECK-CALC-015-D-0035.md` recomputes all 114 rows of CALC-015 Step 4 independently. It uses the GA-side adapter and its data copies, and none of CALC-015's code. All rows agree at CALC-015's printed precision. I read it and accept it.

## 6. The SDM wording point

- **What CELLS v1.1 and decision #20 said:** no random loading violates SDM on 2.0.0.
- **What CALC-015 Step 9 (cell 33) measured on `2.0.0-dev.2`:**
  - 240 core: 5 of the 300 `default_rng(3240)` loadings, and 1 of the 300 F-0312 (`default_rng(7)`) loadings, violate SDM.
  - 560 core: 1 of 300 `default_rng(3560)` loadings violates SDM.
  - Every one of these also violates bundle power ("of them with PBPR ≤ 1": 0).
  - No regression loading violates SDM.
  - The smallest SDM over every loading is −0.0007 Δk.
  - The 5-seed best searches have SDM of at least +0.0192 (240), +0.0495 (560) and +0.0258 Δk (764).
  - So SDM decides no loading's feasibility on any core.

**The fix has landed.**
- **CELLS v1.2**, sections 6 and 13, give exactly these counts and that sentence, and tell the Writer not to say that no loading violates SDM.
- **SPEC-TECH v7.19**, 8.7 and 12, and **SPEC-BEH v5.6**, B-7.6, carry the same change.
- **Decision #20's row** stays as logged, with the Liaison's dated note under it. That is right: the decision itself is unaffected.

I checked every number in the new text against cell 33: 5/300, 1/300, 1/300, −0.0007, +0.019, regression 0. All of them match.

Two places can still carry the old reading (F-0387 items 1 and 2):
- the plan's summary of decision #20;
- CALC-015's F-0312 table, which rounds 1 of 300 to "0%".

## 7. F-0377 and F-0378

Neither finder has handed them to me. Both are still `status: open` with "(open)" resolutions, so I have not confirmed or closed them. When they come, these are the facts they rest on:
- **F-0377:** CALC-015 shows SDM non-binding as decision #20 records.
- **F-0378:** CALC-006 v5 shows the five-map set and values on the tag, and `test_physics.py` holds them.

## 8. House standards

- Docstrings of the changed code are present and accurate.
- The comments in `model.py` explain why the blocks are offset.
- The new test explains its independent construction.
- No secrets, and no new input handling.
- The F-0385 test change is explained in its docstring and cites the ruling.

## Findings

| ID | Type | Severity | Routed to | Summary |
|---|---|---|---|---|
| F-0387 | docs-gap | polish | team-lead | Four records lag the step: (1) CALC-015's F-0312 table rounds 1 in 300 SDM violators to "0%"; (2) PLAN-TASKS-001 v6.4 line 3048 still says "no random loading violates it"; (3) REL-BRANCH-001 has no record of the tag `2.0.0-dev.2`; (4) `ssga/reference_ga.py` docstrings still say "2 x 2 control cell" |

Not confirmed (not handed over): F-0377, F-0378.
