---
id: REV-M4.5
type: review
author_role: qa-reviewer
milestone: M4.5
version: 1
status: draft
owner: team
inputs: [D-0008 F (REV-M4.5), PLAN-MS-001 (milestones), SPEC-TECH-001 v8, TEST-PLAN-001 v3, BN-M4.4 with its addendum, BN-M4.5a, BN-M4.5, CALC-run_matrix, F-0125, F-0152 to F-0158, spec (S§9.2, S§10.3), the M4.5 commit 73bf5bc (my own worktree), results/gatool/ at the results commit 981212c]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, technical-writer, liaison, release-manager]
---
# QA review REV-M4.5 of the M4.5 run matrix (M4.5b runs, M4.5c `run_matrix` and results)
Verdict: **pass with fixes**

**Items 1 to 5 (D-0008 F):**
1. Rerun of one cell per core, leaf by leaf: **match** (240, 560, 764: 0 differences other than `time_s` and `config.run.out`).
2. All 410 run files (M4.5 commit, no `-dirty`, frozen identifier, seeds and configurations complete): **match** (0 problems).
3. S§9.2 parts 3 and 5 for 560 and 764 recomputed, and part 2 rerun for one combination per core: **match** (511 printed cells, 0 differences).
4. `run_matrix.md` has every C13 section and is linked to AC-6 and S§9.2: **match**, with one polish finding on its verdict table, **F-0148**.
5. F-0125 on the M4.5 run files: **match; F-0125 closed** (1,400 CP hall-of-fame genomes, all in R12's form).

## Summary (first person)

I made my own detached worktree at the M4.5 commit, `/home/user/gatool-proto/rev-m4.5-wt` (`git rev-parse HEAD` = `73bf5bc96c2fc9827e382d15fbe3c0326798d35d`, `git status --porcelain` empty). It is outside the repo tree, and I ran from it only. I used no more than 4 processes at once, and no other agent was computing. I compared against the committed results in the repo, `results/gatool/` (the results commit 981212c; `git diff 981212c HEAD -- results/gatool` is empty, and the working tree has no change there). I wrote no file into the repo tree apart from this review, F-0148 and the F-0125 status line. My scripts are in `.devteam/gatool/_runs/D-0008-qa-m4.5/scripts/`, and their outputs are in `/home/user/gatool-proto/rev-m4.5-out/`. Every script has a docstring.

Everything I checked matches. Three seeds rerun on the M4.5 commit reproduce their committed run files exactly. All 410 run files carry the M4.5 commit and their core's frozen identifier, with complete seeds and the driver's own configurations. My recomputed S§9.2 figures equal the notebook's to every printed digit. F-0125's fix holds in every hall of fame. I found one polish-level reporting gap in the notebook's verdict table (F-0148). It changes no verdict.

As the task says, I did not judge timings (F-0153). The S§9.2 failures (F-0155 to F-0158) are results that the Team Lead owns. I only checked that the numbers behind them reproduce.

## Spec compliance

**Item 1: one cell per core rerun (match).** These are the cells I chose:

| Core | Combination, seed | Why this cell | Reported design | Leaves (committed / rerun) | Differences |
|---|---|---|---|---|---|
| 240 | `cp+spe`, seed 9 | a `cp` combination with an extrapolated design | `efpd_extrapolated` true | 4,680 / 4,680 | `time_s`, `config.run.out` only |
| 560 | `cp`, seed 5 | the only extrapolated reported design among the `cp` combination's seeds on 560 (`L_efpd` 880.53 EFPD) | `efpd_extrapolated` true | 8,364 / 8,364 | `time_s`, `config.run.out` only |
| 764 | `cp+spe`, seed 2 | `cp` has no extrapolated seed on 764, and `cp+spe` has 10 of 10 | `efpd_extrapolated` true (`L_efpd` 1089.28 EFPD) | 10,970 / 10,970 | `time_s`, `config.run.out` only |

- **How I reran each cell (`rerun_cell.py`).** The driver ran each group of a wave through `gatool.run`, with `run.seeds` set to the group's seeds and `run.workers` set to their number. Those two values are stored in the run file. To reproduce the file leaf by leaf, I copied the committed run files of the group's other seeds into an empty folder of my own. gatool's resume then skipped those seeds as complete ("seed k: complete ...; skipped" in the logs), so only the chosen seed was computed.
  - I ran the driver's own configuration (`gatool_matrix.block_configs`) with `run.out` set to my folder. The three cells ran at once, each as one process, with the BLAS thread variables at 1.
- **How I compared (`cmp_leaves.py`).** The comparison is exact (`==`) on every leaf, and on every dictionary's key set and every list's length.
  - `git_commit` is equal (73bf5bc, no `-dirty`), and so are `model_version` and the warnings.
  - The `.txt` reports differ only in the run-time line.
- Outputs: `cmp_240.txt`, `cmp_560.txt`, `cmp_764.txt` and the logs `rerun_*.log`.

**Item 2: all 410 run files (match).** My script `check_410.py` resolves each of the driver's 41 configurations with `runner.prepare`, imported from my worktree. That gives the expected configuration hash and model identifier. It then reads `results/gatool/<block>/<name>/` and requires the following.
- **Folder contents:**
  - exactly `run_seed0` to `run_seed9` (`.json` and `.txt`), plus `summary.json` and `summary.txt`;
  - no other folders than the 41 configurations and the four `comparison/` folders.
- **Each run file:**
  - `git_commit` exactly `73bf5bc96c2fc9827e382d15fbe3c0326798d35d`, so no `-dirty`;
  - `model_version` equal to the frozen identifier, which I typed from BN-M4.4 rather than reading it from the model, and equal to `prepare`'s;
  - the `seed` field equal to the file name, and the variant and core as expected;
  - `config_hash` equal to the expected hash and to the hash of the stored configuration;
  - the stored configuration equal to the driver's resolved configuration, apart from `run.seeds`, `run.workers` and `run.out` (the wave's values, F-0141);
  - history generations 0 to 75, and `settings.seed_state` = complete.
- **Each `summary.json`:** seeds 0 to 9.

Result: 41 configurations and 410 run files, with **0 problems**. The blocks are 240: 120, 240-demo: 50, 560: 120 and 764: 120. Each core has one identifier: 240 `…ad4809074f80`, 560 `…dcbc85aa4eff`, 764 `…8493e4f321f0`. For information, every committed run file is byte-equal to its copy in the Engineer's run worktree `/home/user/gatool-proto/m4.5-wt`.

I tested the script on a scratch copy with planted faults: a `-dirty` commit, the wrong identifier, and a hall-of-fame genome with `u` and `d`. It reported all three. Output: `check_410.json`.

**Item 3: S§9.2 recomputed (match).** My script `s92_qa.py` reads the committed run files.
- **The bar.** I evaluate each core's default-model reference pattern (`evaluate_patterns(reference_pattern)`) through `fom.make_fitness`. I do this for every distinct `[fom]` in the core's run files: 4 distinct ones, because `af` and `ss` change the fitness and appeal roles. All of them give one F_ref, because F_ref is the reference fitness. Results:
  - 560: 781.9015, and 781.2613 at the window end;
  - 764: 743.9366, and 743.1922 at the window end.
- **Parts 3 and 5, all 12 combinations per core.** I read `F_ref_of_best` from the history at generations 75 and 0. Per combination I compute the mean, the sample SD, the mean margin, the lowest seed's margin, the seeds above the bar and pass or fail. For part 5 I compute the improvement mean and SD and list any negative seeds. I also recomputed part 4's window-end lines.
- **Part 2, rerun for one combination per core**, following technical v8 Section 9.1:
  - I build the genome plug-in from the run file's configuration at `ga.n_cycles` = 8 and at 24.
  - I rebuild g with `cpga.express(cl, cpga.Genome(...))` or `reference_ga.Genome(...)`, and call `report(g)`.
  - The consistency check requires the evaluation at 8 cycles to give the stored F_ref and `L_efpd` exactly.
  - A design is settled when \|ΔF\| < 0.01 and \|ΔEFPD\| < 2 EFPD.
- **Results of part 2:**
  - 560 `ss` (chosen for its widest spread): 10 of 10 consistent, 2 settled (seeds 4 and 5), largest \|ΔF\| 52.2443, largest \|ΔEFPD\| 23.24; FAIL.
  - 764 `cp+spe` (chosen because it has one of F-0154's inconsistent seeds): 9 of 10 consistent, 0 settled. Seed 7 is inconsistent by −11.6257 F_ref and −58.01 EFPD, which equals F-0154's table. The decode-only rebuild of seed 7 gives the stored map, as the notebook says. FAIL.
- No design was invalid at 8 cycles.

`cmp_run_matrix.py` parses `run_matrix.md` Section 7.5 and compares my figures, formatted to the digits the notebook prints, with 511 printed cells. These cover parts 3, 4 (window-end lines) and 5 for all 24 combination-core cells, and part 2 for the two combinations: the summary row, every unsettled seed's row with all its columns, and the left-out row. Result: **0 mismatches**. Outputs: `s92qa_560.json`, `s92qa_764.json`, `cmp_run_matrix.txt`. So the figures behind F-0155 to F-0158, and F-0154's 764 case, reproduce.

**Item 4: `run_matrix.md` sections and links (match; F-0148).**
- **Sections.** The notebook has the frontmatter, a header table as its first section, and Sections 2 to 9: Purpose, Inputs and sources, Assumptions and limitations, Method, Calculation cells, Results, Conclusions, How to reproduce.
  - The inputs table gives a value, units, source and reason for each input.
  - Nine assumptions are stated.
  - Each calculation cell is preceded by what it does and why, and each script is printed in full with a docstring.
  - Section 9 gives the environment and the commands, and records a rerun from a clean start with byte-identical outputs.
- **Links.** The header row "supports" names AC-6, S§9.2, S§10.3 items 2 to 4, technical v8 Section 9.1 and test plan C-1.0 to C-1.5. Purpose question 4 and the Section 7.5 verdict table tie each result to S§9.2 parts 1 to 3.
- **Limit on this check.** The C13 template text was not among my inputs, so I checked against the sections that house standard B0.2 rule 4 and the QA notebook audit name. Those are all present.
- **F-0148 (polish).** The verdict table prints plain "pass" for part 1 in the five cells that the part 1 tables mark "pass*", where seeds were left out under F-0154.
- **Note, not a finding.** Assumption 5 says re-expressing the stored genome "can give another map. This happened for 7 of the 11" non-converged CP designs. My `express_maps.py` (`express_maps.txt`) counts the stored `map` record as follows:
  - 6 designs get another physical map (`dest`, `design`, `age`); these are the 6 inconsistent seeds.
  - 2 more designs (764 `cp+ss+spe` seed 5 and `cp+ss` seed 9) differ only in one repair `reason` label.
  - 10 of 11 get another genome record.
  - The decode-only rebuild reproduces the stored map and record for all 11.

  The figure 7 sits between these counts and sets no verdict. When F-0154 is resolved, the Engineer could state which field was counted.

**Item 5: F-0125 (match; closed).** `check_410.py` checked every hall-of-fame genome in the 410 files:
- **28 CP-genome configurations** (280 files, 1,400 genomes). Every genome has keys exactly `dr`, `dth`, `fresh`, `dmax`. `fresh` is keyed by `config.fuel.gene.names` (`u235_kg_per_m`, `gd2o3_kg_per_m`), with one value per location (the length of `dr`). Every value lies inside the gene's bounds, and no genome has a `u` or `d` key.
- **13 reference-genome configurations** (130 files, 650 genomes). Every genome keeps the reference record (`batch3`, `ftype`, `perm1`, `perm2`).
- **All 410 files:** `hof[0].genome` equals `fittest.genome`.

I set F-0125 to closed, with a dated line.

## Quality and security

- My checks read the committed results and the Engineer's worktree and never write to them. The reruns wrote only into `/home/user/gatool-proto/rev-m4.5-out/`.
- No secrets are involved.
- The `.txt` reports differ from the committed ones only in the run-time line.
- The rerun times were 1.08 to 1.15 times the committed `time_s`, with 3 processes at once. I record this for information only; the task excludes timings.

## House standards (docstrings, voice, terms)

- `run_matrix.md` is written in the first person, in plain language. Its terms (settled, consistency, window end, residual, margin) are defined where they are first used.
- Each script in it has a module docstring giving usage, what it reads, what it raises and its assumptions, and each function has a docstring.
- No product code changed in M4.5b or M4.5c, so there is no product docstring to check.

## Notebook audit (reproduced: not assigned in full; parts reproduced)

I was not asked to rerun the whole notebook, and I did not run the Engineer's scripts. With my own scripts I reproduced:
- C-1.0's completeness, commit, identifier and hash checks;
- parts 3, 4 (window-end lines) and 5 for all 24 cells;
- part 2 for two of the 24 cells.

All agree with the notebook. I did not recompute part 1 for every cell, the extrapolation counts, the chunk table or the compare tables. The two part 2 cells I reran include part 1's checker at 8 cycles, with no invalid design.

## Test coverage

- M4.5b and M4.5c add no tests.
- The coverage that matters here is the test plan's C-1.0 to C-1.5. The notebook runs all of them, and the Test Engineer's `check_s92.py` recomputes every part at M5 (P-5).
- `test_genome_record_in_run_file` covers F-0125's fix for new runs. My item 5 check covers the committed files.

## Load and lean (the load I assumed; lean findings)

**Load.** I assumed one person running batch scripts on a 4-core machine, with read-only access to 410 files of up to about 11,000 leaves each. My checks take about 1 minute for items 2 and 5, and about 2 minutes per core for item 3.

**Lean.** M4.5b and M4.5c changed no product code. The notebook's scripts are outside the repo and read only. I have no lean findings.

## Findings raised

- **F-0148** (calc-notebook, polish, to the Engineer): the S§9.2 verdict table of `run_matrix` prints "pass" for part 1 in the five cells that the part 1 tables mark "pass*" (seeds left out under F-0154). No verdict changes.
- **F-0125** confirmed and **closed**.
- F-0149 is unused.
