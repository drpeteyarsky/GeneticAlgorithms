---
id: SPEC-TECH-001
type: spec-technical
author_role: architect
milestone: MC-02
version: 7.27
status: in-review
owner: team
inputs: ["D-0050 (T-MC02-2)", log/feedback/FB-0002.md, log/feedback/FB-0003.md, "log/decisions.md (rows 31, 32, 33)", findings/F-0700, findings/F-0780, "SPEC-COMP-MC02-LOADINGS (v1, written with this version)", "SPEC-COMP-MC02-EXTRAP (v1, written with this version)", "build/calcs/CALC-021-proto-extrapolation.ipynb", "SPEC-BEH-001 (v5.9)", "toybwr/ and tests/ at b1a28ca (read only)", "D-0046 (T-MC01-2h)", "log/decisions.md row 26 and the Liaison's ruling within it", "SPEC-COMP-MC01-FUELLIB (v1.4, written with this version)", "build/calcs/CALC-019-depletion-window-prototype.ipynb", findings/F-0595, findings/F-0596, findings/F-0564, "D-0043 (T-MC01-2e)", "SPEC-COMP-MC01-FUELLIB (v1.3, written with this version)", findings/F-0490, findings/F-0486, "D-0042 (T-MC01-2d)", "SPEC-COMP-MC01-FUELLIB (v1.2, written with this version)", findings/F-0431, findings/F-0433, findings/F-0440, findings/F-0442, findings/F-0444, "D-0040 (T-MC01-2)", "log/decisions.md (rows 24 and 25)", findings/F-0406, findings/F-0407, findings/F-0408, "SPEC-COMP-MC01-FUELLIB (v1, written with this version)", "SPEC-BEH-001 (v5.7)", "toybwr/ and tests/ at 2.0.0 (read only)", "D-0035 (T-M4.13-2)", "D-0034 (T-M4.13-2)", "log/decisions.md (rows 18, 19, 20)", "SPEC-COMP-M4.13-CELLS (v1, written with this version)", "findings/F-0376", "findings/F-0377", "findings/F-0378", "build/prototypes/cells/NOTE-T-M4.13-3.md", "build/prototypes/cells/NOTE-T-M4.13-4.md", "SPEC-TECH-001 (v7.17)", "findings/F-0365 (QA: 12.1.2 against docs commit 25ca531)", "findings/F-0362 (a2, a3, a4)", "docs commit 25ca531 (manual 12.1 and Table 12-1; user guide, flux-error paragraphs; read only)", "D-0031 v1.1 addendum (F-0356 items 1 and 5; close F-0293)", "log/decisions.md (row 17, rewritten into its columns)", "findings/F-0293", "findings/F-0356 (with the Team Lead's D-0031 rulings)", "SPEC-COMP-M4.5-HOTWORTH (v1.2)", "D-0031 (the Team Lead's assignment to the Architect: decision #17 final text, option (0); clear every PENDING (decision #17) mark; close F-0337 and the findings #17 held)", "log/decisions.md (row 17, decision #17)", "findings/F-0299", "findings/F-0300", "findings/F-0337", "SPEC-BEH-001 (v5.2)", "SPEC-COMP-M4.12-FINAL (v1.4)", "SPEC-COMP-M4.2-VERIF (v1.3)", "SPEC-TECH-001 (v7.14)", "D-0029 (the Team Lead's assignment to the Architect: F-0343 as ruled; close F-0342 as finder)", "findings/F-0343 (with the Team Lead's D-0029 ruling)", "findings/F-0342 (with the Engineer's resolution and follow-up)", "SPEC-BEH-001 (B-8.2)", "SPEC-TECH-001 (v7.13)", "D-0028 (the Team Lead's assignment to the Architect, item 1: F-0327 Q-5 reopened; spec text only, no re-time)", "findings/F-0327 (Q-5, reopened by QA in D-0027)", "findings/F-0296 (item 3, with QA's D-0023 confirmation)", "CALC-004 (v3: header table, Inputs row \"Version under test C (hd)\", Assumptions of part B, Step 7 with its recorded output, Conclusion 7)", "SPEC-TECH-001 (v7.12)", "D-0026 (the Team Lead's items 1 and 4: the validity rule with named paths; F-0327 Q-5, the carry-over rule; F-0315 closed, the tag on c477d3b)", "findings/F-0327 (Q-5)", "QA-REVIEW-M4.9 (v1: 1, 4.2, 6, 7)", "SPEC-COMP-M4.12-FINAL (v1.3; v1.4 written with this version)", "SPEC-COMP-M4.9-INTEG (v1; v2 written with this version)", "findings/F-0325", "SPEC-TECH-001 (v7.11)", "D-0025 follow-up (the Liaison's note: SPEC-TECH-001 v7.11, text only; the Team Lead's ruling on F-0315, option (A), and his phase 3 ruling on the integration timing runs)", "SPEC-COMP-M4.12-FINAL (v1.3)", "SPEC-COMP-M4.9-INTEG (v1: 7.1, for what commit c477d3b holds)", "SPEC-TECH-001 (v7.10)", "D-0025 (the Team Lead's assignment to the Architect: FINAL v1.2 for F-0311 and F-0314 items 1 and 4 and F-0309; F-0310 item 4; decision #17 if answered)", "findings/F-0309 (with the D-0025 triage note)", "findings/F-0310 (with the D-0025 triage note)", "findings/F-0311 (with the D-0025 triage note)", "findings/F-0314 (with the D-0025 triage note)", "SPEC-COMP-M4.12-FINAL (v1.1)", "SPEC-COMP-M4.2-VERIF (v1.3)", "log/decisions.md (rows 1 to 16)", "SPEC-TECH-001 (v7.9)", "D-0024 (the Team Lead's assignment to the Architect: the rulings on F-0298 and F-0306, and F-0307 item 6)", "findings/F-0298 (with the D-0024 triage note)", "findings/F-0306 (with the D-0024 triage note)", "findings/F-0307 (with the D-0024 triage note)", "CALC-006 (v4.3)", "SPEC-COMP-M4.2-VERIF (v1.2)", "SPEC-COMP-M4.5-HOTWORTH (v1.1)", "SPEC-COMP-M4.8-DOCS (v1)", "SPEC-TECH-001 (v7.8)", "D-0023 (the Team Lead's assignment to the Architect: the F-0304 ruling, F-0305, and decision #17 option (0), provisional)", "findings/F-0299 (with the D-0023 triage note)", "findings/F-0300 (with the D-0023 triage note)", "findings/F-0304 (with the Team Lead's D-0023 ruling)", "findings/F-0305 (with the D-0023 triage note)", "CALC-006 (v4.2)", "SPEC-COMP-M4.5-HOTWORTH (v1)", "SPEC-COMP-M4.12-FINAL (v1)", "SPEC-COMP-M4.2-VERIF (v1.2)", "SPEC-TECH-001 (v7.7)", "D-0022 (the Team Lead's assignment to the Architect: T-M4.5-2, T-M4.12-2, and F-0293 and F-0296 item 2, provisional on decision #17)", "findings/F-0293 (with the D-0022 triage note)", "findings/F-0296 (with the D-0022 triage note)", "findings/F-0255", "findings/F-0287", "SPEC-COMP-M4.2-VERIF (v1.1)", "SPEC-COMP-M4.4-STAMP (v1.1)", "log/decisions.md (rows 3, 14, 16)", "SPEC-TECH-001 (v7.6: 5.5, 5.6, 7.6, 7.7, 9.2, 12)", "D-0021 (the Team Lead's assignment to the Architect, items 1 to 3: the 4.3 alignment with F-0022 A, the seam call form as built, and F-0287 option 1, provisional on decision #17)", "findings/F-0287 (with the Team Lead's D-0021 triage note)", "build/notes/K5-build-details.md", "SPEC-COMP-M4.3-CHECKS (v1.1)", "SPEC-COMP-M4.4-STAMP (v1.1)", "SPEC-TECH-001 (v7.5)", "D-0020 (the Team Lead's assignment to the Architect: the rulings on F-0279, F-0280 (option 1), F-0281 (items 1 to 5) and the WT-d length (option (b)))", "findings/F-0279 (with the Team Lead's D-0020 triage)", "findings/F-0280 (with the Team Lead's D-0020 triage)", "findings/F-0281 (with the Team Lead's D-0020 triage)", "CALC-004 (v1)", "SPEC-COMP-M4.3-CHECKS (v1)", "SPEC-COMP-M4.4-STAMP (v1)", "SPEC-COMP-M4.2-VERIF (v1)", "SPEC-TECH-001 (v7.4)", "D-0018 (the Team Lead's assignment to the Architect: T-M4.10-2, the F-0267 close and the F-0271 ruling)", "findings/F-0267 (with the Test Engineer's D-0017 check)", "findings/F-0271 (with the Team Lead's D-0018 ruling)", "docs/fragments/M4.8-batch-dependence.md (v2)", "build/prototypes/split/ (M3.5 records)", "QA-REVIEW-M4.1-lock", REL-BRANCH-001, "SPEC-TECH-001 (v7.3)", "D-0017 (the Team Lead's assignment to the Architect, items 1 and 2: the F-0136 confirmation and the F-0260 ruling)", findings/F-0260, findings/F-0136, "CALC-001 (v3)", "SPEC-COMP-M4.1-LOCK (v1)", "SPEC-TECH-001 (v7.2)", "D-0016 (the Team Lead's assignment to the Architect, item 4 and item 5: decision #16 and the F-0255 ruling)", "log/decisions.md (row 16)", "findings/F-0255 (with the Team Lead's D-0016 ruling)", "findings/F-0144 (option C text)", "SPEC-TECH-001 (v7.1)", "D-0015 (the Team Lead's assignment to the Architect: his rulings on F-0251 items 2, 3, 5 and 6, and the F-0254 check)", "findings/F-0251 (with the Team Lead's D-0015 ruling)", findings/F-0254, "findings/F-0246 (closed)", "PLAN-TASKS-001 (v6: section 6 and 6.13)", "log/decisions.md (rows 13 and 15)", "SPEC-TECH-001 (v7)", "D-0014 (the Team Lead's assignment to the Architect, items 1 to 7, with the rulings on F-0241, F-0246 and F-0247 and the T-M3.6-8 adoption call as the assignment states them)", "log/decisions.md (rows 14 and 15)", "CALC-007 (v5: Conclusions, the D-0013 timing sections and their recorded outputs)", QA-RERUN-CALC-007, F-0210, F-0240, F-0241, F-0246, F-0247, "SPEC-TECH-001 (v6.3)", "SPEC-BEH-001 (v4)", "D-0013 (the Team Lead's assignment T-M3-4 and rulings, as the assignment and the triage notes of F-0135, F-0142, F-0143, F-0210, F-0229 and F-0240 give them)", "log/decisions.md (row 14, decision #14)", F-0135, F-0142, F-0143, F-0210, F-0229, F-0240, "CALC-007 (recorded V-13 outputs: M3.3, M3.6 and D-0012 cells)", "SPEC-TECH-001 (v6.2)", "D-0012 (Team Lead's rulings, as quoted in F-0208, F-0210 and F-0225)", F-0208, F-0210, F-0213, F-0225, "build/prototypes/solver/investigate-F-0225/summary.txt", "SPEC-TECH-001 (v6.1)", "D-0011 (Team Lead's rulings)", CALC-008 (v2), QA-RERUN-CALC-008-v2, class-check-fix-note-D-0010, CALC-003 (v2), CALC-012 (v2), F-0082, F-0168, F-0176, F-0190, F-0191, F-0192, F-0193, F-0194, F-0199, F-0204, F-0205, F-0207, SPEC-TECH-001 (v6), CALC-011 (v3), QA-RERUN-CALC-011 (v2 addendum), "D-0010 (notes sections 2 and 3)", F-0127, F-0161, F-0164, F-0165, F-0167, F-0179, F-0180, F-0181, F-0186, F-0187, F-0189, F-0190, SPEC-TECH-001 (v5.1), F-0177, BRIEF-001 (v5), SPEC-BEH-001 (v4), SPEC-TECH-001 (v4), PLAN-MS-001 (v4), CALC-003 (v1), CALC-008 (v1), CALC-011 (v1), RCR-002, F-0040, F-0142, F-0143, F-0144, F-0147, F-0148, F-0150, F-0152, F-0153, F-0156, F-0157, F-0158, F-0163, F-0164, "Decision 3 (D-0009)", D-0009, "v7.25: D-0051 (Notes section 1)", "D-0052 (T-MC02-2b)", "SPEC-COMP-MC02-LOADINGS v1.1", "SPEC-COMP-MC02-EXTRAP v1.1", findings/F-0782, findings/F-0790, findings/F-0854, "v7.26: D-0054 (T-MC02-2c items A and B; Notes section 1)", findings/F-0811, findings/F-0860, "SPEC-COMP-MC02-EXTRAP v1.2 (3.7)", "SPEC-COMP-MC02-LOADINGS v1.2 (3.6)", "v7.27: D-0055 (T-MC02-2d)", "SPEC-COMP-MC02-EXTRAP v1.3 (3.7)", "repository commit D2 3ab1fdf (git log --stat 433a6d5..3ab1fdf)"]
visible_to: [team-lead, architect, planner, engineer, test-engineer, qa-reviewer, writer, researcher, release-manager]
---

# Technical specification: toy BWR core model, hardened for GA comparisons

## 0. Change notes

### 0.0000000000000000000000000000000000 Version 7.27 (dispatch D-0055, task T-MC02-2d, cycle MC-02, release 2.2.0, 2026-12-09)

Text only, following SPEC-COMP-MC02-EXTRAP v1.3. No rule, key, value, message rule or test behaviour changes.

| Section | Change | Basis |
|---|---|---|
| 5.6 step 6 and the v7.24 sequence paragraph | D2 `3ab1fdf` follows D in the commit list: D and D2 are the docs commits; D2 is from D-0055, its parent is D, and it touches `docs/` only | D-0055 T-MC02-2d; F-0811; EXTRAP 3.7 |

### 0.000000000000000000000000000000000 Version 7.26 (dispatch D-0054, task T-MC02-2c, cycle MC-02, release 2.2.0, 2026-12-09)

Text only, following SPEC-COMP-MC02-EXTRAP v1.2 and SPEC-COMP-MC02-LOADINGS v1.2. No rule, key, value, message rule or test behaviour changes.

| Section | Change | Basis |
|---|---|---|
| 5.6 step 6 and the v7.24 sequence paragraph | The commits in order, L, X, K, S, M, S2, D, with what each touches; S2 is the listings commit (a commit cannot pin its own hash); the tag `2.2.0` goes on M `576c314`, the last code commit; K stays the lock switch; precedents 2.0.0 and 2.1.0; the Release Manager tags locally, the customer pushes | D-0054 items A and B, Notes 1; F-0811, F-0860; EXTRAP 3.7 |
| 17 (intro), 17.3 | The component notes are at v1.2; the tag on M | D-0054; F-0811 |

### 0.00000000000000000000000000000000 Version 7.25 (dispatch D-0051 and D-0052, task T-MC02-2b, cycle MC-02, release 2.2.0, 2026-12-09)

Text only, following SPEC-COMP-MC02-LOADINGS v1.1 and SPEC-COMP-MC02-EXTRAP v1.1. No rule, key, value, message rule or test behaviour changes.

| Section | Change | Basis |
|---|---|---|
| 4.2, E-L20 row | The example's stored value is 0.24531 (one that fails the check), as the tests use | F-0790; LOADINGS 3.4 |
| 5.6 step 6 | The gate cites the Team Lead's ruling on F-0782 by dispatch: D-0051 | D-0051; EXTRAP 3.7 |
| 17 | The component notes are at v1.1; 17.1 cites the sources and the full-length-rod simplification; 17.4 records the ruling and the measured ranking | D-0051, D-0052; LOADINGS 3.2; EXTRAP 3.4, 9 |

### 0.0000000000000000000000000000000 Version 7.24 (dispatch D-0050, task T-MC02-2, cycle MC-02, release 2.2.0, 2026-12-09)

Assembly loadings (FB-0002, decisions #31 and #32) and the uncapped cycle-length extrapolation (FB-0003, decision #33), release 2.2.0 (minor). Designs: SPEC-COMP-MC02-LOADINGS v1 and SPEC-COMP-MC02-EXTRAP v1; evidence: CALC-021-proto. The extrapolation's proceed rule is with the Team Lead (F-0782) before commit X.

| Section | Change | Basis |
|---|---|---|
| 3.3 | `fuel_loadings(types=None)` | FB-0002, #31; LOADINGS 3.5 |
| 3.4 | `L_efpd` uncapped; new keys `L_extrapolated`, `L_extrap_efpd` | FB-0003, #33; EXTRAP 3.2, 3.5 |
| 3.5 | `loading_basis`, `u235_kg_per_m`, `gd2o3_kg_per_m`; A/B `gd2o3_wt_pct` 5.0 and 3.75 | FB-0002, #31, #32; LOADINGS 3.1 to 3.3 |
| 4.2, 4.3 | E-L19, E-L20; E-E13, E-E14 | FB-0002, #31; LOADINGS 3.4, 3.5 |
| 5.5 | row: a customer-approved number-moving change inside a MINOR maintenance release | FB-0003, #33; EXTRAP 3.7 |
| 5.6 | step 6: `2.2.0` (via `2.2.0-dev.1` at commit L) | FB-0002, FB-0003, #31 to #33 |
| 7.4, 7.6, 7.7 | lock limits of the new keys; `_2.2.0`; CALC-021 | FB-0003, #33; EXTRAP 5, 6, 8 |
| 8.6 | Eq. 10, the cycle-length extrapolation | FB-0003, #33; EXTRAP 3.2 |
| 9.2 | the third planned data change (CALC-020, commit L) | FB-0002, #31 |
| 15, 16.7, 17 (new) | traceability; the `"all"` cap statement; the 2.2.0 summary | #31 to #33 |

### 0.000000000000000000000000000000 Version 7.23 (dispatch D-0046, task T-MC01-2h, cycle MC-01, 2026-12-08)

The longer depletion window on a problem with a choice of fresh types, rule (a), in force: decision #26 (option 0, "Longer window when types are chosen") and the Liaison's ruling within it. The design, the Engineer actions, the test rows and the doc places are in SPEC-COMP-MC01-FUELLIB v1.4 (sections 0, 3.4.1 to 3.4.3, 7, 9). Evidence: CALC-019. No data file, data hash, baseline, identifier rule or version changes (2.1.0). The behaviour spec is not edited; FUELLIB 9.2 gives the proposed B-item wording.

| Section | Change | Basis |
|---|---|---|
| 3.2 `n_steps` row | Its value is the problem's depletion window: `LIBRARY_N_STEPS` (11, a `toybwr.model` constant) when the choice holds a library type (`"library": true`), otherwise the file's `cycle.n_steps`. The file's value stays readable as `data["cycle"]["n_steps"]` | #26; FUELLIB 3.4.1 |
| 3.4 | S in the shapes is the problem's `n_steps`; the cycle-length cap is (S + 2) · dE · EFPD per GWd/t (880.43 or 1271.74 EFPD) | FUELLIB 3.4.1 item 3 |
| 4.2 E-L15 row | Checked at the effective `n_steps`, after it is set; expression and message unchanged | #26 ruling; FUELLIB 3.4.1 item 1 |
| 4.2 E-L18 row | The three F-0564 messages (letter case of "all"; "all" in a list) | F-0564; FUELLIB 3.3 |
| 8.6 | The depletion bullet names the window rule | FUELLIB 3.4.1 |
| 16.3, 16.7 (new) | The window under a selection, and the two stated limitations | FUELLIB 3.4.1 to 3.4.3; F-0595, F-0596 |

### 0.00000000000000000000000000000 Version 7.22 (dispatch D-0043, task T-MC01-2e, cycle MC-01, 2026-12-08)

Wording only, following SPEC-COMP-MC01-FUELLIB v1.3 (its section 0 holds the Engineer actions). No interface, data value or check result changes. The behaviour spec is unchanged.

| Section | Change | Basis |
|---|---|---|
| 4.4 | Argparse's own usage text and program name are outside the 2.0.0 byte promise of FUELLIB 3.5; standard output, the `model:` line and every `error:` line stay byte-identical | F-0490; FUELLIB 3.5 |
| 9.7 | The two commands' standard error may differ by argparse's program name (`bwr_toy.py` against `python -m toybwr`), in the usage line and in argparse's `<prog>: error:` line, as at 2.0.0; the comparison of the two commands (adapter test, TEST-PLAN-MC01 MC-5) allows for it | F-0490 |
| 3.3 `reference_keys()` row | No change: the row names `ValueError` and quotes no message; the new message under a selection (FUELLIB 3.3) is a `ToyBWRInputError`, which is a `ValueError` | F-0486 |

### 0.0000000000000000000000000000 Version 7.21 (dispatch D-0042, task T-MC01-2d, cycle MC-01, 2026-12-08)

Message texts only, following SPEC-COMP-MC01-FUELLIB v1.2 (its section 0 holds the Engineer actions). No interface, data value or check result on the shipped files changes. The behaviour spec is unchanged.

| Section | Change | Basis |
|---|---|---|
| 4.2 E-L12 | The undefined-type message lists the types the inventory may use (the non-library types): `(the inventory may use: A, B)`, not every defined type | F-0431; FUELLIB 3.8 |
| 4.2 E-L16 | Both directions of "exactly when" have a message; a type with Gd must also have `k_peak` > `k0` (B-13.8 item 2) | F-0433, F-0440; FUELLIB 3.8 |
| 4.2 E-L17 | Example value `1.30` → `1.3` (values print as the parsed file value) | F-0433; FUELLIB 3.8.1 |
| 4.3 E-E05 | Name lists are written in full, in index order, whatever their length | F-0444; FUELLIB 3.8.1 |
| 4.4 | A missing value of `--fresh-types` gives argparse's own error, exit 2 | F-0442; FUELLIB 3.5 |

### 0.000000000000000000000000000 Version 7.20 (dispatch D-0040, cycle MC-01, release 2.1.0, 2026-12-08)

**Decisions #24 and #25 are recorded** (`log/decisions.md` rows 24 and 25). #24 asks for a fuel-type library of 40 fresh types (4.2 to 4.9 wt% U-235, with and without Gd at 2 to 8 wt%), a per-problem choice of the fresh types available, and a library chapter in the docs (F-0406, F-0407, F-0408). #25 reads the Gd levels as wt% Gd2O3 in each of 12 gadolinia rods; A and B stay unchanged, outside the library. The design is in **SPEC-COMP-MC01-FUELLIB v1**; this spec follows it, and section 16 is its summary. Release 2.1.0 is a MINOR version (5.5): additive interface, and the default problem bit-identical to 2.0.0. **The three data files change** (the library is in them), so the data hashes and `RELEASED_DATA_SHA256` change and a new baseline `_2.1.0` is needed, byte-identical in every array to `_2.0.0`.

| Section | Change | Basis |
|---|---|---|
| 2.3 | Four rows: the library in each core file's `fuel_types` with a `library` marker; the inventory rule of a selection; the selection in the identifier; null for A and B's unstated Gd2O3 | #24, #25; FUELLIB 3.1, 3.2, 3.4, 3.6 |
| 3.1, 3.2 | `ToyBWR(path, *, fresh_types=None)`; new attribute `fresh_types`; the rule for `types` and the meaning of `tp`, `n_cand`, `cand_*` and `reference_pattern` under a selection | #24 (F-0407); FUELLIB 3.3, 3.4 |
| 3.5 | New keys `library`, `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods` for every type; the 40 library types; the new `about` text | #24, #25 (F-0406); FUELLIB 3.1, 3.2 |
| 3.6 | `--fresh-types` | #24 (F-0407); FUELLIB 3.5 |
| 4.2, 4.3 | E-L16, E-L17, E-L18, the E-L12 sentence, E-E12 | #24; FUELLIB 3.3, 3.4, 3.8 |
| 5.1, 5.6 | The selection part `.types.<12 hex>` of the identifier; step 5, `2.1.0` | #24; FUELLIB 3.6 |
| 7.6 | Baseline `_2.1.0`, byte-identical to `_2.0.0`; the lock switch | #24; FUELLIB 3.7 |
| 8.4 | "Every fuel type carries gadolinium" holds for A and B only from 2.1.0 | #24, #25 |
| 9.2 | A data change copies the files over (2.1.0 is the second planned one) | #24 |
| 12.2 (new) | The docs of the library and the selection (F-0408) | #24 |
| 13, 14, 15 | Glossary; F-0419 and F-0420; traceability | — |
| 16 (new) | The fuel-type library and the selection, in summary | #24, #25 |

**What I did not change.** The physics, the solve, every tolerance, bar and budget, every frozen name, result key and default, the regression cases, and every `ssga/*.py` file.

**What I read for v7.20.** The inputs listed in SPEC-COMP-MC01-FUELLIB v1, and `toybwr/model.py`, `checks.py`, `cli.py`, `version.py`, the data files and the tests that read data hashes, at 2.0.0, read only.

### 0.00000000000000000000000000 Version 7.19 (CALC-015 Conclusion 8, milestone M4.13, 2026-12-08)

Text only. 8.7 and 12 said that no random loading violates SDM on 2.0.0. They now say that SDM decides no loading's feasibility on any core, because every loading that violates SDM also violates bundle power, with CALC-015's counts. No other fact or digit changes. Decision #20's row stays as logged. SPEC-COMP-M4.13-CELLS v1.2 and SPEC-BEH v5.6 carry the same change.

### 0.0000000000000000000000000 Version 7.18 (dispatch D-0035, milestone M4.13, 2026-12-08)

**Decisions #18, #19 and #20 are recorded** (`log/decisions.md` rows 18 to 20). #18 corrects the control cells: blades centred on the core centre, and no blade in an edge cell with fewer than four assemblies. #19 (option (A) of F-0376): `cell` and `n_cells` follow the corrected cells, a new `cell_bladed` marks the bladed ones, and the GA crosses over on the corrected cells. #20: accept the results; SDM is computed as today and no longer binds; the stuck rod keeps its symmetric-set definition among bladed cells; on 2.x the five 764 maps {330, 331, 332, 333, 340} are held to their measured values. The design is in **SPEC-COMP-M4.13-CELLS v1**; this spec follows it.

This is a number-moving change to the model (B-8.4 (d)), not a solver change. **No data file changes**, and the data hashes stay. No result key changes shape, dtype or meaning.

| Section | Change | Basis |
|---|---|---|
| 3.2 | `cell`, `n_cells`, `cell_onehot`, `cell_size`, `cell_group`, `group_onehot` follow the corrected cells; `cell_group` is −1 on an unbladed cell; new public `cell_bladed` | #18, #19; CELLS 4, 6 |
| 3.10 | `cell` and `n_cells` change value (names and calls unchanged); what the CPGA notice says | #19; CELLS 6 |
| 5.6 | New step 3, `2.0.0-dev.2` (control cells, CALC-015); step 4 is 2.0.0 again, bit-identical to `-dev.2`, with the local tag moved from `c477d3b` to T2 | #18; D-0034; CELLS 7 |
| 6.4 V-13, 6.6.1 | On 2.x from `2.0.0-dev.2`, the maps with their own bounds are {330, 331, 332, 333, 340}; 334, 335 and 339 return to 1e-4. The eight-map table is the `2.0.0-dev.1` record | #20; CELLS 8 |
| 8.1, 8.5, 8.7 | The cell rule; unrodded nodes in the hot and cold maps; the stuck rod among bladed cells; SDM non-binding on 2.0.0 | #18, #20 |
| 12, 12.1.2 | The docs describe the corrected cells and the non-binding SDM; the decision #17 wording now names five maps | #18, #20 |
| 13 | Glossary: bladed cell, unrodded node, stuck rod (symmetric set) | — |
| 14, 14.1, 15 | F-0376 closed; decisions #18 to #20; traceability | — |

**What I did not change.** The node weighting (CELLS 5), the solve, every tolerance, bar and budget, the 1.x V-13 rule, and the data files.

**What I read for v7.18.** The inputs listed in SPEC-COMP-M4.13-CELLS v1, and `toybwr/model.py` and `ssga/reference_ga.py` at `25ca531`, read only.

### 0.000000000000000000000000 Version 7.17 (F-0365, milestone M5, 2026-12-02)

Text only. QA's F-0365: 12.1.2 still gave the docs' wording with internal decision ids and "the customer", and it lacked two points that docs commit 2 (`25ca531`) added under F-0362 (a2 to a4). I aligned 12.1.2 with the shipped wording. No fact, number, digit, bound or rule changes.

| Section | Change | Basis |
|---|---|---|
| 12.1.2, opening | The public docs carry no internal decision id and say "the project lead", defined where it first appears. The spec keeps the ids, in brackets after each quoted passage, for traceability | F-0365; F-0362 a4 |
| 12.1.2, items 1 and 4 | The quoted manual and guide text now follows `25ca531`. It gains the scope of the measured cases and the stored sets ("in the stored difficult-loading and regression sets"), and the sentence that the model gives no per-loading signal of the error. Both rest on 6.6.1 | F-0365; F-0362 a2, a3 |
| 14 | F-0365 closed | — |

**What I read for v7.17.** F-0365, F-0362 (its a2 to a4 rows), and, read only, the manual's 12.1 and Table 12-1 and the user guide's flux-error paragraphs at `25ca531`.

### 0.00000000000000000000000 Version 7.16 (D-0031 v1.1 addendum, milestone M5, 2026-12-02)

Text only. No rule, bound, number or wording the docs must match changes.

| Section | Change | Basis |
|---|---|---|
| 12.1.1, status list | SPEC-COMP-M4.5-HOTWORTH: v1.3, its marks cleared in 7.1 (c), 8 item 4 and 10 | F-0356 item 1 |
| 12.1.2, point 5 | The Liaison rewrote row 17 into its columns, and it now names both worst values (2.2234e-4 warm start, set 330; 1.9026e-4 flat start, set 333). The warning about the old row's "flat 1.4665e-4" is now history | F-0356 item 5 |
| 14 | F-0293 closed by me as finder. F-0356: items 1 and 5 done; it stays open for items 2 to 4 | D-0031 addendum |

**What I read for v7.16.** The D-0031 v1.1 addendum, F-0356 with the Team Lead's rulings, F-0293, SPEC-COMP-M4.5-HOTWORTH v1.2 and the rewritten row 17. The Team Lead agreed with my reading of 6.6.1 rule 6 (F-0356 ruling 6): the 1.x values are final under option (0).

### 0.0000000000000000000000 Version 7.15 (dispatch D-0031, milestone M5, 2026-12-02)

**Decision #17 is recorded.** Pete chose option (0), "Accept measured, document it" (`log/decisions.md` row 17, decision card 12:32Z). The row says: "the eight 764 maps (sets 330-335, 339, 340) are held to their measured per-map bounds (V13_MAP_RECORD, worst warm 2.2234e-4, flat 1.4665e-4); every other map stays at 1e-4; the manual and guide state the measured numbers. Provisional option (0) text becomes final." So I made the provisional option (0) text final and removed every "provisional" and "PENDING (decision #17)" mark from the live text of this spec. No rule, bound, number, bar or budget changes: the text is the one the team has worked to since D-0023 (v7.8) and D-0024 (v7.9).

**What "option (0)" covers on 1.x.** Option (0) as written since v7.8 includes 6.6.1 rule 6: on 1.x the v7.6 text of 6.4 V-13 stands, so the known exception keeps 1.008e-4 flat (compared at 1.0085e-4) and 1.0296e-4 warm (compared at 1.02965e-4). That was F-0287's option 1. It is now final with the rest of option (0). Options 2 and 3 of F-0287 were not chosen.

| Section | Change | Basis |
|---|---|---|
| 6.4 V-13 | The 1.x warm-start paragraph and the 2.x paragraph are final under decision #17; their "provisional" marks and the "if decision #17 records another option" sentences go | decision #17 (row 17) |
| 6.6 | The "by more on that case" clause cites decision #17 instead of "provisional on decision #17" | decision #17 |
| 6.6.1 | Heading and rule heading: final under decision #17, option (0) | decision #17 |
| 12 | The flux-miss guidance to the Writer is final. The manual and the user guide state the 2.0.0 measured numbers. 1.x figures are history | decision #17; D-0031 |
| 12.1, 12.1.1 | Kept as the record of what was provisional, each headed "decided". 12.1.1 gains the status of each place at v7.15 | decision #17 |
| 12.1.2 (new) | **The wording the docs must match**, for the Writer: the manual's flux-error text, its table of the eight maps, and the user guide's sentence | D-0031 ("give the Writer the exact wording") |
| 14 | F-0299 and F-0300 closed; F-0287 decided; F-0293's places all final; F-0356 raised | decision #17 |
| 14.1 | Decision 17: **decided** | decision #17 |
| 15 | Traceability row for decision #17 and D-0031 | — |

Written with this version: SPEC-BEH-001 v5.3 (B-8.0, B-10.4, 1.2 and section 16 quote decision #17), SPEC-COMP-M4.12-FINAL v1.5 (6.1 (c), 7 item 3, 9) and SPEC-COMP-M4.2-VERIF v1.4 (5 assertion 2, 6.3, 9). F-0337 is closed.

**F-0356 (new).** Decision #17 also clears marks in places I was not given, or that other roles own: SPEC-COMP-M4.5-HOTWORTH (7.1 and 8 item 4; an Architect note, but not among my inputs), `toybwr/tests/test_physics.py` and CALC-006 (Test Engineer), the manual and the user guide (Writer). It also asks the owners of F-0287, F-0293 and F-0296 item 2, which #17 held and which I was not given, to close them. And it notes that row 17 of `log/decisions.md` puts the question, the answer and the change in one cell.

**What I did not change.** Every number of 6.6.1, every bound and every rule. Change notes and traceability rows of earlier versions stay as written, including the words "provisional" and "PENDING" where they describe what an earlier version said.

**What I read for v7.15.** `log/decisions.md` (row 17 and the rows it builds on), SPEC-TECH-001 v7.14, SPEC-BEH-001 v5.2, SPEC-COMP-M4.12-FINAL v1.4, SPEC-COMP-M4.2-VERIF v1.3, F-0299, F-0300 and F-0337. I did not read the manual, the user guide, CALC-006, the tests, SPEC-COMP-M4.5-HOTWORTH, F-0287, F-0293 or F-0296.

### 0.000000000000000000000 Version 7.14 (dispatch D-0029, milestone M5, 2026-12-02)

Text only. The Team Lead ruled on F-0343 (D-0029): 7.4 sets the reproducibility limits for the three `solve_core` outputs and the two diagnostic keys, which had a lock tolerance but no limit. I wrote them as ruled. I also closed F-0342 as its finder.

**This reads B-8.2 and changes no behaviour.** Each new limit is one of B-8.2's own classes: k-eff 1 × 10⁻⁵, relative powers 1 × 10⁻⁴, and "counts ... are identical" for the count and the flag. The flux map has no class of its own in B-8.2, so it takes 1e-4, the per-solve bound V-12 applies to the normalised flux (6.4). SPEC-BEH-001 is not changed. No lock tolerance, pass rule, number, bar or budget changes, and decision #17's provisional text stays as v7.13 left it.

| Section | Change | Basis |
|---|---|---|
| 7.4 | A third level, "Reproducibility limit (the B-8.2 ceiling per output)". It names the ceiling as the reproducibility limit that the model-side lock reports when a bit-identity check fails (F-0335), and adds the missing outputs: `solve_core` `keff` 1e-5, `power_map` 1e-4, `flux_map` 1e-4; `n_solve_unconverged` and `search_converged` equal | F-0343, Team Lead's ruling (D-0029); B-8.2; 6.4 V-12 |
| 13 | Glossary: reproducibility limit | — |
| 14 | F-0342 closed; F-0343 written, the Engineer confirms | — |
| 15 | Traceability row for D-0029 | — |

**For the Engineer.** The limits go into `REPRODUCIBILITY_LIMITS` in `toybwr/tests/lock_limits.py`, in the prepared F-0335 change (F-0343 ruling). The Team Lead notes that they match the guide's section 9 table, so the docs need only a check. I did not read the guide, `lock_limits.py` or the F-0335 build note.

**What I read for v7.14.** SPEC-TECH-001 v7.13, SPEC-BEH-001 B-8.2, F-0342 and F-0343.

### 0.00000000000000000000 Version 7.13 (dispatch D-0028, milestone M5, 2026-12-02)

Text only. QA reopened F-0327 Q-5 (D-0027): v7.12 11.2 named the wrong earlier commit for WT-h's checks-alone row, and on the right commit the carry-over rule, as v7.12 wrote it, is not met. I named the commit WT-d timed and widened the rule by one clause, as the Team Lead asked (D-0028 item 1).

**No customer requirement changes here.** No number, bar, budget or verdict changes, and nothing is timed again. Decision #17 is still unanswered, and every text provisional on it stays as v7.12 left it.

| Section | Change | Basis |
|---|---|---|
| 11.2, "Basis on 2.0.0", "Carry-over of a judged row" | **The commit.** WT-d timed `9f31095`, the 1.0.0 candidate when WT-d ran, not the `1.0.0` tag (`b1f1c6f`). The row's application now compares `9f31095` with `c477d3b` | F-0327 Q-5 (reopened); CALC-004 v3 Inputs row "Version under test C (`hd`)" |
| 11.2, same item | **The rule.** A third case: a row also carries over when the code differs only off the timed path, that is, in lines that no timed call of the row runs, and the record shows this with a code-path argument | D-0028 item 1 |
| 11.2, same item | **The argument for `aabce6a`.** The only executable change between `9f31095` and `c477d3b` in the files the row times is the E-E05 float branch of `as_loading` (`aabce6a`). F-0296 item 3 is the code-path argument: no timed call reaches it | F-0296 item 3 (QA confirmed, D-0023) |
| 13 | Glossary: carry-over revised; timed path and code-path argument added | — |
| 14 | F-0327 Q-5 fixed again, QA confirms; F-0342 raised | — |
| 15 | Traceability row for D-0028 item 1 | — |

**F-0342 (new).** CALC-004 v3, the record that carries the row over, gives its reason as "`toybwr/checks.py` is the same at 1.0.0 and `c477d3b`" (header change note, Assumptions of part B, Step 7, Conclusion 7). Under v7.13 the record must name `9f31095` and give the code-path argument for `aabce6a`. Part A's own Inputs row already holds that argument (v2.1), but part B's reason does not point to it. F-0342 asks the Engineer for a text-only fix. The carry-over itself stands.

**What I did not change.** Every other rule, number, bar and budget, every provisional text, and the data-file question of F-0328, which stays with the Team Lead. Change notes of earlier versions stay as written, including v7.12's statement that the row came from WT-d "on `1.0.0`", which v7.13 corrects.

**What I read for v7.13.** SPEC-TECH-001 v7.12, SPEC-BEH-001 v5.1, F-0327 (with QA's D-0027 reopening of Q-5), F-0296 (item 3 and QA's D-0023 confirmation) and CALC-004 v3 (its header table, its Inputs row "Version under test C (`hd`)", the Assumptions of part B, Step 7 and its recorded output, and Conclusion 7). I did not read the code, run git or time anything. The facts about `aabce6a` come from F-0296 item 3 and CALC-004's Inputs row; the facts about `1.0.0` against `c477d3b` come from QA-REVIEW-M4.9 4.2, as v7.12 cited them, and from CALC-004 v3 Step 7.

### 0.0000000000000000000 Version 7.12 (dispatch D-0026, milestone M5, 2026-12-02)

Text only. I named the paths of the Team Lead's validity rule, recorded that the 2.0.0 tag goes on `c477d3b`, and wrote the carry-over rule for a judged timing row (F-0327 Q-5). SPEC-COMP-M4.12-FINAL v1.4 and SPEC-COMP-M4.9-INTEG v2 carry the same validity rule.

**No customer requirement changes here.** No number, bar, budget or verdict changes. SPEC-BEH-001 is not touched. Decision #17 is still unanswered, and every text provisional on it stays as v7.11 left it.

| Section | Change | Basis |
|---|---|---|
| 5.6, step 4 | T, the tag commit, is `c477d3b` | D-0026 item 1; F-0315 closed (A) |
| 11.1, the M4 pre-check table (WT-h row) | Points to the named rule of 11.2 | D-0026 item 1 |
| 11.2, "Basis on 2.0.0", "Which commit" | The validity rule with its paths: `git diff --name-only c477d3b <tag commit> -- toybwr ssga benchmarks tests requirements.txt` lists nothing, with no exclusion. These are "the scripts" of the D-0025 ruling: `benchmarks/`, the generators in `tests/` and the reference GA script. Any other tag commit goes to the Team Lead first | D-0026 item 1 |
| 11.2, "Basis on 2.0.0", new item "Carry-over of a judged row" | A judged row may carry over from an earlier window only if the files it times are byte-identical, or differ only in comments and docstrings, between the two commits, and the record says so. WT-h's checks-alone row carried over on this rule | F-0327 Q-5; D-0026 item 4 |
| 12.1.1 | The FINAL row points to v1.4 | FINAL v1.4 |
| 13 | Glossary: validity rule; carry-over | — |
| 14 | F-0315 closed; F-0325 and F-0327 Q-5 fixed, QA confirms; F-0328 raised | — |
| 15 | Traceability row for D-0026 | — |

**F-0328 (new).** The six data files differ between `1.0.0` and `c477d3b` (the hot worth values), while the checks-alone row's code files do not. The carry-over rule speaks of "the files it times". I read that as code, so the carry-over stands, and I wrote it so. F-0328 asks the Team Lead to confirm that reading.

**What I did not change.** Every other rule, number, bar and budget, and every provisional text. Change notes of earlier versions stay as written, including v7.11's note that I did not name the scripts or T's hash.

**What I read for v7.12.** SPEC-TECH-001 v7.11, SPEC-COMP-M4.12-FINAL v1.3, SPEC-COMP-M4.9-INTEG v1, F-0325, F-0327 and QA-REVIEW-M4.9. The facts about `checks.py` and `model.py` come from QA-REVIEW-M4.9 4.2. I did not read CALC-004, the code, the tests or the tag record.

### 0.000000000000000000 Version 7.11 (D-0025 follow-up, milestone M4, 2026-12-02)

Text only. I brought the FINAL rows and the F-0315 rows up to SPEC-COMP-M4.12-FINAL v1.3, and I wrote in the Team Lead's phase 3 ruling on the integration timing runs. FINAL v1.3 holds the design; this spec only follows it.

**No customer requirement changes here.** No number, rule, bar, budget or verdict changes. SPEC-BEH-001 is not touched. Decision #17 is still unanswered, and every text provisional on it stays as v7.10 left it.

| Section | Change | Basis |
|---|---|---|
| 5.6, step 4 | 2.0.0 is tagged on T, the commit after the Test Engineer's phase-1 commits, not on commit B. B (`4871a68`) stays the lock switch | F-0315 (A); FINAL v1.3 4 |
| 6.10 | The CALC-014 row: its 2.0.0 side is the `2.0.0` tag (T), whose arrays and data are B's | F-0315 (A); FINAL v1.3 5 |
| 11.1, the M4 pre-check table (WT-h row); 11.2, "Basis on 2.0.0" | The integration timing runs may start on `c477d3b` before the tag. They count for 2.0.0 only if `toybwr/`, `ssga/`, `benchmarks/` and the scripts are byte-identical between `c477d3b` and the tag commit. The Release Manager checks this in the tag record | the Team Lead's phase 3 ruling |
| 12.1.1 | The FINAL row points to v1.3. 7 item 3 runs at B and at T | FINAL v1.3 |
| 14 | F-0315: ruled, option (A); written in FINAL v1.3 and here | F-0315 (A) |
| 15 | Traceability row for the D-0025 follow-up | — |

**What FINAL v1.3 says, in short.**
- **The tag.** `2.0.0` goes on **T**, the commit after the Test Engineer's phase-1 commits. Those are `5bba80a` (the manual's figure scripts, under `docs/bwr-toy/manual/` only) and `c477d3b` (the `_2.0.0` metadata pin test, one new test file). `MODEL_VERSION` stays `2.0.0`, and T is not a new model version.
- **6.3, the allowed files.** Between B and T only the pin test file and the figure scripts under `docs/bwr-toy/manual/` may change. Nothing else under `toybwr/` or `ssga/` changes: no data file, baseline, reader, generator or other test.
- **7 item 6, the Release Manager's check.** In the 2.0.0 tag record the Release Manager confirms that the arrays and data are B's: `git diff 4871a68..2.0.0 -- toybwr ssga` touches only the pin test file. The record names that file and the `5bba80a` files, and lists the version-gated skips.

**The phase 3 ruling (integration timing runs).** The M4.9 integration timing runs, which include WT-h (T-M4.9-6, CALC-004 on 2.0.0), may start on `c477d3b` before the tag exists. Their readings count for 2.0.0 only if `toybwr/`, `ssga/`, `benchmarks/` and the scripts are byte-identical between `c477d3b` and the tag commit. The Release Manager checks this in the tag record, next to FINAL 7 item 6. If the check fails, the readings do not count for 2.0.0, and the Team Lead decides what reruns. "The scripts" is the ruling's own word. I was not told which scripts it means, so I did not name them. The tag record names the paths it checked.

**Commit `c477d3b`.** I take its meaning from SPEC-COMP-M4.9-INTEG v1 7.1: `c477d3b` is B plus `5bba80a` and the pin test commit `c477d3b`. So it is the last of the phase-1 commits. FINAL v1.3 names T but not its hash, so I do not give T a hash either. The phase 3 check compares `c477d3b` with whatever commit carries the tag.

**What I did not change.** Every other rule, number, bar and budget, and every provisional text. Change notes of earlier versions stay as written, including v7.10's note on F-0315.

**What I read for v7.11.** SPEC-TECH-001 v7.10, SPEC-COMP-M4.12-FINAL v1.3, and SPEC-COMP-M4.9-INTEG v1 (for what `c477d3b` holds). The rulings come from the Liaison's note relaying them. I did not read F-0315 itself, the tag record, the code, the tests or the manual.

### 0.00000000000000000 Version 7.10 (dispatch D-0025, milestone M4, 2026-12-02)

I made the D-0025 text changes. The main one is in SPEC-COMP-M4.12-FINAL v1.2. This spec only follows it.

**No customer requirement changes here.** These are text changes. No number, rule, bar, budget or verdict changes. SPEC-BEH-001 is not touched.

**Decision #17 is still unanswered.** `log/decisions.md` has no row 17. So I wrote no final text into 6.4, 6.6.1, 12, 12.1 or SPEC-COMP-M4.2-VERIF. Every text marked provisional on decision #17 (option 1 for 1.x, option (0) for 2.x) stays PENDING as v7.9 wrote it. I list nothing new for SPEC-BEH-001: 12.1 and 12.1.1 already say what its record of decision #14 (line 273) would need under each option. The Team Lead dispatches SPEC-BEH v5's final text with the M5 fixes, after Pete answers.

| Section | Change | Basis |
|---|---|---|
| 6.10 | The CALC-014 row keeps the built name, `build/calcs/CALC-014-final-version-report.ipynb`, and says so. SPEC-COMP-M4.12-FINAL v1.2 section 2 now uses the same name (v1.1 had `CALC-014-final-version.ipynb`). The notebook keeps its name | F-0310 item 4 |
| 12.1.1 | The FINAL row points to v1.2, whose 6.1 (c) reads the stored 2.x fast set | F-0309 item 1 |
| 13 | Glossary: commit A and commit B; version-gated skip | F-0311; FINAL v1.2 |
| 14, 14.1, 15 | F-0309 closed; F-0315 raised; decision #17 row notes D-0025; traceability row for D-0025 | — |

**The component note revised with this version: SPEC-COMP-M4.12-FINAL v1.2.**
- Section 7 item 1: `git diff --name-only 2.0.0-dev.1 B` lists exactly six files. Three are the repository files of section 2 (`toybwr/version.py` and the two `_2.0.0` baseline files). The other three are the test files of `d9dfba5`: `toybwr/tests/test_cli.py`, `toybwr/tests/test_physics.py` and `tests/test_bwr_toy_adapter.py`. The Test Engineer changed them under the Team Lead's D-0024 rulings (F-0302 items 4 and 5; F-0306, the stored fast set). They change no number. New section 6.2 records them (F-0311 item 1, F-0314 item 1).
- Section 7 item 3 names the one extra skip at 2.0.0: `toybwr/tests/test_step_baseline_metadata.py::test_step_baseline_matches_running_version`, version-gated by design (F-0314 item 4).
- Sections 6.1 (c) and 7 item 3 describe the fast V-13 set as recorded per model version by CALC-006 and read by the test, not picked at run time (F-0309 item 1).
- Section 2 change 3 takes CALC-014's built name (F-0310 item 4).

**F-0309.** Item 1 is done in FINAL v1.2. Item 2, the CALC-006 and `test_physics.py` work, was dispatched in D-0024: F-0311 records the stored fast set in commit `d9dfba5`. I closed F-0309 as its owner.

**New: F-0315.** The D-0025 triage of F-0311 item 2 has the Test Engineer add a `_2.0.0` metadata test "before the tag". FINAL tags 2.0.0 on commit B, which already exists (`4871a68`). So the new test cannot be in B. The Team Lead decides whether the tag moves to a later commit or the test lands after the tag. FINAL v1.2 section 4 points to it.

**What I did not change.** Every other rule, number, bar and budget, and every provisional text. Change notes of earlier versions stay as they were written.

**What I read for v7.10.** SPEC-TECH-001 v7.9, SPEC-COMP-M4.12-FINAL v1.1, SPEC-COMP-M4.2-VERIF v1.3, F-0309, F-0310, F-0311 and F-0314 with their D-0025 triage notes, and `log/decisions.md`. I did not read SPEC-BEH-001, CALC-006, CALC-014, REL-BRANCH-001, the code, the tests or the manual.

### 0.0000000000000000 Version 7.9 (dispatch D-0024, milestone M4, 2026-12-02)

I wrote in the Team Lead's D-0024 rulings on F-0298 and F-0306. I also recorded his acceptance of the manual's structure (F-0307 item 6) in SPEC-COMP-M4.8-DOCS.

**No customer requirement changes here.** These are text and test-design items. Decision #17 is still open, and option (0) is still provisional. Every value in 6.6.1 is the value v7.8 held, now carried to the fifth significant figure that CALC-006 v4.3 records. No verdict changes. SPEC-BEH-001 is not touched.

| Section | Change | Basis |
|---|---|---|
| 6.4 V-13 | 1.x paragraph: the known exception's flat-started value, 1.008e-4, is compared at its recorded precision, 1.0085e-4, the form rule 2 of 6.6.1 uses. CALC-006 and the test already apply it. No verdict changes: 1.0.0 measures 1.0076e-4. The 2.x paragraph cites CALC-006 v4.3 | F-0306 item 4; D-0024 |
| 6.6.1 | The table carries CALC-006 v4.3's five-figure values and the number each test compares with. Set 331's flat value is now 4.8611e-5 (DR 0.99875), not "below 5e-5". Still provisional on decision #17 | F-0306 item 1; D-0024 |
| 6.6.1, the fast V-13 set | **Recorded per model version, not re-picked at run time.** CALC-006 picks the set by the rule of SPEC-COMP-M4.2-VERIF 5 and records it beside `MAP_RECORD`. The test stores the same list beside `V13_MAP_RECORD` and reads it. The run-time ranking of all 370 loadings per core goes | F-0306 item 3; D-0024 |
| 10.1 | `test_physics.py` reads the stored fast set | as 6.6.1 |
| 12, 12.1, 12.1.1 | Sources and status rows follow: CALC-006 v4.3, SPEC-COMP-M4.2-VERIF v1.3, the stored fast set | D-0024 |
| 13 | Glossary: fast V-13 set (revised); map bound (F-0306's name "per-map bound" added); recorded precision (new) | F-0306 |
| 14, 15 | F-0298 closed; F-0306 fixed-pending-confirmation; F-0307 item 6 accepted; F-0309 raised; traceability row for D-0024 | — |

**F-0298: the Team Lead's rulings, and what I did.**
1. **Eight maps:** sets 330 to 335, 339 and 340. I searched my D-0023 outputs (this spec at v7.8 and SPEC-COMP-M4.5-HOTWORTH v1.1) for "seven". It appears in two places. The v7.8 change note quotes the dispatch, and change notes stay as written. 6.6.1 says "the known exception (set 330) and seven others", which is correct. So no count needed correcting.
2. **1e-4 is right.** It is the V-13 limit. 1.008e-4 was v0's measured value for set 330, not a bound for other maps. 6.4 V-13, 6.6.1 and 12.1.1 already say 1e-4 for every other map, and they stay.
3. **SPEC-COMP-M4.2-VERIF v1.3** is written (below).
4. **B-2.3.** The Team Lead checked that nothing changed in `tests/test_bwr_toy.py`, `test_reference_ga.py`, `test_ssga.py` or `test_cpga.py` from `2de313f9` to `94cc5e7`. So the exception of SPEC-COMP-M4.5-HOTWORTH 7.1 touches only files from the hardening, and B-2.3 holds. I recorded that in HOTWORTH 7.1 (v1.2).

I closed F-0298.

**The component notes revised with this version.**
- SPEC-COMP-M4.2-VERIF v1.3: sections 1, 4, 5, 6.3, 8 and 9 follow 6.4 V-13 and 6.6.1 for 1.x and 2.x, with the stored fast set. Provisional on decision #17 where 6.6.1 is.
- SPEC-COMP-M4.5-HOTWORTH v1.2: 7.1 records the Team Lead's B-2.3 check, and its change (c) takes the stored fast set.
- SPEC-COMP-M4.8-DOCS v1.1: the manual keeps Pete's section structure, with every outline item present (F-0307 item 6).

**What I did not change.** Every other rule, number, bar and budget. The 45 s budget of `test_physics.py` (SPEC-COMP-M4.1-LOCK 4.2) stands. With the stored set, the run-time ranking goes; F-0306 item 3 measured it at about 13 s on the 764 core and 4 s on the 560 core. I have not measured the new file time. The Test Engineer does. Change notes of earlier versions stay as they were written.

**What I read for v7.9.** SPEC-TECH-001 v7.8, SPEC-COMP-M4.2-VERIF v1.2, SPEC-COMP-M4.5-HOTWORTH v1.1, SPEC-COMP-M4.8-DOCS v1, CALC-006 v4.3 (its V-13 cells, recorded outputs, per-map record and Conclusions), and F-0298, F-0306 and F-0307 with their D-0024 triage notes. I did not read SPEC-COMP-M4.12-FINAL, SPEC-BEH-001, `log/decisions.md`, the code, the tests or the manual. FINAL v1.1 6.1 may restate the run-time pick of F-0304 (c); F-0309 asks for that check.

### 0.000000000000000 Version 7.8 (dispatch D-0023, milestone M4, 2026-12-02)

I wrote in the Team Lead's D-0023 rulings. There are three items: the exception to the hot worth note for the three test and reader changes of F-0304; the two text fixes of F-0305; and decision #17 option (0), **provisionally**, for the 764 core's V-13 misses at `2.0.0-dev.1` (F-0300; F-0299 item 1).

**No customer requirement changes here, and one provisional one pending.** Items 1 and 2 are in the technical layer and change no number (F-0304, F-0305). Item 3 changes the numbers that eight maps of the 764 core are judged against on 2.x. That is the customer's call: F-0299 and F-0300 are `owner: customer`, and decision #17 is open with Pete. I wrote option (0) because the Team Lead told me to plan on it. It stands only if Pete picks it. SPEC-BEH-001 is not touched; 12.1 lists its line 273, the record of decision #14, among the places that wait for the answer.

| Section | Change | Basis |
|---|---|---|
| 6.4 V-13 | **Provisional (decision #17 option (0)).** On a model version with MAJOR 2, the eight 764 maps of 6.6.1 are judged against their own measured flux error, flat and warm. Every other map keeps 1e-4. \|Δk\| ≤ 1e-6 on every map. The 1.x text (v7.6) does not change | F-0300; F-0299 item 1; D-0023 triage; CALC-006 v4.2 |
| 6.6 | The "by more on that case" clause covers the eight maps on 2.x. Provisional, with 6.4 | as 6.4 |
| 6.6.1 (new) | The eight maps, their measured values and bounds, the rule on 2.x, and the fast V-13 set on the version under test | as 6.4; F-0304 (c) |
| 7.4 | `n_solve_unconverged` and `search_converged` get an exact lock tolerance (0). They are a count and a flag, like `n_fresh` | F-0304 (a), the Team Lead's ruling |
| 7.6 | Tests that compare the CLI text read the baseline of the running `MODEL_VERSION`. B0's text stays pinned by name only in tests that check B0 itself | F-0304 (b), the Team Lead's ruling |
| 12 | **Provisional (decision #17 option (0)).** The manual documents the eight maps for 2.0.0 | D-0023 item 3 |
| 12.1 | New subsection 12.1.1: every place that option (0) touches, SPEC-BEH-001 line 273 included | D-0023 item 3 |
| 13 | Glossary entries: fast V-13 set; map bound | F-0299; this version |
| 14, 14.1, 15 | F-0298, F-0299, F-0300, F-0304 and F-0305 listed; decision #17's row updated; traceability row for D-0023 | — |

**The component notes revised with this version.**
- SPEC-COMP-M4.5-HOTWORTH v1.1: section 2 change 6 takes the built notebook name, `build/calcs/CALC-009-before-after-hot-worth.ipynb` (F-0305 item 2). New section 7.1 records the exception to sections 7 and 8 for the three changes of F-0304. Section 4 states that the Team Lead accepted the two-commit design. Sections 8, 9 and 10 follow.
- SPEC-COMP-M4.12-FINAL v1.1: section 3 names every metadata field that may differ and requires every array to be byte-identical (F-0305 item 1). New section 6.1 applies the same exception rule to M4.12. Section 4 states the accepted two-commit design. Section 7 follows.

**Two things in the dispatch that I could not write to the letter (F-0298).**
1. The dispatch names "the seven 764 adversarial maps (sets 330 to 335, 339 and 340)". That list holds eight sets: 330, 331, 332, 333, 334, 335, 339 and 340. CALC-006 v4.2 records a V-13 miss on each of the eight. I wrote all eight, because the set list is the more specific statement.
2. The dispatch says "every other map keeps 1.008e-4". In v7.7, 1.008e-4 is the bound of one map only, the known exception, flat started. Every other map is held to 1e-4. Holding every other map to 1.008e-4 would loosen V-13 on all of them, and no finding asks for that. I wrote 1e-4. If option (0) on Pete's card does say 1.008e-4 for every other map, the Team Lead tells me and I change 6.4, 6.6.1 and 12.1.1.

**What I did not change.** Every other rule, number, bar and budget. The 1.x text of 6.4 V-13 (v7.6: 1.008e-4 flat and 1.0296e-4 warm on the known exception) stands. SPEC-COMP-M4.2-VERIF v1.2 was an input but not an output of this dispatch. Its sections 5, 6.3, 8 and 9 now lag 6.4 V-13 and F-0304 (c); F-0298 asks for its v1.3. Change notes of earlier versions stay as they were written.

**What I read for v7.8.** SPEC-TECH-001 v7.7, SPEC-COMP-M4.5-HOTWORTH v1, SPEC-COMP-M4.12-FINAL v1, SPEC-COMP-M4.2-VERIF v1.2, F-0299, F-0300, F-0304, F-0305 (with their D-0023 triage notes) and CALC-006 v4.2 (its V-13 cells, recorded outputs and Conclusions). The F-0300 triage note names CALC-006 v4.3, which I was not given; the values in 6.6.1 are v4.2's. If v4.3 records other digits, CALC-006 v4.3 holds and the Test Engineer tells the Team Lead. I did not read SPEC-BEH-001, `log/decisions.md`, the decision #17 card, the code, the tests or the manual.

### 0.00000000000000 Version 7.7 (dispatch D-0022, milestone M4, 2026-12-02)

I wrote the two component notes for the version steps of M4, and I marked as provisional every text that states v0's worst flux miss and that depends on decision #17 (F-0287, open with Pete).

**No customer requirement changes here.** The component notes place what 5.6, 7.6 and 7.7 already require; they change no number, rule or design. The decision #17 marks change no text's meaning: they say which text waits for Pete's answer and what it becomes under each option. SPEC-BEH-001 is not touched (12.1 lists what its record of decision #14 would need).

| Section | Change | Basis |
|---|---|---|
| 5.6 (steps 2 and 4), 7.7 | Pointers to the two new component notes: SPEC-COMP-M4.5-HOTWORTH (`01-spec/components/hot-worth-step.md`, the hot worth step and CALC-009) and SPEC-COMP-M4.12-FINAL (`01-spec/components/final-version.md`, 2.0.0, the lock switch and CALC-014) | D-0022, T-M4.5-2 and T-M4.12-2 |
| 12 | **Provisional (decision #17).** The flux-miss guidance to the Writer ("1.008e-4 on the worst loading found") and the manual sentence it drives are marked provisional. Under option 1 the guidance gives the measured warm-start figure, 1.0296e-4, beside the flat-start 1.008e-4 | F-0293; F-0287 option 1 (provisional); Team Lead's D-0022 triage |
| 12.1 (new) | Every text that depends on decision #17, with what each option does to it, including what SPEC-BEH-001's record of decision #14 would need | F-0293; F-0296 item 2 |

**The component note revised with this version:** SPEC-COMP-M4.2-VERIF v1.2 (`01-spec/components/diffusion-verification.md`): section 5 assertion 2, 6.3 and 9 marked provisional on decision #17 and pointed to 6.4 V-13 (F-0296 item 2).

**What I did not change.** Every rule, number, bar and budget. 6.4 V-13 and 6.6 keep their v7.6 provisional text. Sections 14 and 14.1 were not among my inputs for this version, so I did not add F-0293's progress or the two new notes there; the Team Lead may dispatch that. Change notes of earlier versions stay as they were written.

**What I read for v7.7.** SPEC-TECH-001 v7.6 (sections 5.5, 5.6, 7.6, 7.7, 9.2, 12, and the v7.6 change note), SPEC-COMP-M4.4-STAMP v1.1, SPEC-COMP-M4.2-VERIF v1.1, F-0255, F-0287, F-0293, F-0296 and `log/decisions.md`. I did not read SPEC-BEH-001, the manual, the task plan, the code or the notebooks.

### 0.0000000000000 Version 7.6 (dispatch D-0021, milestone M4, 2026-12-02)

I made three text changes that the Team Lead asked for in D-0021. Two record what was built; one writes in F-0287 option 1, **provisionally**, while decision #17 is open with Pete.

**No customer requirement changes here, and one provisional one pending.** Items 1 and 2 are in the technical layer and change no rule, number or design. Item 3 changes the number that one known exception of V-13 is judged against. That is the customer's call (F-0287 is `owner: customer`). I wrote option 1 because the Team Lead told me to plan on it; it stands only if decision #17 picks option 1. If Pete picks another option, the Team Lead tells me and I change the 6.4 and 6.6 text.

| Section | Change | Basis |
|---|---|---|
| 4.3 | **E-E05 and E-E07 now name the one-dimensional case**, as E-E01 and E-E04 already did: `t` and `E0` of shape (n_pos,) are a batch of one, `fresh` then has shape (n_pos,), and `cost` and `n_fresh` are a scalar or shape (1,). The rule is all or nothing per call. No rule or message changes; this is the text alignment that SPEC-COMP-M4.3-CHECKS v1.1 section 5 promised | F-0022 A, decision #13; SPEC-COMP-M4.3-CHECKS v1.1 section 5 |
| 4.5 | **The seam's call form, as built:** `ToyBWR._solve(which, kin, phi0=None, tol=1e-6, *, rows=None) -> (keff, phi)`, and each method entry is called as `f(Ainv, kin, phi0, tol, beta, max_iter) -> (keff, phi, at_cap)`. With `max_iter = 1`, an evaluation runs to the end and gives `n_solve_unconverged` = 126 for each row (240 core, reference loading). This is the private test lever of F-0281 item 3 | K5 build note sections 1 and 2; F-0281 item 3 |
| 2.4 | One pointer to 4.5 under the seam's planned signature, which lacks the `rows=` keyword the build added | K5 build note section 1 |
| 6.4 V-13 | **Provisional (decision #17).** On the known exception's map, a warm-started solve is judged against the measured 1.0296e-4; a flat-started solve keeps 1.008e-4. Every other solve keeps 1e-4 | F-0287 option 1; Team Lead's D-0021 triage (provisional on decision #17) |
| 6.6 | The "by more on that case" clause of the pass rule points to the number for the solve's start type (6.4 V-13). Provisional, with 6.4 | F-0287 option 1 (provisional) |
| 14, 14.1 | F-0287 listed, with decision #17 open; F-0293 listed | F-0287, F-0293 |
| 15 | Traceability row for the D-0021 items | — |

**Item 1: does the built code accept the one-dimensional input?** I was asked to check this against the Test Engineer's tests. The test files were not among my inputs, so I could not read them. What my inputs show:
- SPEC-COMP-M4.3-CHECKS v1.1 section 7 requires a test of the section 5 table: each entry point, `evaluate_loading` included, given 1D input gives results equal bit for bit to the same loading as a batch of one.
- The K5 build note (section 8) reports `toybwr/tests` at 367 passed, 2 skipped and 1 failed, at `cc2d5bc` and at `500046e`. The one failure is the V-13 seam test of F-0287, not an input-check test.
- The K5 build note (section 7) quotes the built E-E04 message `pat must have shape (P, 60) or (60,)`, so the built checks name the 1D case.
- CHECKS section 5 also notes that `evaluate_loading` already accepted 1D input on v0, through `np.atleast_2d`.

So I found nothing that says the build rejects the 1D input, and I raised no finding for the Engineer. My inputs do not show by name that the section 5 test exists for `evaluate_loading`. The Test Engineer can confirm this when confirming the M4.3 tests.

**What I did not change.** Every rule, message, number, bar and budget, apart from the provisional item 3. The SPEC-BEH-001 layer is not touched. Section 12 (what the manual says about the flux miss) still gives 1.008e-4 as the worst loading found; I raised F-0293 so that it, the manual and the behaviour layer follow decision #17 once it is recorded. Change notes of earlier versions stay as they were written.

**What I read for v7.6.** SPEC-TECH-001 v7.5, SPEC-COMP-M4.3-CHECKS v1.1, SPEC-COMP-M4.4-STAMP v1.1, the K5 build note and F-0287 (with the Team Lead's triage note). I did not read the code, the test files, CALC-006 v4 or `log/decisions.md`; the facts about them come from the K5 build note and F-0287.

### 0.000000000000 Version 7.5 (dispatch D-0020, milestone M4, 2026-12-02)

I wrote in the Team Lead's D-0020 rulings on F-0279, F-0280 and F-0281, and his ruling on the length of window WT-d. The builders already have the rulings in their task text; this version puts them in the spec and the component notes.

**No customer requirement changes here.** Every change is in the technical layer or in a component note. No number, bar, threshold, series count or design changes. The WT-d ruling moves the information series to their own window; it changes no judged reading.

| Section | Change | Basis |
|---|---|---|
| 4.3 | **The examples for E-E03 to E-E07 now carry the data file**, `ToyBWR.<method>(<argument>) [bwr_toy_data.json]: ...`, as 4.1 and the E-E01 example already did. A new paragraph states the form once. The rules and the message texts after the context are unchanged | F-0281 item 2; Team Lead's ruling (D-0020) |
| 6.4 V-11 | **"tol = 0" becomes "tol = the smallest positive float (or any tol below round-off), so that each call runs `max_iter` steps".** E-E09 (tol > 0) is unchanged, so the recipe passes the check from M4.3 | F-0280 option 1; Team Lead's ruling (D-0020) |
| 9.5 | **The "Fact" names the name the model calls at each stage:** `power_iteration` on the split, the unchecked core `toybwr.model._power_iteration` after M4.3, and the seam's looked-up names after M4.4 (`ToyBWR._solve`, `toybwr.model._SOLVERS["cheb-v0"]`). The rebinding test in `tests/test_bwr_toy_adapter.py` is added to "Uses I checked", with the name it patches at each stage | F-0279; Team Lead's ruling (D-0020) |
| 11.1 rule 2c, 11.2 | **WT-d holds the judged rows only** (the nine paired configurations and the checks-alone row; 21.8 minutes planned). **The nine information configurations run in a new window, WT-d2, straight after** (7.0 minutes planned). WT-b ran at 69% of its planned time, so WT-d should take about 15 to 18 minutes, inside the 20-minute budget. If it does not, CALC-004 says so; no further ruling is needed | Team Lead's ruling, option (b) of SPEC-COMP-M4.3-CHECKS 8.5 (D-0020); CALC-004 v1 (Conclusions, item 5) |
| 14 | F-0279, F-0280 and F-0281 listed (fixed-pending-confirmation; the Test Engineer confirms each) | F-0279, F-0280, F-0281 |
| 15 | Traceability row for the D-0020 rulings | — |

**The component notes, revised with this version** (each with its own change note):
- SPEC-COMP-M4.3-CHECKS v1.1 (`01-spec/components/input-checks.md`): 8.1 and 8.5 (WT-d and WT-d2), 9 (the rebinding test at the M4.3 commit).
- SPEC-COMP-M4.4-STAMP v1.1 (`01-spec/components/version-stamp-seam-diagnostics.md`): 4.1 (the table is named `_SOLVERS`), 4.4 and 4.5 (the test lever for `n_solve_unconverged`), 6.3 item 1 (population 6), 7.3 item 2 (NaN), 9 (the rebinding test and the lever at the M4.4 commits).
- SPEC-COMP-M4.2-VERIF v1.1 (`01-spec/components/diffusion-verification.md`): 5 and 8 (the fast V-13 loadings).

**What I did not change.** Every design, number, bar and budget. Change notes of earlier versions stay as they were written.

**What I read for v7.5.** SPEC-TECH-001 v7.4, the three component notes above (v1), F-0279, F-0280, F-0281 and CALC-004 v1. I did not read the test files or the prototype exports; the facts about them come from the findings.

### 0.00000000000 Version 7.4 (dispatch D-0018, milestone M4, 2026-12-02)

I closed F-0267, wrote the M4.10 component note, and matched section 12 to the F-0271 correction of the behaviour layer.

**No customer requirement changes here.** The behaviour-layer change for F-0271 is in the SPEC-BEH-001 v5 draft (D-0018 addition), under decision #16 and the Team Lead's D-0018 ruling.

| Section | Change | Basis |
|---|---|---|
| 9.5 | **`tests/test_cpga.py` is now on the checked list.** The Test Engineer read it at the B0 commit `2de313f9` (199 lines, 12 tests): it rebinds no model name, and the only model names it uses directly are `ssga.bwr_toy.ToyBWR` (3.1, 3.10) and `ToyBWR.evaluate_loading` with (1, 60) arrays (3.3, 3.10). It passes unchanged on the team branch (12 of 12) | F-0267 (Test Engineer's check, D-0017; Team Lead's triage, D-0018) |
| 9.9 | Pointer to the M4.10 component note `01-spec/components/package-split.md` (SPEC-COMP-M4.10-SPLIT): file list, adapter contents, test list, and how `split.patch` meets the M4.1 commit `ed029b86` on the team branch | T-M4.10-2 (D-0018) |
| 12 | The batch-dependence statement also names exposures: `E_states` 2.1e-3 GWd/t against the 1e-3 GWd/t limit, for the 20 slowest-converging loadings in one batch on the 764 core (CALC-012 v3) | F-0271; Team Lead's ruling (D-0018); decision #16 |
| 14 | F-0267 closed by me as finder (its v7.3 row was cut off mid-sentence; I rewrote it whole). F-0271 listed (fixed-pending-confirmation; the Writer confirms) | F-0267, F-0271 |
| 15 | Traceability row for the D-0018 items | — |

**What I did not change.** Every design, number, bar and budget. Change notes of earlier versions stay as they were written.

**What I read for v7.4.** SPEC-TECH-001 v7.3, the SPEC-BEH-001 v5 draft, F-0267, F-0271, `docs/fragments/M4.8-batch-dependence.md` (v2), REL-BRANCH-001, the M3.5 records in `build/prototypes/split/` and the M4.1 lock review in `reviews/`. I did not read `tests/test_cpga.py`; the facts about it come from the Test Engineer's check in F-0267.

### 0.0000000000 Version 7.3 (dispatch D-0017, milestone M4, 2026-12-01)

I wrote in the Team Lead's D-0017 ruling on F-0260 and my confirmation of F-0136.

**No customer requirement changes here.** The Team Lead reads B-2.3's "All existing tests" as covering `tests/test_cpga.py` (F-0260 triage, D-0017). So adding the file to 10.2 only makes the list complete. It adds no requirement.

| Section | Change | Basis |
|---|---|---|
| 10.2 | **`tests/test_cpga.py` added to the unchanged existing files.** It must pass without change in every model version, like the other three. It tests the CPGA, which uses the model (B-0.5). The Test Engineer found it in the B0 commit `2de313f9` (12 test functions; 4.6 to 5.7 s on one core in the WT-a0 timing run) | F-0260; Team Lead's ruling (D-0017); B-2.3 ("All existing tests"), B-0.5 |
| 9.5 | **`tests/test_cpga.py` is listed as not yet checked for rebinding.** I have not read the file. F-0267 asks the Test Engineer to check it against 9.5 and 3.10 | F-0267 (new) |
| 6.4 V-05 | The expected values now cite CALC-001 v3. v3 changed only labels and wording; no value changed (F-0136) | F-0136 |
| 14 | F-0136 confirmed and closed by me as finder. F-0260 written in (fixed-pending-confirmation; the Test Engineer confirms). F-0259 (behaviour layer) and F-0267 (new) listed | F-0136, F-0259, F-0260, F-0267 |
| 15 | Traceability row for the D-0017 rulings | — |

The runtime budget for `test_cpga.py` is in the lock note (SPEC-COMP-M4.1-LOCK v1.1, 4.2): 10 s of its own, taken from the 25 s the other three files had together. The suite total stays at 177 s.

**F-0136 check.** I read CALC-001 v3. Its `supports` field names V-05, the heterogeneous coarse-mesh check of 6.4 that runs BM-07-2D. The only "V-07" left is in the v3 change note, which says what was wrong. The Conclusions say "within the 1E-10 threshold ... (largest difference 4.4e-14, at m = 16)", and the m = 16 line of the BM-07-2D independent-checks output shows 4.4e-14. I reran a copy from a clean kernel (`jupyter nbconvert --to notebook --execute --inplace`; Python 3.13.18, numpy 2.5.3, scipy 1.18.1): 137 checks, 137 pass, 0 fail, as recorded.

**What I did not change.** Every number, bar, budget and design outside the items above. Change notes of earlier versions stay as they were written.

**What I read for v7.3.** SPEC-TECH-001 v7.2, SPEC-COMP-M4.1-LOCK v1, CALC-001 v3, and findings F-0136 and F-0260. I did not read `tests/test_cpga.py` or `build/prototypes/suite-timing.md`; the facts about them come from F-0260.

### 0.000000000 Version 7.2 (dispatch D-0016, milestone M4, 2026-12-01)

I wrote in Pete's decision #16 and the Team Lead's D-0016 ruling on F-0255.

`log/decisions.md` row 16 records Pete's answer at the M3 gate as: Chose "Proceed without per-loading conv." (decision card, 23:15Z), that is, gate option B. Its resulting change reads, in part: "Today's (v0) solver stays; per-loading convergence NOT adopted (M4.11 dropped; option C table is the plan; B_h = 1.10, no WT-m). Hot worth 0.22 lands as the only number-moving change in 2.0.0. The manual documents the batch effect on power shapes (F-0144 option C wording). One PR."

**No customer requirement changes here.** The technical layer follows decision #16. B-1.9, B-8.2 and B-10.7 keep their wording in this layer. The SPEC-BEH-001 v5 draft carries the option C wording (decisions #13 and #16).

| Section | Change | Basis |
|---|---|---|
| 2.5, 11.7, 14, 14.1 | **Per-loading convergence is not adopted.** It passed its rule at M3.6 (final class S, CALC-012 R3, cost c = 1.038 within 5%), but Pete did not choose it. M4.11 is not run. The M3.6 record stays as written, marked as the M3 result. Option C applies: the batch effect stays as in v0, and the manual documents it (12) | decision #16 |
| 5.6, 6.10, 7.6, 7.7 | **The version sequence is 1.0.0 → `2.0.0-dev.1` (hot worth, M4.5) → 2.0.0 (M4.12).** There is no `2.0.0-dev.2`, no `_2.0.0-dev.2` baseline and no CALC-013. The step reports are CALC-009 alone. 2.0.0 carries the numbers of `2.0.0-dev.1` | decision #16 |
| 6.9 item 6 | The pytest bound of `test_batch_dependence.py` is the B-8.2 ceiling in every version, the final one included | decision #16 (option C) |
| 6.9 item 5 | CALC-012 does not rerun at M4.11. It reruns at M4.12 on the final version, for the number the manual states | decision #16 |
| 12 | **Batch dependence, option C.** The manual states the effect in F-0144's option C wording, with the numbers of the M4.12 CALC-012 rerun. B-8.2's scope is not narrowed (F-0144's option 3 was not chosen). The solve-name note no longer says that per-loading convergence is in the final version | decision #16; F-0144 option 1 ("document") |
| 1.3, 11.1 rule 2c, 11.3, 11.6 | **WT-m and WT-n are removed from M4 and M5.** The M4 standing pre-check applies to WT-b, WT-d and WT-h. The product-layout A/A run is kept as a design record but does not run, because both windows that held it are gone | decision #16 |
| 11.2, 11.6 | **WT-h's bar is B_h = 1.10 at every judged row.** The "1.10 × c_m" text is removed: no step with a timed cost lands in 2.0.0. The solve method is the same on both sides of WT-h | Team Lead's ruling on F-0255 item 1 (D-0016): moot under decision #16 |
| 7.7 (new item 9), 6.10, 11.2 | **CALC-009 reports solve and iteration counts per call site** (8.9), 1.0.0 against `2.0.0-dev.1`, at the 11.2 entry points. CALC-004 (final) cites them beside WT-h. If a count changes by more than 2% at any entry point, CALC-004 says in words that B_h covers the hot-worth work change as well. This is information, not a new bar | Team Lead's ruling on F-0255 item 2, option (b) (D-0016) |
| 14 | F-0255 is written in and closed by me as finder. F-0021's row and Decision 2 point to decision #16 | F-0255; decision #16 |

**What I did not change.** The 5% limit, the 1.10 budget, the 1.1x and 1.3x bars, every series count and gap, 8.8, β, the stopping test, the WT-b, WT-d and WT-h designs, and the M3 record (2.5 item 8, 11.7 items 1 and 3, the WT-AA bound) are unchanged. Change notes of earlier versions stay as they were written.

**What I read for v7.2.** SPEC-TECH-001 v7.1, `log/decisions.md` (rows 13 and 16), F-0255 (with the D-0016 ruling), F-0144, and PLAN-TASKS-001 v6.1. I ran nothing. No new number here needs a notebook: 1.10 and 2% are rulings, and the counts will be measured in CALC-009.

### 0.00000000 Version 7.1 (dispatch D-0015, milestone M3, 2026-12-01)

I wrote in the Team Lead's D-0015 rulings on F-0251 items 2, 3, 5 and 6, and I checked v7 against F-0254. **No customer requirement changes.** These are choices about how the team times its own work. No behaviour statement, acceptance criterion or customer decision moves. The 5% limit, the 1.10 budget, the 1.1x and 1.3x bars, every series count and gap, 8.8, β and the stopping test are unchanged.

| Section | Change | Basis |
|---|---|---|
| 11.3 (new "The M4 standing pre-check"), 11.1 rule 2c, 11.6, 11.7, 1.3, 13 | **The M4 standing pre-check.** Before each judged window of M4 (WT-b, WT-d, WT-m, WT-n and WT-h), one short unpaired series of each version in the window runs at 240 / P = 75. One pass condition: t_ref / t_test ≥ 0.80, the ratio of pooled medians, where t_ref is the window's reference version and t_test the version under test. On a fail, the judged series do not start and a finding is raised. Everything else is information. The suite-runtime windows (WT-a0, WT-a, WT-s and WT-g) get no pre-check. 11.3 names each window's two versions. The M3 rule (Lv against v0) stays as the record of M3 | Team Lead's ruling on F-0251 item 2 (D-0015) |
| 11.1 rule 2c, 11.6, 11.7 | **Product-layout A/A run in M4.** WT-m and WT-n each open with a headline A/A run (4 × 65, on the rule 2c cycle of four). The version under test (`2.0.0-dev.2`) runs against a byte-identical copy of itself, laid out like the window's versions. The rule is fixed before the run: if M ± 2 × SE contains 1, the bound \|g\| is recorded; if the interval excludes 1, the judged series do not start. The bound is information | the Planner's plan (PLAN-TASKS-001 v6), ruled by the Team Lead on F-0251 item 3 (D-0015); F-0246 option 1 |
| 7.7, 11.1 scope and rule 2c | **No speed-up section in CALC-014.** Per-loading convergence is not a "solver step" under 7.7. No solver step landed, so CALC-014 has no speed-up section and WT-z is not run (cut C1). WT-z2 goes with it. CALC-013 (item 8) and WT-m report the cost of per-loading convergence | Team Lead's ruling on F-0251 item 5 (D-0015) |
| 11.2, 11.6, 11.7 | **CALC-004's basis on 2.0.0 (WT-h).** WT-h compares 2.0.0 against main as built, so per-row stopping stays on. The 1.10 budget is for the hardening. The cost of per-loading convergence is judged once, at M4.11. So at each judged row WT-h passes when its cost ratio is at most 1.10 × c_m, where c_m is WT-m's measured cost (the c of 11.7, at most 1.05 when the step is kept). WT-b and WT-d keep "the same solve method on both sides" | Team Lead's ruling on F-0251 item 6 (D-0015) |
| 11.1 rule 2c | **The windows of M4**, listed in run order, with the pre-check and the A/A run in place. WT-c is folded into WT-d. WT-e and WT-f are dropped, because there is no M4.6 | PLAN-TASKS-001 v6 (6.13), as ruled in D-0015 (F-0251 items 2 to 5) |
| 14, 15 | F-0251, F-0254 and F-0255 are added. F-0246 is shown closed (the Engineer confirmed it in D-0014). I checked F-0254, and v7 already carried decision #15 at every item the finding names, so v7.1 changes no text for it (Resolution in F-0254) | F-0254 (Team Lead's triage, D-0015) |

**The F-0254 check (decision #15).** I read every place that F-0254 names in v7:
- **2.4**, the last sentence of the V-13 outright bullet, says that the rule does not cover per-loading convergence, which is judged by its own rule (2.5; decision #15, v7).
- **2.5** has "Decision #15: per-loading convergence is judged by its own rule". The v6.3 "Open item" is gone.
- **11.7** has "Decision #15 (v7; F-0240)". The text "Open with Pete (v6.3, F-0240)" is gone.
- **14** shows F-0240 as decided (#15) and written in v7.
- **14.1**, row 4, shows "Decided: decision #15".

No current section says that F-0240 is open. The v6.3 change note (0.000000) still quotes decision #14's row text, including "PL variants must also pass V-13 outright", and its F-0240 open item. I leave that note as it is. Change notes record what each version said. The v7 note (0.0000000, first row) records that decision #15 limits decision #14 to new solve methods.

**Choices I made inside the rulings (the Team Lead can reverse each).**
- **Short series.** One short series is 5 fresh processes per version, each with 1 untimed warm-up and 5 timed calls. That is the M3 pre-check's design at P = 75. The M3 rule's P = 1 processes and 8 extra processes are not run in M4 (11.3).
- **The A/A copy.** It is not timed in the pre-check. It is byte-identical to `2.0.0-dev.2` by hash check, and the pre-check already times that version.
- **WT-b's versions.** The reference is main before hardening (CALC-004's reference side, 11.2). The version under test is the build that carries the M4.3 prototype checks.
- **c_m.** It is a point value: the c (M) of WT-m's reading. Its interval is stated beside it for information. QA's WT-n repeat is not used for it. Under option C (M4.11 dropped), 2.0.0 carries no per-row stopping, so c_m = 1.

**New finding.** F-0255 (design-concern, team, minor). The WT-h basis leaves two things unseparated. First, c_m is measured at the headline only, but the cost of per-loading convergence differs by core: in M3's information series it was a saving at 560 and 764 / P = 75. Second, no window measures the time change of the hot worth step, so it falls inside the 1.10. I wrote the ruling as given. The options are for the Team Lead.

**What I read for v7.1.** SPEC-TECH-001 v7; findings F-0251 (with the D-0015 ruling), F-0254 and F-0246; PLAN-TASKS-001 v6 (section 6, with the M4 blocks that hold the timing windows, and 6.13); and `log/decisions.md` (rows 13 and 15). The D-0014 notes section 2 were not among my inputs. The M4 pre-check here is the Team Lead's D-0015 ruling. I ran nothing. No new number here needs a notebook. 0.80, 1.10 and the A/A design are rulings or existing values, c_m will be measured in WT-m, and the 86 s is a planning estimate from the rule 2b table.

### 0.0000000 Version 7 (dispatch D-0014, milestone M3, 2026-12-01)

This is the version that M4 builds against. I wrote in Pete's decision #15, the M3 results (CALC-007 v5 and QA-RERUN-CALC-007), the Team Lead's adoption call on per-loading convergence (T-M3.6-8) and his D-0014 rulings on F-0241, F-0246 and F-0247.

`log/decisions.md` row 15 records Pete's answer verbatim as: Chose "No, use its own rule" (decision card, 21:32Z). Its resulting change reads: "Decision #14 applies to faster methods only. Per-loading convergence (PL on v0's method, Lv) is judged by its own rule: adopted if its cost is at most 5% (decision #13). F-0240 resolved."

**No series count, gap, cap or limit changes, and 8.8, β and the stopping test are untouched.** The only new numbers are measured results (CALC-007 v4 and v5, QA-RERUN-CALC-007) and the bound on g that replaces the placeholder.

| Section | Change | Basis |
|---|---|---|
| 2.4, 2.5, 11.7, 14.1 | Decision #15 replaces the F-0240 open item. Decision #14's V-13 outright rule applies to new solve methods only. Per-loading convergence is judged by its own rule (2.5; decision #13). For the record, on V-13 it gives v0's result exactly, so it adds no miss and enlarges none | decision #15; F-0240 |
| 2.5, 6.9, 6.10, 11.7, 12 | Per-loading convergence on v0's method (`Lv`) is **adopted**. The facts against each part of the rule: final class S under all five modes; R3 met; cost within the 5% limit (c = 1.038, [0.998, 1.078]; QA's repeat 1.035), with \|g\| ≤ 0.055 beside it. It lands as `2.0.0-dev.2` at M4.11. Once it is in the final version, batch dependence drops to round-off, so B-1.9 holds; 6.9 item 6's pytest bound becomes the lock tolerance from M4.11 | Team Lead's T-M3.6-8 decision (D-0014); CALC-007 v5; QA-RERUN-CALC-007; decisions #13 and #15 |
| 11.3, 11.4, 11.5 | **M3.3 result: v0's solver stays.** C4 (`L4`) is admissible, but its measured headline M = 0.15, [0.11, 0.20], is far below its 1.3x bar (QA's repeat: 0.151, [0.108, 0.194]). No candidate passes, so 11.5 step 4 applies | CALC-007 v5; QA-RERUN-CALC-007; Team Lead (D-0014) |
| 2.3, 5.6, 6.9, 6.10, 7.6, 7.7, 11.1 | **Version sequence:** 1.0.0 → `2.0.0-dev.1` (hot worth, M4.5) → `2.0.0-dev.2` (per-loading convergence on v0's method, M4.11) → `2.0.0` (M4.12). No solver step: no M4.6, no 1.1.0 and no CALC-010 | Team Lead (D-0014, item 2) |
| 11.1 rule 2c, 11.6, 11.6.1 (12), 11.7 | **Bound entered:** \|g\| ≤ 0.055 (0.0547) at 240 / P = 75 / 1, from WT-AA of D-0013. The bound is information for the Team Lead. The verdict stays on the cost rule as written; where the bound reaches the gap, the reading says so in words. M4.11's re-time (WT-m) runs a fresh headline A/A run in the product layout and reports its own bound beside the M4.11 reading | F-0210 (Engineer's confirmation); F-0246 option 1 (Team Lead, D-0014) |
| 11.3, 11.1 rule 2c, 11.6, 1.3, 13 | **Pre-check:** the D-0013 v2 rule. One condition: Lv's ratio of pooled medians t_v0 / t ≥ 0.80 at 240 / P = 75; everything else is information. It is a standing step before any judged window. The D-0012 three-condition rule is kept as history. It no longer names lean C1, so F-0242 is answered | F-0247 (Team Lead, D-0014); the D-0013 v2 ruling on F-0244, as F-0247 and CALC-007 v4 give it |
| 11.1 rules 2b, 2c, 5, 6; 11.3; 11.6; 11.7 | **Full-grid WT-2 text marked historical.** The windows as run in M3 are written in: the pre-check, WT-AA, the reduced WT-2 (v0 against L4 only) and WT-P (v0 against Lv only). I also state the order inside a window: judged series first, then information series, then any replacement series. Planned times for the P = 1 information series are planning estimates, not judged results | F-0241 (Team Lead, D-0014); F-0229 |
| 12 | The manual records the M3.3 outcome (v0's method stays, with CALC-007's speed table) and, for the final version, batch dependence at round-off | decision #10 (AC-14); decisions #14 and #15 |
| 1.1, 1.3, 13 | 1.1 now points to SPEC-BEH-001 v4. New terms: name offset (g), pooled median, slow process and cost ratio. The pre-check entry is updated | CALC-007 v4 (proposed terms) |
| 14, 14.1, 15 | Findings and traceability updated. F-0240 is closed (decision #15). I wrote Resolutions in F-0241, F-0246 and F-0247 (fixed-pending-confirmation) and entered the F-0210 value. F-0242 is answered | — |

**Unchanged on purpose.**
- **Every count, gap, cap and limit.** These all stay as they are: the rule 2b table, the 2,500 s cap, the 1.1x and 1.3x bars, the 5% limit and the cost rule's three outcomes, and the 0.95 and 1.0 thresholds. The bound on g enters no verdict (F-0246 option 1).
- **8.8, β and the stopping test.** Per-loading convergence changes when each row stops, not the per-row test (2.5 rule 1).
- **Decision 2 (F-0144)** stays open with Pete. Adopting per-loading convergence bears on it, because the final version's batch dependence drops to round-off. Closing it is Pete's call (14.1).
- **F-0135** stays moot for M3.
- **The behaviour layer.** I checked B-1.9, B-8.0, B-8.3, B-10.4 and B-10.7 against decisions #14 and #15. I wrote SPEC-BEH-001 v5 as a draft (in review) that records only those two decisions.

**What I read for v7.** I read SPEC-TECH-001 v6.3, SPEC-BEH-001 v4 and `log/decisions.md` (rows 14 and 15). From CALC-007 v5 I read the front table, the D-0013 timing sections with their recorded outputs, the selection cell's output and the Conclusions. I also read QA-RERUN-CALC-007 and findings F-0210, F-0240, F-0241, F-0246 and F-0247. I ran nothing. I did not read CALC-012, F-0144, F-0242, F-0244, F-0245 or the D-0013 dispatch. Their contents are as CALC-007 v5, QA-RERUN-CALC-007 and the findings quote them. My assignment states the T-M3.6-8 adoption as a decision of the Team Lead's; I had no further text of it.

### 0.000000 Version 6.3 (dispatch D-0013, T-M3-4, milestone M3, 2026-12-01)

I wrote in Pete's answer to Decision 1, which is decision #14 in `log/decisions.md`. Row 14 records his answer verbatim as: Chose "Must pass the flux check outright" (decision card, 20:54Z). That is option B of the card. Its resulting change reads: "Today's numbers kept; the V-13 miss documented. A faster method is admissible only if it passes the V-13 flux check outright. C1 and C1b are not admissible; C4 is the only admissible candidate so far; PL variants must also pass V-13 outright. TL to re-plan WT-2 accordingly." The part on PL variants was not asked on Pete's card. The Team Lead has put it to him (F-0240), and I write no answer to it. I also wrote in the Team Lead's D-0013 rulings on F-0210, F-0229 and F-0135.

**No series count, gap, cap or limit changes, and 8.8, β and the stopping test are untouched (option C was not chosen).** The one new requirement is decision #14's: a new solve method must pass V-13 outright on the adversarial set.

| Section | Change | Basis |
|---|---|---|
| 6.4 V-13, 6.6 | V-13 on the adversarial set becomes a standing gate. v0's one miss (764 core, hot rodded, set index 330: max \|Δφ\| 1.008e-4 against the 1e-4 limit; CALC-006 v1) is documented and kept, not fixed. A new solve method (an M3.3 candidate or a later solver step) is admissible only if it passes V-13 outright. 6.6's finding rule now covers only what decision #14 does not answer: a further V-13 miss by v0's method | decision #14; F-0142, F-0143 |
| 2.4 | "What a new method must keep" gains the V-13 outright rule | decision #14 |
| 11.3 (d), item 6, class S outlook, budget | Proceed condition (d) adds "passes V-13 outright"; item 6 reports V-13. The outlook says that C4 is the only admissible candidate. The whole-session estimate is marked an upper estimate, since the Team Lead re-plans WT-2 | decision #14 |
| 11.4 | Admissibility record. C1 and C1b fail V-13 on the 764 map, so they are not admissible. C1a and C1a+C1b were already out (F-0193). C4 (lean export `L4`) passes V-13 and is final class S. It is the only admissible candidate | decision #14; CALC-007 V-13 cells |
| 6.9 R2 | The note on C1's and C1b's narrow R2 failure is marked moot | decision #14 |
| 12 | The manual states today's flux error on these loadings and the decision #14 rule (new bullet; AC-14 item 2) | decision #14 |
| 2.5, 11.7, 14.1 | New open item: does decision #14 also cover per-loading convergence? I give F-0240's two options and the items each answer would touch (2.5, 11.7, 6.9 R3 and adoption, 12). I answer nothing | F-0240 (Team Lead, D-0013) |
| 11.1 rule 2c, 11.6.1 (12), 11.7 item 1 | The name-offset A/A run is reduced to the headline only. It runs in window WT-AA, before WT-P's judged series, and its bound is stated beside the 11.7 item 1 reading. The 560 / P = 16 configuration and the rule (b) clause are dropped, because no rule (b) reading near a gap is judged in M3 now | F-0210, scope reduced (Team Lead, D-0013) |
| 11.3 (Budget), 11.6, 11.7 item 3 | WT-P's planned length and the P = 1 information series times are labelled "planning estimate, not a judged result". The measured times go into CALC-007. They support no decision, so no notebook is kept for them. F-0229 closed (finder) | F-0229 option 2 (Team Lead, D-0013) |
| 9.11, 11.3 item 2, 14, 14.1 | F-0135 recorded as moot for M3. Under decision #14 there is no faster method to select, so a P = 1 bar cannot change the selection. It stays with Pete's escalations until the M3 gate | F-0135 (Team Lead, D-0013) |
| 13 | New terms: pass V-13 outright, admissible candidate, name-offset A/A run | — |
| 14, 15 | Findings and traceability updated. F-0142, F-0143 and F-0210: Resolutions written (fixed-pending-confirmation). New finding F-0242 (the D-0012 pre-check still names lean C1) | — |

**Unchanged on purpose.**
- **8.8, β and the stopping test.** Option C was not chosen, so 5.5, 5.6, 7.6 and 7.7 gain no step either.
- **Every count, gap and limit.** The rule 2b table, the 2,500 s cap, the 1.1x and 1.3x bars, the 5% limit, the 0.95 and 1.0 thresholds and the per-candidate total of 2292 s stay as they are. The headline A/A run uses the rule 2b table's existing headline row for 4 series, 4 × 65, as the D-0011 ruling's "at least 4 series" already gave it; that is not a new count.
- **The D-0012 pre-check**, with its lean-C1 condition. F-0242 asks the Team Lead whether that condition stays now that C1 is not admissible.
- **Decision 2** (F-0144) stays open with Pete; Decision 3 stays withdrawn.
- **The behaviour layer.** I did not read SPEC-BEH-001 for v6.3. I have not checked whether B-8.0, B-8.3 or B-10.4 need wording for decision #14.

**What I read for v6.3.** SPEC-TECH-001 v6.2; `log/decisions.md` (row 14); findings F-0135, F-0142, F-0143, F-0210, F-0229 and F-0240, with the Team Lead's triage notes; and CALC-007's recorded outputs (the cells "V-13 on the adversarial set", "M3.6 V-13 on the adversarial set", "L4: full class check against v0" and "D-0012 conclusions"). I ran nothing. I did not read the D-0013 dispatch notes, CALC-006 or CALC-012; figures from them are as F-0142, F-0143 and F-0240 quote them.

### 0.00000 Version 6.2 (dispatch D-0012, milestone M3, 2026-12-01)

I applied the Team Lead's rulings of D-0012 on F-0208, F-0225, F-0213 and F-0210. Version 6.2 changes no agreed behaviour and answers no customer decision. **No series count, gap, cap, limit or customer item changes.** The per-candidate total of 2292 s (2332 s with the profile run) is unchanged; only the window that holds the candidate's 11.7 series changes. The only new numbers are planned times: about 22 s for each P = 1 information series of 11.7 item 3, and WT-P's planned length, about 220 s plus 86 s for each candidate under 11.7 item 2. Both are derived from the rule 2b table and rule 2's own stopping rule; I raised F-0229 to have them recorded in a notebook.

| Section | Change | Basis |
|---|---|---|
| 11.1 rule 2c (Stability, per series), rule 3 | A replacement series takes the cell of the series it replaces (the same spawn order and the same slot for R). It runs after all the planned series of the window. Rule 3's "later in the same session" points to this. | F-0208 item 1, option 1 (Team Lead, D-0012) |
| 11.1 rule 2c (Export slots), rule 5, 1.3, 13 | A version that is not a commit (a workspace export with patches) goes into the slots as byte copies of its workspace export, hash-checked file by file, instead of by `git archive`. A commit is still exported by `git archive`. | F-0208 item 2, option 1 |
| 11.7 item 3, 11.3 (Budget) | The information series of 11.7 item 3 run for item 1 only (PL on v0's method against v0). Each has a planned time: about 25 s at 560 / P = 75, about 45 s at 764 / P = 75, and about 22 s at each P = 1 configuration. | F-0208 item 3, option 1 |
| 11.1 rule 2c (Timing windows), 11.3 (Budget), 11.7 item 2 | A candidate's 11.7 series (4 × 65, 86 s) runs and is counted in WT-P, not WT-2. The candidate's WT-2 time is its judged grid (2206 s) plus its profile run (40 s), 2246 s. I keep checking the 2,500 s cap against the candidate's total over both windows (2332 s), as v6.1 did, so moving the series frees no room under the cap. I place the 40 s profile run in WT-2 with the candidate's grid, which F-0208 item 4 asked about. | F-0208 item 4, option 1; profile run: my choice (team-owned) |
| 2.4, 11.4 | New rule: the engine behind `_solve`, and the engine of every timed export, does no per-step work that its method does not need. New rule: a change that only makes an engine lean must give results bit-identical to the export it replaces, on the regression and adversarial cases, or it is checked again in full as a new export. 11.4 records the lean exports that D-0012 builds beside the D-0009 ones. | F-0225, option 1 (Team Lead, D-0012); `investigate-F-0225/summary.txt` |
| 11.3 | New paragraph: the D-0012 pre-check runs before WT-2, with the Team Lead's pass rule. WT-2 stays closed until it passes. | F-0225 (Team Lead, D-0012) |
| 11.4, 11.6 | C1a's row no longer says "on the larger test cores". It quotes the two ratios as QA's F-0164 reopening gives them and says which baseline I could not check. The Wielandt run range "3.9 to 12.0x" is dropped; I cite CALC-005 instead, as F-0213 offers and RCR-002 process change C asks. | F-0213 (QA) |
| 11.1 rule 2c, 11.6.1 (12) | The Team Lead's D-0011 ruling on F-0210 (an A/A name-offset run at the start of WT-2, with a fixed rule) is written in, with a **placeholder** for the bound on g. I enter the bound from the WT-2 A/A result in the next revision. | F-0210 (Team Lead, D-0011 and D-0012) |
| 1.3, 13 | New terms: replacement series, information series, hash-checked byte copy, engine overhead and lean engine, the D-0012 pre-check. The export slot entry names byte copies. | — |
| 14, 15 | Findings and traceability updated. New finding F-0229 (a notebook for the WT-P planned times). | — |

**Unchanged on purpose.**
- **Every count, gap and limit.** The rule 2b table, the 2,500 s cap, the 1.1x and 1.3x bars, the 5% limit and the 0.95 and 1.0 thresholds stay as they are.
- **The candidate set.** The lean exports carry the same methods as the D-0009 exports; F-0193's admissibility rulings stand.
- **The bound on g.** It stays a placeholder until the WT-2 A/A result is given to me (D-0012 item 4).
- **Decisions 1 and 2** stay open with Pete (14.1).

**What I read for v6.2.** SPEC-TECH-001 v6.1; findings F-0208, F-0210, F-0213 and F-0225, with the Team Lead's triage notes and rulings in them; and `build/prototypes/solver/investigate-F-0225/summary.txt`. I did not read RES-LIT-002 v4, CALC-005 or the D-0012 dispatch itself. So the F-0213 fixes remove what I cannot check rather than confirm it, and the D-0012 rulings are written as the findings quote them.

### 0.0000 Version 6.1 (dispatch D-0011, T-M3.4-3, 2026-12-01)

I applied the Team Lead's rulings of D-0011. Version 6.1 changes no agreed behaviour and answers no customer decision. **No series count, gap, cap, budget or class limit changes.** The 7.5 limits lose their "provisional" mark, as CALC-008 v2 and QA's rerun confirmed them as written. The only number that changes in the text is the closed-form agreement figure of the cycle-length row ("within 4.6% on the adversarial set"), which is an explanation and is not judged.

| Section | Change | Basis |
|---|---|---|
| 11.3 (b), 11.7, 11.6.1 (7), (11), 11.6, 11.1 rule 2b | **Case (i) holds.** The Team Lead ruled that "the upper 90% bound" of D-0010 is the one-sided 90% upper bound (the 90th bootstrap percentile, 0.0163; 2 × = 0.0327 < 0.035), so CALC-011 v3 gives case (i): v5.1's model with σ_c = 0. The case (iii) fallback is deleted from 11.3 (b) and 11.7. 11.6.1 (11) (solver work, work ratio W) is deleted, because only the fallbacks used it; the item number stays empty so that (12) keeps its number. The export slots (F-0187) stay. The counts stay the larger of the two designs (764 / P = 75 / 1 at 3 × 9), because case (i) alone gives no larger one (it gives 3 × 8 there). | F-0190 (Team Lead's ruling) |
| 11.3 (Budget) | The "Sensitivity to σ_c" bullet is reworded: the χ² check and the slot difference D catch extra scatter between series (σ_p underestimated, or a slot offset). A σ_c above 0 shows only through later A/A runs in the pool (11.6.1 (7)). | F-0205 option 1 |
| 7.5 | "Provisional" is removed from the derived-limit table: CALC-008 v2 confirmed every row on the adversarial set, and QA-RERUN-CALC-008-v2 repeated every number. The cycle-length row now says "within 4.6% on the adversarial set". The open item on rodded outputs is replaced by the five-mode rule: `class_check.py` reports modes A, B, C, A2 and C2; a class S verdict is final only when all five give it; a verdict that differs between modes holds adoption until Pete chooses the rule (F-0191). The five modes, the fixed-rod rerun, the sensitive-loading rule and the converged reference are defined. I confirm the Test Engineer's working choices (F-0168 items 1 to 3; F-0192 items 1 to 4). The CALC-008 v2 measurements are added beside v1's. | D-0011 (Decision 3 withdrawn); F-0082, F-0168, F-0176, F-0192; CALC-008 v2; QA-RERUN-CALC-008-v2; class-check-fix-note-D-0010 |
| 2.5, 7.7 item 6, 11.3 (c) and item 5, 11.7 | Each class S judgement points to the five-mode rule of 7.5. | D-0011 item 3 |
| 11.3 | The optional long-run cell runs for information only: one series per configuration, no rule (b) verdict. Rule (b) on 8 cycles is judged on the default grid's two 8-cycle P = 16 configurations. | F-0199 option 2 (Team Lead's ruling) |
| 6.9 | R2 and R3 use CALC-003's measured lock tolerances (CALC-003 v2: every key at its 7.4 starting value). Rank flips are counted under each objective's strict lexicographic order (cv, c, s), as the GA ranks. "Beyond tolerance" for a tuple sort is decided by the component that decides the pair's order. R2 gains the Team Lead's near-miss text. | F-0194 (Team Lead's ruling) |
| 11.4, 14 | C1a and C1a+C1b are recorded as not admissible (R2 failed by orders of magnitude; on the 560 core k-eff and cycle length exceed B-8.2 between batch and alone). The float32 PL variants `pl-c1b` and `pl-c1a+c1b` fail R3, so they cannot be adopted. | F-0193 (Team Lead's ruling); CALC-012 v2 |
| 11.1 (Scope; rule 2b) | The scope sentence names CALC-014's speed-up section (M4.12). For a configuration that CALC-011 did not measure, its R median comes from CALC-002's one-thread median, or its estimate from CALC-002's per-loading cost, and the search for the nearest R median stays on the same core. | F-0204 option 1 |
| 6.10, 6.1 | CALC-006 v1 and v2 run on the v0 export (M3.2); the M4 versions are v3 (T-M4.2-5) and v4 (T-M4.2-6), which import `toybwr` only. I aligned the matching sentence of 6.1, which carried the same stale version numbers. | F-0207 |
| 11.1 rule 2c, 11.6.1 (12), 1.3, 13 | **What export slots achieve is restated.** A folder offset has three parts: f (the slot folder, common to every version in it) is cancelled; h (one version in one slot) is only averaged, and D shows its slot-varying part; g (the version's own folder name, the same in both slots) stays in M, and neither D nor the χ² check can see it. v6 overstated this. Equal-length folder names are now required (v6: "where practical"). Whether to bound g with a short A/A or accept it is raised to the Team Lead as F-0210. No count changes. | F-0187, reopened by the Engineer (passed on by the Liaison during D-0011); F-0210 |
| 14.1 | The Decision 1 row lists the items that each option of the revised card would touch (A, B, C). The Decision 3 row records the withdrawal and points to 7.5. I choose no option. | D-0011 items 3 and 8 |
| 1.3, 13 | New terms: step flip, smooth gain, sensitive loading, converged reference, fixed-rod rerun, rerun floor, the five `class_check.py` modes. "Solver work, work ratio" removed with 11.6.1 (11). | — |
| 14, 15 | Findings and traceability updated. F-0082 and F-0199 closed by me as finder. | — |

**Unchanged on purpose.**
- **Decisions 1 and 2** stay open with Pete. 14.1 lists what each option of Decision 1's revised card would touch, and I choose none. V-13 (6.4), 6.6, B-1.9 and B-8.2 are unchanged.
- **The Decision 2 row of 14.1** is unchanged. D-0011's handling of the Decision 2 card was not in my inputs.
- **The σ_p in use (0.0372)** stays the larger of the two per-series terms, and the 764 / P = 75 / 1 count stays 3 × 9. Nothing in 11.1 rule 2b's table or in the 2292 s budget changes.
- **C1 and C1b.** Their R2 admission is settled on CALC-012 v3 under the v6.1 near-miss text of 6.9 R2 (F-0193 ruling). I record it and decide nothing.

**What I read for v6.1.** SPEC-TECH-001 v6; CALC-008 v2 (recorded outputs); QA-RERUN-CALC-008-v2; class-check-fix-note-D-0010; CALC-003 v2 (recorded outputs); CALC-012 v2 (recorded outputs); CALC-011 v3 is not re-read, and its figures are as v6 and F-0190 give them; and findings F-0082, F-0168, F-0176, F-0190, F-0191, F-0192, F-0193, F-0194, F-0199, F-0204, F-0205 and F-0207. I ran nothing, because timing windows may be open. I did not have D-0010 notes section 1.1 or the revised Decision 1 card itself. The card's three options are as D-0011 words them.

### 0.000 Version 6 (dispatch D-0010, T-M3.3-18, 2026-12-01)

I set the timing numbers that v5 and v5.1 left provisional. They come from CALC-011 v3, which holds three A/A samples: S1 (the v1 grid, window WT-C), S2 (QA's WT-Q rerun) and S3 (the new rule-2c run, window WT-AA, with spawn order and export path alternated). QA-RERUN-CALC-011 (v2 addendum) reproduced every number I use here exactly from the raw times. I apply the Team Lead's rulings of D-0010 sections 2 and 3. **No paired-rule value or series count for the M3.3 and M3.6 configurations is provisional any more.** Version 6 changes no agreed behaviour. It writes in no answer to Decisions 1 to 3 (14.1). No customer limit changes: the 1.1x and 1.3x bars, the 5% limit, the 1.10 budget and Decision 2's fail path stay as they are.

**The variance-model verdict, and my proposed reading of "upper 90% bound" (F-0190, for the Team Lead to confirm).** Under alternation the configuration effect is gone: S3's configuration means do not differ (permutation p = 0.949), and the pooled σ_c is 0 at its point value. CALC-011 v3 still returns case (iii), by the default branch of the D-0010 rule. Case (i) fails only on its second condition, "2 × the upper 90% bound of the pooled σ_c is below 0.035":
- read as the upper end of a two-sided 90% interval (the 95th bootstrap percentile, the notebook's reading), 2 × 0.0188 = 0.0377, which fails;
- read as a one-sided 90% upper bound (the 90th percentile), 2 × 0.0163 = 0.0327, which passes, so the verdict is case (i).

**I propose the one-sided reading,** because "upper 90% bound" usually names a one-sided bound. The Team Lead wrote the rule, so the Team Lead confirms the reading. I wrote v6 so that no number depends on the answer:
- both cases give σ_c = 0 at the point value;
- I judge and plan with σ_p = 0.0372, the larger of the two per-series terms (the pooled σ_b is 0.0371);
- at every configuration I adopt the larger of the two models' designs. They differ only at 764 / P = 75, where I take 3 × 9 rather than 3 × 8.

The case (iii) fallback of D-0010 is written into 11.3 (b) and 11.7, as the ruling asks. On today's numbers it applies nowhere: even 2 × the larger bound, 0.0377, is below every 0.05 gap. If the Team Lead confirms case (i), I delete the fallback text at the next revision, and nothing else changes.

| Section | Change | Basis |
|---|---|---|
| 11.1 rule 2 | The worker that is started first also warms up first, so the warm-up order follows rule 2c's spawn order. In a judged configuration, a series runs until it has both its n_s pairs and rule 2's own stopping rule. | F-0186 option 1 (the spec part); CALC-011 v3 S3 design |
| 11.1 rule 2a | Values confirmed: the pair floor of 7 and the 10 s minimum (as each series' stopping rule), the stability limit 0.25, and the A/A acceptance \|b̂\| ≤ 2 SE. "Provisional" is removed. | CALC-011 v1 to v3; QA-RERUN-CALC-011 |
| 11.1 rule 2b | The gaps are confirmed (0.10 for 11.2; 0.05 for 11.3 (b) at P = 75). There is a table of k and n_s for every threshold-judged configuration of M3.3 and M3.6, with at least 3 series at each. A new rule covers configurations that CALC-011 did not measure. | F-0161, F-0181, F-0179 (Team Lead's rulings, D-0010); CALC-011 v3 S3 step 5 |
| 11.1 rule 2c | **Export slots:** each version is exported twice, into two folders at equal depth. R and C run from different slots, and they swap slots from series to series, crossed with the spawn order. **Windows:** a candidate and its own v0 series always share one timing window. When a window holds several candidates, their series are interleaved within it. The old "what CALC-011 v2 computes" item becomes a calibration record. | F-0187 option 1; F-0189 option 1, as D-0010 section 3 rules the split of WT-2 |
| 11.1 rules 3, 5, 6 | Rule 3: the limit is confirmed. Rule 5: "same session" means the same timing window for each compared pair of versions. Rule 6: the default-thread information runs leave the WT-2 windows. They run once, for v0 and the selected candidate, so that the candidate cap holds. | F-0189; D-0010 (2,500 s cap; unjudged information runs go first) |
| 11.2 | Gap 0.10 is confirmed. The counts follow the rule for unmeasured configurations. The false-fail rates of the noise cases are labelled **indicative**: they are one-series figures without σ_b, not rates under the M ± 2 × SE rule. The CALC-004 budget is left to its component spec. | F-0161; F-0179; D-0010 |
| 11.3 | **The budget is restated with the chosen k: 2292 s (38.2 min) per candidate** for the judged grid and its 11.7 series, within the 2,500 s cap. Rule (b) has its counts and the case (iii) fallback. The proceed rule names M ± 2 × SE. | CALC-011 v3 S3 step 5; D-0010 section 3 |
| 11.4 | New sentence: C1a's cap means it cannot remove the F-0142 problem, so it is a speed candidate only. C1a's factors are relabelled as step-count ratios. The Wielandt run range is now 3.9 to 12.0x over the two CALC-005 runs. The precision paragraph cites RES-LIT-002 v4 sec. 1.3 and no longer paraphrases v3. | F-0165 (option 1); F-0164 (reopened by QA) |
| 11.5 | The 5% tie window is checked against the v6 headline design: it is about 1.3 standard errors of the difference between two readings. | derived (11.6) |
| 11.6, 11.6.1 | (3): SE² = σ_c² + (σ_p² + w̄²) / k. (6): the gaps are confirmed. (7): the pooled values over S1 to S3, the case verdict and when a gap is unresolvable. (9): the k ≥ 3 floor. (10): the check uses σ_p. New (11): solver work and the work ratio. New (12): the slot difference. The basis rows are updated. | D-0010 section 3; F-0180; F-0181; F-0187 |
| 11.7 | 4 series of 65 pairs at the headline for items 1 and 2 (item 2 takes the headline values). The series run in window WT-P. Case (iii) fallback with the work ratio. | D-0010; F-0179; F-0189 |
| 6.4 V-13 | The plain tol 1e-12 reference runs with a cap of 1,000,000 iterations. A reference that reaches its cap makes the check invalid, not passed. | F-0167 (Team Lead's ruling) |
| 6.10 | The CALC-011 row names v3. | — |
| 1.3, 13 | New terms: series, M and SE, k and n_s, σ_b, σ_p, σ_c, position bias, spawn order, export slot, export path effect, slot difference, timing window, solver work and work ratio. | — |
| 14, 15 | Findings and traceability updated. New finding F-0199 (the optional long-run cell under k ≥ 3). | — |

**Unchanged on purpose.**
- **F-0168 and F-0176** wait for T-M3.4-3. **F-0160** waits for the next SPEC-BEH revision.
- **Decisions 1 to 3** stay open with Pete (14.1). In V-13 I add only the reference's iteration cap, a team detail of how the check runs, which the Team Lead ruled. The pass rule, and whether the adversarial set gates new methods, are unchanged.
- **The CALC-004 budget (11.2)** is not rechecked here. CALC-011 did not measure its entry points. Its component spec (T-M4.3-2) computes its counts by the rule for unmeasured configurations (11.1 rule 2b) before window WT-b.
- **F-0186 (the timing worker)** stays with the Engineer. v6 states only what the worker must do (rule 2c).

**What I read for v6.** SPEC-TECH-001 v5.1; CALC-011 v3 (recorded outputs; I ran nothing, as this task is reading and writing only); QA-RERUN-CALC-011 with its v2 addendum; D-0010 notes sections 2 and 3; and findings F-0127, F-0157, F-0161, F-0164 (with QA's reopening), F-0165, F-0167, F-0177, F-0179, F-0180, F-0181, F-0186, F-0187, F-0189 and F-0190. I did not read RES-LIT-002 v4 or CALC-005 v2. The 11.4 corrections use the figures that QA's F-0164 reopening quotes from them.

### 0.00 Version 5.1 (dispatch D-0009, amendment for F-0177, 2026-12-01)

QA's WT-Q rerun of CALC-011 (QA-RERUN-CALC-011) found that A/A series medians scatter from series to series far more than one series' 2 × RSE allows. In both recorded runs, 7 of 28 series lie more than 2 × RSE from 1, where about 1.4 are expected, with medians up to about 1.11. Each pair of worker processes seems to carry its own offset, which pairing does not cancel. So v5's interval, median ± 2 × RSE on one series, plus pair minimums, would be optimistic: more pairs shrink the RSE but not the offset. I take **F-0177 option 1**, with option 2's between-series term as the variance model and option 3 for the A/A acceptance:

| Section | Change |
|---|---|
| 11.1 rule 2 | The judged number is M, the mean of the medians of k series, each run in its own fresh pair of worker processes. The interval is M ± 2 × SE. |
| 11.1 rule 2a | The A/A acceptance tests the pooled position bias against its own standard error, \|b̂\| ≤ 2 SE. It replaces v4's ±0.02, which QA's rerun failed on chance alone. |
| 11.1 rule 2b | Pair minimums become a series count k and pairs per series n_s with 2 × SE < g. Since σ_b does not shrink with pairs, k > (2σ_b / g)². |
| 11.1 rule 2c (new) | The series design: fresh processes per series; spawn order alternated; candidates' series interleaved; rule 3 applied per series; what is reported; what CALC-011 v2 computes for T-M3.3-18 from the 56 recorded A/A series, with no new timing. |
| 11.6.1 | Item (3) redefined (M, SE with the between-series term σ_b). New items: (7) estimator of σ_b, (8) position bias b̂, (9) design rule for k and n_s, (10) χ² consistency check. Basis rows added. |
| 11.3 | Its r, r_lo and r_hi are M and M ∓ 2 × SE. The rules of 11.2, 11.3 and 11.7 are otherwise unchanged in wording. Their "median" is M by 11.6.1 (3). |

The gaps are unchanged (0.10 and 0.05; F-0161 still proposes the two the ruling did not name). No customer limit changes. Numbers (σ_b, k, n_s) are set at T-M3.3-18 from CALC-011 v2, and v5.1 sets none. **Budget risk:** k series per judged configuration multiply its cost. The "about 20 minutes per candidate" of 11.3 is rechecked at T-M3.3-18.

### 0.0 Version 5 (dispatch D-0009, milestone M3, 2026-12-01)

I revised this layer for the team-owned spec findings of M3 so far, as the Team Lead ruled them in D-0009. Version 5 changes no agreed behaviour, and it writes in no answer that Pete has not given. Three customer decisions are open with Pete (Decisions 1 to 3 of D-0009); I list them in section 14 and say which items each answer will touch. The 7.5 rodded-output rule is written as an open item with Decision 3's three options and none chosen.

| Section | Change | Basis |
|---|---|---|
| 7.5 | The cycle-length row (`L_efpd`, `shortfall`) is replaced by a per-loading limit: the largest change that the code's own `_cycle_length` gives over the corners of the ±2.0e-4 box around the replaced version's ARO k-eff values. The closed form is kept as the explanation only. The table stays "provisional" until CALC-008 v2 (T-M3.4-3). | F-0152; CALC-008 v1 A3 |
| 7.5 | New open item "rodded-output rule, pending F-0153", with the three options of Decision 3 as D-0009 puts them, and none chosen. `class_check.py` reports all three. The "Riskiest assumption" paragraph now gives the CALC-008 v1 measurements. | F-0153; Decision 3; CALC-008 v1 Parts B to D |
| 7.4 | `cost` (and BWR-cost `s`, the same number) is exact, like `n_fresh` and `n_lim`. This aligns 7.4 with B-8.2 ("costs identical"). | F-0150; CALC-003 v1 (spread exactly 0) |
| 11.1, 11.2, 11.3, 11.7 | The band conditions are judged on the median's two-standard-error interval, median ± 2 × RSE, not on the pair-ratio IQR band. A value is clearly above or below a threshold only when the whole interval is. New rule 2b: a minimum pair count per judged configuration, so that 2 × RSE is below the gap it must resolve. The counts are marked "to be confirmed at T-M3.3-18 from CALC-011 v2". | F-0157 (Team Lead's ruling, option 1); CALC-011 v1 |
| 11.1 rule 2 | Unchanged: the 10 s minimum is on the reference side. | F-0156 (Team Lead's ruling) |
| 11.2 | The noise cases now cover every n from 7 to about 54, including R medians between about 0.185 s and 1.43 s. | F-0163 |
| 11.4, 11.3 | RES-LIT-002's time factors are marked as direction-only literature estimates; "3 to 16x" becomes "3 to 24x" as in RES-LIT-002 v3; C1's "1.2 to 1.3x" is labelled a step-count ratio. | F-0164; RCR-002 cause A |
| 11.6 | New 11.6.1: each precision rule of section 11 is defined once, with its formula (RSE, ratio RSE, the two-standard-error interval, δ, resolving power, the pair minimum). Other sections and notebooks cite it. The basis table gains rows for the judged interval, the gaps and the pair minimums. | F-0157; RCR-002 cause C |
| 9.3, 9.4 | Reworded: `toybwr` has no `model()` function and no cached model; `toybwr.model` is the submodule `toybwr/model.py`. Layout (2.1) and the pickle path of 9.6 unchanged. | F-0158 (option 1) |
| 6.10 | The CALC-007 row names the M3.6 cost series: the section "M3.6: per-loading convergence cost (11.7)", rerun by QA with CALC-007. CALC-008 and CALC-011 rows name their v2 content. | F-0148 |
| 3.5, 8.5, 8.7 | The 0.22 hot worth and the CPR note are no longer marked "proposed": CALC-005 reproduced them and F-0040 is closed. | F-0040 (closed, D-0009) |
| 1, 13 | New terms: two-standard-error interval, gap, pair minimum, resolving power, box limit, stopping margin, search step pattern. | — |
| 14, 15 | Findings and open items updated. T-M2.8-6 is done: F-0021, F-0022, F-0023 and F-0080 are closed in their files. | D-0009 |

**Unchanged on purpose.**
- **Step order (F-0147).** Hot worth, then a class S solver, then per-loading convergence, as in v4 (2.3, 5.6, 11.7). The Team Lead kept it; PLAN-MS-001 v4 now agrees.
- **Customer items.** V-13 (6.4), 6.6, B-1.9 and B-8.2 are not changed. F-0142, F-0143 and F-0144 are open with Pete (section 14).
- **SPEC-BEH-001** stays at v4. No section number it cites has changed. Its traceability table names "SPEC-TECH-001 v4"; the section numbers there still hold for v5. One behaviour item still carries a "proposed" mark whose condition is now met (B-7.5); I raise that as F-0160 rather than change the customer-owned layer.

**What I read for v5.** Brief v5, SPEC-BEH-001 v4, SPEC-TECH-001 v4, PLAN-MS-001 v4, CALC-003 v1, CALC-008 v1 and CALC-011 v1 (recorded outputs; I ran nothing, because a timing window was open), findings F-0040, F-0142 to F-0144, F-0147, F-0148, F-0150, F-0152, F-0153, F-0156 to F-0158, and, passed on by the Liaison during the dispatch, F-0163, F-0164 and RCR-002. The wording of Decision 3 comes from the D-0009 assignment. I did not read RES-LIT-002 v3 itself; the 11.4 figures from it are as F-0164 quotes them.

### 0.1 Version 4 (dispatch D-0008, milestone M2.8, 2026-12-01)

I revised this layer for Pete's decisions #12 and #13, as the Team Lead gave them in D-0008 (I did not read `log/decisions.md`), for the Team Lead's decisions on F-0127 and F-0128, and for F-0132 and F-0154. SPEC-BEH-001 v4 records the behaviour side.

| Section | Change |
|---|---|
| 1 | Sources and terms: internal step, final version, pre-release identifier, per-loading convergence, paired timing, seed loadings, rank flip, round-off level. |
| 2.3 | New rows: pre-release identifiers; the order of the number-moving steps; per-loading convergence after the solver; no model-side objective functions; how the stamp reaches saved GA results; analysis refuses mixed identifiers; paired timing. |
| 2.4, 2.5 (new) | F-0023 B is decided. New 2.5 specifies per-loading convergence as a stopping rule at the seam. |
| 3.4, 3.11 | Diagnostic keys decided (F-0023 B). A BWR `Problem` carries the identifier as an added attribute. |
| 5.1, 5.2, 5.4 | The settings suffix is `.modified` (was `+modified`), so the identifier holds one valid semantic version. |
| 5.5, 5.6 | Rewritten (decision #12): internal steps with pre-release identifiers `2.0.0-dev.N` in landing order, one final version `2.0.0`; class N row 1a after the seam (F-0132); solver before per-loading convergence, with reasons. |
| 5.7, 5.8 (new) | The identifier in every saved GA result of the repository's scripts; what the Liaison asks the CPGA thread to record. |
| 6.1, 6.4, 6.7 | F-0020: V-05 now judges against the BM-07-2D values reproduced in CALC-001 v2. V-14 split: (a) stays in CALC-006, (b) is CALC-012. |
| 6.9 | Rewritten: CALC-012, the batch-dependence measurement and standing check, with its seeding, rank flips, round-off rule and fast pytest subset. |
| 6.10 | CALC-011 to CALC-014 with owners. |
| 7.3, 7.5, 7.6, 7.7 | Baselines named by version; every step's baseline kept as the record; float32 is class S unless shown otherwise; batch-dependence rule through CALC-012; reports CALC-009, CALC-010, CALC-013 and the cumulative CALC-014. |
| 9.10 | Marked historical: F-0125 A and F-0126 A are decided. |
| 9.11, 9.12 (new) | Optimizer-neutral review of the `toybwr` interface (decision #12 (3)); what makes the folder liftable, and what F-0125 option B would add later. |
| 10 | New model-side test of batch dependence; stamp tests for the GA scripts; objective-equality test. |
| 11 | Paired-timing rule (decision #13, F-0128 decision); proceed rule (b) in paired terms; F-0080 B bars on paired medians; float32 class S; open statement on class S at 1.3x on the 240 core; M3.6 cost rule (new 11.7); committee's other speed ideas as notes; F-0154 fixes in 11.2, 11.3 and 11.6. Paired-rule values marked "to be confirmed from CALC-011". |
| 13 to 15 | Glossary, findings (F-0135, F-0136) and traceability (decisions #12, #13). |

**Order of the number-moving steps.** I moved per-loading convergence after a class S solver, against PLAN-MS-001 v3 (reasons in 2.3 and 5.6). The Planner aligns `tasks.md`; the Team Lead may revert it.

### 0.2 Version 3 (dispatch D-0007, milestone M2.7, 2026-12-01)

I revised this layer for decision #11 and AC-15 (the toy model becomes its own package that imports nothing from the GA code) and for three findings on the timing protocol (F-0060, F-0120, F-0112). I planned on F-0125 option A (a top-level package `toybwr/` in this repository) and F-0126 option A (`ssga.bwr_toy` stays as a permanent adapter with no warnings). Section 9.10 says in one place what changes if Pete picks another option.

| Section | Change |
|---|---|
| 1 | Scope, sources and terms for the package split and the new timing rules. |
| 2.1 | Rewritten: the layout of `toybwr/` and what is left in `ssga/bwr_toy.py`. The planned checks module moves to the model side (`toybwr/checks.py`). |
| 2.3 | The v2 row that rejected moving the implementation is replaced: each risk it named (module identity, the `_MODEL` singleton, `DATA_PATH`, the relative import of `Problem`) is answered in section 9. New rows for the data-file, cache, command-line and test-location choices. |
| 2.4 | The solver seam is `toybwr.ToyBWR._solve`; the private solver module is `toybwr/_solvers.py`. |
| 3 | Frozen names unchanged. Each now has a route through the adapter (section 9.4). `ToyBWR()` with no argument loads the model's own copy of the 240 file (3.1, 9.3). New command line `python -m toybwr` (3.6). Import-time behaviour of both packages (3.8). |
| 4.1 | `ToyBWRInputError` lives in `toybwr/checks.py`. |
| 5 | The version stamp lives in `toybwr`; the adapter exposes the same objects (5.2). `data_is_released` defined so it does not depend on the folder (5.2). The split is the first change inside step 1 (1.0.0) of the version sequence (5.6). |
| 6 | F-0112 item 3: the adversarial search runs once per solve type, each ranked by its own dominance ratio (6.6). F-0112 item 4: V-13(a) at M3.2, V-13(b) after the seam exists (6.4). Notebook ids made final per PLAN-MS-001 (6.10). |
| 7 | F-0112 items 1 and 2: no `git worktree` before M4.1; baseline files named `bwr_toy_regression_baseline_v0.*` everywhere. Baselines and the adversarial set live in `toybwr/tests/data/`; one baseline is read by a GA-side lock and a model-side lock (7.3, 7.6). The data-hash check covers both data folders. |
| 9 | Rewritten: it replaces v2's alias section. Package split and adapter: layout, data files, adapter contents, identity and binding rules, pickling, command lines, import isolation, riskiest assumption, other options. |
| 10 | Test split: model tests in `toybwr/tests/`, run with `ssga` blocked; GA-side tests unchanged plus adapter, data-copy and suite-runner tests. |
| 11 | F-0060: CALC-004's entry points stated (11.2); the 8-cycle ratio text corrected (11.3). F-0120: stability judged on IQR/median with a limit of 0.25; repeats until at least 7 and at least 10 s of timed time; flagged configurations go to the Team Lead (11.1). Budget rechecked from CALC-002 (11.2, 11.3). Proceed rule (b) made noise-aware (11.3; F-0128). New 11.6: the basis of every number in section 11. Root-cause review RCR-001. |
| 12 | Documentation hooks for `toybwr`; the manual describes `toybwr` and stays GA-agnostic. |
| 13 to 15 | Glossary, findings (F-0125 to F-0128) and traceability (AC-15). |

I did not read `log/decisions.md`; the decision text comes from brief v5 (AC-15, Q1) and the D-0007 assignment. I did not have the literature review or its addendum as inputs for this version; the literature citations of v2 stand unchanged, and no reference in them bears on the package split (it is a software-structure choice, not a physics or numerical-method choice).

### 0.3 Version 2 (dispatch D-0005, 2026-12-01)

I revised this layer for brief v3 and for Pete's decisions #3 to #10, as the Team Lead gave them in D-0005. The changes:

| Section | Change |
|---|---|
| 1 | Sources and terms updated; RES-LIT-002 references cited as [Rn] with n ≥ 35. |
| 2.3, 2.4 (new) | Solver boundary: a private seam `ToyBWR._solve` behind which a new eigenvalue method plugs in; public `power_iteration` and `solve_core` keep their arithmetic. |
| 3 | Every name in EXT-CPGA-001 added (3.10); `ssga/problems.py`, `benchmarks/run_benchmark.py`, `benchmarks/analyze.py` and `tests/test_ssga.py` read and added (3.11, 3.12); section 3.9 closed (F-0025). |
| 4.2, 4.7 (new) | `label` stays in shipped files; confirmation that no CPGA or harness input is rejected. |
| 5.5, 5.6 (new) | Version increments for solver changes; the model version sequence v0 → 1.0.0 → 2.0.0 (hot worth) → 3.0.0 (class S solver, if any). |
| 6 | Notebook ids corrected (CALC-001 holds the benchmark expected values; CALC-002 is the solver cost profile); V-05 uses BM-07-2D values in CALC-001 (F-0020); V-13 also covers the GA-path seam; the adversarial set is stored and reused. |
| 7.3, 7.5 to 7.7 (new) | Rebaseline rules; accuracy classes N and S (decision #9), replacing the class N/D draft of D-0004; per-version baselines; the before/after report. |
| 8 | Albedo formula note; hot worth 0.22 (proposed) and how the model applies a blade worth; dominance ratios and Chebyshev bounds of the shipped cores; the Chebyshev recurrence and stopping rule as implemented; solve call sites. |
| 11 | Rewritten: common timing rules (one BLAS thread, medians; F-0060, F-0061), CALC-004 (10% budget), the M3.3 measurement protocol with CALC-002 as baseline, the four-candidate set and the selection rule. |
| 12 | AC-12, AC-13 and AC-14 documentation hooks. |
| 13 to 15 | Glossary, findings and traceability updated. |

Notebook ids that do not exist yet (CALC-006 to CALC-010) are my suggestions; the Team Lead assigns final ids. (Version 3: PLAN-MS-001 v2 confirmed CALC-003 to CALC-010 as final.)

## 1. Scope, sources and terms

### 1.1 What this layer covers
This layer says how the team meets the behaviour layer (SPEC-BEH-001 v4; the v5 draft in review records decisions #14 and #15). It covers: the frozen public interface (AC-2), the solver boundary (AC-2, AC-9), the error rules (AC-6), the version stamp and model version sequence (AC-10, AC-1), the verification of the diffusion solve (AC-3), the regression lock, the accuracy classes for a solver change and the before/after report (AC-1, AC-9), a physics record taken from the code (AC-4, AC-11, F-0002, F-0005), the package split and the `ssga.bwr_toy` adapter (AC-15, AC-2, decision #11), the timing protocols (AC-9), and the test and documentation hooks (AC-5, AC-7, AC-8, AC-12 to AC-14).

### 1.2 What I read
- **For version 7:** listed in change note 0.0000000.
- **For version 6.3:** listed in change note 0.000000.
- **For version 6.2:** listed in change note 0.00000.
- **For version 6.1:** listed in change note 0.0000.
- **For version 6:** listed in change note 0.000.
- **For version 5:** listed in change note 0.0.
- **For version 4:** brief v5, the use cases, SPEC-BEH-001 v3 and SPEC-TECH-001 v3, PLAN-MS-001 v3, RCR-001, EXT-CPGA-001, CALC-001 v2 and CALC-002 v2 (recorded outputs; I ran neither, because this dispatch is reading and writing only and timing runs may be under way), and findings F-0020, F-0021, F-0022, F-0023, F-0080, F-0125 to F-0128, F-0132 and F-0154. In the repository (read only): `ssga/bwr_toy.py`, `ssga/problems.py`, `ssga/reference_ga.py`, `benchmarks/run_benchmark.py`, `benchmarks/run_bwr_benchmark.py`, `benchmarks/run_reference_ga.py` and `benchmarks/analyze.py`. I did not read `tests/test_reference_ga.py`, `ssga/algorithms.py` or the CPGA code for this version; 5.7 names the two checks this leaves for the M4.4 component spec.
- **For version 3:** brief v5, the use cases, SPEC-BEH-001 v2 and SPEC-TECH-001 v2, PLAN-MS-001 v2 (milestones), EXT-CPGA-001, CALC-002 v2 (with its recorded outputs), and findings F-0021, F-0022, F-0023, F-0060, F-0080, F-0112, F-0120, F-0125 and F-0126. In the repository (read only): `ssga/bwr_toy.py`, `ssga/__init__.py`, `ssga/problems.py`, `ssga/reference_ga.py`, the three data files, `tests/test_bwr_toy.py`, `tests/test_reference_ga.py`, `tests/test_ssga.py`, `benchmarks/run_bwr_benchmark.py`, `benchmarks/run_benchmark.py`, `benchmarks/run_reference_ga.py`, `benchmarks/analyze.py`, `README.md` and `requirements.txt`. The repository has no install file (`setup.py` or `pyproject.toml`); every entry point puts the repository root on `sys.path` or runs from it.
- **For version 2 (unchanged where v3 does not touch it):** brief v3, use cases, literature review v2 (RES-LIT-001, references R1 to R34 cited as [Rn]), literature addendum 01 (RES-LIT-002, references R35 onward), QA-CIT-002, benchmarks (RES-BEN-001, cited as BM-nn), EXT-CPGA-001 (the CPGA thread's account of its use of the model), CALC-001, CALC-002 (method and configuration; the copy I had held no outputs and its Conclusions cell said PENDING), and findings F-0001 to F-0005, F-0020 to F-0025, F-0040, F-0041, F-0060 and F-0061.
- In the repository (read only): `ssga/bwr_toy.py`, `ssga/data/bwr_toy_data.json`, `bwr_toy_data_560.json`, `bwr_toy_data_764.json`, `ssga/reference_ga.py`, `ssga/__init__.py`, `ssga/problems.py`, `tests/test_bwr_toy.py`, `tests/test_reference_ga.py`, `tests/test_ssga.py`, `benchmarks/run_bwr_benchmark.py`, `benchmarks/run_reference_ga.py`, `benchmarks/run_benchmark.py`, `benchmarks/analyze.py`, `docs/bwr-toy/manual/bwr-toy-manual.md` and `README.md`.
- I did not read `ssga/algorithms.py`, `ssga/metrics.py`, `ssga/operators.py`, the CPGA code or `log/decisions.md`. Section 3.9 explains why none of these leaves an interface item open. Decision texts come from brief v3, the finding triage notes and the D-0005 assignment.

### 1.3 Terms of art
- **Coarse-mesh finite-difference diffusion solve (one node per assembly, no nodal correction):** the model's solve. One-group, two-dimensional diffusion; each assembly is one mesh-centred node; neighbours are coupled by the plain finite-difference term D/h²; boundary faces use an albedo condition through a half-node. No coupling correction from a higher-order solution.
- **CMFD:** Pete's shorthand for the solve above, used in the brief. In the literature CMFD names a nonlinear acceleration method in which the coarse-mesh coupling is corrected to reproduce a nodal or transport answer (Smith 1983 [R18]; Sutton [R19]; Zerkle [R20]). The model has no such correction. In team documents I write the full term; where "CMFD" appears it means only the plain solve (F-0003).
- **Power iteration:** repeatedly applying A⁻¹·diag(k-inf) to a flux guess until it stops changing; gives the fundamental mode (k-eff and flux).
- **Dominance ratio (DR):** second-largest over largest eigenvalue of the iteration operator. Plain power iteration reduces its error by about this factor per iteration [R21, R23].
- **Chebyshev acceleration:** a semi-iterative method that combines successive power iterates with Chebyshev-polynomial weights to converge faster, assuming all error modes have ratios in [0, β] [R21 to R24]. The model's β is an assumed upper bound on the DR.
- **Albedo (α):** ratio of the partial current returning into the core to the partial current leaving it, at the outer boundary.
- **Mirror (reflective) boundary:** zero net current through a face; used on the quarter-core symmetry planes.
- **Coarse-mesh error:** the difference between the one-node-per-assembly k-eff (or power) and the exact solution of the same diffusion problem, found by mesh refinement.
- **Regression lock:** a test that compares every output for a fixed set of loadings with a stored baseline and fails if any differs by more than a set tolerance.
- **Hot path:** code that runs many times per evaluation (inside the depletion loop, the critical search or the power iteration). Checks must stay off it to meet AC-9.
- **Eigenvalue solve, solve method:** one call that finds k-eff and the fundamental-mode flux of a batch of k-inf maps. The solve method is the algorithm used (plain power iteration, Chebyshev-accelerated power iteration, Lanczos, …). A change of solve method keeps the discretisation (section 8.2) and so the converged answer; it changes outputs only by the stopping error.
- **Solver seam:** the private method `ToyBWR._solve` (section 2.4) through which every eigenvalue solve of an evaluation passes, so a new method can be plugged in at one place. From M4.10 the class lives in `toybwr/model.py`.
- **Accuracy class N / class S:** the two kinds of admissible solver change (section 7.5). Class N moves no output beyond the B-8.2 limits; class S moves k-eff by at most 20 pcm and bundle power by at most 0.5% (decision #9) and needs its own model version.
- **Batch dependence:** a loading's outputs changing with the other loadings in its batch (F-0021).
- **Adversarial set:** a fixed, stored set of deliberately difficult loadings (high dominance ratio, decoupled, strong checkerboard, fresh on the periphery) on which every solve method must converge and meet its class (section 6.6).
- **Headline case:** the timing configuration that decides AC-9: one-cycle `ssga.reference_ga.evaluate_population` on the 240 core at P = 75 (section 11.3).
- **Speed-up:** the median over pairs of the ratio old time / new time, from paired timings on the same machine, same configuration and fixed thread count (11.1). v3 used the ratio of two medians.
- **BLAS thread count:** the number of processor threads the linear-algebra library (OpenBLAS here) uses for one matrix product; fixed by `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` and `MKL_NUM_THREADS` before numpy is imported.
- **Kendall tau:** a rank-correlation coefficient between two orderings of the same items; 1 means the same order.
- **Top-10% overlap:** the share of the best tenth of a population under one version that is also in the best tenth under the other.
- **Model version vN:** v0 is current main before any change (the export the team uses is recorded in the B0 metadata, 7.3); 1.0.0, 1.x, `2.0.0-dev.N` and 2.0.0 are the `MODEL_VERSION` values of section 5.6.
- **Internal step:** a model version on the team branch that brings in one approved change; each number-moving step has its own identifier, baseline and before/after report (AC-1). Not merged to main and not released to GA users (decision #12).
- **Final version:** `2.0.0`, the one version released to GA users, on the numbers of the last internal step (decision #12; M4.12).
- **Pre-release identifier:** a semantic version with a hyphen part, here `2.0.0-dev.N`. By semantic-versioning precedence it sorts after every 1.x and before `2.0.0`, so a step can never be mistaken for the final version.
- **Per-loading convergence (per-row stopping):** each row of a batched solve stops on its own convergence test and leaves the active batch; F-0021 option B (section 2.5).
- **Paired timing:** the candidate and the reference are timed one right after the other inside each pair, alternating which goes first; each pair gives one ratio; the judged number is the median ratio, reported with its IQR (11.1 rule 2). From v5 a threshold is judged on the median's two-standard-error interval (11.6.1).
- **Two-standard-error interval (of a median ratio):** median ± 2 × RSE × median, written "median ± 2 × RSE". A value is clearly above (below) a threshold only when the whole interval is above (below) it (11.6.1). From v5.1 the judged interval is M ± 2 × SE over k series (11.6.1 (3)).
- **Gap:** the distance a judged rule must resolve, for example 0.10 between 1.0 and the 1.1x bar (11.6.1).
- **Pair minimum (v5; replaced in v5.1):** the least number of pairs a judged configuration needed so that its 2 × RSE was below its gap. From v5.1 a judged configuration has a series count k and pairs per series n_s instead (11.1 rule 2b).
- **Resolving power:** the smallest effect a timing measurement can tell apart from no effect: 2 × SE for the judged series design, 2 × RSE for one series alone, δ for a band test (RCR-002; 11.6.1 (5)).
- **Box limit (cycle length):** the class S limit on `L_efpd` and `shortfall` for one loading: the largest change of the code's own `_cycle_length` over the corners of the ±2.0e-4 box around the replaced version's ARO k-eff values (7.5).
- **Stopping margin (rod search):** the distance between a search solve's |k − k_crit| and `search_tol_dk`. A change in the solve larger than this can change the number of search steps (CALC-008).
- **Search step pattern:** the list of loadings still searching at each step of the critical search in one evaluation (CALC-008).
- **Seed loadings (CALC-012):** the slowest-converging loadings found on a core, placed in batches to provoke batch dependence (6.9).
- **Rank flip:** two loadings of one batch whose order under an objective differs between their in-batch scores and their scores alone (6.9).
- **Round-off level (batch dependence):** every in-batch versus alone difference within the lock tolerance of 7.4, and no rank flip except between loadings whose objective values differ by no more than that tolerance (6.9).
- **Package split:** moving the model's code, data files and tests out of the GA package `ssga` into the package `toybwr`, which imports nothing from `ssga` (AC-15).
- **Adapter:** the module `ssga.bwr_toy` after the split. It re-exports the model's objects under their old names and holds the GA glue (section 9.3).
- **GA glue:** the parts of today's `ssga/bwr_toy.py` that exist only for the GA harness: `Problem` (imported), `_MODEL`, `model()`, `_f_cost`, `_f_margin`, `make_problems`, `BWR_PROBLEMS` and `register`.
- **Re-export:** binding a name in the adapter to the very object defined in `toybwr` (`from toybwr import ToyBWR`), so `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR`. Not a copy and not a wrapper.
- **Identity rule / equality rule:** a test statement that two names refer to the same object (`is`), or, where they cannot, that they have equal values or equal behaviour (section 9.4).
- **Import isolation:** the property that importing and using `toybwr` never imports `ssga` or any `ssga.*` module, directly or indirectly (section 9.8).
- **Guarded copy:** a file kept in two places with a test that fails on any byte difference between them (section 9.2).
- **Rebinding (monkeypatching):** assigning a new object to a module attribute at run time, for example `ssga.bwr_toy.power_iteration = wrapper`. It changes what later lookups through that module see, not what other modules see (section 9.5).
- **IQR (interquartile range):** the 75th minus the 25th percentile of a set of timed repeats (`numpy.percentile`, default linear interpolation). Unlike the range (max − min), one slow repeat does not set it.
- **Stability statistic, stability limit:** IQR / median of a configuration's timed repeats, and the largest value accepted for a judged configuration (0.25, section 11.1).
- **Minimum total timed time:** the least sum of timed repeat times a configuration must reach before it stops repeating (10 s, section 11.1).
- **Relative standard error (RSE) of a median:** the expected scatter of a median from rerun to rerun, as a fraction of the median. I estimate it as 0.93 × (IQR / median) / √n for n repeats (normal approximation, section 11.6).
- **Series (timing; v5.1):** one fresh R worker and one fresh C worker, started for that series only, one untimed warm-up each, then pairs under 11.1 rule 2. It is the sampling unit of a judged timing (rule 2c).
- **M and SE:** M is the mean of the medians of a configuration's k series. SE is its standard error, including the between-series terms (11.6.1 (3)).
- **Series count k and pairs per series n_s:** how many series a threshold-judged configuration runs, and the least number of pairs in each (11.1 rule 2b).
- **Between-series standard deviation σ_b, and its parts σ_p and σ_c:** σ_b is the scatter of the offset that each fresh worker pair carries. σ_p is the part that is new with each series, which averages down over k. σ_c is the part that is fixed by the configuration, which does not average down (11.6.1 (7)).
- **Position bias b̂:** the mean offset from 1 of A/A series medians, that is a bias between the two worker positions (11.6.1 (8)).
- **Spawn order:** which worker of a series is started, loaded and warmed up first (rule 2c).
- **Export slot:** one of two folders at equal depth that each hold a copy of every version timed in a window (rule 2c): a `git archive` export of a version that is a commit, or a hash-checked byte copy of the workspace export of a version that is not (v6.2).
- **Hash-checked byte copy (v6.2):** a copy of a workspace export made file by file, with the SHA-256 of every file recorded in the source and in the copy, and no mismatch allowed (rule 2c; F-0208).
- **Replacement series (v6.2):** the one extra fresh series that replaces a series above the stability limit. It takes the replaced series' cell (spawn order and R's slot) and runs after the window's planned series (rule 2c).
- **Information series (v6.2):** a series that is reported but not judged against a threshold, such as those of 11.7 item 3.
- **Engine overhead, lean engine (v6.2):** per-step work in a solve loop that the method does not need (masks, per-row bookkeeping arrays, compaction on steps where nothing is tested). A lean engine does none (2.4; F-0225).
- **Pre-check (D-0012; v6.2; rule replaced in v7):** short fresh-process timings of the lean exports against v0, with one pass condition (Lv's t_v0 / t of pooled medians ≥ 0.80 at 240 / P = 75). It must pass before any judged timing window opens (11.3). **M4 form (v7.1; F-0251 item 2):** one short unpaired series of each version in the window at 240 / P = 75. It has one pass condition, t_ref / t_test ≥ 0.80 on pooled medians, where t_ref is the window's reference version and t_test the version under test. It runs before each of WT-b, WT-d and WT-h (11.3; v7.2: WT-m and WT-n are removed under decision #16).
- **Judged window (v7.1):** a timing window that holds a timing judged under 11.1. In M4 these are WT-b, WT-d and WT-h (v7.2: WT-m and WT-n are removed under decision #16). A **suite-runtime window** (WT-a0, WT-a, WT-s, WT-g) times the test suite and holds no judged timing.
- **Product-layout A/A run (v7.1):** a name-offset A/A run whose copy sits on disk the way the window's own versions do (team-branch worktrees or exports in the two slots of 11.1 rule 2c). v7.1 placed it in WT-m and WT-n. v7.2 removes both windows (decision #16), so it does not run in M4.
- **Pooled median, slow process (pre-check; v7):** the pooled median is the median of all of one version's timed calls at one configuration, over all its processes. A slow process is one whose own median is above 1.3 × v0's pooled median (in M4, the window's reference version's) at the same configuration (11.3).
- **Cost ratio (v7 term; rule of v4):** c_i = t_C,i / t_R,i = 1 / r_i, the ratio a cost judgement uses (11.1 rule 2; 11.7). Above 1 means the candidate is slower.
- **Export path effect:** a timing offset tied to the folder a version runs from, found at one configuration in CALC-011 v3 (F-0187). It can have three parts (v6.1): f, tied to the slot folder and common to every version in it; g, tied to the version's own folder name and the same in both slots; and h, specific to one folder (one version in one slot). Slots cancel f, average h and leave g in M (11.1 rule 2c).
- **Slot difference D:** the mean of the series medians with R in slot a, less the mean with R in slot b (11.6.1 (12)). It shows f and h; it cannot show g.
- **Timing window:** a stretch of machine time kept for timing, with no other computation on the machine. From v6 it is the unit within which compared versions run (rule 2c).
- **Step flip (v6.1):** a loading's search step pattern differs between two runs: at some state or predictor it makes one more or one fewer search solve (CALC-008).
- **Smooth gain (v6.1):** how much an output moves per pcm of a uniform k-eff shift on every solve, measured where the shift flips no search step (7.5).
- **Sensitive loading (v6.1):** a loading whose smooth gain, measured on the replaced version, exceeds 2 class S limits per pcm in rodded power or ARO k-eff (7.5).
- **Converged reference (v6.1):** the replaced version's evaluation of a case's sensitive loadings with every solve replaced by plain power iteration at tol 1e-12, capped at 1,000,000 iterations (7.5).
- **Fixed-rod rerun, rerun floor (v6.1):** the candidate run again with every critical search (all 15 per evaluation) replaced by one solve at given node insertion fractions; the rerun floor is how far the same rerun moves the replaced version's own outputs (7.5).
- **Modes A, B, C, A2, C2 (v6.1):** the five ways `class_check.py` judges class S on rodded outputs (7.5).

## 2. Structure and approach

### 2.1 Where things live
From M4.10 on (F-0125 option A), the model is the top-level package `toybwr/` in this repository, and `ssga/bwr_toy.py` is a thin adapter. Section 9 gives the full design; this is the map.

| Path | Holds | Imports |
|---|---|---|
| `toybwr/__init__.py` | the public names of the model, re-exported from the modules below; `__all__`; `__version__` | the `toybwr` modules only |
| `toybwr/model.py` | `DATA_PATH` (the model's own 240 file), `core_data_path`, the physics functions (`kinf_two_mode`, `_albedo_coeff`, `build_operator`, `dominance_estimate`, `power_iteration`, `solve_core`) and the class `ToyBWR` with its solver seam `_solve` and the private solver constant `_SOLVER` (2.4). Today's code of `ssga/bwr_toy.py` lines 34 to 611, moved without change at M4.10 | numpy, json, os; `toybwr.checks`, `toybwr.version`, `toybwr._solvers` |
| `toybwr/checks.py` | `ToyBWRInputError(ValueError)` and the private check helpers of section 4 (replaces the v2 plan for `ssga/bwr_toy_checks.py`) | numpy |
| `toybwr/version.py` | `MODEL_VERSION`, `RELEASED_DATA_SHA256`, `data_sha256` (section 5) | hashlib, json |
| `toybwr/cli.py` | `main(argv=None, *, default_data=None)`: the command line of section 3.6; `default_data=None` means `toybwr.DATA_PATH` | `toybwr.model`, `toybwr.version` |
| `toybwr/__main__.py` | `sys.exit(main())` for `python -m toybwr` | `toybwr.cli` |
| `toybwr/_solvers.py` (only if needed) | private solver implementations behind the seam, when the M3.3 method needs more than about 100 lines (2.4) | numpy |
| `toybwr/data/` | the canonical `bwr_toy_data.json`, `bwr_toy_data_560.json`, `bwr_toy_data_764.json` (9.2) | — |
| `toybwr/tests/` | the model's own tests, `conftest.py`, and `data/` with the regression baselines and the adversarial set (sections 7, 10) | `toybwr` only; `ssga` is blocked |
| `ssga/bwr_toy.py` | the adapter: re-exports of the model names, plus `DATA_PATH` (frozen, `ssga/data`), `Problem` (relative import), `_MODEL`, `model()`, `_f_cost`, `_f_margin`, `make_problems`, `BWR_PROBLEMS`, `register`, `main` (section 9.3) | `toybwr`, `.problems`, `.` (for `PROBLEMS` in `register`) |
| `ssga/data/` | guarded byte-identical copies of the three data files (9.2) | — |
| `tests/` | the three existing test files (unchanged), the GA-side lock, the adapter, data-copy and suite-runner tests, and the two generator scripts (sections 7, 10) | `ssga` (and `toybwr` where a test compares the two) |
| `build/calcs/` (workspace) | calculation notebooks (sections 6, 7, 11) | — |

Before M4.10 (M4.1 only), nothing above exists except the M4.1 files: the GA-side lock in `tests/`, the generator scripts in `tests/`, and the baseline and adversarial-set files in `toybwr/tests/data/` (7.3). M4.10 is the first change to product code (5.6).

### 2.2 Checked public entry points, unchecked internals
Each public entry point that a user calls (the constructor, `decode`, `encode`, `evaluate_patterns`, `evaluate_loading`, `solve_core`, `power_iteration`, `build_operator`, `main`; all in `toybwr`, and reached unchanged through the adapter) checks its arguments once and then calls an internal function that does the arithmetic. The model's own calls inside an evaluation (depletion loop, critical search, Haling iteration, SDM solves) go straight to the internal functions. So the checks run once per call, not once per power iteration.

The internal functions must contain the exact arithmetic of today's code, in the same order, so that results stay bit-identical in the same environment. The regression lock (section 7) enforces this.

### 2.3 Alternatives I considered
| Choice | Alternatives | Why I chose it |
|---|---|---|
| Hand-written checks in a private module | JSON Schema (`jsonschema`) or `pydantic` | The brief allows only numpy and scipy (B-0.3). Hand-written checks also give messages in plain words. |
| Checks at public entry points only | Checks inside every function | Checks inside `power_iteration` would run hundreds of times per evaluation and break AC-9 for small batches. |
| New exception class subclassing `ValueError` | Plain `ValueError`; a new class not under `ValueError` | Existing callers (the CLI, `run_reference_ga.py`) catch `ValueError`; a subclass keeps them working (B-2.5) and lets new callers catch model input errors alone. |
| Move the implementation into `toybwr`; `ssga.bwr_toy` becomes an adapter that re-exports the model names and keeps the GA glue (decision #11) | (a) v2's alias: keep the code in `ssga.bwr_toy` and let `toybwr` re-export it; (b) copy the code into `toybwr` and keep the old copy in `ssga` | (a) fails AC-15: importing `toybwr` would import `ssga`. (b) would give two classes and two sets of numbers to keep in step. v2 rejected the move for four risks; v3 answers each: **module identity**, by re-exporting the same objects and stating identity rules and the rebinding rule (9.4, 9.5); **the `_MODEL` singleton**, which stays in the adapter, built from the frozen `ssga/data` path, as GA glue (9.3); **`DATA_PATH`**, which keeps its frozen `ssga/data` value in the adapter, while `toybwr.DATA_PATH` names the model's own copy and a guard keeps the two copies byte-identical (9.2); **the relative import of `Problem`**, which stays in the adapter, so `ssga.bwr_toy.Problem` and `register()` work as today (9.3). EXT-CPGA-001 shows the CPGA uses only attributes, methods and result keys of the model, all reached through the same class. |
| Canonical data files in `toybwr/data/`, guarded byte-identical copies in `ssga/data/` | (a) one copy in `ssga/data/`, read by `toybwr`; (b) one copy in `toybwr/data/` and symbolic links in `ssga/data/`; (c) one copy in `toybwr/data/` and the adapter's `DATA_PATH` pointing there, with `ssga/data/` removed | (a) makes the model depend on the GA folder, so it cannot be used or moved on its own (AC-15). (b) git stores links, but a checkout on a system without link support (for example Windows with `core.symlinks` off) gets small text files instead of data, and the failure is a JSON error far from the cause. (c) breaks frozen users: `DATA_PATH` is frozen as the `ssga/data` path (TB), the benchmark scripts' default `--data` is `ssga/data/...`, and the CPGA names `ssga/data/bwr_toy_data.json`. Copies cost one test and a two-file edit at each data change (only the hot-worth step `2.0.0-dev.1` plans one). Section 9.2. |
| `ssga.bwr_toy.model()` keeps its own cache, built from the adapter's `DATA_PATH` | Delegate to a cached model inside `toybwr` | A module-level cached model is GA glue (it serves `BWR_PROBLEMS` and the harness), and decision #11 keeps GA glue on the GA side. `toybwr` then has no global state and builds nothing at import. Section 9.3. |
| `ssga.bwr_toy.main` is a small adapter function that calls `toybwr.cli.main` with the frozen `ssga/data` default | Re-export `toybwr.main` itself | Re-exporting would silently change the default `--data` of `python -m ssga.bwr_toy` to the `toybwr` copy. The output would be the same, but section 3.6 freezes the default as `DATA_PATH`. Section 9.7. |
| Model tests in `toybwr/tests/`, run in their own process with `ssga` blocked; `tests/test_toybwr_suite.py` runs them so `python -m pytest tests` still runs everything | `tests/toybwr/` inside the GA test folder | Tests inside `tests/` would run in the same process as GA tests, where `ssga` is importable and usually already imported, so they could not show that the model stands alone; and copying `toybwr/` out would leave its tests behind. Section 10. |
| Keep the natural `__module__` of each class (`toybwr.model`, `toybwr.checks`) and treat those module paths as stable | Set `__module__ = "toybwr"` on the public classes | Overriding `__module__` makes `inspect` look for the class source in `toybwr/__init__.py`, which confuses tools and tracebacks. Stable module paths give pickles a fixed address. Section 9.6. |
| Data hash of canonical JSON | Hash of raw file bytes | Canonical JSON ignores whitespace and key order, so reformatting a file does not change the identifier, while any value change does. |
| Version line on the error stream in CLI runs | A header line on standard output | Keeps the standard-output table byte-identical for anyone parsing it (AC-1, AC-2). |
| Do not add nodal correction (true CMFD) | Add a nodal correction to cut coarse-mesh error | It would change every output (AC-1) and is new physics (out of scope). The literature [R18 to R20, R28] says the uncorrected solve carries coarse-mesh error; I report that error instead (section 6). |
| Do not use the IAEA 2D benchmark (BM-10) | Run BM-10 | BM-10 needs a two-group solver; the model is one-group. The review [R25 to R27] marks it as not applicable. |
| A private solver seam `ToyBWR._solve`; public `power_iteration` keeps today's arithmetic | (a) Change the body of `power_iteration` when `beta` is given; (b) add a public `method=` argument | (a) would silently change a public function that the tests (TB `test_chebyshev_matches_plain_power_iteration`) and users call with fixed expectations, and would make the verification reference move with the thing it verifies. (b) adds a public argument that must then be frozen forever before the method is chosen. The seam keeps every public name unchanged (AC-2) and puts the choice in one place. |
| Solver choice held in a private module constant, not in the data file | A data key such as `control.solver` | A data key would change the data hash and the data-file schema, and would let a user data file pick an unverified method. The method is code, so it belongs to `MODEL_VERSION`. |
| Hot worth change applied to all three data files | Change the 240 file only | All physics values are identical in the three files (section 8); keeping them identical keeps the appendix cores comparable with the primary core. |
| M3.3 candidates limited to the RES-LIT-002 section 1.5 shortlist | Also time nodal, CMFD-nodal, Wielandt, sparse and dense eigensolvers | RES-LIT-002 sections 1.4 and 1.5 rule these out for speed with stated evidence; nodal and CMFD-nodal also move k by hundreds of pcm [RES-LIT-002 §1.2; R20, R40, R42], outside decision #9. I follow the review. |
| Per-loading adaptive Chebyshev bound only | A population-based bound (RES-LIT-002 C1a lists "a bound from a quick estimate of each batch's dominance ratio") | A batch-wide bound makes each loading's numbers depend on the rest of the batch, which F-0021 forbids for new methods. This is my one departure from the review's wording; the per-loading form keeps the review's mechanism. |
| Internal steps numbered as semantic-versioning pre-releases of the final version, `2.0.0-dev.N` in landing order; final `2.0.0` (v4, decision #12) | (a) a new MAJOR per step (2.0.0, 3.0.0, 4.0.0, final 5.0.0); (b) build metadata, e.g. `2.0.0+step.1`; (c) a fixed number per change (`-hotworth`, `-solver`) | (a) GA users would meet a "5.0.0" after never seeing 2 to 4, and an internal 2.0.0 could be taken for a release. (b) Semantic versioning ignores build metadata for order, so steps would not sort, and the identifier already uses `+` for the data hash (5.1). (c) Conditional steps (M4.6, M4.11) would leave gaps and names that sort alphabetically, not in landing order. Pre-releases sort before the final, after 1.x and among themselves numerically (dev.2 < dev.10), and the `-dev.` part marks them as not final. Checked against 5.1 in 5.6. |
| Class S solver before per-loading convergence (v4) | PLAN-MS-001 v3 order: per-loading convergence (M4.11) before a class S solver (M4.6) | (1) Decision #13 drops per-loading convergence to option C if it would delay the final version; as the last step it can be dropped without redoing a later step's baseline and report. (2) M3.3 judges candidates on v0's batch-wide stopping rule; landing the solver first lands what M3.3 measured, and CALC-010 compares like with like. (3) Per-row stopping lives in the method's own stopping test (C4 already stops per row; C1a has per-row bounds), so it is written once, on the method that ships. M3.6 times it on top of each proceeding candidate as well as v0 (11.7), so nothing is lost by the order. The Team Lead may revert; the rules of 2.5, 5.6 and 11.7 hold in either order. *v7: historical. M3.3 selected no solve method (11.5), so no solver step lands and the order question does not arise (5.6).* |
| `toybwr` exposes no objective functions; `_f_cost`, `_f_margin` stay GA glue (v4, decision #12 (3)) | Expose bit-identical plain functions `toybwr.cost_objective`, `toybwr.margin_objective` | Each is three result keys of one `evaluate_patterns(decode(X))` call: (`shortfall`, `cost`, `cv`) and (`shortfall`, `pbpr`, `cv`); a function adds no computation. The (c, s, cv) triple, with its "critical" and "nice-to-have" roles, is the SSGA harness's convention, so it would put one optimizer family's framing into the model; an annealer builds a scalar energy and a multi-objective method a vector from the same keys. New public names are frozen for good (AC-2). Decision #11 keeps the `Problem` wrappers GA side. The user guide shows the key mapping, and a test proves it bit-identical (10.2). Section 9.11. |
| Stamp reaches benchmark rows through an added `model_version` attribute on each BWR `Problem` instance (v4) | (a) a new dataclass field in `ssga/problems.py`; (b) `run_bwr_benchmark.py` passing the identifier into `run_benchmark.main`; (c) `run_benchmark.py` importing `ssga.bwr_toy` | (a) changes the GA package's problem class. (b) misses any other route that registers the problems, and spawn workers would not see it. (c) ties a generic harness to one problem. An instance attribute set by the adapter's `make_problems` leaves `ssga/problems.py` unchanged, travels with the object into every worker, and is read generically with `getattr(..., None)`. Section 5.7. |
| `analyze.py` refuses mixed identifiers by default, with an override that reports them (v4) | Report only | B-8.6 item 7 and B-12.9 say results of different identifiers are not compared together; a refusal makes an accidental mix impossible, and `--allow-mixed-models` keeps a deliberate comparison possible and visible at the top of the report. No file saved before 1.0.0 is refused, because all its rows have one value, "not recorded". Section 5.7. |
| Paired timings for every judged comparison (v4, decision #13) | v3: each version in its own block, ratio of medians | Decision #13 judges the F-0080 bars on medians of repeated paired timings. Pairing cancels slow drift in machine speed between the two versions, and the spread of the pair ratios measures the noise of the very quantity judged. I apply it to CALC-004 too, so one rule serves every judged ratio. Section 11.1. |
| Fuel-type library in each core file's `fuel_types`, library types marked `"library": true`; default `types` = the non-library types (v7.20, decision #24) | (a) one shared library file; (b) a new top-level section `fuel_library`; (c) default `types` = the types the inventory uses | (a) the identifier names one file's content (5.1, 5.3); a second file needs a second hash, grammar, released table and copy guard, and an outside tool must read two files. (b) `data["fuel_types"][T]` (read by the CPGA, 3.10) would break for a library type. (c) a user file with an unused type would lose it from `types` and shift every later index, with no message. The marker keeps every 2.0.0 user file working as before. SPEC-COMP-MC01-FUELLIB 3.1. |
| A selection builds its own inventory: F fresh candidates per selected type (F = the file's number of fresh entries), then the file's burned entries (v7.20) | (a) inventory unchanged, menu only; (b') the file's per-type count; (c) the file's F fresh slots shared among the selected types | (a) the selection would do nothing on the keys path (B-1.2). (b') a one-type problem could not reach the reference batch size (24, 56, 76 fresh against 15, 35, 47 or 48 per type). (c) leaves types without a candidate when more than F are selected. SPEC-COMP-MC01-FUELLIB 3.4. |
| The selection named in the identifier, `.types.<12 hex>` (v7.20) | a separate result key | Saved GA results already record the identifier and `analyze.py` already refuses mixed identifiers (5.7), so no GA script changes. SPEC-COMP-MC01-FUELLIB 3.6. |
| A and B's unstated Gd2O3 content written as JSON null (v7.20, decision #25) | a placeholder number (−1 or 0); leaving the key out | A placeholder gives a reader a wrong answer with no error, and 0 says "no Gd", which is false; a missing key is the case a generic reader must not meet. SPEC-COMP-MC01-FUELLIB 3.2. |

### 2.4 Solver boundary (AC-2, AC-9)

**Where a new method plugs in.** Every eigenvalue solve made during an evaluation goes through one private method:

```
ToyBWR._solve(which, kin, phi0=None, tol=1e-6)  ->  (keff (P,), phi (P, n_pos))
```

*As built (v7.6).* The build adds a keyword-only `rows=None`, which `critical_search` passes so that the cap count lands on the right loadings. The call form of the method entries is in 4.5.

- `which` is `"hot"` or `"cold"`; it selects `Ainv_hot` and `beta_hot`, or `Ainv_cold` and `beta_cold`, plus any data the method precomputes at model build (for example a float32 copy of the inverse).
- `kin` is the (P, n_pos) nodal k-inf of the rows to solve; `phi0` an optional (P, n_pos) warm-start flux of the same rows.
- It returns k-eff and a flux normalised to mean 1 per row, exactly the contract of `power_iteration`.
- It also records, per row, whether the solve hit its iteration cap (a private side output that `evaluate_loading` adds up into `n_solve_unconverged`; F-0023 option B, decided at #13).

The five call sites that use it (section 8.9) are `haling_shape`, the all-rods-out solve in `state_solve`, each step of `critical_search`, the predictor solves (through `state_solve`), and the two cold stuck-rod solves in `evaluate_loading`. Their signatures do not change.

**What does not go through the seam.**
- Public `power_iteration(Ainv, kinf, phi0=None, tol=1e-7, max_iter=5000, beta=None)` keeps its signature, defaults and arithmetic in every model version. It remains the plain and current-Chebyshev reference.
- Public `solve_core(kinf_map, params, tol=1e-10)` keeps calling plain `power_iteration` (tol 1e-10, max_iter 20000). It is the verification path (section 6) and the reference for the existing tests.
- The importance solve in `ToyBWR.__init__` (plain, tol 1e-12) stays as it is. It feeds the stuck-cell choice, which is discrete; a tiny change there could flip a choice and move the SDM by much more than the solver tolerance.

**Where it lives (v3).** From M4.10 the seam is `toybwr.ToyBWR._solve` in `toybwr/model.py`, and the private solver implementations live there or, beyond about 100 lines, in `toybwr/_solvers.py`. Nothing about the seam is reached through the adapter by name; it is a method of the one class, so `ssga.bwr_toy.ToyBWR._solve is toybwr.ToyBWR._solve`. The M3.3 prototype seam (`build/prototypes/solver/`) is applied to a v0 export, where the class is still in `ssga/bwr_toy.py`.

**Selecting the method.** A private module constant in `toybwr/model.py` (for example `_SOLVER = "cheb-v0"`) names the method; `ToyBWR.__init__` copies it to a private attribute so that tests and notebooks can switch one model instance for comparisons. The v0 method stays in the code under its name after a new one is adopted, so the before/after notebooks and V-13 can run both.

**First step (class N, bit-identical).** At the M4 hardening build, `_solve` with `"cheb-v0"` calls the same arithmetic as today's `power_iteration(Ainv, kin, phi0=phi0, tol=1e-6, beta=β)` at every call site. Because F-0023 B is decided, `_solve` carries its own copy of that arithmetic so it can report the cap; the regression lock proves it bit-identical.

**What a new method must keep (both classes).**
- No public name, argument, default or result key changes; new result keys only if a decision adds them (AC-2, B-2.7).
- `Ainv_hot`, `Ainv_cold` stay float64 attributes with today's values; `beta_hot`, `beta_cold` keep today's values (TB reads them). A method may use them as a cap or fallback.
- Deterministic: the same inputs in the same batch give bit-identical outputs (TR asserts exact equality; B-1.8). No random start vectors unless seeded from the inputs.
- No added batch dependence (F-0021): a row's bound, shift, step count or stopping rule must not depend on other rows' values. A per-row adaptive bound or per-row stopping is allowed. Rounding differences from BLAS kernel blocking at different batch sizes exist today and are measured by V-14, not forbidden.
- Warm starts only from the same loading's own earlier solves in the same evaluation. Warm starts across loadings or across `evaluate_loading` calls are batch or history dependence and are not allowed.
- **No per-step work that the method does not need (v6.2, F-0225).** On each step, the engine behind `_solve` does only the work its method needs. Masks, per-row bookkeeping arrays, compaction and "is anything finished" checks belong only on the steps where the method tests or removes rows. Values that are the same for every active row stay scalars. A timed export of M3.3 or M3.6 follows the same rule, so that the timing measures the method and not the engine's Python overhead. *Why:* F-0225 found that `_solvers.chebyshev` in the D-0009 exports makes about 25 extra small numpy calls per step that v0 does not make. That costs about 20 to 30 µs per step, so the same method as v0 timed at 0.53 of v0's speed at P = 75 and 0.28 at P = 1 on the 240 core (`investigate-F-0225/summary.txt`).
- **A lean engine keeps the numbers (v6.2, F-0225).** A change that only removes engine overhead must give results bit-identical to the export it replaces, on the regression and adversarial cases. Then that export's class (7.5) and CALC-012 (6.9) verdicts carry over to it. If it is not bit-identical, it is a new export: it is checked again in full (7.5, 6.9 and the D-0009 checks) before it is judged.
- **Passes V-13 outright on the adversarial set (v6.3, decision #14).** A new solve method, whether an M3.3 candidate or a later solver step, is admissible only if V-13 (6.4) passes on every map of the adversarial set with no exception: |Δk| ≤ 1e-6 and max |Δφ| ≤ 1e-4 on every solve, and no solve at its cap. Being no worse than v0 is not enough. v0's own recorded miss (6.4, 6.6) is documented and kept; it is no precedent for a new method. A per-loading adaptive bound is still allowed, but a bound capped at β, as C1a's is, cannot remove the cause (F-0165). The rule does not cover per-loading convergence, which is a stopping rule, not a new method: that is judged by its own rule (2.5; decision #15, v7).
- Every existing test passes unchanged. Note that `test_critical_search_holds_keff_and_matches_solve_core` requires the rodded k-eff of the GA path within 1e-5 of `solve_core`, and `test_chebyshev_matches_plain_power_iteration` keeps testing the unchanged public function. So in practice every solve must still converge to about 1 pcm; the 20 pcm allowance of class S covers differences that build up through the rod search and depletion, not a looser per-solve tolerance.

### 2.5 Per-loading convergence (F-0021, decision #13)

**What it is.** A stopping rule at the seam, not a new method. Inside `_solve`, every row (loading) of the batch carries its own convergence test; a row that passes it is finished, keeps its final iterate, gets its k-eff estimate from that iterate, and leaves the active batch; the iteration continues on the remaining rows only. SciPy's elementwise root finders use the same pattern: a per-row mask of active rows, and finished rows taken out of the work.

**Rules.**
1. **Per-row test.** For the Chebyshev method of v0: after the first step, in blocks of 4 as today (8.8), row p is finished when max over nodes of |x_p^m − x_p^{m−1}| · n < tol. The Chebyshev weights depend only on the step number and β (or on the row's own β_p for C1a), so a row's sequence of iterates is the same whatever other rows are active. For a method with its own per-row test (C4 stops on each row's residual), that test is used as it is.
2. **Active-row compaction.** Each product uses only the active rows (`x[act] * kin[act] @ Ainv`). Finished rows are written back to the output arrays once.
3. **Per-row cap.** Each row stops at `max_iter` on its own; the cap flag of F-0023 B is per row.
4. **Rod search.** `critical_search` already drops converged rows (`todo`); with per-row solves each row's search path depends only on that row.
5. **What stays.** Public `power_iteration`, `solve_core` and the importance solve keep their arithmetic (2.4). Warm starts only from the same loading (2.4).
6. **Expected effect on numbers.** A row no longer runs extra iterations for a slow neighbour, so outputs move by about the solver tolerance (1e-6 in the flux test). That is outside the B-8.2 ceiling in places (F-0021), so it is a number-moving step judged by the class S limits of 7.5, with its own identifier, baseline and report (CALC-013).
7. **What remains of batch dependence.** BLAS kernels may round a row's product differently for different numbers of rows. That is round-off, and CALC-012 measures it (6.9).
8. **Cost.** Compaction copies the active rows each iteration; at n = 60 most of `power_iteration`'s time is already outside the product (CALC-002 Conclusions item 2: product about 23% of the total on the 240 core). So the net cost or saving is not known; M3.6 measures it (11.7). *Measured (v7; CALC-007 v4).* The cost is within the limit at the headline (c = 1.038). It is a saving at 560 and 764 / P = 75 (c = 0.950 and 0.907). It is a cost of 15% to 18% at P = 1 (c = 1.155 to 1.181; information only). At P = 1 there is no batch to shrink, so the extra per-step work shows.

**Adoption (decision #13; M3.6, the Team Lead's call).** It goes into the final version only if all hold: the class S limits of 7.5 on the regression cases and the adversarial set, as a final class S (or class N) verdict under the five-mode rule of 7.5 (all five modes give it; v6.1); CALC-012 shows batch dependence at round-off level (6.9); the cost is at most 5% on the 240-assembly headline case under the paired rule of 11.7; and it does not delay the final version (M4.12). Otherwise option C: the manual states the CALC-012 effect of the final version, and CALC-012 stays a standing check.

**Decision #15: per-loading convergence is judged by its own rule (v7; F-0240).** Pete chose "No, use its own rule" (decision card, 21:32Z; `log/decisions.md` row 15). Decision #14's V-13 outright rule (2.4) applies to new solve methods only. Per-loading convergence is adopted if it meets the adoption rule above (decision #13). It does not have to pass V-13 outright. For the record, PL on v0's method (`Lv`, bit-identical to `pl-cheb-v0`) gives v0's V-13 result exactly. It misses on the same one map (764 core, hot rodded) with max |Δφ| 1.01e-4, and it has the same fail count in every core and solve type. The two largest values differ by 7.8e-10, which is round-off, because each version makes its hot rodded maps with its own rod search (CALC-007, cell "M3.6 V-13 on the adversarial set", and v5 Conclusions item 3). So it adds no miss and enlarges none, and the miss stays documented as v0's (6.4 V-13, 12). At M4.11, V-13 runs on the product step as on every model version (6.6). A further miss, or a larger one, is handled by 6.6's finding rule, as for v0's method.

**M3.6 result (v7; the Team Lead's T-M3.6-8 decision, D-0014; not adopted under decision #16, v7.2).** Per-loading convergence on v0's method met every part of its adoption rule, and the team proposed it for the final version. The facts against each part of the rule:
- **Class:** final class S under all five modes of 7.5, against v0 (CALC-007, D-0012 section, item 4).
- **Batch dependence:** R3 met (CALC-012 v3, as CALC-007 v5 Conclusions item 3 cites it). QA-RERUN-CALC-007 did not check this, because CALC-012 was not among its inputs.
- **Cost:** within the 5% limit. c = 1.038, [c_lo, c_hi] = [0.998, 1.078] (11.7 item 1, WT-P, 4 × 65), and QA's repeat in WT-4 gave 1.035, [0.996, 1.075]. Beside it is the bound |g| ≤ 0.055 (11.1 rule 2c). These runs show that the cost is not clearly over 1.05. They do not show that it is below 1.05. If g were as large as its bound, the true cost could lie anywhere from about 0.98 to 1.09 (11.7).
- **No delay:** the Team Lead's call. Per-loading convergence is the last internal step, at M4.11 (5.6).

*(v7, superseded in v7.2.)* It was to land as `2.0.0-dev.2` at M4.11, with its own baseline, its report (CALC-013) and the M4.11 re-time of 11.7.

**Decision #16: not adopted (v7.2).** At the M3 gate Pete chose option B, "Proceed without per-loading conv." (decision card, 23:15Z; `log/decisions.md` row 16). The option as put to him said that one-at-a-time scoring stays 15% to 18% faster and that the batch effect is documented in the manual instead. Per-loading convergence passed its rule but was not chosen. So:
- M4.11 is not run. There is no `2.0.0-dev.2`, no `_2.0.0-dev.2` baseline and no CALC-013 (5.6, 7.6, 7.7).
- The final version keeps v0's batch-wide stopping test (8.8).
- **Option C applies.** The batch effect stays as in v0. CALC-012 reruns on the final version at M4.12 (6.9 item 5), and the manual states the effect in F-0144's option C wording (12).
- The M3.6 facts above stay as the record of M3.

**Why it matters beyond the GA (reasoning, not a requirement).** An optimizer that scores one loading at a time, such as simulated annealing, evaluates each loading alone; a GA evaluates it inside a population. Under today's batch-wide stopping test the two can give the same loading slightly different numbers (F-0021). So batch dependence is also a comparability question between optimizers (decision #12 (3)), and per-loading convergence would remove it. CALC-012 reports the "alone" scores for this reason.

## 3. Frozen public interface (AC-2)

Every item in this section must keep its name, call signature, return type, shape, unit and meaning. "P" is the number of loadings in a batch, "n_pos" the number of fuel positions in the quarter core (60, 140, 191), "n_cand" the number of candidates (78, 182, 247), "S" the number of depletion steps (`cycle.n_steps`, 7 in all shipped files), "n_types" the number of fuel types (2), "n_cells" and "n_groups" the control cells and rod groups. "Used by" names the files that use the item: RG = `ssga/reference_ga.py`, RRG = `benchmarks/run_reference_ga.py`, RBB = `benchmarks/run_bwr_benchmark.py`, RB = `benchmarks/run_benchmark.py`, AN = `benchmarks/analyze.py`, PR = `ssga/problems.py`, TB = `tests/test_bwr_toy.py`, TR = `tests/test_reference_ga.py`, CP = the CPGA (`ssga/cpga.py` on the CPGA branch, per EXT-CPGA-001), MAN = the manual, RM = `README.md`. Section 3.10 lists everything the CPGA uses in one place; section 3.11 covers the problem class and the benchmark harness.

**After the package split (v3).** Every item below keeps working through `ssga.bwr_toy` exactly as frozen here. Section 9.4 gives, for every name of section 3.1 and every data path of section 3.5, its route through the adapter and the identity or equality rule a test checks. Attributes, methods and result keys (3.2 to 3.4) belong to the one class `ToyBWR`, so they are the same through both names by construction. Where this section says "the module", read `ssga.bwr_toy`; the model-side names in `toybwr` are listed in 9.3.

### 3.1 Module `ssga.bwr_toy`: functions and constants
| Name | Signature / type | Returns, shape, units | Used by |
|---|---|---|---|
| `DATA_PATH` | str | absolute path of `ssga/data/bwr_toy_data.json` (stays so after the split; `toybwr.DATA_PATH` is the model's own copy, 9.2) | TB |
| `kinf_two_mode` | `(E, k0, E_bo, k_peak, b)`; broadcastable arrays; E and E_bo in GWd/t, b in 1/(GWd/t) | ndarray shaped like the broadcast of E; hot k-inf (dimensionless) | TB, MAN |
| `build_operator` | `(mask, params)`; mask 2D bool; params dict with `D` (cm), `sigma_a` (1/cm), `h` (cm), `albedo` (0 to 1), optional `symmetry` ("quarter" default, or "none") | `(A, nodes)`: A (n, n) float, loss matrix divided by Σa·h²; nodes (n, 2) int row/column of each fuel node, in `np.argwhere` (raster) order | MAN |
| `dominance_estimate` | `(Ainv)`; (n, n) symmetric | float, DR of a uniform core | internal, MAN |
| `power_iteration` | `(Ainv, kinf, phi0=None, tol=1e-7, max_iter=5000, beta=None)`; kinf (P, n) or (n,); phi0 (P, n); beta None = plain, else Chebyshev bound | `(keff, phi)`: keff (P,), phi (P, n) normalised to mean 1. Arithmetic frozen in every version (section 2.4); after the seam lands, the model's own solves no longer call it directly | TB, MAN |
| `solve_core` | `(kinf_map, params, tol=1e-10)`; kinf_map (nx, ny) or (P, nx, ny), NaN = no fuel | `(keff, flux_map, power_map)`; keff float for 2D input, (P,) for 3D; maps same shape as input, mean 1 over fuel, NaN outside | TB, MAN |
| `ToyBWR` | class, `ToyBWR(path=DATA_PATH)`; from M4.10 the default is `toybwr.DATA_PATH`, a byte-identical copy of the same file (9.2, 9.4) | the model (section 3.2); **v7.20:** keyword-only `fresh_types=None` (`None`, `"all"` or a list of type names; section 16) | RG, RRG, TB, TR, MAN |
| `model` | `()` | the shared `ToyBWR` built from the adapter's `DATA_PATH` (`ssga/data`), once per process; GA glue, stays in the adapter (9.3) | TB, MAN |
| `make_problems` | `()` | dict {"BWR-cost": Problem, "BWR-margin": Problem} | internal |
| `BWR_PROBLEMS` | dict, built at import | as above; every field of each `Problem` is frozen with the values of section 3.11 | TB, RBB, RB, AN, MAN, RM |
| `register` | `()` | adds both problems to `ssga.PROBLEMS`; returns that dict. Must keep working at import time of RBB, so that pool workers started by RB see the problems | RBB, MAN |
| `main` | `(argv=None)` | int exit code (0 success, 2 bad input); section 3.6 | MAN |
| `_f_cost`, `_f_margin` | `(X)`, X (P, n_cand) | (c, s, cv); c and s in EFPD and M$ / ratio | named in MAN as the problems' `func` |
| `_MODEL` | module global | the cached model or None | internal |
| `Problem` | class imported from `ssga.problems` (section 3.11) | attribute of the module by import; the relative import `from .problems import Problem` stays | PR |

New, additive (MINOR version items, section 5). Each is defined in `toybwr` and re-exported by the adapter as the same object (9.4):
| Name | Signature / type | Returns | Defined in |
|---|---|---|---|
| `MODEL_VERSION`, `__version__` | str, e.g. "1.0.0" | code-and-physics version (section 5) | `toybwr/version.py` |
| `RELEASED_DATA_SHA256` | dict {file name: 64-hex str} | hashes of the three released data files; keyed by base name, so it covers both folders (9.2) | `toybwr/version.py` |
| `ToyBWRInputError` | class, subclass of `ValueError` | raised for bad inputs (section 4) | `toybwr/checks.py` |
| `core_data_path` | `(n_assemblies)`, int 240, 560 or 764 | absolute path of that core's data file in `toybwr/data/`; other values raise `ToyBWRInputError` listing 240, 560, 764 (B-4.2) | `toybwr/model.py` |
| `data_sha256` | `(data)`, a loaded data dict | 64-hex str, canonical hash (section 5.3) | `toybwr/version.py` |

### 3.2 Class `ToyBWR`: attributes set by the constructor
| Attribute | Type, shape | Units / meaning | Used by |
|---|---|---|---|
| `data` | dict | the loaded JSON; `data["fuel_types"][T]["label"]` is read by the CPGA for each type name T in `types` | TB, CP |
| `mask` | bool (nq, nq) | True where there is fuel; nq = bounding square of the quarter core | RRG, TB, CP |
| `h` | float | node width, cm | internal |
| `hot`, `cold` | dict with `D`, `sigma_a`, `h`, `albedo`, `symmetry`="quarter" | solve parameters (cm, 1/cm) | TB (`m.hot` passed to `solve_core`) |
| `nodes` | int (n_pos, 2) | row, column of each position; raster order; the position order of every per-position array | RG, RRG, TB, TR |
| `Ainv_hot`, `Ainv_cold` | float (n_pos, n_pos) | inverse loss matrices | TB |
| `beta_hot`, `beta_cold` | float | Chebyshev bounds, min(0.995, DR_uniform + 0.03) | TB |
| `n_pos` | int | positions in the quarter core | RG, TB |
| `order` | int (n_pos,) | centre-outward loading order used by `decode` | internal |
| `cell` | int (n_pos,) | control cell of each position, every cell bladed or not; from `2.0.0-dev.2` the decision #18 cells (v7.18; #19) | RG, TB |
| `n_cells` | numpy int | number of control cells, bladed or not (240: 22, 560: 44, 764: 62 from `2.0.0-dev.2`; 17, 39, 52 before) | RG, TR, TB |
| `cell_bladed` | bool (n_cells,) | **new, additive (v7.18; #19):** True where the cell has a blade (4 assemblies in the full core) | TB, new tests |
| `cell_onehot` | float (n_pos, n_cells) | position-to-cell map | TB |
| `cell_size` | float (n_cells,) | positions per cell | TB |
| `cell_group` | int (n_cells,) | rod group of each bladed cell (octant pairs); −1 for an unbladed cell (v7.18) | TB |
| `n_groups` | numpy int | number of rod groups | TB |
| `group_onehot` | float (n_cells, n_groups) | cell-to-group map; all-zero row for an unbladed cell (v7.18) | TB |
| `importance` | float (n_pos,) | flux² of a uniform cold core (stuck-cell scoring) | internal |
| `types` | list of str, sorted | fuel type names; index = fuel-type index. **v7.20:** with no selection, the non-library types (`["A", "B"]` in the shipped files, as in 2.0.0); with a selection, sorted(selection ∪ the types of the file's non-fresh entries); A and B sort first (section 16) | RG, RRG, TB |
| `tp` | dict of float (n_types,) arrays: `k0`, `E_bo`, `k_peak`, `b`, `cold_swing0`, `cold_swing_slope`, `cost_Musd`; index = fuel-type index | fuel-type tables; `tp["cost_Musd"]` is M$ per fresh bundle | CP (`cost_Musd`), internal |
| `n_cand` | int | candidates in the inventory | RG, TB, TR |
| `cand_type` | int (n_cand,) | fuel-type index of each candidate | RG, TB, TR |
| `cand_E0` | float (n_cand,) | BOC exposure, GWd/t | RG, TB, TR |
| `cand_batch` | str (n_cand,) | "fresh", "once" or "twice" in shipped files | RG, TB |
| `cand_fresh` | bool (n_cand,) | batch == "fresh" | TR |
| `cand_cost` | float (n_cand,) | M$, zero for burned fuel | internal |
| `dE` | float | depletion step, GWd/t core average | RG, TR |
| `n_steps` | int | depletion steps S: *(v7.23, decision #26)* the problem's window, `LIBRARY_N_STEPS` (11) when the chosen fresh types hold a library type, otherwise the file's `cycle.n_steps` (7 in the shipped files); the file's value stays in `data["cycle"]["n_steps"]` (FUELLIB 3.4.1) | RG |
| `k_target` | float | cycle-end eigenvalue | internal |
| `p_assy` | float | core-average assembly power, MWt | RG |
| `efpd_per_gwdt` | float | EFPD per GWd/t of core-average exposure | internal |
| `target_E` | float | target cycle exposure, GWd/t | RG, TB, TR |
| `lin_slope` | float | k per GWd/t used to extrapolate cycle length | internal |
| `lim` | dict, **the same object as** `data["limits"]` | `bundle_power_limit_MWt`, `SDM_min`, `rod_worth_dk_inf` | RG |
| `ctl` | dict, a copy of `data["control"]`; tests change it after construction to switch modes | control settings | TB |
| `reference_pattern` | int (n_pos,) or None | candidate id per position | RG, TB, TR |

New attributes (additive): `data_path` (str, the absolute path the model was built from, as given or defaulted), `data_sha256` (str), `version` (str, section 5), `data_is_released` (bool, defined in 5.2); from 2.1.0 `fresh_types` (list of str, sorted: the types that may be loaded fresh; `["A", "B"]` on the default problem). **Under a selection (v7.20)** `tp` follows `types`; `n_cand` and `cand_*` describe the problem inventory of 16 (the file's `data["inventory"]` stays as loaded); `reference_pattern` is `None`. Private additions for the solver seam (section 2.4) start with `_` and are not part of the interface.

The CPGA also uses `n_pos`, `nodes`, `types`, `reference_pattern`, `cand_type`, `cand_E0` and `cand_batch` directly, and `cell`, `n_cells`, `n_cand`, `dE`, `n_steps`, `target_E`, `p_assy` and `lim` through RG (section 3.10). All are already frozen in the table above.

### 3.3 Class `ToyBWR`: methods
| Method | Arguments | Returns | Used by |
|---|---|---|---|
| `decode(keys)` | (P, n_cand) float | (P, n_pos) int candidate ids | TB, TR, MAN |
| `encode(pattern)` | (n_pos,) int | (n_cand,) float keys | TB, MAN |
| `reference_keys()` | — | (n_cand,) keys; `ValueError` if no reference pattern | TB, MAN |
| `fuel_loadings(types=None)` *(v7.24)* | None (every fuel type of the data file) or a list or tuple of names | `{name: {"u235_kg_per_m": float, "gd2o3_kg_per_m": float}}`, sorted, new dicts; E-E13, E-E14 (4.3) | MAN; any optimizer (LOADINGS 3.5) |
| `kinf_hot(t, E)` | same-shape int and float arrays of any shape, including 1D (n_pos,) | hot k-inf, same shape | TB, CP (1D) |
| `kinf_cold(t, E)` | as above | cold unrodded k-inf | internal |
| `rod_fraction(x, rank)` | x (P,), rank (P, n_groups) | (P, n_pos) insertion fractions | TB |
| `haling_shape(t, E0, n_iter=60, damp=0.1)` | (P, n_pos) arrays | (P, n_pos), mean 1 | TB |
| `critical_search(kin, phi_aro, keff_aro, x0, phi0=None, p_target=None)` | (P, n_pos), (P, n_pos), (P,), (P,) | `(x, keff, phi, f_node)`: (P,), (P,), (P, n_pos), (P, n_pos) | TB |
| `state_solve(kin, phi0=None, x0=None, phi_r0=None, p_target=None)` | as above | 6-tuple `(keff_aro, phi_aro, x, keff_rod, phi_rod, rpf)` | MAN |
| `evaluate_patterns(pat)` | (P, n_pos) int candidate ids (1D accepted today via `atleast_2d`) | result dict, section 3.4 | TB, TR, MAN |
| `evaluate_loading(t, E0, fresh=None, cost=None, n_fresh=None)` | t (P, n_pos) int; E0 (P, n_pos) GWd/t; fresh (P, n_pos) bool; cost (P,) M$; n_fresh (P,) | result dict, section 3.4 | RG, TR, CP |
| `_cycle_length(keff)`, `_exposure_at_target(E_states)`, `_validate()` | private | — | MAN names `_cycle_length` |

`evaluate_patterns` and `evaluate_loading` must keep giving bit-identical results for the same loading in the same batch (TR asserts `np.array_equal` on `keff`, `keff_rod`, `L_efpd`, `pbpr`, `sdm`, `cost`, `n_fresh`, `rpf_states`).

The low-level methods `kinf_hot`, `kinf_cold`, `rod_fraction`, `haling_shape`, `critical_search` and `state_solve` stay unchecked (section 4.5).

### 3.4 Result dictionary of `evaluate_patterns` / `evaluate_loading`
*(v7.23)* S below is the problem's `n_steps` (3.2): 7 on the default problem and on a choice without a library type, 11 on a choice with one. *(v7.24, replaces the v7.23 cap)* `L_efpd` has no upper limit: a cycle still critical at the last state is extrapolated by Eq. 10 (8.6; SPEC-COMP-MC02-EXTRAP 3.2). Every value below the old cap (S + 2) · dE · EFPD per GWd/t (880.43 EFPD at S = 7, 1271.74 EFPD at S = 11) is the 2.1.0 value bit for bit; a value that reached it is at least the old cap.

| Key | Type, shape | Units / meaning | Used by |
|---|---|---|---|
| `keff` | float (P, S+1) | hot all-rods-out k-eff per state | TR, MAN |
| `keff_rod` | float (P, S+1) | hot rodded k-eff per state | RG, TR, MAN |
| `rod_x` | float (P, S+1) | rod-search parameter x | TB, MAN |
| `L_efpd` | float (P,) | cycle length, EFPD | RG, TB, TR, MAN |
| `shortfall` | float (P,) | max(0, target − L_efpd), EFPD | MAN, `_f_cost`, `_f_margin` |
| `L_extrapolated` *(v7.24)* | bool (P,) | True when the cycle length was extrapolated past the last state (`keff[:, -1] >= k_target`) | MAN, any optimizer |
| `L_extrap_efpd` *(v7.24)* | float (P,) | how far past the last state the cycle length reaches, EFPD: `(L − S·dE)·EFPD per GWd/t` where flagged, else 0.0 | MAN, any optimizer |
| `pbpr` | float (P,) | peak bundle power ratio over states 0 … n_lim−1 | RG, TR, MAN |
| `rpf_max` | float (P,) | peak rodded relative power over the same states | MAN, CLI |
| `sdm` | float (P,) | cold SDM, Δk | RG, TR, MAN |
| `R` | float (P,) | reactivity rise over the cycle, Δk | MAN |
| `k_stuck` | float (P,) | cold stuck-rod k-eff | MAN |
| `cost` | float (P,) | fresh-fuel cost, M$ | RG, TR, MAN |
| `n_fresh` | int (P,) | fresh bundles loaded | TR, MAN |
| `violations` | float (P, 2) | normalised violations: [bundle power, SDM] | MAN |
| `cv` | float (P,) | sum of violations | TB, MAN |
| `p_haling` | float (P, n_pos), or None when `rank_by` ≠ "haling" | Haling target shape, mean 1 | MAN |
| `rpf_boc` | float (P, n_pos) | BOC all-rods-out relative power, mean 1 | TB, MAN |
| `rpf_states` | float (P, S+1, n_pos) | rodded relative power per state, mean 1 | RG, TB, TR, MAN |
| `n_lim` | Python int | states that count toward PBPR and R | RG, TR |
| `E_states` | float (P, S+1, n_pos) | exposure per state, GWd/t | TR |
| `E_target` | float (P, n_pos) | exposure at the target exposure, GWd/t | RG, TR |

New keys (additive): *(v7.24)* `L_extrapolated` and `L_extrap_efpd` (decision #33; EXTRAP 3.5; computed in `_cycle`; `shortfall` and every other key unchanged, EXTRAP 3.6); `model_version`, str (section 5.4); `n_solve_unconverged` (int (P,)) and `search_converged` (bool (P, S+1)) (F-0023 option B, decided at #13). The quick start of the user guide tells users to check the two diagnostic keys (B-11.8).

The CPGA reads `E_target`, `L_efpd`, `pbpr`, `sdm`, `cost`, `keff_rod`, `n_lim` and `rpf_states` (EXT-CPGA-001), all frozen above.

### 3.5 Data files and keys
Files: `bwr_toy_data.json` (240), `bwr_toy_data_560.json`, `bwr_toy_data_764.json`. Before M4.10 they live in `ssga/data/` only. From M4.10 the canonical files live in `toybwr/data/`, and `ssga/data/` holds byte-identical guarded copies, so every frozen path `ssga/data/...` keeps working (section 9.2). All keys below are read by `ToyBWR.__init__`; units are in the key names.

| Key | Type | Units / meaning | Shipped value (all three files unless stated) |
|---|---|---|---|
| `about` | str | description (not read by code; excluded from the data hash) | from 2.1.0 the text of SPEC-COMP-MC01-FUELLIB 3.1 (no longer "every fuel type carries gadolinium") |
| `geometry.quarter_row_lengths` | list of int, non-increasing | fuel nodes per quarter-core row | 240: [9,9,8,8,7,7,6,4,2]; 560: [13,13,13,13,13,12,12,11,10,10,8,7,5]; 764: [16,16,15,15,15,15,14,14,13,12,11,10,9,8,6,2] |
| `geometry.quarter_grid`, `geometry.core_radius_nodes` | int, float | legacy circular outline, used only when `quarter_row_lengths` is absent | absent |
| `geometry.node_width_cm` | float | node (assembly) width, cm | 15.24 |
| `geometry.control_cell` | int | control-cell size in nodes | 2 |
| `diffusion.hot.D_cm`, `.sigma_a_per_cm`, `.albedo` | float | cm, 1/cm, — | 1.3, 0.013, 0.85 |
| `diffusion.cold.D_cm`, `.sigma_a_per_cm`, `.albedo` | float | cm, 1/cm, — | 1.1, 0.0156, 0.85 |
| `fuel_types.<T>.label` | str | description; optional for user data files (E-L08), but **must stay present for every type in all three shipped files**, because the CPGA reads it | A "4.2 wt% U-235, 8 Gd rods"; B "3.6 wt% U-235, 5 Gd rods" |
| `fuel_types.<T>.k0`, `.k_peak` | float | hot k-inf at E = 0 and at E_bo | A 1.04, 1.21; B 1.07, 1.17 |
| `fuel_types.<T>.E_bo` | float | burnable-absorber burnout exposure, GWd/t | A 12.0; B 9.0 |
| `fuel_types.<T>.b` | float | k-inf fall after burnout, per GWd/t | A 0.009; B 0.0095 |
| `fuel_types.<T>.cold_swing0`, `.cold_swing_slope` | float | cold minus hot k-inf at E = 0; its fall per GWd/t | 0.03, 0.0003 |
| `fuel_types.<T>.cost_Musd` | float | M$ per fresh bundle | A 1.3; B 1.1 |
| `fuel_types.<T>.library` (v7.20) | bool, optional (absent = false) | library member (decision #25); excluded from the default `types` | A, B false; the 40 library types true |
| `fuel_types.<T>.enrichment_wt_pct` (v7.20) | float | U-235 enrichment, wt% | A 4.2; B 3.6; library 4.2 to 4.9 |
| `fuel_types.<T>.gd2o3_wt_pct` (v7.20) | float or null | wt% Gd2O3 in each Gd rod; 0 without Gd; null = not stated | A, B null up to 2.1.0; *(v7.24, decision #32)* A 5.0, B 3.75; library 0, 2, 4, 6, 8 |
| `fuel_types.<T>.n_gd_rods` (v7.20) | int | Gd rods per assembly | A 8; B 5; library 0 or 12 |
| `fuel_types` names (v7.20) | — | A, B and the 40 library types `E<ee>G<g>` (`E42G0` … `E49G8`); the descriptor keys are optional in user files, present for every type in the shipped files; values of the 40 from CALC-017 | SPEC-COMP-MC01-FUELLIB 3.2, 3.9 |
| `fuel_types.<T>.u235_kg_per_m` (v7.24) | float ≥ 0 | U-235 per metre of active height of one assembly, kg/m, 6 decimals; required for every type exactly when `loading_basis` is present (E-L19), equal to the LOADINGS 3.2 value within 1e-6 (E-L20) | A 1.984252; B 1.700787; CALC-020 |
| `fuel_types.<T>.gd2o3_kg_per_m` (v7.24) | float ≥ 0 | Gd2O3 per metre of active height, kg/m, 6 decimals; 0 without Gd rods; as above | A 0.245299; B 0.11349; CALC-020 |
| `loading_basis.active_height_m`, `.n_fuel_rods` (v7.24) | float > 0, int > 0 | the loading basis (LOADINGS 3.2); the uranium mass is `cycle.assembly_mass_tHM`; optional for user files (absent: no loadings) | 3.81, 92 |
| `cycle.assembly_power_MWt` | float | core-average bundle power, MWt | 4.6 |
| `cycle.assembly_mass_tHM` | float | tHM per bundle; *(v7.24)* also the uranium mass of the loading basis | 0.18 |
| `cycle.dE_step_GWd_t` | float | depletion step, GWd/t | 2.5 |
| `cycle.n_steps` | int | depletion steps | 7 |
| `cycle.k_target` | float | cycle-end ARO k-eff | 1.0 |
| `cycle.target_EFPD` | float | target cycle length, EFPD | 620.0 |
| `cycle.linear_slope_dk_per_GWd_t` | float | slope for back-extrapolating cycle length | 0.008 |
| `limits.bundle_power_limit_MWt` | float | bundle power limit, MWt | 9.0 |
| `limits.SDM_min` | float | SDM limit, Δk | 0.01 |
| `limits.rod_worth_dk_inf` | float | cold blade worth, Δk-inf per fully rodded node | 0.16 |
| `control.enabled` | bool | rods on/off | true |
| `control.mode` | "ceiling" or "sequence" | rod rule | "ceiling" |
| `control.ceiling_width` | float | band width w | 0.4 |
| `control.k_crit` | float | critical-search target | 1.0 |
| `control.rod_worth_hot_dk_inf` | float | hot blade worth, Δk-inf per fully rodded node | 0.16 up to version 1.x; 0.22 (decision #3; reproduced in CALC-005, F-0040 closed) from the hot-worth step `2.0.0-dev.1`, and so in the final 2.0.0 (section 5.6) |
| `control.search_tol_dk` | float | search tolerance on k | 0.0005 |
| `control.max_iter` | int | search iterations | 16 |
| `control.x_guess` | float | first guess of x | 4.0 |
| `control.pc` | bool | predictor-corrector depletion | true |
| `control.rank_by` | "haling", "kinf" or "power" (default "haling") | rod-group ranking | "haling" |
| `inventory[i].id` | int | equals i in all shipped files | — |
| `inventory[i].type` | str, a key of `fuel_types` | fuel type | — |
| `inventory[i].batch` | str | "fresh", "once", "twice" (RG depends on these three values) | — |
| `inventory[i].exposure` | float | BOC exposure, GWd/t, 0 to 70 | 240: 0 to 36.72 |
| `reference_pattern` | list of n_pos int (optional) | candidate id per position, `nodes` order | — |

### 3.6 Command-line interfaces
`python -m ssga.bwr_toy` (function `ssga.bwr_toy.main`) and, from M4.10, `python -m toybwr` (function `toybwr.main`, the same command line with the model's own default data file; section 9.7). The table gives the frozen options of `python -m ssga.bwr_toy`; `python -m toybwr` has the same options, with `--data` defaulting to `toybwr.DATA_PATH`:
| Option | Type, default | Meaning |
|---|---|---|
| `--data PATH` | str, `DATA_PATH` | data file |
| `--keys FILE.csv` | str | one key vector per row, n_cand comma-separated values in [0, 1] |
| `--random N` | int | N random key vectors; when absent, or 0, 5 vectors (existing behaviour, kept) |
| `--seed S` | int, 0 | seed for `--random` |
| `--reference` (new) | flag | evaluate the data file's reference pattern (B-3.1); combined with `--keys`/`--random` is an error |
| `--version` (new) | flag | print `ToyBWR.version` for `--data` and exit 0 (B-3.4) |
| `--fresh-types SPEC` (v7.20) | str: `all` or comma-separated names | build the model with that fresh-type selection (16); not with `--reference`; empty names refused; SPEC-COMP-MC01-FUELLIB 3.5 |

Standard output, kept byte-identical: the header `pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv` and one line per pattern in the format `{i:7d} {L_efpd:7.1f} {shortfall:9.1f} {n_fresh:8d} {cost:8.2f} {pbpr:7.3f} {rpf_max:7.3f} {sdm:7.4f} {cv:6.3f}`. Errors: `error: <ExceptionType>: <message>` on standard error, exit code 2. New: one line `model: <version>` on standard error before the table.

`benchmarks/run_reference_ga.py` options (frozen, not changed by this work): `--seed`, `--seeds`, `--pop`, `--gen`, `--cycles`, `--pc`, `--pm`, `--data`, `--out`, `--workers`, `--verbose`, `--relax`. It needs `bwr_toy.ToyBWR(path)`, `m.mask`, `m.nodes`, `m.types`, and catches `OSError, ValueError, KeyError, TypeError, IndexError`.

`benchmarks/run_bwr_benchmark.py` (frozen): sub-commands `run` and `analyze`, other arguments passed through; needs `bwr_toy.register()` at import.

### 3.7 Names the reference GA depends on (summary)
`ToyBWR()`; `n_pos`, `n_cand`, `n_cells`, `nodes`, `cell`, `types`, `cand_type`, `cand_E0`, `cand_batch` (values "fresh", "once", "twice"), `reference_pattern`, `target_E`, `n_steps`, `dE`, `p_assy`, `lim["bundle_power_limit_MWt"]`, `lim["SDM_min"]`; `evaluate_loading(T, E0, fresh=FR)` with T int (P, n_pos), E0 float (P, n_pos), FR bool (P, n_pos); result keys `n_lim`, `keff_rod`, `rpf_states`, `sdm`, `L_efpd`, `cost`, `E_target`, `pbpr`. RG passes exposures carried from earlier cycles, which can exceed 70 GWd/t on the larger cores; section 4.3 keeps those valid.

### 3.8 Behaviour quirks I freeze rather than fix
- `--random 0` gives 5 patterns.
- `ctl` can be changed after construction with no re-check (tests do this). `lim` is the same object as `data["limits"]`.
- `evaluate_loading` without `fresh`, `cost` or `n_fresh` gives zero cost and zero fresh count (B-1.6).
- `power_iteration` and the critical search stop silently at their iteration caps (see F-0023).
- The model is built at import time of `ssga.bwr_toy` (for `BWR_PROBLEMS`). This stays so after the split, from the adapter's `DATA_PATH`. Importing `toybwr` builds no model and reads no data file (9.3).

### 3.9 Open items: all closed (F-0025)
| Item | Question in v1 | Answer | Where |
|---|---|---|---|
| OI-1 | What the CPGA uses and passes | EXT-CPGA-001 lists every name, key, data file and input shape. All names are frozen; no CPGA input is rejected by section 4. | 3.10, 4.7 |
| OI-2 | The `Problem` class | Read `ssga/problems.py`: a dataclass with eleven fields, a property `n`, and methods `evaluate` and `acceptable`. All frozen with the BWR values. | 3.11 |
| OI-3 | What `run_benchmark.py` and `analyze.py` read | Read both: the registry `ssga.PROBLEMS`, the problem names "BWR-cost" and "BWR-margin", the `Problem` object passed to `ssga.run`, and `c_star` and `tol` in the analysis. All frozen. | 3.11 |
| OI-4 | Does any caller catch `KeyError` alone? | No. `main` catches `(OSError, ValueError, KeyError, TypeError)`; RRG catches `(OSError, ValueError, KeyError, TypeError, IndexError)`; `problems.py`, RB, AN, RBB and the three test files catch nothing from the model; the CPGA uses only the shipped 240 data file, which passes every load-time rule, so it never meets a load error. Turning a missing-key `KeyError` into `ToyBWRInputError` (a `ValueError`) breaks no caller. | 4.1, 4.2 |

I did not read `ssga/algorithms.py`, which receives the `Problem` object in `ssga.run`. That leaves nothing open: every field, the property and both methods of the BWR `Problem` objects are frozen with their values (3.11), so whatever `algorithms.py` reads keeps working.

### 3.10 Everything the CPGA uses (EXT-CPGA-001)
Source: the CPGA thread's report of `ssga/cpga.py`, `ssga/pairlog.py` and the parts of `ssga/reference_ga.py` it imports (`Layout`, `fitness_terms` and constants), on branch claude/project-thread-iijlec (PR 10).

**Decision #19 (v7.18).** From `2.0.0-dev.2`, `cell` and `n_cells` give the decision #18 cells. Their names, types and calls are unchanged; their values change, and with them the reference GA's crossover regions (`Layout.cells`, `crossover`). No GA code changes. The CPGA notice says so (SPEC-COMP-M4.13-CELLS 6).

| Name | Kind | How the CPGA uses it | Frozen in |
|---|---|---|---|
| `ToyBWR` (built from `ssga/data/bwr_toy_data.json` only; RG calls `ToyBWR()`, which from M4.10 reads the byte-identical copy in `toybwr/data/`, 9.2) | class | via RG | 3.1 |
| `n_pos`, `nodes`, `mask`, `types` | attributes | directly and via RG | 3.2 |
| `data["fuel_types"][T]["label"]`, T a name in `types` | data dict entry | directly | 3.2, 3.5 (label stays in shipped files) |
| `tp["cost_Musd"]` | fuel table entry, (n_types,) M$ | directly | 3.2 |
| `reference_pattern`, `cand_type`, `cand_E0`, `cand_batch` (values "fresh", "once", "twice") | attributes | directly and via RG | 3.2, 3.5 |
| `cell`, `n_cells`, `n_cand`, `dE`, `n_steps`, `target_E`, `p_assy`, `lim["SDM_min"]`, `lim["bundle_power_limit_MWt"]` | attributes | via RG | 3.2 |
| `evaluate_loading(T, E0, fresh=FR)` | method | directly; T int (P, 60), E0 float (P, 60), FR bool (P, 60); P up to 75; one loading as (1, 60), never 1D | 3.3 |
| `kinf_hot(types, E)` | method | directly, once, with 1D (60,) arrays | 3.3 (unchecked, section 4.5) |
| `E_target`, `L_efpd`, `pbpr`, `sdm`, `cost`, `keff_rod`, `n_lim`, `rpf_states` | result keys | directly and via RG | 3.4 |
| `reference_ga.Layout`, `reference_ga.fitness_terms` and RG constants | names in RG, not in the model | via import | not changed: RG is a GA, outside this work (B-0.4) |

### 3.11 The problem class and the benchmark harness (OI-2, OI-3)
`ssga.problems.Problem` (PR) is a dataclass. Every field and member below is frozen for the two BWR problems, with the values that `make_problems` sets today:

| Member | BWR-cost | BWR-margin | Read by |
|---|---|---|---|
| `name` | "BWR-cost" | "BWR-margin" | registry key; RB `--problems`; AN groups raw rows by it |
| `description` | text in `make_problems` | text in `make_problems` | display |
| `lower`, `upper` | zeros(78), ones(78) | same | `ssga.run` |
| `func` | `_f_cost` | `_f_margin` | `evaluate` |
| `c_star` | 0.0 | 0.0 | AN, `acceptable` |
| `tol` | 5.0 | 5.0 | AN, `acceptable` |
| `s_best_acceptable` | NaN | NaN | `ssga.run` |
| `hv_ref` | (150.0, 50.0) | (150.0, 1.0) | `ssga.run` |
| `hv_ideal` | (0.0, 0.0) | (0.0, 0.7) | `ssga.run` |
| `weight` | 0.5 | 10.0 | weighted-sum baseline |
| `n` (property) | 78 | 78 | `ssga.run` |
| `evaluate(X)` | `func(np.atleast_2d(X))` → (c, s, cv), each (P,) | same | `ssga.run`, tests |
| `acceptable(c, cv)` | `(cv <= 0) & (c <= c_star + tol)` | same | `ssga.run` |

Because `Problem.evaluate` applies `np.atleast_2d`, `decode` always receives 2D keys from the harness.

Harness use:
- `benchmarks/run_benchmark.py` (RB) imports `ALGORITHMS`, `PROBLEMS` and `run` from `ssga`, takes problem names from `--problems` (default: every key of `PROBLEMS`), and calls `run(PROBLEMS[name], alg, seed=, pop=, gens=, **kw)` in a `multiprocessing.Pool`. It sees the BWR problems only because RBB calls `bwr_toy.register()` at import time ("so worker processes see the toy problems too"). Each worker evaluates through the module-level shared model (`model()`, built from `DATA_PATH`), with batches of the GA's population size (default 100). Raw rows store the problem name.
- `benchmarks/analyze.py` (AN) imports `PROBLEMS`, reads raw rows by problem name, and uses `PROBLEMS[name].c_star` and `.tol` (figure 1). Through RBB `analyze`, the BWR problems are registered first.
- So frozen: the names "BWR-cost" and "BWR-margin"; `register()` working at import of RBB; `BWR_PROBLEMS` built at import of `ssga.bwr_toy` (section 3.8); `model()` building from `DATA_PATH`; every `Problem` member above. All of these stay in the adapter after the split (9.3).
- Added in v4 (from M4.4): each of the two BWR `Problem` instances carries an instance attribute `model_version` (str, the identifier of `model()`), set in `make_problems`. It is not a dataclass field, so `ssga/problems.py`, the field list, `==`, `repr` and `dataclasses.asdict` are unchanged; it pickles with the instance. The T1 to T4 problems have no such attribute. Section 5.7.
- What crosses a process boundary (checked for the split, 9.6): RB sends each worker a tuple of a problem name, an algorithm name, a seed and settings, and the worker looks the problem up in its own `ssga.PROBLEMS`, which RBB's import-time `register()` fills (under the fork start method by inheritance, under spawn or forkserver by re-importing RBB as the worker's main module). No `Problem` object is pickled in the code I read. RRG sends `(seed, argparse.Namespace)` and builds its own `ToyBWR(a.data)` in the worker; it returns dicts of numbers and a text. No `ToyBWR` crosses a process boundary.

### 3.12 `tests/test_ssga.py`
It does not import `ssga.bwr_toy`. It uses `ssga.PROBLEMS["T2"]`, `["T3"]`, `["T4"]`, `["T1"]`, `ssga.ALGORITHMS`, `ssga.run`, `ssga.algorithms._fronts`, `ssga.metrics.hypervolume_2d`, `ssga.operators` functions, and `analyze.a12` and `analyze.holm` from `benchmarks/`. Nothing in this work touches those. The only shared object is the registry `ssga.PROBLEMS`, to which `register()` only adds keys. It must keep passing (B-2.3).

## 4. Error rules (AC-6)

### 4.1 Exception and message
- Class `ToyBWRInputError(ValueError)` in `toybwr/checks.py` (v2 planned `ssga/bwr_toy_checks.py`; it moves to the model side), exported by `toybwr` and re-exported by `ssga.bwr_toy` as the same class (9.4). Its `__module__` is `toybwr.checks`; the CLI error line uses only the class name (9.7).
- Message pattern: `<context>: <what> must be <rule>; got <value or shape>` and, where useful, a hint. `<context>` is the data file's base name and key path (for example `bwr_toy_data_560.json: diffusion.hot.albedo`) or the function and argument (for example `ToyBWR.decode(keys) [bwr_toy_data.json]`).
- Existing messages from `_validate` and the CLI keep their wording; their exception type becomes `ToyBWRInputError`.
- Missing or unreadable files keep Python's `OSError` (its message names the path).
- After the split (v3): every check lives in `toybwr`, and the messages are the same through either name. A data-file context names the base name only, which is the same for the copy in `toybwr/data/` and the one in `ssga/data/`; the two are byte-identical (9.2), so a message about one applies to the other. The check E-E11 (`BWR_PROBLEMS[...].evaluate(X)`) reaches `decode` through the GA glue in the adapter, so its message is unchanged.

### 4.2 Load-time checks (`ToyBWR.__init__`)
All run once per model build. Order: E-L01 to E-L15.

| Rule | Check | Message example |
|---|---|---|
| E-L01 | file opens | OSError from Python |
| E-L02 | valid JSON | `bwr_toy_data.json: not valid JSON at line 12 column 5 (Expecting ',' delimiter)` |
| E-L03 | top level is an object with sections `geometry`, `diffusion`, `fuel_types`, `cycle`, `limits`, `control`, `inventory` (others allowed and ignored) | `bwr_toy_data.json: missing section 'cycle'` |
| E-L04 | every key of section 3.5 present (except the legacy and optional ones) | `bwr_toy_data.json: missing key 'cycle.k_target'` |
| E-L05 | numbers are int or float (not bool), finite; integers where the table says int | `...: cycle.n_steps must be an integer >= 1; got 0` |
| E-L06 | geometry: `quarter_row_lengths` non-empty, each ≥ 1, non-increasing (existing); or `quarter_grid` ≥ 1 and `core_radius_nodes` > 0; resulting outline symmetric about the diagonal (`mask == mask.T`); `node_width_cm` > 0; `control_cell` integer ≥ 1 | `...: geometry.quarter_row_lengths must give an outline symmetric about the diagonal (octant symmetry)` (today this fails later with a bare KeyError) |
| E-L07 | `diffusion.hot\|cold`: `D_cm` > 0, `sigma_a_per_cm` > 0, 0 ≤ `albedo` ≤ 1 | `...: diffusion.hot.albedo must be in [0, 1]; got 1.2` |
| E-L08 | `fuel_types` non-empty; per type `k0` > 0, `k_peak` > 0, `E_bo` ≥ 0 (existing), `b` ≥ 0, `cold_swing0` and `cold_swing_slope` finite, `cost_Musd` ≥ 0; `label` a string if present (optional for user files; a test asserts every shipped file has a `label` for every type, because the CPGA reads it) | `...: fuel_types.B.b must be a finite number >= 0; got -0.01` |
| E-L09 | `cycle`: `assembly_power_MWt` > 0, `assembly_mass_tHM` > 0, `dE_step_GWd_t` > 0, `n_steps` integer ≥ 1, `k_target` > 0, `target_EFPD` > 0, `linear_slope_dk_per_GWd_t` > 0 | `...: cycle.dE_step_GWd_t must be > 0; got 0` |
| E-L10 | `limits`: every value finite (existing); `bundle_power_limit_MWt` > 0, `SDM_min` > 0 (both are divisors), `rod_worth_dk_inf` ≥ 0 | `...: limits.SDM_min must be > 0; got 0` |
| E-L11 | `control`: existing checks kept; plus `ceiling_width` > 0 when `mode` is "ceiling" (divisor) | `...: control.ceiling_width must be > 0 in ceiling mode; got 0` |
| E-L12 | `inventory`: non-empty list of objects; `type` a key of `fuel_types`; `batch` a non-empty string; `exposure` in [0, 70] GWd/t (existing); `id` equal to the entry's index | `...: inventory[17].type 'C' is not a defined fuel type (the inventory may use: A, B)` (v7.21; before 2.1.0 it read `(defined: A, B)`) |
| E-L13 | n_cand ≥ n_pos (existing) | existing |
| E-L14 | `reference_pattern` (existing rule) | existing |
| E-L15 | k-inf positive over a cycle (existing rule). *(v7.23)* Checked at the problem's `n_steps` (3.2), which `__init__` sets before `_validate`; margin 0.12 at 11 on `"all"` (CALC-019) | existing |
| E-L16 (v7.20) | for a type with any descriptor key or `library`: all three descriptors present; `library` bool; `enrichment_wt_pct` in (0, 20]; `n_gd_rods` integer ≥ 0; `gd2o3_wt_pct` null (only with Gd rods) or in [0, 20]; `n_gd_rods` = 0 exactly when `gd2o3_wt_pct` = 0; `E_bo` > 0 exactly when `n_gd_rods` > 0; *(v7.21)* `k_peak` > `k0` when `n_gd_rods` > 0; `cost_Musd` > 0. Each direction has its own message (FUELLIB 3.8, cases (f1), (f2), (g1) to (g3)) | `...: fuel_types.E45G0 has no Gd rods but E_bo 6.0; a type without Gd has E_bo 0` |
| E-L17 (v7.20) | for the same types: `E_bo` = 0 implies `k_peak` = `k0` exactly | `...: fuel_types.E45G0 has E_bo 0, so k_peak must equal k0 (a single-mode curve); got k0 1.32, k_peak 1.3` |
| E-L18 (v7.20) | the `fresh_types` argument: None, `"all"`, or a non-empty list or tuple of distinct names defined in `fuel_types`; the inventory has at least one fresh entry when a selection is given. *(v7.23, F-0564)* Three hint messages: a str equal to "all" apart from letter case; a one-name list whose name is not defined and equals "all" apart from case; `["all"]` (FUELLIB 3.3) | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types names 'E45G4' twice` |
| E-L19 (v7.24) | the loadings' presence and shape (LOADINGS 3.4): `loading_basis` an object with `active_height_m` > 0 and integer `n_fuel_rods` > 0; with the block, every type has both loading keys, the descriptors, a stated `gd2o3_wt_pct` and `n_gd_rods` ≤ `n_fuel_rods`; without it, no type has a loading key; each loading a number ≥ 0. One message per case | `bwr_toy_data.json: fuel_types.A has u235_kg_per_m but the file has no loading_basis; add the block or remove the loadings` |
| E-L20 (v7.24) | each loading equals the LOADINGS 3.2 value from the descriptors and the basis within 1e-6 kg/m | `bwr_toy_data.json: fuel_types.A.gd2o3_kg_per_m is 0.24531, but enrichment_wt_pct 4.2, gd2o3_wt_pct 5.0, n_gd_rods 8 and loading_basis give 0.245299 (tolerance 1e-06 kg/m)` (v7.25, F-0790: 0.24531, not 0.2453, which would pass) |

*E-L12 (v7.20):* an inventory entry's `type` must also not be a library type (`...: inventory[17].type 'E45G4' is a library type; the data file's inventory uses non-library types only`). E-L16 and E-L17 run in `check_data` after E-L08; *(v7.24)* E-L19 and E-L20 run last in `check_data`, after E-L12; E-L18 after `check_data`, before any table. A file without `loading_basis` and loading keys (every file 2.1.0 accepted) passes E-L19 and E-L20 untouched (decision #29). A 2.0.0 user file has no descriptor keys, so none of them refuses it. Full message table: SPEC-COMP-MC01-FUELLIB 3.3 and 3.8. *(v7.21)* Values from the data file print as the parsed value (`null`, `true`, `false`, otherwise `repr`, so `1.30` prints `1.3`); every list of fuel-type names in a message is written in full, sorted, with no elision (FUELLIB 3.8.1).

Shipped files pass every rule (I checked the values listed in section 3.5 against the rules; the Test Engineer confirms with a test).

### 4.3 Evaluation-time checks (public entry points)
| Rule | Where | Check | Exception message example |
|---|---|---|---|
| E-E01 | `decode(keys)` | numeric; 2D (P ≥ 1) or, per F-0022, 1D of length n_cand treated as P = 1; `shape[1] == n_cand`; all finite | `ToyBWR.decode(keys) [bwr_toy_data.json]: keys must have shape (P, 78); got (5, 247)` |
| E-E02 | `decode` | values outside [0, 1] are **allowed** (B-9.11) | — |
| E-E03 | `encode(pattern)` | shape (n_pos,); integer; 0 ≤ id < n_cand; distinct | `ToyBWR.encode(pattern) [bwr_toy_data.json]: candidate 12 appears twice` |
| E-E04 | `evaluate_patterns(pat)` | integer dtype; 2D (or 1D per F-0022); `shape[1] == n_pos`; 0 ≤ id < n_cand; no id twice in a row | `ToyBWR.evaluate_patterns(pat) [bwr_toy_data.json]: loading 3 loads candidate 41 at positions 7 and 22` |
| E-E05 | `evaluate_loading(t, …)` | t integer dtype (or float with whole values); 2D of shape (P, n_pos) (P ≥ 1) or, per F-0022, 1D of shape (n_pos,) treated as P = 1, with E0 of the same dimension (both 1D or both 2D); 0 ≤ t < n_types (negative values rejected) | `ToyBWR.evaluate_loading(t) [bwr_toy_data.json]: fuel-type index must be 0..1 (A, B); got -1 at loading 0, position 5` |
| E-E06 | `evaluate_loading(E0)` | same shape as t; finite; ≥ 0; hot and cold k-inf at E0 > 0 for that position's type (`kinf_hot(t, E0) > 0` and `kinf_cold(t, E0) > 0`) | `ToyBWR.evaluate_loading(E0) [bwr_toy_data.json]: exposure 15000 GWd/t at loading 2, position 0 gives non-positive k-inf for type A; exposures are in GWd/t (was MWd/t passed?)`. The hint is added when the value exceeds 1000. |
| E-E07 | `evaluate_loading(fresh, cost, n_fresh)` | fresh bool-like, same shape as t (so (n_pos,) when t is 1D); cost and n_fresh shape (P,), or, when t is 1D, a scalar or shape (1,); finite | `ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: fresh must have shape (4, 60); got (60,)` |
| E-E08 | `solve_core(kinf_map, params, tol)` | 2D or 3D; at least one finite node; no ±inf; fuel k-inf > 0; for 3D all maps share the same NaN layout; params as E-E10; tol > 0 | `solve_core(kinf_map): map 2 has NaN at fuel position (3, 4) of map 0` |
| E-E09 | `power_iteration(...)` | Ainv square 2D; kinf (P, n) or (n,) with n matching; kinf finite, > 0; phi0 shape (P, n) with positive row sums; tol > 0; max_iter integer ≥ 1; beta None or 0 ≤ beta < 1 | `power_iteration(kinf): last dimension must be 60 to match Ainv; got 140` |
| E-E10 | `build_operator(mask, params)` | mask 2D bool with at least one True; params has `D` > 0, `sigma_a` > 0, `h` > 0, 0 ≤ `albedo` ≤ 1; `symmetry` in {"quarter", "none"} | `build_operator(params): symmetry must be 'quarter' or 'none'; got 'half'` |
| E-E11 | `BWR_PROBLEMS[...].evaluate(X)` | via `decode` (E-E01) | as E-E01 |
| E-E12 (v7.20) | `evaluate_loading(fresh)` on a model built with a selection | every position marked fresh holds a type in `fresh_types`; not run on the default problem, nor without `fresh` | `ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: loading 0, position 5 is marked fresh with type A, which is not a fresh type of this problem (fresh types: E45G4, E46G4)` |
| E-E13 (v7.24) | `fuel_loadings(types)` | None, or a list or tuple of str naming fuel types of the data file (LOADINGS 3.5); a str, another type, a non-str element and an unknown name each have a message; the list of defined names is written in full | `ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: types[1] 'E45G9' is not a fuel type of this data file (defined: A, B, E42G0, ..., E49G8)` |
| E-E14 (v7.24) | `fuel_loadings` on a file without loadings | after E-E13 | `ToyBWR.fuel_loadings(types) [my_data.json]: the data file has no assembly loadings (no loading_basis); data files before 2.2.0 have none` |

*E-E05 and E-E12 (v7.21, F-0444):* the list of names is written in full, whatever its length (42 names under `fresh_types="all"`, range `0..41`). In E-E05 it is in index order, so it maps each index to its name (FUELLIB 3.8.1).

**A one-dimensional loading (v7.6; F-0022 A, decision #13).** E-E01, E-E04, E-E05 and E-E07 accept a single loading as a 1D array and treat it exactly as a batch with P = 1. The result is never squeezed: every per-loading key keeps its batch axis. The rule is all or nothing per call, so a 1D `fresh` with a 2D `t` is still the E-E07 shape error of the example. SPEC-COMP-M4.3-CHECKS section 5 gives the table per entry point.

**Context form (v7.5, F-0281 item 2).** Every evaluation-time message raised by a `ToyBWR` method (E-E01 to E-E07) starts with the method and the argument, then the data file's base name in brackets, then a colon: `ToyBWR.<method>(<argument>) [<data file>]: ...`, as 4.1 says. The examples above use the 240 file. The module-level functions of E-E08 to E-E10 have no data file, so their context has no brackets.

What is not checked at evaluation time: values inside the internal functions; settings changed in `m.ctl` after construction; results that become unphysical during depletion (a check there would stop a whole GA batch for one extreme design). The empty batch (P = 0) is rejected by E-E01, E-E04 and E-E05 with `at least one loading is needed`.

### 4.4 Command-line checks
Existing checks kept (key shape, finite, [0, 1]). New: `--reference` with no reference pattern in the data file gives `error: ToyBWRInputError: <file> has no reference_pattern`; `--reference` with `--keys` or `--random` gives an argparse error (exit code 2); negative `--random` gives `--random must not be negative` instead of numpy's message (0 keeps giving 5 patterns, section 3.8). *(v7.21, F-0442)* `--fresh-types` with no value gives argparse's own error (usage line, then `<prog>: error: argument --fresh-types: expected one argument`), exit code 2, like the option clashes above; given twice, the last value is used. Its other errors are in SPEC-COMP-MC01-FUELLIB 3.5. Exit codes stay 0 and 2. *(v7.22, F-0490)* Argparse's own usage text and program name are not frozen: adding `--fresh-types` adds `[--fresh-types SPEC]` to the usage line printed with every argparse error, so the 2.0.0 byte promise of SPEC-COMP-MC01-FUELLIB 3.5 covers standard output, the `model:` line and every `error:` line, not the usage text.

### 4.5 Unchecked functions
`kinf_two_mode`, `dominance_estimate`, `ToyBWR.kinf_hot`, `kinf_cold`, `rod_fraction`, `haling_shape`, `critical_search`, `state_solve`, `_cycle_length`, `_exposure_at_target`. Their docstrings say "no input checks; called on the hot path".

**The solver seam and its method entries are unchecked too (v7.6; as built at M4.4, K5 build note sections 1 and 2).**
- The seam is `ToyBWR._solve(which, kin, phi0=None, tol=1e-6, *, rows=None) -> (keff, phi)`. `which` is `"hot"` (`Ainv_hot`, `beta_hot`) or `"cold"` (`Ainv_cold`, `beta_cold`). The only thing it checks is the method name: at each call it looks up `toybwr.model._SOLVERS[self._solver]`, and an unknown name raises `ValueError` that lists the known names.
- **Call form of a method entry, as built:**

  ```
  f(Ainv, kin, phi0, tol, beta, max_iter) -> (keff, phi, at_cap)
  ```

  `at_cap` is a bool (P,) array, True for the rows that stopped at the cap (SPEC-COMP-M4.4-STAMP 4.4). `_solve` adds it to the evaluation's cap counter, which becomes `n_solve_unconverged`. The one entry at 1.0.0 is `_SOLVERS["cheb-v0"]`, whose `max_iter` defaults to `_SEAM_MAX_ITER = 5000`. This replaces the five-argument form of SPEC-COMP-M4.4-STAMP v1.1 4.1, which allowed the build to keep another form as long as a test can add an entry.
- **With `max_iter = 1`, an evaluation still runs to the end** (the private test lever of F-0281 item 3; SPEC-COMP-M4.4-STAMP 4.5). The Engineer added `functools.partial(_SOLVERS["cheb-v0"], max_iter=1)` as a table entry, selected it on one instance, and evaluated the 240 core's reference loading three times in one batch. The evaluation raised no exception. It gave `n_solve_unconverged` = 126 for each row, finite `keff`, and the usual `model_version`. The count of 126 belongs to that core and loading, because the number of solves depends on the rod search; so the test asserts a count above 0 for every loading (STAMP 4.5 item 3), not 126. The lever is private and is not a user interface.

### 4.6 Evidence that checks fit in the AC-9 budget
- Load-time checks run once per model build and are not part of population evaluation.
- Evaluation-time checks are element-wise passes over (P, n_pos) or (P, n_cand) arrays plus, for E-E04, one row-wise sort. An evaluation runs, per state, an all-rods-out solve, up to 16 critical-search solves, and a predictor solve with its own search, each made of many (P × n)·(n × n) matrix products. So I expect the checks to cost a small fraction of an evaluation. That is reasoning, not a measurement.
- The measurement is in notebook `build/calcs/CALC-004-timing-overhead.ipynb` (section 11.2), under the common timing rules of section 11.1 (one BLAS thread, medians, the repeat and stability rules). Pass rule: checks alone ≤ 2% and the whole hardened `evaluate_patterns` ≤ 10% over pre-hardening main, at P = 75 and P = 100 on each core, and one-cycle `ssga.reference_ga.evaluate_population` ≤ 10% over main at P = 75 on each core, with the same solve method on both sides.
- The adapter adds no per-evaluation cost: every model name it exposes is the `toybwr` object itself, not a wrapper (9.3). Only `ssga.bwr_toy.main` and `model()` are adapter functions, and neither is on an evaluation path.

### 4.7 Confirmation: no existing caller's input is rejected
I checked every input that EXT-CPGA-001, RG, RRG, RB/PR and the tests pass against the rules above:

| Input | Rule | Result |
|---|---|---|
| CPGA and RG: `evaluate_loading(T, E0, fresh=FR)` with 2D (P, 60) arrays, P ≥ 1, one loading as (1, 60) | E-E05, E-E07 shape (P, n_pos) | accepted |
| Type indexes 0 or 1 (int) | E-E05: integer, 0 ≤ t < n_types = 2 | accepted |
| E0 = 0.0 for fresh bundles; burned exposures carried from earlier cycles, finite, no NaN | E-E06: finite, ≥ 0, k-inf > 0. On the shipped data, cold k-inf = k_peak − b(E − E_bo) + s0 − s1·E is the lower of the two past about 100 GWd/t, and it stays positive below E = (k_peak + b·E_bo + s0)/(b + s1): 144.9 GWd/t for type A and 131.2 GWd/t for type B (hot k-inf stays positive to 146.4 and 132.2). Carried exposures stay far below this. | accepted |
| Repeated (type, exposure) pairs across positions (many fresh at 0.0) | No rule forbids repeats in `evaluate_loading`; the duplicate rule E-E04 applies only to candidate ids in `evaluate_patterns` | accepted |
| `fresh` bool (P, 60) | E-E07 | accepted |
| `kinf_hot(types, E)` with 1D (60,) arrays | unchecked (4.5) | accepted |
| Harness: `Problem.evaluate(X)` with X (P, 78) in [0, 1] from the GA operators | E-E01 (2D after `atleast_2d`, finite, right width); E-E02 allows values outside [0, 1] anyway | accepted |
| RRG: `ToyBWR(path)` on shipped files | E-L01 to E-L15 | accepted (shipped files pass every rule; the Test Engineer confirms with a test) |
| Existing tests: `ctl` changed after construction; `power_iteration`, `solve_core`, `critical_search`, `haling_shape` called directly | 4.3 (only `power_iteration` and `solve_core` are checked, with rules the tests meet), 4.5 | accepted |

So no customer finding is needed on the checks.

## 5. Version stamp (AC-10)

### 5.1 Identifier format
`bwr-toy-<MODEL_VERSION>+data.<first 12 hex of data hash>`, for example `bwr-toy-1.0.0+data.0123456789ab` (illustrative). Versions 3 and 4 keep this format (v4 changes only the settings suffix, below). The prefix `bwr-toy` names the model, not the Python package, so it does not change with the package name, and an identifier means the same thing whichever name produced it. `MODEL_VERSION` follows semantic versioning 2.0.0: `MAJOR.MINOR.PATCH`, with a pre-release part `-dev.N` for internal number-moving steps (5.6). If the loaded data file is not a released one, the string ends with `.local` (for example `bwr-toy-1.0.0+data.89abcdef0123.local`). In a result whose settings were changed at run time it also ends with `.modified` (5.4).

**Selection part (v7.20, decision #24).** A model built with a fresh-type selection adds `.types.<12 hex>` right after `+data.<12 hex>`: the first 12 hex characters of `sha256(",".join(fresh_types).encode("utf-8"))`, with `fresh_types` expanded and sorted. The grammar becomes `bwr-toy-<MODEL_VERSION>+data.<12 hex>[.types.<12 hex>][.local][.modified]`, still one semantic version after `bwr-toy-`. The default problem has no selection part. `test_version.py`'s `IDENTIFIER_RE` gains the optional group (SPEC-COMP-MC01-FUELLIB 3.6).

**Grammar (v4).** `bwr-toy-` + `<MODEL_VERSION>` + `+data.<12 hex>` + optional `.local` + optional `.modified`. Everything after `bwr-toy-` is then one valid semantic version: the pre-release (`-dev.N`) comes before the single `+`, and the data hash and the two suffixes are dot-separated build-metadata identifiers. v3 wrote the settings suffix as `+modified`, which put a second `+` into the string and made it invalid; no released version used it, so the change breaks nobody. Order between identifiers is by `MODEL_VERSION` (precedence ignores build metadata), so a `.local` or `.modified` identifier sorts with its version. Examples: `bwr-toy-1.0.0+data.<h0>`; `bwr-toy-2.0.0-dev.1+data.<h1>`; `bwr-toy-2.0.0-dev.1+data.<h1>.local.modified`; `bwr-toy-2.0.0+data.<h1>`. `test_version.py` parses each against this grammar.

### 5.2 Where it is exposed
Everything is defined in `toybwr` (`toybwr/version.py` and the class in `toybwr/model.py`). The adapter re-exports the module-level objects; it defines none of its own.

| Place | Name | Content |
|---|---|---|
| Module | `toybwr.MODEL_VERSION`, `toybwr.__version__` | "1.0.0"; `__version__ is MODEL_VERSION` |
| Module (adapter) | `ssga.bwr_toy.MODEL_VERSION`, `ssga.bwr_toy.__version__` | the same objects (`is`) |
| Module | `toybwr.RELEASED_DATA_SHA256` and `ssga.bwr_toy.RELEASED_DATA_SHA256` (the same dict) | {"bwr_toy_data.json": …, "bwr_toy_data_560.json": …, "bwr_toy_data_764.json": …}; keyed by base name, so it applies to the files in `toybwr/data/` and to their copies in `ssga/data/` |
| Module | `toybwr.data_sha256` and `ssga.bwr_toy.data_sha256` (the same function) | canonical hash (5.3) |
| Model | `ToyBWR.version` | full identifier (5.1); the same for a model built from either copy of a file |
| Model | `ToyBWR.data_sha256`, `ToyBWR.data_is_released`, `ToyBWR.data_path` | hash; True when `data_sha256` is one of the values of `RELEASED_DATA_SHA256` (so it does not depend on the file's name or folder); the absolute path the model was built from |
| Result | `model_version` | `ToyBWR.version`, plus `.modified` if `ctl` or `lim` differ from the loaded file (5.4) |
| CLI | `--version` of `python -m toybwr` and of `python -m ssga.bwr_toy` | the identifier on standard output, exit 0 |
| CLI | table runs of either command | `model: <identifier>` on standard error |

What each name reports, for the 240 core (from M4.4, when the stamp exists):

| Built as | `data_path` | `data_sha256`, `version`, `data_is_released` |
|---|---|---|
| `toybwr.ToyBWR()` or `ssga.bwr_toy.ToyBWR()` | `<repo>/toybwr/data/bwr_toy_data.json` | the released hash, `bwr-toy-1.0.0+data.<h>`, True |
| `ssga.bwr_toy.model()`, or `ToyBWR(ssga.bwr_toy.DATA_PATH)` | `<repo>/ssga/data/bwr_toy_data.json` | the same three values |
| `python -m toybwr --version` | — | the same identifier |
| `python -m ssga.bwr_toy --version` | — | the same identifier |

No frozen user reads `data_path` (it is new in 1.0.0), and every frozen value (results, identifier, data hash) is the same through both names, so no frozen user sees a change.

### 5.3 Data hash
SHA-256 of `json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)` encoded as UTF-8, where `d` is the loaded data with the top-level `about` key removed. The hash is computed once at load, before any later change to `ctl` or `lim`.

### 5.4 Modified settings at run time
At load the model stores deep copies of `data["control"]` and `data["limits"]`. In each evaluation it compares `self.ctl` and `self.lim` with those copies (a small dict comparison, microseconds). If either differs, `model_version` in the result gets the suffix `.modified` (v3: `+modified`; 5.1). Fuel tables and other attributes changed by hand are not tracked; the docstring says so.

### 5.5 What increments it
| Part | Increment when | Needs |
|---|---|---|
| Pre-release step `2.0.0-dev.N` (v4) | each approved number-moving change on the team branch: the hot worth, a class S solver change (7.5), per-loading convergence (2.5); and any class N change that lands after the first of these. N counts up by one per step, in landing order | Pete's decision in `log/decisions.md` (#3, #9, #13); the step's own baseline (7.6); its before/after report (7.7) for a number-moving step; new `RELEASED_DATA_SHA256` if data changed |
| MAJOR (final) | the release of the number-moving steps to GA users: `2.0.0`, on the numbers of the last step (decision #12) | M4.12: final baseline, CALC-014, the check-in with Pete |
| MINOR | an additive interface change (new function, option, attribute or result key), or a class N solver change before the first number-moving step, with every output within the B-8.2 limits of the version it replaces | Team Lead; for a class N solver change, also the comparison of section 7.3 |
| PATCH | docs, messages, tests or internal refactoring with the regression lock passing unchanged | Team Lead |
| MINOR with a customer-approved number-moving change *(v7.24, decision #33)* | inside a maintenance release, a change the customer approved that moves a stated set of results only (2.2.0: `L_efpd` on capped rows), every other result bit-identical | the customer's decision in `log/decisions.md`; the release's own baseline (7.6); a B-8.6 before/after report (7.7); a proof that only the stated set moved, each moved value by the stated rule (SPEC-COMP-MC02-EXTRAP 6.2). A data change landing before it in the same release takes `-dev.N` (2.2.0: `2.2.0-dev.1` at commit L) |

All of 1.0.0, 1.x and `2.0.0-dev.N` are internal: they are tagged on the team branch and never merged to main (decision #12 (2)). The first version GA users meet is `2.0.0`. Main before hardening (v0) has no stamp; the baseline metadata records its commit so `1.0.0` is tied to it. A data-file change is always visible in the `+data.<hash>` part, whether or not anyone bumps `MODEL_VERSION`. If no number-moving step lands (for example, CALC-005 does not reproduce 0.22 and Pete stops the hot worth), there is no `2.0.0`: the last 1.x is the final version, and GA results need no rerun for numbers.

### 5.6 Model version sequence
Each number-changing change comes in alone (B-8.4, B-8.5). Every version below except v0 and the final one is internal to the team branch; only the final version is released to GA users, and nothing merges to main before the single pull request at M7 (decision #12). AC-1 is met as written: each approved change comes in on its own, with its own identifier (model version), baseline and before/after report to Pete.

| Step | Version | What changes | Baseline (7.6) | Report | Compared with | Gate |
|---|---|---|---|---|---|---|
| 0 | v0 | nothing: current main | B0 `_v0`, captured at M3.1 (7.3) | — | — | — |
| 1 | 1.0.0 (internal) | hardening, in this order: the package split (M4.10, first change to product code, right after the lock of M4.1; bit-identical against B0), then checks, version stamp (including 5.7), solver seam (bit-identical), F-0022 A and F-0023 B, all in `toybwr` | B0 (lock passes against it, through both names) | none (no number moves) | v0, B-8.2 limits; the split itself bit-identical (9.9) | regression lock in place; M3.5 proceed decision |
| 2 | `2.0.0-dev.1` (internal) | hot worth only: `control.rod_worth_hot_dk_inf` 0.16 → 0.22 in all three data files in `toybwr/data/` and their copies in `ssga/data/` (same commit; the guard of 9.2 checks it), `RELEASED_DATA_SHA256`, `MODEL_VERSION`. Nothing else, including `limits.rod_worth_dk_inf` (stays 0.16) | `_2.0.0-dev.1` | CALC-009 | the last 1.x version | CALC-005 (F-0040) reproduces 0.22; stamp and lock in place (M4.4); M4.5. Component note: SPEC-COMP-M4.5-HOTWORTH (v7.7) |
| 3 | `2.0.0-dev.2` (internal; v7.18) | control cells only (decision #18): the cell rule, `cell_bladed`, and unrodded nodes in the rod map, the cold rodded map and the stuck-rod choice, in `toybwr/model.py`; `MODEL_VERSION`. No data change | `_2.0.0-dev.2` | CALC-015 | `2.0.0-dev.1` | decisions #18 to #20; M4.13. Component note: SPEC-COMP-M4.13-CELLS. *(v7.2 to v7.17: step 3 was per-loading convergence, not adopted, decision #16; the name `-dev.2` is now the control-cell step)* |
| 4 | `2.0.0` (final, released) | `MODEL_VERSION` only; the numbers are those of the last step, `2.0.0-dev.2` (v7.18; M4.12b) | `_2.0.0`, bit-identical in every number to the last step's baseline | CALC-014 (cumulative, v0 → 2.0.0, step reports attached; v2 from v7.18, with CALC-009 and CALC-015) | v0 | M4.12; **v7.18 (M4.12b): commit A changes `MODEL_VERSION`, commit B (T2) regenerates `_2.0.0` bit-identical to `_2.0.0-dev.2`, and the local tag `2.0.0` moves from `c477d3b` to T2 (decision #18; CELLS 7).** Before v7.18: one check-in with Pete; GA developers and the CPGA thread told once, before the pull request. Component note: SPEC-COMP-M4.12-FINAL (v7.7). Commit A changes `MODEL_VERSION`; commit B (`4871a68`) adds `_2.0.0` and is the lock switch; the tag `2.0.0` goes on T, the commit after the Test Engineer's phase-1 commits (v7.11; FINAL v1.3 4, F-0315 (A)). T is `c477d3b`, the last of those commits (v7.12; FINAL v1.4 4; F-0315 closed) |
| 5 | `2.1.0` (released, MINOR; v7.20) | the fuel-type library in the three data files and their `ssga/data/` copies (40 records, four new keys on A and B, the `about` text), `fresh_types` (argument and attribute), E-L16 to E-L18 and E-E12, `--fresh-types`, the identifier's selection part, `RELEASED_DATA_SHA256`, `MODEL_VERSION`. No number of the default problem moves | `_2.1.0`, byte-identical in every array to `_2.0.0` | none (no number moves); CALC-017 is the library's notebook | `2.0.0`, bit-identical | decisions #24, #25; CALC-017's checks; commit A (lock stops by design), the FUELLIB 3.7 check, commit B (`_2.1.0`, the lock switch). Component note: SPEC-COMP-MC01-FUELLIB |
| 6 | `2.2.0` (released, MINOR; v7.24) | commit L, `2.2.0-dev.1` (internal): assembly loadings (two keys per type, `loading_basis`, A/B `gd2o3_wt_pct`), E-L19, E-L20, `fuel_loadings`, E-E13, E-E14, the three data files and their copies, `RELEASED_DATA_SHA256`; no number moves. Commit X, `2.2.0`: the uncapped extrapolation (`L_efpd` moves on capped rows only) and `L_extrapolated`, `L_extrap_efpd`. Commit K `0aa00f4`: `_2.2.0` and the lock switch (`toybwr/tests/` only). *(v7.26; D-0054, F-0811, F-0860)* The commits in order: L `51388a4` (`toybwr/` code, data and tests, `ssga/data/`, `tests/`); X `56387cb` (`toybwr/` code and tests); K `0aa00f4` (`toybwr/tests/` only: the lock switch); S `b2be786` (`docs/bwr-toy/programmers-manual/` only: listings pinned to X); M `576c314` (`toybwr/checks.py` comment only: the last code commit); S2 `dbd59c3` (listings pinned to M; a commit cannot pin its own hash); D (`docs/` only); *(v7.27)* D2 `3ab1fdf` (`docs/` only). S, S2, D and D2 change neither `toybwr/` nor `tests/`: D and D2 are the docs commits; D2 from D-0055. **Tag `2.2.0` on M `576c314`**, made locally by the Release Manager and pushed by the customer (v7.24 and v7.25 said K) | `_2.2.0` (generated at X): equal to `_2.1.0` except `L_efpd` on capped rows and the two new keys (EXTRAP 6.4) | CALC-021 (proof 2, B-8.6 report, accuracy limits); CALC-020 is the loadings' notebook | `2.1.0`: bit-identical except the stated set | decisions #31 to #33; proof 1 (L against `_2.1.0`, byte-identical arrays); proof 2; the Team Lead's ruling on F-0782 (the D-0050 proceed rule; D-0051: R4 with measured limits and a guard, v7.25). Component notes: SPEC-COMP-MC02-LOADINGS, SPEC-COMP-MC02-EXTRAP |

**The sequence (v7.24, decisions #31 to #33).** 2.1.0 → `2.2.0-dev.1` (loadings, internal, commit L) → `2.2.0` (uncapped extrapolation, commit X; baseline and lock switch at K). *(v7.26; D-0054, F-0811 and F-0860.)* The commits, in order: L, X, K, S, M, S2, D, D2 *(v7.27)*. L, X and K are the 2.2.0 commits of 5.6 step 6; S `b2be786` pins the programmer's manual listings to X; M `576c314` changes the molar-mass source comment in `toybwr/checks.py` (F-0854) and is the last code commit; S2 `dbd59c3` pins the listings to M, in its own commit because a commit cannot pin its own hash; D and D2 are the docs commits; D2 from D-0055 (v7.27). S, S2, D and D2 touch only `docs/`. **The tag `2.2.0` goes on M `576c314`**, not on K: K is the lock switch, and M changes `toybwr/` after it. This follows the 2.0.0 precedent (step 4: lock switch B, tag on a later commit T) and the 2.1.0 one (tag on its code commit, docs commits after it). The Release Manager makes the tag locally in T-MC02-8b; the customer pushes it (D-0054). 2.2.0 carries the numbers of 2.1.0 except `L_efpd` on the rows that reached the old cap.

**The sequence (v7.20, decision #24).** 2.0.0 → `2.1.0` (fuel-type library and selection, MC-01). 2.1.0 carries the numbers of 2.0.0 for the default problem.

**The sequence (v7.18, decision #18).** 1.0.0 → `2.0.0-dev.1` (hot worth, M4.5) → `2.0.0-dev.2` (control cells, M4.13) → `2.0.0` (M4.12b). 2.0.0 carries the numbers of `2.0.0-dev.2`. The released identifier stays `2.0.0`; the build tagged `2.0.0` on `c477d3b` was never released and is superseded (CELLS 6, 7). After T2 only `toybwr/tests/`, `tests/`, `benchmarks/analyze.py` and docs may change (D-0034).

*(v7.2 to v7.17:)* **The sequence (v7.2, decision #16).** 1.0.0 → `2.0.0-dev.1` (hot worth, M4.5) → `2.0.0` (M4.12). There is no `2.0.0-dev.2`: per-loading convergence is not adopted, and M4.11 is not run (2.5). 2.0.0 carries the numbers of `2.0.0-dev.1`. *(v7 had `2.0.0-dev.2`, per-loading convergence on v0's method, at M4.11.)* M3.3 selected no solve method (11.5 step 4), so there is no solver step: no M4.6, no 1.1.0 and no CALC-010. *Removed in v7:* row 1a (a class N solver step, 1.1.0) and the conditional class S solver step at M4.6 (CALC-010).

**Identifiers in landing order.** N is assigned when a step lands, so steps leave no gaps. With the v7.2 sequence the only step is `-dev.1` (hot worth). Step identifiers are full identifiers under 5.1 (for example `bwr-toy-2.0.0-dev.1+data.<h1>`); the hot-worth step changes the data hash, and 2.0.0 keeps it.

**Why the order is hot worth, then per-loading convergence.** The hot worth comes first, as B-8.4 says. Per-loading convergence comes last. Decision #13 lets the Team Lead drop it if it would delay the final version, and as the last step it can be dropped without redoing another step's baseline or report. (v7.2: it is not adopted, decision #16, so the hot worth is the only step.) *(v6.3 and earlier also placed a class S solver step between the two, for the reasons of 2.3. M3.3 selected none, v7.)*

**Pete's reports.** Pete receives every step report (v7.2: CALC-009 only; there is no CALC-010 and no CALC-013) and CALC-014. He may receive them together at one check-in before the pull request; the Liaison owns the check-in plan.

The package split gets no version of its own: it changes no number and comes before the first stamped release, so it is part of 1.0.0. The `ssga.bwr_toy` adapter carries no version of its own either; it reports the model's (5.2).

Risks to check at each step: the existing tests must still pass unchanged (B-2.3) on the new numbers. I read nothing in TB or TR that pins a value depending on the hot worth (the checks are relations such as "the critical search holds k-eff at k_crit" and "evaluate_population equals evaluate_loading"), but the Test Engineer confirms on each number-moving step before it is tagged, and on 2.0.0 before the pull request.

Once, before the pull request, the Liaison tells the GA developers, including the CPGA thread, the final identifier and what changes (CALC-014; B-8.9). No internal step is announced as a release.

### 5.7 The identifier in saved GA results (decision #13, B-5.9; lands at M4.4)
Decision #13 asks that every saved GA result carry the model version ("as the COCO optimizer-benchmarking suite does", in the committee's words), so that results from different versions cannot be mixed unnoticed. Every change below is additive: no key, column, file or option that exists today changes, and files saved before this change load as before (AC-2). `ssga/reference_ga.py` and `ssga/problems.py` do not change (B-0.4).

| Script | What it saves today | What it adds |
|---|---|---|
| `ssga/bwr_toy.py` (adapter, GA glue) | — | `make_problems` sets `p.model_version = m.version` on both BWR `Problem` instances (3.11). The shared model is never re-configured by the harness, so the identifier has no `.modified` suffix |
| `benchmarks/run_benchmark.py` (RB) | `raw.json[.gz]`: `{"config": vars(args), "rows": [...]}`; each row `problem`, `algorithm`, `seed`, the `run()` summary keys, `trace` | in `job()` (so the process that scored the run stamps it): `model_version` in the row when `getattr(PROBLEMS[prob], "model_version", None)` is not None; rows of T1 to T4 are unchanged. At the top level, `"model_versions": {problem: identifier}` for the problems run that carry one. `config` is unchanged |
| `benchmarks/run_bwr_benchmark.py` (RBB) | — | nothing: the stamp comes with the problems it registers |
| `benchmarks/analyze.py` (AN) | `results.md`, `significance.json`, figures | reads `model_version` per row (missing means "not recorded"). Writes a new file `model_versions.json` in `--out`: per problem, each identifier (or "not recorded") with its run count. `results.md` gains one line under each problem heading, `Model version: <identifier> (<n> runs)`, when that problem's rows carry an identifier. `significance.json` and the figures are unchanged |
| `benchmarks/run_reference_ga.py` (RRG) | `run_seed<s>[_relax].json` (a dict), `.txt`, and for several seeds `multiseed_summary[_relax].json` (a list of row dicts) and `.txt` | the run JSON gains the top-level key `model_version` (`m.version` of the model built in `one_run`); each summary row gains `model_version`; each text report ends with one added line `model: <identifier>` (the same line format as the model's command line, 3.6). The run text is printed to standard output, so that output gains the same last line |

**Mixed identifiers: `analyze.py` refuses by default.** Before writing anything, it groups rows by problem. If one problem's rows carry more than one value ("not recorded" counts as a value), it prints `error: results for <problem> come from more than one model version: <id1> (<n1> runs), <id2> (<n2> runs); analyse them separately, or pass --allow-mixed-models to combine them` on standard error and exits with code 2. The new option `--allow-mixed-models` lets it go on; `results.md` then starts with a line naming each mixed problem and its identifiers, and `model_versions.json` lists them. Reason: 2.3. A raw file saved before 1.0.0 has no stamps, so every problem has the one value "not recorded" and is analysed exactly as today.

**How any caller gets the identifier (optimizer-neutral; nothing new to add).** From 1.0.0, `toybwr` already gives: `ToyBWR(path).version` (the identifier for a data file, built in 3 to 26 ms, CALC-002 item 3); `result["model_version"]` from every evaluation, which also carries `.modified` if settings were changed, so it is the value to save with a result; `toybwr.MODEL_VERSION`; and `python -m toybwr --version [--data PATH]`. None of these assumes a GA. I add no function: a caller that holds a model or a result already has the identifier, and one that holds only a path builds a model in milliseconds. The user guide says to save `result["model_version"]` (or, once per run, `model.version` when settings are not changed) with every saved result, whatever the optimizer (9.11).

**Two checks for the M4.4 component spec, from files I did not read:** that no key of `ssga.run`'s summary (in `ssga/algorithms.py`) is named `model_version`; and that `tests/test_reference_ga.py` pins neither the RRG text report nor the key set of its JSON files. If either check fails, the stamp moves to a key or line that does not collide, and the component spec says which.

**Tests (GA side, M4.4):** `tests/test_saved_results_stamp.py`: an RB `job` on BWR-cost with tiny settings gives a row with `model_version` equal to `ssga.bwr_toy.model().version`, and a T1 row without it; AN on a synthetic raw file with no stamps writes the same `results.md` text as today plus `model_versions.json`; AN on a mixed file exits 2 with the message, and with `--allow-mixed-models` writes the warning line; RRG `main` with `--pop 2 --gen 0 --cycles 2` into a temporary folder writes `model_version` in its JSON.

### 5.8 What the Liaison asks the CPGA thread to record
The CPGA code is not ours (B-0.4), so the Liaison asks the CPGA thread to:
1. save the identifier in every result file it writes (run results, pair logs from `ssga/pairlog.py`, summaries): `res["model_version"]` from `evaluate_loading` per evaluation, or `m.version` once per run when it does not change `m.ctl` or `m.lim`;
2. until the final version reaches it, mark results scored on today's model as such: `getattr(m, "version", None)` is None on v0, so record `"v0"` plus the commit of the GA repository the run used. This keeps working unchanged when 2.0.0 arrives;
3. not mix results with different identifiers in one comparison, and rerun once on `2.0.0` (decision #12 (1)), using CALC-014 to see what the rerun changes.
The same notice (B-8.9) tells the CPGA thread that no internal step will reach main, so it needs no action before the pull request.

## 6. Diffusion solve verification (AC-3)

### 6.1 What I verify and where
The verification covers the coarse-mesh finite-difference diffusion solve (one node per assembly, no nodal correction) as the code implements it: `build_operator`, `_albedo_coeff`, `power_iteration` (plain and Chebyshev), `solve_core`, `dominance_estimate`, and the batched solves inside `evaluate_patterns`.

The verification also covers the solver seam `ToyBWR._solve` (section 2.4) with whatever method each model version uses.

- Expected values come from `build/calcs/CALC-001-benchmark-expected-values.ipynb` (the F-0004 notebook). Version 2 reproduces every BM-02 to BM-09 value, every BM-07-2D value and the 8-digit BM-06 code-run values of RES-BEN-001 v2: 137 of 137 checks pass (F-0020).
- The checks against the code run in `build/calcs/CALC-006-diffusion-verification.ipynb` (template C13). Versions 1 and 2 (M3.2) import `ssga.bwr_toy` from a `git archive` export of v0 in the workspace (7.3); the M4 versions, v3 (T-M4.2-5) and v4 (T-M4.2-6), after the split, import `toybwr` only, so the verification needs no GA code (v6.1, F-0207). It uses the expected values from CALC-001, and contains an independent sparse reference solver (scipy.sparse, written from the formulas of section 8.2, not from the code) for meshes too large for the code's dense inverse.
- A fast subset (meshes with m ≤ 4) also goes into the pytest suite (section 10).

### 6.2 Facts from the code that shape the plan
- The code's boundary condition is exactly the one the benchmarks assume: γ = (1 − α)/(2(1 + α)) with a half-node term (section 8.2). Its node coupling and half-node elimination are the same as RES-BEN-001's "FD reference scheme". So at one node per assembly the code should reproduce the FD-reference-scheme numbers to round-off, and under refinement it should converge to the analytic values. This answers the "information needed" in RES-BEN-001 and RES-LIT-001 section 13.
- Mirror boundaries exist only on the two low-index faces (symmetry "quarter"). A mirror on an outer face can be had only by setting albedo = 1 on all outer faces. So BM-01 runs as specified, but BM-07 cannot run as a 1D strip with mirrors on both y faces. I use a 2D variant (BM-07-2D, check V-05 in 6.4); the Researcher computes its expected values and the Test Engineer adds them to CALC-001 (F-0020).
- `solve_core` builds a dense matrix and its inverse. A quarter core of N × N nodes refined m × m has (Nm)² nodes; m = 8 on N = 8 gives 4096 nodes (about 130 MB per dense matrix), which is practical; m = 16 is not. So code runs use m ∈ {1, 2, 4, 8}; m = 16 appears only in the independent sparse solver.
- `solve_core` uses plain power iteration with tol = 1e-10. The GA path uses Chebyshev iteration with tol = 1e-6 and warm starts. Both paths are verified.
- The stopping test is on the largest change of the mean-1 flux between iterations, over the whole batch. There is no separate eigenvalue test. With a DR near 1, the true error can be larger than the change per iteration. 6.8 measures it.

### 6.3 Mesh refinement method
To refine by m, the notebook builds a mask with `np.kron(mask, ones((m, m)))`, sets h → h/m, gives each sub-node its assembly's k-inf, calls `solve_core`, and sums sub-node powers back to assemblies. Symmetry "quarter" keeps the mirror planes on the low-index faces at every m. Observed order p = log₂(|k_m − k_{2m}| / |k_{2m} − k_{4m}|). Richardson extrapolation k_∞ ≈ k_{2m} + (k_{2m} − k_m)/3 (second order).

### 6.4 Benchmark-to-property map
| ID | Property | Benchmark and how it runs on the code | Tolerance / pass rule |
|---|---|---|---|
| V-01 | Infinite-medium eigenvalue; flux flatness; νΣf = k-inf·Σa construction | BM-01: N = 8 square and the three real outlines, albedo = 1, symmetry "quarter" and "none", k-inf 1.10, hot and cold constants | \|k − 1.10\| ≤ 1e-9; max \|φ − 1\| ≤ 1e-8 |
| V-02 | Analytic eigenvalue with albedo boundary; code equals the FD reference scheme | BM-02, BM-03, BM-04 at m = 1 (N × N square of k-inf 1.10) | code vs FD-reference value ≤ 1e-6 (the printed precision); error vs analytic reported (expected +6.3e-5 for BM-02) |
| V-03 | Albedo formula over its full range | BM-05 (α = 0, Marshak vacuum), plus α ∈ {0, 0.25, 0.5, 0.85, 1} | refined (Richardson m = 4, 8) vs analytic ≤ 2e-6; k rises monotonically with α; α = 1 equals V-01 |
| V-04 | Mesh refinement, uniform core (second order) | BM-06: BM-02 refined m = 1, 2, 4, 8 on the code; m = 16 on the sparse reference | observed order in [1.8, 2.2]; m = 8 and the Richardson value within 2e-6 of 1.077260 |
| V-05 | Heterogeneous coarse-mesh error and material interfaces | BM-07-2D: N = 8 square, k-inf 1.15 in columns 0 to 3 and 1.00 in columns 4 to 7 for every row, hot constants, α = 0.85 on both outer faces; refined m = 1 to 8 (F-0020) | Expected values: CALC-001 v3 (the v2 values, unchanged; reproduced; F-0020, F-0136). (1) Code at m = 1, 2, 4, 8 equals the FD reference k to ≤ 1e-6: 1.10496671, 1.10436050, 1.10420531, 1.10416628. (2) The code's own Richardson value R(4, 8) = (4 k₈ − k₄)/3 is within 5e-6 of the analytic k = 1.10415325; CALC-001 gives R(4, 8) = 1.10415327 on the reference scheme (2.1e-8 off). The m = 8 value alone is 1.3e-5 off, so it is not judged against 5e-6. (3) Observed order in [1.8, 2.2] (reference: 1.973 to 2.000). (4) Reported, not judged: the m = 1 coarse-mesh error (reference +8.1e-4, about 81 pcm) and the node-averaged x shape against the CALC-001 FD node shapes at m = 1 and 8 and the analytic node averages |
| V-06 | Flux and power shape, normalisation | BM-08: BM-02 and BM-03 power maps | m = 1: 1D shape vs analytic node averages within 5e-4, centre/average within 2e-3; m = 8 (sub-nodes summed): within 2e-5 and 1e-4 |
| V-07 | Reflective symmetry boundary | Quarter vs full core: for each real outline and 20 random k-inf maps, unfold the quarter map to the full core (symmetry "none"), solve both | \|Δk\| ≤ 1e-10; flux of each full-core quadrant equals the quarter flux within 1e-8 |
| V-08 | Octant symmetry | Diagonal-symmetric k-inf maps on each outline | flux symmetric about the diagonal within 1e-10 |
| V-09 | Operator assembly | `build_operator` vs an independent assembly from section 8.2, on BM squares, the three outlines, both symmetries, α ∈ {0, 0.85, 1} | max \|ΔA\| ≤ 1e-14 × max\|A\|; A symmetric; ‖A·Ainv − I‖ ≤ 1e-10 |
| V-10 | Eigenvalue and flux correctness on real cores | `solve_core` vs dense generalised eigensolver (`scipy.linalg.eigh(A, diag(k-inf))`) on 20 random k-inf maps per core and the reference loading at each state | \|Δk\| ≤ 1e-9; max \|Δφ\| ≤ 1e-7 |
| V-11 | Convergence rate of plain power iteration | BM-09: run plain iteration on BM-02 and BM-03 one step at a time (`max_iter` = j, tol = the smallest positive float (or any tol below round-off), so that each call runs `max_iter` steps; v7.5, F-0280) and fit the asymptotic error ratio | fitted ratio within 0.005 of `dominance_estimate`; `dominance_estimate` within 0.01 of the analytic 0.9170 (hot) and 0.9377 (cold), difference reported |
| V-12 | Converged answer vs stopping tolerance | k and φ at tol ∈ {1e-4 … 1e-12} vs the dense eigensolution, for BM-02, uniform real cores and 50 random loadings per core, plain and Chebyshev | at the GA tol 1e-6: \|Δk\| ≤ 1e-5 and max \|Δφ\| ≤ 1e-4; curves reported |
| V-13 | GA-path solve vs plain, including the adversarial set (6.6) | (a) public `power_iteration` with β_hot or β_cold, tol 1e-6; runs at M3.2 on v0 (CALC-006 v1); (b) the seam `toybwr.ToyBWR._solve` with the method of the version under test, hot and cold, with and without warm starts; runs from M4.2, once the M4.4 seam exists (F-0112 item 4); each vs plain tol 1e-12, the reference run with an iteration cap of 1,000,000 (v6, F-0167) | \|Δk\| ≤ 1e-6 and max \|Δφ\| ≤ 1e-4 (the existing TB thresholds); no solve hits its cap; every case's true DR reported against β (or against the method's own per-loading bound). A reference that reaches its 1,000,000-iteration cap makes the check **invalid, not passed**; the notebook reports it with the core and solve type, and the check is rerun once the reference converges (v6, F-0167). **Decision #14 (v6.3).** On the adversarial set, V-13 is a standing gate for every new solve method, an M3.3 candidate or a later solver step: it must pass outright, on every map, with no exception (2.4). v0's method has one recorded miss: 764 core, hot rodded, set index 330 (`search:hot_rod[0]`), DR 0.99934 against β 0.9950, max \|Δφ\| 1.008e-4 against 1e-4, \|Δk\| 6.9e-10 (CALC-006 v1; F-0143). That miss is documented, not fixed (12), and today's numbers stay. For v0's method, (a) and (b) report it as the known exception; any other failing map, or a larger \|Δφ\| on that map, is a failure (6.6). **Warm starts on the known exception (v7.6; F-0287 option 1; final under decision #17, option (0), which keeps this rule for 1.x: 6.6.1 rule 6, v7.15).** On that one map, the number a solve is judged against depends on how it starts. A flat-started solve keeps 1.008e-4 (CALC-006 v1 and v2; 1.0076e-4 in CALC-006 v3 V-13 (a)). A test compares it at its recorded precision, 1.0085e-4, the form of 6.6.1 rule 2 (v7.9, F-0306 item 4; no verdict changes). A warm-started solve of the same map, as the GA path makes it in (b) from the previous step's flux, is judged against the measured 1.0296e-4. CALC-006 v4 found 4 GA-path solves of this map, all warm-started, with largest max \|Δφ\| 1.0296e-4; on the call with that value \|Δk\| is 7.0e-10 (F-0287). A larger \|Δφ\| than the number for the solve's start type is a failure (6.6). Every other map and solve keeps the 1e-4 limit, and the \|Δk\| limit is unchanged. **2.x: decision #17, option (0) (v7.8; final in v7.15, `log/decisions.md` row 17; F-0300, F-0299 item 1).** The paragraph above is the 1.x rule. On a model version with MAJOR 2 (`2.0.0-dev.1` and `2.0.0`), the hot worth 0.22 makes the 764 core's deepest-rodded maps converge more slowly, and v0's method misses 1e-4 on eight state-0 hot rodded maps: set indexes 330 (the known exception) to 335, 339 and 340 (CALC-006 v4.2; recorded at five significant figures in CALC-006 v4.3). On 2.x each of the eight is judged against its own measured max \|Δφ\| for the solve's start type, flat or warm, as CALC-006 records it (table in 6.6.1). Every other map and solve, on every core, keeps 1e-4. \|Δk\| ≤ 1e-6 holds on every map, the eight included. A larger \|Δφ\| than a map's bound, or a miss on any other map, is a failure (6.6). The manual and the user guide document the eight maps with their measured numbers (12, 12.1.2; decision #17). **From `2.0.0-dev.2` (v7.18; decisions #18 and #20).** The corrected control cells change the hot rodded maps, and the maps with their own bounds become five: {330, 331, 332, 333, 340}, each held to its measured flat and warm value as CALC-006 v5 records it (6.6.1). Sets 334, 335 and 339 return to 1e-4; every other map stays at 1e-4; \|Δk\| ≤ 1e-6 on all. The eight-map rule above is the `2.0.0-dev.1` record. 2.0.0 carries `-dev.2`'s numbers, so the five-map rule holds for 2.0.0 |
| V-14 | Vectorised vs single-case agreement (6.9) | (a) `solve_core` 3D vs 2D, in CALC-006; (b) `evaluate_patterns` in batches vs one loading at a time, measured once, in CALC-012 (6.9); CALC-006 cites CALC-012's table and does not measure it again | (a) \|Δk\| ≤ 1e-9, \|Δφ\| ≤ 1e-7; (b) the rules of 6.9 |
| V-15 | Coarse-mesh error on the real cores (report, not pass/fail) | reference loading of each core at BOC, all rods out, refined m = 1, 2, 4 (m = 8 for 240 only) | Δk and assembly-power error at m = 1 vs the Richardson value, reported for the manual (B-8.1) |

BM-10 (IAEA 2D) is not applicable (two-group). BM-11 to BM-15 are input-data checks; they belong to the AC-4 documentation, not to the solver verification.

### 6.5 Boundary-condition checks in one place
- Albedo: V-02, V-03, V-06, V-09. The code's γ and half-node term are checked directly in V-09 against the formula, and indirectly through the eigenvalues.
- Mirror: V-01 (all faces), V-07 (symmetry planes), V-08 (diagonal).
- Staircase edges (fuel faces next to non-fuel cells inside the bounding square get the albedo term): V-07 and V-09 on the three real outlines.

### 6.6 Chebyshev bound and adversarial loadings
The model assumes every loading's DR is below β = min(0.995, DR_uniform + 0.03). The manual states that the 764-assembly core already runs at the cap. A loading with a DR above β is where Chebyshev may converge slowly or wrongly. The notebook:
1. computes the true DR of each solve as the ratio of the two largest eigenvalues of the symmetric matrix K^½·Ainv·K^½ (K = diag(k-inf)), for hot ARO, hot rodded (the maps the critical search produces) and cold stuck-rod solves;
2. uses these loading sets on each core: 300 random-key loadings; the reference loading at every state; decoupled designs (fresh fuel in two clusters far apart, for example the core centre and the outer corner on the diagonal, with twice-burned fuel between); a strong checkerboard (alternating the most and least reactive candidates); all-fresh-in-the-periphery designs; and, for **each of the three solve types**, the 20 loadings with the largest DR of that solve type found by a simple random search over keys (keep the top DRs of 5,000 random loadings, then 200 single-swap steps uphill). The three searches rank by, in turn: the hot all-rods-out DR at state 0 (BOC exposures, k-inf map of the loading); the hot rodded DR at state 0 (the k-inf map after the state-0 critical search); and the cold stuck-rod DR (the larger of the two stuck-cell maps the SDM evaluation solves). Each DR is λ₂/λ₁ of K^½·A⁻¹·K^½ with the matching A⁻¹ (hot or cold). Loadings found by more than one search are kept once, so each core gets up to 60 search loadings. The DR of all three solve types is reported for every loading (F-0112 item 3);
3. reports the largest DR found against β for each core and solve type, and runs V-13 on every loading.

**Why one search per solve type (F-0112 item 3).** By the uniform-core formula the 764 cold case has the least margin (β − DR_uniform = 0.0155, section 8.8). But CALC-002 item 4 measured the loadings' own ratios and found the opposite order on 256 random loadings per core: the margin between β and the highest loading ratio is 0.016 to 0.023 for the hot ARO solve and 0.033 to 0.061 for the cold stuck-rod solve. Rodded maps, which no notebook has measured, can decouple the core and raise the DR. So no single solve type is known to be the hardest, and a search ranked by one type can miss the worst case of another. Three searches cost three times one search; the hot rodded search is the dearest, because each candidate needs a state-0 critical search. I estimate a few minutes per core on the measuring machine (this is reasoning, not a measurement). If the search takes more than 30 minutes in all, the Test Engineer may cut the random sample to 2,000 loadings per type and must say so in the notebook.

The loadings of step 2 (as candidate-id patterns per core, with the seeds) are stored once as `toybwr/tests/data/bwr_toy_adversarial_set.npz`, generated by `tests/make_bwr_adversarial_set.py`, so that the M3.3 prototype (11.3), the class N/S checks (7.5) and the before/after reports (7.7) all use the same set. Shipped-core context: the uniform-core DRs and bounds are in section 8.8; the 764 core runs at the cap β = 0.995 hot and cold, so it is where a loading's DR is most likely to exceed β.

Pass rule (v6.3, decision #14). V-13 runs on every case for every model version and every new solve method. **A new solve method** passes only if V-13 holds for every case (2.4). If it does not, it is not admissible; no finding is needed, because decision #14 has answered the question. **v0's method:** the DRs above β that CALC-006 v1 found (F-0142) and its one V-13 miss (F-0143) are answered by decision #14. Today's numbers stay, the miss is documented (6.4 V-13, 12), and step 3 keeps reporting every DR against β. If v0's method ever fails V-13 on another case, or by more on that case (more than the number for the solve's start type in 6.4 V-13: v7.6; on 2.x, "that case" is any of the eight maps of 6.6.1 and "by more" means above that map's bound for the start type: v7.8; both final under decision #17, v7.15), for example on a regenerated adversarial set, I want a finding raised with `owner: customer` that says so, since changing β or the iteration would change outputs (AC-1). (v6.2 and earlier: "V-13 holds for every case. If any case fails, or any DR exceeds β, I want a finding raised with `owner: customer`.")

### 6.6.1 The 764 maps with their own bounds on 2.x (v7.8, values v7.9; decision #17, option (0), final in v7.15; five maps from v7.18, decision #20)

**From `2.0.0-dev.2` (v7.18; decisions #18 and #20; SPEC-COMP-M4.13-CELLS 8).** The rules below keep their form; the set and the values change. The maps with their own bounds are {330, 331, 332, 333, 340}. Measured on the prototype (NOTE-T-M4.13-4 2), flat (V-13 (b)) / largest warm: 330 1.1041e-4 / 1.0991e-4; 331 1.2543e-4 / 1.2594e-4; 332 9.8649e-5 (within 1e-4, so its flat bound is 1e-4) / 1.0061e-4; 333 1.1012e-4 / 1.2693e-4; 340 1.0978e-4 / 1.3416e-4. Worst warm 1.3416e-4 (set 340), worst flat 1.2543e-4 (set 331), as decision #20 records. **CALC-006 v5 on the tag `2.0.0-dev.2` is the record**, at five significant figures with the DRs, and the bounds are its values (rule 2). A difference from the prototype's set or values is a finding to the Team Lead before the tag. Sets 334, 335 and 339 return to 1e-4. The fast V-13 sets are re-recorded per core from CALC-006 v5. Rule 7 now reads: 2.0.0 carries the numbers of `2.0.0-dev.2`, so the five-map bounds hold for 2.0.0. **The eight-map text and table below are the `2.0.0-dev.1` record (v7.8 to v7.17).**


**What CALC-006 v4.2 found, and v4.3 repeats.** It ran at `2.0.0-dev.1` (commit `74505f6`, method `cheb-v0`), on all 370 adversarial loadings per core. The code is v0's. Only the hot worth changed (0.16 → 0.22), so the hot rodded maps are deeper-rodded and their DRs rise (764: up to 0.99964 against β = 0.995). The 240 and 560 cores pass V-13 (a) and (b). On the 764 core, eight state-0 hot rodded maps of `search:hot_rod` loadings miss the 1e-4 flux limit: the known exception (set 330) and seven others. k-eff stays within 1e-6 everywhere (largest \|Δk\| 8.62e-8). No solve reaches its cap, every reference is valid, and `n_solve_unconverged` is 0 on all 1,110 evaluations (F-0299 item 1; F-0300). CALC-006 v4.3 reran at commit `94cc5e7` (the same code and data as `2.0.0-dev.1`; the commits after B change tests only). Every number repeats v4.2, and v4.3 records each of the eight maps at five significant figures (v7.9, F-0306 item 1).

**The rule on 2.x (option (0): dispatched by the Team Lead in D-0023; chosen by Pete as decision #17, `log/decisions.md` row 17; final in v7.15).**
1. Each map below is judged against its own bound for the solve's start type. A **flat** solve is the map's flat-started solve (V-13 (a), and (b) flat; on `cheb-v0` the two are equal bit for bit). A **warm** solve is any warm-started state-0 GA-path solve of that loading's rod search, as (b) records it.
2. A bound is the value CALC-006 measured on 2.x, as it records it. Where a start type measured within 1e-4, its bound stays 1e-4. A test compares at the precision CALC-006 records the value: the bound is that value plus half a unit of its last recorded digit, as `V13B_KNOWN_WARM_BOUND` does (1.02965e-4 for 1.0296e-4).
3. Every other map and solve, on every core, keeps 1e-4.
4. \|Δk\| ≤ 1e-6 on every map, these eight included. No solve may reach its cap. A reference at its cap makes the check invalid (6.4).
5. A larger \|Δφ\| than a map's bound, or a miss on any other map, is a failure. It needs a finding with `owner: customer` (6.6). A bound is not raised to make a test pass.
6. On 1.x the v7.6 text of 6.4 V-13 stands: the known exception at 1.008e-4 flat and 1.0296e-4 warm; 1e-4 elsewhere. Under rule 2 a test compares them at 1.0085e-4 and 1.02965e-4 (v7.9, F-0306 item 4). 1.0.0 measures 1.0076e-4 flat and 1.0296e-4 warm (CALC-006 v4.1), so no verdict changes.
7. 2.0.0 carries the numbers of `2.0.0-dev.1` (decision #16; SPEC-COMP-M4.12-FINAL 3), so the same bounds hold for 2.0.0. CALC-006 at 2.0.0 should give every value below again. A difference is a finding.

| Set index | Label | DR of the state-0 rodded map (flat) | Flat: measured max \|Δφ\| | Flat: bound (compared at) | Warm: largest measured max \|Δφ\| (its DR) | Warm solves of the map (above 1e-4) | Warm: bound (compared at) |
|---|---|---|---|---|---|---|---|
| 330 (known exception) | `search:hot_rod[0]` | 0.99954 | 1.4665e-4 | 1.4665e-4 (1.46655e-4) | 2.2234e-4 (0.99969) | 6 (2) | 2.2234e-4 (2.22345e-4) |
| 331 | `search:hot_rod[1]` | 0.99875 | 4.8611e-5 | 1e-4 | 1.2376e-4 (0.99946) | 7 (1) | 1.2376e-4 (1.23765e-4) |
| 332 | `search:hot_rod[2]` | 0.99957 | 1.5745e-4 | 1.5745e-4 (1.57455e-4) | 1.5823e-4 (0.99957) | 7 (2) | 1.5823e-4 (1.58235e-4) |
| 333 | `search:hot_rod[3]` | 0.99964 | 1.9026e-4 | 1.9026e-4 (1.90265e-4) | 1.9158e-4 (0.99964) | 6 (3) | 1.9158e-4 (1.91585e-4) |
| 334 | `search:hot_rod[4]` | 0.99953 | 1.4542e-4 | 1.4542e-4 (1.45425e-4) | 1.4627e-4 (0.99953) | 6 (2) | 1.4627e-4 (1.46275e-4) |
| 335 | `search:hot_rod[5]` | 0.99936 | 1.0353e-4 | 1.0353e-4 (1.03535e-4) | 1.0477e-4 (0.99936) | 4 (1) | 1.0477e-4 (1.04775e-4) |
| 339 | `search:hot_rod[9]` | 0.99913 | 7.4047e-5 | 1e-4 | 1.2336e-4 (0.99946) | 5 (1) | 1.2336e-4 (1.23365e-4) |
| 340 | `search:hot_rod[10]` | 0.99940 | 1.1289e-4 | 1.1289e-4 (1.12895e-4) | 1.1717e-4 (0.99943) | 6 (3) | 1.1717e-4 (1.17175e-4) |

Sources (v7.9): CALC-006 v4.3, the per-map record cell and its Conclusions table, which hold the same values as `MAP_RECORD` in the notebook and `V13_MAP_RECORD` in `toybwr/tests/test_physics.py`. "Compared at" is the value plus half a unit of its last digit (rule 2). The flat value is V-13 (b), the seam against the exact solution. V-13 (a), against the plain reference, gives the same value except on sets 331, 332, 335 and 339, where it is one unit lower in the fifth digit; the plain reference's own flux error is at most 2.8e-9. On these eight maps the largest \|Δk\| is 8.1e-9. The warm solves are the warm-started state-0 GA-path solves of the loading's rod search; 15 of them are above 1e-4, 2 on set 330 and 13 on sets 331 to 340, which matches F-0299's count. The values agree with v7.8's table at v7.8's digits, so each bound is tighter than v7.8's by at most 5e-9. *(v7.8 built this table from CALC-006 v4.2's printout, mostly at four significant figures, and gave set 331's flat value as "below 5e-5".)*

**The fast V-13 set (v7.9; F-0304 (c), F-0306 item 3; the Team Lead's D-0024 ruling).** The suite's fast V-13 set holds the hardest maps of the model version under test. It is **recorded once per model version, not re-picked at run time.**
1. **CALC-006 picks it.** At each model version it runs on, CALC-006 applies the rule of SPEC-COMP-M4.2-VERIF 5 with that version's DRs: the first loading of each search, plus the top-DR loading of each solve type where it differs, plus the core's reference loading. On 2.x it adds the eight maps above.
2. **CALC-006 records it.** It keeps the set as a list of set indexes per core, beside `MAP_RECORD` and keyed the same way. It checks that its pick equals the list. A difference fails the notebook. The Test Engineer then updates the notebook's list and the test's list together.
3. **The test reads it.** `test_physics.py` holds the same list beside `V13_MAP_RECORD` and solves those loadings. It does not rank the 370 loadings at run time. If no list is stored for the running version, the test fails with a message that names CALC-006. It does not fall back to a run-time pick.
4. **Why this is safe.** The DRs change only when the numbers change, and every number-moving step gets its own CALC-006 run (6.4 V-13: "at every model version"). That run re-picks the set and checks the record, so a stale list fails CALC-006 before the version is tagged. It also checks that no map outside the record misses 1e-4 (rule 5).
5. **The 2.x set, from CALC-006 v4.3's printout** of the top-DR loading per solve type on `2.0.0-dev.1`: on the 240 core, hot ARO set 310 (`search:hot_aro[0]`), hot rodded set 334 (`search:hot_rod[4]`), cold set 350 (`search:cold[0]`); on the 560 core, 310, 333 (`search:hot_rod[3]`) and 316 (`search:hot_aro[6]`); on the 764 core, 310, 333 and 313 (`search:hot_aro[3]`). So each core's set holds the three first loadings (`search:hot_aro[0]`, `search:hot_rod[0]`, `search:cold[0]`) and the reference loading, plus set 334 on the 240 core, sets 333 and 316 on the 560 core, and set 313 and the eight maps on the 764 core (set 333 is one of them). The list CALC-006 records is the authority. If it differs from this paragraph, CALC-006 holds and the Test Engineer tells the Team Lead.
6. **The 1.x set** is SPEC-COMP-M4.2-VERIF v1.1's: the three first loadings, the reference loading, plus `search:hot_aro[6]` on the 560 core and `search:hot_aro[3]` on the 764 core. On 1.x the stored `v0_dr` are the version's own DRs (SPEC-COMP-M4.2-VERIF 5 assertion 4), so CALC-006 can check that list from them.
7. **Budget.** `test_physics.py` keeps its 45 s (SPEC-COMP-M4.1-LOCK 4.2). Before the hot worth step the file took about 12 s (F-0306 item 3). The eight 764 maps stay in the set on 2.x, so I expect it to take somewhat longer than that, and well under the 40 s F-0306 measured with the run-time ranking. I have not measured it. The Test Engineer does.

*(v7.8, superseded: the test picked the set at run time from the DRs of the version under test, computing the hot rodded DRs on 2.x by a batch state-0 search of all 370 loadings per core. F-0306 item 3 measured that file at about 40 s against its 45 s budget.)*

### 6.7 Coarse-mesh error reporting (F-0003)
CALC-006 reports, in plain numbers for the manual: BM-06 m = 1 error (expected +6.3 pcm), BM-07-2D m = 1 error (expected about +81 pcm, CALC-001 v2), and V-15 for each real core. The manual uses the precise term and states that these errors are what "no nodal correction" costs.

### 6.8 Eigenvalue and flux convergence
V-11 (rate), V-12 (answer vs tolerance) and V-13 (accelerated vs plain) together show that the iteration converges to the right answer, how fast, and how close the GA-path stopping rule gets. V-12 also tests the review's point that convergence should be judged on both eigenvalue and source shape [RES-LIT-001 §7.2].

### 6.9 Batch dependence: CALC-012 (F-0021, decision #13; V-14 (b))
The code stops the power iteration when the largest flux change over the **whole batch** is below tol, and the critical search passes a shrinking subset of the batch to each solve (8.8). So a loading's numbers can depend slightly on the other loadings in its batch. Decision #13 has it measured now, on batches seeded with the slowest-converging loadings, rank flips included, and kept as a standing check.

**Notebook.** `build/calcs/CALC-012-batch-dependence.ipynb`, template C13, Test Engineer. Version 1 runs at M3.2 on the v0 export (it imports `ssga.bwr_toy`), after the adversarial set of 6.6 exists. Light compute (about 5 minutes for one cycle on all three cores, estimated from CALC-002 item 1 times); not alongside a timing run.

**1. Seed loadings, per core (up to 8).**
- From each of the three adversarial searches of 6.6 (hot ARO, hot rodded, cold stuck rod), the loading with the largest dominance ratio: up to 3.
- The loadings with the largest iteration counts: evaluate every loading of the adversarial set and the 300 random-key loadings of 7.7 (`default_rng(3240)`, `3560`, `3764`) **alone**, with the seam (or, on v0, `power_iteration`) instrumented as in CALC-002; rank by the most iterations of any single solve; add the top loadings until the core has 8 seeds (duplicates kept once).

**2. Batches.** Per core, 10 batches of P = 75 (the reference GA's population size): the seeds plus 75 − n_seeds random-key loadings decoded from `default_rng(4240 + b)`, `4560 + b`, `4764 + b` (b = 0 … 9), positions in the batch shuffled with the same generator. Each batch is evaluated in three orders: as built, reversed, and reshuffled with `default_rng(4999 + b)`. Every distinct loading is also evaluated **alone** (P = 1). One cycle, `evaluate_patterns`, shipped settings. The batch set (candidate-id patterns per core, with the seeds) is stored as `toybwr/tests/data/bwr_toy_batch_set.json` (written in the workspace at M3.2; M4.1 copies it with B0).

**3. What it reports, per core.**
- For every result key of 3.4, the largest and the median |in-batch − alone| over all loadings, batches and orders, for the seeds and the fillers separately; and the largest difference between the orders of one batch. Headline rows: `keff` and `keff_rod` (all states), `L_efpd`, `pbpr`, `sdm`, `cv`.
- The objectives: BWR-cost (`shortfall`, `cost`, `cv`) and BWR-margin (`shortfall`, `pbpr`, `cv`). On the 240 core through the GA side on v0, `ssga.bwr_toy._f_cost(X)` and `_f_margin(X)` on the batch's keys against the same call on each row alone; on the 560 and 764 cores from the same result keys (identical by definition, 9.11).
- **Rank flips.** In each batch and order, sort the 75 loadings under each objective by the GA's strict lexicographic order (cv, c, s) of that objective (v6.1, F-0194), once with their in-batch values and once with their alone values. BWR-cost and BWR-margin share cv and c, so 7.7's order (cv, then c) cannot tell them apart; it may be reported for information. Report the number of discordant pairs (rank flips), Kendall tau, whether the best loading changes, and the top-10% overlap. Report separately the flips **beyond tolerance**.
- **Beyond tolerance (v6.1, F-0194).** A flipped pair is beyond tolerance when the component that decides the pair's order (the first of cv, c, s on which the two loadings differ, taken from their alone values) differs between them by more than that component's lock tolerance. A pair that ties exactly on all three alone is never beyond tolerance. R2 and R3 use this definition.
- **Lock tolerances (v6.1, F-0194).** R2 and R3 use CALC-003's measured lock tolerances (7.4: max(starting value, 10 × measured spread)). CALC-003 v2 (Conclusions item 2) left every key at its 7.4 starting value, so today the two tables are the same. If a later CALC-003 raises a key, R2 and R3 use the raised value.
- The iterations per solve of each seed alone and in its batches, so the cause is visible.

**4. Rules.**
- **(R1) v0 against B-8.2 (the V-14 (b) rule of v3).** Every in-batch − alone difference within the B-8.2 ceiling. If v0 fails it, B-1.9 does not hold for today's model: a customer-owned finding with options (B-8.3).
- **(R2) Not worse (every solver candidate and every solver change; B-10.7, 7.5).** For each key, the candidate's largest difference is at most the larger of the replaced version's largest difference and the key's lock tolerance (7.4), and its total rank flips (beyond tolerance) are at most the replaced version's. The evaluation is deterministic, so a rerun on the same machine repeats exactly; there is no noise allowance. A candidate that fails R2 is not admissible unless the Team Lead decides otherwise on the evidence.
  - **Near-misses (v6.1; Team Lead's ruling on F-0193 and F-0194).** The Team Lead may admit a candidate whose excess over the replaced version lies, on every key, within that key's B-8.2 ceiling, provided it adds no rank flip beyond tolerance. An excess on a key where the replaced version already exceeds B-8.2 is a B-10.7 matter for the customer, unless the method lands with per-loading convergence that meets R3.
  - **Recorded verdicts (CALC-012 v2; Team Lead's ruling, D-0011).** C1a and C1a+C1b are not admissible (11.4). C4 meets R2. C1 and C1b fail narrowly; their admission is settled on CALC-012 v3 under the near-miss text above. (v6.3: moot for M3. Under decision #14, C1 and C1b are not admissible, because they fail V-13 (11.4).)
- **(R3) Round-off level (M3.6 and M4.11 adoption, 2.5).** Every difference within its key's lock tolerance (CALC-003's measured values, above), and no rank flip beyond tolerance (as defined above). CALC-012 v2: `pl-cheb-v0`, `pl-c1`, `pl-c1a` and C4 meet R3; the float32 PL variants `pl-c1b` and `pl-c1a+c1b` fail it, so they cannot be adopted (2.5; F-0193). (v7) `Lv`, the lean export bit-identical to `pl-cheb-v0`, meets R3 (CALC-012 v3, as CALC-007 v5 cites it); this is the R3 fact behind the adoption of 2.5.

**5. Standing check: when it reruns.** Every M3.3 candidate (CALC-007), M3.6 (per-loading convergence on v0's method and on each proceeding candidate; v7: no candidate proceeded), M4.11 (on the product; v7: there is no M4.6 step; v7.2: M4.11 is not run, decision #16), and M4.12 (the final version: the number the manual states under option C, and a row of CALC-014). Each rerun is a new version of CALC-012 or a section of the notebook that calls it, with the version identifier (or export) it ran on.

**6. Fast subset in pytest (from M4.10).** `toybwr/tests/test_batch_dependence.py`, 240 core only: the stored seeds and the first stored batch, as built and reversed, against each seed alone. It asserts, per key, |Δ| within the bound of the running version: the B-8.2 ceiling under option C, or the lock tolerance (R3) once per-loading convergence is in. (v7.2) Per-loading convergence is not adopted (decision #16), so the bound is the B-8.2 ceiling in every version, the final one included. Under one second (CALC-002: 0.19 s per P = 75 call, 0.027 s per P = 1 call on the 240 core).

**7. V-14.** V-14 (a), `solve_core` 3D against 2D, stays in CALC-006. V-14 (b), `evaluate_patterns` in a batch against alone, is this notebook; CALC-006 cites its table. v3's recipe for V-14 (b) (100 random loadings, 10 extreme loadings added) is replaced by the seeded design above, so nothing is measured twice under two rules.

**Why seeds.** A loading in a batch with a slow neighbour gets more iterations than it would alone (F-0021; CALC-002 Conclusions item 4: the maximum iterations per call rise with P, for example the 764 state solve reaches 237 iterations at P ≥ 64 against 109 at P = 16). Random batches rarely hold the slowest loadings, so they would understate the effect.

### 6.10 Notebooks
| Notebook | Holds | Owner (by dispatch) |
|---|---|---|
| `build/calcs/CALC-001-benchmark-expected-values.ipynb` | BM-02 to BM-09 expected values (F-0004 closed); BM-07-2D and the BM-06 code-run values (v2, F-0020; 137 of 137 checks pass) | Test Engineer, confirmed by Researcher |
| `build/calcs/CALC-002-solver-cost-profile.ipynb` | cost profile of the current solver; the M3.3 baseline (section 11.3). Stays the v0 record; not reopened | Engineer (exists) |
| `build/calcs/CALC-003-regression-noise-floor.ipynb` | lock tolerances (section 7.4) | Test Engineer |
| `build/calcs/CALC-004-timing-overhead.ipynb` | the 10% budget (section 11.2) | Engineer or Test Engineer |
| `build/calcs/CALC-005-research-addendum-checks.ipynb` | RES-LIT-002 numbers: hot worth 0.22, CPR note, solver sketch (F-0040) | Test Engineer |
| `build/calcs/CALC-006-diffusion-verification.ipynb` | V-01 to V-15 | Test Engineer |
| `build/calcs/CALC-007-solver-candidates.ipynb` | M3.3 timing and accuracy of the candidate set (section 11.3 to 11.5); and the M3.6 cost series of per-loading convergence, in its own section "M3.6: per-loading convergence cost (11.7)", run by the Engineer in window WT-P straight after the CALC-007 grid, with the M3.6 class verdicts. QA reruns that section with CALC-007 (T-M3.3-15). No separate id (F-0148) | Engineer |
| `build/calcs/CALC-008-class-s-derived-limits.ipynb` | limits for derived outputs under class S (section 7.5, F-0082); v1 on the regression loadings (F-0152, F-0153); v2 on the adversarial set, with the box limit of cycle length, stopping margins and step-change rates (T-M3.4-2, T-M3.4-3); v2 rerun by QA with every number repeated (QA-RERUN-CALC-008-v2), so the 7.5 limits are confirmed (v6.1) | Test Engineer |
| `build/calcs/CALC-009-before-after-hot-worth.ipynb`, `CALC-010-before-after-solver.ipynb` | before/after reports of the hot-worth and class S solver steps (section 7.7). v7: CALC-010 is not made, because no solver step lands (5.6). (v7.2, F-0255 item 2) CALC-009 also reports the solve and iteration counts per call site, 1.0.0 against `2.0.0-dev.1` (7.7 item 9) | Engineer, checked by Test Engineer |
| `build/calcs/CALC-011-timing-calibration.ipynb` | the dry run of the 11.1 rules on v0 before M3.3 and CALC-004 judge anything (F-0127), including the A/A paired run that sets the paired-rule values (11.1 rule 2a, T-M3.3-18); v2 adds a "pairs needed" section, from the recorded raw times and QA's WT-Q rerun, with no new timing, that gives σ_b, the position bias and the series counts k and pairs per series n_s of 11.1 rules 2b and 2c (F-0157, F-0177; v5.1); v3 adds the rule-2c A/A run S3 (window WT-AA) with the order and path effects, σ_p and σ_c, the D-0010 case verdict and the counts with k ≥ 3 that v6 sets (F-0180, F-0181) | Engineer |
| `build/calcs/CALC-012-batch-dependence.ipynb` | batch dependence, seeded; rank flips; the standing check (6.9) | Test Engineer |
| `build/calcs/CALC-013-before-after-per-loading-convergence.ipynb` | before/after report of the per-loading convergence step (7.7). v7.2: not made, because per-loading convergence is not adopted (decision #16) | Engineer, checked by Test Engineer |
| `build/calcs/CALC-014-final-version-report.ipynb` | cumulative report v0 → final version, with the step reports attached (7.7, M4.12). This is the built name (v7.10, F-0310 item 4); SPEC-COMP-M4.12-FINAL v1.2 and v1.3 2 use it too. Its 2.0.0 side is the `2.0.0` tag (T), whose arrays and data are B's (v7.11; FINAL v1.3 5) | Engineer, checked by Test Engineer |

Notebooks that instrument the code follow where the code is. CALC-002 (M2.4) and the M3 notebooks run on a v0 export, where the model is `ssga.bwr_toy`. CALC-006 v1 and v2 run on the v0 export (M3.2; v2 is T-M3.2-10, rerun by QA in QA-RERUN-CALC-006-v2). Notebooks of M4 and later (CALC-004 reruns, the M4 versions of CALC-006, v3 at T-M4.2-5 and v4 at T-M4.2-6 (v6.1, F-0207), CALC-010, CALC-012 reruns, CALC-013, CALC-014) instrument `toybwr.model` or the seam `toybwr.ToyBWR._solve`; rebinding a name on `ssga.bwr_toy` no longer reaches the model (9.5). CALC-002's worker rebinds `ssga.bwr_toy.power_iteration`; it is valid on v0 only. Run on the split code it would record no solves and fail its own sanity check 2, so it cannot pass silently.

## 7. Regression lock (AC-1)

### 7.1 Loadings
| Core | Data file | Loadings |
|---|---|---|
| 240 | `bwr_toy_data.json` | reference pattern; 20 random-key loadings from `np.random.default_rng(1240).random((20, 78))`, decoded |
| 560 | `bwr_toy_data_560.json` | reference pattern; 10 from `default_rng(1560)` |
| 764 | `bwr_toy_data_764.json` | reference pattern; 10 from `default_rng(1764)` |

Each core's loadings are evaluated as one batch in the order: reference first, then the random ones. The batch composition is part of the baseline (6.9). Extra cases on the 240 core, to lock the code paths that the shipped settings do not use: the same 21 loadings with `ctl["mode"] = "sequence"`; with `rank_by` "power" and "kinf"; with `enabled` False; with `pc` False. Plus `evaluate_loading` on the reference loading with `fresh` given, and `solve_core` on 5 seeded k-inf maps per core (`default_rng(2240)`, `2560`, `2764`; k-inf uniform in [0.95, 1.20]). Plus the `BWR-cost` and `BWR-margin` (c, s, cv) triples for the 21 base-core key vectors, and the CLI standard output for `--random 5 --seed 0` on each core.

### 7.2 Outputs captured
Every key of the result dictionary (section 3.4) except the new `model_version`, for every case; the `solve_core` triple; the problem triples; and the CLI text.

### 7.3 Storage and regeneration
- **Baseline files (F-0112 item 2):** `toybwr/tests/data/bwr_toy_regression_baseline_v0.npz` (arrays named `<case>/<key>`), plus `toybwr/tests/data/bwr_toy_regression_baseline_v0.json` with metadata: git commit of main used, date, Python, numpy and scipy versions, platform, `MODEL_VERSION` (none for v0), data hashes (section 5.3, computed by the generator itself because main has no `data_sha256`), seeds and case list. The CLI text goes in the JSON. The `_v0` name is the B0 file of 7.6; there is no file without a tag. They live in the model's test folder because they record the model's outputs and must travel with `toybwr` if it is ever moved (F-0125). M4.1 writes them there before `toybwr/` has any code; nothing imports `toybwr` before M4.10, so the folder is inert until then.
- **Generator:** `tests/make_bwr_regression_baseline.py`, from **main before any hardening change**. It needs only names that exist on main (`ssga.bwr_toy.ToyBWR`, `DATA_PATH`, `BWR_PROBLEMS` and `python -m ssga.bwr_toy`), so it runs unchanged on main and on the hardened branch, where the adapter keeps every one of those names. It takes `--out DIR` (default `toybwr/tests/data/`). It stays on the GA side because it needs the GA glue (the problem triples).
- **Where it runs (F-0112 item 1):** in M3 (M3.1) on a `git archive` export of main at the recorded commit in the workspace, `build/prototypes/v0/`, writing into the workspace; M4.1 copies the files into the repository. No `git worktree` is created before M4.1, because a worktree writes into the repository's `.git`, and the plan writes nothing to the repository before M4.1. From M4.1 on, worktrees are allowed (7.7, 11.1 rule 5).
- **Two readers of one baseline.**
  - `tests/test_bwr_toy_regression.py` (GA side, lands at M4.1, through `ssga.bwr_toy`; unchanged by the split): every case of 7.1, including the `BWR-cost` and `BWR-margin` triples and the CLI text of `python -m ssga.bwr_toy`. This is the lock of record.
  - `toybwr/tests/test_regression.py` (model side, lands at M4.10, imports only `toybwr`): every case of 7.1 except the problem triples, which are GA glue and are listed as skipped by name; the CLI cases run `python -m toybwr` with the same arguments and `--data` pointing at the `toybwr/data/` file of each core, and must match the baseline's `python -m ssga.bwr_toy` text byte for byte.
- **Data-hash check.** Each reader first compares data hashes with the baseline metadata. The GA-side test checks the three files in `ssga/data/` and, once `toybwr/data/` exists, the three files there. The model-side test checks `toybwr/data/` only, since it may not assume `ssga` exists. On a mismatch either fails with `<path> differs from the released data file used for the baseline; regenerate the baseline only with an approved MAJOR version change` (B-5.6). Then it compares every output and, on failure, names the case, key, loading index, largest difference and both numpy versions (B-5.7). The byte-equality guard of the two copies is a separate test (9.2).
- Regeneration is allowed only in two cases. (a) A number-moving step approved by Pete (a `2.0.0-dev.N` step or the final version, section 5.5), recorded in `log/decisions.md`; the new baseline is a new file named by its version, its metadata cites the decision, and the baselines of earlier versions are kept (7.6). (b) A class N solver change (7.5) whose outputs exceed the lock tolerance but stay within the B-8.2 ceiling: the Team Lead approves; before regenerating, a comparison run shows every output of the new version within the B-8.2 ceiling of the old baseline, on the regression cases and the adversarial set; the metadata records the comparison and the old baseline's commit. The lock tolerances themselves do not change.

### 7.4 Tolerances
Two levels:
- **Lock tolerance (what the test applies), starting values:** k-eff, `keff_rod`, `k_stuck`, `R`, `sdm` 1e-7; relative powers (`rpf_*`, `p_haling`, `pbpr`, `rpf_max`) 1e-6; `rod_x` 1e-5; exposures 1e-5 GWd/t; `L_efpd`, `shortfall` 1e-3 EFPD; `violations`, `cv` 1e-5; `cost` and the `s` output of BWR-cost (the same number) exact (tolerance 0; v5, F-0150); `n_fresh`, `n_lim` exact; `n_solve_unconverged` and `search_converged` exact (tolerance 0; v7.8, F-0304 (a): a count and a flag. They are compared wherever the baseline holds them, which is every baseline generated from 1.0.0 or later; B0 has neither key); `solve_core` k 1e-9 and maps 1e-8; CLI text: same lines, numbers equal at their printed precision.
- *(v7.24)* **The extrapolation's keys:** `L_extrap_efpd` lock tolerance 1e-3 EFPD and ceiling 0.1 EFPD (as `L_efpd`); `L_extrapolated` exact (0) in both. Rule R4 bounds the sensitivity of `L_efpd` to k-eff past the old cap by 1 / `lin_slope`, so 1e-5 in k moves it by at most about 0.05 EFPD (SPEC-COMP-MC02-EXTRAP 3.2, 5).
- **Ceiling (B-8.2):** k-type 1e-5, powers 1e-4, exposures and `rod_x` 1e-3, cycle length 0.1 EFPD, violations 1e-4; counts, flags, costs and the number of limit states identical.
- **Reproducibility limit (the B-8.2 ceiling per output) (v7.14; F-0343, the Team Lead's D-0029 ruling).** When a bit-identity check of the model-side lock fails, the lock reports the largest difference against both the lock tolerance and this limit (F-0335). For every result key, the limit is the ceiling above, by the key's class. B-8.2's classes did not cover five outputs the lock compares, so I set them here from those classes:

  | Output | Reproducibility limit | Class it comes from | Lock tolerance (unchanged) |
  |---|---|---|---|
  | `solve_core` `keff` | 1e-5 | k-type (B-8.2: k-eff 1 × 10⁻⁵) | 1e-9 |
  | `solve_core` `power_map` | 1e-4 | relative powers (B-8.2: 1 × 10⁻⁴) | 1e-8 |
  | `solve_core` `flux_map` | 1e-4 | V-12's per-solve bound on the normalised flux, max \|Δφ\| ≤ 1e-4 (6.4); B-8.2 names no flux class | 1e-8 |
  | `n_solve_unconverged` | equal | counts identical (B-8.2) | exact (0) |
  | `search_converged` | equal | flags identical (the ceiling above; B-8.2's counts) | exact (0) |

  This is the technical reading of B-8.2, not a new behaviour, and no pass rule changes: the lock still passes or fails on the lock tolerance (and on the B-8.2 ceiling only for a regeneration under 7.3 (b)). The one source of these limits in the code is `toybwr/tests/lock_limits.py` (`REPRODUCIBILITY_LIMITS`; F-0343). *(Before v7.14 these five outputs had no limit, and the prepared F-0335 message said "reproducibility limit: none set for this output".)*

**Why `cost` is exact (v5, F-0150).** B-8.2 says costs are identical, a ceiling of zero, so v4's 1e-9 M$ was formally above it. CALC-003 v1 measured a spread of exactly 0 for `cost` in every variant (reversed batch order, 4 BLAS threads, numpy 2.4.6, and all three together): each cost is a sum of data values per loading and does not depend on the solve, the batch, the threads or the numpy version. So the lock compares `cost` and BWR-cost `s` exactly, like the counts. The rule below then gives 0 for them.

CALC-003 measures the noise floor: rerun the baseline cases with batch order reversed, with BLAS threads 1 and 4, and (where available) with a second numpy minor version. The lock tolerance for each key becomes max(starting value, 10 × measured spread), and must stay at or below the ceiling. If it cannot, that is a finding to the Team Lead (the lock would not be tight enough to meet AC-1).

### 7.5 Accuracy classes for a solver change (decision #9)
These replace the class N / class D draft of D-0004. Every candidate solve method is judged against the model version it would replace (at M3.3, v0 or the current 1.x on the v0 data), with the same data file, on: every regression case of 7.1 (all three cores, all control variants), and the adversarial set of 6.6 evaluated through `evaluate_patterns` on each core. "At every state" means all S + 1 depletion states, and the predictor solves through their effect on the outputs.

**Both classes must:**
- converge on every seeded and adversarial loading: no seam solve hits its iteration cap, and the rod search reaches its tolerance in every state where the replaced version does;
- keep every existing test passing unchanged (B-2.3) and the determinism of B-1.8;
- add no batch dependence (section 2.4; F-0021): a candidate's bound, shift or stopping rule must not depend on which other loadings share the batch. A per-loading adaptive bound is allowed. CALC-012 is rerun on the candidate and must pass its rule R2 (6.9);
- keep counts, costs, `n_fresh` and `n_lim` identical.

**Class N (no number change).** Every regression output within the B-8.2 ceiling of the version it replaces: k-type 1e-5; relative powers and PBPR 1e-4; exposures and `rod_x` 1e-3; cycle length and shortfall 0.1 EFPD; violations 1e-4. No physics version bump: a MINOR version (5.5); rebaseline only under 7.3 (b).

**Class S (small change, decision #9).** Primary limits, on every regression loading and adversarial loading, at every state:
- k-eff (`keff`, `keff_rod`, `k_stuck`): |Δk| ≤ 20 pcm = 2.0e-4;
- node-average (bundle) power (`rpf_boc`, `rpf_states`, `p_haling`): |Δp_i| ≤ 0.005 · p_i for every bundle i (0.5% of that bundle's value).

Derived outputs follow from the primary limits. I derived the limits below by first-order error propagation from the formulas of section 8 (F-0082). **They are confirmed (v6.1).** CALC-008 v1 confirmed every row on the regression loadings except cycle length, which v5 replaced with the box limit (F-0152). CALC-008 v2 confirmed every row, the box limit included, on the 1110 loadings of the adversarial set: when a loading's primary outputs are within the primary limits, its derived outputs are within the derived limits (CALC-008 v2 Conclusions item 1). QA-RERUN-CALC-008-v2 repeated every number of v2. The derived limits hold under every mode of the rodded-output rule below; the modes differ only in which values are judged.

| Output | Class S limit | Basis |
|---|---|---|
| `R` (reactivity rise) | ≤ 4.0e-4 | difference of two k-eff values, each within 2.0e-4 |
| `sdm` = 1 − k_stuck − R | ≤ 6.0e-4 Δk | sum of the two |
| `violations[:, 1]` (SDM) | ≤ 0.06 | 6.0e-4 / SDM_min (0.01) |
| `rpf_max`, `pbpr` | ≤ 0.5% of the value | maximum of bundle powers, each within 0.5% |
| `violations[:, 0]` (bundle power) | ≤ 0.005 × `pbpr` | from `pbpr` |
| `cv` | sum of the two violation limits | — |
| `L_efpd`, `shortfall` | **per loading (v5, F-0152): the box limit.** The largest \|ΔL_efpd\| that the code's own `_cycle_length` gives over the 2^(S+1) corners (256 at S = 7) of the ±2.0e-4 box around the replaced version's hot ARO k-eff values `keff[0 … S]` of that loading. The same limit applies to `shortfall`. It costs about 1 ms per loading. The largest value on the 148 regression loadings is 4.02 EFPD (764 core, loading 3; CALC-008 v1 A3). On the adversarial set the largest values are 6.07 EFPD (240 core, loading 368, a branch-boundary case), 5.74 EFPD (560, loading 97) and 8.19 EFPD (764, loading 80); no other point of the box beats the corners on any of the 1110 loadings (CALC-008 v2 A3) | **Explanation (closed form, not judged):** (2.0e-4 × 39.13 / \|s\|) × (1 + 2e/dE) EFPD, where s is the loading's hot ARO k-eff slope per GWd/t at the crossing (the last slope when `_cycle_length` extrapolates), e is the extrapolated distance in GWd/t (0 on the "mid" branch, where k-eff falls through k_target between two states), dE = 2.5 GWd/t, and 39.13 EFPD per GWd/t = 1000 × 0.18 / 4.6. On the "mid" branch the factor is 1, which is v4's formula. On the "end" branch (k-eff still at or above k_target at the last state; extrapolation of at most 2 steps) the factor grows towards 5 just below the 2-step cap; at the cap itself L does not depend on k and the form gives 0. On the "never critical" branch it is 2.0e-4 × 39.13 / 0.008 = 0.98 EFPD. **The box value is the judged one** because the closed form misses the branch-boundary case: when an ARO k-eff at some state lies within 2.0e-4 of k_target, the crossing can move into the neighbouring interval or onto another branch (240 core, loading 7, one state 4 pcm from k_target: 1.12 EFPD against 0.72). Away from branch boundaries the two agree within 4.6% on the adversarial set (CALC-008 v2 A3; 2.8% on the regression loadings, v1 A3), and on the "end" branch the closed form can lie on either side of the box value (764 core, loading 80: 8.48 against 8.19 EFPD) (v6.1, F-0176). v4's limit, 2.0e-4 × 39.13 / max(\|s\|, 0.004) ≤ 2.0 EFPD, was too tight on 11 of 148 loadings |
| `E_states`, `E_target` | \|ΔE\| ≤ 0.005 × (E − E0) per bundle | exposure gained is the sum of power × ΔE over steps |
| `rod_x` | reported, not judged | the rod search stops anywhere within `search_tol_dk` = 5e-4 of k_crit, which is wider than 20 pcm; a sub-pcm change can move the stopping point. Its effect is judged through `keff_rod`, the powers and the exposures |
| `keff_rod` | ≤ 2.0e-4, or both versions within `search_tol_dk` of k_crit at that state | the search target, not the solve, sets it |

**The rodded-output rule: five modes (v6.1; D-0011, T-M3.4-3).** The rod search stops a loading as soon as |k − k_crit| ≤ `search_tol_dk` (5e-4). A sub-pcm change in one search solve can make a loading stop one step earlier or later (a **step flip**). When that happens, the rodded outputs, and through depletion the later ARO k-eff and `L_efpd`, can move by more than the primary limits even for a very accurate candidate. On some high-gain loadings the rodded powers also move past 0.5% with no flip, through the search's **smooth gain** (CALC-008 v1 and v2; see "Riskiest assumption" below). How the 0.5% bundle-power allowance of decision #9 applies then was Pete's Decision 3.

Pete's Decision 3 was withdrawn on 2026-12-01 (D-0011) because no M3 verdict depends on it. `class_check.py` reports five modes: A, B, C (D-0009 options), A2 (judge at the replaced version's rod positions where steps differ, and judge sensitive loadings against a converged solve) and C2 (A2's fixed positions, with C's judged set). A class S verdict is final only when all five modes give it. If a verdict differs between modes, the method is not adopted until Pete chooses the rule; the Liaison then puts the question to him with that case's facts (F-0191).

*Terms.* The **rodded outputs** are `rpf_states` (rodded relative power per state) and the outputs computed from it in the table above (`rpf_max`, `pbpr`, `violations[:, 0]`, `cv`, and the exposures `E_states` and `E_target`, which add up rodded shapes); `keff_rod` and `rod_x` keep their rows above in every mode. The ARO and Haling powers are `rpf_boc` and `p_haling`. The **search step pattern** of a loading is how many search solves it takes in each of the 15 critical searches of an evaluation (8 at the states, 7 in the predictor steps of `pc`); a **step flip** is a difference in that pattern between two runs.

*The fixed-rod rerun (confirms F-0168 items 1 and 2).* Where a mode judges "at the replaced version's rod positions", the candidate is run again with every critical search replaced by one solve at the replaced version's **node insertion fractions**, as that search returned them. This fixes `rod_x` and the rod order or group key together, so "the rod positions" means exactly the replaced version's rodded cells and depths. Fixing `rod_x` alone would let a candidate whose group keys differ slightly rod other cells (in "sequence" mode, CALC-008 v1 B3 found 5 of 21 loadings with neighbouring keys within 1%). **All 15 searches are fixed**, the predictor searches included, because they set the depletion shapes. The **rerun floor** (the same rerun applied to the replaced version at its own positions, "device check" in `class_check.py`) is reported beside every verdict that uses the rerun.

*The sensitive-loading rule (confirms F-0192 item 3).* A loading is **sensitive** when its smooth gain, measured on the replaced version, exceeds 2 class S limits per pcm in rodded power (1% of a bundle's rodded power per pcm, `rpf_states`) or ARO k-eff (40 pcm per pcm, `keff`). The gain is measured with a ±0.01 pcm uniform shift on every solve of the replaced version; for each loading it is the largest gain over the signs that do not flip its step pattern. A loading that flips under both signs counts as sensitive. (I prefer this to "hot rodded DR above β": on the adversarial set that test misses 764 loading 290 and flags 55 insensitive 240-core loadings; class-check-fix-note-D-0010 section 2.)

*The converged reference (confirms F-0192 items 2 and 4).* On a sensitive loading, A2's reference is the replaced version's evaluation with every solve replaced by plain power iteration at tol 1e-12, with a cap of 1,000,000 iterations (as V-13, F-0167). It replaces the replaced version **in every role** on that loading: it runs its own searches, its values set the limits (the box limit from its ARO k-eff), and where the candidate's step pattern differs from the reference's, the candidate is judged at the reference's positions by the fixed-rod rerun. The reference evaluates only the sensitive loadings of a case, as one batch. At tol 1e-12 its batch dependence is expected to be far below class S size; it is not separately measured, and that is a team choice. A reference solve that reaches its cap makes the A2 verdict **invalid**, not passed; missing inputs make it **incomplete**. Class N is judged against the replaced version in every mode.

| Mode | Reference | Candidate values judged | Outputs judged |
|---|---|---|---|
| **A** (D-0009 option A) | the replaced version | rodded outputs from the fixed-rod rerun where the step pattern differs; every other output as produced (F-0168 item 3: the ARO k-eff, `L_efpd`, `shortfall`, `R` and `sdm` of a flipped loading are judged as produced) | all |
| **B** (D-0009 option B) | the replaced version | every output as produced | all, strict 0.5% on every bundle power |
| **C** (D-0009 option C) | the replaced version | every output as produced | all except the rodded outputs, which are reported, not judged (ARO and Haling powers judged) |
| **A2** | the replaced version; on a sensitive loading, the converged reference | **every** output from the fixed-rod rerun where the step pattern differs from the reference's; otherwise as produced | all |
| **C2** (confirms F-0192 item 1) | the replaced version | every output from the fixed-rod rerun at the replaced version's positions where the step pattern differs; otherwise as produced; no sensitive-loading rule | as C |

The 20 pcm, 0.5%, derived and box limits are the same in every mode. A mode passes a candidate as class S on a case only when every loading of the regression cases and the adversarial set is within every limit that mode judges.

`class_check.py` aligns with this text (the Test Engineer confirms, F-0168, F-0192). Class N verdicts, candidate builds and timing do not wait for any customer answer.

A class S change gets its own internal step identifier `2.0.0-dev.N` (5.5, 5.6), its own baseline (7.6) and a before/after report (7.7).

**Single precision is class S unless shown otherwise (decision #13).** A candidate that computes any part of a solve in float32 (C1b, or a combination with it) is judged as class S, against the 1.3x bar (11.3), unless it passes the class N check above in full and, in addition, on the same cases with BLAS at one and at four threads and with each batch in reversed order (the variations of CALC-003). Single-precision sums depend more on summation order than double-precision ones, so a pass at one thread and one order alone does not show it. The burden is on the candidate: with no complete class N evidence, it is class S. Rank agreement (11.3) is reported for every class S candidate; a Kendall tau below 0.99 or a top-10% overlap below 90% on any core is raised to the Team Lead as a finding, even if the limits above hold.

**Outside class S.** Any method whose outputs exceed a class S limit is not admissible under AC-9 without a new decision from Pete. This includes, by the evidence in RES-LIT-002 section 1.2 and 1.4 (C6 to C8), nodal, CMFD-accelerated nodal and finer-mesh discretisations, which move k-eff by about 200 to 400 pcm and node power by up to about 8% on GA-like loadings.

**Riskiest assumption.** That sub-pcm eigenvalue differences do not get amplified by the discrete parts of an evaluation: the rod-search stopping point (above), the stuck-cell choice (kept off the seam, section 2.4), and the cycle-length interpolation case. The class check on the adversarial set tests it.

**What CALC-008 v1 measured** (148 regression loadings of 7.1, v0 export, test-only wrapper around `power_iteration`; v2 repeats it on the adversarial set). The assumption does not hold for the rod search (risk R2 occurred; F-0153):
- **Stopping margins.** The smallest stopping margin (distance between a search solve's |k − k_crit| and `search_tol_dk`) is 0.07 pcm. Up to 9 search solves per case lie within 1 pcm of the threshold (C3).
- **Step changes.** In a fine scan from −1 to +1 pcm, the step pattern changed at shifts as small as 0.2 pcm (C4). A step change moved `keff_rod` by up to 72 pcm (still within the search tolerance, so the `keff_rod` rule holds), `rod_x` by up to 0.03, and the rodded bundle powers by up to 2.5%. A uniform 0.5 pcm shift on every seam solve gave 2.4% (C1).
- **Smooth gain, same steps.** Per pcm of uniform k-eff shift on every seam solve: `rod_x` up to 0.0024, the ARO k-eff up to 6.4 pcm (depletion feedback), rodded powers up to 0.45% (764 core). So the 0.5% power limit is used up by a uniform per-solve shift of about 1.1 pcm (C1).
- **At the primary limits.** A uniform 20 pcm bias on every seam solve moved the rodded powers by up to 9.7% (764 core) and the ARO k-eff by up to 165 pcm. A random ±0.5% per-solve power error moved them by up to 79% (240 core, `mode` "sequence") and 241 pcm. The amplification is in the hot ARO and search solves; the Haling and cold solves do not amplify (B1, B2). In sequence mode, on 5 of the 21 loadings two neighbouring group keys are less than 1% apart at BOC, so a 0.5% power error can swap the rod order (B3).
- **Realistic changes were safe on these loadings.** Changing the seam solve tolerance between 1e-8 and 2e-6 moved the k-eff outputs by at most 0.012 pcm and the rodded powers by at most 0.002% (C2). Solving every loading on its own (per-loading stopping) moved the k-eff outputs by at most 0.1 pcm and used at most 0.4% of the power limit (D). No search step changed in either case, only because no search solve lay within that distance of its threshold.
- **Cycle length.** The interpolation case is handled by the box limit (F-0152). Every other derived limit propagated the primary changes exactly as derived (largest ratio to the implied bound 1.000).

**What CALC-008 v2 added** (1110 adversarial loadings, and in Part E the 900 random loadings of 7.7; QA-RERUN-CALC-008-v2 repeated every number). The adversarial set is far more sensitive than the regression loadings:
- **Smooth gain.** Rodded powers move by up to 20% per pcm on the 764 core, 4.4% on the 560 core and 0.15% on the 240 core; the ARO k-eff by up to 42 pcm per pcm (C1).
- **Stopping margins.** The smallest are 0.001 to 0.026 pcm per core; 60 to 110 search solves per core lie within 1 pcm of `search_tol_dk` (E1, both sets).
- **Flips.** Uniform shifts of 0.1, 0.5 and 1 pcm flip 4 / 8, 37 / 31 and 79 / 63 loading runs (adversarial / random, both signs). A flip can move the later ARO k-eff past 20 pcm (up to 23.7 pcm at a 0.1 pcm shift, F-0175).
- **Under the five modes** (class-check-fix-note-D-0010 section 3): A2 and C2 remove every flip-driven failure. A2 still fails up to 7 sensitive adversarial loadings on rodded power at a 0.1 pcm shift (A: 6), because the replaced version is already within 0.14 of the limits of the converged reference (F-0191). C2 passes every 0.1 pcm run.
- **Realistic changes.** Per-loading stopping at 1e-6 and odd loadings alone at 1e-7 flip no step on any of the 2010 loadings, and every mode gives class S or N (largest rodded power change 0.16%, ARO k-eff 0.52 pcm).

### 7.6 Baselines per model version
- Files: `toybwr/tests/data/bwr_toy_regression_baseline_<tag>.npz` and `.json`, one pair per baseline:
  - `_v0`: B0, from main (the file of 7.3, name fixed by F-0112);
  - `_1.1.0`: only if a class N step needs one under 7.3 (b) (v7: not needed; no solver step);
  - `_2.0.0-dev.N`: one per internal step, generated from that step (the hot worth step, a class S solver step, the per-loading convergence step, and a later class N step if any; v7.2: `_2.0.0-dev.1` for the hot worth only, decision #16);
  - `_2.0.0`: the final baseline, generated from 2.0.0 at M4.12. Every number in it equals the last step's baseline bit for bit; only the metadata (identifier, commit, decision) differs. M4.12 checks this before the lock is switched to it.
- Which baseline a reader uses: the one tagged with the running `MODEL_VERSION`; 1.0.0 and a 1.x without its own file use `_v0`. On the merged branch `MODEL_VERSION` is `2.0.0`, so the lock reads `_2.0.0`.
- **All baseline files stay in the repository** as the record behind each step report and CALC-014: B0, every step's baseline and the final one. The steps are internal, but one pull request may be squash-merged, so the branch history is not a safe record; the files are. Each pair is about 2 MB or less (estimated from the array sizes of 7.1: about 21 loadings × 8 states × 60 nodes × 8 bytes per per-state array on the 240 core, less on the others); the Test Engineer reports the real size of B0 at M4.1, and if the set would exceed about 10 MB the Team Lead may move step baselines (not B0 or the final) to the workspace record instead.
- `tests/make_bwr_regression_baseline.py` produces every baseline unchanged; the metadata records the version identifier, the commit and the decision.
- **Tests that compare the CLI text (v7.8; F-0304 (b), the Team Lead's ruling).** A test that compares the CLI text of 7.1 with a baseline reads the baseline the readers choose for the running `MODEL_VERSION` (the rule above), not `_v0` by name. B0's text stays pinned by name only in tests that check B0 itself. On 1.0.0 the two are the same file, so nothing changes there. This changes no number: it only chooses which stored text a test compares with.
- `RELEASED_DATA_SHA256` holds the hashes of the data files of the running version; the baseline metadata of each version holds that version's hashes, so the B-5.6 message can say which version a file belongs to.
- **`_2.1.0` (v7.20, decision #24).** Generated from commit A of 2.1.0 with the unchanged generator. Before it is committed, it is compared with `_2.0.0`: every array byte-identical; only `identifier`, `model_version`, `data_files` (the 2.1.0 hashes), `commit`, `date_utc`, `decision` and the environment fields may differ; seeds, cases and CLI text equal. A new model-side test keeps asserting the byte identity of the two pairs. `_v0`, `_2.0.0-dev.1`, `_2.0.0-dev.2` and `_2.0.0` stay unchanged (SPEC-COMP-MC01-FUELLIB 3.7).
- **`_2.2.0` (v7.24, decisions #31 to #33).** No baseline for `2.2.0-dev.1` (the lock stops by design at L and at X). Generated from a clean checkout of commit X with the unchanged generator, which stores the two new keys. Proof 1 (a candidate from L) is byte-identical to `_2.1.0` in every array; proof 2 shows `_2.2.0` equal to it except `L_efpd` on the capped rows (computed from `keff`, EXTRAP 3.3) and the new keys. A permanent model-side test keeps asserting that relation (EXTRAP 6.4). `_2.1.0` stays unchanged.

### 7.7 Before/after report (B-8.6, B-8.7, B-8.10)
One notebook per approved number-moving step: *(v7.24)* CALC-021 (the uncapped extrapolation, 2.2.0 against 2.1.0: items 1 to 4 and 7, items 5 and 6 not applicable, plus proof 2 and the accuracy limits; SPEC-COMP-MC02-EXTRAP 8), CALC-009 (hot worth), CALC-010 (class S solver; v7: not made, no solver step), CALC-013 (per-loading convergence; v7.2: not made, decision #16), each comparing the step with the version before it; and CALC-014, the cumulative report from v0 to the final version (M4.12). Template C13, run on one machine with both versions in two worktrees (allowed from M4.1 on; every step comes after M4.10, so both versions of a step are `toybwr`; CALC-014's v0 side is the v0 export of 7.3). Contents, in this order:
1. **Change and versions:** decision number, what changed, both version identifiers and commits.
2. **Reference loading, each core:** a table of `L_efpd`, `shortfall`, `pbpr`, `rpf_max`, `sdm`, `k_stuck`, `R`, `cost`, `n_fresh`, `cv`, and per state `keff` and `rod_x`, old / new / difference.
3. **Regression loadings and 300 random-key loadings per core** (`default_rng(3240)`, `3560`, `3764`): per scoring output, the largest and the median absolute change; counts of loadings that change feasibility (cv = 0 ↔ cv > 0) and that cross the 620 EFPD target.
4. **Rank agreement:** Kendall tau and top-10% overlap of (a) the BWR-cost and BWR-margin orderings of the 300 random loadings (lexicographic on cv, then c), and (b) the reference GA fitness `F` of a seeded population of 75 genomes (`reference_ga.reference_genome` plus 74 `random_genome` draws from `default_rng(2026)`, as CALC-002) evaluated over the default 8 cycles on the 240 core.
5. **Core maps (240 core, reference loading):** rodded relative power at BOC and at the state of highest PBPR, and the rod insertion fractions, old and new.
6. **For a solver change:** the speed-up table of 11.3 and the largest |Δk| and bundle-power change found against the class limits, with the class verdict under each of the five modes of 7.5 (v6.1); a class S verdict is final only when all five give it.
7. **Comparability statement:** results scored by the two versions are not to be mixed in one comparison; the version identifier tells them apart.
8. **For per-loading convergence (CALC-013):** the CALC-012 tables before and after, and the paired cost of 11.7. (v7.2: does not arise, decision #16.)
9. **For the hot worth step (CALC-009; v7.2, the Team Lead's ruling on F-0255 item 2):** the number of solves and of iterations per call site (8.9), 1.0.0 against `2.0.0-dev.1`, at each entry point of the 11.2 table, with the relative change of each. The counts are exact and repeat (11.1 rule 7), so no timing window is needed. CALC-004 (final) cites them (11.2).

**CALC-014 (final version, M4.12)** has items 1 to 7 for v0 against `2.0.0`, and in addition: a table of each step's contribution (largest and median change of each scoring output per step, from CALC-009; v7.2: there is no CALC-010 and no CALC-013); the CALC-012 result of the final version; the speed-up of the final version against v0 under 11.1, if a solver step landed (v7.1: none landed, so there is no such section; next paragraph); a short section "What one rerun changes" for GA developers (which outputs move, by how much, how rankings move, and how to tell old from new results by the identifier, 5.7); and the step reports attached. Engineer, checked by the Test Engineer.

**No speed-up section in CALC-014 (v7.1; the Team Lead's ruling on F-0251 item 5, D-0015).** Per-loading convergence is not a "solver step" in this section's sense. It is a stopping rule at the seam, not a new solve method (2.5). No solver step landed (5.6), so CALC-014 has no speed-up section. Window WT-z, which would have timed it, is not run (cut C1 of PLAN-TASKS-001 v6). WT-z2, QA's timing rerun of that section, is dropped with it. CALC-013 reports the cost of per-loading convergence in item 8: the paired cost of 11.7 from WT-m, with QA's repeat from WT-n. CALC-014 may quote that reading and name its source. It makes no timing of its own. (v7.2: CALC-013, WT-m and WT-n do not exist under decision #16, so CALC-014 quotes no timing.)

**Component notes (v7.7).** SPEC-COMP-M4.5-HOTWORTH fixes the changes of the hot worth step and the contents of CALC-009, items 1 to 7 and 9. SPEC-COMP-M4.12-FINAL fixes the changes of 2.0.0, the final baseline check, the lock switch and the contents of CALC-014.

The Liaison turns sections 1 to 7 of each report into the one-page summary for Pete; Pete may receive all of them together at one check-in before the pull request (5.6).

## 8. Physics record (from the code, for the Writer and Researcher)

Everything here is read from `ssga/bwr_toy.py` (v0) and the three data files. From M4.10 the same code, unchanged, is `toybwr/model.py`, and the canonical data files are in `toybwr/data/`. All physics values are identical in the three data files; only the outline, inventory and reference pattern differ.

### 8.1 Geometry
- One node per assembly; node width h = `geometry.node_width_cm` = 15.24 cm.
- Quarter core; symmetry "quarter" puts a mirror (zero net current) on the low-index face of row 0 and of column 0, so the symmetry planes run between assemblies and a node on row 0 faces its own mirror image.
- Positions: 60 (240 core), 140 (560), 191 (764).
- Control cells (v7.18; decision #18; SPEC-COMP-M4.13-CELLS 3). Each cell is one cruciform blade and the cs × cs assemblies around it, cs = `control_cell` = 2. The blades are centred on the core centre, so node (i, j) is in block ((i + 1) // 2, (j + 1) // 2): the centre cell holds 1 quarter node (4 assemblies in the full core), a cell on a symmetry plane 2 (4 in the full core), an interior cell 4. A cell is bladed only if it holds 4 assemblies in the full core; the nodes of other edge cells are never rodded. Bladed / all cells: 17 / 22 (240), 39 / 44 (560), 52 / 62 (764); unrodded nodes 11, 11, 14. A rod group is a bladed cell and its mirror image across the diagonal (10, 22, 29 groups). *(Up to `2.0.0-dev.1`: 2 × 2 blocks from node 0, every cell rodded; cells cut by the planes or the edge had fewer nodes.)*

### 8.2 Diffusion operator and boundary
Node balance of node i, divided by Σa·h² (`build_operator`):

  φ_i + (D/(Σa·h²)) · Σ_{j ∈ fuel neighbours} (φ_i − φ_j) + β_out · n_out,i · φ_i = (k∞,i / k) · φ_i

- n_out,i = number of faces of node i that touch neither a fuel node nor a symmetry plane. This includes the staircase faces next to non-fuel cells inside the bounding square.
- Albedo coefficient (`_albedo_coeff`): γ = (1 − α) / (2(1 + α)); d = 2D/h; J/φ_i = d·γ/(d + γ) if γ > 0, else 0; β_out = (J/φ_i)/(Σa·h). This is the P1 partial-current albedo condition −D·dφ/dn = γ·φ_s, joined to a half-node diffusion term J = (2D/h)(φ_i − φ_s), with φ_s eliminated. α = 1 gives a mirror; α = 0 gives the Marshak vacuum condition (γ = 0.5).
- **Albedo formula note.** In the notation of RES-BEN-001 and CALC-001, where the albedo is called β: the net outward current at the surface is J = φ_s (1 − β)/(2(1 + β)), and a half-node diffusion term J = (2D/h)(φ_i − φ_s) acts in series between the node centre and the surface. This is exactly the condition the benchmarks assume (−D dφ/dn = (1 − β)/(2(1 + β)) φ) and the "FD reference scheme" of RES-BEN-001, so the code at one node per assembly should reproduce the FD-reference values to round-off (F-0020). Here I write α for the albedo to avoid a clash with the Chebyshev bound β.
- Eigenproblem: A·φ = (1/k)·diag(k∞)·φ. This is the mesh-centred finite-difference form of −∇·(D∇φ) + Σa·φ = (1/k)·νΣf·φ with **νΣf,i = k∞,i · Σa** and uniform D and Σa. In an infinite uniform medium k = k∞.
- Relative power: p_i = k∞,i·φ_i, normalised to mean 1 over fuel nodes (fission rate ∝ νΣf·φ because Σa is uniform; this assumes the same energy per fission and ν in every node).
- k-eff estimate: k = Σ_i [A⁻¹·diag(k∞)·φ]_i / Σ_i φ_i.

### 8.3 Diffusion parameters
| | D (cm) | Σa (1/cm) | D/Σa (cm²) | α | Data keys |
|---|---|---|---|---|---|
| Hot | 1.3 | 0.013 | 100 | 0.85 | `diffusion.hot.D_cm`, `.sigma_a_per_cm`, `.albedo` |
| Cold | 1.1 | 0.0156 | 70.5 | 0.85 | `diffusion.cold.*` |

The code docstring and manual call D/Σa the "migration area M²". In one-group theory it is the diffusion area L², as RES-LIT-001 uses (F-0024). For α = 0.85, γ = 0.040541 (RES-BEN-001).

### 8.4 k-inf versus exposure (two-mode linear form)
`kinf_two_mode`: for E ≤ E_bo, k∞_hot = k0 + (k_peak − k0)/E_bo · E (no rise term when E_bo = 0); for E > E_bo, k∞_hot = k_peak − b·(E − E_bo). E in GWd/t. The form is linear in **k-inf**, not in reactivity ρ = 1 − 1/k (RES-LIT-001 §10). Cold unrodded: k∞_cold = k∞_hot + s0 − s1·E (`kinf_cold`).

| Type | k0 | E_bo (GWd/t) | k_peak | b (1/(GWd/t)) | s0 | s1 (1/(GWd/t)) | Cost (M$) |
|---|---|---|---|---|---|---|---|
| A (4.2 wt% U-235, 8 Gd rods) | 1.04 | 12.0 | 1.21 | 0.009 | 0.03 | 0.0003 | 1.3 |
| B (3.6 wt% U-235, 5 Gd rods) | 1.07 | 9.0 | 1.17 | 0.0095 | 0.03 | 0.0003 | 1.1 |

The data `about` text says the hot curves are "roughly representative of 45% void, rods out". Every fuel type carries gadolinium; there is no unpoisoned type and no third type, despite the module docstring (F-0024). *(v7.20, decisions #24 and #25:)* From 2.1.0 the data files also hold the 40 library types of section 16, of which 8 have no gadolinium and a single-mode curve (`E_bo` = 0, `k_peak` = `k0`); "every fuel type carries gadolinium" then holds for A and B only, and the `about` text says so. The default problem still uses only A and B, so this table and every number of sections 8.5 to 8.9 are unchanged.

### 8.5 Control blade worth
- **Hot** (critical search, `state_solve`): rodded node k∞ = k∞_hot − W_hot·f, with W_hot = `control.rod_worth_hot_dk_inf` = 0.16 and f ∈ [0, 1] the insertion fraction of the node's rod group (`rod_fraction`). Every node of a rodded cell (up to the four assemblies around a blade) gets the same reduction. The reduction is linear in f; f is an axial-average stand-in for rod depth. Ceiling mode: f_g = clip((κ_g/κ_max − 1 + x)/w, 0, 1), w = `ceiling_width` = 0.4.
- **Cold** (SDM): every bladed node k∞ = k∞_cold − W_cold, with W_cold = `limits.rod_worth_dk_inf` = 0.16, except the nodes of the stuck cell, which keep k∞_cold. Rods are fully inserted (f = 1). From `2.0.0-dev.2`, unrodded nodes keep k∞_cold too (v7.18; decision #18); before, every node was rodded.
- **Unrodded nodes, hot (v7.18).** Their rod fraction is 0 whatever x is, and they enter no group key.
- Both 0.16 in all three files up to version 1.x. Literature comparison: F-0001, BM-11.
- **How the model applies a worth (answers RES-LIT-002 section 5 and QA-CIT-002 section 2).** `rod_fraction` gives one insertion fraction per rod group, and every node of every cell in the group gets it; the rodded k-inf of each such node is lowered by W·f. So each assembly next to a fully inserted blade (up to four per cell) has its k-inf lowered by the full worth W. This is the convention of the R8 and R9 lattice calculations (reflective single-assembly lattice with the blade at one corner), so the published lattice Δk is the right input without conversion.
- **Hot worth from the step `2.0.0-dev.1` (decision #3, AC-11):** W_hot = 0.22 Δk on k-inf at about 45% void, hot; range about 0.19 to 0.28; median of six lattice values interpolated linearly in void between 40% and 70% (R8) or 80% (R9) [RES-LIT-002 §2.2, §2.3; verified by QA-CIT-002 §2]. CALC-005 reproduced it (median 0.224 of the six values; QA rerun passed; F-0040 closed in D-0009), so it is no longer marked "proposed". Only `control.rod_worth_hot_dk_inf` changes; W_cold stays 0.16 (R8 cold values 0.149 to 0.152). The R8/R9 lattices are all BOL with gadolinia, which R46 suggests is low relative to a cycle average [RES-LIT-002 §2.5]; GE-14 appears twice in the six (QA-CIT-002 §2). The Writer records these points under AC-14 (section 12).

### 8.6 Critical search, depletion and cycle length
- k_crit = 1.0, tolerance 5e-4, at most 16 iterations, `x_guess` 4.0, rank by the ratio of ARO power to the Haling target (60 damped iterations, damping 0.1), predictor-corrector depletion on.
- Depletion: 7 steps of 2.5 GWd/t core average (*(v7.23)* 11 steps on a choice holding a library type, decision #26, FUELLIB 3.4.1); node gain = rodded relative power × ΔE (predictor-corrector mean of start and predicted end shapes).
- Cycle length: where hot ARO k-eff falls to k_target = 1.0 (linear interpolation; extrapolation rules in `_cycle_length`); EFPD = GWd/t × 1000·m_HM/P_assy, m_HM = 0.18 tHM.
- *(v7.24, decision #33)* **Eq. 10, past the last state** (k_S ≥ k_target): with s = min((k_S − k_{S−1})/dE, −1e-4), a = −s and d = (k_S − k_target)/a, L = S·dE + d when d < 2·dE (the 2.1.0 value, bit for bit), else L = S·dE + 2·dE + max(k_S − k_target − 2·dE·a, 0) / max(a, λ), with λ = `cycle.linear_slope_dk_per_GWd_t` (0.008). No upper limit. If k-eff never reaches k_target, L = E_peak − (k_target − k_peak)/λ (unchanged). Accuracy past the window: SPEC-COMP-MC02-EXTRAP 3.4 and CALC-021 (c).

### 8.7 Thermal limit, assembly power and SDM
- P_assy = `cycle.assembly_power_MWt` = 4.6 MWt in all three cores; P_lim = `limits.bundle_power_limit_MWt` = 9.0 MWt. PBPR = max over states s < n_lim and nodes i of p_i^(s)·P_assy/P_lim. The limit PBPR ≤ 1 allows a peak relative power of P_lim/P_assy (1.957, as the manual states) on every core size. For the AC-13 note: RES-LIT-002 §3 backs out a typical CPR-limited equivalent peak bundle power of about 8.5 MWt (range about 7.4 to 9.8 MWt) and a peaking allowance of about 1.8 (range about 1.6 to 2.0), so the model's 1.96 sits at the top of the range; 9.0 MWt stays (decision #5). CALC-005 reproduced these numbers (8.50 MWt, range 7.42 to 9.84 MWt, allowance 1.83; F-0040 closed in D-0009), with the QA-CIT-002 corrections (F-0053: R49 is 17 database plants plus Monticello; R47 gives no OLMCPR).
- SDM = 1 − k_stuck − R, in Δk (not Δk/k). k_stuck = the larger cold k-eff of the two **bladed** cells (v7.18) with the highest first-order score Σ k∞_cold·φ₀² (φ₀ = uniform cold-core flux), evaluated at BOC exposures. R = max(0, max_{s < n_lim} k_ARO^(s) − k_ARO^(0)). Limit: SDM ≥ `limits.SDM_min` = 0.01 Δk in all three cores. For comparison, plant technical specifications use 0.38% Δk/k (R32), so the model's limit is stricter (F-0024). **Stuck rod (v7.18; decision #20):** sticking a quarter-core cell sticks all its symmetric copies in the full core (the symmetric set); this is today's definition, kept. **SDM on 2.0.0 (v7.18; decision #20):** it no longer binds on any core: SDM decides no loading's feasibility on any core, because every loading that violates SDM also violates bundle power (v7.19). The reference loading reads about +0.014 (240), +0.021 (560) and +0.023 Δk (764) (NOTE-T-M4.13-3; F-0377), because the old worst stuck cell, a 16-assembly block at the core centre, no longer exists. On the 240 core, 5 of the 300 random loadings (`default_rng(3240)`) and 1 of the 300 loadings of the F-0312 sample violate SDM, the smallest SDM being −0.0007 Δk; on the 560 core, 1 of 300 does; every one of these also violates bundle power. No regression loading violates SDM, and the best searches have SDM of at least +0.019 Δk (CALC-015 Conclusion 8). The bundle power limit still binds on all three. No data change; CALC-015 records which limits bind.
- Normalised violations: [max(0, PBPR − 1), max(0, SDM_min − SDM)/SDM_min].

### 8.8 Solver settings
| Solve | Method | tol | max_iter | β |
|---|---|---|---|---|
| `solve_core` | plain | 1e-10 | 20000 | — |
| Haling iteration, ARO, rodded, predictor, cold SDM | Chebyshev, warm start where a previous flux exists (first Haling step, state-0 ARO and both cold SDM solves start flat; 8.9) | 1e-6 | 5000 | β_hot / β_cold = min(0.995, DR_uniform + 0.03) |
| Importance flux at load | plain | 1e-12 | 20000 | — |

**Dominance ratios and Chebyshev bounds of the shipped cores** (from `dominance_estimate` on the shipped data files, computed by the Team Lead and given in D-0005; the Test Engineer re-derives them in CALC-006 V-11, and CALC-002 item 4 gives the loadings' own ratios):

| Core | n | DR hot (uniform) | β_hot | DR cold (uniform) | β_cold |
|---|---|---|---|---|---|
| 240 | 60 | 0.9270 | 0.9570 | 0.9451 | 0.9751 |
| 560 | 140 | 0.9633 | 0.9933 | 0.9729 | 0.9950 (cap) |
| 764 | 191 | 0.9720 | 0.9950 (cap) | 0.9795 | 0.9950 (cap) |

β = min(0.995, DR_uniform + 0.03). The margin 0.03 is meant to cover loadings whose DR is above the uniform core's; at the cap it covers only 0.023 (764 hot) and 0.0155 (764 cold). RES-LIT-002 §1.3 found random loadings up to 0.015 above the uniform DR on a square 196-node core.

**Power iteration as implemented (`power_iteration`).** For a batch, with K = diag(k-inf) per row and T(v) = ((v ∘ k) · A⁻¹) / sum, each row rescaled to sum 1:
- Start: x⁰ = 1/n in every node, or φ0 rescaled to sum 1 per row (warm start).
- Plain (β = None): x ← T(x) until max over all rows and nodes of |T(x) − x| · n < tol, at most `max_iter` iterations.
- Chebyshev (β given): g = 2/(2 − β) and ρ = β/(2 − β). This maps error modes with ratios in [0, β] onto [−ρ, ρ] through the extrapolated operator gT + (1 − g)I.
  - First step: x¹ = x⁰ + g (T(x⁰) − x⁰); w₁ = 1/(1 − ρ²/2).
  - Then, for m ≥ 1: x^{m+1} = x^{m−1} + w_m [ g (T(x^m) − x^m) + x^m − x^{m−1} ], and w_{m+1} = 1/(1 − ρ² w_m / 4).
  - Stopping rule: after the first step the iteration runs in blocks of 4; after each block it stops if max over **all rows** and nodes of |x^m − x^{m−1}| · n < tol. The block loop runs while the count is below `max_iter`, so up to `max_iter` + 3 iterations can run. There is no separate test on k.
- End: y = (x ∘ k) · A⁻¹; k-eff = Σy / Σx per row; φ = n · x (mean 1).
- The stopping test is over the whole batch; this is the source of the batch dependence in F-0021.

### 8.9 Eigenvalue solves in one evaluation (the seam's call sites)
Per call of `evaluate_loading` (one cycle), for the rows passed:

| Site | Solves | Start | Problem |
|---|---|---|---|
| `haling_shape` | 60 (fixed `n_iter`) | first flat, then warm from the previous Haling iterate | hot, unrodded, at E0 + p·E_target |
| `state_solve`, all-rods-out | S + 1 = 8 | state 0 flat; later states warm from the previous state's ARO flux | hot ARO |
| `critical_search` | up to `control.max_iter` = 16 per state, on the rows still searching | warm from the previous state's rodded flux (or the ARO flux) | hot rodded |
| predictor (`state_solve` on the predicted end-of-step k-inf) | S = 7 ARO solves plus their searches | warm | hot ARO and rodded |
| cold SDM | 2 | flat | cold, all rods in except one stuck cell |

CALC-002 item 2 counts these per evaluation (exact and repeatable) and checks the Haling (60 per cycle) and SDM (2 per cycle) counts. The flat starts at state 0 and in the cold SDM solves are where the RES-LIT-002 C1 "warm starts everywhere" candidate can add warm starts from the same loading (11.4).

## 9. Package split and the `ssga.bwr_toy` adapter (AC-15, decision #11)

### 9.1 Goal and boundary
- The model moves into the top-level package `toybwr/` (F-0125 option A). `toybwr` imports nothing from `ssga`, directly or indirectly, and can be used and tested on its own (AC-15, B-12.1 to B-12.3).
- `ssga/bwr_toy.py` becomes a thin adapter: it re-exports the model's objects under their old names and keeps the GA glue (2.1, 9.3). It stays permanently and warns about nothing (F-0126 option A).
- Dependence runs one way only: `ssga` → `toybwr`. Every frozen name and data path of section 3 keeps working for the reference GA, the CPGA (EXT-CPGA-001), the benchmark scripts and the existing tests (AC-2, B-2.1 to B-2.3); 9.4 gives the route and rule for each.
- The split changes no number. It is the first product change of 1.0.0 (5.6), made at M4.10 right after the lock of M4.1, and proven bit-identical against B0.
- Both options are decided (decision #13); section 9.10 keeps the other options as a historical record.

### 9.2 Data files
**Choice: canonical files in `toybwr/data/`; guarded byte-identical copies in `ssga/data/`.** The options and the reasons are in section 2.3: a single copy in `ssga/data/` makes the model depend on the GA folder; symbolic links fail silently on checkouts without link support; pointing the adapter at `toybwr/data/` breaks the frozen `DATA_PATH`, the benchmark scripts' default `--data` and the CPGA's data path. Two copies under a byte-equality test cost the least and keep every path.

| Item | Value or rule |
|---|---|
| Canonical files | `toybwr/data/bwr_toy_data.json`, `bwr_toy_data_560.json`, `bwr_toy_data_764.json`. Data changes are made here first. |
| Copies | `ssga/data/` holds the same three file names, byte-identical. A data change copies the file over in the same commit (only the hot-worth step plans one, 5.6). | *(v7.20: 2.1.0 is the second planned data change; CALC-017 writes the three files and they are copied over in commit A, SPEC-COMP-MC01-FUELLIB 3.7.)* *(v7.24: 2.2.0 is the third; CALC-020 writes the three files and they are copied over in commit L, SPEC-COMP-MC02-LOADINGS 3.6.)*
| `toybwr.DATA_PATH` | absolute path of `toybwr/data/bwr_toy_data.json`, computed from `toybwr/model.py`'s own location |
| `ssga.bwr_toy.DATA_PATH` | absolute path of `ssga/data/bwr_toy_data.json`, computed as today from `ssga/bwr_toy.py`'s location (frozen, unchanged value) |
| `ToyBWR()` with no argument | loads `toybwr.DATA_PATH`, through either name, because one class serves both names and has one default (9.4) |
| `ssga.bwr_toy.model()` | builds `ToyBWR(ssga.bwr_toy.DATA_PATH)` (9.3) |
| `core_data_path(n)` | paths in `toybwr/data/`, through either name |
| Benchmark scripts | RRG's default `--data` (`<root>/ssga/data/bwr_toy_data.json`) and every `--data ssga/data/...` keep working, because the copies exist |
| Guard test | `tests/test_bwr_toy_data_copies.py` (GA side, because it reads `ssga/data/`): for each file name, the bytes of the two files are equal; on a difference it fails with `ssga/data/<name> differs from toybwr/data/<name> (the canonical file): copy toybwr/data/<name> over ssga/data/<name>; data values change only with an approved version (SPEC-TECH-001 5.5)`. From M4.4, it also checks that each of the six files hashes (5.3) to `RELEASED_DATA_SHA256[<name>]`. |
| Regression lock | the GA-side reader checks the data hashes of both folders; the model-side reader checks `toybwr/data/` (7.3) |
| `RELEASED_DATA_SHA256` | one dict, keyed by base name, so it covers both folders; `data_is_released` is True when the hash is one of its values, whatever the folder (5.2) |

What each name reports (`data_path`, `data_sha256`, `version`) is in the 5.2 table. Why no frozen user sees a change: every frozen output of a model (results, attributes of 3.2, the identifier) depends only on the file's content, which is byte-identical in the two folders; the only value that differs is `data_path`, which is new in 1.0.0 and read by no frozen user. RG and the CPGA call `ToyBWR()` and so read the `toybwr/data/` copy from M4.10; M3.5 shows every B0 case bit-identical from both copies.

### 9.3 The adapter `ssga/bwr_toy.py`
Contents, in order:
1. A module docstring that says it is the GA's way in to the `toybwr` model, holds the GA glue, and that rebinding a model name here does not reach the model (9.5).
2. `import json`, `import os`, `import numpy as np` (kept, so every top-level name of v0's module still exists; `os` and `np` are used).
3. Re-exports, as the very objects defined in `toybwr`: `ToyBWR`, `kinf_two_mode`, `build_operator`, `dominance_estimate`, `power_iteration`, `solve_core`, `core_data_path` and the private `_albedo_coeff` from `toybwr.model`; `ToyBWRInputError` from `toybwr.checks`; `MODEL_VERSION`, `RELEASED_DATA_SHA256`, `data_sha256` from `toybwr.version`; `__version__ = MODEL_VERSION`. (Items of 1.0.0 appear when `toybwr` gains them, at M4.3 and M4.4.)
4. `from .problems import Problem` — the relative import stays, so `ssga.bwr_toy.Problem is ssga.problems.Problem`.
5. `DATA_PATH`, the same line as today.
6. The GA glue, unchanged in code except one line: `_MODEL = None`; `model()`, which now builds `ToyBWR(DATA_PATH)` with the adapter's `DATA_PATH` stated explicitly (on v0 it called `ToyBWR()`, whose default was this same path, so the built model is the same); `_f_cost`; `_f_margin`; `make_problems`; `BWR_PROBLEMS = make_problems()`; `register()` with its relative `from . import PROBLEMS`.
7. `main(argv=None)`, an adapter function: `return toybwr.cli.main(argv, default_data=DATA_PATH)`, with the same first docstring line as today's `main` (argparse uses it as the description).
8. `if __name__ == "__main__": sys.exit(main())`.

**Decision on `model()`.** It keeps its own cache in the adapter, built from the adapter's `DATA_PATH`. `toybwr` has no `model()`, no `_MODEL` and no other module-level model. Reasons: the shared model exists for the harness (`_f_cost`, `_f_margin`, `BWR_PROBLEMS`), which is GA glue; and a model package with no global state builds nothing at import. The identity rule that follows: `ssga.bwr_toy.model() is ssga.bwr_toy.model()` in one process; `type(ssga.bwr_toy.model()) is toybwr.ToyBWR`; `ssga.bwr_toy.model().data_path == ssga.bwr_toy.DATA_PATH` (from M4.4); `toybwr` has no `model()` function and no cached model; `toybwr.model` is the submodule `toybwr/model.py` (v5, F-0158: once `toybwr/__init__.py` imports from `.model`, Python binds the submodule as the package attribute, so the test checks that `toybwr.model` is that module, not a function or a model, and that `toybwr` has no `_MODEL`). Code that resets `ssga.bwr_toy._MODEL` (none in the files I read) resets the only cache there is.

**Import-time side effects.**
- `import toybwr`: imports numpy, json, os, hashlib and the `toybwr` modules; builds no model, reads no data file, registers nothing. `RELEASED_DATA_SHA256` is a literal, not computed at import.
- `import ssga.bwr_toy`: imports the `ssga` package (`ssga/__init__.py` imports `problems` and `algorithms`), then `toybwr`, then builds the shared model from `ssga/data/bwr_toy_data.json` for `BWR_PROBLEMS`, exactly as v0 does (3.8). `register()` still runs only when called.

**What the adapter must not do:** hold model code; wrap a model function or class (a wrapper would break identity and add per-call cost, 4.6); copy an object; emit a warning (F-0126 A); read a data file other than through `model()`.

### 9.4 Identity and equality rules: the route of every frozen name and path
`tests/test_bwr_toy_adapter.py` checks every row.

| Name or path (section 3) | Route after the split | Rule |
|---|---|---|
| `ToyBWR` | re-export from `toybwr.model` | `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR` |
| `kinf_two_mode`, `build_operator`, `dominance_estimate`, `power_iteration`, `solve_core` | re-export from `toybwr.model` | each `is` the `toybwr` object of the same name |
| `_albedo_coeff` (private, on v0; V-09 checks it) | re-export from `toybwr.model` | `is toybwr.model._albedo_coeff` |
| `core_data_path`, `data_sha256` | re-export | `is` the `toybwr` object |
| `ToyBWRInputError` | re-export from `toybwr.checks` | `is toybwr.ToyBWRInputError`; subclass of `ValueError` |
| `MODEL_VERSION`, `__version__` | re-export | `ssga.bwr_toy.MODEL_VERSION is toybwr.MODEL_VERSION`; `ssga.bwr_toy.__version__ is toybwr.__version__ is toybwr.MODEL_VERSION` |
| `RELEASED_DATA_SHA256` | re-export | `is toybwr.RELEASED_DATA_SHA256` (one dict; nothing may change it at run time) |
| `DATA_PATH` | the adapter's own | **not identical, by design.** `ssga.bwr_toy.DATA_PATH` keeps its frozen value (`ssga/data/bwr_toy_data.json`); `toybwr.DATA_PATH` is `toybwr/data/bwr_toy_data.json`. Equality rule: same base name, and the two files are byte-identical (9.2). |
| `main` | the adapter's own | **not identical, by design.** `ssga.bwr_toy.main is not toybwr.main`. Same signature as v0, `(argv=None)`. Equality rule: for the same arguments both give byte-identical standard output, the same `model:` line and `error:` lines on standard error, and the same exit code (9.7). |
| `model`, `_MODEL`, `_f_cost`, `_f_margin`, `make_problems`, `BWR_PROBLEMS`, `register` | GA glue, defined only in the adapter | unchanged behaviour (3.1, 3.11); `toybwr` has no `model()` function and no cached model; `toybwr.model` is the submodule `toybwr/model.py` (`inspect.ismodule(toybwr.model)`; v5, F-0158); `hasattr(toybwr, name)` is False for each of the other names (`_MODEL`, `_f_cost`, `_f_margin`, `make_problems`, `BWR_PROBLEMS`, `register`); `_f_cost.__module__ == _f_margin.__module__ == "ssga.bwr_toy"` |
| `Problem` | relative import in the adapter | `ssga.bwr_toy.Problem is ssga.problems.Problem` |
| `json`, `os`, `np` | imports in the adapter | `ssga.bwr_toy.np is numpy`, and so on |
| Attributes, methods and result keys of `ToyBWR` (3.2 to 3.4) | one class | identical by construction; nothing to route |
| Default of `ToyBWR(path=...)` | one class, one default | `inspect.signature(ToyBWR).parameters["path"].default == toybwr.DATA_PATH`. This is the one frozen signature whose default string changes; the file it names is byte-identical to the old one (9.2), so no frozen user sees a change |
| `ssga/data/bwr_toy_data.json`, `_560`, `_764` | guarded copies | byte-equal to `toybwr/data/` (9.2); `ToyBWR(path)` from either copy gives bit-identical results (M3.5) |
| CLI `python -m ssga.bwr_toy` and its options (3.6) | adapter `main` → `toybwr.cli.main` | as `main` above (9.7) |
| Exception type names in the CLI error line | `type(e).__name__` | unchanged: `ToyBWRInputError`, `OSError`, `ValueError`, … (9.7) |

**Completeness rule.** Every top-level name of v0's `ssga/bwr_toy.py` exists in the adapter. I read them from the file: `json`, `os`, `np`, `Problem`, `DATA_PATH`, `kinf_two_mode`, `_albedo_coeff`, `build_operator`, `dominance_estimate`, `power_iteration`, `solve_core`, `ToyBWR`, `_MODEL`, `model`, `_f_cost`, `_f_margin`, `make_problems`, `BWR_PROBLEMS`, `register`, `main`. The adapter test lists them literally.

Names that are not identical, and why: `DATA_PATH` (frozen value must stay `ssga/data`), `main` (frozen default `--data` must stay `ssga/data`). Every other model name is identical.

### 9.5 Rebinding (monkeypatching) rule
**Fact.** The methods of `ToyBWR` call the physics functions as globals of `toybwr/model.py`, and the seam as an attribute of the class, looked up at each call. Which name the model calls depends on the stage (v7.5, F-0279):
- **On the split (M4.10):** `toybwr.model.power_iteration` inside `haling_shape`, `critical_search`, `state_solve`, `evaluate_loading` and `__init__`.
- **After M4.3:** the unchecked core `toybwr.model._power_iteration` at all of these (SPEC-COMP-M4.3-CHECKS 4). Public `power_iteration` checks its inputs (E-E09) and then calls `_power_iteration`; no model method calls the public function.
- **After M4.4:** the five GA-path call sites (8.9) call the seam `self._solve` (2.4). At each call, `_solve` looks the method up in the private table `toybwr.model._SOLVERS` under `self._solver`, which is `"cheb-v0"` (SPEC-COMP-M4.4-STAMP 4.1). Only `solve_core` and the importance solve in `__init__` still call `_power_iteration`.

Rebinding a name on `ssga.bwr_toy`, for example `ssga.bwr_toy.power_iteration = wrapper`, changes only later lookups through `ssga.bwr_toy`; the model never sees it. On v0 the same rebinding did reach the model.

**Uses I checked.**
- `tests/test_bwr_toy.py`, `tests/test_reference_ga.py`, `tests/test_ssga.py`: no rebinding of module names. They call functions through `b.`, and change settings on an instance (`m.ctl[...]`), which works through either name.
- `tests/test_cpga.py` (v7.4, F-0267): no rebinding. The Test Engineer read it at the B0 commit `2de313f9`: no `monkeypatch`, no `setattr`, and no assignment to a name of `ssga.bwr_toy`, to `ToyBWR` or to a model instance. The only model names it uses directly are `ssga.bwr_toy.ToyBWR` (built with the default data path) and `ToyBWR.evaluate_loading` with (1, 60) arrays, both in 3.1, 3.3 and 3.10. Everything else reaches the model through `ssga.cpga`, `ssga.reference_ga` and `ssga.pairlog` (3.7, 3.10).
- `benchmarks/run_bwr_benchmark.py`, `run_benchmark.py`, `run_reference_ga.py`, `analyze.py`: no rebinding; RBB only calls `register()`.
- EXT-CPGA-001: the CPGA reads attributes, calls `evaluate_loading` and `kinf_hot`, and reads result keys. No rebinding is reported.
- CALC-002 (workspace notebook): its worker rebinds `ssga.bwr_toy.power_iteration` and replaces `Ainv_hot` and `Ainv_cold` on an instance. Valid on v0 only (6.10).
- `tests/test_bwr_toy_adapter.py::test_rebinding_through_adapter_does_not_reach_model` (M4.10; v7.5, F-0279). It checks both halves of the rule: a patch where the name is defined reaches the model through `m.haling_shape`, and a rebinding through `ssga.bwr_toy` does not. It keeps its two assertions. The name it patches follows the Fact above, so the Test Engineer changes it in two commits:
  - from the M4.3 checks commit: `toybwr.model._power_iteration`;
  - from the M4.4 seam commit: a name the seam looks up at each call, either the class attribute `toybwr.ToyBWR._solve` or the table entry `toybwr.model._SOLVERS["cheb-v0"]` (SPEC-COMP-M4.4-STAMP 4.5).

  Both done-when lists name it (SPEC-COMP-M4.3-CHECKS 9, SPEC-COMP-M4.4-STAMP 9). Until it changes, the test fails loudly; it hides nothing.

**Rule.**
1. To change or instrument the model, patch where the name is defined: `toybwr.model.<name>`, a class attribute of `ToyBWR` (one class, so a patch there reaches both names), or an instance attribute.
2. No test, notebook or tool may rebind a model name through `ssga.bwr_toy` and expect the model to see it. The adapter's docstring and the user guide (M4.8) say so.
3. Instance attributes (`m.ctl`, `m.lim`, `m.Ainv_hot`, …) behave as before through either name.
4. Shared module-level objects (`RELEASED_DATA_SHA256`) are not changed at run time.

### 9.6 Pickling and processes
- `ToyBWR.__module__` changes from `ssga.bwr_toy` to `toybwr.model`; `ToyBWRInputError.__module__` is `toybwr.checks`. Pickle records a class by module and qualified name. A `ToyBWR` pickled from 1.0.0 on names `toybwr.model.ToyBWR` and loads wherever `toybwr` is importable (wherever `ssga` is, in this repository). One pickled on v0 names `ssga.bwr_toy.ToyBWR` and still loads, because the adapter's attribute is the same class. So `toybwr.model` and `toybwr.checks` are stable module paths: a later rename must leave an alias.
- `_f_cost` and `_f_margin` keep their module (`ssga.bwr_toy`) and names, so a `Problem` pickled by reference loads as today; loading imports `ssga.bwr_toy`, which builds the shared model at import, as today.
- What crosses a process boundary in the code I read (3.11): RB passes names and numbers to its pool workers, and each worker finds the problem in its own `ssga.PROBLEMS`, filled by RBB's import-time `register()`; RRG passes `(seed, Namespace)` and builds its own model in the worker. Neither pickles a `ToyBWR` or a `Problem`. The D-0007 assignment expected `Problem` objects to be pickled; I did not find that in the code, and the rules above hold either way.
- An exception raised in a worker is pickled back to the parent; `ToyBWRInputError(message)` loads in the parent as the same class, with its message.
- M3.5 checks: RBB `run` with pool workers under the default start method and under `spawn`; RRG with two seeds and two workers; pickle round trips of a `ToyBWR` instance, of `BWR_PROBLEMS["BWR-cost"]` and of a `ToyBWRInputError`.

### 9.7 Command lines
| Command | What runs | Default `--data` |
|---|---|---|
| `python -m toybwr` | `toybwr/__main__.py` → `toybwr.cli.main()` | `toybwr.DATA_PATH` |
| `python -m ssga.bwr_toy` | `ssga/bwr_toy.py` as `__main__` (it imports the `ssga` package and builds the shared model at import, as on v0) → `ssga.bwr_toy.main()` → `toybwr.cli.main(argv, default_data=ssga.bwr_toy.DATA_PATH)` | `ssga.bwr_toy.DATA_PATH` (frozen, 3.6) |

Both run the same parser and the same code: the same options (3.6), the table on standard output byte-identical, `model: <identifier>` on standard error before the table, errors as `error: <ExceptionType>: <message>` on standard error, exit codes 0 and 2. The exception type in the error line is `type(e).__name__`, the class name without its module, so the move to `toybwr` does not change it. The two defaults are byte-identical files, so the two commands print the same table and identifier with no `--data` too. argparse's program name comes from `sys.argv[0]`, so the usage lines of `python -m ssga.bwr_toy` stay as today; `toybwr.cli.main` passes `prog="python -m toybwr"` when it runs for `toybwr`. Usage text is not frozen. *(v7.22, F-0490)* So for an argparse error (an option clash, a missing option value) the two commands' standard error differs by the program name: `python -m ssga.bwr_toy` names itself `bwr_toy.py`, `python -m toybwr` names itself `python -m toybwr`, in the usage line and in argparse's `<prog>: error: ...` line. This is so at 2.0.0 too. Wherever the two commands' standard error is compared (the adapter test below; TEST-PLAN-MC01 MC-5, "the same stderr"), the usage lines are not compared, and argparse's error line is compared after its `<prog>: ` prefix; the `model:` line, the model's `error: <ExceptionType>: <message>` line and the exit code must be equal byte for byte.

The adapter test runs both commands with: `--random 5 --seed 0` and `--data` pointing at each file in each folder; with no `--data`; `--version`; `--reference`; and a missing `--data` file. Standard output must be byte-identical between the two commands and equal to the B0 CLI text where B0 has it; the `model:` line, the `error:` line and the exit code must be equal.

### 9.8 Import-isolation test (AC-15)
`toybwr` must not import `ssga`, directly or indirectly. Four checks; the first three are in `toybwr/tests/test_isolation.py`, so they travel with the model:
1. **Fresh process.** A subprocess whose `PYTHONPATH` is the parent folder of `toybwr` (in this repository that folder also holds `ssga`, so `ssga` is importable, on purpose) runs: `import toybwr`; build `ToyBWR(core_data_path(n))` for 240, 560 and 764; `evaluate_patterns(decode(default_rng(0).random((2, n_cand))))` on each; `solve_core` on a small map; then prints every name in `sys.modules` that is `ssga` or starts with `ssga.`. Pass: none.
2. **Command line.** `python -X importtime -m toybwr --version` and `python -X importtime -m toybwr --random 1 --seed 0` in fresh processes: exit code 0, and the import log on standard error names no module `ssga` or `ssga.*`.
3. **Static scan.** Parse every `.py` file under `toybwr/` (tests included) with `ast`. Fail, naming the file and line, on: any `import ssga…` or `from ssga…`; any relative import whose level climbs above `toybwr`; any call of `importlib.import_module` or `__import__` with a string that starts with `ssga`; and any string literal containing `ssga` outside `toybwr/tests/conftest.py` and `toybwr/tests/test_isolation.py` (which name it to block it and to scan for it). The last rule also catches a path into `ssga/data/`.
4. **Blocked run.** Every `toybwr` test runs with `ssga` unimportable (the `conftest.py` finder of 10.1), and `tests/test_toybwr_suite.py` runs that suite in its own process as part of `python -m pytest tests`.

### 9.9 Riskiest assumption and its prototype (M3.5)
**Riskiest assumption:** that moving the code and data changes no number and breaks no caller, through module identity, the default data path, the cached model, rebinding of module names, pickling in pool workers, or a drifting data copy (PLAN-MS-001 risk R8).

M3.5 tests it on a `git archive` export of main in `build/prototypes/split/` (nothing written to the repository; F-0112 item 1), with the split of this section applied:
- the three existing test files pass unchanged;
- every B0 case (7.1) is **bit-identical** (`np.array_equal` on every array, identical CLI bytes) through `ssga.bwr_toy` and through `toybwr`, from both data folders. Bit-identity, not the lock tolerance, is the criterion, because the code moves without change;
- the adapter, data-copy and isolation tests of 9.2, 9.4 and 9.8 pass;
- both command lines give byte-identical output (9.7);
- RBB `run` with pool workers (default start method and `spawn`), RRG with two seeds on two workers, and the CPGA branch's calls (from an export of claude/project-thread-iijlec) run unchanged, with short settings;
- the pickle round trips of 9.6 work;
- the `toybwr` tests pass with `ssga` not importable.

(v7.4) The M3.5 prototype met every item above. The component note `01-spec/components/package-split.md` (SPEC-COMP-M4.10-SPLIT) gives the M4.10 build its file list, adapter contents and test list from the prototype, and says how `split.patch` meets the M4.1 lock commit on the team branch.

### 9.10 Options not taken (historical)
Pete chose F-0125 option A (the folder `toybwr/` in this repository, name `toybwr`) and F-0126 option A (a permanent adapter with no warnings) at the M2 gate (decision #13). The text below is kept only as the record of what the other options would have changed. Option B of F-0125 remains a later step; 9.12 says what it would add.

**F-0125 (where the model lives, and its name).**
- *Another name than `toybwr`:* the new name replaces `toybwr` in sections 2.1, 3, 5.2, 7, 9, 10 and 12. Nothing else changes; the identifier prefix `bwr-toy` stays (5.1).
- *Option B (its own install file now):* add an install file that builds only the model package, so it can be installed with pip on its own. The import name, the package layout, the adapter, the identity rules, the data guard and the tests stay. The `conftest.py` path rule still serves a checkout without installation. A test checks that the install file's version equals `MODEL_VERSION`. The M4.10 component spec places the file and says how `requirements.txt` refers to it.
- *Option C (its own repository now):* `toybwr` leaves this repository, and the GA repository depends on a pinned release of it. The adapter is unchanged, except that `toybwr` comes from the installed package. The data guard compares `ssga/data/` with the installed package's data files. The baselines, the adversarial set and the two generator scripts move with the model, and the GA-side lock reads the baseline from the installed package. Delivery becomes two pull requests, which changes the brief's delivery constraint (Pete's call). M3.5 and M4.10 grow, and I would revise this section.

**F-0126 (the future of `ssga.bwr_toy`).**
- *Option B (deprecate the model names):* the adapter keeps every name but warns (`DeprecationWarning`) on first use of a model name, through a module `__getattr__` (PEP 562) that returns the same objects, so the identity rules still hold. The GA glue moves to a new GA-side module (for example `ssga/bwr_problems.py`), and the adapter re-exports it. The reference GA, the CPGA, the benchmark scripts and the existing tests keep working but show warnings; B-2.3 still holds unless a test treats warnings as errors. The CPGA changes its imports before the removal version. The adapter test's "no warning" check (10.2) is replaced by a check that each warning names the replacement.
- *Option C (`ssga.bwr_toy` stays the main documented name):* no code change; only the M4.8 documents change: the user guide documents `ssga.bwr_toy` first and `toybwr` for use outside the GA. The manual stays GA-agnostic and describes `toybwr` (B-11.3).

### 9.11 Optimizer-neutral review of `toybwr` (decision #12 (3); B-12.10, B-12.11)
Decision #12 (3): `toybwr` is for any optimizer, not only GAs (Pete names annealing as an example). I reviewed the planned public interface (3.1 to 3.6 as reached through `toybwr`), today's docstrings in `ssga/bwr_toy.py` lines 1 to 611 (the code that moves, 2.1), the result keys and the command-line text for GA-only assumptions: GA words (population, genome, fitness, generation), GA state or caches, and any assumption of generational batches. Rule for the M4 build: **new names, docstrings and messages are neutral; frozen names stay as they are, through the adapter (AC-2).**

| Item | Finding | Decision |
|---|---|---|
| Module docstring of today's `ssga/bwr_toy.py` | "Toy BWR core-loading problem for the SSGA harness", "vectorized over a GA population", and the harness paragraph on `evaluate` returning (c, s, cv) | `toybwr/model.py` gets a neutral docstring: "toy BWR core model ... vectorised over a batch of loadings"; the harness paragraph moves to the adapter (12, as v3). The wrong fuel-type list (A, B, C, thrice-burned) is F-0024's fix |
| `ToyBWR.decode`, `encode`, `reference_keys` | Random keys come from the GA literature (Bean 1994), but the encoding is a plain map from a real vector in [0, 1]^n_cand to a loading, usable by any optimizer that searches a continuous space; an optimizer on discrete loadings can call `evaluate_patterns` or `evaluate_loading` directly | Names frozen. Docstrings and the user guide describe them as "an encoding of a loading as a real vector, for optimizers that search a continuous space" |
| `evaluate_patterns`, `evaluate_loading`, and "P" in docstrings | Neutral names. Today's docstrings say "patterns" and "P" without "population" | Docstrings define P as "the number of loadings in the batch, 1 or more"; "population" does not appear in `toybwr` docstrings or messages |
| Result keys (3.4), including the new `model_version`, `n_solve_unconverged`, `search_converged` | Physics and diagnostic quantities; `shortfall`, `violations` and `cv` are defined from the physics and limits (8.7), not from a GA | No change |
| GA state or caches | None in the model code: the shared `model()`, `_MODEL`, the problems and `register` are GA glue and stay in the adapter (9.3); the reference GA's genome cache is in `ssga/reference_ga.py` | `toybwr` keeps no state between calls and builds nothing at import (3.8, 9.3) |
| Generational batches | The only batch assumption is the batch-wide stopping test (F-0021). Performance is tuned for batches but nothing requires one | Batch dependence is measured and either removed or documented (2.5, 6.9) |
| Command line (`python -m toybwr`) | Text and options are neutral ("random-key vectors", "pattern" in the frozen table header) | No change; the header stays byte-identical (3.6) |
| Objective scalars `_f_cost`, `_f_margin` | GA glue; each is three result keys of one evaluation | Not exposed by `toybwr` (reasons in 2.3). The user guide's section "Using the results in an optimizer" shows that BWR-cost is (`shortfall`, `cost`, `cv`) and BWR-margin (`shortfall`, `pbpr`, `cv`) of `evaluate_patterns(decode(X))`, and that a scalar for an annealer or a weighted sum is the optimizer's own choice. `tests/test_bwr_toy_adapter.py` asserts `_f_cost(X)` and `_f_margin(X)` equal those keys bit for bit (10.2) |
| One-loading evaluation | `evaluate_loading` and `evaluate_patterns` accept (1, n) and, with F-0022 A, 1D input; `decode` too. It is deterministic (B-1.8). Alone and in-batch numbers differ by the batch dependence that CALC-012 reports (6.9), or by round-off if per-loading convergence is adopted (2.5) | First-class path. P = 1 stays in every timing grid (11.2, 11.3). CALC-002 item 1 shows its cost per loading: 27 ms against 2.5 ms at P = 75 (240 core), 91 against 19 ms (560), 135 against 38 ms (764), so an optimizer that scores one loading at a time pays about 4 to 11 times more per loading; M3.3 reports the P = 1 speed-up beside the headline (11.3). Whether P = 1 also gets a no-slowdown bar is Pete's choice (F-0135). Moot for M3 (v6.3): under decision #14 there is no faster method to select, so a P = 1 bar cannot change the selection (14.1) |
| Version identifier | Neutral (5.1); reachable from a model, a result and the command line (5.7) | Nothing to add (5.7) |
| Optimizer features | — | None added: no move generators, neighbourhoods, annealer or population tools. The manual describes `toybwr` for any optimizer, with the GA as one use (B-11.3) |

M3.5 checks this table on the split prototype; M4.10 applies it.

### 9.12 Packaging ready for later reuse (decision #12 (3), F-0125 A)
**What already makes the folder liftable** (copy `toybwr/` into another repository and it works):
1. It imports nothing from `ssga`, and a test proves it (9.8).
2. Its data files are inside it (`toybwr/data/`), with `toybwr.DATA_PATH` and `core_data_path` computed from its own location (9.2).
3. Its tests are inside it, find the package from any working directory with no install file, and run with `ssga` blocked (10.1).
4. Its regression baselines, the adversarial set and the batch set are inside it (`toybwr/tests/data/`, 6.6, 6.9, 7.6).
5. It has its own command line (`python -m toybwr`, 9.7).
6. Its module paths (`toybwr.model`, `toybwr.checks`) are stable, so pickles have a fixed address (9.6).
7. The identifier prefix `bwr-toy` does not depend on the package or repository name (5.1).
8. It needs only numpy and scipy (B-0.3).

**What it does not yet carry**, and what a move would need: the manual lives in `docs/bwr-toy/manual/`; the two generator scripts (`tests/make_bwr_regression_baseline.py`, `tests/make_bwr_adversarial_set.py`) live on the GA side, because they must run on v0 and the regression generator records the GA problem triples; and the calculation notebooks live in the workspace.

**What F-0125 option B would add later** (not now; Pete chose A): a `pyproject.toml` that builds only `toybwr`, with its version read from `toybwr.version.MODEL_VERSION`, dependencies numpy and scipy, the `data/*.json` files as package data, and an optional console script `toybwr = toybwr.cli:main`; a test that the install file's version equals `MODEL_VERSION`; a model-only baseline generator inside `toybwr/` (the GA triples left to the GA side); and, if the package is to be installed as a zip, data access through `importlib.resources` instead of paths from `__file__`. None of this changes a name, a number or the adapter.

## 10. Test suite outline (AC-5, AC-15)

The Test Engineer owns the test plan; this is the structure the spec needs.

### 10.1 Model side: `toybwr/tests/` (imports only `toybwr`)
- `__init__.py`, and `conftest.py`, which:
  1. puts the parent folder of the `toybwr` folder first on `sys.path`, so the tests find the package with no install file and from any working directory (the same pattern as the existing tests' `sys.path.insert`);
  2. installs a `sys.meta_path` finder that raises `ModuleNotFoundError` for `ssga` and every `ssga.*` module, so the GA code cannot be imported during the model tests;
  3. stops the run with `pytest.exit("toybwr tests must run in their own process (ssga is already imported): python -m pytest toybwr/tests")` if any `ssga` module is already in `sys.modules` when it loads, because a module already imported cannot be blocked.
- `test_physics.py`: V-01 to V-09 at m ≤ 4, V-11, a fast V-13 (including the seam on a fast subset of the stored adversarial set) and V-14 (a). The fast subset is the list CALC-006 records per model version, stored in the test beside `V13_MAP_RECORD` (6.6.1; v7.9).
- `test_batch_dependence.py`: the fast CALC-012 subset of 6.9 item 6 (V-14 (b)).
- `test_cycle.py`: critical search, depletion, cycle length, thermal limit, SDM, symmetry, determinism.
- `test_errors.py`: every rule of section 4 with its message.
- `test_version.py`: section 5 through `toybwr`; the identifier and `MODEL_VERSION` parse under the grammar of 5.1; `RELEASED_DATA_SHA256` matches the files in `toybwr/data/`; each baseline file of 7.6 exists and its metadata names the version and decision; the reader picks the baseline of the running version (7.6).
- `test_data_files.py`: every shipped file has a `label` for every fuel type (3.5, 3.10); shipped files pass every load rule (4.2).
- `test_regression.py`: the model-side reader of 7.3.
- `test_isolation.py`: checks 1 to 3 of 9.8.
- `test_cli.py`: `python -m toybwr` options, errors and exit codes (3.6, 4.4).
- `data/`: the baselines (7.6), the adversarial set (6.6) and the batch set (6.9).
- Run alone: `python -m pytest toybwr/tests`.

### 10.2 GA side: `tests/`
- Unchanged, and passing in every model version: `test_bwr_toy.py`, `test_reference_ga.py`, `test_ssga.py` and `test_cpga.py` (B-2.3, "All existing tests"; for `test_cpga.py` also B-0.5, because the CPGA uses the model). `test_cpga.py` tests the CPGA; it is in the B0 commit `2de313f9` (F-0260, v7.3). Each file's runtime budget is in SPEC-COMP-M4.1-LOCK 4.2.
- `test_bwr_toy_regression.py` (M4.1): the GA-side reader of 7.3, through `ssga.bwr_toy`; valid before and after the split.
- `test_bwr_toy_adapter.py` (M4.10): every row of 9.4, the completeness list, the `model()` rule (9.3), the command-line equivalence of 9.7, and, in a fresh process, that `import ssga.bwr_toy` and a use of each re-exported name raise no warning (F-0126 A). Also (9.11): `_f_cost(X)` and `_f_margin(X)` equal (`shortfall`, `cost`, `cv`) and (`shortfall`, `pbpr`, `cv`) of `toybwr.ToyBWR(ssga.bwr_toy.DATA_PATH).evaluate_patterns(decode(X))` bit for bit; and from M4.4 each BWR `Problem` has `model_version == model().version` (3.11).
- `test_saved_results_stamp.py` (M4.4): the stamp in saved GA results (5.7).
- `test_bwr_toy_data_copies.py` (M4.10): the guard of 9.2.
- `test_toybwr_suite.py` (M4.10): runs `python -m pytest -q toybwr/tests` in a fresh subprocess from the repository root, asserts exit code 0, and shows the tail of its output on failure. This is how `python -m pytest tests` keeps running the whole suite (B-5.1).
- Generator scripts, not collected by pytest: `make_bwr_regression_baseline.py` (7.3) and `make_bwr_adversarial_set.py` (6.6). The batch set of 6.9 is written by CALC-012, not by a script. They stay on the GA side because they must run unchanged on main, where only `ssga.bwr_toy` exists.
- Integration (M4.9): the reference GA, the benchmark scripts and the CPGA usage of EXT-CPGA-001 (shim test), through `ssga.bwr_toy`.

### 10.3 The regression design stays valid
- B0 is generated once, on main, by a script that uses only names main has (7.3); the hardened branch keeps every one of those names in the adapter, so the same script still runs there.
- The baseline files live in `toybwr/tests/data/` from M4.1 on and never move. The GA-side reader (M4.1) reads them before and after the split; the model-side reader (M4.10) reads the same files and shows the same numbers come from `toybwr` without the GA code.
- The lock is in place before any product change (M4.1); M4.10 must pass it and, in its review, the bit-identity check of M3.5 (9.9).

### 10.4 Runtime
- Whole suite ≤ 5 minutes on one laptop core, target 3 (B-5.1). The model suite runs once, inside `test_toybwr_suite.py`; it is not also collected in the GA process.
- The two lock readers each evaluate the cases of 7.1 once. From CALC-002's one-cycle medians I estimate a few seconds per reader (240 core, 21 loadings, six control variants, about 0.06 s each; 560 and 764, 11 loadings, about 0.3 s and 0.5 s), plus about 1 s per command-line subprocess. This is an estimate; the Test Engineer measures it.
- Long checks (m = 8, the adversarial search, timing) stay in the notebooks.
- Removed from v2: `tests/test_toybwr_alias.py` (there is no alias). v2's planned `tests/test_bwr_toy_physics.py`, `_cycle.py`, `_errors.py` and `_version.py` are now the model-side files of 10.1.

## 11. Performance evidence (AC-9)

AC-9 has two parts (B-10.1 to B-10.8): a speed-up goal for the solve method (M3.3, sections 11.3 to 11.5), and a 10% budget for the other hardening work (CALC-004, section 11.2). Both are measured under the same rules (11.1). Section 11.6 gives the basis of every number in this section; root-cause review RCR-001 explains why v2 of this section had to be fixed three times.

### 11.1 Common timing rules (F-0060, F-0061, F-0120; paired in v4, decision #13)
**Scope.** These rules apply to every judged timing: CALC-004 (11.2; in M4, windows WT-b, WT-d and WT-h), CALC-007 (11.3), the per-loading convergence cost of M3.6 (11.7; v7.2: the M4.11 re-time and windows WT-m and WT-n are removed, decision #16), the speed-up section of CALC-014 (M4.12, 7.7; v6.1, F-0204; v7.1: not made, because no solver step landed, so WT-z is not run, F-0251 item 5), and the timing calibration CALC-011 (rule 8). (v7: there is no M4.6 re-timing, because no solver step lands; 5.6.) Each notebook's own entry points, populations and cycles are stated in its own subsection; nothing here sets them.

1. **One BLAS thread.** `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` and `MKL_NUM_THREADS` = 1, set in the environment of a fresh Python process before numpy is imported (as CALC-002 does with one subprocess per configuration). The process records the thread count OpenBLAS actually uses; a run with the wrong count is void. This matches how RRG and RBB run.
2. **Paired timing (v4, decision #13; replaces v3's separate blocks).** For each configuration, the reference (R: v0, or the version a step replaces) and the candidate (C) each run in their own fresh worker process with one BLAS thread (rule 1), held open for the configuration. The parent drives them one call at a time, so only one ever runs:
   - one untimed warm-up in each worker. The worker that was started first also warms up first; rule 2c alternates which one that is (v6, F-0186). (v4 to v5.1 said "R first, then C".)
   - then **pairs**: in pair i, both run one timed call back to back; R goes first in odd pairs and C first in even pairs. Each call runs after `gc.collect()`, with `time.perf_counter` around the timed call only (model and `Layout` builds excluded; they are reported as setup cost);
   - pair i gives the speed-up ratio r_i = t_R,i / t_C,i (for a cost judgement, 11.2 and 11.7, the cost ratio c_i = t_C,i / t_R,i = 1 / r_i);
   - pairs continue until **both** at least **7** pairs are done **and** R's timed calls add up to at least **10 s** (so about 54 pairs at the headline case). In a threshold-judged configuration a series also runs at least its n_s pairs (rule 2b). It stops when both its n_s and this rule are met (v6);
   - **per series:** the median of the ratios. **Spread stated:** the 25th and 75th percentiles of the ratios (Q1, Q3, `numpy.percentile` default) and IQR / median of the ratios.
   - **judged number (v5.1, F-0177):** a judged configuration runs several such series, each in its own fresh pair of worker processes (rule 2c). The judged number is M, the mean of the series medians, and the interval judged against thresholds is M ± 2 × SE, both defined in 11.6.1. (v5 judged one series on median ± 2 × RSE; that interval misses the per-process-pair offset that F-0177 measured.)
   - The report also gives, per version, n, the median, Q1, Q3, IQR / median, min, max and range / median of its own times, as v3 did.
   - With several candidates in one timing window (rule 2c), each candidate gets its own paired series against its own fresh R worker. The candidates run in the same order in every configuration.
2a. **Paired-rule values (confirmed in v6 from CALC-011 v1 to v3; T-M3.3-18).** The A/A paired runs of CALC-011 measure the noise of a ratio. Each runs v0 against an identical second v0 export, as above. There are three samples: S1, the v1 grid; S2, QA's WT-Q rerun; and S3, the rule-2c run of v3, with spawn order and export path alternated. QA-RERUN-CALC-011 (v2 addendum) reproduced every number below exactly from the raw times. I confirm each value that v4 to v5.1 left provisional:
   - **The pair floor (7) and the minimum R time (10 s) of rule 2: confirmed,** as each series' own stopping rule. The counts of rule 2b were planned on them (CALC-011 "option A"). Precision is now set by k and n_s, not by these two numbers.
   - **The stability limit on the ratios (rule 3), IQR / median ≤ 0.25: confirmed.** In CALC-011 v1, 0 of the 24 configurations were flagged after reruns. In S3, 1 of 40 series was above the limit (26.3%, a headline series). Under rule 2c the limit applies to each series.
   - **The A/A acceptance (v5.1, F-0177): confirmed.** The pooled A/A position bias b̂ of 11.6.1 (8) must lie within 2 × its standard error of 0, at the headline and at 560 / P = 64. It passes in S1 + S2 (pooled b̂ = +0.0072, SE 0.0058; headline +0.020, SE 0.021; 560 / P = 64 −0.006, SE 0.022). It also passes in S3, where order and path alternate (headline −0.011, SE 0.014; 560 / P = 64 −0.011, SE 0.016; all 40 series −0.006, SE 0.007). Pooled over S1 to S3, b̂ = +0.0018. This tests for a bias between the two worker positions, not for chance. If a later A/A run fails it, the protocol has a position bias, and the Engineer reports to the Team Lead and me before any candidate is judged. v4's "median within 1.00 ± 0.02 and IQR band containing 1.00" stays withdrawn: QA's rerun failed it on chance alone.
   - **Resolution.** A judged reading resolves only a difference larger than its 2 × SE (11.6.1 (5)). The A/A band half-width δ (0.144 at the headline in CALC-011 v1) and one series' 2 × RSE are still reported, for information only.
   - **History (F-0157).** v4 judged the band conditions on the pair-ratio IQR band. CALC-011 v1 found δ = 0.144 at the headline, against gaps of 0.10 and 0.05. The Team Lead therefore ruled (D-0009, F-0157 option 1) that the band conditions of 11.2, 11.3 (a) and (b) and 11.7 are judged on the median's two-standard-error interval. v5.1 made that interval M ± 2 × SE over series (F-0177).
2b. **Series count and pairs per series, per judged configuration (v5, F-0157; v5.1, F-0177; numbers set in v6).** Each threshold-judged configuration runs k series of at least n_s pairs each (rule 2c). k and n_s are chosen so that its 2 × SE (11.6.1 (3), (9)) is below the gap g it must resolve. The per-series term σ_p does not shrink with more pairs in one series, so the gap sets a least series count, k > (2 × σ_p / g)², whatever n_s is. **Every threshold-judged configuration runs at least 3 series** (F-0181, Team Lead's ruling), so that the χ² check of 11.6.1 (10) always runs. Each series also meets rule 2's own stopping rule (at least 7 pairs and at least 10 s of R's timed calls; the 10 s is on the reference side, F-0156). The gaps are (11.6.1 (6)):
   - **0.10** for the 1.1x bar (11.3 (a)) and for the 1.10 budget of 11.2 (F-0161, confirmed by the Team Lead in D-0010);
   - **0.05** for the 5% cost limit (11.7), for the 0.95 threshold of 11.3 (b), and for the 1.0 threshold of 11.3 (b) at P = 75 (F-0161, confirmed).

   **The counts.** They come from CALC-011 v3 (S3 step 5 and v3 Conclusions item 6), with σ_p = 0.0372 and σ_c = 0 pooled over S1 to S3 (11.6.1 (7)). The planning inputs are from S1 to S3, using rule 2's own floor ("option A"). The time is for all k series of one candidate's comparison, at A/A call times. The planned 2 × SE is at those call times.

   | Judged configuration (core / P / cycles) | Rule and threshold | Gap | k × n_s | Time, all k series | Planned 2 × SE |
   |---|---|---|---|---|---|
   | 240 / 75 / 1 (headline) | 11.3 (a), 1.1x bar | 0.10 | 3 × 65 | 65 s | 5.44% |
   | 240 / 75 / 1, the 11.7 series (items 1 and 2) | 11.7, 1.05 | 0.05 | 4 × 65 | 86 s | 4.71% |
   | 560 / 16 / 1 | 11.3 (b), 0.95 | 0.05 | 5 × 34 | 109 s | 4.77% |
   | 560 / 64 / 1 | 11.3 (b), 0.95 | 0.05 | 5 × 13 | 140 s | 4.99% |
   | 560 / 75 / 1 | 11.3 (b), 1.0 | 0.05 | 4 × 9 | 98 s | 4.62% |
   | 560 / 256 / 1 | 11.3 (b), 0.95 | 0.05 | 3 × 7 | 171 s | 4.62% |
   | 764 / 16 / 1 | 11.3 (b), 0.95 | 0.05 | 4 × 21 | 103 s | 4.99% |
   | 764 / 64 / 1 | 11.3 (b), 0.95 | 0.05 | 4 × 9 | 155 s | 4.94% |
   | 764 / 75 / 1 | 11.3 (b), 1.0 | 0.05 | 3 × 9 | 136 s | 4.93% |
   | 764 / 256 / 1 | 11.3 (b), 0.95 | 0.05 | 3 × 9 | 418 s | 4.94% |
   | 560 / 16 / 8 | 11.3 (b), 0.95 | 0.05 | 5 × 8 | 211 s | 4.92% |
   | 764 / 16 / 8 | 11.3 (b), 0.95 | 0.05 | 4 × 7 | 278 s | 4.92% |

   At every row this is the larger of the two variance models' designs of v6. The Team Lead ruled case (i) (D-0011, F-0190; 11.6.1 (7)). Its σ_c = 0 model gives the same rows, except 3 × 8 at 764 / 75 / 1, which is smaller, so I keep 3 × 9 there (v6.1). The other 13 configurations of the 24 in the 11.3 grid are reported but not judged against a threshold, and they run one series each.

   *M3 use (v7, F-0241).* M3 used only the two headline rows. The headline row (3 × 65) served L4 in the reduced WT-2. The 11.7 row (4 × 65) served Lv in WT-P and the name-offset A/A run in WT-AA. The 560 and 764 rows of 11.3 (b) were not run: D-0013's reduced WT-2 judged no rule (b) configuration, and no candidate proceeds (11.5). They stay as the design for any later solver candidate.

   **Configurations that CALC-011 did not measure (F-0179, option 1 with a floor; Team Lead's ruling, D-0010).** These are CALC-004's judged rows (11.2) and the M4 re-times within the scope of 11.1, CALC-014's speed-up section included. The optional long-run cell of 11.3 is no longer judged (v6.1, F-0199), so it runs one series per configuration and needs no count. Such a configuration takes its within-series term q_r from the nearest measured CALC-011 configuration. That is the one with the same core and P where one exists, and otherwise the one **on the same core** with the nearest R median (v6.1, F-0204). The unmeasured configuration's own R median, for this search, is CALC-002's one-thread median at that configuration, or, where CALC-002 did not time it, its estimate from CALC-002's per-loading cost (as 11.2 does for P = 10, 100 and 300). It uses the pooled between-series term of 11.6.1 (7) and at least 3 series where a threshold is judged. Its notebook computes k and n_s by 11.6.1 (9) before it times, and states which configuration it borrowed q_r from. The M3.6 item 2 series of 11.7 take the headline values (4 × 65). If a configuration's own series then fail the χ² check, 11.6.1 (10) applies as for any other configuration.

   **Budget.** The extra series multiply the cost of each judged configuration. 11.3 restates the budget (2292 s per candidate; historical for M3, v7). If a window cannot reach a configuration's k, the notebook states its resolving power (2 × SE), and the Team Lead decides.
2c. **Series of fresh worker pairs (v5.1, F-0177; export slots and windows in v6).** The sampling unit of a judged timing is the **series**: one fresh R worker and one fresh C worker, started for that series only, one untimed warm-up each, then pairs under rule 2. A series is closed when it stops, and its two processes exit. Then the next series starts with two new processes.
   - **Why.** In both recorded A/A runs (CALC-011 v1 and QA's WT-Q rerun), 7 of the 28 series have a median more than 2 × RSE from 1, where about 1.4 are expected. Medians reach about 1.11, and the standard deviation of (median − 1) / RSE is 3.2 and 1.9 against 1 expected. The two exports are byte-identical and one worker ran both sides, so this cannot be a real effect. Each pair of worker processes carries its own offset, fixed for its life. Pairing cancels drift in time, but not a difference between two process instances. Within-series RSE does not see it. Only fresh process pairs sample it, so it can be measured and averaged down.
   - **Spawn order (v6, F-0186).** Series alternate which of R and C is started first. The worker started first is also loaded and warmed up first. The timing worker must offer this. F-0186 asks the Engineer for it, because the worker of CALC-011 v1 always starts R first.
   - **Export slots (v6, F-0187 option 1; copies in v6.2, F-0208 item 2).** Every version timed in a window (v0 and each candidate) is copied twice, into two slot folders at the same depth. A version that is a commit is exported twice by `git archive`. A version that is not a commit (a workspace export with patches, such as the D-0009 candidates and the D-0012 lean exports) cannot be made by `git archive`, so each slot holds a **hash-checked byte copy** of its workspace export: the SHA-256 of every file is recorded in the source and in both slots, with no mismatch allowed, and before every session the worker checks that the two slot trees are identical. Either way the two slots hold byte-identical copies at equal depth. The slots are, for example `build/prototypes/solver/slot-a/<name>` and `build/prototypes/solver/slot-b/<name>`. **The slot folders have names of equal length, and every version folder in a window has a name of the same length, the same in both slots** (v6.1; it was "where practical" in v6). The cause of the offset is unknown, so I remove every difference I can; a name that cannot meet this is reported to the Team Lead before the window opens. In each series, R and C run from different slots, and they swap slots from series to series. Spawn order and slot are crossed in a fixed cycle of four series: (R first, R in slot a), (C first, R in slot b), (C first, R in slot a), (R first, R in slot b), and then the cycle repeats.
     - *Why.* CALC-011 v3 found an offset tied to the export folder, and its size depends on the configuration. At 560 / P = 16, v0's code ran about 7% faster from `v0` than from `v0-aa` (path effect −0.147, SE 0.025; path × configuration interaction p = 0.0005). S1 and S2, where R always ran from `v0`, show the same sign there. In S3, swapping the two folders between R and C cancelled the offset in the mean (configuration effect p = 0.949). That was an A/A run: R and C were the same code, so each folder was used by both sides. In a candidate's timing that is not so: v0 always runs from v0's folders and the candidate from its own. Without slots a folder offset would bias M, and the χ² check could not see it, because every series would share it.
     - *What slots achieve (restated in v6.1; F-0187 as reopened by the Engineer).* Write a version's folder offset as f + g + h: f is tied to the slot folder and is common to every version in that slot; g is tied to the version's own folder name and is the same in both slots; h is specific to one folder (one version in one slot). R and C never share a folder.
       - **f is cancelled.** It enters the series with alternating sign. With k even it cancels in M. With k odd, one unbalanced series leaves at most |D| / (2k) in M, where D is the slot difference of 11.6.1 (12). D shows f.
       - **h is only averaged.** M carries the mean of R's and C's h over the two slots; the part that differs between slots shows in D and adds scatter that the χ² check of 11.6.1 (10) can see.
       - **g is not removed.** The difference g(R) − g(C) is the same in every series, so it stays in M, and neither D nor the χ² check can see it. The equal-length rule above removes one known difference between names; it does not bound g. The Team Lead ruled that g is bounded by a short A/A run (F-0210 option 1, D-0011). In D-0013 he reduced its scope to the headline only, in window WT-AA before WT-P's judged series (v6.3; next items).
       - **Bound on g (entered in v7; F-0210, scope reduced in v6.3).** **|g| ≤ 0.055 (0.0547) at the headline (240 / P = 75 / 1 cycle), from the WT-AA name-offset A/A run of D-0013** (CALC-007 v4). That run gave M = 0.9854, SE = 0.0200 and M ± 2 × SE = [0.9453, 1.0254], so the bound is |M − 1| + 2 × SE = 0.0146 + 0.0400. The bound is stated beside the interval of the 11.7 item 1 reading. Every other judged reading carries an unmeasured g, and says so. (v6.2 also asked for a bound at 560 / P = 16 / 1. That part is dropped in v6.3, because no rule (b) reading near a gap is judged in M3 now: Team Lead, D-0013.)
       - **Use of the bound (v7; Team Lead's ruling on F-0246, option 1).** The bound is information for the Team Lead. It enters no verdict: each verdict stays on its own rule as written. Where the bound reaches the gap of the rule beside which it is stated (bound ≥ gap), the reading says so in words. It then gives the range the true value could take if g were as large as its bound. A 4 × 65 run cannot bound g much below its own 2 × SE (planned 4.71%), so at the headline the bound will usually be close to the 0.05 gap. *Why not more series:* a longer A/A run shrinks only the SE part of the bound. *Why not a provisional verdict:* that would hold the M3 gate for a check that M4.11 makes anyway (next item).
       - **Name-offset A/A run (D-0011 ruling on F-0210; scope reduced by the Team Lead in D-0013; written in v6.3).** In window WT-AA, which runs before WT-P's judged series, v0 (R) is timed against a byte-identical copy of v0 (C). The copy sits in both slots under a different version-folder name, of the same length as the version-folder names used in WT-P. The slot and spawn-order cycle above is used. There is one configuration, the headline (240 / P = 75 / 1 cycle). It uses the rule 2b table's headline row for 4 series, 4 × 65, so that the cycle of four completes (about 86 s: a planning estimate, not a judged result). Its time counts against WT-AA, not against any candidate's 2,500 s cap. **Rule, fixed before the run:** compute M and M ± 2 × SE. If the interval contains 1, no name offset is detected; the bound |g| ≤ |M − 1| + 2 × SE is recorded, and WT-P's judged series go on. If the interval excludes 1, a name offset exists: WT-P's judged series do not start, and the Engineer reports to the Team Lead and the Liaison, who re-plan. **Use of the bound:** it is stated beside the interval of the 11.7 item 1 reading (PL on v0's method against v0), under the use rule above (v7). **Result (D-0013; CALC-007 v4):** WT-AA ran from 21:40:10 to 21:41:38 UTC (88 s, planned 86 s). The interval contained 1, so no name offset was detected, the bound above was recorded, and WT-P's judged series went on. **In M4 (v7, F-0246 ruling; WT-n added in v7.1, F-0251 item 3):** the re-time window WT-m and QA's rerun window WT-n each run a fresh name-offset A/A run at the headline in the product layout, before their judged series. Each reports its own bound (next item; 11.7). (v7.2: removed with WT-m and WT-n, decision #16.) *Dropped in v6.3:* v6.2 ran this at the start of WT-2 at two configurations, 560 / P = 16 / 1 and the headline, and sent rule (b) readings at 560 / P = 16 to the Team Lead as unresolved when that bound reached 0.05. The 560 / P = 16 part and that clause are dropped, because no rule (b) reading near a gap is judged in M3 now (Team Lead, D-0013).
       - **Product-layout A/A run in M4 (v7.1; the Planner's plan in PLAN-TASKS-001 v6, ruled by the Team Lead on F-0251 item 3, D-0015).** WT-m and WT-n each open with this run. WT-AA's bound stays the record of M3. **(v7.2: not run.** WT-m and WT-n are removed under decision #16. The design below is kept as the record.)
         - **Versions.** The version under test, `2.0.0-dev.2` (R), runs against a byte-identical copy of itself (C).
         - **Layout.** The copy is laid out like the window's versions. It is made the same way as they are (a team-branch worktree or a `git archive` export of the same commit), put in both slots at the same depth, under a version-folder name of the same length as the window's other version-folder names. Before the run, the worker checks the SHA-256 of every tracked file of the copy against the version's, with no mismatch allowed. A worktree's own `.git` pointer file is left out of the check, because it names its own path.
         - **Design.** The headline (240 / P = 75 / 1 cycle), 4 series of 65 pairs (the rule 2b row of the 11.7 series), on the cycle of four of spawn order and slot above. It takes about 86 s, a planning estimate, not a judged result. Its time counts against its own window.
         - **Rule, fixed before the run.** Compute M and M ± 2 × SE. If the interval contains 1, no name offset is detected: the bound |g| ≤ |M − 1| + 2 × SE is recorded, and the window's judged series go on. If the interval excludes 1, a name offset exists. The window's judged series do not start, and the role running the window (the Engineer in WT-m, the QA Reviewer in WT-n) raises a finding to the Team Lead.
         - **Use of the bound.** The bound is information for the Team Lead, under the use rule above (F-0246 option 1). It is stated beside the window's 11.7 reading: WT-m's beside the M4.11 reading in CALC-013, and WT-n's beside QA's repeat. It enters no verdict and does not move c, c_lo or c_hi. Where it reaches the 0.05 gap, the reading says so in words and gives the range c − bound to c + bound.
         - **Order in the window.** First the M4 pre-check (11.3), in its own short window just before. Then this A/A run. Then the judged series of 11.7, then any information series, then any replacement series.
       - The pooled σ_p (0.0372) already counts S3's two path halves at 560 / P = 16 as repeats of one configuration, so the counts of rule 2b allow, on average, for scatter of the f and h kind. They make no allowance for g.
   - **Timing windows (v6, F-0189 option 1; D-0010 section 3).** Compared versions run within one timing window:
     - A candidate's series and its own v0 series always run in the same window. The M3.6 series of 11.7 run in window WT-P, and each pair of versions that 11.7 compares runs inside it.
     - WT-2 may be split into windows by candidate. Within a window, the series of the candidates it holds are interleaved: series 1 of each candidate (each with its own fresh R worker, as in rule 2), then series 2 of each, and so on. That way slow drift in machine speed does not fall on one candidate. In a window that holds one candidate, there is nothing to interleave across candidates. R and C still run paired inside each series, as rule 2 says.
     - Candidates in different windows are compared only through their own paired readings against v0, never through raw times.
     - *Historical (v6.2 to v6.3; F-0241):* a candidate's 11.7 series (11.7 item 2) runs and is counted in WT-P, not in WT-2 (F-0208 item 4), and WT-2 holds each candidate's judged grid of 11.3 and its profile run. That was the full-grid plan. It was not run in M3 (next item).
     - **The windows as run in M3 (D-0013; written in v7, F-0241).** The Team Lead reduced the plans under decision #14 (D-0013). In run order:
       - **Pre-check** (11.3), before every window below.
       - **WT-AA:** v0 (R) against `va`, a byte-identical copy of v0 under another folder name of equal length, at the headline, 4 × 65 (the name-offset A/A run above).
       - **WT-2 (reduced):** v0 against L4 only. The headline, 3 × 65, is judged under 11.3 (a) with C4's class S bar of 1.3x. P = 1 on each core (240, 560, 764) runs one series each, for information (11.3 item 2).
       - **WT-P:** v0 against Lv only. The headline, 4 × 65, is judged under 11.7 item 1. The five 11.7 item 3 series run one series each, for information.
     - **The windows of M4 (v7.1; PLAN-TASKS-001 v6, 6.13, as the Team Lead ruled F-0251 items 2 to 5 in D-0015).** They run one at a time, in this order. A window is judged if it holds a timing judged under 11.1.
       - **WT-a0, WT-a, WT-s:** suite runtime. Not judged under 11.1, so no pre-check.
       - **WT-b** (CALC-004 v1, checks alone; 11.2): the M4 pre-check (11.3), then the judged series.
       - **WT-d** (CALC-004 v2, the hardened 1.0.0 against main; 11.2; it takes over WT-c): the pre-check, then the judged series. From v7.5 it holds the judged series only (the Team Lead's D-0020 ruling, 11.2).
       - **WT-d2** (v7.5; CALC-004 v2's nine information configurations, 11.2): straight after WT-d, with no other computation between the two. It holds no judged timing, so it has no pre-check.
       - **WT-m, WT-n:** removed in v7.2 (decision #16: M4.11 is not run). WT-n's timing part had moved to M5 (PLAN-TASKS-001 v6.1, cut C2); it is removed from M5 too.
       - **WT-g:** suite runtime on 2.0.0. Not judged, so no pre-check.
       - **WT-h** (CALC-004 on 2.0.0 against main; 11.2, "Basis on 2.0.0"): the pre-check, then the judged series.
       - **Not run:** WT-c (folded into WT-d), WT-e and WT-f (there is no M4.6), WT-z (CALC-014 has no speed-up section, 7.7) and WT-z2 (QA's rerun of that section, dropped with it).
     - **Order inside a window (v7, F-0241).** Judged series run first, then information series, then any replacement series (rule 3). So a window that is cut short loses information, not a judged reading. The D-0013 worker ran in this order. Rule 6's default-thread runs have their own window and are outside this order.
     - **Planned times (v7, F-0241; F-0229).** WT-AA takes about 86 s. WT-2's judged headline takes about 65 s at A/A call times. Each P = 1 information series takes about 22 s at A/A call times, by the accounting of 11.3 (Budget). A version slower than v0 takes longer on the C side: L4's series took about 77 s at the headline and 25 to 44 s at P = 1, and WT-2's wall time was 331 s. All planned times are planning estimates, not judged results. The measured times are in CALC-007 (v4).
     - **The pre-check (11.3) is a standing step before any judged window (v7, F-0247; M4 form in v7.1, F-0251 item 2).** In M3 it ran before WT-AA, WT-2 and WT-P. In M4 it runs before each of WT-b, WT-d and WT-h (v7.2), in the form of 11.3 "The M4 standing pre-check". The name-offset A/A run above ran in window WT-AA, before WT-P's judged series (v6.3; v6.2 placed it at the start of WT-2). v7 and v7.1 ran it in M4 at the start of WT-m and WT-n. v7.2 removes both windows (decision #16), so it does not run in M4.
     - The Team Lead's cap of 2,500 s per candidate (D-0010) applies to each candidate's planned time in its window (11.3).
   - **Stability (rule 3), per series.** A series whose IQR / median of the ratios is above the stability limit is replaced once by one more fresh series. **The replacement takes the cell of the series it replaces: the same spawn order and the same slot for R. It runs after all the planned series of the window** (v6.2, F-0208 item 1). This keeps each configuration's mix of cells, so a slot offset still cancels as above; a replacement in the next cell of the cycle would unbalance it. If the replacement is also above, the configuration is **flagged** under rule 3. Every series is reported, the replaced one included.
   - **Reported per configuration:** the window; k; n_s per series; each series' spawn order, R's slot, median, Q1, Q3 and RSE; M; s_k (the standard deviation of the series medians); SE; the interval; the check of 11.6.1 (10); and the slot difference of 11.6.1 (12).
   - **Calibration record (v6; v5.1 listed what CALC-011 v2 was to compute).** CALC-011 v2 and v3 computed the following from the 96 A/A series of S1 to S3:
     - σ_b, σ_p and σ_c by 11.6.1 (7), pooled, and in v2 by call length;
     - the position bias b̂ and its standard error by (8);
     - the within-series term: the formula RSE of (1), chosen over a bootstrap RSE (CALC-011 v2 item 3);
     - the counts of rule 2b, with the session time.

     Every later A/A run adds its series to the pool. I revise the values of 11.6.1 (7) and the counts in a spec revision when the pool changes.
3. **Stability.** The stability statistic is IQR / median of the pair ratios (v4; limit confirmed in v6, rule 2a; applied per series under rule 2c), with percentiles from `numpy.percentile` (default linear interpolation). The limit is **0.25**. A configuration whose statistic is above 0.25 is rerun once, for all versions, later in the same session, in fresh processes, under rule 2 (under rule 2c this is done per series: the rerun is the replacement series, in the replaced series' cell, after the window's planned series; v6.2); the rerun's numbers are judged and both runs are reported. If it is still above 0.25, it is **flagged**: it goes to the Team Lead with both runs, the load averages and the call that depends on it, and the Team Lead decides (judge on the rerun's medians, rerun later, or leave that call open). A flagged configuration is never dropped silently, and no proceed or selection call that depends on it is made before that decision. The range (max − min) / median is reported for information and never judged. This replaces v2's rule on the range, which one slow repeat could trip (F-0120).
4. **Idle machine.** No other notebook, test run or heavy job on the machine (PLAN-MS-001 timing rule). The notebook records `os.getloadavg()` before and after each configuration and the machine details (CPU, logical processors, OS, Python, numpy, scipy, BLAS build).
5. **Same machine, same session, paired.** The versions compared run on the same machine in the same session. In M3 (CALC-007, CALC-011 and M3.6) each version is a `git archive` export in the workspace, or, for a version that is not a commit, a workspace export with its patches, copied into the slots as hash-checked byte copies (rule 2c; v6.2, F-0208), because nothing is written to the repository and no worktree is made before M4.1 (F-0112 item 1). From M4.1 on (CALC-004, M4.11; v7: there is no M4.6), worktrees or exports may be used. The pairs of rule 2 put the two versions next to each other in time, so slow drift in machine speed falls on both alike and cancels in each ratio; configurations run one after another. **From v6, "the same session" means the same timing window for each compared pair of versions** (rule 2c; F-0189). This applies here, in 11.3 and in 11.7. Each version runs from its two export slots (rule 2c).
6. **Default-thread timings** (thread variables unset) are for information only and never judged (F-0061; CALC-002 Conclusions item 6 records stalls of 10 to 35 times the median in an earlier run). In CALC-007 they cover the one-cycle grid only, with 1 warm-up and 7 repeats, no minimum time and no stability rule. **From v6 they run once, for v0 and the selected candidate, in the window of the long-run cell (11.3), and not in the WT-2 windows.** This keeps each candidate within the 2,500 s cap, and D-0010 says unjudged information runs go first. CALC-004 does not need them. (v7: no candidate is selected, so these runs are not made in M3; T-M3.3-13 is not needed, CALC-007 v5.)
7. **Wall times are not reproducible across machines.** Only ratios from one session on one machine are judged; iteration and solve counts are exact and must repeat.
8. **Calibration before judging.** Before a notebook judges anything, it applies rules 2 and 3 to its own runs and reports n, IQR / median and any flag for each configuration. Once, before M3.3 timing starts, the Engineer runs `build/calcs/CALC-011-timing-calibration.ipynb` on v0 (F-0127, Team Lead's decision): items 1 to 5 of F-0127 (the default grid of 11.3 under rules 2 and 3 with every raw time kept, a second pass of the headline case and of the 560 core at P = 64, the CALC-002 recomputation, the wall time against the budgets, and a conclusion), plus the A/A paired run of rule 2a. If it flags the headline case, or more than 3 of the 24 judged configurations of 11.3 (CALC-002 had 3 above 0.25), or the A/A run fails rule 2a, the Engineer reports to the Team Lead and to me before M3.3 timing starts.
9. **CALC-002 stays a v0 record.** It is not rerun on the split code; its instrumentation reaches the model only on v0 (6.10, 9.5).

### 11.2 CALC-004: the 10% budget for the other hardening work (B-10.8)
`build/calcs/CALC-004-timing-overhead.ipynb`: main before hardening and the hardened branch, **with the same solve method on both sides** (the hardened branch with `_solve` set to `"cheb-v0"`), under 11.1. This holds for CALC-004 v1 and v2 (windows WT-b and WT-d), where the hardened branch's `_solve` is `"cheb-v0"` by construction (2.4; 5.6 step 1). The rerun on 2.0.0 (WT-h) compares 2.0.0 as built; "Basis on 2.0.0" below sets it out (v7.1).

**Entry points (Team Lead's amended decision on F-0060, D-0007).** CALC-004 keeps its own entry point. The M3.3 rules on the one-cycle headline and on 8-cycle runs apply to M3.3 only. One `evaluate_patterns` call is one cycle by construction, and CALC-004 makes no 8-cycle runs.

| Entry point | Cores | P | Judged |
|---|---|---|---|
| `m.evaluate_patterns(m.decode(X))`, X the first P rows of `default_rng(2026).random((300, n_cand))` (nested, as CALC-002) | 240, 560, 764 | 1, 10, 75, 100, 300 | P = 75 and 100: median paired cost ratio (hardened / main) ≤ 1.10. P = 1, 10 and 300 are reported, not judged |
| one-cycle `ssga.reference_ga.evaluate_population(lay, genomes, n_cycles=1)`, genomes as in 11.3 (the reference genome plus P − 1 random genomes from `default_rng(2026)`) | 240, 560, 764 | 75 | median paired cost ratio ≤ 1.10, so the GA path is covered |
| the check functions alone, the decode step, and the F-0023 B diagnostics | 240, 560, 764 | 75, 100 | checks alone ≤ 2% of the evaluation |

On the hardened side the GA path goes through the adapter and `evaluate_patterns` is the one class's method; the adapter adds no per-call cost (4.6).

**Pass rule in paired terms (v5, F-0157).** For each judged configuration, with c the median cost ratio and [c_lo, c_hi] its two-standard-error interval (11.6.1): pass when c ≤ 1.10; a **clear** fail when the whole interval lies above 1.10 (c_lo > 1.10); otherwise (c above 1.10, c_lo at or below it) **unresolved**: rerun once under rule 3, and if still unresolved it goes to the Team Lead. Here c is M and [c_lo, c_hi] is M ∓ 2 × SE (11.6.1 (3)). Series count: 11.1 rule 2b, gap 0.10 (F-0161, confirmed). CALC-011 did not measure these entry points, so k and n_s come from the rule for unmeasured configurations (F-0179), with at least 3 series at each judged row. The 1.1x gap stays resolvable in every case of D-0010.

**Basis on 2.0.0: the rerun in WT-h (v7.1; threshold set in v7.2 under decision #16 and the Team Lead's ruling on F-0255, D-0016).** WT-h compares **2.0.0 against main as built**. Under decision #16, 2.0.0 keeps v0's solve method and stopping test (2.5), so the solve method is the same on both sides, as in WT-b and WT-d.
- **Which commit (v7.11; the Team Lead's phase 3 ruling; paths named in v7.12, D-0026).** The M4.9 integration timing runs, WT-h among them, may start on `c477d3b` before 2.0.0 is tagged. `c477d3b` is commit B (`4871a68`) plus the manual's figure scripts (`5bba80a`) and the `_2.0.0` metadata pin test (SPEC-COMP-M4.12-FINAL v1.3 4 and 6.3). It is T, the Test Engineer's last phase-1 commit, and the 2.0.0 tag goes on it (v7.12; FINAL v1.4 4; F-0315 closed).
  - **The validity rule (v7.12).** The readings count for 2.0.0 only if this lists nothing:

    `git diff --name-only c477d3b <tag commit> -- toybwr ssga benchmarks tests requirements.txt`

    There is **no exclusion**, not even `toybwr/tests/`. These paths hold "the scripts" of the Team Lead's D-0025 ruling: `benchmarks/`, the generators in `tests/` and the reference GA script.
  - With the tag on `c477d3b`, the list is empty by construction. Any other tag commit goes to the Team Lead first, before it is tagged.
  - The Release Manager runs the check and records its output in the 2.0.0 tag record (FINAL v1.4 7 item 6). If it lists a file, the readings do not count for 2.0.0, and the Team Lead decides what runs again. The same rule decides whether the M4.9 integration results stand (SPEC-COMP-M4.9-INTEG v2 7.2 item 1).
  - *(v7.11 read "`toybwr/`, `ssga/`, `benchmarks/` and the scripts are byte-identical", without naming the scripts.)*
- **Threshold.** WT-h's bar is **B_h = 1.10 at every judged row** of the table above. No step with a timed cost lands in 2.0.0, so the bar carries no factor for one (F-0255 item 1 is moot).
- **Pass rule.** At each judged row of the table above:
  - pass when c ≤ B_h;
  - a clear fail when c_lo > B_h;
  - otherwise unresolved: rerun once under rule 3, and if it is still unresolved, it goes to the Team Lead.

  c and [c_lo, c_hi] are M and M ∓ 2 × SE (11.6.1 (3)), as above. The checks-alone row (≤ 2% of the evaluation) is unchanged. It may be carried over rather than timed again, under "Carry-over of a judged row" below (v7.12).
- **Series count.** Unchanged: gap 0.10 (11.1 rule 2b), with k and n_s by the rule for unmeasured configurations, as for WT-d.
- **Carry-over of a judged row (v7.12, widened in v7.13; F-0327 Q-5, the Team Lead's D-0026 and D-0028 rulings).** A judged row may carry over from an earlier window, instead of being timed again, only if each file it times falls in one of these three cases between the two commits (the commit the earlier window timed, and the commit the row is carried to):
  1. it is byte-identical;
  2. it differs only in comments and docstrings;
  3. **(v7.13)** it differs in code, but only **off the timed path**: no timed call of the row runs any changed line.

  The record, which is the notebook that carries the row over, says so. It names the earlier window and the commit that window actually timed, the files the row times, and which case each file is in. For case 3 it gives a **code-path argument**: for each changed executable line, it shows from the row's timed calls that none of them reaches that line (for example, the timed function never calls the function that holds the line, or the inputs of the timed calls never take the branch that holds it). The record may cite a finding or another notebook that makes the argument, if that source has been checked. If the argument cannot be made, the row is timed again.
  - **WT-h's checks-alone row carried over on this rule.** CALC-004 v3 takes it from part A, window WT-d, and does not re-time it in WT-h. **WT-d timed `9f31095`**, the 1.0.0 candidate when WT-d ran, not the `1.0.0` tag (`b1f1c6f`) (CALC-004, Inputs row "Version under test C (`hd`)", v2.1). So the two commits are `9f31095` and `c477d3b`. The row times the checks on the `evaluate_patterns(decode(X))` path (E-E01 `checks.as_keys` and E-E04 `checks.as_patterns`), the decode step and the F-0023 B diagnostics (CALC-004, Assumptions), in `toybwr/checks.py` and `toybwr/model.py`.
    - From `9f31095` to `1.0.0`: commit `aabce6a` changed `toybwr/checks.py` (the E-E05 float branch of `as_loading`, plus docstrings), `toybwr/model.py` (docstrings only) and `toybwr/version.py` (a docstring); the other commits change tests only (CALC-004, the same Inputs row).
    - From `1.0.0` to `c477d3b`: `toybwr/checks.py` is byte-identical (CALC-004 v3 Step 7), and the 15 changed lines of `toybwr/model.py` are all docstrings and comments (QA-REVIEW-M4.9 4.2).
    - So `toybwr/model.py` is in case 2. `toybwr/checks.py` is in case 3: its one executable change is the `ta.dtype.kind == "f"` branch of `as_loading`, the E-E05 float branch.
    - **The code-path argument for `aabce6a` is F-0296 item 3** (QA Reviewer, D-0021; confirmed by QA in D-0023 against CALC-004 v2.1). `evaluate_patterns` does not call `as_loading`, and the reference GA's `evaluate_population` path passes `int` fuel types (`typ = np.zeros(n, int)` in `ssga/reference_ga.py`), so no timed call runs the changed line. The checks-alone row's own timed calls are on the `evaluate_patterns(decode(X))` path, which does not call `as_loading` at all.
    - CALC-004 v3 states its reason against `1.0.0`, not `9f31095`. F-0342 asks the Engineer to name `9f31095` and point to this argument in part B, text only. The carry-over stands meanwhile, on the facts above.
  - The six data files also differ between the two commits: they carry the hot worth values. The commits from `9f31095` to `1.0.0` change no data file, so the difference is the one between `1.0.0` and `c477d3b`. They are inputs, not timed code. The extra work they cause can only lower the checks' share, and part A passes 2% by more than 30 times (QA-REVIEW-M4.9 4.2). F-0328 asks the Team Lead to confirm that "the files it times" means code, not data.
  - *(v7.12 said the row came "from part A (window WT-d, on `1.0.0`)" and compared `1.0.0` with `c477d3b`, and it had cases 1 and 2 only. Read as written, that rule did not allow this carry-over (F-0327 Q-5, reopened by QA in D-0027).)*
  - *(v7.11 said only that the row was unchanged. It did not say whether WT-h re-times it.)*
- **The hot worth step's work (F-0255 item 2; the Team Lead's ruling, option (b)).** The hot worth changes numbers, not code. It can still change how many rod-search steps and solves an evaluation makes, and that time falls inside WT-h's reading. CALC-009 reports the number of solves and iterations per call site (8.9), 1.0.0 against `2.0.0-dev.1`, at the entry points of the table above (7.7 item 9). The counts are exact (11.1 rule 7), so they need no window.
- **Stated in CALC-004 (final).** B_h = 1.10. For each judged row: c, [c_lo, c_hi] and the verdict against B_h. Beside WT-h's reading it cites CALC-009's counts. If a count changes by more than 2% at any entry point, CALC-004 says in words that B_h covers the hot-worth work change as well as the hardening. That is information, not a new bar.

**Budget (derived; 11.6).** Per side, rule 2 costs Σ [warm-up + max(7 × median, 10 s)]; pairing interleaves the two sides but does not change the total. With CALC-002's one-thread medians (P = 10, 100 and 300 estimated from its per-loading cost), the `evaluate_patterns` grid takes about 294 s and the three `evaluate_population` runs about 44 s: about 5.6 minutes per side, 11.3 minutes for both, plus a few seconds for the checks alone. That is within the 20-minute notebook budget. **Not rechecked in v6.** This is v5's one-series figure. With at least 3 series at the judged rows it rises. CALC-011 did not measure these entry points, so CALC-004's component spec (T-M4.3-2) computes the counts and the time by the rule for unmeasured configurations (11.1 rule 2b) before window WT-b. If they exceed the 20-minute notebook budget, the Team Lead decides. (They did; the Team Lead decided in D-0020. See the next paragraph.)

**The windows of CALC-004 v2: WT-d and WT-d2 (v7.5; the Team Lead's ruling, option (b) of SPEC-COMP-M4.3-CHECKS 8.5, D-0020).** The component note planned WT-d at 1730 s (28.8 minutes) with every row in it, above the 20-minute budget. So:
- **WT-d holds the judged rows only:** the nine paired configurations (945 s planned) and the checks-alone row on 1.0.0 (362 s planned), 1307 s (21.8 minutes) in all.
- **WT-d2 holds the nine information configurations** (`evaluate_patterns` at P = 1, 10 and 300 on each core; 422 s, 7.0 minutes planned). It runs straight after WT-d. Each information series is paired inside itself, so it can run in its own window (11.1 rule 5).
- **Expected length.** The planned times use CALC-002's medians. WT-b ran in 251 s against its planned 362 s, 69% of plan (CALC-004 v1, Conclusions item 5), so the Team Lead expects WT-d at about 15 to 18 minutes, inside the 20-minute budget. If WT-d does not come in within the budget, CALC-004 v2 says so. No further ruling is needed.
- **Unchanged:** the judged rows, their series counts and pass rules, the pre-check before WT-d, and the order inside a window (11.1 rule 2c).

**Noise (corrected in v4, F-0154; cases completed in v5, F-0163; indicative only from v6).** **The figures in this paragraph are indicative.** They describe one series under the independent-sides estimate of 11.6.1 (2), without the between-series term σ_b (or σ_p), and they count a single reading above 1.10 as a fail. That is not the judged rule. Under the judged rule (M ± 2 × SE over at least 3 series, 11.6.1 (3)), a reading above 1.10 whose interval reaches 1.10 or below is unresolved, not a fail. A clear fail needs the whole interval above 1.10. I have not recomputed the rates for that rule; CALC-004's component spec states them for its own counts. The precision of a judged ratio depends on n, and n depends on the configuration. Under rule 2 alone, n = max(7, ⌈10 s / R's median⌉). The ratio RSE used below is the independent-sides estimate of 11.6.1 (formula (2)); at the stability limit it is √2 × 0.93 × 0.25 / √n. By case:
- **R's median below 1.43 s, so n ≥ 8.** At the stability limit the ratio's RSE runs from about 4.5% at n = 54 (R's median about 0.185 s, for example the 240-core configurations at P = 75) to about 11.6% at n = 8. In between, for example `evaluate_patterns` on the 240 core at P = 100 (R's median about 0.21 to 0.25 s from CALC-002's cost per loading, n about 40 to 48): about 5.2% at n = 40. A branch with no real slowdown then reads above 1.10 about 1.3% of the time at n = 54 and about 2.7% at n = 40.
- **Where the 7-pair floor binds** (R's median ≥ 1.43 s: CALC-004's judged configurations on the 764 core, and the 560 core where its median is at or above 1.43 s; at about 1.3 to 1.5 s, the 560 core at P = 75 has n of 7 or 8): the bound rests on the observed dispersion. CALC-002 records IQR / median ≤ 9.2% there, giving a ratio RSE ≤ about 4.6% (for example 2.9% on the 560 core and 0.8% on the 764 core at P = 75).
- **The worst case, n = 7 at the stability limit,** gives a ratio RSE of about 12.4% and a reading above 1.10 about 20% of the time with no real slowdown. It bounds every case above. The pass rule covers it: such a reading has an interval that reaches below 1.10, so it is unresolved, rerun and sent to the Team Lead, never a fail on noise alone. From v5.1 the series count of rule 2b also adds series where the gap needs them.
- Pairing removes slow drift common to both sides. CALC-011 v1 found that it removes little here: at the headline the ratios' IQR / median (19.6%) is only a little below the independent-sides figure (about 23%), because the noise is call to call. So the figures above are close to right and slightly pessimistic. Judged numbers use the paired ratios' own IQR (11.6.1 formula (1)).

P = 1 and P = 10 are reported but are not the AC-9 measure.

### 11.3 M3.3 measurement protocol (B-10.2, B-10.3)
**Baseline.** CALC-002 v2 (`build/calcs/CALC-002-solver-cost-profile.ipynb`) is the baseline profile of v0: its configuration, call-site counts, iteration counts, time shares, setup cost and loading dominance ratios. Its absolute times are not judged: M3.3 reruns the v0 timings in the same session as the candidates (11.1 rule 5). Its recorded results support the one-cycle headline: the 8-cycle call makes 7.6 to 8.5 times the dense products of a one-cycle call, and its time agrees with that within 13% wherever the one-cycle run lasts at least 0.1 s (CALC-002 Conclusions item 1, sanity check 5). So the one-cycle time is a good proxy for the per-cycle cost.

**Notebook.** `build/calcs/CALC-007-solver-candidates.ipynb`, template C13, on workspace exports of v0 with each candidate selectable through the private solver constant of the prototype seam (2.4, `build/prototypes/solver/`). It reuses CALC-002's worker design (a fresh process per configuration, instrumentation of the seam instead of the module-level `power_iteration`).

**Headline measure.** Wall time of one call of `ssga.reference_ga.evaluate_population(lay, genomes, n_cycles=1)`, 240 core, P = 75, with genomes = the reference genome plus P − 1 random genomes from `default_rng(2026)` (as CALC-002, so that each population contains every smaller one). Speed-up = the median over pairs of t_v0 / t_candidate (11.1 rule 2), reported with Q1 and Q3 at one BLAS thread (decision #13: medians of repeated paired timings at a fixed thread count, spread stated).

**Full grid (default run; historical for M3, v7, F-0241).** *This was the M3.3 design before decision #14. In D-0013 the Team Lead reduced WT-2 to L4 at the headline (judged) and at P = 1 on each core (information). 11.1 rule 2c lists the windows as run. The grid stays as the design for any later solver candidate.*
| Cycles | Cores | P | Protocol |
|---|---|---|---|
| 1 | 240, 560, 764 | 1, 16, 64, 75, 256 | judged: rules 1 to 5 of 11.1; default threads for information (rule 6; from v6 once, for v0 and the selected candidate) |
| 8 | 240 | 1, 16, 64, 75, 256 | judged: rules 1 to 5 |
| 8 | 560, 764 | 1, 16 | judged: rules 1 to 5 |
| 8 | 560, 764 | 64, 75, 256 | **optional long-run cell, outside the default run** (F-0060 option 3); **for information only** (v6.1, F-0199 option 2): one series per configuration under rules 1 to 5, and no rule (b) verdict. Rule (b) on 8 cycles is judged on the default grid's two 8-cycle P = 16 configurations (560 and 764) |

**Budget (restated in v6 with the chosen k; CALC-011 v3, S3 step 5; 11.6).** *Historical for M3 (v7, F-0241). These bullets plan the full grid for about five candidates. The windows as run, and their planning estimates, are in 11.1 rule 2c.*
- **Per candidate, planned: 2292 s (38.2 minutes).** This is the judged grid, with the k ≥ 3 series of 11.1 rule 2b at the 11 threshold-judged configurations and one series at each of the other 13 (2206 s), plus the candidate's 11.7 headline series (4 × 65, 86 s). **From v6.2 that series runs and is counted in WT-P, not WT-2** (F-0208 item 4; 11.1 rule 2c). So the candidate's WT-2 time is 2206 s plus its 40 s profile run (next bullet), 2246 s, and its 86 s are in WT-P. The total does not change. It uses A/A call times, so it is an upper estimate for a candidate no slower than v0; a faster candidate takes less. v5's paired figure, with one series per configuration, was 846 s. CALC-011 v2 gave 1957 s + 81 s with k ≥ 3. The rise comes from the larger pooled term (0.0372 against 0.0351) and from S3's wider series at 560 / P = 16 and 560 / P = 64.
- **Within the Team Lead's cap of 2,500 s per candidate (D-0010).** To stay within it, the default-thread information runs (rule 6, about 153 s per version) leave the WT-2 windows. They run once, for v0 and the selected candidate, with the long-run cell below. One instrumented profile run per candidate (about the sum of the grid medians, 40 s) stays, which gives 2292 + 40 = 2332 s. The profile run is in WT-2, with the candidate's grid (v6.2). I check the cap against this total, 2332 s, over both windows, as v6.1 did; moving the 11.7 series to WT-P frees no room under the cap (v6.2).
- **Unplanned time on top:** one replacement series for each series above the stability limit (rule 2c; 1 of S3's 40 series was), and one rerun for each configuration flagged under rule 3. If these would take a candidate above 2,500 s, unjudged information runs are dropped first, before precision is cut (D-0010).
- **The v0 series of 11.7 item 1** is 4 × 65 at the headline, about 86 s, once in WT-P. The information series of 11.7 item 3 run for item 1 only, one series each (v6.2, F-0208 item 3).
- **WT-P's planned length (v6.2, derived; a planning estimate, not a judged result: v6.3, F-0229 option 2).** Per series, at A/A call times: 560 / P = 75 about 25 s (98 s / 4) and 764 / P = 75 about 45 s (136 s / 3), from the rule 2b table; each P = 1 configuration about 22 s. At P = 1 a call is far shorter than 10 / 7 = 1.43 s, so rule 2's 10 s of R's timed calls sets the series length: about 10 s of R, as much of C, and two worker starts and warm-ups. The same accounting gives a headline series, where the 10 s also binds, 86 s / 4 = 21.5 s. So WT-P is about 86 + 25 + 45 + 3 × 22 ≈ 220 s, plus 86 s for each candidate under 11.7 item 2. With one candidate there, about 306 s. A PL version slower than v0 takes longer on the C side. These figures are planning estimates, not judged results. They support no decision, so no notebook is kept for them; the times measured in WT-P go into CALC-007 with its M3.6 cost series (Team Lead's ruling on F-0229, option 2, D-0013). The WT-AA name-offset A/A run (about 86 s, 11.1 rule 2c) is a separate window and is not in this figure. (v7) Measured: WT-P took 217 s with v0 against Lv only (CALC-007 v4).
- **The whole session.** For about five candidates, this is about 5 × 2332 s, or 3.2 hours of machine time, plus the per-loading convergence series of WT-P. That agrees with the Team Lead's estimate of 3 to 3.5 hours (D-0010). WT-2 may be split into windows by candidate (11.1 rule 2c). The longer session is measurement time, and it does not delay the final version in decision #13's sense (D-0010). (v6.3) Under decision #14 only C4 remains admissible (11.4), and the Team Lead re-plans WT-2, so this five-candidate figure is an upper estimate. I change no count.
- **Sensitivity to σ_c.** These counts use σ_c at its point value, 0. Planned on the upper bound of σ_c instead, the session would need 4521 s per candidate (95th percentile) or 3551 s (90th percentile), above the cap either way (QA-RERUN-CALC-011, v2 addendum). I plan on the point value. The χ² check of 11.6.1 (10) and the slot difference D of 11.6.1 (12) catch extra scatter between series (σ_p underestimated, or a slot offset). They cannot see σ_c, which is common to all series of a configuration and cancels in D. A σ_c above 0 shows only through later A/A runs in the pool (11.6.1 (7), "Updates") (v6.1, F-0205).
- **The long-run cell** takes about 22 minutes per version for one series per configuration (8 × the sum of CALC-002's six single instrumented runs, 166 s), so about 44 minutes for v0 and the selected candidate. It runs for information only, one series per configuration, with no rule (b) verdict (v6.1; Team Lead's ruling on F-0199, option 2). It keeps its purpose of showing that the one-cycle headline is a fair proxy at long runs. It runs once, for the selected candidate, before the M3.3 report is final, together with the default-thread information runs of v0 and the selected candidate (about 5 minutes).

**Pre-check: a standing step before any judged window (v7; the Team Lead's D-0013 v2 ruling on F-0244, written in for F-0247).** No judged timing window opens until two steps are done. First, each lean export timed in the window has passed the identity rule of 2.4 and the D-0009 checks. Second, a short fresh-process pre-check has passed. The pre-check asks one question: is the engine overhead of F-0225 gone? It runs fresh processes, each with 1 warm-up and 5 timed calls. There are 5 processes per version at 240 / P = 75 and at 240 / P = 1, and 8 more processes at 240 / P = 1 of v0, `cheb-v0` and `Lv`, to look for the slow-process mode that F-0225 saw.
- **Pass rule: one condition.** Lv's ratio of pooled medians, t_v0 / t, at 240 / P = 75 is at least **0.80** (point value). A pooled median is the median of all of one version's timed calls at one configuration, over all its processes.
- **Information only, with no limit:** every other ratio, at both P, and the slow-process counts. A slow process is one whose own median is above 1.3 × v0's pooled median at the same configuration. If Lv is slow in 2 or more of its 8 processes while v0 is slow in fewer than 2, the notebook says so. It does not stop the run.
- **Why one condition.** With the F-0225 overhead, Lv's D-0009 export (`pl-cheb-v0`) gave 0.53 at P = 75. A real cost of per-loading convergence, whatever its size, is for the judged 5% rule of 11.7, not for this gate.
- **In M4 (v7.1).** The M4 form below replaces my v7 reading for the product, in which the product step stood in Lv's place before WT-m. The M4 form is the Team Lead's ruling on F-0251 item 2 (D-0015).

The pre-check is a gate, not a judged reading under 11.6.1. Its ratios come from unpaired processes, so they are point values with a few percent of noise. It is not part of any window's planned time. If it fails, no judged window opens, and the Engineer reports to the Team Lead.

**Result in M3 (CALC-007 v4).** The pre-check passed: Lv gave 0.944 at 240 / P = 75. At P = 1, Lv was slow in 2 of 8 processes and v0 in 0. That was reported, as the rule asks.

*Historical (v6.2 to v6.3).* The D-0012 rule had three conditions: lean C1 ≥ 0.95 at both P; PL on v0's method ≥ 0.90 at P = 75; and no version other than v0 slow in 2 or more of 8 processes, with v0 slow in at most 1. The D-0013 v2 ruling replaced it before the M3 pre-check ran. The new rule no longer names lean C1, so F-0242 is answered.

**The M4 standing pre-check (v7.1; the Team Lead's ruling on F-0251 item 2, D-0015).** In M4 the versions are team-branch builds, not lean exports, and there is no `Lv`. So before every judged window of M4 the pre-check takes this form.
- **Which windows.** The judged windows: WT-b, WT-d and WT-h (v7.2: WT-m and WT-n are removed under decision #16). The suite-runtime windows WT-a0, WT-a, WT-s and WT-g hold no timing judged under 11.1, so they get no pre-check. WT-z is not run (7.7), so it has none.
- **When.** In its own short window straight before the judged window, with no other computation between the two (PLAN-TASKS-001 v6). It is not part of the judged window's planned time.
- **What runs.** One short unpaired series of each version in the window, at 240 / P = 75. The call is the headline call of this section: one `evaluate_population(lay, genomes, n_cycles=1)` with the headline genomes.
  - A short series is 5 fresh processes per version, each with 1 untimed warm-up and then 5 timed calls, under 11.1 rule 1 (one BLAS thread). This is the M3 pre-check's design at P = 75.
  - The processes run one at a time and alternate between the versions. Each version runs from the slots that the window uses (11.1 rule 2c).
  - "Unpaired" means that calls are not paired one to one. Each version's 25 timed calls give its pooled median.
- **The two versions of each window.**

  | Window | Task (PLAN-TASKS-001 v6) | Reference version (t_ref) | Version under test (t_test) |
  |---|---|---|---|
  | WT-b | T-M4.3-3, CALC-004 v1 (checks alone) | main before hardening (CALC-004's reference side, 11.2) | the team-branch build that carries the M4.3 prototype checks |
  | WT-d | T-M4.4-8, CALC-004 v2 | main before hardening | the hardened 1.0.0 build |
  | WT-h | T-M4.9-6, CALC-004 on 2.0.0 | main before hardening | `2.0.0`. The runs may start on `c477d3b` before the tag, under the condition of 11.2, "Basis on 2.0.0" (v7.11). That condition is the validity rule, with its paths named in v7.12; the tag goes on `c477d3b` |

  If WT-b's component spec (T-M4.3-2) times the checks on one version only, the pre-check still runs that version as the version under test against main.
- **Pass rule: one condition.** t_ref / t_test ≥ **0.80**, where t_ref and t_test are the pooled medians of the reference version and of the version under test (point values).
- **On a fail.** The judged series of that window do not start. The role that runs the window (the Engineer) raises a finding to the Team Lead, with every raw time kept.
- **Information only, with no limit:** everything else. That includes each process's median, each version's IQR / median, the slow processes (a process whose own median is above 1.3 × t_ref) and the load averages.
- **Why this form.** It keeps the M3 purpose and threshold. It catches a gross error in what is about to be timed before a judged window spends its time: overhead left in the solve loop, a wrong export or a wrong thread count. A real cost of the hardening or of per-loading convergence is for the judged rules (11.2, 11.7), not for this gate. The M3 rule's P = 1 processes and its 8 extra processes looked for the slow-process mode that F-0225 found in the D-0009 exports. M4 does not run them. The ruling names one series at 240 / P = 75, and it makes everything other than the one condition information.
- **Where it is recorded.** In CALC-004 for WT-b, WT-d and WT-h.

**Reported for every candidate, core and P:**
1. n, median, 25th and 75th percentiles, IQR / median, min, max and range / median of the wall time, one thread (judged); default threads (information only); any flag under 11.1 rule 3;
2. speed-up versus v0: the median of the paired ratios with Q1 and Q3 (11.1 rule 2), and each version's own median and IQR. **P = 1 on each core is reported in the summary next to the headline** (the one-loading path of 9.11; judged only if Pete chooses so under F-0135, which is moot for M3: 14.1);
3. per-solve time and iterations per call site (8.9): mean and maximum, and the number of solves;
4. one-time setup cost added to `ToyBWR(path)` (for example a float32 copy of A⁻¹ or a precomputed factor), median of 7 builds;
5. accuracy against v0 under 7.5: largest |Δk| and bundle-power change on the regression and adversarial sets, and the class (N, S or outside) under each of the five modes of 7.5; the class S verdict is final only when all five modes give it (v6.1);
6. robustness: solves at cap, rod searches not converged, per core, on the adversarial set; and V-13 per core and solve type on the adversarial set: pass or fail, the number of failing maps, and the largest |Δk| and max |Δφ| (v6.3, decision #14);
7. rank agreement versus v0 (or the version the candidate would replace, if the hot worth version has merged by then): Kendall tau and top-10% overlap of the objectives of a seeded population, namely the reference GA fitness F of the P = 75 headline population over 8 cycles (240 core) and the BWR-cost and BWR-margin orderings of the 300 random loadings of 7.7 on each core.

**Proceed rule (from D-0004 note 6; F-0128 option 1; F-0080 option B and paired timings by decision #13).** All speed-ups are r = M, the mean of the series medians of paired ratios, judged against thresholds on their two-standard-error interval [r_lo, r_hi] = M ∓ 2 × SE (11.6.1 (3); v5, F-0157; v5.1, F-0177); each series' Q1 and Q3 are still reported. A candidate may proceed to M4 only if:
- (a) **headline bar by class (F-0080 B).** A class N candidate: median ≥ **1.1** on the headline case. A class S candidate, including any float32 candidate not shown to be class N (7.5): median ≥ **1.3**. In both cases the whole interval must lie above 1.0 (r_lo > 1.0), so that "clearly faster" is shown, not only a median (the F-0080 triage note's band condition, now on the median's interval). A median at or above the bar with r_lo ≤ 1.0 is unresolved: rerun once as under 11.1 rule 3, then the Team Lead decides. Series count: 3 × 65 at the headline, gap 0.10 (11.1 rule 2b). The 1.1x gap stays resolvable in every case of D-0010;
- (b) **no clear slowdown on the 560 and 764 cores (paired restatement of v3's rule, F-0128).** At P = 75 (one cycle) a slowdown is clear when the whole interval lies below **1.0** (r_hi < 1.0); in any other configuration with P ≥ 16, when it lies wholly below **0.95** (r_hi < 0.95). A median below the threshold with r_hi at or above it is unresolved: rerun once, then the Team Lead decides. Series counts: gap 0.05 for both thresholds, as in the table of 11.1 rule 2b (F-0161, confirmed). On 8 cycles, rule (b) is judged on the default grid's 560 / 16 / 8 and 764 / 16 / 8 configurations only (v6.1, F-0199). (v6's case (iii) fallback is deleted in v6.1: the Team Lead ruled case (i), F-0190.);
- (c) it is class N, or class S with a final verdict under the five-mode rule of 7.5 (all five modes give class S; v6.1), and CALC-012 passes rule R2 on it, or the Team Lead admits it under R2's near-miss text (6.9);
- (d) it is robust on the adversarial set (item 6 above: no cap hits, no lost rod-search convergence), and it passes V-13 outright on the adversarial set: every map, with no exception (6.4 V-13, 2.4; v6.3, decision #14). V-13 is deterministic, so the candidate's recorded V-13 result (CALC-007) is used and there is no rerun. A candidate that fails it is not admissible (11.4).

The interval tests resolve a difference only larger than 2 × SE of the configuration (11.6.1 (3), (5)). The series counts of 11.1 rule 2b, set in v6 from CALC-011 v3, make it smaller than each gap. In this section, r, r_lo and r_hi are M and M ∓ 2 × SE of 11.6.1 (3) (v5.1). v4 judged on the IQR band, whose resolving power δ (0.144 at the headline in CALC-011 v1) could not resolve 0.10 or 0.05 (F-0157).

**Class S outlook, stated openly (decision #13).** The M3.3 report says plainly that a class S method is unlikely to reach 1.3x on the 240 core. The reasons: the review's estimates for the 240 core are 1.0 for C1a, which is a step-count ratio (30 steps either way on its test core, so no time saving is implied), and 0.5x for C4, a single-run time ratio (RES-LIT-002 §1.5, graded Weak; how far the time ratios can be read is in RES-LIT-002 v4 sec. 1.3; 11.4). Only C1b is estimated above 1.3x per solve (1.6 to 2.1x, a single-run time ratio), and it is class S by default (7.5). At the headline about 86% of the time is in `power_iteration` (CALC-002 Conclusions item 2), so by Amdahl's law the whole evaluation reaches 1.3x only if every solve gets faster by at least about 1.37x (11.6), and on the 240 core the dense product is only about 23% of the time, so float32 products buy least there.

**Under decision #14 (v6.3).** Only C4 is admissible (11.4). It is class S, so its bar is 1.3x. RES-LIT-002 estimates 0.5x per solve for C4 on the 240 core (a single-run time ratio, direction only), and the decision #14 card describes C4 as several times slower than today's method. If C4 does not pass 11.3 (a), step 4 of 11.5 applies: the model keeps the v0 method, and the M3.3 report says so, with the timings. The Team Lead re-plans WT-2 (decision #14 row).

**Result (v7; CALC-007 v5, QA-RERUN-CALC-007).** C4 (`L4`) is admissible, but it does not meet 11.3 (a). Its headline reading is M = 0.15, M ± 2 × SE = [0.11, 0.20] (0.1525, [0.1094, 0.1955]; WT-2, 3 × 65), against the 1.3x bar. The whole interval lies below 1.0, so C4 is clearly slower than v0: it takes about 6.6 times v0's time. QA's repeat in WT-4 gave 0.1513, [0.1083, 0.1943]. Rule (b) was not timed, and it is not needed, because (a) fails. Step 4 of 11.5 applies (11.5).

**Committee's other speed ideas: notes for later, outside the AC-9 candidate set.** Neither fits AC-9's "coarse-mesh solve method" set of 11.4, so neither is timed in M3.3:
1. *Threads across the batch* (split a batch's rows over processes or threads). It is not a solve method; it changes no number only under per-loading convergence (2.5), since with v0's batch-wide stopping test each sub-batch would stop at a different iteration; it uses more processor cores, while AC-9 is judged at one thread and the benchmark harness already fills every core with a process pool (RBB). An optimizer can do it on the caller's side.
2. *A cheap first pass at a looser tolerance* (screen loadings at, say, tol 1e-4 and solve only promising ones tightly). Inside one solve this is just a warm start, which C1 already covers. As a screening mode it gives screened loadings numbers outside class S, so it is a change to the model's algorithm that would need its own proposal and Pete's decision (11.4, last paragraph).

### 11.4 The M3.3 candidate set (RES-LIT-002 §1.5)
All four keep the coarse-mesh finite-difference discretisation and the shared dense A⁻¹, so all are expected to be class N or S. Expected speed-ups are RES-LIT-002's estimates on a square test core (graded Weak there); M3.3 measures them in the real code.

**Precision of the RES-LIT-002 factors (v5, F-0164; revised in v6).** RES-LIT-002 v4 states the precision of its factors in sec. 1.3, with secs. 1.4 and 1.5. That statement applies here, and I cite it rather than restate it. Two of its points decide how to read this section:
- its time-based factors are single-run time ratios, and sec. 1.3 counts them as evidence of direction only where the factor is large. A factor near 1, such as C4's "about 1x versus C1a", is not evidence either way;
- the factors of its ranks 1 and 4 (C1a and C1 here) are step-count ratios, which are deterministic (sec. 1.5). They are not time factors.

Each factor below says which kind it is. M3.3 measures the time.

| Id | Candidate | What it changes behind `_solve` | Expected (RES-LIT-002) | Riskiest assumption (what M3.3 tests) |
|---|---|---|---|---|
| C1 (baseline) | Current Chebyshev power iteration with warm starts everywhere | adds warm starts from the same loading where today's solves start flat: state 0 ARO from the last Haling flux; cold SDM solves from the uniform cold flux (the importance solve) and the second stuck solve from the first | step-count ratio 1.2 to 1.3 per solve where warm starts are not yet used (95 / 121 and 23 / 30 steps; deterministic). It is not a time factor: in time at n = 196, two quiet runs show no gain (F-0145). v3 note: per evaluation the gain is small. In CALC-002 item 3 (240 core, P = 75, one cycle) the flat-start solves (the first Haling solve, the state-0 ARO solve and the two SDM solves) take about 5% of the time (SDM 2.8%; the other two about 1% each, estimated from their share of calls and iterations), so C1 alone gives at most about 1.05x on the headline case (derived). It stays in the set as the warm-start base of every other candidate | that warm starts at these sites cut iterations without moving outputs beyond class N |
| C1a | Chebyshev with an adaptive **per-loading** bound | each row gets its own β_p from an estimate of that loading's DR (for example a Hageman–Young adaptive procedure [R23], or the ratio of successive flux-change norms in a few plain steps), with β_p ≤ the model's β as a cap and the model's β as the fallback when the estimate is not settled. The Chebyshev weights become per row | step-count ratios on RES-LIT-002's test cores, deterministic and not a time saving: 1.0 at n = 64 (30 steps either way), and 122 / 52 = 2.3, or 82 / 52 = 1.58 at the model's capped bound (RES-LIT-002 sec. 1.5, as QA's F-0164 reopening quotes it; v6.2, F-0213). Both share C1a's 52 steps. I have not read sec. 1.5, so I do not say which core or baseline the 122 steps belong to. M3.3 measures the time | that the per-loading estimate never falls below a loading's true DR by enough to slow or spoil convergence (RES-LIT-002 C1a risk; R23) |
| C1b | float32 batched products with a float64 final step | the iteration runs in float32 with a float32 copy of A⁻¹ made at build; then float64 steps (at least one product and the k-eff estimate of 8.8 in float64, continued until the float64 stopping test holds) | 1.6 to 2.1x per solve (single-run time ratio, direction only; RES-LIT-002 v4 sec. 1.3) | that the float64 polish brings k and φ back within class N (RES-LIT-002 reports 0.03 to 0.05 pcm in k before polishing); no reactor-physics source, the review's own measurement. **Judged as class S (1.3x bar) unless the full class N check of 7.5, at one and four threads and in reversed order, passes (decision #13)** |
| C4 | Batched Lanczos (or LOBPCG) on the symmetrised operator S_p = K^½ A⁻¹ K^½ | builds a Krylov basis per row from products with the shared A⁻¹, with full re-orthogonalisation; start vector K^½φ0 (warm) or K^½·1; deterministic; stopping on each row's own residual; φ = K^−½ y rescaled to mean 1 | 0.5x (240) to 1.9x (764) per solve versus today's bound (single-run time ratios); about 1x versus C1a, which is not evidence either way (RES-LIT-002 v4 sec. 1.3) | that orthogonalisation and Python overhead at n = 60 do not cancel the gain, and that a warm start helps (single-vector Lanczos used warm starts poorly in RES-LIT-002; LOBPCG [R44] untested) |

**C1a's bound is capped at the model's β, so C1a cannot remove the F-0142 problem (loadings whose DR is above β): on those loadings it uses β or less, as v0 does, and it is a speed candidate only (v6; F-0165 option 1, Team Lead's ruling).**

**Batch dependence of the candidates (v6.1; CALC-012 v2; Team Lead's ruling on F-0193, D-0011).**
- **C1a and C1a+C1b are not admissible.** They fail R2 of 6.9 by orders of magnitude: on the 560 core, k-eff (C1a 1.16e-4) and cycle length (C1a 0.224 EFPD) differ between batch and alone by more than the B-8.2 ceilings. C1a's per-row bound with v0's batch-wide stop makes batch dependence much worse. They are dropped from the M3.3 timing.
- **The float32 PL variants `pl-c1b` and `pl-c1a+c1b` fail R3** (764 `rpf_states` about 7e-4 against a lock tolerance of 1e-6), so they cannot be adopted (2.5). Per-loading convergence on a float64 method (`pl-cheb-v0`, `pl-c1`, `pl-c1a`) meets R3.
- **C4 meets R2 and R3.** **C1 and C1b** fail R2 narrowly; they are timed now, and their admission is settled on CALC-012 v3 under the near-miss text of 6.9 R2. (v6.3: moot. Under decision #14 they are not admissible, because they fail V-13; below.)

**Lean exports for timing (v6.2; Team Lead's ruling on F-0225, D-0012).** The D-0009 exports time the engine's per-step overhead, not the method (2.4; F-0225). New lean exports are built beside them, and the D-0009 exports stay unchanged:
- **C1** uses v0's loop with warm starts.
- **The row-stop (PL) variants** keep scalar constants and do the mask work only on test steps.
- **C1b** gets the same lean loop in float32.
- **C4** uses a tridiagonal eigensolver on the same steps.

Each lean export must be bit-identical to its D-0009 export on the regression and adversarial cases (2.4). If it is, the class and CALC-012 verdicts carry over. If not, it is checked again in full. M3.3 and M3.6 time the lean exports. The candidate set and the admissibility rulings above do not change. (v6.3: decision #14 narrows admissibility further; next paragraph.)

**Admissibility under decision #14 (v6.3).** A candidate is admissible only if it passes V-13 outright on the adversarial set (2.4, 6.4 V-13). The recorded V-13 results are in CALC-007: the cell "V-13 on the adversarial set" for the D-0009 exports, and the cell "L4: full class check against v0" for the lean C4. `L1` and `Lb` are bit-identical to `c1` and `c1b` (CALC-007, D-0012 conclusions item 2), so those results carry over to them.

| Candidate | V-13 on the adversarial set | Failing maps | Largest max \|Δφ\| | Admissible under decision #14 |
|---|---|---|---|---|
| C1 (`c1`; lean `L1`) | fails on the 764 hot rodded solve | 1 | 1.01e-4 | **no** |
| C1b (`c1b`; lean `Lb`) | fails on the 764 hot rodded solve | 1 | 1.04e-4 | **no** |
| C1a | fails on the 764 hot rodded solve | 19 | 2.58e-4 | no (already out: F-0193) |
| C1a+C1b | fails on the 764 hot rodded solve | 19 | 2.58e-4 | no (already out: F-0193) |
| C4 (`c4`; lean `L4`) | passes on all three cores and solve types | 0 | 2.0e-6 (`c4`; `L4` gives the same pass/fail and fail counts) | **yes**; final class S under all five modes (CALC-007, D-0012 conclusions item 3) |
| v0, for reference | fails on the 764 hot rodded solve | 1 | 1.01e-4 | kept, with the miss documented (6.4 V-13, 12) |

**C4 is the only admissible candidate.** It is class S, so its headline bar is 1.3x (11.3 (a)). C1 and C1b are not admissible, whatever CALC-012 v3 shows for R2 (6.9). No admissible candidate is class N. How WT-2 is re-planned is the Team Lead's (decision #14 row). D-0013 reduced it to L4 (11.1 rule 2c). **Measured (v7):** C4 is admissible, but its measured M = 0.15, [0.11, 0.20], at the headline is far below its 1.3x bar (WT-2; QA's repeat 0.151, [0.108, 0.194]). So it does not proceed, and v0's solver stays (11.5). The pre-check no longer names lean C1 (11.3, v7), so F-0242 is answered.

Combinations of set members count as candidates of the set (for example C1a with C1b, which RES-LIT-002 suggests could give about 1.6x on the 240 core and 3 to 5x on the 764 core; an estimate that combines a step-count ratio with a time ratio, not a measured time). Every candidate, including C1, uses warm starts wherever C1 adds them, so that the comparison isolates the method.

Ruled out of the set, following RES-LIT-002 §1.4 and §1.5: dense eigensolvers (slower: 3 to 24x in RES-LIT-002 v3, which corrected its earlier "3 to 16" under F-0101; 2.4 to 14.4x in the two CALC-005 runs; direction only; kept as test oracles), Wielandt and Rayleigh-quotient iteration (slower, "3 to 5x" in RES-LIT-002, and slower in every recorded CALC-005 run (CALC-005 v1 and v2; v6.2, F-0213: I no longer state a run range that no one in this chain has read in full); direction only; and they lose the shared operator), sparse solves (no gain at n ≤ 191), nodal and CMFD-nodal methods (slower per solve at the same mesh, lose the shared operator, and outside decision #9). Cutting the number of solves per evaluation (fewer Haling iterations, fewer rod-search steps) is not a solve method; it changes the model's algorithm and its numbers, so it is not in M3.3 and would need its own proposal. QA-CIT-002 found citation slips in RES-LIT-002 Part 1 (F-0050, F-0051) that do not change the shortlist.

### 11.5 Selection rule
I do not choose the method in this specification. M3.3 selects it by this rule:
1. Keep only candidates that pass the proceed rule (11.3), with the F-0080 B bars (decision #13). A candidate whose pass or fail depends on a flagged (11.1 rule 3) or unresolved (11.3 (a) or (b)) configuration waits for the Team Lead's decision on it.
2. Among those, pick the highest headline speed-up (median paired ratio).
3. If two are within 5% of each other on the headline case (about 1.3 standard errors of the difference between two headline readings at the v6 design, 11.6, so the measurement does not tell them apart), prefer class N over class S; then the higher geometric-mean speed-up over the 560 and 764 cores at P = 75 (one cycle); then the simpler code (fewer lines behind the seam, fewer new parameters).
4. If no candidate passes, the model keeps the v0 method and the M3.3 report says so, with the timings (B-10.3).
5. The Engineer writes the selection and the evidence in the CALC-007 Conclusions; the Team Lead approves; a class S selection goes into the version sequence as step 3 (5.6), a class N selection as step 1a (after M4.4, F-0132).

**M3.3 result (v7; CALC-007 v5 Conclusions item 1; the Team Lead, D-0014).** Step 1 keeps no candidate. C4 is the only admissible one, and it does not pass 11.3 (a): M = 0.15, [0.11, 0.20], against 1.3x. So step 4 applies: **the model keeps v0's solver.** The M3.3 report (CALC-007 v5) says so, with the timings and the speed table for the manual. QA-RERUN-CALC-007 found that the selection follows from the recorded outputs. Three things follow:
- No solver step enters the version sequence (5.6): neither a class N step 1a nor a class S step at M4.6.
- T-M3.3-13 (the long-run cell and the default-thread runs) is not needed.
- 11.7 item 2 does not arise.

### 11.6 Basis of every number in this section (new in v3)
Each number is **measured** (read from a recorded notebook output, cell named), **derived** (computed from measured numbers by a stated formula), **customer** (set in the behaviour layer by Pete) or **chosen** (a team choice, with its reason). RCR-001 checks the v2 numbers the same way.

| Number | Where | Basis | Source and reason |
|---|---|---|---|
| 1 BLAS thread | 11.1 rule 1 | chosen | F-0061 decision; CALC-002 Conclusions item 6: default threads help only for large products and stalled in an earlier run |
| 1 warm-up | rule 2 | chosen | keeps first-call costs out of the timed repeats (CALC-002 Method step 2) |
| at least 7 pairs (v3: repeats) | rule 2 | chosen (D-0004 minimum, kept); confirmed in v6 (rule 2a) as each series' stopping rule; precision is set by k and n_s | binds only where the median exceeds 10/7 = 1.43 s; in CALC-002 those configurations have IQR / median ≤ 9.2%, so their median's RSE is ≤ 3.2% (derived) |
| paired timing, alternating order | rule 2 | customer (decision #13: "medians of repeated paired timings at a fixed thread count with the spread stated") and chosen (the pair design; Team Lead's F-0128 decision) | — |
| A/A acceptance 1.00 ± 0.02 (v4; withdrawn in v5.1); resolution δ | rule 2a | chosen (v4), withdrawn | ± 0.02 was tighter than one A/A median's own precision (F-0177). δ is measured (CALC-011 v1: 0.144 at the headline, 0.086 on pass 2, 0.070 at 560 / P = 64) and reported for information only |
| judged statistic: median ± 2 × RSE (v5; superseded in v5.1 by M ± 2 × SE, next rows) | rules 2, 2a; 11.2, 11.3 (a), (b), 11.7 | chosen (Team Lead's ruling on F-0157, option 1); within decision #13's "medians of repeated paired timings, spread stated" | CALC-011 v1 item 5: the median's 2 × RSE is 4.6% at the headline (3.2% on pass 2) against δ = 0.144, so the median resolves the gaps where the band cannot. Formula: 11.6.1 (1), (3) |
| gaps 0.10 and 0.05 | rule 2b; 11.6.1 (6) | derived from customer limits | 1.1 − 1.0 (B-10.1, decision #13); 1.05 − 1.00 (decision #13); 1.00 − 0.95 (D-0004 note 6). 0.10 for 11.2 (1.00 to 1.10) and 0.05 for 11.3 (b) at P = 75 (0.95 to 1.00 by the same reasoning) were my proposals; the Team Lead confirmed them (D-0010, F-0161 option 1) |
| series count k and pairs per series n_s per judged configuration (v5.1; v5: pair minimums); set in v6 | rules 2b, 2c | derived, with a chosen floor of k ≥ 3 at every threshold-judged configuration (F-0181, Team Lead's ruling) | CALC-011 v3, S3 step 5 and Conclusions item 6: pooled S1 to S3, σ_p 0.0372, σ_c 0, option A; reproduced exactly by QA-RERUN-CALC-011 (v2 addendum). 11.6.1 (9); table in 11.1 rule 2b |
| judged statistic M ± 2 × SE over fresh worker-pair series (v5.1) | rules 2, 2c; 11.6.1 (3) | chosen (F-0177 option 1, with option 2's between-series term as the variance model) | CALC-011 v1 and QA-RERUN-CALC-011: 7 of 28 A/A series beyond 2 × RSE from 1 in each run (about 1.4 expected); SD of (median − 1) / RSE 3.2 and 1.9. One series' RSE leaves out a per-process-pair offset |
| σ_b; position bias b̂; A/A acceptance \|b̂\| ≤ 2 SE (v5.1; confirmed in v6) | rule 2a; 11.6.1 (7), (8) | measured (CALC-011 v2 from 56 A/A series; v3 from 96, S1 to S3) and chosen (the test) | replaces v4's ±0.02, which is tighter than one A/A median's own precision (2 × RSE 3.6% to 5.7%), so its pass or fail was mostly chance (F-0177 item 2) |
| χ²_{k−1, 0.99} consistency check (v5.1) | 11.6.1 (10) | chosen | 1% false alarm per configuration when the variance model holds; it protects against σ_b being underestimated |
| at least 10 s timed in all | rule 2 | derived, then rounded up | for RSE ≤ 3.5% at the stability limit: n ≥ (0.93 × 0.25 / 0.035)² ≈ 44; at the headline median of 0.188 s (CALC-002 item 1) that is 8.3 s; I set 10 s, giving n = 54 at the headline |
| RSE target 3.5% per median | rule 2 | chosen | a speed-up's RSE is then about √2 × 3.5% ≈ 5%, so a measured headline carries a two-standard-error band of about ±10%, small against the gap between the 1.3 bar and no gain |
| factor 0.93 in RSE ≈ 0.93 × (IQR / median) / √n | 1.3, rule 2 | derived | the median of n normal samples has standard error 1.2533 σ / √n, and σ ≈ IQR / 1.349; 1.2533 / 1.349 = 0.93. Timing samples are skewed by slow repeats, so this is an approximation; the calibration of rule 8 checks it |
| stability limit 0.25 on IQR / median (v4: of the pair ratios; confirmed in v6: 0 of 24 configurations flagged after reruns in CALC-011 v1, 1 of 40 S3 series above it) | rule 3 | derived from data (per version, v3) | CALC-002 item 1, one thread, 24 fully timed configurations: 21 have IQR / median from 1.1% to 22.5% (median of all 24: 9.8%); the other three are 45.0% (240 core, 8 cycles, P = 1), 54.3% (560, 1 cycle, P = 1) and 65.7% (240, 8 cycles, P = 16). 0.25 lies in the gap, above the largest regular value with a margin of 2.5 points and well below the outliers. The headline case (20.9%) is judged |
| one rerun | rule 3 | chosen | as v2; a second failure goes to the Team Lead rather than to more automatic reruns |
| more than 3 of 24 flagged triggers a report | rule 8 | chosen | equals the count above 0.25 in CALC-002 |
| stalls of 10 to 35 times the median | rule 6 | measured in an earlier run, recorded only in words | CALC-002 Conclusions item 6 and its limitation cell; not in its tables. v2 quoted "about 80 times (119 s against 1.51 s)" from F-0061, which I cannot trace to CALC-002 v2 |
| P = 1, 10, 75, 100, 300 | 11.2 | customer (75, 100: B-10.8) and chosen (1, 10, 300 show the trend) | — |
| 1.10 | 11.2 | customer | B-10.8 ("about 10%") |
| 2% for the checks alone | 11.2 | chosen | a fifth of the 10% budget, leaving the rest for the version stamp and diagnostics; CALC-004 measures it |
| CALC-004 budget about 11.3 minutes | 11.2 | derived | Σ [warm-up + max(7m, 10 s)] over the grid, from CALC-002 one-thread medians; P = 10, 100 and 300 estimated from CALC-002's cost per loading (about 2.1 to 2.5, 17 to 20 and 35 to 38 ms per loading at P ≥ 64 on the 240, 560 and 764 cores) |
| probability about 1.3% of a false fail at 1.10 | 11.2 | derived, **only where n ≈ 54** (median ≤ about 0.185 s) (F-0154); **indicative from v6**: one series, without σ_b, not the M ± 2 × SE rule | ratio RSE at the limit, √2 × 0.93 × 0.25 / √54 = 4.5%; 0.10 / 0.045 = 2.2 standard errors |
| ratio RSE about 5.2% and false fail about 2.7% at n = 40; about 11.6% at n = 8 | 11.2 | derived (v5, F-0163); **indicative from v6** (as above) | √2 × 0.93 × 0.25 / √40 = 5.2%, 1 − Φ(0.10 / 0.052) ≈ 0.027; √2 × 0.93 × 0.25 / √8 = 11.6%. n = 40 to 48 for `evaluate_patterns` on the 240 core at P = 100 (median about 0.21 to 0.25 s from CALC-002's 2.1 to 2.5 ms per loading) |
| ratio RSE ≤ about 4.6% where the 7-pair floor binds; about 12.4% and 20% false-fail at the limit with n = 7 | 11.2 | derived (F-0154); **indicative from v6** (as above) | √2 × 0.93 × 0.092 / √7 = 4.6% at CALC-002's largest IQR / median (9.2%) among those configurations; √2 × 0.93 × 0.25 / √7 = 12.4%, 1 − Φ(0.10 / 0.124) ≈ 0.21. Covered by the unresolved band rule of 11.2 |
| headline: 240 core, P = 75, one cycle | 11.3 | customer (B-10.2) and chosen (one cycle) | one cycle is a good proxy (next row) |
| 7.6 to 8.5 (dense products, 8 versus 1 cycle); within 13% | 11.3 | measured | CALC-002 item 2 table (products 23264/3008 … 67022/7912) and sanity check 5 (time ratio over product ratio 0.87 to 1.08) |
| `default_rng(2026)`, nested populations | 11.2, 11.3 | chosen | same as CALC-002's configuration cell, so populations match the baseline profile |
| P = 1, 16, 64, 75, 256; 1 and 8 cycles | 11.3 | customer (B-10.2) and chosen (CALC-002's grid) | — |
| 8-cycle coverage and the long-run cell | 11.3 | chosen | Team Lead's decision on F-0060 (options 1 and 3) |
| 2292 s (38.2 minutes) per candidate, planned; cap 2,500 s (v6; v4 to v5.1: about 20 minutes) | 11.3 | derived (v6); the cap is the Team Lead's (D-0010). Historical for M3 (v7, F-0241): the full grid was not run | CALC-011 v3 S3 step 5: judged grid 2206 s plus the 11.7 series 86 s, at A/A call times; plus a 40 s profile run, 2332 s. Default-thread runs moved out of WT-2 (rule 6). v4's 2 × 423 s grid with 2.6 minutes of default-thread runs per version is superseded |
| default-thread information runs 153 s per version (v3: 187 s) | 11.3 | derived (F-0154) | 8 × 19.1 s, the sum of CALC-002's 15 default-thread one-cycle medians; 187 s = 8 × 23.3 s is the one-thread sum, an upper estimate |
| 1.1 (class N) and 1.3 (class S) on the headline | 11.3 (a) | customer (decision #13, F-0080 B) | judged on the median paired ratio; the median's interval must lie above 1.0 (v5, F-0157; the F-0080 triage note's band condition, team side) |
| float32 class S unless shown class N | 7.5, 11.3, 11.4 | customer (decision #13); the one- and four-thread and reversed-order conditions are chosen (summation-order sensitivity) | — |
| 5% cost limit for per-loading convergence | 11.7 | customer (decision #13) | median paired cost ratio ≤ 1.05 |
| 1.37x per solve needed for 1.3x per evaluation | 11.3 | derived | Amdahl: 1 / (0.14 + 0.86 / s) = 1.3 gives s ≈ 1.37, with 86% of the headline time in `power_iteration` (CALC-002 Conclusions item 2) |
| long-run cell about 22 minutes per version | 11.3 | derived | 8 × (9.70 + 10.63 + 34.35 + 20.19 + 22.11 + 68.89 s), CALC-002 item 1 single instrumented runs |
| 1.0 at P = 75 and 0.95 at P ≥ 16 on 560 and 764 | 11.3 (b) | chosen | D-0004 note 6 |
| band condition on rule (b), in paired terms (v5: on the median's interval, F-0157; v4: on the IQR band) | 11.3 (b) | chosen, reason derived; Team Lead's F-0128 and F-0157 decisions | 560 core, P = 64, one cycle: IQR / median 20.8% (CALC-002 item 1), n = 8, ratio RSE 9.7%, false slowdown about 30% without it (F-0128) |
| expected speed-ups of the candidates; slow-down factors of the ruled-out methods | 11.3, 11.4 | literature estimate (v5, F-0164; revised in v6) | RES-LIT-002 v4 sec. 1.3 (its precision statement), secs. 1.4 and 1.5 (graded Weak); not from CALC-002. Time factors are single-run time ratios, read as direction only and only where large (sec. 1.3). C1's 1.2 to 1.3 and C1a's 1.0, 1.58 and 2.3 are step-count ratios (deterministic), not time factors (F-0145, F-0164). C1a's 2.3 and 1.58 are as QA's F-0164 reopening quotes them; I do not say which core or baseline the 122 steps belong to (v6.2, F-0213). Wielandt: slower in every recorded CALC-005 run; no run range is stated, and CALC-005 v1 and v2 are cited (v6.2, F-0213) |
| C1 at most about 1.05x per evaluation | 11.4 | derived (estimate) | CALC-002 item 3 at the headline: SDM 2.8% of time; first Haling solve ≈ 34.2% × 37 / (20.3 × 60) ≈ 1.0%; state-0 ARO ≈ 13.4% × 37 / (33.3 × 15) ≈ 1.0% (iterations of a flat start taken as the site's maximum, item 2); 1 / (1 − 0.048) ≈ 1.05 |
| 5% tie window | 11.5 step 3 | chosen; checked in v6 (derived) | at the v6 headline design (3 × 65, planned 2 × SE 5.44%, CALC-011 v3) one reading has SE 2.72%. Two independent readings differ with SE √2 × 2.72% = 3.85%, so 5% is about 1.3 of those standard errors, and the measurement does not tell two such candidates apart |
| σ_b = 0.0371, σ_p = 0.0372, σ_c = 0 (90% interval 0 to 0.0188), b̂ = +0.0018 (v6) | 11.6.1 (3), (7), (9), (10) | measured | CALC-011 v3, S3 step 3: pooled S1 to S3, 96 series in 24 configurations; 90% intervals from 4000 configuration-cluster resamples (seed 11); reproduced by QA-RERUN-CALC-011 (v2 addendum) with QA's own code |
| σ_p (0.0372) used for σ_b (0.0371) in judging and planning (v6; kept in v6.1) | 11.6.1 (3), (9) | chosen | the larger of the two per-series terms, so the interval is at least as wide as case (i)'s model needs; kept so that no count changes |
| reading of "upper 90% bound": one-sided 90% upper bound, the 90th bootstrap percentile (v6 proposal; ruled in v6.1) | 11.6.1 (7) | Team Lead's ruling (D-0011, F-0190) | 0.0163 (2 × = 0.0327 < 0.035) with S3's permutation p = 0.949, so case (i). The 95th percentile (0.0188) is printed beside it in CALC-011 v3.1. No count depends on the choice |
| export slots crossed with spawn order, cycle of four series (v6) | rule 2c; 11.6.1 (12) | chosen | F-0187 option 1. CALC-011 v3 S3 step 2: path effect −0.147 (SE 0.025) at 560 / P = 16; path × configuration p = 0.0005; swapping the two folders cancelled it in S3's means (p = 0.949) |
| q_r from the nearest measured configuration; pooled between-series term; k ≥ 3 (v6) | rule 2b | chosen (Team Lead's ruling on F-0179, option 1 with a floor) | CALC-011 measured only the 24 grid configurations and the headline A/A series |
| replacement series in the replaced series' cell, after the planned series; hash-checked byte copies for exports that are not commits; 11.7 item 3 for item 1 only; a candidate's 11.7 series in WT-P (v6.2) | 11.1 rule 2c; 11.3; 11.7 | chosen (Team Lead's ruling on F-0208, option 1, D-0012) | the worker's choices in D-0011 (F-0208): the same cell keeps each configuration's mix of cells; 4,055 files hashed in D-0011 with 0 mismatches |
| P = 1 information series about 22 s each, including WT-2's P = 1 series of L4 (v7, F-0241); WT-P about 220 s plus 86 s per candidate (v6.2) | 11.1 rule 2c; 11.3; 11.7 | planning estimate, not a judged result (v6.3; Team Lead's ruling on F-0229, option 2). It supports no decision, so no notebook is kept; the measured times go into CALC-007 | rule 2's 10 s of R binds where a call is under 1.43 s; a headline series is 86 s / 4 = 21.5 s by the same accounting; 560 / P = 75 98 s / 4, 764 / P = 75 136 s / 3 (rule 2b table). Measured (CALC-007 v4): WT-P 217 s; L4's P = 1 series 25 to 44 s, longer on the C side because L4 is slower |
| pre-check pass rule (v7): Lv's t_v0 / t of pooled medians ≥ 0.80 at 240 / P = 75; everything else information; a standing step before any judged window. (v6.2 to v6.3: the D-0012 three-condition rule, now historical) | 11.3; 11.1 rule 2c | Team Lead's ruling (D-0013 v2, F-0244; written in for F-0247, D-0014) | F-0225: with the engine overhead, Lv's D-0009 export (`pl-cheb-v0`) gave 0.53; a real PL cost is for 11.7's judged rule. Measured: 0.944 (CALC-007 v4) |
| V-13 outright for a new solve method: \|Δk\| ≤ 1e-6 and max \|Δφ\| ≤ 1e-4 on every map of the adversarial set, no cap hit (v6.3) | 2.4; 6.4 V-13; 6.6; 11.3 (d); 11.4 | customer (decision #14); the thresholds are V-13's existing ones | — |
| name-offset A/A run at the headline only, 4 × 65, about 86 s, in WT-AA (v6.3) | 11.1 rule 2c; 11.6.1 (12) | Team Lead's ruling (F-0210, D-0011; scope reduced in D-0013); 4 × 65 is the rule 2b headline row for 4 series; 86 s is a planning estimate | — |
| bound on g: \|g\| ≤ 0.055 (0.0547) at the headline (v7) | 11.1 rule 2c; 11.6.1 (12); 11.7 | measured | CALC-007 v4, WT-AA: M 0.9854, SE 0.0200, \|M − 1\| + 2 × SE. Information for the Team Lead only; enters no verdict (Team Lead's ruling on F-0246, option 1, D-0014) |
| a fresh headline A/A run in WT-m at M4.11, with its own bound (v7; v7.2: not run, decision #16) | 11.1 rule 2c; 11.7 | Team Lead's ruling (F-0246, D-0014) | an independent check of g in the product layout at no extra window |
| M4 pre-check (v7.1): one short unpaired series of each version in the window (5 fresh processes × (1 warm-up + 5 timed calls)) at 240 / P = 75; pass when t_ref / t_test of pooled medians ≥ 0.80; everything else information; before WT-b, WT-d and WT-h (v7.2), not before the suite-runtime windows | 11.3; 11.1 rule 2c | Team Lead's ruling (F-0251 item 2, D-0015); the 5 × 5 series design is chosen | 0.80 and the gate's purpose are those of the M3 rule. 5 processes × 5 calls is the M3 pre-check's design at P = 75, which ran and passed (CALC-007 v4) |
| headline A/A run in the product layout at the start of WT-m and of WT-n, 4 × 65, about 86 s each (v7.1; v7.2: not run, WT-m and WT-n removed, decision #16) | 11.1 rule 2c; 11.7 | the Planner's plan (PLAN-TASKS-001 v6), ruled by the Team Lead (F-0251 item 3, D-0015); 4 × 65 is the rule 2b row of the 11.7 series; 86 s is a planning estimate | its bound is information only (F-0246 option 1) |
| WT-h threshold B_h = 1.10 at every judged row (v7.2) | 11.2 | Team Lead's ruling on F-0255 under decision #16 (D-0016); 1.10 is the hardening budget (B-10.8) | no step with a timed cost lands in 2.0.0; the hot worth's work change is shown by CALC-009's exact counts, with the 2% wording in CALC-004 (F-0255 item 2) |
| setup cost from the median of 7 builds | 11.3 item 4 | chosen | CALC-002 item 3: builds take 3 to 26 ms, under 1% of a P = 75 evaluation, so 7 repeats suffice |

### 11.6.1 Precision rules, defined once (v5; F-0157, RCR-002 cause C; values set in v6)
Each precision rule of section 11 is defined here, once, with its formula. Every other section, notebook, dispatch and review cites this subsection by number and does not restate it. A notebook that applies a rule uses exactly this formula in code. A derived bound states the range of n where it holds.

For a series of n pair ratios (speed-up ratios r_i or cost ratios c_i, 11.1 rule 2) with median m and quartiles Q1, Q3 (`numpy.percentile`, default linear interpolation):
1. **RSE of the median (paired, judged):** RSE = 0.93 × ((Q3 − Q1) / m) / √n, as a fraction of m. 0.93 = 1.2533 / 1.349 (normal approximation; basis row below). CALC-011 v1 found the formula and a bootstrap agree within about 10% (item 2).
2. **Ratio RSE from two independent sides (estimate only, used for budgets and noise cases, never judged):** √2 × 0.93 × q / √n, with q the per-version IQR / median.
3. **Two-standard-error interval (judged; v5.1, F-0177; σ_c term in v6, F-0180).** A judged configuration has k series (11.1 rule 2c), with medians m_1 … m_k and within-series RSE_1 … RSE_k by (1). Its judged number is **M = (m_1 + … + m_k) / k**, the mean of the series medians. Wherever 11.2, 11.3, 11.5 and 11.7 say "the median" (r, c) of a judged configuration, they mean M. Its standard error, in ratio units, is
   SE = √[σ_c² + (σ_p² + w̄²) / k], with w̄² = (1/k) Σ_j (RSE_j × m_j)²,
   and σ_p and σ_c from (7). σ_p is the part of the between-series offset that is new with each series, and it averages down over k. σ_c is the part fixed by the configuration, which does not. With σ_c = 0 and σ_p = σ_b this is v5.1's SE = √[(σ_b² + w̄²) / k]. **Values in use (v6): σ_c = 0 and σ_p = 0.0372** (7). If the check of (10) fails, SE is the larger of this and √[σ_c² + s_k² / k]. The interval is [M − 2 × SE, M + 2 × SE], written "M ± 2 × SE". A value is **clearly above** a threshold T when M − 2 × SE > T, and **clearly below** it when M + 2 × SE < T. Otherwise, where the rule's median condition fails, it is **unresolved**, with the rerun-then-Team-Lead path of 11.1 rule 3.
   *v5 (superseded):* one series, [m × (1 − 2 × RSE), m × (1 + 2 × RSE)]. It is still reported per series, but it is not judged, because it leaves out σ_b.
4. **Band half-width δ (reported, not judged since v5):** δ = max(1 − Q1, Q3 − 1) of the A/A pair ratios (11.1 rule 2a).
5. **Resolving power:** 2 × SE for the judged series design (3); 2 × RSE for one series alone (it understates, F-0177); δ for a band test.
6. **Gap g of a rule:** the distance between the threshold the rule judges and the value it must tell it apart from: 0.10 for the 1.1x bar (1.0 to 1.1); 0.05 for the 5% cost limit (1.00 to 1.05) and for the 0.95 threshold of 11.3 (b) (0.95 to 1.00). Also 0.10 for the 1.10 budget of 11.2 (1.00 to 1.10), and 0.05 for the 1.0 threshold of 11.3 (b) at P = 75 (0.95 to 1.00). The Team Lead confirmed both (D-0010, F-0161).
7. **Between-series terms σ_b, σ_p and σ_c (v5.1, F-0177; split and values in v6, F-0180).**
   - **σ_b** is the scatter of the offset that each fresh pair of worker processes carries, in ratio units. It is estimated from N A/A series j (both sides v0, so the true ratio is 1) by the method of moments: σ_b² = max(0, (1 / (N − 1)) Σ_j [(m_j − 1 − b̂)² − (RSE_j × m_j)²]), with b̂ from (8).
   - **σ_p and σ_c** split σ_b by the method of moments of CALC-011 v2 Step 6, whose bias correction QA checked. σ_p is the part that is new with each series. It comes from the scatter of the series within each configuration, less their within-series terms. σ_c = √max(0, σ_b² − σ_p²) is the part that repeats within a configuration.
   - **Values (v6; CALC-011 v3, S3 step 3; pooled S1 to S3, N = 96 series in 24 configurations; 90% configuration-cluster bootstrap intervals in brackets):** σ_b = 0.0371 (0.0234 to 0.0482); σ_p = 0.0372 (0.0211 to 0.0507); σ_c = 0 (0 to 0.0188); b̂ = +0.0018. The pooled values are used, not values per call-length class: the long class's 0 rested on 14 series at n = 7 (F-0181, Team Lead's ruling).
   - **In use:** σ_c = 0, and σ_p = 0.0372 in (3), (9), (10) and (12). 0.0372 is the larger of σ_p and σ_b, so it serves both readings below.
   - **Case verdict (D-0010 section 3).** S3's configuration means do not differ under alternation (permutation p = 0.949). No order or path main effect is clear (order −0.014, SE 0.015; path −0.029, SE 0.015, 1.94 SE). So the verdict is case (i) or case (iii), depending on how "2 × the upper 90% bound of the pooled σ_c is below 0.035" is read:
     - as a one-sided 90% upper bound (the 90th bootstrap percentile, 0.0163; 2 × = 0.0327), case (i) holds;
     - as the upper end of a two-sided 90% interval (the 95th percentile, 0.0188; 2 × = 0.0377, CALC-011 v3's reading), case (iii) holds by the default branch.

     **Ruled (v6.1; Team Lead, D-0011, F-0190): the one-sided reading, so case (i) holds.** The model is v5.1's with σ_c = 0. The values in use and the counts of 11.1 rule 2b are unchanged. v6's fallback for an unresolvable gap (case (iii) only) is deleted from 11.3 (b) and 11.7. A pre-stated decision rule names its statistic exactly (percentile; one- or two-sided).
   - **If a later pool changes the verdict.** Should a revision of these values (Updates, below) give a σ_c whose 2σ_c reaches a gap, no k resolves that gap. I would then raise it to the Team Lead; v6.1 holds no fallback for it.
   - **Updates.** Each later A/A run adds its series to the pool, and I revise these values in a spec revision. A failed check of (10) also sends its configuration's series to the pool.
8. **Position bias b̂ (v5.1).** b̂ = (1/N) Σ_j (m_j − 1) over the A/A series of a case. Its standard error is √[(σ_b² + w̄²) / N], with w̄² as in (3) over those series. This is the test of 11.1 rule 2a's A/A acceptance: |b̂| ≤ 2 × its standard error. It is applied at the headline and at 560 / P = 64, and is reported pooled over all A/A series.
9. **Design rule for k and n_s (11.1 rule 2b; replaces v5's pair minimum; values set in v6).** For a configuration with expected pair-ratio IQR / median q_r, the planned standard error is SE(k, n_s) = √[σ_c² + (σ_p² + (0.93 × q_r / √n_s)²) / k] (ratios near 1). Choose k and n_s with 2 × SE(k, n_s) < g. Since the σ_p term does not fall with n_s, **k > (2 × σ_p / g)² / (1 − (2 × σ_c / g)²)** is necessary, whatever n_s is, and no k is enough when 2σ_c ≥ g. **At every threshold-judged configuration, k ≥ 3** (F-0181). n_s is at least rule 2's own pair count at the configuration ("option A"). Among the (k, n_s) that meet the rule, prefer the one with the least total time, counting the per-series overhead of starting and warming up two workers (CALC-011 v2 Step 7). q_r for planning is the largest series q_r of the configuration in S1 to S3, capped at 0.25. A configuration that CALC-011 did not measure borrows q_r from the nearest measured one (11.1 rule 2b, F-0179). The v6 values are in the table of 11.1 rule 2b.
10. **Consistency check on each judged configuration (v5.1; σ_p in v6).** With k ≥ 3, compare the observed variance of the series medians, s_k², with the variance the model expects, σ_p² + w̄². (σ_c is common to all series of a configuration, so it adds no scatter between them.) If s_k² > (σ_p² + w̄²) × χ²_{k−1, 0.99} / (k − 1), the series scatter more than the calibration allows. Then SE uses s_k (3), the configuration is reported to the Team Lead, and its series go into the pool of (7).
11. *(Deleted in v6.1.)* v6's solver work and work ratio W served only the case (iii) fallbacks of 11.3 (b) and 11.7, which v6.1 deletes (F-0190). The number is kept empty so that (12) keeps its number.
12. **Slot difference D (v6, F-0187).** With R's slot alternated (11.1 rule 2c), D = (mean of the medians of the k_a series with R in slot a) − (mean of the k_b series with R in slot b). It shows a slot offset f and the slot-varying part of a folder offset h; it cannot show an offset g tied to a version's folder name in both slots (11.1 rule 2c; v6.1). Its standard error is √[(σ_p² + w̄_a²) / k_a + (σ_p² + w̄_b²) / k_b], with w̄_a² and w̄_b² as in (3) over each group. D is reported for every judged configuration. If |D| > 2 × its standard error, the configuration is reported to the Team Lead with M, both slot means and the check of (10), as for a failed check. When k is odd, M carries at most |D| / (2k) of a slot offset. **Bound on g (entered in v7; F-0210).** D cannot show g, so g is bounded by a name-offset A/A run at the headline only (11.1 rule 2c): |g| ≤ |M − 1| + 2 × SE of that run. **Value: |g| ≤ 0.055 (0.0547) at 240 / P = 75 / 1, from WT-AA of D-0013** (CALC-007 v4). The 11.7 item 1 reading states this bound beside its interval. The bound is information for the Team Lead and enters no verdict. Where it reaches the reading's gap, the reading says so in words (11.1 rule 2c; F-0246 option 1). M4.11's window WT-m makes its own bound (11.7). Other judged readings carry an unmeasured g.

### 11.7 M3.6: the cost of per-loading convergence (decision #13; F-0021)
**What is timed.** "PL" is per-row stopping (2.5) behind the prototype seam of M3.3 (`build/prototypes/solver/`), on a v0 export, as a lean export (2.4, 11.4; v6.2, F-0225). The series run in the M3.6 timing window (WT-P), and each pair of versions compared below runs inside it (11.1 rules 2c and 5; F-0189):
1. **Judged series:** PL on v0's method against v0, at the headline case (240 core, P = 75, one cycle): 4 series of at least 65 pairs, paired under 11.1 rules 2 and 2c (rule 2b). Its interval is stated with the bound on g from the WT-AA name-offset A/A run beside it (11.1 rule 2c, 11.6.1 (12); v6.3, F-0210). **Result (v7; CALC-007 v4, WT-P):** c = 1.038, [c_lo, c_hi] = [0.998, 1.078], with |g| ≤ 0.055 beside it, so the cost is within the limit. QA's repeat (QA-RERUN-CALC-007, WT-4) gave c = 1.035, [0.996, 1.075].
2. **For each candidate that proceeds under 11.3** (v6.3: under decision #14 only C4 is admissible, 11.4): that candidate with PL against the same candidate without it, at the headline, under the same rules. It takes the headline values, 4 × 65 (F-0179). It runs and is counted in WT-P, not WT-2 (v6.2, F-0208 item 4). Once M3.3 selects, the series that matches what will be in place when per-loading convergence lands is the judged one (5.6: after a class S solver, if one is selected; otherwise v0's method or a class N method). **v7: does not arise.** No candidate proceeds (11.5), so no item 2 series was run. Item 1 (v0's method) is the series that matches what will be in place.
3. **For information, for item 1 only** (PL on v0's method against v0; v6.2, F-0208 item 3): the 560 and 764 cores at P = 75, one cycle, and P = 1 on each core, one series each. Planned times per series, at A/A call times: about 25 s at 560 / P = 75, about 45 s at 764 / P = 75, and about 22 s at each P = 1 configuration (11.3, Budget). These are planning estimates, not judged results; the measured times go into CALC-007 (v6.3, F-0229 option 2). **Measured (v7; CALC-007 v4), cost c = t_Lv / t_v0, information:** 0.950 at 560 / P = 75 and 0.907 at 764 / P = 75 (savings); 1.155, 1.146 and 1.181 at P = 1 on the 240, 560 and 764 cores.

**Cost rule (decision #13; judged on M ± 2 × SE from v5.1, 11.6.1 (3)).** c is M of the paired cost ratios t_PL / t_ref, that is the mean of the series medians. It is stated with each series' Q1 and Q3 and with its two-standard-error interval [c_lo, c_hi] = M ∓ 2 × SE.
- **Within the limit:** c ≤ **1.05**.
- **Clearly over:** the whole interval lies above 1.05 (c_lo > 1.05).
- **Unresolved:** c > 1.05 with c_lo ≤ 1.05: rerun once under 11.1 rule 3, then the Team Lead decides.
- **Series count:** gap 0.05; 4 × 65 at the headline, planned 2 × SE 4.71% (11.1 rule 2b). If a window cannot reach it (risk R10), the notebook states its resolving power (2 × SE), and the Team Lead decides.
- A saving (c < 1) is possible, because finished rows leave the products, and is reported as such.
- **The bound on g beside the reading (v7; Team Lead's ruling on F-0246, option 1).** The bound is information for the Team Lead. The verdict stays on the cost rule as written, and the bound does not move c, c_lo or c_hi. Where the bound reaches the gap (bound ≥ 0.05), the reading says so in words. It gives the range the true cost could take if g were as large as its bound (c − bound to c + bound).
- **The M3.6 reading, in those words.** The cost is within the limit (c = 1.038 ≤ 1.05). The bound on g (0.055) reaches the 0.05 gap. So if g were as large as its bound, the true cost could lie anywhere from about 0.98 to 1.09. These runs show that the cost is not clearly over 1.05. They do not show that it is below 1.05.

v6's fallback for an unresolvable 0.05 gap (case (iii) only) is deleted in v6.1: the Team Lead ruled case (i) (F-0190, 11.6.1 (7)). The 5% limit, the 1.1x and 1.3x bars and Decision 2's fail path are unchanged.

**The rest of the adoption rule** (2.5): the class S limits of 7.5 on the regression cases and the adversarial set (CALC-008 limits, M3.4), as a final verdict under the five-mode rule of 7.5 (all five modes give it; a verdict that differs between modes holds adoption until Pete chooses the rule, F-0191; v6.1), CALC-012 at round-off level (R3, 6.9), and no delay to the final version. The Team Lead makes the call and records it (M3.6). M4.11 re-times the product version under the same rule before the step's report (CALC-013) is final. (v7.2: M4.11 is not run, decision #16.)

**The M4.11 re-time (window WT-m; v7, F-0246 ruling; v7.1, F-0251 items 2, 3 and 6). Not run (v7.2):** decision #16 removes M4.11, WT-m and WT-n, and WT-h no longer uses a c_m (11.2). The v7.1 design follows as the record. WT-m times the product's per-loading convergence step (`2.0.0-dev.2`) against the version it replaces (`2.0.0-dev.1`), at the headline, 4 × 65, under the cost rule above. Three steps run in this order:
1. the M4 pre-check (11.3), in its own short window just before, with `2.0.0-dev.1` as the reference version and `2.0.0-dev.2` as the version under test;
2. the product-layout A/A run of 11.1 rule 2c: `2.0.0-dev.2` against a byte-identical copy of itself, 4 × 65, with its rule fixed before the run;
3. the judged series.

WT-m reports its own bound on g beside the M4.11 reading, used as above. This checks g again in a different folder layout, at no extra window. QA's rerun in WT-n runs the same three steps and states its own bound beside its repeat. WT-m's c is c_m, the cost that WT-h's threshold uses (11.2, "Basis on 2.0.0"). This reading, in CALC-013 item 8, is where the cost of per-loading convergence is reported. CALC-014 has no speed-up section (7.7).

**Decision #15 (v7; F-0240).** Pete chose "No, use its own rule" (`log/decisions.md` row 15). Decision #14's V-13 outright rule does not apply to per-loading convergence. Per-loading convergence is judged by the rule above and 2.5 (decision #13). **Adopted (the Team Lead's T-M3.6-8 decision, D-0014):** per-loading convergence on v0's method goes into the final version, as `2.0.0-dev.2` at M4.11 (2.5, 5.6).

**Decision #16: not adopted (v7.2).** At the M3 gate Pete chose option B, "Proceed without per-loading conv." (`log/decisions.md` row 16). Per-loading convergence passed its rule (the M3.6 reading above) but was not chosen. The M3.6 reading stays as the record of M3. Option C applies (2.5, 12).

## 12. Documentation hooks and literature (AC-4, AC-7, AC-11 to AC-14)

- The Writer uses section 8 as the record of what the code does, for the model version the manual describes (B-11.2). Provenance per input follows RES-LIT-001 section 9, with F-0001 and F-0005 wording set by decisions #3 and #5 and F-0002 wording as triaged.
- **AC-12 diffusion-parameter appendix (B-11.5, decision #6):** source text RES-LIT-001 section 3 and F-0002: the one-group values of 8.3 (D, Σa, L² = 100 and 70.5 cm², α = 0.85, γ = 0.040541) against two-group BWR assembly constants (R15: D1 about 1.39 to 1.45 cm, D2 about 0.37 to 0.39 cm), the plausibility reasoning (hot L² plausible for a voided BWR, cold somewhat high), modern codes' explicit reflectors (R16, R17), and the toy-problem caveat. Glossary: diffusion area, migration area, albedo.
- **AC-13 CPR-equivalent note (B-11.6, decision #5):** source RES-LIT-002 section 3 as corrected by QA-CIT-002 (F-0053), numbers from CALC-005 (F-0040). It gives the definitions (critical power, CPR, OLMCPR, SLMCPR, MFLCPR), the sources' values with their source type (R30 NRC training manual; R47 to R49 docketed vendor licensing documents, Moderate grade), the formula P_lim = P_peak / MFLCPR, the result (about 8.5 MWt, range about 7.4 to 9.8; allowance about 1.8 against the model's 1.96), the stated assumptions, and that 9.0 MWt stays.
- **AC-14 research rationale (B-11.7, decision #10).** The manual records:
  1. *Hot worth:* 0.22 and its range; the six R8/R9 lattices (five designs), codes and conditions; the linear interpolation to 45% void and the curvature check; the BOL-with-gadolinia caveat (R46 trend); how the model applies the worth (8.5); and that the cold worth stays 0.16 with its R8 basis. Sources: RES-LIT-002 §2, QA-CIT-002 §2, CALC-005.
  2. *Solver-method choice:* why nodal and CMFD methods were not adopted (they change the discretisation, move k by hundreds of pcm on GA-like loadings, lose the shared operator, and are not faster at the same mesh: RES-LIT-002 §1.2, §1.4 C6 and C7, §4); which candidates were timed (11.4) and how (11.1, 11.3); decision #14's rule that a new method must pass V-13 outright, and the candidates it excluded (11.4; v6.3); the measured speeds and the outcome: no candidate passed, so v0's method stays (11.5; v7), with the speed table of CALC-007 v5 (Conclusions item 2), in which C4 ran at 0.15 of v0's speed against its 1.3x bar; the decision #9 allowance (20 pcm, 0.5%), which no adopted method needed; and the coarse-mesh error the method does not change (6.7). Sources: CALC-007, CALC-002, RES-LIT-002 §1.
  3. *CPR back-calculation:* as the AC-13 note, with the reason 9.0 MWt stays (decision #5).
- **Flux error on slow-converging loadings (v6.3; decision #14, F-0142, F-0143).** The manual states today's numbers and their known flux error, in plain words. Some loadings, mostly rodded maps, have a dominance ratio above the Chebyshev bound β of 8.8, on all three cores (largest found in CALC-006 v1: 0.979 to 0.988 on the 240 core, up to 0.999 on the 764 core). On these the GA-path solve converges more slowly than β assumes. k-eff stays within 1e-6 of the converged value (largest difference 1.1e-7 over 4,482 solves), but the flux, and so the bundle power, can be about 1e-4 from it: 1.008e-4 on the worst loading found (764 core, hot rodded), 0.8% over the V-13 limit of 1e-4. **(v7.7; final under decision #17, v7.15.)** That figure is the flat-started solve of the verification runs. On the GA path the same map is solved warm started, and CALC-006 v4 measured 1.0296e-4 there, 3.0% over the limit (F-0287). These are the 1.x figures. The manual describes 2.0.0, so it gives them only as history, next to the 2.0.0 numbers below. The error grows with how far the ratio is above β, so a loading reached by chance could be somewhat worse. The model keeps these numbers. The stored adversarial set stays a standing check, and a new solve method is adopted only if it passes V-13 outright on it (2.4). Per-loading convergence does not change this error. It gives v0's V-13 result exactly, and it is judged by its own rule (2.5; decision #15, v7). Sources: CALC-006 v1, F-0142, F-0143, decision #14. **Decision #17, option (0) (v7.8; final in v7.15; 6.6.1).** The manual describes 2.0.0 (*Versions*, below), and 2.0.0 carries the hot worth step's numbers. So the manual documents, for 2.0.0, the eight 764 maps of 6.6.1: that they are the most deeply rodded hot maps of the 764 core, found by the adversarial search; each map's flux error, warm started (as the GA path solves it) and flat started; the worst, 2.2234e-4 (set 330, warm started, about 2.2 times the 1e-4 limit); that k-eff stays within 1e-6 (largest difference 8.6e-8); and that every other map meets 1e-4. The v0 and 1.0.0 figures above become history. The user guide states the same numbers in short (decision #17: "the manual and guide state the measured numbers"). The exact wording the docs must match is in 12.1.2; the Writer removes the docs' "PENDING (decision #17)" marks when the text matches it. Sources: CALC-006 v4.2, F-0299, F-0300; the values at five significant figures from CALC-006 v4.3 (6.6.1, v7.9).
- **Control cells and SDM (v7.18; decisions #18 and #20).** The manual describes the control cells as 8.1 does, and Figure 1 marks the bladed cells and the never-rodded assemblies distinctly on each core it shows. It says plainly that SDM is computed as before and decides no loading's feasibility on 2.0.0 on any core, because every loading that violates SDM also violates bundle power, and why (8.7; v7.19). It does not say that no loading violates SDM. Every number comes from CALC-014 v2, CALC-015, CALC-012 v5 and CALC-006 v5 (SPEC-COMP-M4.13-CELLS 13).
- **Solve-method naming:** after M3.3 the manual names the method in use (B-7.4). If it is still a power iteration with Chebyshev acceleration, the F-0003 wording stands unchanged; F-0024 item 6 follows the M3.3 choice. (v7.2: it is. v0's method stays, without per-loading convergence, decision #16.)
- The manual's Table 6 and Table 7 must match sections 3.1 and 3.4 (they omit `evaluate_loading`, `n_lim`, `E_states`, `E_target`, and the new items; F-0024). From M4.10 they list the names as `toybwr` names.
- **The package split (AC-15, B-11.3, B-12.8; F-0126 option A).**
  - The manual (`docs/bwr-toy/manual/`) describes the model as the package `toybwr`: how to import it, the data files in `toybwr/data/`, `python -m toybwr`, `core_data_path`, the version identifier and the errors. It stays GA-agnostic and does not name `ssga`. It stays where it is; moving it into the package belongs to F-0125 options B or C, not to this spec.
  - The user guide for GA developers (B-11.1) has a short part "From GA code": `ssga.bwr_toy` is the GA's way in and gives the same objects; the two ready-made problems, `register` and `model()` live there; the old `ssga/data/` paths work and hold the same files; and the rebinding rule of 9.5 (patch `toybwr.model`, not `ssga.bwr_toy`).
  - `README.md` (M4.8): the Contents table gains a `toybwr/` row ("the toy BWR core model, separate from the GA code"), and the `ssga/` row says the BWR problems reach the model through `ssga.bwr_toy`; Quick Start gains `python -m pytest toybwr/tests` and `python -m toybwr --reference`.
  - The v2 alias text (an optional `toybwr` that imports `ssga`) is dropped everywhere.
- **For the Writer, v4 (decisions #12 and #13).**
  - *Any optimizer (B-11.3, B-12.10):* the manual presents `toybwr` for any optimizer, with a GA as one use and a one-at-a-time optimizer such as simulated annealing as another, and uses no GA words in new text (9.11).
  - *Using the results in an optimizer:* a short user-guide section that shows the ready-made objectives as result keys (BWR-cost: `shortfall`, `cost`, `cv`; BWR-margin: `shortfall`, `pbpr`, `cv`), and says that a scalar or weighted form is the optimizer's own choice (9.11).
  - *Quick start (B-11.8, F-0023 B):* one sentence telling users to check `n_solve_unconverged` (all zeros expected) and `search_converged` (all True expected) in their results.
  - *Recording the version (B-5.9, 5.7):* save `result["model_version"]` with every saved result; results with different identifiers are not compared together; `analyze.py` refuses a mix unless told otherwise.
  - *Batch dependence (v7.2: option C under decision #16):* per-loading convergence is not in the final version, so the manual states the batch effect in F-0144's option C wording (its option 1, "document"). In the final version a loading's numbers can depend slightly on the other loadings in its batch. On the 560 and 764 cores this goes beyond the B-8.2 limits on power-shape outputs, up to about 1e-3, and on PBPR and the violation sum up to about 5e-4. (v7.4, F-0271) On the 764 core it also goes beyond the B-8.2 limit on exposures in one measured case: `E_states` 2.1e-3 GWd/t against 1e-3 GWd/t, for the 20 slowest-converging loadings in one batch (CALC-012 v3). It does not change k-eff, cycle length, costs or rankings at the measured level. The numbers the manual quotes are those of the M4.12 CALC-012 rerun on the final version (6.9 item 5). B-8.2's scope is not narrowed: F-0144's option 3 was not chosen. *(v7, superseded: with per-loading convergence adopted, the manual would have said there was no batch dependence beyond round-off.)*
  - *Versions:* the manual quotes the numbers of the final version `2.0.0` (B-8.8) and does not describe internal steps.
  - Docstrings: `toybwr/model.py` keeps today's module docstring, minus its harness paragraph (the `evaluate` triple), which moves to the adapter's docstring with the GA glue.
- Literature use in this spec: CMFD terminology [R18, R19, R20]; uncorrected coarse-mesh solves carry discretisation error and early simulators tuned it away [R28, R29] (I report it, section 6.7); power iteration rate and Chebyshev acceleration [R21, R22, R23, R24] (sections 6.6, 6.8, 8.8, 11.4); analytic one-group references [R33, R34] (section 6.4); IAEA 2D not applicable [R25 to R27]; coarse-mesh error on GA-like loadings and why discretisation changes fall outside decision #9 [RES-LIT-002 §1.2; R20, R40, R41, R42] (sections 7.5, 11.4); the candidate shortlist and the methods ruled out [RES-LIT-002 §1.4, §1.5; R21, R23, R36 to R39, R43 to R45] (section 11.4); hot worth [R8, R9, R46; RES-LIT-002 §2] (section 8.5); CPR note [R30, R47 to R49; RES-LIT-002 §3] (section 8.7).
- Departures and choices against the review: (1) I allow only a per-loading adaptive Chebyshev bound, not the population-based bound RES-LIT-002 C1a also mentions, because it would add batch dependence (F-0021; section 2.3). (2) C1b has no reactor-physics source (the review says so); I keep it because the review measured it and M3.3 will measure it again. (3) The review's suggestion to judge convergence on both eigenvalue and source shape [RES-LIT-001 §7.2] is covered by V-12 and by the class checks, without changing the v0 stopping rule, which would change outputs. I adopt no direction the review flags as unpromising.

### 12.1 Text that depended on decision #17 (v7.7; F-0287, F-0293, F-0296 item 2; decided in v7.15)

**Decided (v7.15).** Pete chose option (0) (`log/decisions.md` row 17). For 1.x, option (0) keeps the "Option 1" column below (6.6.1 rule 6). For 2.x, 12.1.1 applies. Options 2 and 3 were not chosen. This section is kept as the record of what was open; nothing in it is provisional now.

*(v7.7 to v7.14:)* Decision #17 was open with Pete. It settles how the GA path's warm-started solves of the known exception (764 core, set index 330, hot rodded map of state 0) are judged: 1.0296e-4 measured warm started, against the 1.008e-4 recorded flat started (F-0287). Until he answers, the team plans on option 1 (D-0021). The final text of each place below waits for the Team Lead's dispatch after the answer.

**The options (F-0287).** (1) Widen decision #14's exception to the warm-started solves of the same map, at the measured number. (2) Keep 1.008e-4 and judge V-13 (b) on flat starts only; warm starts are recorded, not judged. (3) Treat it as a model defect for 2.0.0 (a tighter stop test); 1.0.0 stays bit-identical to v0.

| Place | Text as written, v7.6 to v7.14 (now final for 1.x) | Option 1 (chosen for 1.x, within option (0)) | Option 2 (not chosen) | Option 3 (not chosen) |
|---|---|---|---|---|
| 6.4 V-13 (v7.6) | warm starts of the map judged against 1.0296e-4; flat starts 1.008e-4; all others 1e-4 | stands; the provisional mark goes | warm starts of the map recorded, not judged; 1.008e-4 only | as option 1 or 2 for 1.0.0 (Team Lead picks); the fix's own rule for its version |
| 6.6, the "by more on that case" clause (v7.6) | points to the number for the start type | stands | 1.008e-4 only | as for 6.4 |
| 12, flux-miss guidance to the Writer | 1.008e-4 flat started; 1.0296e-4 on the GA path, warm started | stands | the figure judged is 1.008e-4; the guidance still says that the GA path's warm-started solve of that map was measured at 1.0296e-4, because it says what v0 does (F-0293) | the manual states the fixed version's numbers from the fix's CALC-006 run, and v0's figures as history |
| The manual sentence (Writer; not seen by me) | marked provisional; kept | both figures, as 12 | 1.008e-4 as the judged figure, with the warm-start measurement as in 12 | as 12 under option 3 |
| SPEC-COMP-M4.2-VERIF v1.2 (v1.3 from D-0024), 5 assertion 2, 6.3, 9 | as 6.4, marked provisional | stands | warm starts not judged; the 1.0296e-4 constant goes | rewritten with the fix |
| `test_v13b_seam_fast_subset`, CALC-006 v4.1 (Test Engineer; F-0287) | 1.02965e-4 bound for warm starts, marked PROVISIONAL | stands | warm starts not judged; the constant goes | re-plan (F-0287) |
| 5.6, 7.6, 7.7 and the M4 plan | unchanged | unchanged | unchanged | a new number-moving step (`2.0.0-dev.2`, its baseline and before/after report), so the sequence, SPEC-COMP-M4.12-FINAL and the plan from M4.5 to M4.12 change (D-0021 triage) |

**SPEC-BEH-001's record of decision #14: done (v7.15).** SPEC-BEH-001 v5.3 states the exception on 2.0.0 (B-8.0, B-10.4), quotes decision #17 in section 16 and cites it in `log/decisions.md`. The rest of this paragraph is the v7.7 record. *(v7.7:)* SPEC-BEH-001 was not among my inputs, so I cannot say whether it quotes 1.008e-4. The Team Lead or the Liaison checks. The behaviour layer changes only on a recorded customer decision, so each change below cites decision #17 in `log/decisions.md`:
- **Option 1.** If the record quotes v0's miss as 1.008e-4, or as "one documented miss" without its start type, it needs the warm-started solves of the same map added, at 1.0296e-4, as part of the one accepted exception. If it quotes no number, it needs at most a reference to decision #17. The rule for a new method (pass V-13 outright) does not change.
- **Option 2.** If the record quotes 1.008e-4, the number stands; it needs one clause that the exception is judged on flat-started solves, and that warm-started solves are recorded but not judged. If it describes V-13 (b) as judging every GA-path solve, that clause changes.
- **Option 3.** The record needs to say that v0's exception, at either start type, applies to 1.x only, and that 2.0.0 carries a tighter stop test as a number-moving change with its own model version and report (AC-1). If the fix does not pass V-13 outright, the record also needs the rule that applies to it, which is Pete's call. The behaviour layer's version sequence (if it records one) gains the step.
- **Under every option:** nothing in the record of decision #14 changes until decision #17 is recorded.

### 12.1.1 Option (0) for 2.x (v7.8; F-0299 item 1, F-0300; D-0023; decided in v7.15)

**Decided (v7.15).** Pete chose option (0) (decision #17, `log/decisions.md` row 17). The option (0) rule in the table below is final. The table keeps the v7.14 wording as the record; the status of each place at v7.15 follows it.

*(v7.8 to v7.14:)* Decision #17 now also carries the 764 misses at `2.0.0-dev.1` (F-0299 item 1, F-0300). The Team Lead dispatched option (0) provisionally in D-0023: on 2.x, the eight maps of 6.6.1 are judged against their measured flux error, warm and flat, as CALC-006 records it; every other map keeps 1e-4 (F-0298 item 2); \|Δk\| ≤ 1e-6 on all maps; the manual documents the eight maps. The 1.x text of the table above does not change. The final text of each place below waits for the Team Lead's dispatch after Pete answers. Under another option, the Team Lead dispatches the text; an option that tightens the stop test re-plans M4.5 to M4.12 (D-0023 triage of F-0300).

| Place | Text, option (0), as written v7.8 to v7.14 (each place's status at v7.15 follows the table) | Owner of the change |
|---|---|---|
| 6.4 V-13, the 2.x paragraph (v7.8) | the eight maps at their measured bounds; every other map 1e-4; \|Δk\| 1e-6 | Architect |
| 6.6, the "by more on that case" clause, and 6.6.1 (v7.8) | the eight maps and their bounds per start type | Architect |
| 12, flux-miss guidance to the Writer (v7.8) | the manual documents the eight maps for 2.0.0 | Architect |
| The manual's flux-miss text (not seen by me) | the eight maps, marked provisional | Writer |
| **SPEC-BEH-001 line 273, the record of decision #14** (not seen by me; the Team Lead names the line) | unchanged. Under option (0) it would need: on 2.x, v0's accepted exception covers the eight 764 maps at their measured flux errors, warm and flat; k-eff stays within 1e-6; the rule for a new method (pass V-13 outright) does not change. Any change cites decision #17 in `log/decisions.md`. Nothing changes until Pete answers | customer (through the Liaison and the Team Lead) |
| SPEC-COMP-M4.2-VERIF v1.3 (D-0024): section 5 (the stored fast set, assertions 1, 2 and 4), 6.3, 8 and 9 | points to 6.4 V-13 and 6.6.1 for 1.x and 2.x; the 2.x parts marked provisional | Architect |
| SPEC-COMP-M4.5-HOTWORTH v1.1 7.1 and 8 item 4 | the step's suite passes with these bounds | Architect |
| SPEC-COMP-M4.12-FINAL v1.4 6.1 (c) and 7 item 3 (unchanged in v1.3 and v1.4, except that item 3 runs at B and again at the tag T, which is `c477d3b`) | 2.0.0 passes with the same bounds, reading the fast V-13 list stored for 2.x (v7.10, F-0309; v7.11, FINAL v1.3) | Architect |
| `toybwr/tests/test_physics.py`, the fast V-13 tests and their bound constants | the eight maps' bounds for MAJOR 2, marked PROVISIONAL; the fast set read from the list CALC-006 records per version (6.6.1, v7.9) | Test Engineer |
| CALC-006 (v4.2 records the values; v4.3 records them at five significant figures; its next version also records the fast V-13 set, 6.6.1 v7.9) | judges the eight maps against 6.6.1 on 2.x | Test Engineer |

**Status of each place at v7.15 (decision #17, option (0)).**
- 6.4 V-13, 6.6, 6.6.1 and 12: final, marks removed (v7.15).
- SPEC-BEH-001: v5.3 states the exception on 2.0.0 in B-8.0 and B-10.4, and quotes decision #17 in section 16. The "line 273" of the table is B-8.0's fifth bullet.
- SPEC-COMP-M4.2-VERIF: v1.4, marks removed in 5 assertion 2, 6.3 and 9.
- SPEC-COMP-M4.12-FINAL: v1.5, marks removed in 6.1 (c), 7 item 3 and 9.
- SPEC-COMP-M4.5-HOTWORTH: v1.3 (v7.16), marks cleared in 7.1 (c), 8 item 4 and 10. *(v7.15: not among my D-0031 inputs; F-0356 item 1.)*
- `toybwr/tests/test_physics.py` and CALC-006: the bounds stay as they are. Any "PROVISIONAL" comment on them goes (Test Engineer; F-0356).
- The manual and the user guide: they match 12.1.2, and their "PENDING (decision #17)" marks go (Writer; F-0356).

### 12.1.2 The wording the docs must match (decision #17; v7.15, D-0031; aligned with the shipped docs in v7.17, F-0365)

This is the text the manual and the user guide must match for 2.0.0. The Writer may fit it to the manual's section and table numbers and to its style. The Writer may not change the facts, the numbers or their digits, or the substance of the two decisions. Every value comes from 6.6.1 (CALC-006 v4.3, five significant figures).

**From `2.0.0-dev.2` (v7.18; decision #20).** The facts below change with the map set: **five** maps of the 764-assembly core (stored-set indexes 330, 331, 332, 333 and 340); the largest difference is 1.3416 × 10⁻⁴, about 1.3 times the limit, on set 340 with a warm start; from a flat start the largest is 1.2543 × 10⁻⁴, on set 331; Table 12-1 has five rows with CALC-006 v5's values and DRs; the k-eff maximum is CALC-006 v5's. Every other statement (the stopping test, the scope, the stored sets, no per-loading signal, k-eff within 1 × 10⁻⁶, the project lead's acceptance, a new method passes outright) stands. The quoted text and table below are the 2.0.0 wording as shipped before decision #18 (`25ca531`); the Writer rewrites them with these facts, and QA checks against this paragraph and CALC-006 v5. If CALC-006 v5's values differ from 6.6.1's prototype values, 6.6.1 and this paragraph follow CALC-006 v5 after the Team Lead's ruling.

**The public docs and the decision ids (v7.17; F-0362 a4).** The manual and the user guide carry no internal decision id. They name the person who decides as "the project lead, who owns the model's goals and decides its open questions", at first use, and give each decision by its content. The decision log keeps the ids. This spec keeps them too, in square brackets after each quoted passage, for traceability only; they are not part of the docs' text. *(v7.15 and v7.16 quoted "(decision #17)", "(decision #14)" and "the customer" inside the docs' text.)*

**1. The manual, flux-error text (section 12.1, as shipped in `25ca531`).** The text holds these statements, in this substance:

> The solve stops at a tolerance of 1 × 10⁻⁶. On the 764-assembly core, the flux of eight maps is not converged as tightly as the check requires: on these maps it stops before the flux has fully settled. (A map is one loading pattern at one depletion state and rod position, as one solve sees it.) Each is the hot rodded map at the beginning of the cycle of one of the most deeply rodded loading patterns that the deliberate search for difficult loading patterns found (stored-set indexes 330 to 335, 339 and 340). On these maps the flux differs from the fully converged flux by more than the verification limit of 1 × 10⁻⁴. The largest difference is 2.2234 × 10⁻⁴, about 2.2 times the limit, on set 330 with a warm start (a solve that starts from the previous step's flux, as the rod search does). From a flat start the largest is 1.9026 × 10⁻⁴, on set 333. k-eff stays within 1 × 10⁻⁶ of the converged value on every map (largest difference 8.6 × 10⁻⁸). Every other map and solve in the stored difficult-loading and regression sets meets 1 × 10⁻⁴.
>
> The model keeps these numbers, because the project lead decided to document the error rather than change the solve. The project lead accepted the measured values of the eight maps, and the verification holds each of them to its own measured flux error (Table 12-1). Any new solve method must still pass the flux check on every map, with no exception.
>
> The measured cases are deeply rodded hot maps at the beginning of the cycle, with a dominance ratio above the Chebyshev bound, and the eight that miss 1 × 10⁻⁴ are on the 764-assembly core. The model gives no per-loading signal of this error: each of these solves meets its own stopping test, so the diagnostic keys do not flag it.

[Trace: decision #17 (the eight maps accepted at their measured values); decision #14 (a new method passes outright).]

**Sources of the v7.17 points.**
- *Scope and stored sets (F-0362 a2).* "Every other map" is limited to what was checked: the stored adversarial set (6.6) and the regression loadings (7.1). 6.6.1 rule 3 and step 3 of 6.6 make no claim about all loadings. 12 already says that a loading reached by chance could be somewhat worse.
- *No per-loading signal (F-0362 a3).* 6.6.1 records that no solve reaches its cap and that `n_solve_unconverged` is 0 on all 1,110 evaluations at 2.x, while the eight maps miss 1e-4. So each of these solves meets its own stopping test, and the diagnostic keys (5.2, F-0023 B) do not flag the error.

**2. The manual, Table 12-1 (the eight maps).** One row per map, with these columns and values, at these digits. Sets 331 and 339 measured within 1 × 10⁻⁴ from a flat start; the table gives their measured values, and the text may say they meet the limit from a flat start.

| Set index | Dominance ratio (flat) | Flat start: flux difference | Warm start: largest flux difference |
|---|---|---|---|
| 330 | 0.99954 | 1.4665 × 10⁻⁴ | 2.2234 × 10⁻⁴ |
| 331 | 0.99875 | 4.8611 × 10⁻⁵ | 1.2376 × 10⁻⁴ |
| 332 | 0.99957 | 1.5745 × 10⁻⁴ | 1.5823 × 10⁻⁴ |
| 333 | 0.99964 | 1.9026 × 10⁻⁴ | 1.9158 × 10⁻⁴ |
| 334 | 0.99953 | 1.4542 × 10⁻⁴ | 1.4627 × 10⁻⁴ |
| 335 | 0.99936 | 1.0353 × 10⁻⁴ | 1.0477 × 10⁻⁴ |
| 339 | 0.99913 | 7.4047 × 10⁻⁵ | 1.2336 × 10⁻⁴ |
| 340 | 0.99940 | 1.1289 × 10⁻⁴ | 1.1717 × 10⁻⁴ |

The Chebyshev bound β on the 764 core is 0.995. If the manual's Table 12-1 has other columns (for example the number of warm solves above 1 × 10⁻⁴: 15 in all), their values come from 6.6.1 too.

**3. History (optional, in the manual only).** If the manual keeps the earlier figure, it says: "Before the hot worth change (versions 1.x), one map missed the limit: set 330, by 1.008 × 10⁻⁴ from a flat start and by up to 1.0296 × 10⁻⁴ warm started." It does not present 1.008 × 10⁻⁴ as the figure for 2.0.0.

**4. The user guide (where it speaks of checking results; as shipped in `25ca531`):**

> In version 2.0.0, eight difficult, deeply rodded maps of the 764-assembly core converge with a flux error above 1 × 10⁻⁴, up to 2.2234 × 10⁻⁴, while k-eff stays within 1 × 10⁻⁶. The project lead accepted these measured values, and the manual lists them in Table 12-1. Every other map in the stored difficult-loading and regression sets, on every core, meets 1 × 10⁻⁴. [...] The model gives no per-loading signal of this error: each of these solves meets its own stopping test, so the diagnostic keys do not flag it.

[Trace: decision #17.] *(v7.15 and v7.16 gave one sentence, with "the customer" and "(decision #17)".)*

**5. Points to keep exact.**
- Row 17 of `log/decisions.md` names both worst values: 2.2234 × 10⁻⁴ from a warm start (set 330), and 1.9026 × 10⁻⁴ from a flat start (set 333). 1.4665 × 10⁻⁴ is set 330's flat value, not the worst flat value, so the docs must not present it as the worst. *(v7.15 warned that the old row quoted "flat 1.4665e-4"; the Liaison rewrote the row, v7.16.)*
- "About 2.2 times the limit" refers to 2.2234 × 10⁻⁴ against 1 × 10⁻⁴.
- No "PENDING (decision #17)" or "provisional" mark, and no internal decision id, stays in either document (v7.17).

### 12.2 The fuel-type library in the docs (v7.20; decision #24, F-0408)
The Writer, after the build, per SPEC-BEH-001 B-13.10 and SPEC-COMP-MC01-FUELLIB 9: a manual chapter on the library (every type's curve, one figure per enrichment from CALC-017; the parameter table of the 42 types; the derivation basis from RES-LIT-003 with evidence grades; the null rule for A and B; the single-mode rule); the main body keeps its A and B examples, and the input table (B-7.1) points to the chapter; the user guide (`fresh_types`, `--fresh-types`, the inventory rule of 16.3, the new messages, the selection part of the identifier, a generic reader); the programmer's manual (regenerated listings of the changed files, cross-references to B-13.x); release notes and changelog for 2.1.0. The 8.4 sentence on gadolinium and the data files' `about` text are corrected as 3.5 says. GA-agnostic throughout.

## 13. Proposed glossary entries
For the Writer's `docs/glossary.md`, in addition to RES-LIT-001 section 11:
- **Coarse-mesh finite-difference diffusion solve:** the model's way of finding k-eff and the power shape: one node per assembly, one energy group, neighbours coupled by a plain finite-difference term, no nodal correction.
- **CMFD (in this project):** Pete's shorthand for the solve above. Not the CMFD acceleration method of Smith (1983).
- **Coarse-mesh error:** how far the one-node-per-assembly answer is from the exact diffusion answer, found by mesh refinement.
- **Dominance ratio:** see RES-LIT-001.
- **Chebyshev acceleration:** a way to speed up power iteration by combining iterates with fixed weights; needs an upper bound on the dominance ratio.
- **Regression lock:** a test that fails if any model output moves from its stored baseline.
- **Version identifier:** the string `bwr-toy-<version>+data.<hash>` that names the code version and data content behind a result.
- **Data hash:** a fingerprint of a data file's values; any value change gives a different hash.
- **Diffusion area (L²):** D/Σa in one-group theory (the code calls it migration area).
- **Peak bundle power ratio (PBPR):** peak bundle power over the cycle divided by the 9.0 MWt surrogate limit.
- **pcm:** 10⁻⁵ in k-eff.
- **Solve method:** the algorithm that finds k-eff and the flux of the coarse-mesh problem; changing it does not change the problem being solved.
- **Accuracy class N / class S:** the two kinds of admissible solver change: N moves no output beyond the regression limits; S moves k-eff by at most 20 pcm and bundle power by at most 0.5% and gets its own model version.
- **Before/after report:** the comparison of old and new outputs that Pete receives for each approved change.
- **Speed-up:** old median time divided by new median time for the same population on the same machine.
- **Headline case:** the 240-assembly core, 75 loadings, one cycle of the reference GA's evaluation; the case that decides the speed-up.
- **BLAS thread count:** how many processor threads the linear-algebra library uses per matrix product; fixed at one for judged timings.
- **Batch dependence:** a loading's results changing with the other loadings evaluated alongside it.
- **Adversarial set:** a stored set of deliberately difficult loadings used to test solver robustness.
- **Hot / cold blade worth:** the drop in k-inf of an assembly next to a fully inserted control blade, at operating conditions (about 45% void) or at shutdown.
- **Kendall tau, top-10% overlap:** two measures of how well two rankings of the same designs agree.
- **`toybwr`:** the Python package that holds the toy BWR model, its data files and its tests, separate from the GA code.
- **Adapter (compatibility layer):** the module `ssga.bwr_toy`, through which GA code reaches the same model objects under their old names.
- **GA glue:** the parts that exist only for the GA harness (the BWR-cost and BWR-margin problems, `register`, the shared model); they stay with the GA code.
- **Import isolation:** the rule, checked by a test, that the model package never loads any GA code.
- **Guarded copy:** a file kept in two places, with a test that fails if the two ever differ by one byte.
- **Interquartile range (IQR):** the spread of the middle half of a set of timings (75th minus 25th percentile); one slow run does not change it much.
- **Paired timing:** timing the old and new versions one right after the other, many times, alternating which goes first, and judging the median of the pair ratios.
- **Internal step / final version:** a model version on the team's branch that brings in one approved change, with its own identifier, baseline and report; the final version is the one released to users, on the numbers of the last step.
- **Pre-release identifier:** a version such as `2.0.0-dev.1` that sorts before `2.0.0` and is marked as not final.
- **Per-loading convergence:** each loading's solves stop on that loading's own convergence test, so its numbers do not depend on the rest of its batch.
- **Rank flip:** two designs whose order under an objective changes when they are scored in a batch instead of alone.
- **Round-off level:** differences no larger than the regression lock's tolerance, the size of floating-point rounding.
- **Optimizer-neutral:** describing and building the model so that any search method can use it, with no GA terms or GA state.
- **Stability limit:** the largest IQR / median a timing may have and still be judged (0.25).
- **Relative standard error of a median:** how much a measured median is expected to move from one rerun to the next, as a fraction of it.
- **Two-standard-error interval:** the median plus or minus two of its standard errors; a timing counts as clearly above or below a threshold only when the whole interval is.
- **Pair minimum (replaced):** the least number of paired timings a judged configuration needed before its median was precise enough. From spec v5.1 this is a number of series and a number of pairs in each.
- **Series (of timings):** one run of paired timings in two freshly started worker processes, one for each version; a judged timing averages several series.
- **Mean of series medians (M):** the number a judged timing is decided on: each series gives a median ratio, and M is their average.
- **Between-series scatter (σ_b, σ_p, σ_c):** how much series medians differ from each other beyond their own noise; σ_p is the part that averages away over more series, σ_c the part tied to the configuration that does not.
- **Position bias:** a tendency of one of the two worker positions to run faster, measured by timing a version against an identical copy of itself (an A/A run).
- **Spawn order:** which of the two worker processes of a series is started first.
- **Replacement series:** one extra series that replaces a series whose timings were too scattered; it repeats the same set-up as the series it replaces.
- **Hash-checked byte copy:** a copy of a folder in which every file's fingerprint is checked against the original.
- **Engine overhead:** bookkeeping work in a solve loop that the method itself does not need, which can make a fast method look slow.
- **Export slot:** one of two folders at the same depth that hold copies of every version being timed. Swapping slots between the two versions cancels a timing offset tied to the slot folder; it does not cancel one tied to a version's own folder name.
- **Export path effect:** a timing difference caused by the folder a copy of the code runs from, not by the code.
- **Timing window:** a stretch of machine time kept for timing, with nothing else running.
- **Step flip:** a design whose control-rod search takes one more or one fewer step after a tiny change in the calculation.
- **Smooth gain:** how much an output moves per pcm of change in every k-eff calculation, when the rod search takes the same steps.
- **Sensitive loading:** a design on which a tiny change in the calculation moves rod-dependent outputs by more than twice the accuracy allowance per pcm.
- **Pass V-13 outright:** a solve method's quick (GA-setting) answers match a very tightly converged answer on every loading of the adversarial set, k-eff within 10⁻⁶ and flux within 10⁻⁴, with no exception. Since decision #14 a new solve method must do this to be considered.
- **Admissible candidate:** a candidate solve method that meets every condition set for it to be considered; only an admissible candidate can be selected.
- **Name-offset A/A run:** timing a version against an identical copy of itself kept under a different folder name, to bound a timing offset tied to the folder name.
- **Name offset (g):** a timing offset tied to a copy's own folder name, the same wherever the copy sits. Only a name-offset A/A run can bound it.
- **Pre-check:** a short timing in fresh processes, with one pass condition, that must pass before any judged timing window opens. It checks that no gross extra cost, such as fixed overhead left in the solve loop, is in the versions about to be timed. In M4 it compares each window's version under test with the window's reference version (v7.1).
- **Judged window:** a timing window that holds a timing judged against a threshold under the common timing rules. A pre-check runs before each one.
- **Suite-runtime window:** a timing window that times how long the test suite takes. It judges no ratio, so no pre-check runs before it.
- **Reference version, version under test:** in a timing window, the version the others are compared against, and the version whose cost is being measured.
- **Product layout:** the way the versions of an M4 timing window sit on disk. An A/A run in the product layout places its copy the same way.
- **Pooled median:** the median of all of one version's timed calls at one configuration, over all the processes that ran it.
- **Slow process:** a process whose own median time is more than 1.3 times the reference version's pooled median at the same configuration.
- **Cost ratio:** the new version's time divided by the old one's for the same call. Above 1 means the new version is slower.
- **Converged reference:** the same design solved to a very tight tolerance (10⁻¹²), used as the yardstick on sensitive designs.
- **Fixed-rod rerun:** recomputing a design with the control rods held where the old version put them, so only the calculation's accuracy is compared.
- **Resolving power:** the smallest effect a timing measurement can tell apart from no effect.
- **Stopping margin (rod search):** how close a step of the rod search is to the point where it would stop one step earlier or later.
- **Search step pattern:** which loadings are still searching for the critical rod position at each step of the search.
- **Box limit (cycle length):** the largest change in cycle length that the model's own calculation gives when every all-rods-out k-eff of a loading moves by up to 20 pcm in either direction.
- **Fast V-13 set (v7.8, from F-0299; revised v7.9):** the few adversarial loadings that the test suite solves for V-13: the hardest maps of a model version, picked once for that version by the verification notebook and stored with the tests, so that the slow notebook is not needed on every run.
- **Map bound, or per-map bound (V-13, v7.8; second name from F-0306):** the largest flux error accepted on one named map for one start type, instead of the 1e-4 limit, set at the value measured on that map on the version it applies to. Only v0's method has map bounds, and only on maps a customer decision names.
- **Commit A and commit B (of a version step) (v7.10; from F-0311):** commit A changes the version string, so the regression lock stops on purpose for want of the version's baseline; commit B adds the version's own baseline after the check against the previous baseline, and the lock passes again from there.
- **Version-gated skip (v7.10):** a test that runs only on certain model versions and skips, by design and with a reason naming the version, on the others.
- **Validity rule (2.0.0 readings) (v7.12):** the Team Lead's rule that timings and integration results recorded on `c477d3b` count for 2.0.0 only if `git diff --name-only c477d3b <tag commit> -- toybwr ssga benchmarks tests requirements.txt` lists nothing, with no path left out.
- **Carry-over (of a judged row) (v7.12; widened in v7.13):** using a judged timing row from an earlier window instead of timing it again. It is allowed only when, between the commit the earlier window timed and the commit the row is carried to, each file the row times is byte-identical, differs only in comments and docstrings, or differs only off the timed path, and the record says so.
- **Timed path (v7.13):** the code that the timed calls of a timing row actually run, with the inputs of those calls. A line is off the timed path when no timed call of the row reaches it.
- **Reproducibility limit (v7.14; F-0343):** the largest difference in one output that B-8.2 allows between two runs or versions that should agree, by the output's class (k-type 1e-5, relative powers 1e-4, and so on; 7.4). The model-side lock reports it beside the lock tolerance when a bit-identity check fails. It is wider than the lock tolerance, which is the value the test applies.
- **Bladed cell (v7.18; decision #18):** a control cell that holds four assemblies in the full core, and so has a blade.
- **Unrodded node (v7.18):** a position in a cell without a blade; never rodded, hot or cold, and never stuck.
- **Stuck rod, symmetric set (v7.18; decision #20):** the blades of one bladed quarter-core cell and all their symmetric copies in the full core, left out while every other blade is in.
- **Code-path argument (v7.13):** a written check, from the timed calls and their inputs, that no timed call reaches a changed line: for example, the timed function never calls the function that holds the line, or the inputs never take the branch that holds it.
- **Recorded precision (v7.9):** the number of digits a measured value is written with. A test compares with the value plus half a unit of its last digit, so 1.008e-4 is compared at 1.0085e-4.
- **Fuel-type library (v7.20; decisions #24, #25):** the 40 fuel types `E42G0` … `E49G8` (4.2 to 4.9 wt% U-235; 0, 2, 4, 6 or 8 wt% Gd2O3 in each of 12 gadolinia rods), marked `library` in the data files.
- **Fresh-type selection (v7.20):** the `fresh_types` argument or `--fresh-types` option: the fuel types that may be loaded fresh on one problem.
- **Default problem (v7.20):** a model built with no selection: the data file's own inventory, fresh types A and B; bit-identical to 2.0.0.
- **Problem inventory (v7.20):** the candidates a built model offers to the decoder (`n_cand`, `cand_*`); the file's inventory, or the one a selection builds (16).
- **Descriptors (v7.20):** `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`.
- **Single-mode curve (v7.20):** a two-mode curve with `E_bo` = 0 and `k_peak` = `k0`: no burnable-absorber rise.
- **Selection part (v7.20):** `.types.<12 hex>` in the identifier of a model built with a selection.
- Also RES-LIT-002 section 7 (Chebyshev acceleration, Wielandt shift, Krylov eigensolver, nodal method, critical power, CPR/MCPR/OLMCPR/SLMCPR, MFLCPR, peaking allowance) and QA-CIT-002 section 8 (docketed vendor licensing document, design margin target).

## 14. Findings raised and open items
| ID | Type | Owner | Severity | Subject |
|---|---|---|---|---|
| F-0020 | research-request | team | minor | BM-07 cannot run as specified on the code; request BM-07-2D values; answers to the benchmark "information needed" |
| F-0021 | design-concern | customer | major | a loading's results can depend on the rest of its batch. **Decided** (#13): 2.5, 6.9, 11.7. **Closed** in its file (T-M2.8-6 done, v5). The measured event F-0144 is answered by decision #16 (option C; 14.1) |
| F-0022 | spec-gap-behaviour | customer | minor | what a single 1D loading does. **Decided** (#13): option A. **Closed** (T-M2.8-6) |
| F-0023 | spec-gap-behaviour | customer | minor | silent non-convergence of solves and rod search. **Decided** (#13): option B. **Closed** (T-M2.8-6) |
| F-0024 | docs-gap | team | minor | code and manual wording that does not match the code or the literature |
| F-0025 | spec-gap-technical | team | major | CPGA and other interfaces not visible from the repository files given (OI-1 to OI-4). **Closed in v2** (section 3.9) |
| F-0080 | spec-gap-behaviour | customer | minor | whether a faster method with a small headline speed-up (below the 1.3x proceed rule) is adopted. **Decided** (#13): option B, on paired medians (11.3). **Closed** (T-M2.8-6) |
| F-0081 | requirement-mismatch | customer | minor | brief v3 constraint line on blade worth. **Closed** (brief v5 carries the decision #3 wording) |
| F-0082 | calc-notebook | team | major | the class S limits for derived outputs (7.5) need a notebook. CALC-008 v1 and v2 confirm every row on the regression loadings and the adversarial set; QA-RERUN-CALC-008-v2 repeats every number. **"Provisional" removed in v6.1 and closed** (finder) |
| F-0125 | spec-gap-behaviour | customer | minor | where the separate model lives and its name (raised by the Team Lead). **Decided** (#13): option A |
| F-0126 | spec-gap-behaviour | customer | minor | the future of `ssga.bwr_toy` (raised by the Team Lead). **Decided** (#13): option A |
| F-0127 | calc-notebook | team | minor | a timing calibration on v0 to confirm the 11.1 stability limit, the repeat rule and the budgets before M3.3 and CALC-004 judge anything (11.1 rule 8). **Closed in v6** (finder): CALC-011 v1 to v3 done; values confirmed (11.1 rule 2a); the budget is restated (11.3) |
| F-0128 | design-concern | team | minor | proceed rule (b) of 11.3 on bare medians would reject sound candidates on timing noise. **Closed** (Team Lead, option 1); restated in paired terms in v4 (11.3) |
| F-0132 | spec-gap-technical | team | minor | 5.6 row 1a let a class N change land before the seam exists. **Fixed in v4** (5.6: after M4.4); the Planner confirms |
| F-0154 | spec-gap-technical | team | minor | the 11.2 noise bound held only at n ≈ 54; the 11.3 default-thread budget used one-thread medians. **Fixed in v4** (11.2, 11.3, 11.6); the Engineer confirms |
| F-0135 | spec-gap-behaviour | customer | minor | (new in v4) whether a faster method must also show no clear slowdown at one loading per call (P = 1), the path a one-at-a-time optimizer uses (decision #12 (3)). **Moot for M3** (v6.3; Team Lead, D-0013): under decision #14 there is no faster method to select, so a P = 1 bar cannot change the selection. It stays with Pete's escalations until the M3 gate (14.1) |
| F-0136 | citation | team | polish | (new in v4) CALC-001 v2 and the F-0020 triage note call the BM-07-2D check "V-07"; in this spec it is V-05 (V-07 is the reflective-symmetry check). **Fixed in CALC-001 v3** (Test Engineer, D-0016). **Confirmed and closed** by me as finder (D-0017); 6.4 V-05 cites v3 (v7.3)
| F-0040 | calc-notebook | team | major | RES-LIT-002 numbers need a notebook. **Closed** (D-0009): CALC-005 reproduced them; the "proposed" marks on the 0.22 hot worth and the CPR note are removed (3.5, 8.5, 8.7) |
| F-0147 | requirement-mismatch | team | minor | order of the number-moving steps. Ruled (D-0009): the v4 order stands (hot worth, class S solver, per-loading convergence). No change in v5; PLAN-MS-001 v4 agrees |
| F-0148 | calc-notebook | team | minor | the M3.6 cost series had no notebook id. **Fixed in v5** (6.10: the CALC-007 section "M3.6: per-loading convergence cost (11.7)", rerun by QA with CALC-007); the Planner confirms |
| F-0150 | spec-gap-technical | team | minor | `cost` lock tolerance 1e-9 above the B-8.2 ceiling. **Fixed in v5** (7.4: `cost` and BWR-cost `s` exact); the Test Engineer confirms (lock at 0, CALC-003 v2) |
| F-0152 | spec-gap-technical | team | major | provisional cycle-length limit too tight when `_cycle_length` extrapolates. **Fixed in v5** (7.5: per-loading box limit); the Test Engineer confirms in CALC-008 v2 A3 |
| F-0153 | design-concern | customer | major | sub-pcm solve changes move rodded power past 0.5% through the rod search. Decision 3 **withdrawn** on 2026-12-01 (D-0011): no M3 verdict depends on it. 7.5 (v6.1) states the five-mode rule; a verdict that differs between modes goes to Pete with that case's facts (F-0191). Stays open with the customer-owned Decision 3 findings for the M3 gate |
| F-0156 | spec-gap-technical | team | minor | 10 s minimum per side or on the reference side. Ruled (D-0009): reference side, as v4 11.1 rule 2 says. No change |
| F-0157 | spec-gap-technical | team | major | the band tests cannot resolve 5%. **Fixed in v5 in principle** (11.1 rules 2a, 2b; 11.2; 11.3; 11.6.1; 11.7: median ± 2 × RSE, pair minimums); amended in v5.1 for F-0177 (M ± 2 × SE over fresh worker-pair series); **counts set in v6** (11.1 rule 2b); the Engineer confirms |
| F-0177 | design-concern | team | major | (v5.1) A/A medians scatter between series far beyond 2 × RSE; the A/A acceptance fails by chance. **Fixed in v5.1 in principle** (option 1: series of fresh worker pairs, M ± 2 × SE with a between-series term σ_b; acceptance as a bias test); accepted by the Team Lead (D-0010); **numbers set in v6** from CALC-011 v3; QA confirms |
| F-0158 | spec-gap-technical | team | minor | `toybwr.model` is both the submodule and a forbidden attribute. **Fixed in v5** (9.3, 9.4, option 1); the Engineer confirms |
| F-0160 | spec-gap-behaviour | customer | polish | (new in v5) B-7.5 still marks the 0.22 hot worth "proposed", though its own condition (the F-0040 notebook reproduces it) is met. Behaviour layer not changed by me |
| F-0161 | spec-gap-technical | team | minor | (new in v5) the F-0157 ruling names no gap for the 1.10 budget of 11.2 or the 1.0 threshold of 11.3 (b) at P = 75. Ruled 0.10 and 0.05 (D-0010); **written in v6 and closed** (finder) |
| F-0163 | spec-gap-technical | team | polish | 11.2 noise cases skipped R medians between about 0.185 s and 1.43 s. **Fixed in v5** (11.2, 11.6); the Engineer confirms |
| F-0164 | defect | team | minor | 11.4 carried a stale "3 to 16x" and RES-LIT-002 time factors with no precision note; C1's step ratio shown as a time factor. Fixed in v5; **reopened by QA** (C1a's factors are step-count ratios; Wielandt 3.9 to 12.0x over both runs; the precision paragraph should cite RES-LIT-002 v4 sec. 1.3). **Fixed in v6** (11.3, 11.4, 11.6); QA confirms |
| F-0165 | spec-gap-technical | team | minor | C1a's bound is capped at β, so it cannot remove the F-0142 problem. Ruled option 1 (D-0010); **fixed in v6** (11.4: one sentence; C1a is a speed candidate only); the Engineer confirms |
| F-0167 | spec-gap-technical | team | minor | V-13's reference had no iteration cap. Ruled (D-0010); **fixed in v6** (6.4 V-13: cap 1,000,000; a cap hit makes the check invalid); the Test Engineer reruns V-13 and confirms |
| F-0168 | spec-gap-technical | team | minor | option A details. **Fixed in v6.1** (7.5: items 1 to 3 confirmed: node insertion fractions fixed, all 15 searches fixed, non-rodded outputs of mode A judged as produced); the Test Engineer confirms |
| F-0176 | spec-gap-technical | team | polish | "within 3%". **Fixed in v6.1** (7.5: "within 4.6% on the adversarial set"; either side of the box value on the "end" branch); the Test Engineer confirms |
| F-0179 | spec-gap-technical | team | minor | no rule for configurations CALC-011 did not measure. Ruled option 1 with a floor of 3 series (D-0010); **fixed in v6** (11.1 rule 2b; 11.2; 11.7); the Planner confirms |
| F-0180 | design-concern | team | major | part of the A/A offset seemed to belong to the configuration. CALC-011 v3 (WT-AA): it does not survive alternation; σ_c = 0 at its point value. **Fixed in v6** (11.6.1 (3), (7)); case (i) ruled (F-0190), so v6's fallback is deleted in v6.1; the Engineer confirms |
| F-0181 | spec-gap-technical | team | minor | the χ² check needs k ≥ 3. Ruled option 1, with the pooled σ_b (D-0010); **fixed in v6** (11.1 rule 2b; 11.6.1 (9), (10)); the Engineer confirms |
| F-0186 | spec-gap-technical | team | minor | the timing worker always starts R first. Routed to the Engineer. v6 states the rule (11.1 rules 2 and 2c: the worker started first warms up first; slots); the worker change is the Engineer's |
| F-0187 | design-concern | team | major | an export-path offset that depends on the configuration (560 / P = 16: about 7%). **Fixed in v6** by option 1: export slots crossed with spawn order, and the slot difference reported (11.1 rule 2c; 11.6.1 (12)). **Reopened by the Engineer** (finder; passed on by the Liaison during D-0011): slots cancel only a slot offset f, not an offset g tied to a version's folder name. v6.1 restates what slots achieve (11.1 rule 2c, 11.6.1 (12), 1.3, 13), makes equal-length folder names a requirement, and raises the residual g as F-0210 |
| F-0189 | spec-gap-technical | team | minor | a split WT-2 does not fit rule 2c's interleaving or "same session". **Fixed in v6** by option 1 with the D-0010 ruling: the window is the unit; candidates within a window are interleaved (11.1 rules 2c and 5; 11.3; 11.7); the Planner confirms |
| F-0190 | spec-gap-technical | team | minor | "upper 90% bound" of σ_c is undefined. **Ruled** (D-0011): one-sided 90% upper bound, so case (i). **Fixed in v6.1** (fallback deleted from 11.3 (b) and 11.7; 11.6.1 (11) deleted; counts unchanged); QA confirms |
| F-0199 | spec-gap-technical | team | minor | (new in v6) the optional long-run cell under k ≥ 3. Ruled option 2 (D-0011): information only, one series per configuration. **Written in v6.1 (11.3) and closed** (finder) |
| F-0191 | design-concern | customer | major | (Test Engineer) under A2 the converged reference does not remove the smooth-gain failures. Escalated; its facts are used only if a verdict differs between modes (7.5) |
| F-0192 | spec-gap-technical | team | minor | (Test Engineer) four open details of A2 and C2. **Fixed in v6.1** (7.5: items 1 to 4 confirmed); the Test Engineer confirms |
| F-0193 | defect | team | major | (Test Engineer) candidates failing R2, PL variants failing R3. Ruled (D-0011); **recorded in v6.1** (11.4, 6.9): C1a and C1a+C1b not admissible; `pl-c1b` and `pl-c1a+c1b` cannot be adopted; C1 and C1b settled on CALC-012 v3 |
| F-0194 | spec-gap-technical | team | minor | (Test Engineer) four open points of 6.9. **Fixed in v6.1** (6.9: CALC-003 tolerances; (cv, c, s) order; tuple rule; near-miss text); the Test Engineer confirms |
| F-0204 | spec-gap-technical | team | polish | (Planner) wording of the rule for unmeasured configurations. **Fixed in v6.1** (11.1 scope; rule 2b); the Planner confirms |
| F-0205 | spec-gap-technical | team | minor | (Engineer) the χ² check and D cannot see σ_c. **Fixed in v6.1** (11.3 budget bullet); the Engineer confirms |
| F-0207 | spec-gap-technical | team | polish | (Team Lead) CALC-006 v2 listed as an M4 notebook. **Fixed in v6.1** (6.10, 6.1); the Team Lead confirms |
| F-0208 | spec-gap-technical | team | minor | (Engineer) rule 2c left four points to the worker. Ruled option 1 (D-0012); **written in v6.2** (11.1 rules 2c, 3, 5; 11.3; 11.7); fixed-pending-confirmation; the Engineer confirms |
| F-0210 | design-concern | team | major | (new in v6.1) an export-path offset g tied to a version's folder name stays in M, and no check can see it (F-0187 reopened). Ruled option 1 (D-0011): an A/A name-offset run. Design and rule written in v6.2. **Scope reduced (Team Lead, D-0013): the run is at the headline only, in window WT-AA before WT-P's judged series, and its bound is stated beside the 11.7 item 1 reading; the 560 / P = 16 part and the rule (b) clause are dropped. Written in v6.3** (11.1 rule 2c, 11.6.1 (12), 11.7). The Engineer confirmed after WT-AA. **Value entered in v7:** \|g\| ≤ 0.055 (0.0547) at the headline; its use follows F-0246 option 1. Fixed-pending-confirmation |
| F-0213 | defect | team | polish | (QA) two figures in 11.4 not checked against their sources. **Fixed in v6.2** (11.4, 11.6: the unsupported "larger test cores" and the Wielandt run range removed; CALC-005 cited); fixed-pending-confirmation; QA confirms |
| F-0225 | design-concern | team | major | (Engineer) the D-0009 exports time the engine's per-step overhead, not the method. Ruled option 1 (D-0012): lean exports, an identity rule and a pre-check. **Recorded in v6.2** (2.4, 11.3, 11.4, 11.7) |
| F-0229 | calc-notebook | team | minor | (new in v6.2) WT-P's planned length and the P = 1 information series times (11.3, 11.7) are derived in the text, with no notebook. **Option 2** (Team Lead, D-0013): the figures are labelled "planning estimate, not a judged result"; the measured times go into CALC-007; they support no decision, so no notebook is needed. **Written in v6.3 and closed** (finder) |
| F-0142 | requirement-mismatch | customer | major | (Test Engineer) loadings with a DR above β on all three cores. **Decided** (#14, option B: a new method must pass V-13 outright; today's numbers kept). **Written in v6.3** (2.4, 6.4 V-13, 6.6, 11.3 (d), 11.4, 12); fixed-pending-confirmation; the Test Engineer confirms |
| F-0143 | requirement-mismatch | customer | major | (Test Engineer) V-13 fails on the flux for one 764 hot rodded loading (1.008e-4 against 1e-4). **Decided** (#14, option B; the miss is documented). **Written in v6.3** (as F-0142); fixed-pending-confirmation; the Test Engineer confirms |
| F-0240 | spec-gap-behaviour | customer | major | (Team Lead) does decision #14 also apply to per-loading convergence? **Decided** (#15, option A: PL is judged by its own rule); closed by the Team Lead as finder. **Written in v7** (2.4, 2.5, 11.7, 12, 14.1) |
| F-0242 | spec-gap-technical | team | minor | (new in v6.3) the D-0012 pre-check's pass rule (11.3) still names lean C1, which decision #14 makes not admissible. **Answered in v7:** 11.3 now states the D-0013 v2 rule, which names no lean C1 (F-0247 option 1). I raised it, and it can close; its file was not in my inputs for v7, so I did not change its status |
| F-0241 | spec-gap-technical | team | minor | (Engineer) v6.2 did not describe the reduced D-0013 windows. **Fixed in v7** (11.1 rules 2b, 2c, 5, 6; 11.3; 11.6; 11.7: full-grid text historical; windows as run; order inside a window; P = 1 planned times are planning estimates). Fixed-pending-confirmation; the Engineer confirms |
| F-0246 | spec-gap-technical | team | minor | (Engineer) the WT-AA bound on g (0.055) is larger than the 0.05 gap it is stated beside. Ruled option 1 (Team Lead, D-0014). **Fixed in v7** (11.1 rule 2c, 11.6, 11.6.1 (12), 11.7: information only; reading says so in words; fresh A/A in WT-m at M4.11). **Closed** by the Engineer (finder, D-0014). v7.1 adds the same A/A run to WT-n (F-0251 item 3) |
| F-0247 | spec-gap-technical | team | minor | (Engineer) 11.3 stated the D-0012 pre-check rule, not the D-0013 v2 rule that was applied. **Fixed in v7** (11.3, 11.1 rule 2c, 11.6, 1.3, 13: one condition; standing step before any judged window). Fixed-pending-confirmation; the Engineer confirms |
| F-0251 | spec-gap-technical | team | major | (Planner) the lean M4 path, the standing pre-check and three spec gaps. Ruled by the Team Lead (D-0015). Items 2, 3, 5 and 6 **written in v7.1**: the M4 pre-check (11.3; 11.1 rule 2c), the product-layout A/A run in WT-m and WT-n (11.1 rule 2c; 11.7), no CALC-014 speed-up section and no WT-z (7.7), and WT-h's threshold 1.10 × c_m (11.2). Architect note in the finding; the Planner (finder) confirms. (v7.2: under decision #16, WT-m and WT-n are removed and WT-h's bar is 1.10, so items 3 and 6 no longer apply in M4) |
| F-0254 | spec-gap-technical | team | minor | (Test Engineer) v6.3 still listed F-0240 as open. **Checked in v7.1:** v7 already carries decision #15 at 2.4, 2.5, 11.7, 14 and 14.1, so no text changes. Fixed-pending-confirmation; the Test Engineer confirms |
| F-0255 | design-concern | team | minor | (new in v7.1) WT-h's threshold 1.10 × c_m applied a headline-only c_m at every judged row, and no window measured the hot worth step's time change. Ruled by the Team Lead (D-0016) under decision #16: item 1 moot (no WT-m; B_h = 1.10 at every judged row, 11.2); item 2 option (b) (CALC-009 counts per call site, 7.7 item 9; CALC-004 cites them with the 2% wording, 11.2). **Written in v7.2.** Closed by me as finder |
| F-0259 | spec-gap-behaviour | customer | minor | (behaviour layer) B-0.1, B-8.4 (c) and B-8.6 item 6 still offered per-loading convergence as a possible change after decision #16. Team Lead's ruling (D-0017): option 1. Annotated "(not adopted, decision #16)" in the SPEC-BEH-001 v5 draft; closed by me as finder. No technical item changes |
| F-0260 | spec-gap-technical | team | minor | (Test Engineer) `tests/test_cpga.py` is in the suite but not in 10.2 or the lock note's budgets. Ruled (Team Lead, D-0017): add it; B-2.3 covers it. **Fixed in v7.3** (10.2) and in SPEC-COMP-M4.1-LOCK v1.1 (4.2: 10 s of its own; total stays 177 s). Fixed-pending-confirmation; the Test Engineer confirms |
| F-0267 | spec-gap-technical | team | minor | (new in v7.3) nobody had checked `tests/test_cpga.py` against the rebinding rule (9.5) or the frozen names (3.10, 3.11). The Test Engineer read it and reported both answers clean (D-0017). **Fixed in v7.4** (9.5 checked list). **Closed** by me as finder |
| F-0271 | spec-gap-behaviour | customer | minor | (Writer) B-1.9 and B-8.0 named only power-shape outputs, but CALC-012 v3 shows `E_states` at 2.1e-3 GWd/t against 1e-3 for the 20 slowest-converging loadings in one batch on the 764 core. Ruled (Team Lead, D-0018): a factual correction under decision #16, no card. **Written** in the SPEC-BEH-001 v5 draft (B-1.9 opening, B-8.0 last bullet) and in 12 (v7.4). Fixed-pending-confirmation; the Writer confirms |
| F-0279 | spec-gap-technical | team | minor | (Engineer) after M4.3 the model calls `_power_iteration`, and after M4.4 the seam, so the 9.5 rebinding test patches a name the model no longer calls. Ruled (Team Lead, D-0020): fix the test, not the code. **Written in v7.5** (9.5 Fact and checked list) and in SPEC-COMP-M4.3-CHECKS v1.1 9 and SPEC-COMP-M4.4-STAMP v1.1 9. Fixed-pending-confirmation; the Test Engineer confirms |
| F-0280 | spec-gap-technical | team | minor | (Test Engineer) the V-11 recipe called `power_iteration` with tol = 0, which E-E09 rejects from M4.3. Ruled (Team Lead, D-0020): option 1. **Written in v7.5** (6.4 V-11: the smallest positive float; E-E09 unchanged). Fixed-pending-confirmation; the Test Engineer confirms |
| F-0281 | spec-gap-technical | team | minor | (Test Engineer) five small gaps in the M4.2 to M4.4 notes. Ruled (Team Lead, D-0020): all five as the finding suggests. **Written in v7.5** (4.3 context form, item 2) and in SPEC-COMP-M4.4-STAMP v1.1 (4.4, 4.5, 6.3, 7.3; items 1, 3 and 4) and SPEC-COMP-M4.2-VERIF v1.1 (5, 8; item 5). Fixed-pending-confirmation; the Test Engineer (finder) confirms |
| F-0287 | requirement-mismatch | customer | major | (Test Engineer) one warm-started GA-path solve on the known exception's map (764 core, set 330) misses V-13 on the flux with max \|Δφ\| 1.0296e-4, above the recorded 1.008e-4, which was measured from a flat start. **Decided: decision #17, option (0)** (v7.15), which keeps option 1 for 1.x (6.6.1 rule 6). Written provisionally in v7.6 (6.4 V-13, 6.6); **final in v7.15**. Not among my D-0031 inputs; its finder closes it (F-0356) |
| F-0293 | spec-gap-technical | team | minor | (new in v7.6) besides the V-13 (b) test bound, CALC-006 and 6.4, decision #17 also moves section 12's "1.008e-4 on the worst loading found", the manual sentence it drives, and any record of decision #14's number in the behaviour layer. Every place written final in v7.15 (12, 12.1.2; SPEC-BEH-001 v5.3). **Closed** by me as finder (v7.16, D-0031 addendum) |
| F-0298 | spec-gap-technical | team | minor | (new in v7.8) three D-0023 items I could not write to the letter or within my outputs: the count "seven" against eight listed sets; "every other map keeps 1.008e-4" (written as 1e-4); SPEC-COMP-M4.2-VERIF v1.2 lags 6.4 V-13 and F-0304 (c). Ruled (Team Lead, D-0024): eight maps; 1e-4; VERIF v1.3. B-2.3 confirmed. **Written in v7.9** and SPEC-COMP-M4.2-VERIF v1.3. **Closed** by me |
| F-0299 | requirement-mismatch | customer | major | (Test Engineer) at `2.0.0-dev.1` V-13 fails on the 764 core outside the known exception. Item 1 went to decision #17; items 2 and 3 split into F-0304 and F-0305. **Decided: decision #17, option (0).** Written provisionally in v7.8 (6.4 V-13, 6.6, 6.6.1, 12, 12.1.1); **final in v7.15. Closed** (D-0031) |
| F-0300 | design-concern | customer | major | (Engineer) at `2.0.0-dev.1` the known exception's flux miss grows above both its bounds. **Decided: decision #17, option (0).** Written provisionally in v7.8, with F-0299 item 1; **final in v7.15. Closed** (D-0031) |
| F-0304 | spec-gap-technical | team | major | (Test Engineer, split from F-0299 item 2) the step's suite cannot pass with no test or reader change. Ruled (Team Lead, D-0023): exception for three changes. **Written in v7.8** (7.4, 7.6, 6.6.1) and in SPEC-COMP-M4.5-HOTWORTH v1.1 7.1 and SPEC-COMP-M4.12-FINAL v1.1 6.1. In progress; QA reviews, the Test Engineer confirms |
| F-0305 | spec-gap-technical | team | polish | (Test Engineer, split from F-0299 item 3) FINAL 3's metadata list and HOTWORTH 2's notebook name. **Written in** SPEC-COMP-M4.12-FINAL v1.1 3 and SPEC-COMP-M4.5-HOTWORTH v1.1 2. Fixed-pending-confirmation; the Test Engineer confirms |
| F-0306 | spec-gap-technical | team | minor | (Test Engineer) 6.6.1 at four figures against CALC-006 v4.3's five; VERIF 5 and 8 lag; `test_physics.py` near its 45 s budget; the 1.x flat bound compared at 1.0085e-4. Ruled (Team Lead, D-0024). **Written in v7.9** (6.4 V-13, 6.6.1: five-figure table, fast set stored per version) and SPEC-COMP-M4.2-VERIF v1.3. Fixed-pending-confirmation; the Test Engineer (finder) confirms |
| F-0307 | docs-gap | team | minor | (Writer) points left over from the manual revision. Item 6 (the manual keeps Pete's section structure): accepted by the Team Lead (D-0024); **written in** SPEC-COMP-M4.8-DOCS v1.1. Items 1 to 5 belong to other roles |
| F-0309 | spec-gap-technical | team | minor | (new in v7.9) SPEC-COMP-M4.12-FINAL v1.1 was not among my inputs and may restate the run-time pick of F-0304 (c); and the stored fast set needs CALC-006 and `test_physics.py` changes that no dispatch names yet. Item 1 **written in** SPEC-COMP-M4.12-FINAL v1.2 6.1 (c) and 7 item 3; item 2 dispatched in D-0024 and committed in `d9dfba5` (F-0311). **Closed** (v7.10) |
| F-0315 | spec-gap-technical | team | minor | (new in v7.10) the D-0025 triage of F-0311 item 2 adds a `_2.0.0` metadata test "before the tag", but FINAL v1.2 tagged 2.0.0 on commit B, which already exists. Where does the tag go? Ruled (Team Lead, D-0025 follow-up): option (A), the tag goes on T, the commit after the Test Engineer's phase-1 commits (`5bba80a`, `c477d3b`); B stays the lock switch. **Written in** SPEC-COMP-M4.12-FINAL v1.3 (4, 5, 6.3, 7 items 1, 3 and 6) and in v7.11 (5.6, 6.10, 12.1.1). Fixed-pending-confirmation; the Release Manager's 2.0.0 tag record confirms (FINAL v1.3 7 item 6). **Closed** (v7.12, D-0026): the tag goes on `c477d3b`; FINAL v1.4 4 and 7 item 6, SPEC-COMP-M4.9-INTEG v2 7.2 item 1 |
| F-0325 | spec-gap-technical | team | minor | (QA) SPEC-COMP-M4.9-INTEG I-5 asks for "every value equal", but the recorded file holds `time_s`, a wall time. **Written in** SPEC-COMP-M4.9-INTEG v2 5 (I-5) and 6: wall-time keys are left out and listed. Fixed-pending-confirmation; QA confirms |
| F-0327 | defect | team | minor | (QA, opened by the Team Lead in D-0026) QA's M4.9 items Q-1 to Q-5. Q-5 is mine: 11.2 did not say whether WT-h re-times the checks-alone row. **Written in v7.12** (11.2, "Carry-over of a judged row"). **Reopened by QA (D-0027):** v7.12 named `1.0.0`, but WT-d timed `9f31095`, and between `9f31095` and `c477d3b` `toybwr/checks.py` changed in code (`aabce6a`). **Written again in v7.13** (D-0028): the commit is named, the rule has a third case (code off the timed path, with a code-path argument), and F-0296 item 3 is that argument for `aabce6a`. No re-time. Q-5 fixed-pending-confirmation; QA confirms. Q-1 to Q-4 are closed (QA, D-0027) |
| F-0328 | spec-gap-technical | team | minor | (new in v7.12) the carry-over rule speaks of "the files it times"; between `1.0.0` and `c477d3b` the code the checks-alone row times is unchanged, but the six data files differ. Does "files" mean code only? Routed to the Team Lead |
| F-0342 | calc-notebook | team | minor | (new in v7.13) CALC-004 v3 gave the carry-over reason for the checks-alone row against `1.0.0`; under 11.2 v7.13 the record must name `9f31095`, the commit WT-d timed, and give the code-path argument for `aabce6a` (F-0296 item 3). Fixed by the Engineer in CALC-004 v3.1 (text only, no re-time), with v3.2 for F-0347. QA confirmed the substance under F-0327 Q-5. **Closed** by me as finder (v7.14, D-0029) |
| F-0356 | spec-gap-technical | team | minor | (new in v7.15) decision #17's follow-ups outside my D-0031 outputs. Ruled (Team Lead, D-0031 addendum). Item 1 (HOTWORTH v1.3) and item 5 (SPEC-BEH-001 v5.4 re-quotes the rewritten row 17) **done** (v7.16). Open until items 2 to 4 are confirmed: the Test Engineer's B2a commit for `test_physics.py` and CALC-006 (item 2); QA's check that the docs carry no PENDING mark (item 3); F-0287 closed by the Test Engineer and F-0296 item 2 by QA (item 4). F-0293 closed. **Closed** by me as finder after v7.16 (D-0031 B3): item 2 `cdbb624` and CALC-006 v4.7; item 3 QA; item 4 F-0287 and F-0296 closed |
| F-0376 | design-concern | customer | major | (new in D-0034) decision #18 changes `cell` and `n_cells`, which EXT-CPGA-001 lists and the reference GA's crossover uses. **Decided: decision #19, option (A).** Written in SPEC-COMP-M4.13-CELLS v1 and v7.18 (3.2, 3.10). **Closed** by me as finder |
| F-0365 | spec-gap-technical | team | polish | (QA) 12.1.2 quoted the docs' wording with internal decision ids and "the customer", and lacked the scope and "no per-loading signal" sentences of docs commit `25ca531` (F-0362 a2 to a4). **Fixed in v7.17** (12.1.2), text only. **Closed** by me (routed to me; QA may reopen) |
| F-0343 | spec-gap-technical | team | minor | (Engineer) 7.4 set no reproducibility limit for the `solve_core` outputs and the two diagnostic keys. Ruled (Team Lead, D-0029). **Written in v7.14** (7.4): `keff` 1e-5, `power_map` 1e-4, `flux_map` 1e-4, `n_solve_unconverged` and `search_converged` equal. Fixed-pending-confirmation; the Engineer (finder) confirms |
| F-0419 | research-request | team | minor | (new in v7.20) the basis for the library's cold swing and fresh cost if RES-LIT-003 has none; a stated fallback for CALC-017. Routed to the Researcher |
| F-0420 | design-concern | team | minor | (new in v7.20) the reference GA and the CPGA assume fresh types A and B; they work on the default problem, not on a selected one. No `ssga` change in 2.1.0; recommended notice to the GA threads. Routed to the Team Lead |

### 14.1 Customer decisions open with Pete (D-0009; revised D-0011, D-0013 and D-0014), and the spec items each answer will touch
I decide none of the open items in the text. Decision 1 is decided (decision #14) and written in v6.3: V-13 and 6.6 carry it. Decision 4 is decided (decision #15) and written in v7. Decision 2 is answered by decision #16 (gate option B) and written in v7.2. B-1.9 and B-8.2 are unchanged in wording; the SPEC-BEH-001 v5 draft records decisions #14 and #15. When Pete answers an open item, I revise the items below and cite the decision in `log/decisions.md`.

| Decision | Findings | Spec items the answer will touch |
|---|---|---|
| 18 to 20. The control-cell correction (#18), the GA's crossover regions (#19, option (A)), and the results: SDM non-binding, the stuck rod as the symmetric set, the five-map 764 set (#20). **Decided** (2026-12-08) | F-0376, F-0377, F-0378 | **Written in v7.18** (3.2, 3.10, 5.6, 6.4 V-13, 6.6.1, 8.1, 8.5, 8.7, 12, 12.1.2) and SPEC-COMP-M4.13-CELLS v1. Behaviour layer: SPEC-BEH-001 v5.5 |
| 17. Does decision #14's known exception cover warm-started solves of the same map, and (from D-0023) how are the 764 misses at `2.0.0-dev.1` judged? **Decided: decision #17** (2026-12-02, M4.12). Pete chose option (0), "Accept measured, document it" (decision card, 12:32Z): the eight 764 maps (sets 330 to 335, 339 and 340) are held to their measured per-map bounds; every other map stays at 1e-4; the manual and guide state the measured numbers | F-0287, F-0293, F-0299, F-0300 | **Final in v7.15:** 6.4 V-13, 6.6, 6.6.1, 12, 12.1, 12.1.1, 12.1.2 (the docs' wording). 1.x keeps the F-0287 option 1 text (6.6.1 rule 6). Behaviour layer: SPEC-BEH-001 v5.3 (B-8.0, B-10.4, 1.2, section 16). Components: SPEC-COMP-M4.2-VERIF v1.4, SPEC-COMP-M4.12-FINAL v1.5. Left to other places: F-0356. *(v7.6 to v7.14: open; option 1 written provisionally in v7.6, option (0) in v7.8)* |
| 1. Loadings above the Chebyshev bound β; one V-13 flux miss. **Decided: decision #14** (2026-12-01, M3). Pete chose "Must pass the flux check outright" (option B; decision card, 20:54Z) | F-0142, F-0143 | **Written in v6.3**, every item the v6.1 option B list named: 6.4 V-13 and 6.6 (the adversarial set is a standing gate that a new method must pass outright; v0's one miss is documented and kept); 2.4 ("What a new method must keep"); 11.3 (d), with item 6 and the class S outlook; 11.4 (the admissibility record: C1 and C1b fail V-13 and are not admissible; C1a and C1a+C1b were already out, F-0193; C4, lean export `L4`, passes V-13 and is final class S, so it is the only admissible candidate); 12 (the manual states today's flux error). Also 6.9 R2 (the C1 and C1b near-miss note is moot). Not changed, because option C was not chosen: 8.8, β, the stopping test, 5.5, 5.6, 7.6 and 7.7. Behaviour items named in the findings (B-8.3, B-10.4, B-8.0): not in my inputs for v6.3, so not checked |
| 2. Batch dependence above B-8.2 on power-shape outputs. **Answered by decision #16** (2026-12-01, M3 gate). Pete chose gate option B, "Proceed without per-loading conv." (decision card, 23:15Z). Per-loading convergence passed its rule but was not chosen, so option C applies: the batch effect stays as in v0, and the manual documents it in F-0144's option C wording. B-8.2's scope is not narrowed (F-0144's option 3 was not chosen) | F-0144 | **Written in v7.2:** 2.5, 5.6, 6.9 items 5 and 6, 6.10, 7.6, 7.7, 11.7 and 12. Listed in v7 as the items the answer would touch: 6.9 (rule R1, the option C statement, item 6's pytest bound); 6.4 V-14 (b); 2.5 (adoption and option C); 11.7 ("The rest of the adoption rule"); 7.7 item 8 and CALC-014; 12 (the manual statement under option C). Behaviour items: B-1.9, B-8.2, B-10.7 (only Pete may change them) |
| 4. Scope of decision #14: does it also apply to per-loading convergence (PL)? **Decided: decision #15** (2026-12-01, M3). Pete chose "No, use its own rule" (option A; decision card, 21:32Z) | F-0240 | **Written in v7**, every item the option A list named: 2.4 and 2.5 (decision #14 does not apply to PL; the adoption rule stands, and PL on v0's method is adopted by the Team Lead's T-M3.6-8 decision); 11.7 (item 1 decides the cost part as written); 6.9 R3 and its adoption reference (unchanged; item 6's bound becomes the lock tolerance from M4.11; v7.2: superseded by decision #16, the bound stays the B-8.2 ceiling); 12 (with PL adopted, no batch dependence beyond round-off in the final version). Behaviour item B-1.9: holds for the final version once PL is in; the SPEC-BEH-001 v5 draft records this. (v7.2: PL is not adopted under decision #16; see Decision 2) |
| F-0135. Should a faster method also show no clear slowdown at P = 1? **Moot for M3** (Team Lead, D-0013): under decision #14 there is no faster method to select, so a P = 1 bar cannot change the selection. The finding stays with Pete's escalations until the M3 gate | F-0135 | None in M3. M3.3 still reports P = 1 beside the headline (11.3 item 2; 9.11) |
| 3. How the 0.5% bundle-power allowance applies to rodded outputs when the rod search steps differently. **Withdrawn on 2026-12-01 (D-0011)**: no M3 verdict depends on it | F-0153, F-0191 | 7.5 states the five-mode rule (v6.1): a class S verdict is final only when all five modes give it; if a verdict differs between modes, the method is not adopted until Pete chooses the rule, and the Liaison puts the question to him with that case's facts (F-0191). The items that point to that rule: 11.3 (c) and item 5; 2.5 and 11.7 (the class S part of the per-loading convergence adoption rule); 7.7 item 6. "Provisional" is removed (T-M3.4-3). If the question is put, a C-type answer would also touch how B-10.4 is applied to rodded outputs |

Decided at the M2 gate (decision #13): F-0021 (committee recommendation: measure now, per-loading convergence under a cost rule, otherwise C), F-0022 A, F-0023 B, F-0080 B, F-0125 A, F-0126 A. F-0060 and F-0120: fixed in v3; the Engineer confirms. F-0112 closed. F-0061 closed. F-0127: the Team Lead chose option 1 (CALC-011, with an A/A paired run); I confirmed the paired-rule values from it in v6 (11.1 rule 2a) and closed it as finder. F-0020: V-05 now judges against the BM-07-2D values reproduced in CALC-001 v2; I confirmed this in the finding, which is closed. Other choices in v4 (pre-release identifiers, the order of the steps, keeping all baselines, the stamp route, the refusal in `analyze.py`, no model-side objective functions) are team choices that change no behaviour Pete owns beyond decisions #12 and #13.

## 15. Traceability to the brief
| Brief item | Sections |
|---|---|
| AC-1 | 2.2, 2.4, 2.5, 5.5, 5.6, 6.9, 7, 8, 9.9 |
| AC-2 | 2.3, 2.4, 3, 4.1, 4.7, 5.7, 9 |
| AC-3 | 6 (6.9 batch dependence) |
| AC-4 | 8, 12 |
| AC-5 | 7, 10 |
| AC-6 | 4 |
| AC-7 | 3, 9.11, 12 |
| AC-8 | 13 |
| AC-9 | 2.2, 2.4, 2.5, 4.6, 7.5, 8.8, 8.9, 11 (11.6 basis, 11.7) |
| AC-10 | 5 (5.7 saved GA results, 5.8 CPGA) |
| AC-11 | 3.5, 5.6, 8.5, 12 |
| AC-12 | 8.3, 12 |
| AC-13 | 8.7, 12 |
| AC-14 | 12 |
| AC-15 | 2.1, 2.3, 3, 4.1, 5.2, 5.6, 7.3, 9, 9.12, 10, 12 |
| UC-001 | 3.3, 3.4, 4.3, 6.9 |
| UC-002 | 3.6, 4.4, 5.2, 9.7 |
| UC-003 | 3.1 (`core_data_path`), 3.5, 4.3 |
| UC-004 | 5, 7, 9.8, 10 |
| UC-005 | 3.4, 8 |
| UC-006 | 8, 12 |
| Q1 (answered, decision #11) | 9 |
| Decision #12 (1) once for final | 5.5, 5.6, 7.6, 7.7 (CALC-014) |
| Decision #12 (2) one pull request | 5.5, 5.6 |
| Decision #12 (3) any optimizer | 2.3, 2.5, 5.7, 9.11, 9.12, 11.3 |
| Decision #13 committee recommendations | 2.4, 2.5, 3.4, 5.7, 6.9, 7.5, 7.7, 11 |
| F-0127, F-0128 (Team Lead's decisions) | 11.1 (rules 2, 2a, 8), 11.3 (b) |
| Team Lead's D-0009 rulings (F-0148, F-0150, F-0152, F-0156, F-0157, F-0158) | 6.10, 7.4, 7.5, 9.3, 9.4, 11.1 (rules 2, 2a, 2b), 11.2, 11.3, 11.6.1, 11.7 |
| Team Lead's D-0010 rulings (section 3: F-0161, F-0177, F-0179, F-0180, F-0181, the WT-2 split, the 2,500 s cap, the case rule and its fallback; section 2: F-0165, F-0167) | 6.4 V-13, 11.1 (rules 2, 2a, 2b, 2c, 3, 5, 6), 11.2, 11.3, 11.4, 11.6, 11.6.1, 11.7 |
| Team Lead's D-0011 rulings (F-0190, F-0193, F-0194, F-0199, F-0204, F-0205, F-0207; Decision 3 withdrawn) | 2.5, 6.1, 6.9, 6.10, 7.5, 7.7, 11.1 (scope, rule 2b), 11.3, 11.4, 11.6, 11.6.1, 11.7 |
| F-0187 as reopened by the Engineer (v6.1) | 1.3, 11.1 rule 2c, 11.6.1 (12), 13; F-0210 |
| Team Lead's D-0012 rulings (F-0208, F-0225, F-0213; F-0210 placeholder) | 1.3, 2.4, 11.1 (rules 2c, 3, 5), 11.3, 11.4, 11.6, 11.6.1 (12), 11.7, 13; F-0229 |
| Decision #14 (Decision 1, option B: a new method must pass V-13 outright) | 2.4, 6.4 V-13, 6.6, 6.9 (R2 note), 11.3 (d) and item 6, 11.4, 11.6, 12, 14.1 |
| Team Lead's D-0013 rulings (F-0210 scope reduced, F-0229 option 2, F-0135 moot for M3; F-0240 raised) | 2.5, 9.11, 11.1 rule 2c, 11.3, 11.6, 11.6.1 (12), 11.7, 13, 14.1; F-0242 |
| Decision #15 (F-0240, option A: per-loading convergence is judged by its own rule) | 2.4, 2.5, 11.7, 12, 14.1 |
| Team Lead's D-0014 rulings (M3 results: v0's solver stays; per-loading convergence adopted, T-M3.6-8; the version sequence; F-0241; F-0246 option 1; F-0247; the F-0210 value) | 1.3, 2.3, 2.5, 5.6, 6.9, 6.10, 7.6, 7.7, 11.1 (scope, rules 2b, 2c, 5, 6), 11.3, 11.4, 11.5, 11.6, 11.6.1 (12), 11.7, 12, 13, 14 |
| Team Lead's D-0015 rulings (F-0251 items 2, 3, 5 and 6: the M4 pre-check, the product-layout A/A run, no CALC-014 speed-up section, WT-h's basis on 2.0.0; the F-0254 check) | 1.3, 7.7, 11.1 (scope, rule 2c), 11.2, 11.3, 11.6, 11.7, 13, 14; F-0255 |
| Team Lead's D-0017 rulings (F-0260: `test_cpga.py` is an existing test under B-2.3; F-0136 confirmation) | 6.4 V-05, 9.5, 10.2, 14; F-0267 |
| Team Lead's D-0018 items (T-M4.10-2 component note; F-0267 closed; F-0271 ruling under decision #16) | 9.5, 9.9, 12, 14; SPEC-COMP-M4.10-SPLIT |
| Team Lead's D-0020 rulings (F-0279; F-0280 option 1; F-0281 items 1 to 5; WT-d option (b)) | 4.3, 6.4 V-11, 9.5, 11.1 rule 2c, 11.2, 14; SPEC-COMP-M4.3-CHECKS v1.1, SPEC-COMP-M4.4-STAMP v1.1, SPEC-COMP-M4.2-VERIF v1.1 |
| Team Lead's D-0021 items (F-0022 A text alignment; the seam call form as built; F-0287 option 1, provisional on decision #17) | 2.4, 4.3, 4.5, 6.4 V-13, 6.6, 14, 14.1; F-0293 |
| Team Lead's D-0023 items (F-0304 ruling: exact tolerances, CLI tests on the running version's baseline, fast V-13 set on the version under test; F-0305; decision #17 option (0), provisional) | 6.4 V-13, 6.6, 6.6.1, 7.4, 7.6, 12, 12.1.1, 13, 14, 14.1; SPEC-COMP-M4.5-HOTWORTH v1.1, SPEC-COMP-M4.12-FINAL v1.1; F-0298 |
| Team Lead's D-0024 rulings (F-0298: eight maps, 1e-4, VERIF v1.3, B-2.3 confirmed; F-0306: five-figure values, the fast V-13 set stored per version, 1.0085e-4 at 1.x; F-0307 item 6 accepted) | 6.4 V-13, 6.6.1, 10.1, 12, 12.1, 12.1.1, 13, 14, 14.1; SPEC-COMP-M4.2-VERIF v1.3, SPEC-COMP-M4.5-HOTWORTH v1.2, SPEC-COMP-M4.8-DOCS v1.1; F-0309 |
| Team Lead's D-0025 items (FINAL 7 item 1 names the three `d9dfba5` test files, F-0311 item 1 and F-0314 item 1; the extra 2.0.0 skip, F-0314 item 4; the stored fast set in FINAL, F-0309; CALC-014's name, F-0310 item 4; decision #17 left PENDING) | 6.10, 12.1.1, 13, 14, 14.1; SPEC-COMP-M4.12-FINAL v1.2; F-0315 |
| Team Lead's D-0025 follow-up rulings (F-0315 option (A): 2.0.0 tagged on T after the Test Engineer's phase-1 commits, FINAL v1.3 6.3 and 7 item 6; phase 3: the integration timing runs start on `c477d3b` and count for 2.0.0 only if `toybwr/`, `ssga/`, `benchmarks/` and the scripts are byte-identical between `c477d3b` and the tag commit) | 5.6, 6.10, 11.1 (M4 pre-check table), 11.2, 12.1.1, 14; SPEC-COMP-M4.12-FINAL v1.3 |
| Team Lead's D-0026 items (the validity rule with named paths; F-0315 closed, the tag on `c477d3b`; F-0325; F-0327 Q-5, the carry-over rule) | 5.6, 11.1 (M4 pre-check table), 11.2, 12.1.1, 13, 14; SPEC-COMP-M4.12-FINAL v1.4, SPEC-COMP-M4.9-INTEG v2; F-0328 |
| Team Lead's D-0028 item 1 (F-0327 Q-5 reopened: WT-d's commit `9f31095` named; carry-over widened to code off the timed path, with a code-path argument; F-0296 item 3 cited for `aabce6a`; no re-time) | 11.2, 13, 14; F-0342 |
| Team Lead's D-0029 ruling on F-0343 (reproducibility limits for the `solve_core` outputs and the two diagnostic keys, read from B-8.2); F-0342 closed | 7.4, 13, 14 |
| Decision #17, option (0) (`log/decisions.md` row 17); the Team Lead's D-0031 assignment (final text, marks cleared, F-0337, F-0299 and F-0300 closed, the docs' wording) | 6.4 V-13, 6.6, 6.6.1, 12, 12.1, 12.1.1, 12.1.2, 14, 14.1; SPEC-BEH-001 v5.3; SPEC-COMP-M4.2-VERIF v1.4; SPEC-COMP-M4.12-FINAL v1.5; F-0356 |
| Decisions #18, #19 and #20; D-0034 and D-0035 (T-M4.13-2) | 3.2, 3.10, 5.6, 6.4 V-13, 6.6.1, 8.1, 8.5, 8.7, 12, 12.1.2, 13, 14, 14.1; SPEC-COMP-M4.13-CELLS v1; SPEC-BEH-001 v5.5 |
| Customer Decision 2 (open with Pete); Decision 1 (decided, #14); Decision 4 and F-0240 (decided, #15); Decision 3 (withdrawn, D-0011) | 14.1; 2.5; 7.5 (five-mode rule) |
| Decisions #31 to #33; D-0050 (T-MC02-2); F-0700, F-0701, F-0780, F-0781 | 3.3, 3.4, 3.5, 4.2, 4.3, 5.5, 5.6, 7.4, 7.6, 7.7, 8.6, 9.2, 16.7, 17; SPEC-COMP-MC02-LOADINGS v1; SPEC-COMP-MC02-EXTRAP v1; SPEC-BEH-001 v5.9 |
| Decisions #24 and #25; D-0040 (T-MC01-2); F-0406, F-0407, F-0408 | 2.3, 3.1, 3.2, 3.5, 3.6, 4.2, 4.3, 5.1, 5.6, 7.6, 8.4, 9.2, 13, 14, 16; SPEC-COMP-MC01-FUELLIB v1; SPEC-BEH-001 v5.7 |

## 16. The fuel-type library and the fresh-type selection (release 2.1.0; decisions #24 and #25)

The design is SPEC-COMP-MC01-FUELLIB v1. This section gives the parts the rest of this spec refers to.

### 16.1 Data
Each core data file's `fuel_types` holds A, B and the 40 library types `E<ee>G<g>` (enrichment 4.2 to 4.9 wt% in tenths; Gd2O3 0, 2, 4, 6, 8 wt% in each of 12 Gd rods, decision #25). Every record has `label`, `library`, `enrichment_wt_pct`, `gd2o3_wt_pct` (null for A and B: not stated), `n_gd_rods` and the seven curve, swing and cost keys of 3.5. A and B keep every 2.0.0 value and label. The 40 records come from CALC-017 (16.5). The three files hold the same records; `ssga/data/` holds byte-identical copies (9.2).

### 16.2 Selection and `types`
`ToyBWR(path, *, fresh_types=None)`.
- `None`: the default problem. `types` = sorted non-library types (`["A", "B"]`); `fresh_types` = sorted types of the file's fresh entries (`["A", "B"]`); the inventory is the file's; no selection part in the identifier. Bit-identical to 2.0.0.
- `"all"` or a list of names: `fresh_types` = the expanded, sorted selection; `types` = sorted(`fresh_types` ∪ the types of the file's non-fresh entries). A and B sort first (0 and 1). `tp` follows `types`.
- Checks: E-L18 (4.2). Under a selection, E-E12 (4.3).

### 16.3 Problem inventory under a selection
Fresh first: for each type of `fresh_types` in order, F candidates at 0 GWd/t, batch `"fresh"`, F = the number of fresh entries in the file's inventory (30, 70, 95). Then the file's non-fresh entries in file order. Ids 0 to n_cand − 1. `reference_pattern` = None. E-L13 and E-L15 run on this inventory. *(v7.23)* The depletion window is 11 steps if the choice holds a library type, else the file's `cycle.n_steps` (16.7). Choosing `["A", "B"]` explicitly is not the default problem (60 fresh candidates on the 240 core).

### 16.4 Identifier, version and lock
`MODEL_VERSION` 2.1.0 (5.6 step 5); `RELEASED_DATA_SHA256` replaced by the 2.1.0 hashes; selection part `.types.<12 hex>` (5.1); baseline `_2.1.0` byte-identical to `_2.0.0` (7.6). The lock covers the default problem; tests T-7 to T-17 of SPEC-COMP-MC01-FUELLIB 7 cover the selection, including that A and B evaluated on a selected problem give the default problem's numbers bit for bit.

### 16.5 Generator notebook CALC-017
`build/calcs/CALC-017-fuel-library.ipynb`. Inputs: the decision #25 reading (one cell), the A and B anchors from tag 2.0.0, the scaling rules of RES-LIT-003 (one cell per parameter, cited; F-0419 for the cold swing and cost), the rounding rule. Output keys per library type, exactly: `label`, `library`, `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`, `k0`, `E_bo`, `k_peak`, `b`, `cold_swing0`, `cold_swing_slope`, `cost_Musd`. Outputs: `CALC-017-fuel-library.json` (the 42 records and the canonical hash of `fuel_types`, which a repository test holds as a literal), the three data files, eight figures and a parameter table for the manual. Checks: A and B unchanged; the six files' `fuel_types` equal its output; every other key unchanged from 2.0.0; E-L08, E-L16, E-L17 pass with `fresh_types="all"`; the trend checks of SPEC-COMP-MC01-FUELLIB 3.9 [R1 to R4, R11; R12 and R13 consistent]; k-inf positive from 0 to 120 GWd/t; the default problem of each core equal to 2.0.0's.

### 16.7 Depletion window under a selection (v7.23; decision #26, rule (a))
`n_steps` = `toybwr.model.LIBRARY_N_STEPS` (11) if any chosen fresh type has `"library": true`, otherwise the file's `cycle.n_steps`. Set in `__init__` after the problem inventory and before `_validate` (so E-L15 runs at it). Default problem, `["A", "B"]`, `["A"]`, `["B"]`: 7, bit-identical to 2.1.0 at `a440f31`. Any choice with a library type, and `"all"`: 11, old cap 1271.74 EFPD (*(v7.24)* no longer a limit: Eq. 10, 8.6), state arrays with 12 states; `n_lim`, `R`, `pbpr`, `sdm`, `E_target`, `cv` keep their definitions and, on the shipped files, their values. The identifier needs no change: N is a function of the choice (in `.types.`) and the data (in `+data.`). Stated limitations: under `"all"` random-key loadings hold nearly every position fresh and all sit at the cap (FUELLIB 3.4.2, F-0595; *(v7.24, decision #33)* they are now all extrapolated past the window, with distinct lengths that rank them only coarsely, SPEC-COMP-MC02-EXTRAP 3.4); nodal exposures reach 52 to 68 GWd/t, past the 0 to 40 GWd/t accuracy range of the library basis (FUELLIB 3.4.3, F-0596).

### 16.6 Riskiest assumption
That 42 records in the file leave the default problem bit-identical. The `_2.1.0` against `_2.0.0` byte check (7.6) tests it first, before the selection code is relied on.

## 17. Assembly loadings and the uncapped cycle length (release 2.2.0; decisions #31 to #33)

The designs are SPEC-COMP-MC02-LOADINGS v1.2 and SPEC-COMP-MC02-EXTRAP v1.2 (v7.26; v1.1 at v7.25; v1 before). This section gives the parts the rest of this spec refers to.

### 17.1 Loadings
Every fuel type of the three files carries `u235_kg_per_m` and `gd2o3_kg_per_m` on the top-level `loading_basis` (3.81 m, 92 rods; uranium from `cycle.assembly_mass_tHM`), stored to 6 decimals and checked within 1e-6 kg/m (E-L19, E-L20, 4.2). A and B state `gd2o3_wt_pct` 5.0 and 3.75 (decision #32). `fuel_loadings(types=None)` (3.3; E-E13, E-E14). No physics reads them; no number moves (proof 1). CALC-020 writes the files. *(v7.25)* Sources of the basis and the molar masses (AME2003 isotope masses, IUPAC oxygen) are in LOADINGS 3.2 (`research/literature-addendum-03.md`); "all 92 rods full length" is a stated simplification of decision #31's basis (F-0855, with the customer).

### 17.2 Extrapolation
Eq. 10 (8.6): the 2.1.0 extrapolation to the old cap, then the steeper of the last step's slope and the LRM slope, with no upper limit; byte-identical below the old cap; new result keys `L_extrapolated`, `L_extrap_efpd` (3.4). `shortfall`, `E_target` and every other key do not move (EXTRAP 3.6). Lock limits 7.4; baseline 7.6; report CALC-021 (7.7).

### 17.3 Version
`2.2.0-dev.1` at commit L (internal), `2.2.0` at commit X; `_2.2.0` and the lock switch at K (5.5, 5.6 step 6). *(v7.26; D-0054, F-0811)* The tag `2.2.0` goes on M `576c314`, the last code commit (after it, S2 and D touch only `docs/`); v7.24 and v7.25 put it on K.

### 17.4 Riskiest assumption
That the extrapolated lengths order very reactive loadings well enough to help an optimizer. CALC-021-proto: rank correlation 0.978 (240), 0.779 (560), 0.886 (764) pooled over the D-0050 proceed sets, 0.96 to 0.99 on the default problem alone; F-0782 is with the Team Lead. *(v7.25)* Ruled in D-0051: R4 stands, and the risk is accepted with documented limits. Measured at X (CALC-021 (c)): 0.970 (560) and 0.962 (764) on the default problem, 0.692 and 0.526 on `["A", "B"]`, never below 2.1.0; the guard passed (EXTRAP 3.4, 9).

