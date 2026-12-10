---
id: REV-M4.4
type: review
author_role: qa-reviewer
milestone: M4.4
version: 1
status: draft
owner: team
inputs: [BN-M4.4 (build/notes/M4.4-freeze.md), CALC-TOYBWR-IDENTITY, CALC-PRESET-MATCH, CALC-EXTRAP-220-BUILD v2, SPEC-TECH-001 v7 (Section 8; Section 9 tests 1 and 16), PLAN-MS-001 v8 (M4.4), docs/gatool/spec.md S§9.1, F-0062, F-0106, F-0107, D-0007 (task F, REV-M4.4), freeze commit 88d908d, results/, /home/user/gatool-proto/m4.4-work and m3.4b-work/rows210 (read only)]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison, release-manager]
---
# QA review REV-M4.4 of the M4.4 numerics and toybwr freeze (freeze commit 88d908d)
Verdict: **pass**

All seven checks match. I raised one polish finding (F-0138): run-time estimates and one status line in the docs. It does not affect the freeze.

| Item | Check | Result |
|---|---|---|
| 1 | Step 1 record: toybwr diff, identifiers, `toybwr.__file__`, clean status | **match** |
| 2 | Row-level replay of every recorded `cpga` seed 0 row; at-cap count for `ssga` | **match** |
| 3 | Step 3 (a), `cpga` seed 0, W-2.0 against the frozen toybwr | **match** |
| 4 | `specpga` seed 8 rerun against the Engineer's run file | **match** |
| 5 | Every t, standard error and generation verdict of `preset_match.md`, by F-0107's rule | **match** |
| 6 | Both notebooks have every section and are linked to the freeze decision | **match** |
| 7 | `VERIFIED_240_IDS` agrees with the step 3 (b) result | **match** |

## Summary (first person)

**What I ran.** I made two detached worktrees at the freeze commit 88d908d, both outside the repo tree:
- `/home/user/gatool-proto/rev-m4.4-wt` is the frozen setup.
- `/home/user/gatool-proto/rev-m4.4-w20` is my own W-2.0. Inside it only, I put back dbd6484's `toybwr/` and removed the test files added after 2.0.0. `git diff dbd6484 -- toybwr` is 0 bytes there.

I left the Engineer's `m4.4-w20` alone. I wrote my own scripts in `_runs/D-0007-qa-m4.4/scripts/`:
- `qa_step1.py`: the step 1 record;
- `qa_replay.py`: the row-level replay;
- `qa_atcap.py`: the at-cap count;
- `qa_cmp.py`: a leaf-by-leaf comparison of two run files;
- `qa_s91.py`: S§9.1, reading the JSON files directly without importing gatool.

My run outputs are in `/home/user/gatool-proto/rev-m4.4-out/`, and the item 1 and item 5 outputs are also in `_runs/D-0007-qa-m4.4/out/`. I set the BLAS thread variables to 1 and used at most 4 processes, as the Liaison's note allows.

**What I found.** Every number I recomputed equals the Engineer's record. The frozen setup is:
- toybwr 2.2.0, git commit 576c314, imported from the worktree's own `toybwr/`;
- unchanged at 88d908d, with a clean `git status`.

The replay and at-cap results equal Cells R3a and R4. The W-2.0 identity holds for `cpga`. My `specpga` seed 8 equals the Engineer's in every result leaf. My own S§9.1 code gives the same t values and SE offsets for all five presets, and `VERIFIED_240_IDS` follows the `specpga` pass.

**My one finding.** F-0138 (polish): run-time estimates in the test 16 docstring and in the build note do not match the measured times, and the note still says the commit is "not pushed".

**Item by item:**

1. **Step 1 record: match.** `qa_step1.py` on my worktree printed the following:
   - HEAD `88d908d1f53c41f0323dc8028d7ab900e3aa4850`.
   - The last commit touching `toybwr/` is `576c314f2d1a644bb950e01d6f88c56221a1fa87` (tag 2.2.0). The `toybwr/` tree is `690f7930…` at both HEAD and 576c314, and `git diff 576c314 HEAD -- toybwr` is 0 bytes.
   - `git status --porcelain -- gatool ssga toybwr` is empty.
   - `MODEL_VERSION` is 2.2.0.
   - `RELEASED_DATA_SHA256` holds the three hashes in the record. I recomputed each from its file with toybwr's canonical `data_sha256`, and all three are equal.
   - The identifiers are: 240 `bwr-toy-2.2.0+data.ad4809074f80`; 560 `bwr-toy-2.2.0+data.dcbc85aa4eff`; 764 `bwr-toy-2.2.0+data.8493e4f321f0`.
   - `gatool.fuel.LOADING_KEYS` equals `toybwr.checks.LOADING_KEYS`, and `EXTRAPOLATED_KEY` is `L_extrapolated`.
   - `toybwr.__file__` is the worktree's own `toybwr/__init__.py`. The record names the repo's own file, which is the same tree at the same commit.

   I also checked the freeze commit's diff from 025f323. It touches `gatool/settings.py` and `tests/gatool/` only, as the note says. 025f323 and 3bee2b0 have the same `gatool/`, `ssga/`, `toybwr/` and `tests/`.
2. **Row-level replay and at-cap count: match.**
   - *Replay.* `qa_replay.py` replayed every call of `rows210/cpga` (547 calls, 32,110 rows) on the frozen toybwr, with each batch whole. All 32,110 rows are below the old cap (880.434783 EFPD), and none is at it or between the two cases. In every row, all 21 of 2.1.0's keys have equal digests, and I also compared `L_efpd` and the last k-eff as floats (0 rows differ). `L_extrapolated` equals 2.1.0's k-eff test in every row, with 250 rows flagged. The only per-call differences are the identifier and `model_version`, as allowed. No exception. All of this equals Cell R3a.
   - *At-cap count.* `qa_atcap.py` ran `ssga` seed 0 in-process on the frozen toybwr: 624 calls, 29,040 rows, 3,628 evaluations. It found **0** rows at or above the old cap minus 1e-6, 11 rows past the window, and a largest `L_efpd` of 696.71 EFPD. All of this equals Cell R4's `ssga` row.
3. **Step 3 (a), `cpga` seed 0: match.** I ran the same command in my W-2.0 and in my frozen worktree, both at 88d908d: `python3 -m gatool run --preset cpga --seeds 0 --workers 1`. `qa_cmp.py` found 4,061 common leaves, and the frozen run file has 160 extra leaves, all under `config.fuel.loadings` (the per-type loadings that 2.2.0's data file carries). 20 leaves differ, all in fields Section 8 step 3 (a) exempts:
   - `config.fuel.descriptors`, `config.fuel.loadings` and `config.fuel.source`;
   - `config.run.out`;
   - `git_commit` (with `-dirty` in W-2.0, as expected);
   - `model_version` and `time_s`.

   The fields that must be equal are equal:
   - `config.fuel.gene` (`enrichment_gd`, the same names, design and bounds);
   - `efpd_extrapolated` of the reported and the fittest design (false and false on both sides);
   - the summary's `n_efpd_extrapolated` (0 and 0);
   - `n_feasible`.

   Both sides give `verified` true and only W4.
4. **`specpga` one seed: match.** I ran `specpga` seed 8 on my frozen worktree (`--seeds 8 --workers 1`). I picked seed 8 because its reported design differs from the stored one and lies past the old cap (926.47 EFPD). My run file equals `m4.4-work/match/specpga/run_seed8.json` in every result leaf: the reported design (F_ref 801.2688, `efpd_extrapolated` true), the fittest design, the history, the hall of fame, the stages and the debut draws. The 8 differing leaves and the 9 extra leaves are only the invocation and the commit:
   - `config.run.seeds`, `workers` and `out`;
   - `git_commit` (025f323 on the Engineer's side, 88d908d on mine);
   - `time_s`;
   - `verified` and `warnings`. The Engineer's run at 025f323 warned W1 and was not verified, because the entry did not exist yet. Mine at 88d908d warns only W4 and is verified, as item 7 requires.
5. **S§9.1 recomputation: match.** `qa_s91.py` reads the run files directly:
   - stored `best` (`final` for `ssga`; `best.F_ref` for `afga`);
   - stored history `best_F` (`fit_F_ref` for `ssga`, which is Table 17's fitness elite; `F_ref_of_best` for `afga`);
   - the tool's `reported` and history `F_ref_of_best`.

   It computes Welch's t with my own formula and cross-checks it with `scipy.stats.ttest_ind(equal_var=False)`; the two agree to 4 decimals everywhere. It applies F-0107's rule as D-0007 states it: |t| < 2.1, with a rerun for part 1 only; generations within 2 SE, where SE is the stored SD (ddof 1) divided by √n, with no rerun.
   - `reference`, `cpga`, `afga`, `ssga`: every t is 0.0000, every generation offset is +0.0000 SE, and the verdict is pass. The stored means and SEs equal the notebook's to 4 decimals (for example `ssga` g75 799.7964, SE 0.0177), and the stored means equal spec Table 17. For `afga`, the other history column (`best_F_ref`) also gives 0.0 SE.
   - `specpga`: t is F_ref −0.9023, EFPD +0.7779, cost +0.8487, PBPR +0.6811, SDM −0.6319. The generations are +0.0984, −0.2267, −0.3682 and −1.4317 SE (stored SE 0.3730, 0.2980, 0.2301, 0.1857). The verdict is pass, with no rerun needed. 9 of 10 reported designs are extrapolated (all seeds but 4).

   Every t, SE and verdict of `preset_match.md` Cell R1 is reproduced, and so are test 16's printed lines (Cell R3).
6. **Notebook sections and link to the freeze decision: match.** Both `toybwr_identity.md` and `preset_match.md` have frontmatter and these nine sections: 1 Header, 2 Purpose, 3 Inputs and sources, 4 Assumptions and limitations, 5 Method, 6 Code, 7 Results, 8 Conclusions, 9 How to reproduce. This is the set M3.4b's audited `extrapolation_220_build.md` uses. The inputs have sources, units (EFPD) and reasons. Assumptions are numbered, and the code has docstrings and comments. Each header's "supports" row names the freeze decision (D-0007 Notes, decision #7) and the freeze record. The freeze record lists both notebooks under "Supporting calculation notebooks". The C13 template text itself was not among my inputs, so I checked against this nine-section set.
7. **`VERIFIED_240_IDS`: match.** At 88d908d the constant holds two entries:
   - `bwr-toy-2.0.0+data.4b40e548443b` with all five;
   - `bwr-toy-2.2.0+data.ad4809074f80` with `af`, `cp`, `cp+spe`, `ref`, `ss`.

   Step 3 (b) passed (item 5), so by Section 8 item 4 `cp+spe` belongs under the frozen identifier. The constant has no 2.1.0 identifier and no identifier with a selection part. My `specpga` run on it is verified, with no W1 (item 4). Test 16's `specpga` case asserts this agreement, and test 1's M4.4 part covers both branches. `tests/gatool/test_validation.py` passes (61 passed).

## Spec compliance
- **Section 8, steps 1 to 5.** The freeze follows technical v7 Section 8. The record names the gatool commit, the toybwr version and commit, and the three identifiers (step 1). Step 2 replays the recordings rather than running toybwr 2.1.0 (F-0106 as decided). Step 3 (a) covers the four presets with `efpd_extrapolated` required equal (F-0062). `specpga` is judged by S§9.1 only (decision #16). The S§9.1 rule is F-0107 option 1. The `n_feasible` exclusion applies only to comparisons with the stored runs (item 6): my S§9.1 script does not read it, and step 3 (a) compares it.
- **F-0062.** Its finder confirmed and closed it on the checks that I reproduced.

## Quality and security
- **The code change.** The freeze changes one condition in `verified_240` and makes `VERIFIED_240_IDS` a mapping. Every caller I found still works:
  - `settings.validate` (W1) and `runner` (`verified`) call `verified_240`;
  - test 1 (`test_validation.py`), `test_genes.py` and test 16 read the constant.

  `VERIFIED_240_IDS.get(model_id, ())` handles an unknown identifier safely.
- **Safety.** No secrets and no new input path. My runs wrote only to `/home/user/gatool-proto/rev-m4.4-out` and my run folder.

## House standards (docstrings, voice, terms)
- The new and changed code has docstrings, and the settings comment explains why each entry is there, citing the freeze record and decision #16.
- Both notebooks are in the first person, in plain language.
- F-0138 (polish): the test 16 docstring says "about 50 minutes with 4 workers", but 31 minutes were measured. The build note's run-time estimate and its "not pushed" line are out of date.

## Notebook audit (reproduced: yes, for the parts assigned)
I reproduced the following, each matching:
- Cell R1 (step 1);
- Cell R3a (the `cpga` replay), in full;
- one row of Cell R4 (`ssga`);
- one preset of Cell R5/R6 (`cpga`, at 88d908d);
- one `specpga` seed (seed 8);
- every figure of `preset_match.md` Cell R1.

I did not rerun step 2 (a), the `specpga` replay (Cell R3b), the other three at-cap rows or identity presets, test 16, or the full suites. None of them was assigned.

## Test coverage
- **Test 16** covers S§9.1 for all five presets with F-0107's rule, including the rerun path. It ties `VERIFIED_240_IDS` to `specpga`'s verdict.
- **Test 1's M4.4 part** covers the frozen entry, the five presets on it, the branch where `cp+spe` is left out, and the loading gene never being verified.

Coverage is adequate for the freeze. Test 16's rerun path (a failing Welch figure) has not run on real data, because no figure failed. That is expected, and its code is short and readable.

## Load and lean (the load I assumed; lean findings)
- **Load.** I assumed one person running the freeze scripts and the slow tests once, on a 2-to-4-worker machine. Nothing in the freeze is concurrent or grows without bound.
- **Lean.** No new product code beyond the mapping and one condition. The scripts reuse M3.4b's (rung 2), and test 16 reuses `gatool.compare.load` and `welch`. No lean finding.

## Findings raised
- **F-0138** (polish, docs-gap, to the Engineer): run-time estimates in the test 16 docstring and the build note, and the build note's "not pushed" line.
