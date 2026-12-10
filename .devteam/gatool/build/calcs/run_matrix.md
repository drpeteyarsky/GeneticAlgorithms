---
id: CALC-run_matrix
type: calc-notebook
author_role: engineer
milestone: M6.1
version: 5
status: draft
owner: team
inputs: [D-0014 (M6.1: F-0230), F-0230, BN-M4.5 (the Section 7.3 sentence's source), docs/gatool/spec.md revision 3 at 1673cee (Table 20), D-0013 (M6.1: F-0204, F-0205, F-0222), F-0204, F-0205, F-0222, docs/gatool/spec.md revision 3 at 1673cee (Sections 10.3 and 11), DOCS-GEN-003 v2 (Sections 3.2, 6 and 10, Table 7), D-0011 (M5.5: F-0183, F-0184), F-0183, F-0184, REV-M5-reruns (items 2 and 4), SPEC-TECH-001 v10 (Sections 5 row 4, 9.1), results commit 981212c (read only), D-0009 (group J: F-0154, F-0153), SPEC-TECH-001 v9 (Sections 7.3, 9.1, 11), F-0153, F-0154, F-0167, D-0008 C (M4.5c) with the D-0008b amendment, PLAN-MS-001 v9 (M4.5, M4.5c), SPEC-TECH-001 v8 (Sections 3.7, 3.11, 6, 7.3, 8 item 3, 9.1, 11), TEST-PLAN-001 v3 (C-1.0 to C-1.5), BN-M4.4 (freeze record), BN-M4.5a, BN-M4.5, CALC extrapolation_220_build Cell R1, F-0117, F-0123, F-0128, F-0136, F-0141, docs/gatool/spec.md S§9.2 and Table 17, docs/cpga/report.md Section 3.1, benchmarks/cpga_convergence_check.py, the M4.5 worktree /home/user/gatool-proto/m4.5-wt at 73bf5bc (run only)]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, technical-writer, liaison]
---
# Calculation notebook: the M4.5 run matrix and the S§9.2 checks (`run_matrix`)

## 1. Header

| Field | Value |
|---|---|
| id | CALC-run_matrix |
| purpose | Check that the M4.5 matrix (410 seeds) is complete and frozen, count its extrapolated designs, and run S§9.2 parts 1 to 5 on the 560- and 764-bundle cores; version 3: part 5 on the 240 and 240-demo blocks, and Welch's t of each demonstration against its default configuration; version 4: Welch's t of the worst-state demonstration against `ref`, and S-Table 20's measured times from `time_s`; version 5: the ratio of the measured times to S-Table 20's estimates on 560 and 764 |
| supports | AC-6; spec S§9.2 and S§10.3 items 2 to 4; technical v9 Sections 7.3 and 9.1 and the Section 11 row for this notebook; test plan v3 C-1.0 to C-1.5; dispatch D-0008 C (M4.5c, items 1 to 5) with the D-0008b amendment; F-0128 (option 1), F-0136 (option 2), F-0141 (option 1), F-0117; version 2: dispatch D-0009 (group J), F-0154, F-0153, F-0167; version 3: dispatch D-0011 (M5.5), F-0183, F-0184, report DOCS-GEN-003 Tables 24 and 25 and Section 6; version 4: dispatch D-0013 (M6.1), F-0204, F-0205, F-0222, spec Sections 10.3 item 4 (a) and 11, report DOCS-GEN-003 v2 Section 6 item 1 and Table 7; version 5: dispatch D-0014 (M6.1), F-0230, spec revision 3 Table 20 |
| author | Engineer (M4.5c; version 2: D-0009 group J; version 3: D-0011, M5.5; version 4: D-0013, M6.1; version 5: D-0014, M6.1) |
| version | 5 |
| change note | Version 5 (2026-12-10, D-0014):  Section 7.3 gains the cell `ratio_s.py` (F-0230).  For each of S-Table 20's three rows and each of the 560 and 764 cores, it divides the row's measured mean per-seed time, from the committed `time_s` and rounded once at the end, by the midpoint of the row's estimate as spec revision 3 Table 20 prints it (the Team Lead's ruling, D-0014).  The six ratios are 1.8, 1.7 and 1.5 on 560 and 2.2, 1.9 and 1.6 on 764, so the range is 1.5 to 2.2.  The Section 7.3 sentence "1.5 to 2.3 times S-Table 20's estimates" now gives this printed range and its basis.  The old figure came from BN-M4.5 ("about 1.5 to 2.3 times Table 20's estimates") by way of F-0153; neither states a basis, and no cell computed it.  No other figure, table or verdict changes.  Sections 1, 2, 3, 5, 7.3, 8 and 9 change.  Version 4 (2026-12-10, D-0013): New Section 7.7 cell (c) gives Welch's t of the worst-state demonstration `cp+ss+spe_pbpr-worst` against 240 `ref` on the committed run files (F-0204): F_ref +6.94, EFPD +18.94, cost +7.87, PBPR −0.10, SDM −10.74. Section 7.7's last "What the cells show" bullet and Section 8 item 7 now say that `cp_heuristics-off` passes the \|t\| > 2.1 line on F_ref, EFPD, cost and SDM, and that its PBPR (t −2.08) is just within the seed scatter (F-0205); no cell is rerun for this. Section 7.3 gains the cell `times_s.py`, which computes S-Table 20's measured mean, minimum and maximum from `time_s` and rounds once, at the end (F-0222). Two printed values change: the 240 lower bound of `ref`, `af`, `ss` from 56 to 57 s, and of `cp` from 89 to 90 s. I checked every other time in Sections 7.2 and 7.3 against `time_s` rounded once; none changes (the 41 per-configuration minute figures of Section 7.2, the 560 and 764 columns of S-Table 20, the 240 means and the `cp+spe` row, and the seed-hours 19.7 and 36.5; the chunk times come from BN-M4.5's chunk table, not from `time_s`). No other figure, table or verdict changes. Sections 1, 2, 3, 4, 5, 7.3, 7.7, 8 and 9 change. Version 3 (2026-12-10, D-0011): Section 9 names the worktree a reader can make, at the results commit 981212c (F-0183). New Section 7.7 gives two cells on the committed run files: part 5 on the 240 and 240-demo blocks, and Welch's t of each demonstration against its default configuration (F-0184). No earlier figure, table or verdict changes; Sections 1, 2, 3, 5, 8 and 9 gain the lines that say so. Version 2 (2026-12-10, D-0009): `s92.py` rebuilds the CP genome as technical v9 Section 9.1 part 1 says, with `decode` and without expressing it again, and copies `express_converged` into `g.dec` (F-0154, F-0167). I reran parts 1 to 5 on all 240 designs of 560 and 764. All 240 are now consistent, part 1 passes with no asterisk, and part 2's counts are out of 120 designs per core. No verdict changes. Sections 4, 5, 6.3, 6.4, 6.6, 7.1, 7.5, 7.6, 8 and 9 change; Section 7.3 now gives S-Table 20's estimates beside the measured times (F-0153, technical v9 Section 11 row). Version 1: first version (D-0008, M4.5c). |

## 2. Purpose

I answer five questions (six from version 3).
1. Is the matrix complete and frozen? Are all 410 run files present and complete, does each carry the M4.5 commit with no `-dirty` and its core's frozen model identifier, and does each table have one identifier? (test plan C-1.0; technical Section 8 item 3)
2. How many reported designs per configuration have a cycle length extrapolated past the depletion window, and does `window_efpd` in each run file equal the value computed from the data file? (technical Section 6; the Section 11 row)
3. How long did the chunks and seeds take? (technical Section 7.3 item 4)
4. On the 560 and 764 cores, does each of the 12 valid combinations meet S§9.2: valid loadings in every cycle (part 1), settled equilibrium cycles (part 2), and a best F_ref above the core's reference pattern (part 3)? (technical Section 9.1)
5. For information: how far is each reference pattern extrapolated (part 4, F-0117), and how far does each combination improve on its generation 0 (part 5)?
6. Version 3, for the report (F-0184): how far does each configuration of the 240 and 240-demo blocks improve on its generation 0 (part 5, as for 560 and 764), and does each demonstration differ from its default configuration by more than the seed scatter (Welch's t)?
7. Version 4 (F-0204): does the worst-state demonstration `cp+ss+spe_pbpr-worst` (spec Section 10.3 item 4 (a)) differ from the reference GA, 240 `ref`, by more than the seed scatter? This is the lead that spec Section 11 asks about, for this one demonstration.
8. Version 5 (F-0230): on the 560 and 764 cores, how many times S-Table 20's estimate is each row's measured mean per-seed time?

## 3. Inputs and sources

| Name | Value | Units | Source | Why chosen |
|---|---|---|---|---|
| Run folders | `results/gatool/{240,240-demo,560,764}/<configuration>/`, 41 configurations × seeds 0 to 9 | files | M4.5b (BN-M4.5), worktree `/home/user/gatool-proto/m4.5-wt`; committed in the results commit 981212c (Section 9) | The matrix of AC-6 and S§10.3 items 2 to 4 |
| M4.5 commit | `73bf5bc96c2fc9827e382d15fbe3c0326798d35d` | git id | BN-M4.4 addendum; BN-M4.5a | Every M4.5 run file must carry it (technical Section 8 item 3) |
| Results commit (version 3) | `981212c074f6a4f9a29159e92c67b335362b3a14` | git id | REV-M5-reruns item 2; F-0183 | It holds `results/gatool/`; its `gatool/`, `ssga/`, `toybwr/`, `tests/` and `benchmarks/` equal 73bf5bc's |
| Worst-state pair (version 4) | 240-demo `cp+ss+spe_pbpr-worst` against 240 `ref` | | dispatch D-0013; F-0204; spec Sections 10.3 item 4 (a) and 11 | Spec Section 11's "its lead" is a lead over the reference GA; item 4 (a) is the only worst-state run |
| Demonstration pairs (version 3) | `cp+ss+spe_pbpr-worst`, `cp+ss+spe_fresh-first`, `cp+ss+spe_top-k-elite-3` against 240 `cp+ss+spe`; `ref_heuristics-off` against 240 `ref`; `cp_heuristics-off` against 240 `cp` | | dispatch D-0011; F-0184 | Each demonstration changes one setting of its default configuration |
| Frozen identifiers | 240 `bwr-toy-2.2.0+data.ad4809074f80`; 560 `...dcbc85aa4eff`; 764 `...8493e4f321f0` | | BN-M4.4 step 1 | One identifier per core |
| Window | `n_steps * dE_step_GWd_t * 1000 * assembly_mass_tHM / assembly_power_MWt` from each data file's `cycle` section: 7 × 2.5 × 1000 × 0.18 / 4.6 | EFPD | technical Section 6 item 1; toybwr's data files | "Recomputed from the data file" (Section 11 row) |
| Settling tolerances | \|ΔF\| < 0.01, \|ΔEFPD\| < 2 | F_ref units, EFPD | `benchmarks/cpga_convergence_check.py` (`TOL_F`, `TOL_EFPD`); technical Section 9.1 part 2 | The CPGA report's settling test |
| Cycle counts | the run's `ga.n_cycles` (8) and 24 | cycles | technical Section 9.1 part 2; CPGA report Section 3.1 | The 24-cycle settling test |
| Best F_ref | the history's `F_ref_of_best` at generation 75 (part 3) and 0 (part 5) | F_ref | spec Table 17 and its note (the fitness elite's F_ref); `gatool compare`'s generation table uses the same key | "The quantity of S-Table 17" (Section 9.1 part 3) |
| Reference pattern | `m.evaluate_patterns(m.reference_pattern)` on the default model, through `fom.make_fitness(DEFAULTS["fom"], m)` | F_ref | technical Section 9.1 part 3 and Section 6 item 5; CALC extrapolation_220_build Cell R1 (`env220.py`) | The core's default-model reference pattern through the same fitness |
| Step | `m.dE * m.efpd_per_gwdt` = 97.83 | EFPD | technical Section 9.1 part 4 | Step bins of toybwr's accuracy figures |
| S-Table 20 estimates (version 5) | 560: about 5, about 6, about 8; 764: about 7 to 8, about 9 to 10, about 12 to 13 (rows `ref`/`af`/`ss`, `cp`, `cp+spe`) | min | docs/gatool/spec.md revision 3 at 1673cee, Table 20 | The divisor of the Team Lead's ruling (D-0014, F-0230): the estimate's midpoint as the spec prints it |
| Chunk log | 13 chunks, start and end times | UTC, minutes | BN-M4.5 chunk table | Chunk times are recorded there; I do not re-read the logs |

## 4. Assumptions and limitations

1. **Seeds come from the folder (F-0141, option 1).** I read each configuration's seeds from the file names `run_seed<k>.json`, the record's `seed`, its history (generations 0 to 75) and `settings.seed_state`, never from `config.run.seeds`. **W4 in every M4.5 run file comes from the driver's waves** (each wave calls `gatool.run` with 4 or fewer seeds of a configuration) **and says nothing about the 10-seed result.** Likewise `config.run.seeds` and `config.run.workers` in a run file are the wave's values, and `config.run.out` is the worktree path where the seed ran. None of these is in the configuration hash, and no number depends on them. The `summary.json` of each folder covers all 10 seeds, but its W4 line repeats the last chunk's wave.
2. **Pass rules (F-0128, option 1).** Parts 2 and 3 pass a combination on a core only when every one of its 10 seeds passes. A part 2 or 3 failure is a result; I report it and raise a finding per part and core (Section 9.1, "What a failure does"). I did not rerun or tune anything.
3. **Part 1 (F-0136, option 2).** I apply the checker again through the genome plug-in's `report(g)` at the run's `ga.n_cycles`; no run-file key is read for it except the stored `valid` and `invalid_reasons`, which the re-applied record must equal.
4. **Consistency.** Both the run and this notebook evaluate the design alone with the same code and model, so I require exact equality of F_ref and EFPD. Where it fails, the seed is left out of parts 1 and 2, as Section 9.1 says, until a finding resolves it. In version 2 no seed fails it.
5. **Genome rebuild (technical v9 Section 9.1 part 1; F-0154, F-0167).** For the CP genome, g = `cpga.Genome(dr, dth, fresh[a], fresh[b], dmax)` from the stored record, with `g.dec = cpga.decode(comp.cl, g)` and `g.dec["converged"]` = the run file's `express_converged`. The stored genome is already written back by `express`, so I do not express it again. `decode` does not set `converged`, and `CPGenome.report` reads it. Version 1 expressed the stored genome again (technical v8); Section 6.4 records why that changed.
6. **The reference pattern is evaluated as one cycle** with the data file's exposures (`evaluate_patterns`), as M3.4b's Cell R1 does. It is not an equilibrium cycle. Its F_ref includes the `eoc` reward of a cycle length extrapolated 4 to 5 steps past the window (part 4).
7. **The window-end line (part 4)** replaces only `L_efpd` by `window_efpd` in the reference pattern's result before the fitness. It explains a part 3 failure; it never turns one into a pass.
8. **Batch versus alone.** The history's best F_ref comes from the GA's batch evaluation, and the reported design's F_ref from the design evaluated alone. They can differ by up to about 1e-5 (runner `_design`). This is far below every margin in part 3.
9. **Chunk times** are BN-M4.5's. Per-seed times are recomputed here from the run files' `time_s`. From version 4, every per-seed time is computed in seconds from `time_s` and rounded once, at the end (F-0222).

## 5. Method

1. **C-1.0 (`matrix_check.py`).** For each of the 41 configurations of the M4.5 driver (`benchmarks/gatool_matrix.py` at 73bf5bc, imported from the worktree), validate the driver's own configuration (`runner.prepare`) to get the expected hash and model identifier. Then check the folder: seeds 0 to 9 by file name and `seed_state` = complete; no `*.error.txt` or `*.tmp`; per file, `git_commit` = 73bf5bc exactly (so no `-dirty`), `model_version` = the frozen identifier, `config_hash` = the expected hash and = `config_hash` of the stored configuration, history generations 0 to 75, `window_efpd` = the data file's value. Count the reported designs with `efpd_extrapolated` true and compare the count with `summary.json`. Also record the W4 count and the wave seed lists (F-0141), and `time_s` statistics.
2. **Compare tables.** `python3 -m gatool compare <name>=results/gatool/<block>/<name> ... --out results/gatool/<block>/comparison` for each block, in block order. Each block has one identifier, so compare does not refuse.
3. **S§9.2 (`s92.py`, one process per core, 2 workers each).** For each of the 120 run files of a core:
   - build the genome plug-in from the run file's configuration on the frozen default model, as `loop.run_seed` builds it, at `ga.n_cycles` = 8 and again at 24;
   - rebuild g from `reported.genome` as technical v9 Section 9.1 says (assumption 5);
   - part 1: `report(g)` at 8 cycles. Its `invalid_reasons` must be empty, and its `valid` and `invalid_reasons` must equal the stored fields;
   - part 2: the same call's result must give the stored F_ref and `L_efpd` exactly (consistency). `report(g)` on the 24-cycle plug-in gives the 24-cycle result. ΔF = F_ref(24) − F_ref(8) and ΔEFPD = EFPD(24) − EFPD(8); the design is settled when \|ΔF\| < 0.01 and \|ΔEFPD\| < 2. Record `resid_max` and `efpd_extrapolated` at both counts;
   - parts 3 and 5: read `F_ref_of_best` at generations 75 and 0 from the history.
   The reference pattern goes through the default fitness, once as it is and once with its cycle length at the window end.
4. **Information runs.** `settle240.py` runs the same settling procedure on the 240 core's `ref` and `cp` folders as a sanity check against the CPGA report. It imports version 1's `s92.py`; every `cp` design on 240 has `express_converged` true, so both rebuilds give it the same map, and I did not rerun it. Version 1's `s92_alt.py` (F-0154 evidence) is not part of version 2; Section 6.4 keeps its result.
5. **Tables (`s92_report.py`)** print parts 1 to 5 per core and the verdict per combination and core. S§9.2 is met when parts 1, 2 and 3 pass (test plan C-1, pass rule 2).

6. **Version 3 (Section 7.7).** Part 5 on the 240 and 240-demo blocks reads the same history key at the same generations and prints the same columns as `s92_report.py` does for 560 and 764. Welch's t uses `gatool.compare.load` and `gatool.compare.welch`, the reader and the function behind compare's Welch lines, on the reported designs: t = (mean_a − mean_b) / sqrt(s_a²/n_a + s_b²/n_b), with a the demonstration, b its default, s the sample SD and n = 10.

7. **Version 4.** Section 7.7 cell (c) applies the same `welch` to the worst-state demonstration (a) against 240 `ref` (b) (F-0204). Section 7.3's cell `times_s.py` pools `time_s` over the configurations of each S-Table 20 row and takes the mean, minimum and maximum in seconds, then rounds once: to whole seconds on 240, and to 0.01 min (after dividing by 60) on 560 and 764 (F-0222).

8. **Version 5.** Section 7.3's cell `ratio_s.py` divides each S-Table 20 row's measured mean per-seed time on 560 and 764 (pooled as in `times_s.py`, in minutes, unrounded) by the estimate's midpoint: a single value "about a" counts as a, and a range "about a to b" as (a + b) / 2.  Ratio = mean / midpoint, rounded once, at the end, to two significant digits (F-0230).

The equations are the ones above: ΔF and ΔEFPD as differences, margin = best F_ref − reference F_ref, improvement = best F_ref(75) − best F_ref(0), and SD = the sample standard deviation (n − 1).

## 6. Calculation cells

Each cell below is preceded by what it does and why. The scripts are kept in `.devteam/gatool/_runs/D-0008-engineer-m4.5c/scripts/`, except version 2's `s92.py` and `s92_report.py`, which are in `.devteam/gatool/_runs/D-0009-engineer-j/scripts/` beside version 1's `s92.py` (as `s92_v1.py`). Their full text is here, so the notebook stands alone.

### 6.1 C-1.0: completeness, commit, identifier, window, extrapolation counts

The next cell is `matrix_check.py`. It imports the M4.5 driver from the worktree, so the configurations checked are exactly those the long runs used. It validates each one to get its hash and model identifier, then reads every run file of the folder. The seed list comes from the folder (F-0141). The window is computed from the data file's JSON, not from the model, so it is an independent check of the run file's `window_efpd`.

```python
# matrix_check.py
"""C-1.0 of run_matrix (M4.5c): is the M4.5 matrix complete and frozen?  Read only.

Usage (from anywhere):
    python3 -I matrix_check.py <worktree> <out.json>

For every configuration of the four blocks (240, 240-demo, 560, 764) of the M4.5 driver
(``benchmarks/gatool_matrix.py`` at the M4.5 commit, imported from <worktree>), this script:
  * validates the driver's own configuration (``runner.prepare``) to get the expected configuration hash h
    and model identifier v, and checks v against the frozen identifier of the core (BN-M4.4);
  * reads the seed list from the folder, never from ``config.run.seeds`` (F-0141 ruling): the file names
    ``run_seed<k>.json``, the seed field, the history (generations 0 to ga.n_gen) and
    ``settings.seed_state(od, k, h, v)``, which must be 'complete' for seeds 0 to 9;
  * per file: ``git_commit`` equal to the M4.5 commit with no '-dirty'; ``model_version`` equal to v;
    ``config_hash`` equal to h and to ``settings.config_hash`` of the stored configuration;
    ``window_efpd`` equal to n_steps * dE * 1000 * assembly_mass_tHM / assembly_power_MWt read from the
    data file's JSON (``cycle`` section), not from the model; no ``*.error.txt`` or ``*.tmp`` file;
  * per configuration: the count of reported designs with ``efpd_extrapolated`` true, checked against
    ``summary.json``'s ``n_efpd_extrapolated`` and its seed list; the W4 count and the wave seed lists
    (``config.run.seeds``), recorded only (F-0141); ``time_s`` statistics.
Writes one JSON record and prints a text table.  Raises on an unreadable file (which would itself be a defect).
Assumes the BLAS thread variables do not matter (no model evaluation; one prepare per configuration).
"""
import glob
import json
import os
import re
import sys

M45 = "73bf5bc96c2fc9827e382d15fbe3c0326798d35d"          # the M4.5 commit (BN-M4.4 addendum, BN-M4.5a)
FROZEN = {240: "bwr-toy-2.2.0+data.ad4809074f80",          # BN-M4.4, step 1
          560: "bwr-toy-2.2.0+data.dcbc85aa4eff",
          764: "bwr-toy-2.2.0+data.8493e4f321f0"}
SEEDS = list(range(10))


def window_from_file(path):
    """End of the depletion window (EFPD) computed from the data file's own numbers (technical Section 6
    item 1: n_steps * dE * efpd_per_gwdt, with efpd_per_gwdt = 1000 * mass / power as toybwr builds it)."""
    with open(path) as f:
        cy = json.load(f)["cycle"]
    return cy["n_steps"] * cy["dE_step_GWd_t"] * (1000.0 * cy["assembly_mass_tHM"] / cy["assembly_power_MWt"])


def main(wt, out):
    """Check every block and write the record to ``out``."""
    sys.path.insert(0, wt)
    sys.path.insert(0, os.path.join(wt, "benchmarks"))
    import gatool  # noqa: F401  (before numpy, as the driver does)
    import gatool_matrix as D
    from gatool.runner import prepare
    from gatool.settings import config_hash, seed_state
    from toybwr.model import core_data_path
    import toybwr
    assert os.path.dirname(os.path.abspath(toybwr.__file__)) == os.path.join(os.path.abspath(wt), "toybwr")
    rec = dict(worktree=wt, blocks={})
    for block in D.BLOCKS:
        core, items = D.block_configs(block)
        rows = []
        for name, user in items:
            cfg, _, model = prepare(user)
            h, v, od = config_hash(cfg), model.version, cfg["run"]["out"]
            files = sorted(glob.glob(os.path.join(od, "run_seed*.json")))
            seeds_from_names = sorted(int(re.fullmatch(r"run_seed(\d+)\.json", os.path.basename(p)).group(1))
                                      for p in files)
            states = {k: seed_state(od, k, h, v) for k in SEEDS}
            stray = sorted(os.path.basename(p) for p in glob.glob(os.path.join(od, "*"))
                           if p.endswith(".error.txt") or p.endswith(".tmp"))
            win_file = window_from_file(core_data_path(core))
            bad, n_ext, w4, waves, times, ext_seeds = [], 0, 0, set(), [], []
            for p in files:
                with open(p) as f:
                    r = json.load(f)
                k = int(re.fullmatch(r"run_seed(\d+)\.json", os.path.basename(p)).group(1))
                gens = [x["gen"] for x in r["history"]]
                checks = dict(
                    seed_field=r["seed"] == k,
                    history=gens == list(range(cfg["ga"]["n_gen"] + 1)),
                    commit=r["git_commit"] == M45,
                    identifier=r["model_version"] == v == FROZEN[core],
                    hash_field=r["config_hash"] == h,
                    hash_recomputed=config_hash(r["config"]) == h,
                    window=abs(r["window_efpd"] - win_file) < 1e-9,
                    data_file=os.path.basename(core_data_path(core)) == r["data_file"])
                bad += [f"seed {k}: {c}" for c, ok in checks.items() if not ok]
                if r["reported"]["efpd_extrapolated"]:
                    n_ext += 1
                    ext_seeds.append(k)
                w4 += any(c == "W4" for c, _ in r["warnings"])
                waves.add(tuple(r["config"]["run"]["seeds"]))
                times.append(r["time_s"])
            with open(os.path.join(od, "summary.json")) as f:
                s = json.load(f)
            rows.append(dict(
                block=block, name=name, core=core, hash=h, identifier=v, n_files=len(files),
                seeds_from_names=seeds_from_names, states=states, stray=stray, bad=bad,
                window_file=win_file, n_extrapolated=n_ext, extrapolated_seeds=ext_seeds,
                summary_n_extrapolated=s["n_efpd_extrapolated"], summary_seeds=s["seeds"],
                n_w4=w4, wave_seed_lists=sorted(waves),
                time_mean_min=sum(times) / len(times) / 60, time_min_min=min(times) / 60, time_max_min=max(times) / 60,
                ok=(seeds_from_names == SEEDS and all(x == "complete" for x in states.values()) and not stray
                    and not bad and s["n_efpd_extrapolated"] == n_ext and s["seeds"] == SEEDS)))
        ids = sorted({r["identifier"] for r in rows})
        rec["blocks"][block] = dict(core=core, rows=rows, identifiers=ids, one_identifier=len(ids) == 1)
    with open(out, "w") as f:
        json.dump(rec, f, indent=1)
    n_all = 0
    for block, b in rec["blocks"].items():
        print(f"\nblock {block}: identifiers {b['identifiers']} (one per table: {b['one_identifier']})")
        print(f"  {'configuration':26s} files complete stray bad  extrap  summary  W4  waves            "
              f"min/seed mean (range)")
        for r in b["rows"]:
            n_all += r["n_files"]
            nc = sum(x == "complete" for x in r["states"].values())
            print(f"  {r['name']:26s} {r['n_files']:5d} {nc:8d} {len(r['stray']):5d} {len(r['bad']):3d}  "
                  f"{r['n_extrapolated']:2d}/10   {r['summary_n_extrapolated']:2d}/10  {r['n_w4']:2d}  "
                  f"{len(r['wave_seed_lists'])} lists  {r['time_mean_min']:6.2f} ({r['time_min_min']:.2f}-"
                  f"{r['time_max_min']:.2f})  {'OK' if r['ok'] else 'FAIL'}")
            for x in r["bad"]:
                print("     ", x)
    print(f"\nrun files: {n_all}; all configurations OK: "
          f"{all(r['ok'] for b in rec['blocks'].values() for r in b['rows'])}; "
          f"window from the data files: { {b['core']: b['rows'][0]['window_file'] for b in rec['blocks'].values()} }")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
```

### 6.2 The C-1.0 table

The next cell turns `matrix_check.py`'s record into the Markdown table of Section 7.2.

```python
# c10_table.py
"""C-1.0 results table of run_matrix (Markdown) from matrix_check.py's record.  Read only.
Usage: python3 -I c10_table.py <matrix_check.json> > c10_table.md.  Raises on a malformed record."""
import json
import sys

d = json.load(open(sys.argv[1]))
print("| Block | Configuration | Run files | Complete (seeds 0 to 9) | Commit 73bf5bc, frozen identifier, hash, window, "
      "history | Extrapolated (run files) | Summary count | W4 files | Wave seed lists | Minutes per seed, mean (range) |")
print("|---|---|---|---|---|---|---|---|---|---|")
for b, x in d["blocks"].items():
    for r in x["rows"]:
        nc = sum(v == "complete" for v in r["states"].values())
        waves = " ".join(str(w).replace(" ", "") for w in r["wave_seed_lists"])
        print(f"| {b} | `{r['name']}` | {r['n_files']} | {nc} | {'all pass' if not r['bad'] else '; '.join(r['bad'])} | "
              f"{r['n_extrapolated']} of 10 | {r['summary_n_extrapolated']} of 10 | {r['n_w4']} | {waves} | "
              f"{r['time_mean_min']:.2f} ({r['time_min_min']:.2f} to {r['time_max_min']:.2f}) |")
```

### 6.3 S§9.2 parts 1 to 5

The next cell is `s92.py` (version 2). `plugin` builds the genome plug-in as `loop.run_seed` does, with only `ga.n_cycles` changed. `genome` rebuilds g from `reported.genome` as technical v9 Section 9.1 says: for the CP genome, `decode` of the stored genome, with `express_converged` copied into `g.dec` (assumption 5). `one` calls `report(g)` at 8 and at 24 cycles. That one call per count gives the checker's record (part 1) and the design evaluated alone (part 2), so the two parts check the same evaluation. `one` also records whether the record's genome and map equal the stored ones, and reads the history for parts 3 and 5. `reference_pattern` evaluates the core's reference pattern through the default fitness, and again with its cycle length at the window end (part 4). Seeds run in spawned processes with one BLAS thread each; the result does not depend on the process. The lines changed from version 1 are shown in Section 6.4.

```python
# s92.py
"""S§9.2 parts 1 to 5 on one core for run_matrix (version 2, D-0009; technical v9 Section 9.1, test plan C-1.1 to C-1.5).

Usage (BLAS thread variables at 1):
    python3 -I s92.py <worktree> <core 560|764> <out.json> [workers]

Reads the 12 configuration folders ``<worktree>/results/gatool/<core>/<variant>/`` (seeds from the file
names, never from ``config.run.seeds``; F-0141) and never writes to them.  For each run file:

  * Plug-ins (part 2's procedure).  The genome plug-in is built from the run file's resolved configuration
    on the frozen default model of the core (``fuel.build_models``; the toybwr of <worktree>) as
    ``loop.run_seed`` builds it: ``fom.make_fitness(cfg["fom"], m)``, then ``CPGenome(m, cfg, fitness,
    spe, None)`` or ``RefGenome(m, cfg, fitness, None)``; once with the run's ``ga.n_cycles`` and once with
    only ``ga.n_cycles`` changed to 24.
  * Genome (technical v9 Section 9.1 part 1).  g is rebuilt from ``reported.genome``:
    ``reference_ga.Genome(batch3, ftype, perm1, perm2)``, or g = ``cpga.Genome(dr, dth, fresh[a], fresh[b],
    dmax)`` with ``g.dec = cpga.decode(comp.cl, g)`` and ``g.dec["converged"] = reported.express_converged``,
    with (a, b) = ``fuel.gene["names"]`` (decoded on each plug-in's own layout).  The stored genome is not
    expressed again (F-0154); ``decode`` does not set ``converged``, which ``CPGenome.report`` reads (F-0167).
  * Part 1.  ``comp.report(g)`` at the run's n_cycles: the record's ``invalid_reasons`` must be empty, and
    ``valid`` / ``invalid_reasons`` must equal the two stored fields of the reported design.
  * Part 2.  The same call's result is the evaluation at n_cycles: consistency with the run file's F_ref
    and EFPD (exact equality expected: both evaluate g alone with the same code; the largest difference is
    recorded).  ``report(g)`` on the 24-cycle plug-in gives the 24-cycle result (and, for information, the
    checker over 24 cycles).  dF = F_ref(24) - F_ref(n), dEFPD = EFPD(24) - EFPD(n); settled when
    |dF| < 0.01 and |dEFPD| < 2 (``benchmarks/cpga_convergence_check.py`` TOL_F, TOL_EFPD).  The settling
    residual ``resid_max`` and ``efpd_extrapolated`` at both counts are recorded.
  * Parts 3 and 5 read the history: best F_ref at the last generation and at generation 0.  The quantity
    is ``F_ref_of_best`` (S-Table 17's: the F_ref of the selection-best design, the fitness elite's with
    ``ss``; ``compare`` plots the same key); ``best_F_ref`` (the largest F_ref in the population) is
    recorded beside it.
  * Part 3's and 4's reference pattern: ``m.evaluate_patterns(m.reference_pattern)`` on the default model,
    through ``fom.make_fitness(DEFAULTS["fom"], m)`` (the default [fom] every run of the matrix uses), and
    the same fitness with ``L_efpd`` replaced by the window end (part 4's line).

Writes one JSON record (per-seed rows and the reference pattern).  Raises on a missing or unreadable
file.  Assumes the 12 folders are complete (C-1.0, matrix_check.py).
"""
import copy
import glob
import json
import os
import re
import sys
from multiprocessing import get_context

TOL_F, TOL_EFPD = 0.01, 2.0                # benchmarks/cpga_convergence_check.py (mission S3)
LONG = 24


def _setup(wt):
    """Put the worktree first on sys.path and check toybwr comes from it."""
    if wt not in sys.path:
        sys.path.insert(0, wt)
    import gatool  # noqa: F401  (before numpy)
    import toybwr
    assert os.path.dirname(os.path.abspath(toybwr.__file__)) == os.path.join(os.path.abspath(wt), "toybwr")


def plugin(cfg, m, n_cycles):
    """Genome plug-in of a run file's configuration on model m with ``ga.n_cycles`` = n_cycles, built as
    ``loop.run_seed`` builds it (no selection in the matrix, so model0 is None)."""
    from gatool.fom import make_fitness
    from gatool.genomes import CPGenome, RefGenome
    from gatool.settings import parse_variant
    c = copy.deepcopy(cfg)
    c["ga"]["n_cycles"] = n_cycles
    tok = parse_variant(c["run"]["variant"])
    fit = make_fitness(c["fom"], m, None)
    if "cp" in tok:
        return CPGenome(m, c, fit, c["spe"] if "spe" in tok else None, None)
    return RefGenome(m, c, fit, None)


def genome(comp, rec):
    """g rebuilt from the run file's reported genome on plug-in comp (technical v9 Section 9.1 part 1).

    Args:
        comp: the genome plug-in (``CPGenome`` has the layout ``cl``; ``RefGenome`` has none).
        rec: the run file's record.
    Returns:
        ``reference_ga.Genome`` or ``cpga.Genome`` with its decoded map in ``g.dec``.
    Raises:
        KeyError: if the record lacks a genome field.
    """
    import numpy as np
    from ssga import cpga as C
    from ssga import reference_ga as R
    d = rec["reported"]["genome"]
    if hasattr(comp, "cl"):
        a, b = rec["config"]["fuel"]["gene"]["names"]
        g = C.Genome(np.array(d["dr"], float), np.array(d["dth"], float), np.array(d["fresh"][a], float),
                     np.array(d["fresh"][b], float), float(d["dmax"]))
        # The stored genome is already written back by express: decode it, do not express it again (F-0154).
        g.dec = C.decode(comp.cl, g)
        # decode does not set "converged"; express adds it and CPGenome.report reads it (F-0167).
        g.dec["converged"] = bool(rec["reported"]["express_converged"])
        return g
    return R.Genome(np.array(d["batch3"]), np.array(d["ftype"]), np.array(d["perm1"]), np.array(d["perm2"]))


def one(args):
    """Parts 1, 2, 3 and 5 for one run file.  Returns its row (dict)."""
    wt, path = args
    _setup(wt)
    from gatool.fuel import build_models
    with open(path) as f:
        rec = json.load(f)
    cfg = rec["config"]
    m, m0 = build_models(cfg)
    assert m is m0 and m.version == rec["model_version"]
    n = cfg["ga"]["n_cycles"]
    out = {}
    for cyc in (n, LONG):
        comp = plugin(cfg, m, cyc)
        g = genome(comp, rec)
        r_rec, res = comp.report(g)
        out[cyc] = dict(F_ref=float(res["F_ref"]), EFPD=float(res["L_efpd"]), resid_max=float(res["resid_max"]),
                        ext=bool(res["efpd_extrapolated"]), valid=bool(r_rec["valid"]),
                        invalid_reasons=list(r_rec["invalid_reasons"]),
                        genome_same=r_rec["genome"] == rec["reported"]["genome"],
                        map_same=r_rec.get("map") == rec["reported"].get("map"))
    rp = rec["reported"]
    a, b = out[n], out[LONG]
    dF, dL = b["F_ref"] - a["F_ref"], b["EFPD"] - a["EFPD"]
    h = rec["history"]
    return dict(
        variant=rec["variant"], seed=rec["seed"], n_cycles=n,
        # part 1
        p1_invalid=a["invalid_reasons"], p1_valid=a["valid"],
        p1_equal_stored=(a["valid"] == rp["valid"] and a["invalid_reasons"] == rp["invalid_reasons"]),
        p1_24_invalid=b["invalid_reasons"], genome_roundtrip=a["genome_same"], map_roundtrip=a["map_same"],
        express_converged=rp.get("express_converged"),
        # part 2
        cons_dF=a["F_ref"] - rp["F_ref"], cons_dEFPD=a["EFPD"] - rp["L_efpd"],
        consistent=(a["F_ref"] == rp["F_ref"] and a["EFPD"] == rp["L_efpd"]),
        F8=a["F_ref"], F24=b["F_ref"], E8=a["EFPD"], E24=b["EFPD"], dF=dF, dEFPD=dL,
        resid8=a["resid_max"], resid24=b["resid_max"], ext8=a["ext"], ext24=b["ext"],
        ext_stored=bool(rp["efpd_extrapolated"]),
        settled=abs(dF) < TOL_F and abs(dL) < TOL_EFPD,
        # parts 3 and 5
        best_last=h[-1]["F_ref_of_best"], best_0=h[0]["F_ref_of_best"],
        maxpop_last=h[-1]["best_F_ref"], maxpop_0=h[0]["best_F_ref"], last_gen=h[-1]["gen"], first_gen=h[0]["gen"])


def reference_pattern(wt, core):
    """Part 3's bar and part 4's lines: the default model's reference pattern through the default fitness."""
    _setup(wt)
    import numpy as np
    from gatool.fom import make_fitness, window
    from gatool.settings import DEFAULTS
    from toybwr import ToyBWR
    from toybwr.model import core_data_path
    m = ToyBWR(core_data_path(core))
    r = m.evaluate_patterns(m.reference_pattern)
    fit = make_fitness(DEFAULTS["fom"], m)
    o = fit(m, r)
    w = window(m)
    r_end = dict(r, L_efpd=np.full_like(r["L_efpd"], w))       # cycle length at the window end, all else equal
    o_end = fit(m, r_end)
    step = m.dE * m.efpd_per_gwdt
    past = float(r["L_efpd"][0]) - w
    return dict(identifier=m.version, F_ref=float(o["F_ref"][0]), L_efpd=float(r["L_efpd"][0]),
                L_extrapolated=bool(r["L_extrapolated"][0]), L_extrap_efpd=float(r["L_extrap_efpd"][0]),
                window_efpd=w, past_efpd=past, step_efpd=step, past_steps=past / step,
                F_ref_window_end=float(o_end["F_ref"][0]),
                f_eoc=float(o["f_eoc"][0]), f_eoc_window_end=float(o_end["f_eoc"][0]))


def main(wt, core, out, workers=2):
    """Run every seed of the core's 12 folders and write the record."""
    files = []
    for od in sorted(glob.glob(os.path.join(wt, "results", "gatool", str(core), "*"))):
        ks = sorted(int(re.fullmatch(r"run_seed(\d+)\.json", os.path.basename(p)).group(1))
                    for p in glob.glob(os.path.join(od, "run_seed*.json")))
        files += [os.path.join(od, f"run_seed{k}.json") for k in ks]
    with get_context("spawn").Pool(workers) as pool:
        rows = []
        for i, r in enumerate(pool.imap(one, [(wt, p) for p in files])):
            rows.append(r)
            print(f"{i + 1}/{len(files)} {r['variant']} seed {r['seed']}: valid {r['p1_valid']} consistent "
                  f"{r['consistent']} dF {r['dF']:+.4f} dEFPD {r['dEFPD']:+.2f} settled {r['settled']}", flush=True)
    rec = dict(core=core, worktree=wt, reference=reference_pattern(wt, core), rows=rows)
    with open(out, "w") as f:
        json.dump(rec, f, indent=1)


if __name__ == "__main__":
    for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):   # one BLAS thread (F-0063)
        os.environ.setdefault(_v, "1")
    main(sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 2)
```

### 6.4 Why the CP genome rebuild changed in version 2 (F-0154)

This section is a record. It holds no cell that version 2 runs.

**What version 1 did.** Technical v8 Section 9.1 part 1 rebuilt the CP genome as `cpga.express(comp.cl, cpga.Genome(...))`. The run file stores the genome h that `express` returned during the run, and in every branch of `express`, `h.dec` is `cpga.decode(cl, h)`. When the decode and write-back iteration stops after `MAX_EXPRESS` = 10 passes without a fixed point (`express_converged` false), h is not a fixed point. Expressing it again writes back once more and can decode another map. Of the 11 CP designs on 560 and 764 with `express_converged` false, 6 then gave another F_ref and EFPD than the run file. Version 1 left those 6 out of parts 1 and 2 and marked part 1 "pass*" in five combination-core cells. In 10 of the 11, the re-expressed genome's record also differed from the stored one.

**The evidence.** Version 1's information script `s92_alt.py` (kept in `.devteam/gatool/_runs/D-0008-engineer-m4.5c/scripts/`) rebuilt the same 11 designs with `decode` and no `express`. It reproduced the stored map, the stored genome record, F_ref and EFPD exactly for all 11.

**What changed.** Technical v9 Section 9.1 part 1 adopts that rebuild (F-0154), with one more line from F-0167: `decode` does not set `converged`, which `CPGenome.report` reads, so the rebuild copies `express_converged` from the run file. These are the only changed lines of `s92.py`, apart from its docstrings and two recorded fields (`map_roundtrip`, `express_converged`). Version 1, in part:

```python
def genome(comp, rec):
    """g rebuilt from the run file's reported genome on plug-in comp (technical v8 Section 9.1 part 1)."""
    ...
    if hasattr(comp, "cl"):
        a, b = rec["config"]["fuel"]["gene"]["names"]
        return C.express(comp.cl, C.Genome(np.array(d["dr"], float), np.array(d["dth"], float),
                                           np.array(d["fresh"][a], float), np.array(d["fresh"][b], float),
                                           float(d["dmax"])))
```

Version 2:

```python
    if hasattr(comp, "cl"):
        a, b = rec["config"]["fuel"]["gene"]["names"]
        g = C.Genome(np.array(d["dr"], float), np.array(d["dth"], float), np.array(d["fresh"][a], float),
                     np.array(d["fresh"][b], float), float(d["dmax"]))
        # The stored genome is already written back by express: decode it, do not express it again (F-0154).
        g.dec = C.decode(comp.cl, g)
        # decode does not set "converged"; express adds it and CPGenome.report reads it (F-0167).
        g.dec["converged"] = bool(rec["reported"]["express_converged"])
        return g
```

**Result of the change.** I reran all 240 designs. The 234 designs that were consistent in version 1 give exactly the same row as in version 1, field for field, except that 4 of them (with `express_converged` false) now also have their genome record round trip. The 11 designs with `express_converged` false:

| Core | Combination | Seed | Version 1: consistent (ΔF_ref, ΔEFPD) | Version 1: genome record round trip | Version 2: consistent | Version 2: genome record and map round trip | Version 2: part 1 valid and equal to stored | ΔF (24 − 8) | ΔEFPD (24 − 8) | Settled |
|---|---|---|---|---|---|---|---|---|---|---|
| 560 | `cp` | 6 | yes (+0.0000, +0.00) | yes | yes | yes | yes | -0.4568 | -1.16 | no |
| 560 | `cp+af` | 7 | no (+1.1672, -6.25) | no | yes | yes | yes | +0.6310 | -3.02 | no |
| 560 | `cp+af+spe` | 9 | no (-1.6136, -8.55) | no | yes | yes | yes | -0.7297 | -2.08 | no |
| 560 | `cp+ss` | 3 | no (-22.9696, -21.57) | no | yes | yes | yes | -0.2803 | -6.13 | no |
| 764 | `cp+af+spe` | 4 | yes (+0.0000, +0.00) | no | yes | yes | yes | +0.3062 | -7.75 | no |
| 764 | `cp+af+ss+spe` | 3 | yes (+0.0000, +0.00) | no | yes | yes | yes | -1.6399 | +10.13 | no |
| 764 | `cp+spe` | 7 | no (-11.6257, -58.01) | no | yes | yes | yes | +0.7942 | -0.56 | no |
| 764 | `cp+ss` | 9 | yes (+0.0000, +0.00) | no | yes | yes | yes | -14.0393 | -9.66 | no |
| 764 | `cp+ss+spe` | 0 | no (-14.1332, +0.79) | no | yes | yes | yes | -1.2483 | -3.27 | no |
| 764 | `cp+ss+spe` | 3 | no (-19.6048, +7.92) | no | yes | yes | yes | +1.4875 | -6.23 | no |
| 764 | `cp+ss+spe` | 5 | yes (+0.0000, +0.00) | no | yes | yes | yes | -1.8248 | -3.90 | no |

Version 2's figures for these 11 equal `s92_alt.py`'s exactly (ΔF, ΔEFPD, both residuals, valid, equal to stored). None of the 11 settles, so no settled count changes.

### 6.5 Sanity check on the 240 core

The next cell is `settle240.py`. It applies `s92.py`'s settling procedure to the 240 core's `ref` and `cp` folders and compares the figures with the CPGA report's Section 3.1.

```python
# settle240.py
"""Sanity check for run_matrix (information only): s92.py's settling procedure on the 240 core's `ref` and `cp`
folders, where the CPGA report (Section 3.1) found the reference GA's best designs settled and 3 of 5 CPGA
designs settled.  Usage: python3 -I settle240.py <worktree> <out.json>.  Read only; raises on a missing file."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s92  # noqa: E402

if __name__ == "__main__":
    for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ.setdefault(_v, "1")
    wt, out = sys.argv[1], sys.argv[2]
    rows = [s92.one((wt, os.path.join(wt, "results", "gatool", "240", v, f"run_seed{k}.json")))
            for v in ("ref", "cp") for k in range(10)]
    for v in ("ref", "cp"):
        rs = [r for r in rows if r["variant"] == v]
        print(f"240 {v}: consistent {sum(r['consistent'] for r in rs)}/10, settled {sum(r['settled'] for r in rs)}/10, "
              f"max |dF| {max(abs(r['dF']) for r in rs):.4f}, max |dEFPD| {max(abs(r['dEFPD']) for r in rs):.2f}, "
              f"resid8 {min(r['resid8'] for r in rs):.3f} to {max(r['resid8'] for r in rs):.3f}")
    with open(out, "w") as f:
        json.dump(rows, f, indent=1)
```

### 6.6 Tables and verdicts

The next cell is `s92_report.py` (version 2). It prints Section 7.5: one table per part and core, the unsettled seeds, and the verdict per combination and core. A seed that failed consistency would be left out of parts 1 and 2 and listed; in version 2 there is none. Version 1's column of `s92_alt.py` figures is gone; in its place, part 1 gives the stored map round trip and the number of designs with `express_converged` false.

```python
# s92_report.py
"""Tables of S§9.2 parts 1 to 5 for run_matrix (version 2, D-0009), from s92.py's records.  Read only.

Usage:
    python3 -I s92_report.py <s92_560.json> <s92_764.json> <matrix_check.json> > s92_tables.md

Prints Markdown: per core, the reference pattern (part 4), then one table per part with one row per
combination (in the driver's block order), the unsettled seeds of part 2, and the verdict per
combination and core (S§9.2 met when parts 1, 2 and 3 pass; test plan C-1 pass rule 2).  A seed that
fails part 2's consistency check is left out of parts 1 and 2 (Section 9.1: "not reported until a finding
resolves it"); a combination with a left-out seed can pass part 1 only on the checked seeds ("pass*").
Version 2 drops version 1's s92_alt.py column: s92.py now rebuilds the CP genome as technical v9 says (F-0154).
The pass rules are technical v9 Section 9.1's with the Team Lead's rulings: every seed must pass parts 2 and 3
(F-0128 option 1); part 1 by the checker applied again (F-0136 option 2).  Raises on a malformed record.
"""
import json
import statistics as st
import sys


def sd(x):
    """Sample standard deviation (n - 1), as the summary and compare give it."""
    return st.stdev(x) if len(x) > 1 else 0.0


def main(p560, p764, pmc):
    """Print every table."""
    with open(pmc) as f:
        mc = json.load(f)
    order = [r["name"] for r in mc["blocks"]["560"]["rows"]]
    print("Combinations in the driver's block order (spec Table 2, rows 1 to 12). Seeds 0 to 9 each.\n")
    verdicts = {}
    for path in (p560, p764):
        with open(path) as f:
            rec = json.load(f)
        core, ref = rec["core"], rec["reference"]
        by = {v: sorted([r for r in rec["rows"] if r["variant"] == v], key=lambda r: r["seed"]) for v in order}
        assert all(len(by[v]) == 10 and [r["seed"] for r in by[v]] == list(range(10)) for v in order)
        bar = ref["F_ref"]
        print(f"## Core {core} ({ref['identifier']})\n")
        bins = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 6)]
        b = next((f"{lo} to {hi}" for lo, hi in bins if lo <= ref["past_steps"] < hi), "beyond 6")
        print("**Part 4, reference pattern.** F_ref {:.4f}; L_efpd {:.2f} EFPD; L_extrapolated {}; window_efpd {:.2f} "
              "EFPD; past the window {:.2f} EFPD (toybwr L_extrap_efpd {:.2f}; difference {:.1e}) = {:.2f} steps of "
              "{:.2f} EFPD, bin {} steps. At the window end its F_ref would be {:.4f} (f_eoc {:.4f} in place of {:.4f})."
              "\n".format(bar, ref["L_efpd"], ref["L_extrapolated"], ref["window_efpd"], ref["past_efpd"],
                          ref["L_extrap_efpd"], ref["past_efpd"] - ref["L_extrap_efpd"], ref["past_steps"],
                          ref["step_efpd"], b, ref["F_ref_window_end"], ref["f_eoc_window_end"], ref["f_eoc"]))
        # part 1
        print("**Part 1, decoder rules in every cycle** (checker applied again through `report(g)` at the run's "
              "`ga.n_cycles` = 8; pass: `invalid_reasons` empty for all 10 seeds; the record must equal the stored "
              "`valid` and `invalid_reasons`).\n")
        print("| Combination | seeds checked | valid | equal to stored | left out (inconsistent) | "
              "genome record round trip | stored map round trip (CP) | decode not converged (`express_converged` "
              "false) | valid over 24 cycles (information) | Part 1 |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        p1 = {}
        for v in order:
            rs = [r for r in by[v] if r["consistent"]]
            out = [r for r in by[v] if not r["consistent"]]
            nv = sum(not r["p1_invalid"] and r["p1_valid"] for r in rs)
            ne = sum(r["p1_equal_stored"] for r in rs)
            # a left-out seed keeps the combination from a full pass (marked *)
            p1[v] = nv == len(rs) and ne == len(rs)
            tag = ("pass" if not out else "pass*") if p1[v] else "FAIL"
            cp = "cp" in v.split("+")
            print(f"| `{v}` | {len(rs)} | {nv} | {ne} | {', '.join(str(r['seed']) for r in out) or '-'} | "
                  f"{sum(r['genome_roundtrip'] for r in by[v])} | "
                  f"{sum(r['map_roundtrip'] for r in by[v]) if cp else '-'} | "
                  f"{sum(r['express_converged'] is False for r in by[v]) if cp else '-'} | "
                  f"{sum(not r['p1_24_invalid'] for r in by[v])} | {tag} |")
        bad = [(v, r["seed"], r["p1_invalid"]) for v in order for r in by[v] if r["p1_invalid"]]
        print("\nInvalid designs: " + ("none." if not bad else "; ".join(f"`{v}` seed {s}: {w}" for v, s, w in bad))
              + "\n")
        # part 2
        print("**Part 2, 24-cycle settling test** (settled: \\|ΔF\\| < 0.01 and \\|ΔEFPD\\| < 2 EFPD; ΔF = F_ref(24) − "
              "F_ref(8), ΔEFPD = EFPD(24) − EFPD(8); residual = `resid_max`, GWd/t; consistency = the 8-cycle "
              "evaluation gives the run file's F_ref and EFPD exactly).\n")
        print("| Combination | consistent (n of 10) | settled (of the consistent) | largest \\|ΔF\\| | "
              "largest \\|ΔEFPD\\| | largest residual at 8 | largest residual at 24 | Part 2 |")
        print("|---|---|---|---|---|---|---|---|")
        p2 = {}
        for v in order:
            rs = [r for r in by[v] if r["consistent"]]
            nc, ns = len(rs), sum(r["settled"] for r in rs)
            p2[v] = nc == 10 and ns == 10
            print(f"| `{v}` | {nc} | {ns} | {max(abs(r['dF']) for r in rs):.4f} | {max(abs(r['dEFPD']) for r in rs):.2f}"
                  f" | {max(r['resid8'] for r in rs):.4f} | {max(r['resid24'] for r in rs):.4f} | "
                  f"{'pass' if p2[v] else 'FAIL'} |")
        cons = max(max(abs(r["cons_dF"]), abs(r["cons_dEFPD"])) for v in order for r in by[v] if r["consistent"])
        bad = [r for v in order for r in by[v] if not r["consistent"]]
        print(f"\nConsistent designs: {120 - len(bad)} of 120, each with F_ref and EFPD equal to the run file's "
              f"exactly (largest difference {cons:.1e}). Inconsistent (left out): "
              + ("; ".join(f"`{r['variant']}` seed {r['seed']} (F_ref {r['cons_dF']:+.4f}, EFPD {r['cons_dEFPD']:+.2f})"
                           for r in bad) or "none") + ".\n")
        print("Unsettled seeds (x8 / x24: cycle length extrapolated at 8 / 24 cycles; rows marked \"left out\" are "
              "inconsistent seeds, with no figures):\n")
        print("| Combination | Seed | ΔF | ΔEFPD | residual at 8 | residual at 24 | F_ref(8) | F_ref(24) | EFPD(8) | "
              "EFPD(24) | extrapolated |")
        print("|---|---|---|---|---|---|---|---|---|---|---|")
        for v in order:
            for r in by[v]:
                if not r["consistent"]:
                    print(f"| `{v}` | {r['seed']} left out | - | - | - | - | - | - | - | - | - |")
                elif not r["settled"]:
                    mark = " ".join(m for m, x in (("x8", r["ext8"]), ("x24", r["ext24"])) if x) or "-"
                    print(f"| `{v}` | {r['seed']} | {r['dF']:+.4f} | {r['dEFPD']:+.2f} | {r['resid8']:.4f} | "
                          f"{r['resid24']:.4f} | {r['F8']:.4f} | {r['F24']:.4f} | {r['E8']:.1f} | {r['E24']:.1f} | {mark} |")
        # part 3
        print(f"\n**Part 3, best F_ref above the reference pattern** (bar {bar:.4f}; best F_ref = the history's "
              "`F_ref_of_best` at generation 75, S-Table 17's quantity; pass: every seed strictly above).\n")
        print("| Combination | mean best F_ref | SD | mean margin | lowest seed's margin | seeds above (n of 10) | "
              "Part 3 | seeds above with `best_F_ref` (information) |")
        print("|---|---|---|---|---|---|---|---|")
        p3 = {}
        for v in order:
            x = [r["best_last"] for r in by[v]]
            y = [r["maxpop_last"] for r in by[v]]
            n_above = sum(a > bar for a in x)
            p3[v] = n_above == 10
            print(f"| `{v}` | {st.mean(x):.4f} | {sd(x):.4f} | {st.mean(x) - bar:+.4f} | {min(x) - bar:+.4f} | "
                  f"{n_above} | {'pass' if p3[v] else 'FAIL'} | {sum(a > bar for a in y)} |")
        # part 4 per combination
        end = ref["F_ref_window_end"]
        print(f"\n**Part 4, per combination** (reported designs with `efpd_extrapolated` true, recounted from the run "
              f"files, and the same flag recomputed at 8 and 24 cycles; for each combination that fails part 3, the "
              f"reference pattern's F_ref at the window end, {end:.4f}, and whether the mean and the lowest best "
              f"F_ref clear it: an explanation, not a pass).\n")
        print("| Combination | extrapolated (stored flag) | at 8 cycles | at 24 cycles | fails part 3 | "
              "mean clears window-end F_ref | lowest clears it |")
        print("|---|---|---|---|---|---|---|")
        for v in order:
            rs = by[v]
            x = [r["best_last"] for r in rs]
            line = (f"| `{v}` | {sum(r['ext_stored'] for r in rs)} of 10 | {sum(r['ext8'] for r in rs)} | "
                    f"{sum(r['ext24'] for r in rs)} | ")
            if p3[v]:
                line += "no | - | - |"
            else:
                line += (f"yes | {'yes' if st.mean(x) > end else 'no'} ({st.mean(x) - end:+.4f}) | "
                         f"{'yes' if min(x) > end else 'no'} ({min(x) - end:+.4f}) |")
            print(line)
        # part 5
        print("\n**Part 5, improvement on generation 0** (per seed: best F_ref at generation 75 minus best F_ref at "
              "generation 0, `F_ref_of_best`; a report, not a pass criterion).\n")
        print("| Combination | mean best F_ref, gen 0 | mean best F_ref, gen 75 | mean improvement | SD | "
              "negative (seeds) |")
        print("|---|---|---|---|---|---|")
        for v in order:
            rs = by[v]
            assert all(r["first_gen"] == 0 and r["last_gen"] == 75 for r in rs)
            imp = [r["best_last"] - r["best_0"] for r in rs]
            neg = [r["seed"] for r, d in zip(rs, imp) if d < 0]
            print(f"| `{v}` | {st.mean(r['best_0'] for r in rs):.4f} | {st.mean(r['best_last'] for r in rs):.4f} | "
                  f"{st.mean(imp):+.4f} | {sd(imp):.4f} | {', '.join(map(str, neg)) or 'none'} |")
        verdicts[core] = {v: (p1[v], p2[v], p3[v]) for v in order}
        print()
    print("## S§9.2 verdict per combination and core\n")
    print("| Combination | 560: part 1 | part 2 | part 3 | S§9.2 | 764: part 1 | part 2 | part 3 | S§9.2 |")
    print("|---|---|---|---|---|---|---|---|---|")
    w = lambda ok: "pass" if ok else "FAIL"
    for v in order:
        cells = []
        for core in (560, 764):
            a, b, c = verdicts[core][v]
            cells += [w(a), w(b), w(c), "met" if a and b and c else "not met"]
        print(f"| `{v}` | " + " | ".join(cells) + " |")


if __name__ == "__main__":
    main(*sys.argv[1:4])
```

### 6.7 Compare tables

The next cell runs `gatool compare` once per block from the worktree root, with the configurations in the driver's block order and `--out` into the block's folder (`comparison/`). The labels are the folder names.

```bash
cd /home/user/gatool-proto/m4.5-wt
for b in 240 240-demo 560 764; do
  args=$(python3 -I -c "import sys; sys.path[:0] = ['.', 'benchmarks']; import gatool_matrix as D; core, items = D.block_configs('$b'); print(' '.join(f'{n}=results/gatool/$b/{n}' for n, _ in items))")
  OMP_NUM_THREADS=1 python3 -m gatool compare $args --out results/gatool/$b/comparison
done
```

## 7. Results

### 7.1 Headline

- **C-1.0 passes.** 410 run files, all complete, seeds 0 to 9 in each of the 41 folders. Every file carries `git_commit` 73bf5bc with no `-dirty`, its core's frozen identifier, the expected configuration hash, and a `window_efpd` equal to the data file's 684.7826 EFPD (7 steps on all three cores). No error or temporary file. Each block, and so each compare table, has one identifier. Every `summary.json` covers seeds 0 to 9, and its extrapolated count equals the run files' count.
- **S§9.2 on 560 and 764: not met for any of the 24 combination-core cells.** Part 1 passes everywhere, on all 10 seeds: no invalid design, and every re-applied record equals the stored one. Part 2 fails for all 12 combinations on both cores: 4 of 120 designs settle on 560, and 0 of 120 on 764. Part 3 fails for all 12 combinations on 560 and for `af` and `cp+af` on 764.
- **All 240 designs are consistent** (version 2). With the CP genome rebuilt as technical v9 Section 9.1 says, every design's 8-cycle re-evaluation gives the run file's F_ref and EFPD exactly. The 6 designs that version 1 left out (F-0154) are valid and unsettled. No verdict changes.
- **Findings:** F-0154 (version 1's consistency failures, the Section 9.1 rebuild; answered by technical v9); F-0155 and F-0156 (part 2 on 560 and on 764); F-0157 and F-0158 (part 3 on 560 and on 764).

### 7.2 C-1.0: completeness, commit, identifier, window and extrapolation counts (all four blocks)

`matrix_check.py` output summary. "W4 files" and "wave seed lists" are recorded for F-0141 only. They are the driver's waves, not a property of the 10-seed result (assumption 1).

| Block | Configuration | Run files | Complete (seeds 0 to 9) | Commit 73bf5bc, frozen identifier, hash, window, history | Extrapolated (run files) | Summary count | W4 files | Wave seed lists | Minutes per seed, mean (range) |
|---|---|---|---|---|---|---|---|---|---|
| 240 | `ref` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 1.14 (1.08 to 1.19) |
| 240 | `cp` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 1.59 (1.49 to 1.66) |
| 240 | `af` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 1.17 (1.11 to 1.22) |
| 240 | `ss` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 1.04 (0.94 to 1.13) |
| 240 | `cp+spe` | 10 | 10 | all pass | 7 of 10 | 7 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 1.84 (1.78 to 1.94) |
| 240 | `cp+af` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 1.67 (1.62 to 1.71) |
| 240 | `cp+ss` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 1.61 (1.48 to 1.69) |
| 240 | `af+ss` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 1.07 (0.94 to 1.13) |
| 240 | `cp+af+ss` | 10 | 10 | all pass | 1 of 10 | 1 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 1.53 (1.33 to 1.73) |
| 240 | `cp+af+spe` | 10 | 10 | all pass | 9 of 10 | 9 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 1.87 (1.82 to 1.94) |
| 240 | `cp+ss+spe` | 10 | 10 | all pass | 9 of 10 | 9 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 1.81 (1.55 to 2.15) |
| 240 | `cp+af+ss+spe` | 10 | 10 | all pass | 10 of 10 | 10 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 1.83 (1.67 to 1.97) |
| 240-demo | `cp+ss+spe_pbpr-worst` | 10 | 10 | all pass | 10 of 10 | 10 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 1.70 (1.40 to 1.84) |
| 240-demo | `cp+ss+spe_fresh-first` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 1.39 (1.27 to 1.51) |
| 240-demo | `cp+ss+spe_top-k-elite-3` | 10 | 10 | all pass | 9 of 10 | 9 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 1.66 (1.44 to 1.86) |
| 240-demo | `ref_heuristics-off` | 10 | 10 | all pass | 10 of 10 | 10 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 1.56 (1.41 to 1.71) |
| 240-demo | `cp_heuristics-off` | 10 | 10 | all pass | 6 of 10 | 6 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 1.85 (1.71 to 1.99) |
| 560 | `ref` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 9.76 (9.30 to 10.15) |
| 560 | `cp` | 10 | 10 | all pass | 1 of 10 | 1 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 10.16 (10.06 to 10.31) |
| 560 | `af` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 9.79 (9.33 to 10.26) |
| 560 | `ss` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 7.88 (7.03 to 9.19) |
| 560 | `cp+spe` | 10 | 10 | all pass | 10 of 10 | 10 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 11.79 (11.29 to 12.17) |
| 560 | `cp+af` | 10 | 10 | all pass | 2 of 10 | 2 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 10.67 (10.49 to 10.82) |
| 560 | `cp+ss` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 10.85 (10.04 to 11.35) |
| 560 | `af+ss` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 7.55 (6.50 to 8.29) |
| 560 | `cp+af+ss` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 10.03 (9.48 to 10.67) |
| 560 | `cp+af+spe` | 10 | 10 | all pass | 10 of 10 | 10 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 9.99 (9.64 to 10.33) |
| 560 | `cp+ss+spe` | 10 | 10 | all pass | 10 of 10 | 10 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 9.77 (9.37 to 10.19) |
| 560 | `cp+af+ss+spe` | 10 | 10 | all pass | 10 of 10 | 10 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 9.91 (9.37 to 10.27) |
| 764 | `ref` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 17.75 (16.87 to 18.34) |
| 764 | `cp` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 18.12 (17.81 to 18.55) |
| 764 | `af` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 17.57 (16.59 to 18.70) |
| 764 | `ss` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 15.02 (13.34 to 16.61) |
| 764 | `cp+spe` | 10 | 10 | all pass | 10 of 10 | 10 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 20.16 (19.38 to 20.72) |
| 764 | `cp+af` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 18.68 (18.33 to 19.00) |
| 764 | `cp+ss` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 17.47 (17.11 to 17.92) |
| 764 | `af+ss` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 13.90 (12.77 to 14.96) |
| 764 | `cp+af+ss` | 10 | 10 | all pass | 0 of 10 | 0 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 17.57 (17.07 to 18.09) |
| 764 | `cp+af+spe` | 10 | 10 | all pass | 10 of 10 | 10 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 20.12 (18.80 to 20.97) |
| 764 | `cp+ss+spe` | 10 | 10 | all pass | 10 of 10 | 10 of 10 | 10 | [0,1,2,3] [4,5,6,7] [8,9] | 21.07 (19.69 to 22.56) |
| 764 | `cp+af+ss+spe` | 10 | 10 | all pass | 10 of 10 | 10 of 10 | 10 | [0,1] [2,3,4,5] [6,7,8,9] | 21.65 (20.33 to 22.66) |

**Identifiers (one per table):** 240 and 240-demo `bwr-toy-2.2.0+data.ad4809074f80`; 560 `bwr-toy-2.2.0+data.dcbc85aa4eff`; 764 `bwr-toy-2.2.0+data.8493e4f321f0`. These are the frozen identifiers of BN-M4.4.

**Extrapolation counts per configuration** (reported designs with `efpd_extrapolated` true, of 10) are the "Extrapolated" column above. Every `spe` combination has extrapolated reported designs on every core: 7 to 10 on 240, and 10 on 560 and 764. Without `spe`, at most 2 of 10 do (`cp+af` on 560). The 240-demo block: `pbpr-worst` 10, `fresh-first` 0, `top-k-elite-3` 9, `ref_heuristics-off` 10, `cp_heuristics-off` 6.

### 7.3 Chunk times (BN-M4.5)

| Block | Chunks | Chunk wall time, total | Longest chunk that ended on its own | Seeds |
|---|---|---|---|---|
| 240 | 1 | 48 min | 48.4 min | 120 |
| 240-demo | 1 | 23 min | 22.9 min | 50 |
| 560 | 4 (chunk 2 killed by a session restart, resumed) | 307 min | 90.2 min | 120 |
| 764 | 7 (chunk 1 killed by a machine restart, resumed) | 567 min | 90.8 min | 120 |

Every chunk that ended on its own ended within 91 minutes, under the 2-hour limit. The total is about 15.8 hours. The per-seed times per configuration (table above, from `time_s`) equal BN-M4.5's per-configuration means. On 560 and 764, each S-Table 20 row's measured mean per-seed time is 1.5 to 2.2 times the midpoint of that row's estimate as spec revision 3 Table 20 prints it (cell `ratio_s.py` below; F-0230; first raised as F-0153 at M4.5b).

**S-Table 20 against the measured times (F-0153; technical v9 Section 11 row).** The 560 and 764 columns of S-Table 20 are the spec's estimates. Beside them are the measured per-seed mean and range of the M4.5 runs, with 4 seeds running at once on 4 cores. From version 4, the cell `times_s.py` below computes them from each run file's `time_s` in seconds and rounds once, at the end (F-0222). Version 3's 240 lower bounds came from Section 7.2's minute figures after rounding, and were 1 s low (56 and 89 s). The spec's words are unchanged.

| S-Table 20 row (configurations) | 240: S-Table 20 (measured) | 240: M4.5 mean (range) | 560: S-Table 20 estimate | 560: M4.5 mean (range) | 764: S-Table 20 estimate | 764: M4.5 mean (range) |
|---|---|---|---|---|---|---|
| Reference GA, AFGA, SSGA (`ref`, `af`, `ss`) | 63–81 s | 67 s (57–73 s) | about 5 min | 9.14 min (7.03–10.26) | about 7 to 8 min | 16.78 min (13.34–18.70) |
| CPGA (`cp`) | 93–95 s | 95 s (90–100 s) | about 6 min | 10.16 min (10.06–10.31) | about 9 to 10 min | 18.12 min (17.81–18.55) |
| SPECPGA (`cp+spe`) | 118–127 s | 111 s (107–116 s) | about 8 min | 11.79 min (11.29–12.17) | about 12 to 13 min | 20.16 min (19.38–20.72) |

**Cell: S-Table 20's measured times and the seed-hours from `time_s` (version 4, F-0222).** The next cell is `times_s.py`. It reads `time_s` from every run file of the 240, 560 and 764 blocks, seeds from the file names (F-0141). For each S-Table 20 row it pools the row's configurations (30 seeds for `ref`, `af` and `ss`; 10 for `cp`; 10 for `cp+spe`), takes the mean, minimum and maximum in seconds, and rounds once, at the end. It also gives the seed-hours of the 560 and 764 blocks, and, as a check of Section 7.2, every configuration's minutes per seed from `time_s` / 60, rounded once. It ran on 2026-12-10 in the detached worktree `/home/user/gatool-proto/d0013-h1/wt-981` at 981212c (`git status --porcelain` empty before and after). The script is kept in `.devteam/gatool/_runs/D-0013-engineer-h1/scripts/`.

```python
# times_s.py
"""Cell 7.3 of run_matrix (version 4, M6.1; F-0222): measured per-seed times of S-Table 20's rows.  Read only.

Usage:
    python3 -I times_s.py <worktree at 981212c>

Reads ``time_s`` from every committed run file ``<worktree>/results/gatool/<block>/<name>/run_seed<k>.json``
of the blocks 240, 560 and 764, seeds from the file names (F-0141), and prints:
  * for each S-Table 20 row (``ref``+``af``+``ss``, 30 seeds; ``cp``, 10; ``cp+spe``, 10) and each core, the mean,
    minimum and maximum of ``time_s``, computed in seconds and rounded once, at the end: to whole seconds on
    240, and, after division by 60, to 0.01 min on 560 and 764;
  * the seed-hours of the 560 and 764 blocks (sum of ``time_s`` of their 120 run files / 3600, 0.1 h);
  * as a check of Section 7.2, the per-configuration mean, minimum and maximum in minutes of every
    configuration of the four blocks, from ``time_s`` / 60 rounded once to 0.01 min.
No model is evaluated.  Raises AssertionError if a folder lacks seeds 0 to 9, and OSError or KeyError on an
unreadable or incomplete run file.
"""
import glob
import json
import os
import re
import sys

ROWS = [("Reference GA, AFGA, SSGA", ("ref", "af", "ss")), ("CPGA", ("cp",)), ("SPECPGA", ("cp+spe",))]


def times(wt, block, name):
    """``time_s`` of seeds 0 to 9 of one folder, in seed order, seeds from the file names."""
    out = {}
    for p in glob.glob(os.path.join(wt, "results", "gatool", block, glob.escape(name), "run_seed*.json")):
        k = int(re.fullmatch(r"run_seed(\d+)\.json", os.path.basename(p)).group(1))
        with open(p) as f:
            out[k] = json.load(f)["time_s"]
    assert sorted(out) == list(range(10)), (block, name)
    return [out[k] for k in range(10)]


def main(wt):
    """Print the S-Table 20 rows, the seed-hours and the per-configuration minutes."""
    print("S-Table 20 rows: per-seed mean (min-max) of time_s, rounded once at the end\n")
    print("| Row | 240 (s) | 560 (min) | 764 (min) |")
    print("|---|---|---|---|")
    for label, names in ROWS:
        cells = []
        for block in ("240", "560", "764"):
            t = [x for n in names for x in times(wt, block, n)]
            m, lo, hi = sum(t) / len(t), min(t), max(t)
            cells.append(f"{m:.0f} s ({lo:.0f}-{hi:.0f} s)" if block == "240"
                         else f"{m / 60:.2f} min ({lo / 60:.2f}-{hi / 60:.2f})")
        print(f"| {label} ({', '.join(names)}; n = {10 * len(names)}) | " + " | ".join(cells) + " |")
    print("\nUnrounded, 240 (s):")
    for label, names in ROWS:
        t = [x for n in names for x in times(wt, "240", n)]
        print(f"  {label}: mean {sum(t) / len(t):.3f}, min {min(t):.3f}, max {max(t):.3f}")
    sys.path[:0] = [wt, os.path.join(wt, "benchmarks")]
    import gatool_matrix as D
    print("\nSeed-hours (sum of time_s / 3600):")
    for block in ("560", "764"):
        _, items = D.block_configs(block)
        print(f"  {block}: {sum(sum(times(wt, block, n)) for n, _ in items) / 3600:.1f} h")
    print("\nSection 7.2 check: minutes per seed, mean (min to max), rounded once")
    for block in ("240", "240-demo", "560", "764"):
        _, items = D.block_configs(block)
        for n, _ in items:
            t = times(wt, block, n)
            print(f"  {block:8s} {n:26s} {sum(t) / len(t) / 60:.2f} ({min(t) / 60:.2f} to {max(t) / 60:.2f})")


if __name__ == "__main__":
    main(sys.argv[1])
```

Printed output (`python3 -I times_s.py <worktree at 981212c>`):

```text
S-Table 20 rows: per-seed mean (min-max) of time_s, rounded once at the end

| Row | 240 (s) | 560 (min) | 764 (min) |
|---|---|---|---|
| Reference GA, AFGA, SSGA (ref, af, ss; n = 30) | 67 s (57-73 s) | 9.14 min (7.03-10.26) | 16.78 min (13.34-18.70) |
| CPGA (cp; n = 10) | 95 s (90-100 s) | 10.16 min (10.06-10.31) | 18.12 min (17.81-18.55) |
| SPECPGA (cp+spe; n = 10) | 111 s (107-116 s) | 11.79 min (11.29-12.17) | 20.16 min (19.38-20.72) |

Unrounded, 240 (s):
  Reference GA, AFGA, SSGA: mean 66.919, min 56.667, max 73.121
  CPGA: mean 95.298, min 89.603, max 99.787
  SPECPGA: mean 110.524, min 106.850, max 116.496

Seed-hours (sum of time_s / 3600):
  560: 19.7 h
  764: 36.5 h

Section 7.2 check: minutes per seed, mean (min to max), rounded once
  240      ref                        1.14 (1.08 to 1.19)
  240      cp                         1.59 (1.49 to 1.66)
  240      af                         1.17 (1.11 to 1.22)
  240      ss                         1.04 (0.94 to 1.13)
  240      cp+spe                     1.84 (1.78 to 1.94)
  240      cp+af                      1.67 (1.62 to 1.71)
  240      cp+ss                      1.61 (1.48 to 1.69)
  240      af+ss                      1.07 (0.94 to 1.13)
  240      cp+af+ss                   1.53 (1.33 to 1.73)
  240      cp+af+spe                  1.87 (1.82 to 1.94)
  240      cp+ss+spe                  1.81 (1.55 to 2.15)
  240      cp+af+ss+spe               1.83 (1.67 to 1.97)
  240-demo cp+ss+spe_pbpr-worst       1.70 (1.40 to 1.84)
  240-demo cp+ss+spe_fresh-first      1.39 (1.27 to 1.51)
  240-demo cp+ss+spe_top-k-elite-3    1.66 (1.44 to 1.86)
  240-demo ref_heuristics-off         1.56 (1.41 to 1.71)
  240-demo cp_heuristics-off          1.85 (1.71 to 1.99)
  560      ref                        9.76 (9.30 to 10.15)
  560      cp                         10.16 (10.06 to 10.31)
  560      af                         9.79 (9.33 to 10.26)
  560      ss                         7.88 (7.03 to 9.19)
  560      cp+spe                     11.79 (11.29 to 12.17)
  560      cp+af                      10.67 (10.49 to 10.82)
  560      cp+ss                      10.85 (10.04 to 11.35)
  560      af+ss                      7.55 (6.50 to 8.29)
  560      cp+af+ss                   10.03 (9.48 to 10.67)
  560      cp+af+spe                  9.99 (9.64 to 10.33)
  560      cp+ss+spe                  9.77 (9.37 to 10.19)
  560      cp+af+ss+spe               9.91 (9.37 to 10.27)
  764      ref                        17.75 (16.87 to 18.34)
  764      cp                         18.12 (17.81 to 18.55)
  764      af                         17.57 (16.59 to 18.70)
  764      ss                         15.02 (13.34 to 16.61)
  764      cp+spe                     20.16 (19.38 to 20.72)
  764      cp+af                      18.68 (18.33 to 19.00)
  764      cp+ss                      17.47 (17.11 to 17.92)
  764      af+ss                      13.90 (12.77 to 14.96)
  764      cp+af+ss                   17.57 (17.07 to 18.09)
  764      cp+af+spe                  20.12 (18.80 to 20.97)
  764      cp+ss+spe                  21.07 (19.69 to 22.56)
  764      cp+af+ss+spe               21.65 (20.33 to 22.66)
```

**What the cell shows.** The table above equals the cell's first table at its printed digits. Against version 3, only the two 240 lower bounds change: `ref`, `af` and `ss` 56.667 s rounds to 57 s, and `cp` 89.603 s rounds to 90 s. The 240 means (66.919 and 95.298 s), the upper bounds, the `cp+spe` row and the 560 and 764 columns are unchanged. Every per-configuration figure of Section 7.2 equals the cell's last list, and the seed-hours are 19.7 (560) and 36.5 (764), as below. In Section 7.2 the minute figures were already computed from `time_s` and rounded once, so none of them changes.

**S§10.3 item 3's computing cost, as measured.** The spec estimates the 240 runs on 560 and 764 at "about 32 hours of computing on one core, or about 8 hours on four". Measured: about 56 seed-hours (560 19.7, 764 36.5), and about 14.6 hours of 4-worker chunk wall time (560 307 min, 764 567 min).

**Cell: measured time over S-Table 20's estimate (version 5, F-0230).**  Basis: for each S-Table 20 row and each of the 560 and 764 cores, the row's measured mean per-seed time from the committed `time_s`, rounded once at the end, divided by the midpoint of the row's estimate as spec revision 3 Table 20 prints it ("about 5 min" counts as 5; "about 7 to 8 min" counts as 7.5).  The next cell is `ratio_s.py`.  It reads `time_s` as `times_s.py` does and pools each row's configurations the same way (30 seeds for `ref`, `af` and `ss`; 10 for `cp`; 10 for `cp+spe`).  It prints the six ratios at two significant digits, with the unrounded value beside each, and their minimum and maximum.  It ran on 2026-12-10 in the detached worktree `/home/user/gatool-proto/d0014-l1/wt-981` at 981212c (`git status --porcelain` empty before and after).  The script is kept in `.devteam/gatool/_runs/D-0014-engineer-l1/scripts/`.

```python
# ratio_s.py
"""Cell 7.3 of run_matrix (version 5, M6.1; F-0230): measured time over S-Table 20's estimate.  Read only.

Usage:
    python3 -I ratio_s.py <worktree at 981212c>

Basis (Team Lead's ruling, D-0014): for each S-Table 20 row (``ref``+``af``+``ss``, 30 seeds; ``cp``, 10;
``cp+spe``, 10) and each of the 560 and 764 cores, the row's measured mean per-seed time, from the committed
run files' ``time_s``, divided by the midpoint of the row's estimate as spec revision 3 (1673cee) Table 20
prints it.  A single value ("about 5") counts as itself; a range ("about 7 to 8") counts as its midpoint.
The ratio is computed unrounded and rounded once, at the end, to two significant digits.

Prints the six ratios (also unrounded, to 4 decimals) and their minimum and maximum.  No model is evaluated.
Raises AssertionError if a folder lacks seeds 0 to 9, ValueError on an estimate string it cannot read, and
OSError or KeyError on an unreadable or incomplete run file.
"""
import glob
import json
import os
import re
import sys

ROWS = [("Reference GA, AFGA, SSGA", ("ref", "af", "ss")), ("CPGA", ("cp",)), ("SPECPGA", ("cp+spe",))]
# S-Table 20's estimates in minutes, copied as spec revision 3 at 1673cee prints them (rows in ROWS order).
EST = {"560": ("about 5", "about 6", "about 8"),
       "764": ("about 7 to 8", "about 9 to 10", "about 12 to 13")}


def times(wt, block, name):
    """``time_s`` of seeds 0 to 9 of one folder, in seed order, seeds from the file names (as cell ``times_s.py``)."""
    out = {}
    for p in glob.glob(os.path.join(wt, "results", "gatool", block, glob.escape(name), "run_seed*.json")):
        k = int(re.fullmatch(r"run_seed(\d+)\.json", os.path.basename(p)).group(1))
        with open(p) as f:
            out[k] = json.load(f)["time_s"]
    assert sorted(out) == list(range(10)), (block, name)
    return [out[k] for k in range(10)]


def midpoint(text):
    """Minutes of an S-Table 20 estimate: "about a" gives a, "about a to b" gives (a + b) / 2."""
    m = re.fullmatch(r"about (\d+(?:\.\d+)?)(?: to (\d+(?:\.\d+)?))?", text)
    if not m:
        raise ValueError(text)
    a, b = float(m.group(1)), float(m.group(2) or m.group(1))
    return (a + b) / 2


def main(wt):
    """Print the six ratios, unrounded and at two significant digits, and their minimum and maximum."""
    print("Measured mean per-seed time over S-Table 20's estimate midpoint\n")
    print("| Row | Core | Measured mean (min) | Estimate | Midpoint (min) | Ratio | Unrounded |")
    print("|---|---|---|---|---|---|---|")
    ratios = []
    for i, (label, names) in enumerate(ROWS):
        for block in ("560", "764"):
            t = [x for n in names for x in times(wt, block, n)]
            mean_min = sum(t) / len(t) / 60
            mid = midpoint(EST[block][i])
            r = mean_min / mid
            ratios.append(r)
            print(f"| {label} ({', '.join(names)}) | {block} | {mean_min:.2f} | {EST[block][i]} | {mid:g} "
                  f"| {r:.2g} | {r:.4f} |")
    print(f"\nRange: {min(ratios):.2g} to {max(ratios):.2g} (unrounded {min(ratios):.4f} to {max(ratios):.4f})")


if __name__ == "__main__":
    main(sys.argv[1])
```

Printed output (`python3 -I ratio_s.py <worktree at 981212c>`):

```text
Measured mean per-seed time over S-Table 20's estimate midpoint

| Row | Core | Measured mean (min) | Estimate | Midpoint (min) | Ratio | Unrounded |
|---|---|---|---|---|---|---|
| Reference GA, AFGA, SSGA (ref, af, ss) | 560 | 9.14 | about 5 | 5 | 1.8 | 1.8286 |
| Reference GA, AFGA, SSGA (ref, af, ss) | 764 | 16.78 | about 7 to 8 | 7.5 | 2.2 | 2.2373 |
| CPGA (cp) | 560 | 10.16 | about 6 | 6 | 1.7 | 1.6932 |
| CPGA (cp) | 764 | 18.12 | about 9 to 10 | 9.5 | 1.9 | 1.9075 |
| SPECPGA (cp+spe) | 560 | 11.79 | about 8 | 8 | 1.5 | 1.4744 |
| SPECPGA (cp+spe) | 764 | 20.16 | about 12 to 13 | 12.5 | 1.6 | 1.6125 |

Range: 1.5 to 2.2 (unrounded 1.4744 to 2.2373)
```

**What the cell shows.**  Each measured mean in the cell's table equals the 560 or 764 mean of the S-Table 20 table above at its printed digits.  The six ratios run from 1.5 (`cp+spe` on 560) to 2.2 (`ref`, `af`, `ss` on 764).  No ratio lies near a rounding boundary of two significant digits (unrounded 1.4744 to 2.2373).  The old figure, 1.5 to 2.3, is BN-M4.5's, which states no basis.  It does not follow from this basis, whose upper end is 2.2.  No verdict depends on the ratio.

### 7.4 Compare tables

`python3 -m gatool compare` with `--out results/gatool/<block>/comparison` wrote `comparison.txt` and `fitness_vs_generation.png` for each of the four blocks (exit 0 each), with the per-configuration count "Reported designs with a cycle length extrapolated past the depletion window" and an `[x]` per extrapolated seed. Its counts equal the "Extrapolated" column above. Its "Mean best F_ref by generation" at generations 0 and 75 equals part 5's means below (for example, 560 `ref`: 744.725 and 779.630). The compare tables also show that on 560 and 764 every reported design of every combination exceeds the PBPR limit (10 of 10 in each row). That is a result for the report, not an S§9.2 criterion.

### 7.5 S§9.2 parts 1 to 5 on 560 and 764 (`s92_report.py` output)

Version 2: all 240 designs are reported, and part 1 is "pass" on all 10 seeds wherever it holds. Against version 1, the figures change only where the 6 designs left out by F-0154 now enter: part 1's counts, part 2's consistent counts (now 10 of 10 everywhere), two table maxima (560 `cp+af` largest \|ΔEFPD\| 2.99 to 3.02; 764 `cp+ss+spe` largest residual at 8 cycles 1.7678 to 2.7838), and the 6 unsettled-seed rows, which now carry their own figures.

Combinations in the driver's block order (spec Table 2, rows 1 to 12). Seeds 0 to 9 each.

#### Core 560 (bwr-toy-2.2.0+data.dcbc85aa4eff)

**Part 4, reference pattern.** F_ref 781.9015; L_efpd 1081.68 EFPD; L_extrapolated True; window_efpd 684.78 EFPD; past the window 396.90 EFPD (toybwr L_extrap_efpd 396.90; difference 5.7e-14) = 4.06 steps of 97.83 EFPD, bin 4 to 6 steps. At the window end its F_ref would be 781.2613 (f_eoc 1.1045 in place of 1.7447).

**Part 1, decoder rules in every cycle** (checker applied again through `report(g)` at the run's `ga.n_cycles` = 8; pass: `invalid_reasons` empty for all 10 seeds; the record must equal the stored `valid` and `invalid_reasons`).

| Combination | seeds checked | valid | equal to stored | left out (inconsistent) | genome record round trip | stored map round trip (CP) | decode not converged (`express_converged` false) | valid over 24 cycles (information) | Part 1 |
|---|---|---|---|---|---|---|---|---|---|
| `ref` | 10 | 10 | 10 | - | 10 | - | - | 10 | pass |
| `cp` | 10 | 10 | 10 | - | 10 | 10 | 1 | 10 | pass |
| `af` | 10 | 10 | 10 | - | 10 | - | - | 10 | pass |
| `ss` | 10 | 10 | 10 | - | 10 | - | - | 10 | pass |
| `cp+spe` | 10 | 10 | 10 | - | 10 | 10 | 0 | 10 | pass |
| `cp+af` | 10 | 10 | 10 | - | 10 | 10 | 1 | 10 | pass |
| `cp+ss` | 10 | 10 | 10 | - | 10 | 10 | 1 | 10 | pass |
| `af+ss` | 10 | 10 | 10 | - | 10 | - | - | 10 | pass |
| `cp+af+ss` | 10 | 10 | 10 | - | 10 | 10 | 0 | 10 | pass |
| `cp+af+spe` | 10 | 10 | 10 | - | 10 | 10 | 1 | 10 | pass |
| `cp+ss+spe` | 10 | 10 | 10 | - | 10 | 10 | 0 | 10 | pass |
| `cp+af+ss+spe` | 10 | 10 | 10 | - | 10 | 10 | 0 | 10 | pass |

Invalid designs: none.

**Part 2, 24-cycle settling test** (settled: \|ΔF\| < 0.01 and \|ΔEFPD\| < 2 EFPD; ΔF = F_ref(24) − F_ref(8), ΔEFPD = EFPD(24) − EFPD(8); residual = `resid_max`, GWd/t; consistency = the 8-cycle evaluation gives the run file's F_ref and EFPD exactly).

| Combination | consistent (n of 10) | settled (of the consistent) | largest \|ΔF\| | largest \|ΔEFPD\| | largest residual at 8 | largest residual at 24 | Part 2 |
|---|---|---|---|---|---|---|---|
| `ref` | 10 | 1 | 5.3883 | 1.59 | 2.8096 | 3.6518 | FAIL |
| `cp` | 10 | 0 | 1.4230 | 4.29 | 2.9330 | 0.0000 | FAIL |
| `af` | 10 | 0 | 13.7843 | 11.19 | 3.6487 | 3.8641 | FAIL |
| `ss` | 10 | 2 | 52.2443 | 23.24 | 5.9482 | 5.9341 | FAIL |
| `cp+spe` | 10 | 0 | 1.6437 | 18.53 | 1.0308 | 0.0003 | FAIL |
| `cp+af` | 10 | 0 | 2.3807 | 3.02 | 2.7140 | 0.0000 | FAIL |
| `cp+ss` | 10 | 0 | 6.9232 | 13.60 | 2.3367 | 0.0005 | FAIL |
| `af+ss` | 10 | 0 | 13.5585 | 3.82 | 5.4600 | 3.8081 | FAIL |
| `cp+af+ss` | 10 | 0 | 8.2186 | 17.24 | 3.5404 | 0.0001 | FAIL |
| `cp+af+spe` | 10 | 1 | 1.2499 | 14.08 | 1.3357 | 0.0002 | FAIL |
| `cp+ss+spe` | 10 | 0 | 3.5653 | 11.80 | 1.3914 | 0.0001 | FAIL |
| `cp+af+ss+spe` | 10 | 0 | 1.8982 | 6.47 | 1.2577 | 0.0001 | FAIL |

Consistent designs: 120 of 120, each with F_ref and EFPD equal to the run file's exactly (largest difference 0.0e+00). Inconsistent (left out): none.

Unsettled seeds (x8 / x24: cycle length extrapolated at 8 / 24 cycles; rows marked "left out" are inconsistent seeds, with no figures):

| Combination | Seed | ΔF | ΔEFPD | residual at 8 | residual at 24 | F_ref(8) | F_ref(24) | EFPD(8) | EFPD(24) | extrapolated |
|---|---|---|---|---|---|---|---|---|---|---|
| `ref` | 0 | -0.2429 | -1.10 | 0.3555 | 0.0039 | 788.9647 | 788.7218 | 454.0 | 452.9 | - |
| `ref` | 1 | +0.0737 | -0.09 | 0.0956 | 0.0000 | 775.2925 | 775.3663 | 472.3 | 472.2 | - |
| `ref` | 2 | -3.0105 | +1.15 | 0.2600 | 0.5382 | 782.9542 | 779.9437 | 445.0 | 446.2 | - |
| `ref` | 4 | +1.0491 | -1.59 | 1.5922 | 1.0269 | 775.6097 | 776.6588 | 435.6 | 434.0 | - |
| `ref` | 5 | +0.0904 | -0.24 | 0.1639 | 0.0732 | 778.2510 | 778.3413 | 461.9 | 461.7 | - |
| `ref` | 6 | -0.0245 | -0.08 | 1.5394 | 1.5268 | 778.2660 | 778.2415 | 445.5 | 445.4 | - |
| `ref` | 7 | +0.4686 | +0.16 | 2.8096 | 3.6518 | 775.4748 | 775.9435 | 519.2 | 519.3 | - |
| `ref` | 8 | +0.0227 | -0.08 | 0.0786 | 0.0000 | 777.0822 | 777.1049 | 443.8 | 443.7 | - |
| `ref` | 9 | -5.3883 | -1.43 | 0.4947 | 1.4880 | 778.2569 | 772.8687 | 470.1 | 468.7 | - |
| `cp` | 0 | +0.5430 | -2.22 | 2.5111 | 0.0000 | 766.5953 | 767.1383 | 536.2 | 534.0 | - |
| `cp` | 1 | -0.8026 | -2.50 | 2.2431 | 0.0000 | 757.2470 | 756.4444 | 537.0 | 534.5 | - |
| `cp` | 2 | +0.4947 | -3.12 | 1.4020 | 0.0000 | 766.7439 | 767.2386 | 466.1 | 462.9 | - |
| `cp` | 3 | +0.2655 | -4.29 | 2.9330 | 0.0000 | 757.6599 | 757.9254 | 539.4 | 535.1 | - |
| `cp` | 4 | +0.3128 | -2.04 | 0.8557 | 0.0000 | 764.8792 | 765.1920 | 512.8 | 510.7 | - |
| `cp` | 5 | -0.1142 | -2.94 | 0.2714 | 0.0000 | 763.4227 | 763.3085 | 880.5 | 877.6 | x8 x24 |
| `cp` | 6 | -0.4568 | -1.16 | 1.7144 | 0.0000 | 769.0094 | 768.5526 | 434.5 | 433.4 | - |
| `cp` | 7 | +0.3474 | -1.88 | 1.5263 | 0.0000 | 766.9389 | 767.2864 | 526.0 | 524.1 | - |
| `cp` | 8 | +1.4230 | -3.37 | 1.5036 | 0.0000 | 765.0178 | 766.4409 | 473.2 | 469.8 | - |
| `cp` | 9 | +0.0988 | -2.91 | 1.3867 | 0.0000 | 771.2485 | 771.3474 | 534.5 | 531.6 | - |
| `af` | 0 | +0.0137 | -0.11 | 0.0910 | 0.0000 | 785.9693 | 785.9830 | 455.3 | 455.2 | - |
| `af` | 1 | -0.1125 | -0.07 | 0.3866 | 0.0000 | 787.9702 | 787.8577 | 443.4 | 443.3 | - |
| `af` | 2 | +0.2080 | -0.11 | 0.2899 | 0.0000 | 767.2410 | 767.4490 | 456.2 | 456.1 | - |
| `af` | 3 | -3.5398 | +11.19 | 1.6081 | 0.0000 | 785.5372 | 781.9973 | 446.7 | 457.9 | - |
| `af` | 4 | -3.1617 | +1.64 | 0.4907 | 0.0001 | 775.1179 | 771.9562 | 527.7 | 529.4 | - |
| `af` | 5 | +0.0715 | +2.30 | 3.1281 | 0.6256 | 778.5755 | 778.6469 | 447.4 | 449.7 | - |
| `af` | 6 | -13.7843 | -5.85 | 1.4007 | 0.1687 | 786.4696 | 772.6853 | 427.8 | 422.0 | - |
| `af` | 7 | -4.6568 | -3.82 | 3.6487 | 3.8641 | 777.3717 | 772.7149 | 522.2 | 518.4 | - |
| `af` | 8 | -0.1854 | -0.11 | 0.4446 | 0.2193 | 771.0268 | 770.8415 | 455.2 | 455.1 | - |
| `af` | 9 | -0.0678 | +0.08 | 0.1427 | 0.0000 | 783.6233 | 783.5555 | 449.5 | 449.6 | - |
| `ss` | 0 | -16.1085 | -23.24 | 3.5972 | 0.0003 | 745.1450 | 729.0364 | 528.9 | 505.6 | - |
| `ss` | 1 | -0.0783 | -0.08 | 0.0839 | 0.0000 | 785.4504 | 785.3721 | 470.1 | 470.0 | - |
| `ss` | 2 | -0.0772 | -0.70 | 1.2751 | 0.0001 | 787.2750 | 787.1978 | 434.3 | 433.6 | - |
| `ss` | 3 | -52.2443 | +19.81 | 1.9826 | 2.9129 | 788.3407 | 736.0963 | 469.9 | 489.7 | - |
| `ss` | 6 | -0.2303 | +0.00 | 1.4569 | 1.3216 | 788.8855 | 788.6552 | 441.8 | 441.8 | - |
| `ss` | 7 | -32.8867 | +7.83 | 5.1189 | 2.3182 | 792.7579 | 759.8712 | 527.0 | 534.8 | - |
| `ss` | 8 | -0.3004 | -0.09 | 3.7445 | 3.7264 | 782.1519 | 781.8515 | 463.8 | 463.7 | - |
| `ss` | 9 | -10.1953 | +1.46 | 1.9587 | 1.7848 | 787.0950 | 776.8996 | 448.2 | 449.6 | - |
| `cp+spe` | 0 | -1.6437 | -18.53 | 1.0308 | 0.0003 | 777.9874 | 776.3437 | 969.1 | 950.6 | x8 x24 |
| `cp+spe` | 1 | -0.5708 | -5.37 | 0.7759 | 0.0000 | 782.6172 | 782.0464 | 1134.5 | 1129.1 | x8 x24 |
| `cp+spe` | 2 | +0.1114 | -2.70 | 0.9446 | 0.0000 | 780.7256 | 780.8370 | 1257.1 | 1254.4 | x8 x24 |
| `cp+spe` | 3 | +0.0304 | +0.16 | 0.1827 | 0.0000 | 784.8941 | 784.9245 | 1166.2 | 1166.3 | x8 x24 |
| `cp+spe` | 4 | -0.0985 | -1.96 | 0.6543 | 0.0000 | 773.1076 | 773.0090 | 1131.4 | 1129.4 | x8 x24 |
| `cp+spe` | 5 | -0.3787 | -11.10 | 0.8785 | 0.0001 | 777.8136 | 777.4349 | 1168.0 | 1156.9 | x8 x24 |
| `cp+spe` | 6 | -0.4568 | -9.08 | 0.8715 | 0.0000 | 781.1920 | 780.7352 | 1106.3 | 1097.3 | x8 x24 |
| `cp+spe` | 7 | -0.5839 | -2.58 | 0.3719 | 0.0000 | 779.5733 | 778.9894 | 1210.3 | 1207.7 | x8 x24 |
| `cp+spe` | 8 | -0.1119 | -12.70 | 0.6222 | 0.0000 | 779.9237 | 779.8117 | 1152.6 | 1139.9 | x8 x24 |
| `cp+spe` | 9 | -0.0285 | -0.45 | 0.2911 | 0.0000 | 780.1457 | 780.1172 | 1180.1 | 1179.7 | x8 x24 |
| `cp+af` | 0 | +0.6503 | -2.53 | 1.2853 | 0.0000 | 759.0118 | 759.6620 | 517.8 | 515.3 | - |
| `cp+af` | 1 | -0.1161 | -1.45 | 1.0376 | 0.0000 | 763.2716 | 763.1554 | 470.5 | 469.1 | - |
| `cp+af` | 2 | -2.3807 | -1.92 | 2.7140 | 0.0000 | 771.2582 | 768.8774 | 445.9 | 444.0 | - |
| `cp+af` | 3 | +0.0290 | -2.43 | 1.4697 | 0.0000 | 755.3017 | 755.3306 | 521.9 | 519.4 | - |
| `cp+af` | 4 | +0.0398 | -1.77 | 0.1985 | 0.0000 | 775.9153 | 775.9551 | 1080.0 | 1078.3 | x8 x24 |
| `cp+af` | 5 | -0.1073 | -1.00 | 0.2140 | 0.0000 | 765.8439 | 765.7366 | 913.6 | 912.6 | x8 x24 |
| `cp+af` | 6 | +0.0957 | -2.93 | 2.0635 | 0.0000 | 765.6087 | 765.7045 | 455.1 | 452.2 | - |
| `cp+af` | 7 | +0.6310 | -3.02 | 2.3807 | 0.0000 | 763.2836 | 763.9146 | 551.3 | 548.3 | - |
| `cp+af` | 8 | +0.4633 | -2.99 | 1.5359 | 0.0000 | 763.8550 | 764.3183 | 455.3 | 452.3 | - |
| `cp+af` | 9 | +0.1459 | -0.96 | 0.5866 | 0.0000 | 769.2056 | 769.3516 | 505.2 | 504.2 | - |
| `cp+ss` | 0 | +3.1131 | -3.79 | 1.9408 | 0.0000 | 759.1000 | 762.2131 | 552.9 | 549.2 | - |
| `cp+ss` | 1 | -1.3753 | -4.85 | 2.3367 | 0.0001 | 726.6659 | 725.2906 | 654.9 | 650.0 | - |
| `cp+ss` | 2 | -0.6691 | -6.34 | 2.1486 | 0.0000 | 731.5084 | 730.8393 | 637.6 | 631.2 | - |
| `cp+ss` | 3 | -0.2803 | -6.13 | 2.2721 | 0.0000 | 749.6095 | 749.3291 | 556.7 | 550.5 | - |
| `cp+ss` | 4 | +0.6650 | -3.06 | 1.2205 | 0.0000 | 754.5953 | 755.2603 | 624.4 | 621.3 | - |
| `cp+ss` | 5 | +6.9232 | -7.81 | 1.9518 | 0.0000 | 734.5370 | 741.4602 | 560.1 | 552.3 | - |
| `cp+ss` | 6 | +1.9839 | -13.60 | 1.6269 | 0.0005 | 744.1999 | 746.1837 | 684.2 | 670.6 | - |
| `cp+ss` | 7 | +0.6634 | -2.84 | 2.2755 | 0.0000 | 758.6083 | 759.2717 | 542.5 | 539.6 | - |
| `cp+ss` | 8 | +1.1735 | -2.48 | 1.4461 | 0.0000 | 753.7073 | 754.8808 | 562.6 | 560.1 | - |
| `cp+ss` | 9 | -0.2043 | -5.86 | 1.8813 | 0.0000 | 758.8199 | 758.6156 | 592.1 | 586.3 | - |
| `af+ss` | 0 | -0.5123 | -0.74 | 0.2681 | 0.0000 | 779.9097 | 779.3974 | 435.8 | 435.0 | - |
| `af+ss` | 1 | -0.1029 | -0.15 | 0.1372 | 0.0700 | 784.1956 | 784.0927 | 473.4 | 473.2 | - |
| `af+ss` | 2 | -9.6008 | -0.83 | 2.1607 | 0.0000 | 768.6269 | 759.0261 | 499.7 | 498.8 | - |
| `af+ss` | 3 | -0.7620 | -1.45 | 0.9300 | 0.5704 | 780.1097 | 779.3477 | 440.5 | 439.1 | - |
| `af+ss` | 4 | -0.7176 | -0.15 | 3.7583 | 3.8081 | 775.6598 | 774.9422 | 483.1 | 482.9 | - |
| `af+ss` | 5 | -0.2694 | -0.37 | 0.4573 | 0.0000 | 790.9619 | 790.6925 | 448.8 | 448.4 | - |
| `af+ss` | 6 | -8.8169 | +3.82 | 1.0497 | 1.0815 | 785.2394 | 776.4225 | 438.8 | 442.6 | - |
| `af+ss` | 7 | -13.5585 | +0.11 | 5.4600 | 3.5179 | 772.8829 | 759.3244 | 508.7 | 508.8 | - |
| `af+ss` | 8 | -5.6765 | +1.49 | 1.5735 | 3.3260 | 780.8257 | 775.1492 | 495.2 | 496.7 | - |
| `af+ss` | 9 | -0.2653 | -0.67 | 0.2414 | 0.0000 | 776.5292 | 776.2639 | 477.0 | 476.4 | - |
| `cp+af+ss` | 0 | +1.0215 | -2.60 | 1.2109 | 0.0000 | 744.3788 | 745.4003 | 528.9 | 526.3 | - |
| `cp+af+ss` | 1 | +1.1232 | -4.38 | 2.1171 | 0.0000 | 754.8503 | 755.9735 | 544.8 | 540.4 | - |
| `cp+af+ss` | 2 | +0.4402 | -0.67 | 0.7141 | 0.0000 | 746.6416 | 747.0818 | 643.5 | 642.9 | - |
| `cp+af+ss` | 3 | -0.4163 | -2.20 | 1.3074 | 0.0000 | 747.0118 | 746.5955 | 650.2 | 648.0 | - |
| `cp+af+ss` | 4 | -3.1877 | -8.25 | 2.1170 | 0.0000 | 751.6203 | 748.4326 | 601.6 | 593.4 | - |
| `cp+af+ss` | 5 | +0.6693 | -6.23 | 2.8241 | 0.0000 | 741.1333 | 741.8026 | 625.7 | 619.5 | - |
| `cp+af+ss` | 6 | +0.5440 | -1.26 | 1.2821 | 0.0000 | 766.3668 | 766.9109 | 453.2 | 451.9 | - |
| `cp+af+ss` | 7 | +8.2186 | -17.24 | 3.5404 | 0.0001 | 730.7160 | 738.9346 | 575.2 | 557.9 | - |
| `cp+af+ss` | 8 | -0.3975 | -0.64 | 0.5669 | 0.0000 | 744.7420 | 744.3444 | 644.5 | 643.8 | - |
| `cp+af+ss` | 9 | +2.4065 | -5.44 | 1.7147 | 0.0000 | 759.7405 | 762.1470 | 564.1 | 558.6 | - |
| `cp+af+spe` | 0 | -0.0764 | -0.11 | 0.5180 | 0.0000 | 773.9475 | 773.8711 | 1210.4 | 1210.3 | x8 x24 |
| `cp+af+spe` | 1 | -0.0268 | -0.13 | 0.1506 | 0.0000 | 783.5782 | 783.5513 | 1225.1 | 1225.0 | x8 x24 |
| `cp+af+spe` | 2 | -0.0626 | -2.30 | 0.4243 | 0.0000 | 784.2862 | 784.2236 | 1114.9 | 1112.6 | x8 x24 |
| `cp+af+spe` | 3 | -1.2499 | -8.14 | 1.2046 | 0.0001 | 782.4186 | 781.1687 | 1159.8 | 1151.7 | x8 x24 |
| `cp+af+spe` | 5 | -0.3005 | -14.08 | 1.3357 | 0.0002 | 780.3736 | 780.0732 | 1204.6 | 1190.5 | x8 x24 |
| `cp+af+spe` | 6 | -0.1413 | -2.65 | 0.3613 | 0.0000 | 780.9152 | 780.7740 | 1269.9 | 1267.3 | x8 x24 |
| `cp+af+spe` | 7 | +0.1273 | +0.64 | 0.2281 | 0.0000 | 781.7463 | 781.8736 | 1097.6 | 1098.2 | x8 x24 |
| `cp+af+spe` | 8 | -0.4300 | -6.21 | 1.0523 | 0.0000 | 782.8175 | 782.3875 | 1248.0 | 1241.8 | x8 x24 |
| `cp+af+spe` | 9 | -0.7297 | -2.08 | 1.0926 | 0.0000 | 777.6347 | 776.9050 | 1153.4 | 1151.3 | x8 x24 |
| `cp+ss+spe` | 0 | -3.5653 | -3.54 | 0.9184 | 0.0000 | 769.7610 | 766.1957 | 1286.5 | 1282.9 | x8 x24 |
| `cp+ss+spe` | 1 | +2.1583 | -1.90 | 0.5847 | 0.0000 | 770.2380 | 772.3964 | 1330.1 | 1328.1 | x8 x24 |
| `cp+ss+spe` | 2 | +1.1086 | -4.61 | 1.0586 | 0.0001 | 730.9249 | 732.0335 | 1271.8 | 1267.2 | x8 x24 |
| `cp+ss+spe` | 3 | -0.0838 | -2.83 | 0.8307 | 0.0000 | 767.5175 | 767.4337 | 1316.8 | 1314.0 | x8 x24 |
| `cp+ss+spe` | 4 | +0.0995 | -6.19 | 1.0436 | 0.0000 | 756.7472 | 756.8467 | 1315.9 | 1309.7 | x8 x24 |
| `cp+ss+spe` | 5 | +0.2563 | -4.05 | 0.7960 | 0.0001 | 771.8936 | 772.1499 | 1300.7 | 1296.7 | x8 x24 |
| `cp+ss+spe` | 6 | -0.3613 | -4.24 | 0.8126 | 0.0000 | 767.7037 | 767.3423 | 1191.5 | 1187.3 | x8 x24 |
| `cp+ss+spe` | 7 | -1.3902 | -5.08 | 0.6884 | 0.0000 | 765.1708 | 763.7806 | 1282.6 | 1277.6 | x8 x24 |
| `cp+ss+spe` | 8 | -0.5202 | -11.80 | 0.9527 | 0.0001 | 782.8664 | 782.3462 | 1244.8 | 1233.0 | x8 x24 |
| `cp+ss+spe` | 9 | -0.6146 | -4.84 | 1.3914 | 0.0000 | 775.9653 | 775.3507 | 1329.1 | 1324.3 | x8 x24 |
| `cp+af+ss+spe` | 0 | -0.2255 | -6.47 | 1.2577 | 0.0001 | 756.9264 | 756.7008 | 1300.2 | 1293.7 | x8 x24 |
| `cp+af+ss+spe` | 1 | -0.8135 | -5.69 | 1.0954 | 0.0001 | 767.3294 | 766.5159 | 1306.3 | 1300.6 | x8 x24 |
| `cp+af+ss+spe` | 2 | -0.7010 | -2.35 | 0.7402 | 0.0000 | 770.2289 | 769.5278 | 1320.7 | 1318.4 | x8 x24 |
| `cp+af+ss+spe` | 3 | -0.2856 | -1.82 | 0.4900 | 0.0000 | 780.6982 | 780.4126 | 1333.5 | 1331.7 | x8 x24 |
| `cp+af+ss+spe` | 4 | -0.2042 | -2.18 | 0.8955 | 0.0001 | 766.2140 | 766.0098 | 1294.0 | 1291.8 | x8 x24 |
| `cp+af+ss+spe` | 5 | +0.2089 | -1.54 | 0.4726 | 0.0000 | 777.4842 | 777.6931 | 1236.0 | 1234.5 | x8 x24 |
| `cp+af+ss+spe` | 6 | -1.8982 | -3.88 | 0.9381 | 0.0001 | 780.5064 | 778.6081 | 1291.0 | 1287.1 | x8 x24 |
| `cp+af+ss+spe` | 7 | -0.3827 | -5.80 | 0.7601 | 0.0000 | 782.3445 | 781.9617 | 1224.3 | 1218.5 | x8 x24 |
| `cp+af+ss+spe` | 8 | -0.5841 | -4.00 | 0.6218 | 0.0001 | 771.3799 | 770.7958 | 1298.5 | 1294.5 | x8 x24 |
| `cp+af+ss+spe` | 9 | -0.4890 | -2.11 | 0.5289 | 0.0000 | 779.8816 | 779.3926 | 1236.0 | 1233.9 | x8 x24 |

**Part 3, best F_ref above the reference pattern** (bar 781.9015; best F_ref = the history's `F_ref_of_best` at generation 75, S-Table 17's quantity; pass: every seed strictly above).

| Combination | mean best F_ref | SD | mean margin | lowest seed's margin | seeds above (n of 10) | Part 3 | seeds above with `best_F_ref` (information) |
|---|---|---|---|---|---|---|---|
| `ref` | 779.6298 | 4.7617 | -2.2717 | -6.6088 | 3 | FAIL | 3 |
| `cp` | 764.8763 | 4.4820 | -17.0252 | -24.6544 | 0 | FAIL | 0 |
| `af` | 780.2328 | 7.5281 | -1.6687 | -14.6617 | 5 | FAIL | 5 |
| `ss` | 784.8019 | 7.5062 | +2.9004 | -16.3065 | 8 | FAIL | 8 |
| `cp+spe` | 779.7980 | 3.1427 | -2.1035 | -8.7939 | 2 | FAIL | 2 |
| `cp+af` | 765.2555 | 5.9028 | -16.6459 | -26.5999 | 0 | FAIL | 0 |
| `cp+ss` | 774.7215 | 10.6051 | -7.1800 | -19.6707 | 2 | FAIL | 2 |
| `af+ss` | 780.4249 | 5.3234 | -1.4766 | -7.4664 | 3 | FAIL | 3 |
| `cp+af+ss` | 773.3224 | 5.7045 | -8.5791 | -17.1609 | 1 | FAIL | 1 |
| `cp+af+spe` | 780.8093 | 3.0697 | -1.0922 | -7.9541 | 4 | FAIL | 4 |
| `cp+ss+spe` | 783.1524 | 1.7360 | +1.2509 | -1.3142 | 7 | FAIL | 7 |
| `cp+af+ss+spe` | 782.6790 | 3.1823 | +0.7775 | -3.4560 | 6 | FAIL | 6 |

**Part 4, per combination** (reported designs with `efpd_extrapolated` true, recounted from the run files, and the same flag recomputed at 8 and 24 cycles; for each combination that fails part 3, the reference pattern's F_ref at the window end, 781.2613, and whether the mean and the lowest best F_ref clear it: an explanation, not a pass).

| Combination | extrapolated (stored flag) | at 8 cycles | at 24 cycles | fails part 3 | mean clears window-end F_ref | lowest clears it |
|---|---|---|---|---|---|---|
| `ref` | 0 of 10 | 0 | 0 | yes | no (-1.6315) | no (-5.9686) |
| `cp` | 1 of 10 | 1 | 1 | yes | no (-16.3850) | no (-24.0142) |
| `af` | 0 of 10 | 0 | 0 | yes | no (-1.0285) | no (-14.0215) |
| `ss` | 0 of 10 | 0 | 0 | yes | yes (+3.5406) | no (-15.6663) |
| `cp+spe` | 10 of 10 | 10 | 10 | yes | no (-1.4633) | no (-8.1538) |
| `cp+af` | 2 of 10 | 2 | 2 | yes | no (-16.0058) | no (-25.9597) |
| `cp+ss` | 0 of 10 | 0 | 0 | yes | no (-6.5398) | no (-19.0305) |
| `af+ss` | 0 of 10 | 0 | 0 | yes | no (-0.8364) | no (-6.8262) |
| `cp+af+ss` | 0 of 10 | 0 | 0 | yes | no (-7.9389) | no (-16.5208) |
| `cp+af+spe` | 10 of 10 | 10 | 10 | yes | no (-0.4520) | no (-7.3139) |
| `cp+ss+spe` | 10 of 10 | 10 | 10 | yes | yes (+1.8911) | no (-0.6740) |
| `cp+af+ss+spe` | 10 of 10 | 10 | 10 | yes | yes (+1.4177) | no (-2.8158) |

**Part 5, improvement on generation 0** (per seed: best F_ref at generation 75 minus best F_ref at generation 0, `F_ref_of_best`; a report, not a pass criterion).

| Combination | mean best F_ref, gen 0 | mean best F_ref, gen 75 | mean improvement | SD | negative (seeds) |
|---|---|---|---|---|---|
| `ref` | 744.7253 | 779.6298 | +34.9045 | 15.7499 | none |
| `cp` | 750.7836 | 764.8763 | +14.0927 | 7.1517 | none |
| `af` | 744.6034 | 780.2328 | +35.6294 | 13.1957 | none |
| `ss` | 744.7253 | 784.8019 | +40.0766 | 14.2294 | none |
| `cp+spe` | 764.6466 | 779.7980 | +15.1514 | 6.9541 | none |
| `cp+af` | 750.6207 | 765.2555 | +14.6348 | 8.1003 | none |
| `cp+ss` | 750.7836 | 774.7215 | +23.9380 | 9.7785 | none |
| `af+ss` | 744.6034 | 780.4249 | +35.8215 | 13.8496 | none |
| `cp+af+ss` | 750.6207 | 773.3224 | +22.7017 | 9.8773 | none |
| `cp+af+spe` | 764.3129 | 780.8093 | +16.4964 | 6.9509 | none |
| `cp+ss+spe` | 764.6466 | 783.1524 | +18.5058 | 7.9667 | none |
| `cp+af+ss+spe` | 764.3129 | 782.6790 | +18.3661 | 7.1894 | none |

#### Core 764 (bwr-toy-2.2.0+data.8493e4f321f0)

**Part 4, reference pattern.** F_ref 743.9366; L_efpd 1146.28 EFPD; L_extrapolated True; window_efpd 684.78 EFPD; past the window 461.49 EFPD (toybwr L_extrap_efpd 461.49; difference -5.7e-14) = 4.72 steps of 97.83 EFPD, bin 4 to 6 steps. At the window end its F_ref would be 743.1922 (f_eoc 1.1045 in place of 1.8488).

**Part 1, decoder rules in every cycle** (checker applied again through `report(g)` at the run's `ga.n_cycles` = 8; pass: `invalid_reasons` empty for all 10 seeds; the record must equal the stored `valid` and `invalid_reasons`).

| Combination | seeds checked | valid | equal to stored | left out (inconsistent) | genome record round trip | stored map round trip (CP) | decode not converged (`express_converged` false) | valid over 24 cycles (information) | Part 1 |
|---|---|---|---|---|---|---|---|---|---|
| `ref` | 10 | 10 | 10 | - | 10 | - | - | 10 | pass |
| `cp` | 10 | 10 | 10 | - | 10 | 10 | 0 | 10 | pass |
| `af` | 10 | 10 | 10 | - | 10 | - | - | 10 | pass |
| `ss` | 10 | 10 | 10 | - | 10 | - | - | 10 | pass |
| `cp+spe` | 10 | 10 | 10 | - | 10 | 10 | 1 | 10 | pass |
| `cp+af` | 10 | 10 | 10 | - | 10 | 10 | 0 | 10 | pass |
| `cp+ss` | 10 | 10 | 10 | - | 10 | 10 | 1 | 10 | pass |
| `af+ss` | 10 | 10 | 10 | - | 10 | - | - | 10 | pass |
| `cp+af+ss` | 10 | 10 | 10 | - | 10 | 10 | 0 | 10 | pass |
| `cp+af+spe` | 10 | 10 | 10 | - | 10 | 10 | 1 | 10 | pass |
| `cp+ss+spe` | 10 | 10 | 10 | - | 10 | 10 | 3 | 10 | pass |
| `cp+af+ss+spe` | 10 | 10 | 10 | - | 10 | 10 | 1 | 10 | pass |

Invalid designs: none.

**Part 2, 24-cycle settling test** (settled: \|ΔF\| < 0.01 and \|ΔEFPD\| < 2 EFPD; ΔF = F_ref(24) − F_ref(8), ΔEFPD = EFPD(24) − EFPD(8); residual = `resid_max`, GWd/t; consistency = the 8-cycle evaluation gives the run file's F_ref and EFPD exactly).

| Combination | consistent (n of 10) | settled (of the consistent) | largest \|ΔF\| | largest \|ΔEFPD\| | largest residual at 8 | largest residual at 24 | Part 2 |
|---|---|---|---|---|---|---|---|
| `ref` | 10 | 0 | 66.5268 | 30.41 | 8.1819 | 11.2711 | FAIL |
| `cp` | 10 | 0 | 29.0338 | 9.77 | 7.4130 | 0.0007 | FAIL |
| `af` | 10 | 0 | 15.2626 | 1.20 | 2.0020 | 0.1253 | FAIL |
| `ss` | 10 | 0 | 40.7450 | 10.47 | 6.5396 | 6.4975 | FAIL |
| `cp+spe` | 10 | 0 | 1.8352 | 15.63 | 2.4567 | 0.0081 | FAIL |
| `cp+af` | 10 | 0 | 86.4865 | 10.12 | 5.3068 | 0.0007 | FAIL |
| `cp+ss` | 10 | 0 | 37.7268 | 10.97 | 4.2441 | 0.0001 | FAIL |
| `af+ss` | 10 | 0 | 61.7643 | 22.25 | 6.2682 | 5.5368 | FAIL |
| `cp+af+ss` | 10 | 0 | 16.2554 | 13.68 | 5.5427 | 0.0482 | FAIL |
| `cp+af+spe` | 10 | 0 | 1.8929 | 17.92 | 1.5315 | 0.0004 | FAIL |
| `cp+ss+spe` | 10 | 0 | 4.0861 | 23.29 | 2.7838 | 0.0014 | FAIL |
| `cp+af+ss+spe` | 10 | 0 | 17.9554 | 12.35 | 2.4033 | 0.0220 | FAIL |

Consistent designs: 120 of 120, each with F_ref and EFPD equal to the run file's exactly (largest difference 0.0e+00). Inconsistent (left out): none.

Unsettled seeds (x8 / x24: cycle length extrapolated at 8 / 24 cycles; rows marked "left out" are inconsistent seeds, with no figures):

| Combination | Seed | ΔF | ΔEFPD | residual at 8 | residual at 24 | F_ref(8) | F_ref(24) | EFPD(8) | EFPD(24) | extrapolated |
|---|---|---|---|---|---|---|---|---|---|---|
| `ref` | 0 | -0.2394 | -0.16 | 0.1340 | 0.0412 | 757.8228 | 757.5834 | 544.2 | 544.0 | - |
| `ref` | 1 | -0.0640 | -0.04 | 0.5706 | 0.0000 | 752.6479 | 752.5839 | 459.4 | 459.3 | - |
| `ref` | 2 | +0.1125 | -0.14 | 0.3567 | 0.0000 | 750.2423 | 750.3548 | 466.1 | 465.9 | - |
| `ref` | 3 | -16.7287 | +30.41 | 2.8977 | 2.9192 | 753.6038 | 736.8751 | 413.5 | 443.9 | - |
| `ref` | 4 | -0.2661 | +4.99 | 1.4195 | 2.5899 | 754.9624 | 754.6962 | 446.0 | 450.9 | - |
| `ref` | 5 | -0.2787 | +0.14 | 1.1803 | 0.3214 | 758.7191 | 758.4405 | 456.9 | 457.1 | - |
| `ref` | 6 | -66.5268 | +6.50 | 8.1819 | 11.2711 | 757.5112 | 690.9844 | 545.0 | 551.5 | - |
| `ref` | 7 | -0.6514 | +0.80 | 1.5966 | 0.9454 | 766.5798 | 765.9284 | 413.3 | 414.1 | - |
| `ref` | 8 | -8.2089 | -0.48 | 0.5305 | 0.0000 | 757.8446 | 749.6357 | 445.1 | 444.6 | - |
| `ref` | 9 | -1.3650 | -0.05 | 0.5818 | 0.6441 | 767.9173 | 766.5523 | 444.8 | 444.7 | - |
| `cp` | 0 | -0.4328 | -1.86 | 1.4744 | 0.0000 | 750.4418 | 750.0090 | 448.5 | 446.7 | - |
| `cp` | 1 | -1.0428 | -1.13 | 7.4130 | 0.0000 | 763.0061 | 761.9633 | 531.4 | 530.3 | - |
| `cp` | 2 | +0.6663 | -3.46 | 4.2962 | 0.0000 | 751.6246 | 752.2909 | 521.5 | 518.0 | - |
| `cp` | 3 | -1.5222 | -3.10 | 4.8558 | 0.0000 | 750.6707 | 749.1485 | 541.7 | 538.6 | - |
| `cp` | 4 | -11.0484 | +0.03 | 2.6321 | 0.0000 | 761.0767 | 750.0283 | 462.8 | 462.8 | - |
| `cp` | 5 | -5.0548 | -1.19 | 3.6141 | 0.0000 | 751.0857 | 746.0309 | 535.8 | 534.6 | - |
| `cp` | 6 | -29.0338 | -9.77 | 6.8275 | 0.0007 | 755.2128 | 726.1790 | 523.9 | 514.1 | - |
| `cp` | 7 | -21.2249 | -2.58 | 6.4911 | 0.0000 | 758.5848 | 737.3598 | 507.8 | 505.3 | - |
| `cp` | 8 | -0.6605 | -1.47 | 2.3404 | 0.0000 | 745.5147 | 744.8542 | 521.5 | 520.0 | - |
| `cp` | 9 | +0.7121 | -3.80 | 2.5635 | 0.0000 | 747.3159 | 748.0280 | 550.2 | 546.4 | - |
| `af` | 0 | -0.5139 | -0.37 | 0.7109 | 0.0000 | 742.3828 | 741.8690 | 462.4 | 462.1 | - |
| `af` | 1 | -0.1215 | -0.19 | 0.6093 | 0.0000 | 771.3767 | 771.2552 | 446.9 | 446.7 | - |
| `af` | 2 | -0.0489 | -0.13 | 0.1686 | 0.0000 | 761.7569 | 761.7080 | 448.5 | 448.4 | - |
| `af` | 3 | -15.2626 | -1.20 | 0.7738 | 0.0833 | 768.6378 | 753.3752 | 478.2 | 477.0 | - |
| `af` | 4 | -2.9726 | -0.23 | 0.2145 | 0.0000 | 759.8645 | 756.8918 | 458.6 | 458.4 | - |
| `af` | 5 | -3.4415 | +0.42 | 2.0020 | 0.0010 | 761.7122 | 758.2707 | 423.8 | 424.2 | - |
| `af` | 6 | +0.0230 | -0.36 | 0.1171 | 0.0000 | 749.1604 | 749.1834 | 520.4 | 520.0 | - |
| `af` | 7 | -0.0191 | -0.01 | 0.1580 | 0.0227 | 759.5821 | 759.5630 | 450.5 | 450.5 | - |
| `af` | 8 | +3.0593 | +0.06 | 0.5179 | 0.1161 | 769.3861 | 772.4453 | 436.4 | 436.4 | - |
| `af` | 9 | -10.0015 | +0.69 | 1.4465 | 0.1253 | 762.7968 | 752.7953 | 464.1 | 464.8 | - |
| `ss` | 0 | -2.5225 | -0.45 | 0.1895 | 0.0000 | 749.1604 | 746.6379 | 462.7 | 462.3 | - |
| `ss` | 1 | -1.0188 | -0.50 | 0.6636 | 0.0575 | 777.9544 | 776.9356 | 480.6 | 480.1 | - |
| `ss` | 2 | +0.1957 | -0.51 | 0.8835 | 0.0000 | 745.4846 | 745.6803 | 546.7 | 546.2 | - |
| `ss` | 3 | -39.7370 | -1.16 | 1.6370 | 1.7763 | 768.2674 | 728.5304 | 443.1 | 441.9 | - |
| `ss` | 4 | -0.0442 | -0.40 | 0.4228 | 0.0000 | 760.7749 | 760.7307 | 544.7 | 544.3 | - |
| `ss` | 5 | -0.0383 | +0.01 | 1.5538 | 0.0024 | 754.7936 | 754.7553 | 465.7 | 465.7 | - |
| `ss` | 6 | -30.1654 | -10.47 | 6.5396 | 6.4975 | 763.2729 | 733.1076 | 540.7 | 530.3 | - |
| `ss` | 7 | -0.1928 | -0.12 | 0.2362 | 0.0000 | 754.9804 | 754.7875 | 468.4 | 468.3 | - |
| `ss` | 8 | -40.7450 | +0.22 | 0.7271 | 1.5980 | 773.1230 | 732.3780 | 446.9 | 447.1 | - |
| `ss` | 9 | -9.2272 | -0.13 | 6.4954 | 0.0000 | 751.5543 | 742.3270 | 478.6 | 478.5 | - |
| `cp+spe` | 0 | -1.8352 | -1.17 | 0.6863 | 0.0000 | 748.3791 | 746.5439 | 1228.5 | 1227.3 | x8 x24 |
| `cp+spe` | 1 | -0.7301 | -2.80 | 0.9369 | 0.0001 | 754.8020 | 754.0719 | 1229.4 | 1226.6 | x8 x24 |
| `cp+spe` | 2 | +0.0873 | -9.09 | 2.4567 | 0.0001 | 758.9970 | 759.0842 | 1089.3 | 1080.2 | x8 x24 |
| `cp+spe` | 3 | -1.0008 | -5.05 | 1.0862 | 0.0004 | 763.9546 | 762.9537 | 1051.7 | 1046.6 | x8 x24 |
| `cp+spe` | 4 | +0.2269 | -1.36 | 0.8905 | 0.0003 | 752.9436 | 753.1704 | 1239.7 | 1238.4 | x8 x24 |
| `cp+spe` | 5 | -0.3654 | +0.68 | 0.9409 | 0.0003 | 763.3625 | 762.9970 | 1125.4 | 1126.1 | x8 x24 |
| `cp+spe` | 6 | -0.6594 | -1.74 | 1.2413 | 0.0001 | 758.2756 | 757.6162 | 1280.4 | 1278.7 | x8 x24 |
| `cp+spe` | 7 | +0.7942 | -0.56 | 1.0676 | 0.0003 | 749.6111 | 750.4053 | 1219.9 | 1219.3 | x8 x24 |
| `cp+spe` | 8 | +0.5550 | -8.08 | 1.7614 | 0.0003 | 750.6350 | 751.1900 | 1157.5 | 1149.4 | x8 x24 |
| `cp+spe` | 9 | -1.7069 | -15.63 | 1.7296 | 0.0081 | 761.7902 | 760.0833 | 1223.8 | 1208.2 | x8 x24 |
| `cp+af` | 0 | +1.5289 | -3.42 | 1.3356 | 0.0000 | 742.2007 | 743.7296 | 464.9 | 461.5 | - |
| `cp+af` | 1 | +5.5160 | -8.93 | 3.4173 | 0.0000 | 775.4660 | 780.9820 | 491.1 | 482.2 | - |
| `cp+af` | 2 | -86.4865 | -10.12 | 2.7324 | 0.0000 | 756.9515 | 670.4649 | 537.1 | 527.0 | - |
| `cp+af` | 3 | +0.2307 | -1.56 | 5.3068 | 0.0000 | 742.2974 | 742.5281 | 538.5 | 537.0 | - |
| `cp+af` | 4 | -17.3819 | +0.22 | 2.0281 | 0.0000 | 771.0939 | 753.7119 | 454.0 | 454.2 | - |
| `cp+af` | 5 | -4.5096 | -5.42 | 4.7924 | 0.0000 | 742.6021 | 738.0925 | 549.5 | 544.1 | - |
| `cp+af` | 6 | +0.9552 | -6.55 | 3.6599 | 0.0000 | 745.1447 | 746.0999 | 494.4 | 487.9 | - |
| `cp+af` | 7 | +0.0037 | -2.51 | 3.5793 | 0.0000 | 737.0643 | 737.0680 | 530.7 | 528.2 | - |
| `cp+af` | 8 | -1.1884 | -0.93 | 3.7696 | 0.0000 | 738.9354 | 737.7470 | 532.4 | 531.4 | - |
| `cp+af` | 9 | -17.4539 | -0.83 | 3.7857 | 0.0007 | 770.3787 | 752.9248 | 491.6 | 490.8 | - |
| `cp+ss` | 0 | +1.4375 | -4.05 | 4.1734 | 0.0000 | 716.7947 | 718.2322 | 552.9 | 548.8 | - |
| `cp+ss` | 1 | +0.8452 | -6.24 | 2.0634 | 0.0000 | 715.1075 | 715.9527 | 621.2 | 615.0 | - |
| `cp+ss` | 2 | +12.3429 | -10.97 | 4.2441 | 0.0000 | 730.1607 | 742.5036 | 561.2 | 550.2 | - |
| `cp+ss` | 3 | -9.3835 | -0.95 | 3.5205 | 0.0001 | 713.1853 | 703.8018 | 639.0 | 638.1 | - |
| `cp+ss` | 4 | +9.2876 | -8.82 | 3.0438 | 0.0000 | 726.3456 | 735.6332 | 561.3 | 552.4 | - |
| `cp+ss` | 5 | +4.6013 | -3.58 | 2.0671 | 0.0000 | 722.3537 | 726.9551 | 560.2 | 556.7 | - |
| `cp+ss` | 6 | +2.9640 | -2.88 | 3.3519 | 0.0000 | 713.9659 | 716.9299 | 624.6 | 621.7 | - |
| `cp+ss` | 7 | -37.7268 | +0.66 | 3.2749 | 0.0000 | 703.8067 | 666.0799 | 635.3 | 636.0 | - |
| `cp+ss` | 8 | +1.4436 | -2.46 | 2.9765 | 0.0000 | 722.8458 | 724.2893 | 550.2 | 547.7 | - |
| `cp+ss` | 9 | -14.0393 | -9.66 | 3.7238 | 0.0000 | 734.0671 | 720.0278 | 588.3 | 578.6 | - |
| `af+ss` | 0 | -51.3655 | +22.25 | 6.2682 | 0.7834 | 750.2609 | 698.8953 | 506.5 | 528.8 | - |
| `af+ss` | 1 | -0.9791 | -0.71 | 0.4752 | 0.0001 | 784.3276 | 783.3485 | 443.0 | 442.3 | - |
| `af+ss` | 2 | +1.4110 | +0.35 | 2.4641 | 1.1451 | 780.7210 | 782.1320 | 481.8 | 482.1 | - |
| `af+ss` | 3 | -0.2080 | -0.36 | 0.3575 | 0.0000 | 771.8486 | 771.6406 | 459.1 | 458.8 | - |
| `af+ss` | 4 | -0.2407 | -0.10 | 0.2074 | 0.0000 | 758.5412 | 758.3005 | 460.9 | 460.8 | - |
| `af+ss` | 5 | -61.7643 | -11.08 | 2.2109 | 3.8347 | 746.2039 | 684.4396 | 471.3 | 460.2 | - |
| `af+ss` | 6 | +0.1345 | -0.18 | 0.7002 | 0.0000 | 781.6552 | 781.7896 | 449.4 | 449.2 | - |
| `af+ss` | 7 | -4.0106 | -0.47 | 0.6365 | 1.3795 | 757.2363 | 753.2257 | 470.2 | 469.8 | - |
| `af+ss` | 8 | -3.9508 | -0.13 | 5.2760 | 5.5368 | 762.8730 | 758.9223 | 475.3 | 475.2 | - |
| `af+ss` | 9 | -9.1844 | -2.11 | 4.8798 | 3.0859 | 778.1176 | 768.9332 | 495.3 | 493.2 | - |
| `cp+af+ss` | 0 | +0.5642 | -2.80 | 4.0142 | 0.0000 | 726.5042 | 727.0685 | 546.6 | 543.8 | - |
| `cp+af+ss` | 1 | +4.7559 | -8.90 | 3.4663 | 0.0000 | 742.5437 | 747.2996 | 549.9 | 541.0 | - |
| `cp+af+ss` | 2 | -0.8244 | -2.62 | 5.4725 | 0.0000 | 743.6834 | 742.8590 | 547.2 | 544.6 | - |
| `cp+af+ss` | 3 | +9.6288 | -13.68 | 5.5427 | 0.0000 | 699.8554 | 709.4842 | 560.7 | 547.0 | - |
| `cp+af+ss` | 4 | +2.8101 | -4.21 | 3.2260 | 0.0000 | 729.9250 | 732.7351 | 551.6 | 547.4 | - |
| `cp+af+ss` | 5 | +3.0868 | -7.86 | 3.2620 | 0.0000 | 724.6086 | 727.6953 | 558.5 | 550.7 | - |
| `cp+af+ss` | 6 | -5.8413 | -4.62 | 4.0846 | 0.0000 | 746.5390 | 740.6976 | 538.0 | 533.3 | - |
| `cp+af+ss` | 7 | +6.3603 | -9.35 | 3.9498 | 0.0000 | 736.6171 | 742.9774 | 553.9 | 544.6 | - |
| `cp+af+ss` | 8 | +16.2554 | -9.48 | 2.6463 | 0.0000 | 738.6777 | 754.9331 | 556.3 | 546.8 | - |
| `cp+af+ss` | 9 | -0.2098 | -2.79 | 4.7870 | 0.0482 | 711.3779 | 711.1680 | 548.9 | 546.1 | - |
| `cp+af+spe` | 0 | -0.7120 | -1.24 | 1.5315 | 0.0000 | 757.1410 | 756.4290 | 1279.8 | 1278.5 | x8 x24 |
| `cp+af+spe` | 1 | -0.4700 | -6.40 | 1.0417 | 0.0001 | 758.7953 | 758.3253 | 1070.0 | 1063.6 | x8 x24 |
| `cp+af+spe` | 2 | -0.8905 | -9.03 | 0.9960 | 0.0000 | 762.8612 | 761.9707 | 1120.6 | 1111.6 | x8 x24 |
| `cp+af+spe` | 3 | +0.0850 | -17.92 | 1.4205 | 0.0003 | 751.1098 | 751.1948 | 1081.0 | 1063.1 | x8 x24 |
| `cp+af+spe` | 4 | +0.3062 | -7.75 | 1.4587 | 0.0004 | 754.2414 | 754.5477 | 1013.4 | 1005.7 | x8 x24 |
| `cp+af+spe` | 5 | -0.4428 | -0.84 | 0.7580 | 0.0000 | 753.4830 | 753.0402 | 1250.6 | 1249.8 | x8 x24 |
| `cp+af+spe` | 6 | +0.7710 | +0.63 | 0.4660 | 0.0000 | 752.9163 | 753.6873 | 1273.1 | 1273.7 | x8 x24 |
| `cp+af+spe` | 7 | -0.7054 | -1.72 | 0.8310 | 0.0001 | 755.2072 | 754.5018 | 1264.3 | 1262.6 | x8 x24 |
| `cp+af+spe` | 8 | +0.0573 | -1.54 | 1.3101 | 0.0001 | 754.5376 | 754.5948 | 1320.4 | 1318.9 | x8 x24 |
| `cp+af+spe` | 9 | -1.8929 | -17.23 | 1.1284 | 0.0003 | 761.9080 | 760.0151 | 1170.6 | 1153.4 | x8 x24 |
| `cp+ss+spe` | 0 | -1.2483 | -3.27 | 2.7838 | 0.0001 | 735.2533 | 734.0051 | 1324.0 | 1320.7 | x8 x24 |
| `cp+ss+spe` | 1 | -1.8768 | -8.00 | 1.7678 | 0.0006 | 735.8420 | 733.9652 | 1347.0 | 1339.0 | x8 x24 |
| `cp+ss+spe` | 2 | +2.0970 | -0.81 | 1.2322 | 0.0004 | 723.3873 | 725.4843 | 1340.8 | 1340.0 | x8 x24 |
| `cp+ss+spe` | 3 | +1.4875 | -6.23 | 1.1387 | 0.0000 | 742.8237 | 744.3113 | 1349.8 | 1343.5 | x8 x24 |
| `cp+ss+spe` | 4 | -0.8014 | -11.68 | 1.5185 | 0.0001 | 738.7218 | 737.9204 | 1283.2 | 1271.6 | x8 x24 |
| `cp+ss+spe` | 5 | -1.8248 | -3.90 | 1.1935 | 0.0000 | 738.5000 | 736.6752 | 1362.7 | 1358.8 | x8 x24 |
| `cp+ss+spe` | 6 | -1.9746 | -23.29 | 1.6018 | 0.0014 | 737.3897 | 735.4152 | 1355.2 | 1331.9 | x8 x24 |
| `cp+ss+spe` | 7 | -0.2705 | +0.83 | 1.1496 | 0.0005 | 740.7444 | 740.4739 | 1370.1 | 1370.9 | x8 x24 |
| `cp+ss+spe` | 8 | +4.0861 | -2.69 | 1.2010 | 0.0001 | 746.5272 | 750.6133 | 1352.8 | 1350.1 | x8 x24 |
| `cp+ss+spe` | 9 | -1.5550 | -4.01 | 0.8398 | 0.0000 | 738.8594 | 737.3044 | 1330.1 | 1326.1 | x8 x24 |
| `cp+af+ss+spe` | 0 | +13.6984 | -12.35 | 2.4033 | 0.0006 | 718.8785 | 732.5770 | 1373.9 | 1361.6 | x8 x24 |
| `cp+af+ss+spe` | 1 | -5.2408 | -11.60 | 1.7244 | 0.0003 | 744.9065 | 739.6657 | 1348.0 | 1336.4 | x8 x24 |
| `cp+af+ss+spe` | 2 | +17.9554 | -6.22 | 1.6306 | 0.0000 | 728.3917 | 746.3471 | 1367.1 | 1360.9 | x8 x24 |
| `cp+af+ss+spe` | 3 | -1.6399 | +10.13 | 1.3676 | 0.0220 | 740.3855 | 738.7456 | 1338.7 | 1348.9 | x8 x24 |
| `cp+af+ss+spe` | 4 | +4.1781 | -5.77 | 1.4229 | 0.0198 | 728.4218 | 732.5999 | 1345.4 | 1339.6 | x8 x24 |
| `cp+af+ss+spe` | 5 | -2.2051 | -6.15 | 1.2708 | 0.0001 | 746.7346 | 744.5295 | 1357.8 | 1351.6 | x8 x24 |
| `cp+af+ss+spe` | 6 | -0.4851 | -8.11 | 1.4391 | 0.0001 | 766.0711 | 765.5860 | 1224.8 | 1216.7 | x8 x24 |
| `cp+af+ss+spe` | 7 | -1.1655 | -0.54 | 0.6762 | 0.0000 | 743.8742 | 742.7086 | 1257.7 | 1257.2 | x8 x24 |
| `cp+af+ss+spe` | 8 | -3.0686 | -9.95 | 1.7605 | 0.0131 | 738.4893 | 735.4208 | 1334.6 | 1324.7 | x8 x24 |
| `cp+af+ss+spe` | 9 | +0.0782 | -1.71 | 0.5830 | 0.0093 | 734.9220 | 735.0002 | 1320.1 | 1318.4 | x8 x24 |

**Part 3, best F_ref above the reference pattern** (bar 743.9366; best F_ref = the history's `F_ref_of_best` at generation 75, S-Table 17's quantity; pass: every seed strictly above).

| Combination | mean best F_ref | SD | mean margin | lowest seed's margin | seeds above (n of 10) | Part 3 | seeds above with `best_F_ref` (information) |
|---|---|---|---|---|---|---|---|
| `ref` | 757.7851 | 5.6730 | +13.8485 | +6.3058 | 10 | pass | 10 |
| `cp` | 753.4537 | 5.8242 | +9.5171 | +1.5782 | 10 | pass | 10 |
| `af` | 760.6760 | 9.0072 | +16.7394 | -1.5538 | 9 | FAIL | 9 |
| `ss` | 762.1498 | 10.7647 | +18.2133 | +5.2318 | 10 | pass | 10 |
| `cp+spe` | 756.2750 | 5.8011 | +12.3385 | +4.4423 | 10 | pass | 10 |
| `cp+af` | 752.2145 | 14.8947 | +8.2779 | -6.8723 | 5 | FAIL | 5 |
| `cp+ss` | 763.6977 | 11.6179 | +19.7611 | +2.4214 | 10 | pass | 10 |
| `af+ss` | 768.1551 | 14.4959 | +24.2185 | +4.7061 | 10 | pass | 10 |
| `cp+af+ss` | 766.3303 | 7.6874 | +22.3937 | +7.1632 | 10 | pass | 10 |
| `cp+af+spe` | 756.2201 | 3.8906 | +12.2835 | +7.1732 | 10 | pass | 10 |
| `cp+ss+spe` | 757.9752 | 4.6492 | +14.0386 | +4.3757 | 10 | pass | 10 |
| `cp+af+ss+spe` | 762.9904 | 4.4540 | +19.0539 | +13.2273 | 10 | pass | 10 |

**Part 4, per combination** (reported designs with `efpd_extrapolated` true, recounted from the run files, and the same flag recomputed at 8 and 24 cycles; for each combination that fails part 3, the reference pattern's F_ref at the window end, 743.1922, and whether the mean and the lowest best F_ref clear it: an explanation, not a pass).

| Combination | extrapolated (stored flag) | at 8 cycles | at 24 cycles | fails part 3 | mean clears window-end F_ref | lowest clears it |
|---|---|---|---|---|---|---|
| `ref` | 0 of 10 | 0 | 0 | no | - | - |
| `cp` | 0 of 10 | 0 | 0 | no | - | - |
| `af` | 0 of 10 | 0 | 0 | yes | yes (+17.4838) | no (-0.8095) |
| `ss` | 0 of 10 | 0 | 0 | no | - | - |
| `cp+spe` | 10 of 10 | 10 | 10 | no | - | - |
| `cp+af` | 0 of 10 | 0 | 0 | yes | yes (+9.0223) | no (-6.1280) |
| `cp+ss` | 0 of 10 | 0 | 0 | no | - | - |
| `af+ss` | 0 of 10 | 0 | 0 | no | - | - |
| `cp+af+ss` | 0 of 10 | 0 | 0 | no | - | - |
| `cp+af+spe` | 10 of 10 | 10 | 10 | no | - | - |
| `cp+ss+spe` | 10 of 10 | 10 | 10 | no | - | - |
| `cp+af+ss+spe` | 10 of 10 | 10 | 10 | no | - | - |

**Part 5, improvement on generation 0** (per seed: best F_ref at generation 75 minus best F_ref at generation 0, `F_ref_of_best`; a report, not a pass criterion).

| Combination | mean best F_ref, gen 0 | mean best F_ref, gen 75 | mean improvement | SD | negative (seeds) |
|---|---|---|---|---|---|
| `ref` | 715.9519 | 757.7851 | +41.8332 | 9.7563 | none |
| `cp` | 737.4092 | 753.4537 | +16.0445 | 7.8504 | none |
| `af` | 715.9519 | 760.6760 | +44.7241 | 10.3777 | none |
| `ss` | 715.9519 | 762.1498 | +46.1979 | 14.0586 | none |
| `cp+spe` | 730.7185 | 756.2750 | +25.5565 | 13.3896 | none |
| `cp+af` | 737.1936 | 752.2145 | +15.0209 | 14.3925 | 0 |
| `cp+ss` | 737.4092 | 763.6977 | +26.2885 | 12.7818 | none |
| `af+ss` | 715.9519 | 768.1551 | +52.2031 | 18.9286 | none |
| `cp+af+ss` | 737.1936 | 766.3303 | +29.1367 | 9.8751 | none |
| `cp+af+spe` | 730.0268 | 756.2201 | +26.1932 | 11.0344 | none |
| `cp+ss+spe` | 730.7185 | 757.9752 | +27.2567 | 10.8454 | none |
| `cp+af+ss+spe` | 730.0268 | 762.9904 | +32.9636 | 10.3968 | none |

#### S§9.2 verdict per combination and core

| Combination | 560: part 1 | part 2 | part 3 | S§9.2 | 764: part 1 | part 2 | part 3 | S§9.2 |
|---|---|---|---|---|---|---|---|---|
| `ref` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `cp` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `af` | pass | FAIL | FAIL | not met | pass | FAIL | FAIL | not met |
| `ss` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `cp+spe` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `cp+af` | pass | FAIL | FAIL | not met | pass | FAIL | FAIL | not met |
| `cp+ss` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `af+ss` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `cp+af+ss` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `cp+af+spe` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `cp+ss+spe` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `cp+af+ss+spe` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |

### 7.6 Sanity checks

1. **The settling procedure reproduces the CPGA report on the 240 core** (`settle240.py`, information). `ref`: 10 of 10 settled, largest \|ΔF\| 0.0079, largest \|ΔEFPD\| 0.42, residual at 8 cycles 0.014 to 0.109 GWd/t (the report: every reference GA design settles, residual 0.01 to 0.11). `cp`: 9 of 10 settled, largest \|ΔF\| 0.0298, largest \|ΔEFPD\| 1.33, residual 0.058 to 0.563 (the report: 3 of 5 CPGA designs settle, ΔF −0.012 and +0.028, every \|ΔEFPD\| below 1.3). So the 560 and 764 failures are not an artefact of the procedure.
2. **Consistency.** All 240 designs give the run file's F_ref and EFPD exactly (difference 0.0) at 8 cycles, and every re-applied record's genome and map equal the stored ones. This confirms the plug-in, the configuration and the genome rebuild (version 1: 234 of 240, Section 6.4).
3. **The reference patterns equal M3.4b Cell R1:** 560 `L_efpd` 1081.68 EFPD, 396.90 past the window (4.06 steps); 764 1146.28 EFPD, 461.49 past (4.72 steps); both in the 4 to 6 bin, `L_extrapolated` true. `L_efpd − window_efpd` equals toybwr's `L_extrap_efpd` within 6e-14 EFPD.
4. **Part 3 does not depend on which history key is used.** With `best_F_ref` (the largest F_ref in the population) in place of `F_ref_of_best`, the count of seeds above the bar is the same in all 24 cells.
5. **Part 5 agrees with compare.** The generation-0 and generation-75 means equal compare's "Mean best F_ref by generation" (same key).

### 7.7 Version 3: part 5 on the 240 and 240-demo blocks, and each demonstration against its default (F-0184); version 4: the worst-state demonstration against `ref` (F-0204)

Both cells ran on 2026-12-10 in a detached worktree at the results commit **981212c** (`/home/user/gatool-proto/m5.5-eng/wt-981`, `git status --porcelain` empty before and after). Every run file they read carries `git_commit` **73bf5bc**, and each cell prints both ids. They read the committed run files only. No GA run and no model evaluation is made. The scripts are kept in `.devteam/gatool/_runs/D-0011-engineer-c2/scripts/` and are printed in full below.

**Cell (a): part 5 on the 240 and 240-demo blocks.** The next cell is `part5_240.py`. It computes part 5 the way `s92.py` and `s92_report.py` do for 560 and 764 (Section 7.5): per seed, the history's `F_ref_of_best` at generation 75 minus that at generation 0; per configuration, the mean best F_ref at both generations, the mean improvement, its sample SD and the seeds with a negative improvement. The seeds come from the file names (F-0141), and the configurations are in the driver's block order.

```python
# part5_240.py
"""Cell 7.7 (a) of run_matrix (version 3, M5.5; F-0184): S§9.2 part 5 on the 240 and 240-demo blocks.  Read only.

Usage:
    python3 -I part5_240.py <worktree at 981212c>

For every configuration of the blocks 240 (the 12 valid combinations) and 240-demo (the five
demonstrations), in the driver's block order (``benchmarks/gatool_matrix.py``, imported from <worktree>),
reads the committed run files ``<worktree>/results/gatool/<block>/<name>/run_seed<k>.json``, with the
seeds taken from the file names (F-0141), and computes part 5 exactly as ``s92.py`` and
``s92_report.py`` do for 560 and 764: per seed, the history's ``F_ref_of_best`` at generation 75 minus
that at generation 0; per configuration, the mean best F_ref at generations 0 and 75, the mean
improvement, its sample SD (n - 1, ``statistics.stdev``) and the seeds with a negative improvement.
No model is evaluated, so no BLAS setting matters.

Prints the commit the worktree is at, the set of ``git_commit`` values of the run files read, and one
Markdown table per block.  Raises AssertionError if a folder lacks seeds 0 to 9 or a history does not
run from generation 0 to 75, and OSError or KeyError on an unreadable or incomplete run file.
"""
import glob
import json
import os
import re
import statistics as st
import subprocess
import sys


def sd(x):
    """Sample standard deviation (n - 1), as s92_report.py, the summary and compare give it."""
    return st.stdev(x) if len(x) > 1 else 0.0


def rows_of(folder):
    """Per-seed (seed, best F_ref at gen 0, at the last gen, first gen, last gen) of one folder, seeds from the names."""
    out = []
    for p in glob.glob(os.path.join(glob.escape(folder), "run_seed*.json")):
        k = int(re.fullmatch(r"run_seed(\d+)\.json", os.path.basename(p)).group(1))
        with open(p) as f:
            r = json.load(f)
        h = r["history"]
        out.append(dict(seed=k, best_0=h[0]["F_ref_of_best"], best_last=h[-1]["F_ref_of_best"],
                        first_gen=h[0]["gen"], last_gen=h[-1]["gen"], commit=r["git_commit"]))
    return sorted(out, key=lambda r: r["seed"])


def main(wt):
    """Print the commit and the part 5 table of each block."""
    sys.path[:0] = [wt, os.path.join(wt, "benchmarks")]
    import gatool_matrix as D
    head = subprocess.run(["git", "-C", wt, "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    print(f"worktree {wt} at {head}")
    commits = set()
    for block in ("240", "240-demo"):
        _, items = D.block_configs(block)
        print(f"\nBlock {block}: part 5, improvement on generation 0 (per seed: best F_ref at generation 75 minus best "
              "F_ref at generation 0, `F_ref_of_best`; a report, not a pass criterion).\n")
        print("| Configuration | mean best F_ref, gen 0 | mean best F_ref, gen 75 | mean improvement | SD | "
              "negative (seeds) |")
        print("|---|---|---|---|---|---|")
        for name, _ in items:
            rs = rows_of(os.path.join(wt, "results", "gatool", block, name))
            assert [r["seed"] for r in rs] == list(range(10)), (block, name)
            assert all(r["first_gen"] == 0 and r["last_gen"] == 75 for r in rs), (block, name)
            commits |= {r["commit"] for r in rs}
            imp = [r["best_last"] - r["best_0"] for r in rs]
            neg = [r["seed"] for r, d in zip(rs, imp) if d < 0]
            print(f"| `{name}` | {st.mean(r['best_0'] for r in rs):.4f} | {st.mean(r['best_last'] for r in rs):.4f} | "
                  f"{st.mean(imp):+.4f} | {sd(imp):.4f} | {', '.join(map(str, neg)) or 'none'} |")
    print(f"\ngit_commit of the run files read: {sorted(commits)}")


if __name__ == "__main__":
    main(sys.argv[1])
```

Printed output (`python3 -I part5_240.py <worktree at 981212c>`):

```text
worktree /home/user/gatool-proto/m5.5-eng/wt-981 at 981212c074f6a4f9a29159e92c67b335362b3a14

Block 240: part 5, improvement on generation 0 (per seed: best F_ref at generation 75 minus best F_ref at generation 0, `F_ref_of_best`; a report, not a pass criterion).

| Configuration | mean best F_ref, gen 0 | mean best F_ref, gen 75 | mean improvement | SD | negative (seeds) |
|---|---|---|---|---|---|
| `ref` | 796.9654 | 799.2361 | +2.2708 | 0.9824 | none |
| `cp` | 797.8540 | 799.2906 | +1.4366 | 1.0229 | none |
| `af` | 796.9654 | 799.0768 | +2.1114 | 1.0953 | none |
| `ss` | 796.9654 | 799.7964 | +2.8310 | 1.0274 | none |
| `cp+spe` | 797.0569 | 799.8378 | +2.7808 | 2.0057 | none |
| `cp+af` | 797.8397 | 799.2256 | +1.3859 | 0.9980 | none |
| `cp+ss` | 797.8540 | 799.7454 | +1.8914 | 1.0874 | none |
| `af+ss` | 796.9654 | 799.7145 | +2.7492 | 0.9685 | none |
| `cp+af+ss` | 797.8397 | 799.9787 | +2.1390 | 1.0592 | none |
| `cp+af+spe` | 797.0569 | 800.3984 | +3.3415 | 2.3328 | none |
| `cp+ss+spe` | 797.0569 | 800.1998 | +3.1429 | 1.5574 | none |
| `cp+af+ss+spe` | 797.0569 | 800.8358 | +3.7789 | 2.0182 | none |

Block 240-demo: part 5, improvement on generation 0 (per seed: best F_ref at generation 75 minus best F_ref at generation 0, `F_ref_of_best`; a report, not a pass criterion).

| Configuration | mean best F_ref, gen 0 | mean best F_ref, gen 75 | mean improvement | SD | negative (seeds) |
|---|---|---|---|---|---|
| `cp+ss+spe_pbpr-worst` | 795.7719 | 801.1124 | +5.3405 | 3.5180 | none |
| `cp+ss+spe_fresh-first` | 796.7751 | 799.5173 | +2.7422 | 1.0711 | none |
| `cp+ss+spe_top-k-elite-3` | 797.0569 | 800.6896 | +3.6326 | 1.8930 | none |
| `ref_heuristics-off` | 799.9702 | 801.1051 | +1.1349 | 0.3080 | none |
| `cp_heuristics-off` | 799.7675 | 800.9161 | +1.1486 | 0.5334 | none |

git_commit of the run files read: ['73bf5bc96c2fc9827e382d15fbe3c0326798d35d']
```

**Cell (b): Welch's t of each demonstration against its default configuration.** The next cell is `welch_demo.py`. It loads each folder with `gatool.compare.load` and computes `gatool.compare.welch` (demonstration minus default) on F_ref, EFPD, cost, PBPR and SDM, with the mean and SD of both samples beside each t. As a check of the method, it recomputes the four Welch lines of the committed 240-demo `comparison.txt` (each demonstration against `cp+ss+spe_pbpr-worst`) and asserts that they are equal to the printed text.

```python
# welch_demo.py
"""Cell 7.7 (b) of run_matrix (version 3, M5.5; F-0184): Welch's t of each demonstration against its default.  Read only.

Usage:
    python3 -I welch_demo.py <worktree at 981212c>

Loads each folder with ``gatool.compare.load`` (the reader ``gatool compare`` uses, so the reported-design
figures are the compare table's) and computes ``gatool.compare.welch(demo, default)`` (demonstration minus
default, the sign convention of compare's Welch lines) on F_ref, EFPD (``L_efpd``), cost, PBPR and SDM,
with ``gatool.compare._col`` giving each column.  Pairs (dispatch D-0011, F-0184):
    240-demo cp+ss+spe_pbpr-worst, cp+ss+spe_fresh-first, cp+ss+spe_top-k-elite-3  against 240 cp+ss+spe;
    240-demo ref_heuristics-off  against 240 ref;
    240-demo cp_heuristics-off   against 240 cp.
Beside each t it prints the mean and sample SD (n - 1) of both samples, as compare prints them.

Sanity check: it recomputes, the same way, compare's committed Welch lines of the 240-demo block (each
demonstration against cp+ss+spe_pbpr-worst) and asserts they equal the lines in
``results/gatool/240-demo/comparison/comparison.txt`` at their printed digits.

Prints the commit the worktree is at and the run files' ``git_commit`` values.  Raises
``gatool.compare.CompareError`` on an unreadable folder and AssertionError if a folder lacks seeds 0 to 9,
the two blocks' model identifiers differ, or the sanity check fails.
"""
import os
import subprocess
import sys

PAIRS = [("cp+ss+spe_pbpr-worst", "cp+ss+spe"), ("cp+ss+spe_fresh-first", "cp+ss+spe"),
         ("cp+ss+spe_top-k-elite-3", "cp+ss+spe"), ("ref_heuristics-off", "ref"), ("cp_heuristics-off", "cp")]
KEYS = [("F_ref", "F_ref"), ("EFPD", "L_efpd"), ("cost", "cost"), ("PBPR", "pbpr"), ("SDM", "sdm")]


def main(wt):
    """Print the commit, the Welch table and the sanity check."""
    sys.path.insert(0, wt)
    import json
    import glob
    import gatool
    from gatool.compare import _col, load, welch
    assert os.path.dirname(os.path.abspath(gatool.__file__)) == os.path.join(os.path.abspath(wt), "gatool")
    head = subprocess.run(["git", "-C", wt, "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    print(f"worktree {wt} at {head}")
    res = os.path.join(wt, "results", "gatool")
    cfg = {}
    for demo, base in PAIRS:
        cfg[demo] = load(f"{demo}={os.path.join(res, '240-demo', demo)}")
        cfg[base] = cfg.get(base) or load(f"{base}={os.path.join(res, '240', base)}")
    for c in cfg.values():
        assert [x["seed"] for x in c["rows"]] == list(range(10)), c["label"]
    models = set().union(*(c["models"] for c in cfg.values()))
    assert len(models) == 1, models
    commits = {json.load(open(p))["git_commit"] for c in cfg
               for p in glob.glob(os.path.join(res, "240-demo" if "_" in c else "240", glob.escape(c), "run_seed*.json"))}
    print(f"model {models.pop()}; git_commit of the run files read: {sorted(commits)}\n")
    print("Welch t of each demonstration against its default configuration (demonstration minus default; "
          "mean ± SD over seeds 0 to 9 of the reported designs; |t| > 2.1 is roughly significant at 5% for "
          "10 against 10 seeds, as compare states).\n")
    print("| Demonstration (240-demo) | Default (240) | " + " | ".join(
        f"{k}: demo | {k}: default | {k}: t" for k, _ in KEYS) + " |")
    print("|---|---|" + "---|---|---|" * len(KEYS))
    for demo, base in PAIRS:
        cells = []
        for _, k in KEYS:
            a, b = _col(cfg[demo], k), _col(cfg[base], k)
            cells += [f"{a.mean():.3f} ± {a.std(ddof=1):.3f}", f"{b.mean():.3f} ± {b.std(ddof=1):.3f}",
                      f"{welch(a, b):+.2f}"]
        print(f"| `{demo}` | `{base}` | " + " | ".join(cells) + " |")
    # sanity check against the committed compare table of the 240-demo block (baseline: its first folder)
    with open(os.path.join(res, "240-demo", "comparison", "comparison.txt")) as f:
        # only the Welch section: the configuration names also start the thermal and extrapolation lines
        text = f.read().split("Welch t of each configuration", 1)[1]
    first = cfg["cp+ss+spe_pbpr-worst"]
    n = 0
    for demo, _ in PAIRS[1:]:
        ts = "   ".join(f"{lab} {welch(_col(cfg[demo], k), _col(first, k)):+.2f}" for lab, k in
                        (("F_ref", "F_ref"), ("L_efpd", "L_efpd"), ("cost", "cost"), ("pbpr", "pbpr"),
                         ("sdm", "sdm"), ("M$/100 EFPD", "cpe")))
        line = next(l for l in text.splitlines() if l.startswith(f"  {demo} *"))
        assert line.split("*", 1)[1].strip() == ts, (line, ts)
        n += 1
    print(f"\nSanity check: {n} of 4 Welch lines of the committed 240-demo comparison.txt (against "
          "cp+ss+spe_pbpr-worst) reproduced exactly.")


if __name__ == "__main__":
    main(sys.argv[1])
```

Printed output (`python3 -I welch_demo.py <worktree at 981212c>`):

```text
worktree /home/user/gatool-proto/m5.5-eng/wt-981 at 981212c074f6a4f9a29159e92c67b335362b3a14
model bwr-toy-2.2.0+data.ad4809074f80; git_commit of the run files read: ['73bf5bc96c2fc9827e382d15fbe3c0326798d35d']

Welch t of each demonstration against its default configuration (demonstration minus default; mean ± SD over seeds 0 to 9 of the reported designs; |t| > 2.1 is roughly significant at 5% for 10 against 10 seeds, as compare states).

| Demonstration (240-demo) | Default (240) | F_ref: demo | F_ref: default | F_ref: t | EFPD: demo | EFPD: default | EFPD: t | cost: demo | cost: default | cost: t | PBPR: demo | PBPR: default | PBPR: t | SDM: demo | SDM: default | SDM: t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cp+ss+spe_pbpr-worst` | `cp+ss+spe` | 800.886 ± 0.699 | 799.565 ± 2.014 | +1.96 | 849.922 ± 52.696 | 801.617 ± 93.966 | +1.42 | 28.820 ± 0.473 | 28.180 ± 1.197 | +1.57 | 0.997 ± 0.031 | 1.049 ± 0.076 | -2.04 | 0.013 ± 0.003 | 0.013 ± 0.007 | -0.18 |
| `cp+ss+spe_fresh-first` | `cp+ss+spe` | 798.345 ± 1.158 | 799.565 ± 2.014 | -1.66 | 529.593 ± 16.873 | 801.617 ± 93.966 | -9.01 | 25.340 ± 0.493 | 28.180 ± 1.197 | -6.94 | 1.070 ± 0.060 | 1.049 ± 0.076 | +0.67 | 0.034 ± 0.007 | 0.013 ± 0.007 | +6.98 |
| `cp+ss+spe_top-k-elite-3` | `cp+ss+spe` | 800.083 ± 1.821 | 799.565 ± 2.014 | +0.60 | 817.787 ± 76.482 | 801.617 ± 93.966 | +0.42 | 28.500 ± 0.950 | 28.180 ± 1.197 | +0.66 | 1.040 ± 0.079 | 1.049 ± 0.076 | -0.26 | 0.013 ± 0.002 | 0.013 ± 0.007 | -0.34 |
| `ref_heuristics-off` | `ref` | 801.105 ± 0.167 | 799.236 ± 0.277 | +18.25 | 857.088 ± 100.997 | 470.523 ± 35.126 | +11.43 | 38.070 ± 2.694 | 25.030 ± 1.447 | +13.48 | 0.962 ± 0.031 | 0.998 ± 0.010 | -3.46 | 0.013 ± 0.002 | 0.039 ± 0.007 | -11.09 |
| `cp_heuristics-off` | `cp` | 800.916 ± 0.480 | 799.291 ± 0.354 | +8.62 | 817.785 ± 192.436 | 488.682 ± 46.784 | +5.26 | 31.600 ± 1.351 | 25.080 ± 0.885 | +12.77 | 0.980 ± 0.029 | 1.003 ± 0.019 | -2.08 | 0.016 ± 0.006 | 0.046 ± 0.008 | -9.22 |

Sanity check: 4 of 4 Welch lines of the committed 240-demo comparison.txt (against cp+ss+spe_pbpr-worst) reproduced exactly.
```

**Sanity checks (version 3).**
1. Cell (a)'s generation-0 and generation-75 means equal the "Mean best F_ref by generation" rows of the committed `comparison.txt` of both blocks, at compare's 3 decimals, for all 17 configurations (for example, 240 `ref` 796.965 and 799.236; 240-demo `cp+ss+spe_pbpr-worst` 795.772 and 801.112).
2. Cell (b)'s means and SDs for the three defaults equal the rows of the committed 240 `comparison.txt` (for example, `cp+ss+spe` F_ref 799.565 ± 2.014, EFPD 801.617 ± 93.966). The demonstrations' means and SDs equal the rows of the committed 240-demo table.
3. Cell (b)'s own check reproduces compare's four committed Welch lines exactly. So the t values above come from the same code and the same data as compare's.
4. Both cells were run twice from a clean start, into two scratch folders. Their outputs were byte-identical (`cmp`).

**Cell (c), version 4: Welch's t of the worst-state demonstration against `ref` (F-0204).** The next cell is `welch_ref.py`, in the manner of cell (b). It loads 240-demo `cp+ss+spe_pbpr-worst` and 240 `ref` with `gatool.compare.load` and computes `gatool.compare.welch` (demonstration minus `ref`) on F_ref, EFPD, cost, PBPR and SDM, with the mean and SD of both samples beside each t. As a check of the method, it recomputes the committed Welch line of `cp+ss+spe` against `ref` in the 240 `comparison.txt` and asserts that it equals the printed text. Spec Section 10.3 item 4 (a) names this one worst-state demonstration, so the cell answers spec Section 11's question for it alone; no new run was made (Team Lead's ruling, D-0013). It ran on 2026-12-10 in the detached worktree `/home/user/gatool-proto/d0013-h1/wt-981` at 981212c, with `gatool` and `toybwr` imported from it (`git status --porcelain` empty before and after). The script is kept in `.devteam/gatool/_runs/D-0013-engineer-h1/scripts/`.

```python
# welch_ref.py
"""Cell 7.7 (c) of run_matrix (version 4, M6.1; F-0204): Welch's t of the worst-state demonstration against ``ref``.  Read only.

Usage:
    python3 -I welch_ref.py <worktree at 981212c>

Loads the 240-demo folder ``cp+ss+spe_pbpr-worst`` and the 240 folder ``ref`` with ``gatool.compare.load``
(the reader ``gatool compare`` uses) and computes ``gatool.compare.welch(demo, ref)`` (demonstration minus
``ref``, the sign convention of compare's Welch lines) on F_ref, EFPD (``L_efpd``), cost, PBPR and SDM, with
``gatool.compare._col`` giving each column.  Beside each t it prints the mean and sample SD (n - 1) of both
samples, as Section 7.7 cell (b) does.  This one pair answers spec Section 11's question for spec Section 10.3
item 4 (a) alone; no other configuration is run under the worst-state rule.

Sanity check: it recomputes, the same way, compare's committed Welch line of ``cp+ss+spe`` against ``ref`` in
``results/gatool/240/comparison/comparison.txt`` and asserts it equals that line at its printed digits.

Prints the commit the worktree is at and the run files' ``git_commit`` values.  Raises
``gatool.compare.CompareError`` on an unreadable folder, and AssertionError if gatool is not imported from the
worktree, a folder lacks seeds 0 to 9, the two folders' model identifiers differ, or the sanity check fails.
"""
import glob
import json
import os
import subprocess
import sys

DEMO, BASE = ("240-demo", "cp+ss+spe_pbpr-worst"), ("240", "ref")
KEYS = [("F_ref", "F_ref"), ("EFPD", "L_efpd"), ("cost", "cost"), ("PBPR", "pbpr"), ("SDM", "sdm")]


def main(wt):
    """Print the commit, the Welch row of the worst-state demonstration against ``ref``, and the sanity check."""
    sys.path.insert(0, wt)
    import gatool
    from gatool.compare import _col, load, welch
    assert os.path.dirname(os.path.abspath(gatool.__file__)) == os.path.join(os.path.abspath(wt), "gatool")
    head = subprocess.run(["git", "-C", wt, "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    print(f"worktree {wt} at {head}")
    res = os.path.join(wt, "results", "gatool")
    cfg = {name: load(f"{name}={os.path.join(res, block, name)}")
           for block, name in (DEMO, BASE, ("240", "cp+ss+spe"))}
    for c in cfg.values():
        assert [x["seed"] for x in c["rows"]] == list(range(10)), c["label"]
    models = set().union(*(c["models"] for c in cfg.values()))
    assert len(models) == 1, models
    commits = {json.load(open(p))["git_commit"] for block, name in (DEMO, BASE, ("240", "cp+ss+spe"))
               for p in glob.glob(os.path.join(res, block, glob.escape(name), "run_seed*.json"))}
    print(f"model {models.pop()}; git_commit of the run files read: {sorted(commits)}\n")
    print("Welch t of the worst-state demonstration against the reference GA (demonstration minus ref; "
          "mean ± SD over seeds 0 to 9 of the reported designs; |t| > 2.1 is roughly significant at 5% for "
          "10 against 10 seeds, as compare states).\n")
    print("| Demonstration (240-demo) | Against (240) | " + " | ".join(
        f"{k}: demo | {k}: ref | {k}: t" for k, _ in KEYS) + " |")
    print("|---|---|" + "---|---|---|" * len(KEYS))
    cells = []
    for _, k in KEYS:
        a, b = _col(cfg[DEMO[1]], k), _col(cfg[BASE[1]], k)
        cells += [f"{a.mean():.3f} ± {a.std(ddof=1):.3f}", f"{b.mean():.3f} ± {b.std(ddof=1):.3f}",
                  f"{welch(a, b):+.2f}"]
    print(f"| `{DEMO[1]}` | `{BASE[1]}` | " + " | ".join(cells) + " |")
    # sanity check against the committed compare table of the 240 block, whose baseline is its first folder, ref
    with open(os.path.join(res, "240", "comparison", "comparison.txt")) as f:
        # only the Welch section: the configuration names also start other lines of the table
        text = f.read().split("Welch t of each configuration", 1)[1]
    ts = "   ".join(f"{lab} {welch(_col(cfg['cp+ss+spe'], k), _col(cfg['ref'], k)):+.2f}" for lab, k in
                    (("F_ref", "F_ref"), ("L_efpd", "L_efpd"), ("cost", "cost"), ("pbpr", "pbpr"),
                     ("sdm", "sdm"), ("M$/100 EFPD", "cpe")))
    line = next(l for l in text.splitlines() if l.split() and l.split()[0] == "cp+ss+spe")
    assert " ".join(line.split()[1:]) == " ".join(ts.split()), (line, ts)
    print("\nSanity check: the Welch line of cp+ss+spe against ref in the committed 240 comparison.txt "
          "reproduced exactly.")


if __name__ == "__main__":
    main(sys.argv[1])
```

Printed output (`python3 -I welch_ref.py <worktree at 981212c>`):

```text
worktree /home/user/gatool-proto/d0013-h1/wt-981 at 981212c074f6a4f9a29159e92c67b335362b3a14
model bwr-toy-2.2.0+data.ad4809074f80; git_commit of the run files read: ['73bf5bc96c2fc9827e382d15fbe3c0326798d35d']

Welch t of the worst-state demonstration against the reference GA (demonstration minus ref; mean ± SD over seeds 0 to 9 of the reported designs; |t| > 2.1 is roughly significant at 5% for 10 against 10 seeds, as compare states).

| Demonstration (240-demo) | Against (240) | F_ref: demo | F_ref: ref | F_ref: t | EFPD: demo | EFPD: ref | EFPD: t | cost: demo | cost: ref | cost: t | PBPR: demo | PBPR: ref | PBPR: t | SDM: demo | SDM: ref | SDM: t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cp+ss+spe_pbpr-worst` | `ref` | 800.886 ± 0.699 | 799.236 ± 0.277 | +6.94 | 849.922 ± 52.696 | 470.523 ± 35.126 | +18.94 | 28.820 ± 0.473 | 25.030 ± 1.447 | +7.87 | 0.997 ± 0.031 | 0.998 ± 0.010 | -0.10 | 0.013 ± 0.003 | 0.039 ± 0.007 | -10.74 |

Sanity check: the Welch line of cp+ss+spe against ref in the committed 240 comparison.txt reproduced exactly.
```

**Sanity checks (version 4).**
1. The means and SDs equal cell (b)'s row for `cp+ss+spe_pbpr-worst` and its rows for `ref` (for example, F_ref 800.886 ± 0.699 and 799.236 ± 0.277).
2. The cell's own check reproduces compare's committed Welch line of `cp+ss+spe` against `ref` exactly (F_ref +0.51). So the t values above come from the same code and the same data as compare's.
3. The cell was run twice from a clean start, into two scratch folders. The outputs were byte-identical (`cmp`).

**What the cells show.** On the 240 core, every combination and every demonstration improves on its generation 0, on every seed. The mean improvement is +1.39 to +3.78 for the 12 combinations and +1.13 to +5.34 for the demonstrations. These are much smaller than on 560 and 764 (+14 to +52), because the 240 core's random generation 0 already scores 796 to 800. Against their defaults, using |t| > 2.1 as compare's rough 5% line:
- `cp+ss+spe_pbpr-worst`: no figure passes the line. F_ref is +1.96 and PBPR is −2.04, both just under it.
- `cp+ss+spe_fresh-first`: shorter cycles, lower cost and higher SDM (EFPD −9.01, cost −6.94, SDM +6.98). F_ref (−1.66) and PBPR (+0.67) are within the scatter.
- `cp+ss+spe_top-k-elite-3`: no figure passes the line.
- `ref_heuristics-off` and `cp_heuristics-off`: higher F_ref (+18.25, +8.62), longer cycles, higher cost, and lower PBPR and SDM. Every figure of `ref_heuristics-off` passes the line (smallest \|t\| 3.46, PBPR). `cp_heuristics-off` passes it on F_ref, EFPD, cost and SDM (+8.62, +5.26, +12.77, −9.22); its PBPR (−2.08) is just within the seed scatter.
- Cell (c), `cp+ss+spe_pbpr-worst` against `ref`: higher F_ref (+6.94), longer cycles (EFPD +18.94), higher cost (+7.87) and lower SDM (−10.74), each past the line. PBPR (−0.10) is within the scatter. So under the worst-state PBPR rule, this SPE combination leads the reference GA in F_ref by more than the seed scatter.

## 8. Conclusions

1. **The matrix is complete and frozen** (C-1.0 passes). Each table has one identifier, and every run file carries the M4.5 commit. `results/gatool/` is committed as it is, with the four compare tables.
2. **S§9.2 is not met on the 560 and 764 cores for any combination**, by the every-seed reading the Team Lead confirmed (F-0128 option 1). These are results, not tool defects. Part 1, the only defect criterion, passes on all 10 seeds of every combination: no reported design breaks a decoder rule in any cycle.
3. **Part 2 (settling) is the broad failure.** The 8-cycle designs on the larger cores are far from settled. Their residual at cycle 8 is 0.08 to 8.2 GWd/t, against 0.01 to 0.56 on the 240 core. Over 24 cycles their F_ref moves by up to 86 and their EFPD by up to 30. The CP genome's designs settle by cycle 24 (residual at 24 cycles at most 0.05 GWd/t). Several reference-genome designs (`ref`, `af`, `ss`, `af+ss`) still have residuals of 1 to 11 GWd/t at 24 cycles. Most failures are in ΔF: 235 of the 236 unsettled designs fail \|ΔF\| < 0.01, and 130 fail \|ΔEFPD\| < 2 (version 1, over 234 consistent designs: 229 of 230, and 125).
4. **Part 3 fails on 560 because the bar is high.** The 560 reference pattern scores F_ref 781.90 with a cycle length extrapolated 4.06 steps past the window. No combination has all 10 seeds above it, and only `ss`, `cp+ss+spe` and `cp+af+ss+spe` have a mean above it. Even at the window end (781.26), the lowest seed of every combination stays below. On 764 the bar is 743.94, and only `af` (one seed, −1.55) and `cp+af` (five seeds) fail.
5. **What the Team Lead decides** (Section 9.1): whether the part 2 and part 3 findings go to Pete. The other readings (a mean over seeds; settling as a reported measurement) are Pete's, to be put to him only with these numbers. F-0154's correction of the Section 9.1 rebuild (technical v9) brings all 240 designs into the check and changes no verdict.
6. **Part 5:** every combination improves on its generation 0 on both cores (means +14 to +52). One seed out of 240 is negative (764 `cp+af` seed 0).
7. **Version 3, for the report (F-0184).** Section 7.7 is the source for the 240 and 240-demo part 5 figures and for the Welch t of each demonstration against its default. Part 5 on 240: every one of the 170 seeds improves on generation 0. Of the three `cp+ss+spe` demonstrations, only `fresh-first` differs from `cp+ss+spe` by more than the seed scatter (EFPD, cost, SDM). Spec Section 11's case, SPE under the worst-state PBPR (`pbpr-worst`), stays within the scatter on every figure, with F_ref (+1.96) and PBPR (−2.04) the nearest to the line. `ref_heuristics-off` differs from `ref` on all five figures. `cp_heuristics-off` differs from `cp` on F_ref, EFPD, cost and SDM, and its PBPR (t −2.08) is just within the seed scatter.
8. **Version 4, spec Section 11's question (F-0204).** The worst-state demonstration `cp+ss+spe_pbpr-worst` leads 240 `ref` in mean F_ref (800.886 against 799.236) by more than the seed scatter (t +6.94), with PBPR (−0.10) within it. This answers the question for spec Section 10.3 item 4 (a) alone: it is the only worst-state run, and no other SPE combination was run under that rule.
9. **Version 5, run times against S-Table 20 (F-0230).**  On the 560 and 764 cores, each S-Table 20 row's measured mean per-seed time is 1.5 to 2.2 times the midpoint of the row's estimate (Section 7.3, cell `ratio_s.py`).  This replaces the unsourced "1.5 to 2.3".  No verdict changes.

## 9. How to reproduce

**Environment.** Python 3.13.18, numpy 2.5.3, scipy 1.18.1, matplotlib 3.11.2, a 4-core machine. **Worktree (version 3, F-0183):** make a detached worktree at 981212c (the results commit; its `gatool/`, `ssga/`, `toybwr/`, `tests/` and `benchmarks/` equal 73bf5bc's, so every run file's `git_commit` is 73bf5bc), with `git worktree add --detach <dir> 981212c`, and use `<dir>` as W below. The commit 73bf5bc itself holds no `results/gatool/`, so a worktree at 73bf5bc has no run files. `git status --porcelain -- gatool ssga toybwr` must be empty, and toybwr 2.2.0 is imported from the worktree's own `toybwr/` (every script asserts this). Versions 1 and 2 ran in `/home/user/gatool-proto/m4.5-wt`, detached at 73bf5bc with the run files present as untracked files before they were committed in 981212c. Set `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1`. The scripts above are kept in `.devteam/gatool/_runs/D-0008-engineer-m4.5c/scripts/` (S below), except version 2's `s92.py` and `s92_report.py`, in `.devteam/gatool/_runs/D-0009-engineer-j/scripts/` (J below). Each one is printed in full in Section 6, so you can recreate them from this notebook. They read the run folders and never write to them. Write their outputs to any scratch folder (mine: `/home/user/gatool-proto/m4.5c/` for version 1, and `/home/user/gatool-proto/d0009j/out/` for version 2's `s92.py` and `s92_report.py`).

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=<D-0008 scripts folder>; J=<D-0009 scripts folder>; K=<D-0011 scripts folder>; H=<D-0013 scripts folder>; L=<D-0014 scripts folder>; W=<worktree at 981212c>; cd <scratch>
python3 -I $S/matrix_check.py $W matrix_check.json > matrix_check.txt        # C-1.0, about 1 min
python3 -I $S/c10_table.py matrix_check.json > c10_table.md                   # table 7.2
nohup python3 -I $J/s92.py $W 560 s92_560.json 2 > s92_560.log 2>&1 &         # parts 1 to 5, 3 to 5 min (both at once)
nohup python3 -I $J/s92.py $W 764 s92_764.json 2 > s92_764.log 2>&1 &         # 3 to 5 min
python3 -I $S/settle240.py $W settle240.json                                  # sanity check 1, under 1 min
python3 -I $J/s92_report.py s92_560.json s92_764.json matrix_check.json > s92_tables.md
python3 -I $K/part5_240.py $W > part5_240.txt                                # Section 7.7 cell (a), seconds
python3 -I $K/welch_demo.py $W > welch_demo.txt                              # Section 7.7 cell (b), seconds
python3 -I $H/welch_ref.py $W > welch_ref.txt                                # Section 7.7 cell (c), version 4, seconds
python3 -I $H/times_s.py $W > times_s.txt                                    # Section 7.3 cell, version 4, seconds
python3 -I $L/ratio_s.py $W > ratio_s.txt                                    # Section 7.3 cell, version 5, seconds
cd $W && for b in 240 240-demo 560 764; do python3 -m gatool compare <name>=results/gatool/$b/<name> ... \
    --out results/gatool/$b/comparison; done                                  # names in the driver's block order
```

For a rerun, give compare's `--out` a scratch folder, so the committed tables stay as they are. The scripts are kept in `.devteam/gatool/_runs/D-0008-engineer-m4.5c/scripts/` (S), `.devteam/gatool/_runs/D-0009-engineer-j/scripts/` (J) `.devteam/gatool/_runs/D-0011-engineer-c2/scripts/` (K, version 3) `.devteam/gatool/_runs/D-0013-engineer-h1/scripts/` (H, version 4) and `.devteam/gatool/_runs/D-0014-engineer-l1/scripts/` (L, version 5).

Every figure in Sections 7.2, 7.5 and 7.7, and every measured per-seed time, seed-hour figure and ratio to S-Table 20's estimates of Section 7.3, is printed by these commands. The results are deterministic: the evaluations use no random numbers, and each design is evaluated alone.

**Rerun from a clean start.** I moved the first outputs aside and reran every command above on 2026-12-10, from `matrix_check.py` to `s92_report.py`, with the compare tables written to a scratch folder. Every output file was byte-identical to the first run (`cmp`), and so was every block's `comparison.txt` against the committed one.

**Version 2 rerun from a clean start.** On 2026-12-10 I ran version 2's `s92.py` for both cores (2 workers each, at the same time) into `/home/user/gatool-proto/d0009j/out/`, and again, from the copies in `.devteam/gatool/_runs/D-0009-engineer-j/scripts/`, into `/home/user/gatool-proto/d0009j/out/run2/`. Both `s92_560.json` and `s92_764.json`, and `s92_report.py`'s `s92_tables.md`, were byte-identical between the two runs (`cmp`). `matrix_check.json` is version 1's (`/home/user/gatool-proto/m4.5c/`); C-1.0, the compare tables and `settle240.py` were not rerun, since version 2 changes none of them. The worktree stayed at 73bf5bc with `git status --porcelain -- gatool ssga toybwr` empty.

**Version 3 run and rerun from a clean start.** On 2026-12-10 I made the worktree `/home/user/gatool-proto/m5.5-eng/wt-981` with `git worktree add --detach ... 981212c`. `git diff --stat 73bf5bc 981212c -- gatool ssga toybwr tests benchmarks` was empty there. I ran `part5_240.py` and `welch_demo.py` into `/home/user/gatool-proto/m5.5-eng/out/`, and again into `out/run2/`. Both outputs were byte-identical between the two runs (`cmp`), and `git status --porcelain` in the worktree stayed empty. I did not rerun Sections 7.2 and 7.5; version 3 changes none of their figures. REV-M5-reruns item 2 reran them at 981212c, and they matched.

**Version 4 run and rerun from a clean start.** On 2026-12-10 I made the worktree `/home/user/gatool-proto/d0013-h1/wt-981` with `git worktree add --detach ... 981212c`. I ran `welch_ref.py` and `times_s.py` (1 process each, no GA run, no model evaluation) into `/home/user/gatool-proto/d0013-h1/out/`, and again into `out/run2/`. Both outputs were byte-identical between the two runs (`cmp`), and `git status --porcelain` in the worktree stayed empty. I did not rerun any other cell; version 4 changes none of their figures.

**Version 5 run and rerun from a clean start.**  On 2026-12-10 the Engineer made the worktree `/home/user/gatool-proto/d0014-l1/wt-981` with `git worktree add --detach ... 981212c`.  `ratio_s.py` (1 process, no GA run, no model evaluation) ran into `/home/user/gatool-proto/d0014-l1/out/`, and again into `out/run2/`.  The two outputs were byte-identical (`cmp`), and `git status --porcelain` in the worktree stayed empty.  No other cell was rerun; version 5 changes none of their figures.
