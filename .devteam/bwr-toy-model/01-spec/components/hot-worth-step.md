---
id: SPEC-COMP-M4.5-HOTWORTH
type: component
author_role: architect
milestone: M4.5
version: 1
status: in-review
owner: team
inputs: ["D-0022 (T-M4.5-2)", "SPEC-TECH-001 (v7.6: 5.5, 5.6, 7.6, 7.7, 9.2, 12)", "SPEC-COMP-M4.4-STAMP (v1.1)", "SPEC-COMP-M4.2-VERIF (v1.1)", "findings/F-0255 (with the Team Lead's D-0016 ruling)", "log/decisions.md (rows 3, 14, 16)"]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, writer, release-manager]
---

# Component note: the hot worth step, `2.0.0-dev.1` (T-M4.5-2)

## 1. What this note is

This note lists every change of the one number-moving step of M4: the hot blade worth, 0.16 → 0.22, at model version `2.0.0-dev.1` (SPEC-TECH-001 5.6, step 2). It lists exactly these changes and nothing else. It also fixes the contents of CALC-009, the step's before/after report (7.7).

The step comes from decision #3 ("update the hot worth to be consistent with literature"). Decision #16 confirms it as the only number-moving change in 2.0.0, at 0.22.

**Terms.**
- **Hot worth:** the data key `control.rod_worth_hot_dk_inf`, the drop in nodal k-inf that a fully inserted blade gives in the hot state (8.5).
- **Step baseline:** the regression baseline pair generated from a number-moving step, here `bwr_toy_regression_baseline_2.0.0-dev.1.npz` and `.json` (7.6).
- **Data hash:** SHA-256 of the canonical JSON of a loaded data file without its `about` key (5.3; SPEC-COMP-M4.4-STAMP 1).
- **Call site:** one of the places in an evaluation that calls the solver seam `ToyBWR._solve` (8.9; SPEC-COMP-M4.4-STAMP 4.3).

## 2. The changes (all of them)

| # | Where | Change |
|---|---|---|
| 1 | `toybwr/data/bwr_toy_data.json`, `bwr_toy_data_560.json`, `bwr_toy_data_764.json` | `control.rod_worth_hot_dk_inf`: 0.16 → 0.22. No other key or value changes |
| 2 | `ssga/data/` (the same three names) | each file copied over from `toybwr/data/`, byte-identical, **in the same commit** as change 1 (9.2) |
| 3 | `toybwr/version.py`, `RELEASED_DATA_SHA256` | the dict is **replaced** by the data hashes of the three new files (SPEC-COMP-M4.4-STAMP 3.1). The Engineer computes each value with `toybwr.data_sha256` from the file in `toybwr/data/` |
| 4 | `toybwr/version.py`, `MODEL_VERSION` | `"1.0.0"` → `"2.0.0-dev.1"`. `__version__` follows, because it is the same object |
| 5 | `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.1.npz` and `.json` (new) | the step baseline, generated from this step by the unchanged generator `tests/make_bwr_regression_baseline.py` (section 3) |
| 6 | `build/calcs/CALC-009-hot-worth-step.ipynb` (new) | the before/after report (section 5) |

**B0 is kept.** `bwr_toy_regression_baseline_v0.npz` and `.json` stay in the repository, unchanged (7.6, "All baseline files stay").

## 3. The step baseline

- **Generator:** `tests/make_bwr_regression_baseline.py`, unchanged. Same loadings, outputs and file format as B0 (7.1 to 7.3).
- **Metadata (`.json`):**
  - the version identifier of the step, `bwr-toy-2.0.0-dev.1+data.<12 hex>` (5.1), with the new 240-core data hash;
  - the commit the baseline was generated from (commit A of section 4);
  - the decision: **#3** (`log/decisions.md` row 3). Where the format has room for a note, it adds "0.22 confirmed as the only number-moving change, #16";
  - the data hashes of the three new files, so that the B-5.6 message can name the version a file belongs to (7.6).
- **Which reader uses it.** Under the baseline rule (SPEC-COMP-M4.4-STAMP 7.1), `MODEL_VERSION` `2.0.0-dev.1` with the file present gives the tag `2.0.0-dev.1`. The reader then checks that the identifier's `MODEL_VERSION` part is `2.0.0-dev.1`. No reader code changes.

## 4. Commits

The metadata records the commit the baseline came from, so the baseline cannot be in that same commit. I use two commits on `toybwr-hardening`:

1. **Commit A:** changes 1 to 4 together. At A, the lock stops with the rule-5 message of SPEC-COMP-M4.4-STAMP 7.1 ("no regression baseline for model version 2.0.0-dev.1 ..."). That is by design: it shows the reader will not fall back to `_v0`. A is not tagged.
2. **Commit B:** change 5, generated from a clean checkout of A. The lock passes 19 of 19 through both readers. `2.0.0-dev.1` is tagged on B.

CALC-009 (change 6) can land in B or later. It compares the 1.0.0 tag with the B tag.

SPEC-COMP-M4.4-STAMP 8 asks for the lock to pass at each commit. Commit A is the one exception, for the reason above.

## 5. CALC-009 contents

Template C13. One machine, both versions in two worktrees: the 1.0.0 tag and the `2.0.0-dev.1` tag (7.7). In this order:

1. **Change and versions:** decision #3 (0.22 confirmed by #16); what changed (section 2 of this note); both identifiers and both commits.
2. **Reference loading, each core:** `L_efpd`, `shortfall`, `pbpr`, `rpf_max`, `sdm`, `k_stuck`, `R`, `cost`, `n_fresh`, `cv`, and per state `keff` and `rod_x`, as old / new / difference.
3. **Regression loadings and 300 random-key loadings per core** (`default_rng(3240)`, `3560`, `3764`): per scoring output, the largest and the median absolute change; the counts of loadings that change feasibility (cv = 0 ↔ cv > 0) and that cross the 620 EFPD target.
4. **Rank agreement:** Kendall tau and top-10% overlap of (a) the BWR-cost and BWR-margin orderings of the 300 random loadings (lexicographic on cv, then c), and (b) the reference GA fitness `F` of a seeded population of 75 genomes (`reference_ga.reference_genome` plus 74 `random_genome` draws from `default_rng(2026)`, as CALC-002), over the default 8 cycles on the 240 core.
5. **Core maps (240 core, reference loading):** rodded relative power at BOC and at the state of highest PBPR, and the rod insertion fractions, old and new.
6. **For a solver change:** does not apply. The notebook says so in one line: no solve method changes in this step.
7. **Comparability statement:** results scored by 1.0.0 and by `2.0.0-dev.1` are not mixed in one comparison; the identifier tells them apart.
8. **Solves and iterations per call site (7.7 item 9; the Team Lead's ruling on F-0255 item 2).** Section 6.

## 6. The counts section (F-0255 item 2)

**What is counted.** For each call site of 8.9 (Haling, all-rods-out, rod search, predictor, cold stuck-rod), on each version:
- **solves:** the number of seam calls;
- **row solves:** the sum over those calls of the rows solved (P of the call);
- **iterations:** the sum over those calls of the iterations each call made.

Each count gets its value on 1.0.0, its value on `2.0.0-dev.1`, and the relative change, (new − old) / old.

**Where.** At each entry point of the SPEC-TECH-001 11.2 table, with the inputs 11.2 fixes for it. As F-0255 quotes 11.2 (v7.1), those are `evaluate_patterns` at P = 75 and 100 and `evaluate_population` at P = 75, on the 240, 560 and 764 cores. If 11.2 now lists other rows, 11.2 wins.

**How.** A recorder wraps the instance's `_solve` (SPEC-COMP-M4.4-STAMP 4.5) and passes every call through unchanged. It finds the call site from the calling function. It counts iterations with the same instrument that CALC-006 v4 uses for V-13 (b) (SPEC-COMP-M4.2-VERIF 5, assertion 3). The notebook shows that the recorder changes nothing: each entry point's results with and without it are equal under `np.array_equal`.

**Why counts, not times.** The counts are exact and repeat on any machine (11.1 rule 7), so no timing window is needed.

**The 2% wording.** If any count at any entry point changes by more than 2% (in either direction), CALC-009 says so in its conclusions and names the rows. CALC-004 (final) then says in words that B_h covers the hot-worth work change as well as the hardening (11.2). This is information, not a new bar. If no count changes by more than 2%, CALC-009 says that too.

CALC-004 (final) cites this section beside window WT-h.

## 7. What does not change

- Every other data key, `limits.rod_worth_dk_inf` included (stays 0.16; 5.6 step 2) and the cold worth (stays 0.16; 12, AC-14 item 1).
- The `about` key of each data file. If it states the hot worth value, the Engineer reports that to the Team Lead rather than editing it in this step.
- Any code, test, message, generator or reader. The solve method stays v0's (`cheb-v0`, decision #16).
- The stored adversarial set (SPEC-COMP-M4.2-VERIF 6.3).

## 8. What the build must show (done when)

The assignment points to the done-when of PLAN-TASKS-001 v6.2. I was not given the task plan, so I state what the spec and this note require. If v6.2 says more, v6.2 wins.

1. CALC-005 reproduces 0.22 (5.6 step 2 gate; F-0040).
2. The changes of section 2 are all there, and nothing else changed (`git diff` 1.0.0..B lists only the files of section 2).
3. `tests/test_bwr_toy_data_copies.py` passes: the six files are byte-identical in pairs and hash to the new `RELEASED_DATA_SHA256` (9.2).
4. At B, `python -m pytest tests` and `python -m pytest toybwr/tests` pass unchanged (5.6, "Risks to check at each step"); the lock passes 19 of 19 through both readers against `_2.0.0-dev.1`; `_v0` is still in the repository.
5. On the B0 cases, `n_solve_unconverged` is all 0 and `search_converged` all True at `2.0.0-dev.1`; the Test Engineer reports the counts.
6. CALC-009 holds sections 5 and 6 and has been run end to end.

## 9. Riskiest assumption

That the hot worth step changes the numbers and nothing else: no code or test pins a value that depends on 0.16 hot worth, and every rod search still converges at 0.22. The test is items 4 and 5 of section 8. CALC-009 item 3 shows the size of the change, and section 6 shows whether the solve work changes.

## 10. For the Writer

- The manual's numbers are those of the final version 2.0.0, which carries this step's numbers (12, "Versions"). It does not describe `2.0.0-dev.1`.
- AC-14 item 1 (12): the hot worth is 0.22; the cold worth stays 0.16.

## 11. Proposed glossary entries

- **Hot worth:** the drop in nodal k-inf that a fully inserted control blade gives in the hot state (`control.rod_worth_hot_dk_inf`; 0.22 from 2.0.0).
- **Step baseline:** the regression baseline generated from one number-moving step, named by its model version.
- **Call site:** one place in an evaluation that calls the solver seam.
