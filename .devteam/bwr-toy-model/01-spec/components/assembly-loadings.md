---
id: SPEC-COMP-MC02-LOADINGS
type: component
author_role: architect
milestone: MC-02 (release 2.2.0)
version: 1.2
status: in-review   # approved once the customer answers F-0855 (the basis text of 3.2 and 9 assumes "keep")
owner: team
inputs: ["D-0050 (T-MC02-2, Part 1)", "D-0049 (T-MC02-2 items 1 to 10, task text only)", log/feedback/FB-0002.md, findings/F-0700, findings/F-0701, "log/decisions.md rows 24 to 33 (#25, #29, #31, #32)", "SPEC-BEH-001 (v5.8)", "SPEC-TECH-001 (v7.23)", "SPEC-COMP-MC01-FUELLIB (v1.5: 3.2, 3.6 to 3.9, 7, 9)", "SPEC-COMP-M4.12-FINAL (3, 4)", "SPEC-COMP-M4.4-STAMP (7.1)", "SPEC-COMP-M4.1-LOCK (3, 4)", "SPEC-COMP-M4.3-CHECKS", "RES-LIT-003 (LR-4.2, LR-4.7, LR-4.8)", docs/fragments/MC01-library-basis.md, build/calcs/CALC-017-fuel-library.ipynb, "build/calcs/CALC-021-proto-extrapolation.ipynb (Part B)", "toybwr/ and tests/ at b1a28ca (read only)", "v1.1: D-0051 (T-MC02-2b)", "D-0052 (T-MC02-2b items A to F)", research/literature-addendum-03.md, findings/F-0783, findings/F-0790, findings/F-0791, findings/F-0854, findings/F-0855, "build/notes/T-MC02-3.md (gate 1, test-run tables)", "repository at b2be786 (read only)", "v1.2: D-0054 (T-MC02-2c item A; Notes section 1)", findings/F-0811, findings/F-0860, "build/notes/T-MC02-3.md (commit table, final)"]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, writer, liaison, release-manager, researcher]
---

# Component note: assembly loadings for every fuel type (release 2.2.0)

## 0. Change note

Version 1.2 (dispatch D-0054, task T-MC02-2c, cycle MC-02, 2026-12-09). Text only. No rule, key, value, stored loading, data hash or test row changes.

| Section | Change | Basis |
|---|---|---|
| 3.6 | The tag `2.2.0` goes on M `576c314`, the last code commit, not on K; K stays the lock switch; M and S2 are listed; the Release Manager tags locally and the customer pushes | D-0054 item A, Notes 1; F-0811, F-0860 |
| 13 | F-0811's state | D-0054 item D |

Version 1.1 (dispatch D-0051 and D-0052, task T-MC02-2b, cycle MC-02, 2026-12-09). Text only. No rule, key, value, stored loading, data hash or test row changes; every edit brings the text into line with the sources or with the tests already built at commits L and X.

| Section | Change | Basis |
|---|---|---|
| 3.2 | The active height, the rod count and the molar masses cite `research/literature-addendum-03.md` (RES-LIT-004), LR-4.1 to LR-4.4 | D-0051 T-MC02-2b item 2; F-0783 |
| 3.2 | The U-235 and U-238 masses are labelled AME2003 (R68), not AME2020; one sentence on the AME2020 difference; oxygen keeps "IUPAC conventional atomic weight" (LR-4.4) | D-0052 item A; F-0854 (text) |
| 3.2, 9 | "92 rods treated as full length" is stated as a simplification of the basis, against the published 78 full-length and 14 part-length rods. This text records decision #31's basis as a simplification; whether the basis stays is with the customer (F-0855, escalated). The text assumes "keep", as the Team Lead plans | D-0052 item B; F-0855 (text only) |
| 3.4 | The E-L20 example's stored value is 0.24531 (it fails the check), as `toybwr/tests/test_loadings.py` uses; the rest of the message is unchanged | D-0052 item C; F-0790 |
| 3.6 | The readers table lists `test_version.py` and the adapter's CLI-equivalence tests among the stops by design at L and X; gate 1 says how to run and gives the expected stop counts | D-0052 item D; F-0791 |
| 13 | Findings, with their state | D-0052 item F |

Version 1 (dispatch D-0050, task T-MC02-2, cycle MC-02, 2026-12-09). First version. Authority: decision #31 (FB-0002: loadings for every fuel type on one stated basis, held in the data file, exposed through the API; the default problem bit-identical) and decision #32 (A 5.0 wt% Gd2O3 with 8 rods, B 3.75 wt% with 5 rods). No number of any result moves. Hand checks: CALC-021-proto Part B.

## 1. What this note is

It fixes, for the Engineer (CALC-020, commit L), the Test Engineer and the Writer: the two loading keys of each fuel type and the basis block, their formulas, the load-time check, what a 2.1.0 file does, the method `ToyBWR.fuel_loadings`, the version and lock steps, every reader of the data hash and the version, the interface of CALC-020, and the test rows. The uncapped extrapolation, which lands after it in commit X, is SPEC-COMP-MC02-EXTRAP.

## 2. Terms

| Term | Meaning here |
|---|---|
| loading | mass per metre of active fuel height, kg/m, of one assembly |
| e | `enrichment_wt_pct`: U-235 as wt% of uranium |
| w | `gd2o3_wt_pct`: Gd2O3 as wt% of the oxide of one gadolinia rod |
| n_gd | `n_gd_rods` |
| M_U | uranium mass per assembly, kg: 1000 · `cycle.assembly_mass_tHM` (180 kg in the shipped files) |
| H, N | `loading_basis.active_height_m` (3.81 m), `loading_basis.n_fuel_rods` (92) |
| described type | a type with the descriptor keys (FUELLIB 3.2) |

## 3. Decisions

### 3.1 Data keys (item 1)

Two keys in each `fuel_types` record, written right after `n_gd_rods`:

| Key | Type | Units / meaning |
|---|---|---|
| `u235_kg_per_m` | float ≥ 0 | U-235 per metre of active height of one assembly, kg/m |
| `gd2o3_kg_per_m` | float ≥ 0 | Gd2O3 per metre of active height of one assembly, kg/m; 0 for a type without Gd rods |

The names are the proposed ones that the consumer accepted; no rename. In a file with a basis block, every fuel type carries both keys; in a file without one, none does (3.4).

### 3.2 The basis block and the formulas (item 2)

One top-level object, `loading_basis`, written right after `fuel_types`:

```json
"loading_basis": {"active_height_m": 3.81, "n_fuel_rods": 92}
```

The uranium mass is **not** repeated: the block reuses `cycle.assembly_mass_tHM` (0.18 tHM = 180 kgU), the key the cycle length already uses (EFPD per GWd/t), so the two can never disagree and no agreement check is needed. Basis (the Liaison's reading, decision #31): all rods full length; every rod holds the same uranium mass; a gadolinia rod adds Gd2O3 at w wt% of its own oxide, at the type's enrichment.

**Sources and the stated simplification (v1.1).** Sources are from `research/literature-addendum-03.md` (RES-LIT-004), graded as there:
- **Active height 3.81 m (150 in):** the full-length active fuel length of GE14 (ORNL/SPR-2021/2093, R62, Table 21: 381 cm) and of typical BWR/4-6 assemblies (NEDO-33977, R64, Table 2-1: 3810 mm; vendor). LR-4.1, moderate.
- **92 fuel rods:** the rod count of the published 10x10 designs with two water rods, GE14 and GNF2 (R62 Table 21; R63 and R64, vendor). LR-4.2, moderate.
- **All 92 rods full length: a stated simplification of the basis.** The model treats all 92 rods as full length. The published 92-rod 10x10 designs (GE14, GNF2) have 78 full-length and 14 part-length rods (LR-4.2: R62 sec. 2.2.1.1, R63, R64 Table 2-1, R65). If their gadolinia rods are full length, such an assembly holds about 7% more Gd2O3 per metre than the basis gives (type A: about 0.263 against 0.2453 kg/m; addendum-03 Appendix A). No public source says whether they are. The U-235 loading does not depend on the rod count (formula 5). Whether the basis stays is the customer's decision (F-0855, escalated); this text assumes it stays.
- **Molar masses:** formula 1 below (LR-4.3, LR-4.4, moderate).

Formulas (kg, kg/m; computed in float64 in this order):

1. Uranium molar mass at enrichment e (two isotopes; U-234 neglected): A_U(e) = 1 / ((e/100) / 235.0439299 + (1 − e/100) / 238.0507882) g/mol. Isotope masses from the 2003 atomic mass evaluation, AME2003 (Audi, Wapstra and Thibault, Nucl. Phys. A729, 337, 2003; addendum-03 LR-4.3, R68), rounded to 7 decimals. AME2020 (R67) differs by at most 1.8e-6 g/mol, and no stored loading changes (addendum-03 Appendix A: largest unrounded difference 3.9e-10 kg/m against the 1e-6 rounding step). O = 15.999 g/mol, the IUPAC conventional atomic weight (Meija et al. 2016, R69, Table 3; the 2021 report, R70, gives the same value as the abridged standard atomic weight, which replaces the conventional one; addendum-03 LR-4.4).
2. Uranium per rod: m_U = M_U / N.
3. UO2 per rod: m_UO2 = m_U · (A_U(e) + 2 · 15.999) / A_U(e). (The ratio follows the enrichment: 1.134479 at 3.6 wt%, 1.134501 at 4.9 wt%. That relative change of about 2e-5 moves the largest Gd2O3 loading by about 1e-5 kg/m, ten times the tolerance of 3.4, so a fixed ratio would not do.)
4. Gd2O3 per gadolinia rod: m_Gd = m_UO2 · w / (100 − w); w = 0 gives 0.
5. Loadings: `u235_kg_per_m` = (e/100) · M_U / H; `gd2o3_kg_per_m` = n_gd · m_Gd / H.
6. Stored value: `round(x, 6)` (Python's round, then written by `json.dumps`).

The U-235 loading does not depend on N or on the gadolinia (every rod holds the same uranium); the gadolinia adds oxide on top of the rod's UO2. Hand check of A (e 4.2, w 5.0, 8 rods; CALC-021-proto Part B): A_U = 237.9230 g/mol; m_U = 180/92 = 1.956522 kg; m_UO2 = 2.219652 kg; m_Gd = 0.116824 kg; `gd2o3_kg_per_m` = 8 · 0.116824 / 3.81 = 0.245299; `u235_kg_per_m` = 0.042 · 180 / 3.81 = 1.984252.

| Type | e | w | n_gd | `u235_kg_per_m` | `gd2o3_kg_per_m` |
|---|---|---|---|---|---|
| A | 4.2 | 5.0 | 8 | 1.984252 | 0.245299 |
| B | 3.6 | 3.75 | 5 | 1.700787 | 0.11349 |
| E45G0 | 4.5 | 0 | 0 | 2.125984 | 0.0 |
| E45G4 | 4.5 | 4 | 12 | 2.125984 | 0.291294 |
| E49G8 | 4.9 | 8 | 12 | 2.314961 | 0.607922 |

CALC-020 writes all 42 (the Writer's Appendix J table comes from its output).

### 3.3 A and B (item 3; decision #32)

Inputs to CALC-020, stated once (one input cell):

| Type | `gd2o3_wt_pct` | `n_gd_rods` | Basis |
|---|---|---|---|
| A | 5.0 | 8 | E_bo = 2.4 GWd/t per wt% (RES-LIT-003 LR-4.2; the MC01 library basis), A's E_bo 12.0 → 5.0 |
| B | 3.75 | 5 | the same rule, B's E_bo 9.0 → 3.75 |

A and B keep every curve, cost and label value; only `gd2o3_wt_pct` changes from null to the number (B-13.2 is amended, decision #32). E-L16 already accepts both values (in [0, 20], Gd rods > 0).

### 3.4 Load-time check (item 4)

**Precision and tolerance.** Stored to 6 decimals; the check fails when |stored − recomputed| > 1e-6 kg/m. A correct file differs by at most the rounding half-unit, 5e-7, plus float error: the worst case over the 42 types is 4.73e-7, a slack of 2.1 under the tolerance. The smallest changes it must catch (CALC-021-proto Part B, smallest effect over all 42 types):

| Change | Smallest change of a loading (kg/m) | Margin over 1e-6 |
|---|---|---|
| enrichment ± 0.001 wt% | 4.7e-4 (B) | 472 × |
| Gd2O3 ± 0.001 wt% | 3.1e-5 (B, 5 rods) | 31 × |
| one Gd rod more or fewer | 1.2e-2 (E42G2) | 11 890 × |
| active height ± 1 mm | 4.5e-4 (B) | 446 × |
| uranium mass ± 1 kg | 9.4e-3 (B) | 9 449 × |

**Rules** (new, after E-L12, at the end of `checks.check_data`; messages in the FUELLIB 3.8.1 form: file values as parsed, `_j`). Each direction has its own message. Context: the file's base name.

**E-L19, presence and shape.** In this order, the first broken one raises:
1. `loading_basis` present but not an object → `loading_basis must be an object; got list`.
2. a key missing from the block, in the order `active_height_m`, `n_fuel_rods` → `missing key 'loading_basis.n_fuel_rods'`.
3. `active_height_m` not a number > 0 → `loading_basis.active_height_m must be a number > 0; got 0`; `n_fuel_rods` not an integer > 0 → `loading_basis.n_fuel_rods must be an integer > 0; got 92.5`.
4. Then the types, in sorted order; for each type, (a) to (f):
   - (a) no block, a loading key present → `fuel_types.A has u235_kg_per_m but the file has no loading_basis; add the block or remove the loadings`;
   - (b) block present, a loading key missing → `missing key 'fuel_types.A.gd2o3_kg_per_m' (the file has loading_basis, so every fuel type has both loadings)`;
   - (c) block present, type not described → `fuel_types.A has no enrichment_wt_pct, gd2o3_wt_pct or n_gd_rods; a file with loading_basis describes every fuel type`;
   - (d) block present, `gd2o3_wt_pct` null → `fuel_types.A has gd2o3_wt_pct null, so its Gd2O3 loading cannot be checked; a file with loading_basis states gd2o3_wt_pct`;
   - (e) block present, `n_gd_rods` > `n_fuel_rods` → `fuel_types.E45G4 has n_gd_rods 12, more than loading_basis.n_fuel_rods 10`;
   - (f) a loading not a number ≥ 0 → `fuel_types.A.u235_kg_per_m must be a number >= 0; got null`.

   Keys are checked in the order `u235_kg_per_m`, `gd2o3_kg_per_m`. Without a block, (a) is the only rule, so a 2.1.0 file (no keys, no block) passes untouched.

**E-L20, values.** With a block, after E-L19 has passed for every type: for each type in sorted order and each key in that order, recompute by 3.2 (unrounded) and fail when the stored value differs by more than 1e-6: `fuel_types.A.gd2o3_kg_per_m is 0.24531, but enrichment_wt_pct 4.2, gd2o3_wt_pct 5.0, n_gd_rods 8 and loading_basis give 0.245299 (tolerance 1e-06 kg/m)`. The recomputed value prints as `round(x, 6)`, by `repr`. (v1.1, F-0790: the example's stored value is 0.24531, off by about 1.1e-5. A stored 0.2453 would pass: it is about 6.8e-7 from the unrounded 0.2452993.)

Place: `check_data` calls `_check_loadings(d, name)` (E-L19 then E-L20) after `_check_inventory`. E-L16 and E-L17 have run, so descriptors of described types are valid; `cycle.assembly_mass_tHM` has passed E-L09 (> 0). Cost: 42 records, negligible against one evaluation.

**2.1.0 and 2.0.0 files** (decision #29, B-9.12, B-13.8): a file with no `loading_basis` and no loading keys passes E-L19 and E-L20 untouched and loads as before; its identifier ends `.local` (its data hash is not a 2.2.0 hash). On such a model, `fuel_loadings` raises E-E14 (3.5). Nothing is narrowed: every file 2.1.0 accepts is still accepted, unless it already carries a key named `loading_basis`, `u235_kg_per_m` or `gd2o3_kg_per_m` that breaks E-L19 or E-L20 (no shipped or documented file does).

### 3.5 The method (item 5)

```python
ToyBWR.fuel_loadings(types=None) -> dict[str, dict[str, float]]
```

- `types=None`: every fuel type of the data file (all 42 in the shipped files), whatever the problem's `fresh_types`: an optimizer needs the whole library's scale, not only the chosen types. A list or tuple of names: those types. Duplicates give one entry; an empty list gives `{}`.
- Returns `{name: {"u235_kg_per_m": float, "gd2o3_kg_per_m": float}}`, keys in sorted order, values the stored file values as Python floats, new dicts on every call (changing them changes nothing in the model).
- **E-E13** (bad argument; context `ToyBWR.fuel_loadings(types) [<file>]`):
  - a str → `types must be None or a list of fuel-type names; got the str 'E45G4' (write ['E45G4'])`;
  - another type → `types must be None or a list of fuel-type names; got int`;
  - an element not a str → `types[0] must be a fuel-type name (str); got 3`;
  - an unknown name → `types[1] 'E45G9' is not a fuel type of this data file (defined: A, B, E42G0, ..., E49G8)` (the full sorted list, FUELLIB 3.8.1).
- **E-E14** (no loadings), after E-E13: `ToyBWR.fuel_loadings(types) [<file>]: the data file has no assembly loadings (no loading_basis); data files before 2.2.0 have none`.
- The basis is **not** exposed by the method: no stated need, and it stays readable as `model.data["loading_basis"]` (lean).
- **No CLI change**: no use case asks for the loadings on the command line.

### 3.6 Version, data hash and lock (item 6)

- **Commit L:** CALC-020's three files in `toybwr/data/`, copied byte-identical to `ssga/data/`; the checks (3.4); the method (3.5); `MODEL_VERSION = "2.2.0-dev.1"` (internal: a data change with no number moving, distinct from both 2.1.0 and the 2.2.0 release, SPEC-TECH-001 5.5); `RELEASED_DATA_SHA256` replaced by the three new hashes (7.6: replaced, not extended). The lock stops by design (no `_2.2.0-dev.1` baseline; the STAMP 7.1 rule-5 message).
- **Proof 1 (after L):** a candidate `_2.2.0` generated from a clean checkout of L with `--commit`, compared with `_2.1.0` by the FINAL 3 rule: every array byte-identical; only the metadata fields named there differ. Selection identity on all three cores with `["A", "B"]`, one library-only choice and `"all"`, reference and seeded random keys: every output byte-identical between a b1a28ca worktree and L. Kept under `build/logs/T-MC02-3/proof-1/`, not committed.
- **Commit X** (EXTRAP): `MODEL_VERSION = "2.2.0"`; no data change, so `RELEASED_DATA_SHA256` stays.
- **Commit K:** `_2.2.0` and the lock switch. The permanent test is EXTRAP 6.4 (it replaces D-0049's "byte-identical arrays", because X moves `L_efpd` on capped rows).
- *(v1.2; D-0054, F-0811 and F-0860)* **Commit M `576c314`:** the molar-mass source comment in `toybwr/checks.py` (F-0854); the last code commit. **Commit S2 `dbd59c3`:** the programmer's manual listings pinned to M (a commit cannot pin its own hash); it touches only `docs/bwr-toy/programmers-manual/`. The order is L, X, K, S, M, S2, D (EXTRAP 3.7).
- **Tag `2.2.0` on M `576c314`, the last code commit** (v1.2; v1 and v1.1 said K). K stays the lock switch. The precedents: 2.0.0 (lock switch B, tag on a later commit T; SPEC-COMP-M4.12-FINAL v1.3, 4) and 2.1.0 (tag on its code commit, docs commits after it). The Release Manager makes the tag locally in T-MC02-8b; the customer pushes it (D-0054).
- **SPEC-TECH-001 5.6 step 6** covers both features (EXTRAP 3.7).
- **`about`** of each file: CALC-020 appends one sentence to the 2.1.0 text: `Each fuel type also gives its assembly loadings, U-235 and Gd2O3 in kg per metre of active height (u235_kg_per_m, gd2o3_kg_per_m), on the basis in loading_basis with the uranium mass of cycle.assembly_mass_tHM.` (`about` is outside the data hash.)

**Gate 1 (after L, before proof 1; v1.1, F-0791).** Run both suites at L with `python -m pytest <suite> -q --continue-on-collection-errors`: at `2.2.0-dev.1` the toybwr suite has one collection error by design, and without the option pytest stops at it. Every failure and every error must carry the lock's rule-5 message (STAMP 7.1: no baseline for the running version). Expected stop counts (build note T-MC02-3; F-0791):
- **at L:** toybwr suite 25 failed and 1 collection error (497 passed, 8 skipped); GA-side suite 9 failed and 19 errors;
- **at X:** toybwr suite 26 failed (T-16 also stops) and 1 error (509 passed, 8 skipped);
- **control:** with the version set to 2.1.0 at L, both suites equal b1a28ca (499 passed, 9 skipped; 275 passed, 1 skipped);
- **from K:** both pass (555 passed, 10 skipped; 276 passed, 1 skipped).
Any failure or error without the rule-5 message stops the build.

**Readers of the data hash and the version, and what each needs at L:**

| Reader | Reads | Needs |
|---|---|---|
| `toybwr/version.py` | — | `MODEL_VERSION`, `RELEASED_DATA_SHA256` (L); `MODEL_VERSION` (X) |
| `toybwr/tests/test_version.py` | `VERSION_RE`, `IDENTIFIER_RE` (accept `-dev.1`), `RELEASED_1_0_0` (skips at MAJOR 2); through its import of `test_regression`, the running version's baseline | stops at L and X by design (its tests that import `test_regression` meet the rule-5 stop); passes from K (v1.1, F-0791) |
| `toybwr/tests/test_fuel_library.py` T-10 | `FUEL_TYPES_SHA256` (CALC-017's literal) | CALC-020's `fuel_types_sha256` (L) |
| ... T-2 | `KEYS` (exact record keys), A/B `gd2o3_wt_pct` null | the two keys in `KEYS`; A 5.0, B 3.75 (L) |
| ... T-6 | `_2.1.0` against `_2.0.0`; hash half skips unless 2.1.0 | nothing (array half stays; hash half skips) |
| ... T-15 `test_t15_2_0_0_file_still_loads` | strips the four descriptor keys | also strips `loading_basis` and the two loadings (L); otherwise E-L19 (c) |
| ... T-16 | `_2.1.0` CLI text | EXTRAP section 7 (X) |
| `toybwr/tests/test_regression.py`, `test_cli.py` | the running version's baseline (STAMP 7.1) | stop at L and X by design; pass from K |
| `toybwr/tests/test_final_baseline_metadata.py`, `test_step_baseline_metadata.py` | the 2.0.0 records | nothing (they skip) |
| `toybwr/tests/test_physics.py` | MAJOR of `MODEL_VERSION` | nothing |
| `tests/test_bwr_toy_data_copies.py` | six files against `RELEASED_DATA_SHA256` and each other | passes once both folders hold CALC-020's files (L) |
| `tests/test_bwr_toy_regression.py` | the running version's baseline; data hashes of both folders | stops at L and X by design; passes from K |
| `tests/test_bwr_toy_adapter.py` | the re-exported names (`is` checks); CLI equivalence against the running version's baseline CLI text | `is` checks: nothing. CLI-equivalence tests: stop at L and X by design (rule-5 stop); pass from K (v1.1, F-0791) |
| `tests/test_saved_results_stamp.py`, `tests/test_cpga_usage_shim.py` | `model().version` and its prefix, at run time | nothing |
| `tests/test_bwr_toy_fresh_types.py` | the 2.1.0 lock by version | nothing |
| `tests/make_bwr_regression_baseline.py`, `tests/make_bwr_adversarial_set.py` | write hashes into new records | nothing (generators) |
| `ssga/bwr_toy.py` | re-exports `MODEL_VERSION`, `RELEASED_DATA_SHA256`, `data_sha256` | nothing; no `ssga/*.py` change |

### 3.7 Nothing moves

The loadings are read by no physics: `ToyBWR.__init__` builds `self.tp` from the curve keys only, and the data hash and identifier are the only derived values that change. Proof 1 shows it. A/B `gd2o3_wt_pct` changes from null to a number, which no code path reads except E-L16 and E-L19/E-L20.

## 4. Interface summary (all additive)

| Name | Kind | Change |
|---|---|---|
| `fuel_types.<T>.u235_kg_per_m`, `.gd2o3_kg_per_m` | data keys | new (L) |
| `loading_basis.active_height_m`, `.n_fuel_rods` | data keys | new (L) |
| `fuel_types.A/B.gd2o3_wt_pct` | data values | null → 5.0, 3.75 (L; #32) |
| `ToyBWR.fuel_loadings(types=None)` | method | new (L) |
| E-L19, E-L20, E-E13, E-E14 | checks | new (L) |
| `MODEL_VERSION`, `RELEASED_DATA_SHA256` | version | L, X (3.6) |

## 5. What the build changes (commit L)

1. `toybwr/checks.py`: `LOADING_KEYS = ("u235_kg_per_m", "gd2o3_kg_per_m")`, `BASIS_KEYS = ("active_height_m", "n_fuel_rods")`, the molar-mass constants, `loadings_from_descriptors(e, w, n_gd, mass_thm, height_m, n_rods)` (unrounded, 3.2; one function, used by E-L20 and by CALC-020 so the two cannot drift), `_check_loadings` (E-L19, E-L20), called last in `check_data`; `as_fuel_type_names(types, ft, ctx)` (E-E13).
2. `toybwr/model.py`: `fuel_loadings` after `reference_keys`, with a docstring naming E-E13 and E-E14; the `__init__` docstring's Raises adds E-L19 and E-L20.
3. `toybwr/data/*.json` and `ssga/data/*.json`: CALC-020's output.
4. `toybwr/version.py`: 3.6. Tests: 3.6 table and section 8.

## 6. CALC-020 (`build/calcs/CALC-020-assembly-loadings.ipynb`; Engineer; template C13) (item 7)

- **Inputs:** the three data files at b1a28ca (`git show b1a28ca:toybwr/data/<name>`); one input cell with the basis (3.81 m, 92 rods; uranium mass from `cycle.assembly_mass_tHM`) and A/B wt% (3.3); `toybwr.checks.loadings_from_descriptors` from the working tree.
- **Writes:** for each file: A/B `gd2o3_wt_pct`; the two keys after `n_gd_rods` in every record; `loading_basis` after `fuel_types`; the `about` sentence; `json.dumps(d, indent=1)` with no final newline, as CALC-017. Prints each file's data hash and the canonical `fuel_types_sha256` for T-10. A second run gives byte-identical files (shown).
- **Shows:** the 42-row loadings table (for the manual's Appendix J); a hand check of A and of E45G4, step by step (as CALC-021-proto Part B, which gives the expected values); the tolerance margin table of 3.4; that every key other than the ones named is unchanged from b1a28ca (a recursive diff); that the three files hold the same 42 records; that each file loads (E-L19, E-L20 pass) and that one edited value of each kind (enrichment, wt%, rod count) fails E-L20; the default problem's arrays unchanged (one evaluation of the reference and seeded random keys per core against `_2.1.0`, bit for bit).

## 7. Riskiest assumption

That nobody reads `gd2o3_wt_pct` null as meaningful for A and B. The user guide of 2.1.0 told readers to handle the null (B-13.2); the value now appears. Checked by the Liaison's relay (section 10) and the T-2 rewrite.

## 8. Test hooks (item 8)

| Row | Behaviour | Check | Commit |
|---|---|---|---|
| LD-1 | keys and block present | every type of the three files has both keys, floats ≥ 0, 6 decimals; block as 3.2 | L |
| LD-2 | values | each value equals `round(loadings_from_descriptors(...), 6)`; A and E45G4 equal the 3.2 table literals | L |
| LD-3 | A/B wt% | A 5.0, B 3.75; labels, curves, costs unchanged from b1a28ca | L |
| LD-4 | E-L19 | one test per message of 3.4 (1 to 3, 4 (a) to (f)), on an edited copy of the 240 file; exact text | L |
| LD-5 | E-L20 | enrichment +0.001, wt% +0.001 on B, one Gd rod fewer, height +1 mm each fail with the exact message; a value moved by 4e-7 passes | L |
| LD-6 | 2.1.0 file | the 240 file of b1a28ca loads; identifier ends `.local`; `fuel_loadings()` raises E-E14 | L |
| LD-7 | 2.0.0 file | T-15 as amended (3.6 table) | L |
| LD-8 | `fuel_loadings` | None gives 42 sorted names on the default problem and on `fresh_types=["E45G4"]`; a list gives those names; duplicates one entry; `[]` gives `{}`; values are Python floats equal to the file; mutating the result changes the next call's result not at all | L |
| LD-9 | E-E13 | str, int, non-str element, unknown name: exact messages | L |
| LD-10 | default problem identity | each core, against `_2.1.0`: every array byte-identical (proof 1, and the lock from K) | L, K |
| LD-11 | selection identity | `["A", "B"]`, one library-only choice and `"all"` on all three cores, reference and seeded keys: byte-identical to b1a28ca (proof 1) | L |
| LD-12 | copies | `tests/test_bwr_toy_data_copies.py` passes (byte-identical, hashes) | L |
| LD-13 | `ssga` | `ssga.bwr_toy.ToyBWR(...).fuel_loadings` is the same method; nothing imported from an optimizer | L |

## 9. For the Writer (item 9)

GA-agnostic wording, Pete's voice, "the developers".

| Place | Must say |
|---|---|
| Manual Section 7 (data keys) | the two keys, `loading_basis` and its keys, `gd2o3_wt_pct` now stated for A and B (decision #32) |
| Manual Section 8 (interface) | `fuel_loadings(types=None)`: return shape, copies, E-E13, E-E14 |
| Manual Appendix J (library) | the basis (180 kgU from `cycle.assembly_mass_tHM`, 3.81 m, 92 rods, equal uranium per rod, Gd2O3 at wt% of the rod's oxide), the formulas of 3.2, the hand check of A, and the 42-row loadings table from CALC-020; the A/B wt% and their rule (E_bo = 2.4 GWd/t per wt%). **Sources (v1.1, `research/literature-addendum-03.md`):** 3.81 m from R62 Table 21 (and R64); 92 rods from R62 Table 21 (and R63, R64); U-235 and U-238 masses from **AME2003** (R68), never "AME2020", with the sentence that AME2020 (R67) differs by at most 1.8e-6 g/mol and changes no stored loading; O 15.999 g/mol, IUPAC (R69; R70's current term "abridged standard atomic weight" may be used). None needs "assumed, no published source found". **Basis as a simplification (v1.1, F-0855, pending with the customer; write it on "keep"):** the model treats all 92 rods as full length; the published 92-rod 10x10 designs (GE14, GNF2) have 78 full-length and 14 part-length rods; if their gadolinia rods are full length, such an assembly holds about 7% more Gd2O3 per metre than the basis gives (type A: about 0.263 against 0.2453 kg/m); no public source says whether they are; the U-235 loading does not depend on the rod count. If the manual quotes the E-L20 message, use the 0.24531 example (3.4) |
| Manual Appendix H | the 2.2.0 entry (with EXTRAP) |
| Manual Appendix I, `docs/glossary.md` | entries: "assembly loading", "loading basis" (section 11) |
| User guide | reading the loadings in Python; the 2.1.0-file behaviour (E-E14); the new messages (E-L19, E-L20); A/B `gd2o3_wt_pct` is now a number (the 2.1.0 advice on null stays for old files) |
| Programmer's manual | `_check_loadings`, `loadings_from_descriptors`, `as_fuel_type_names`, `fuel_loadings`, with listings pinned to X and cross-references to B-14.1 to B-14.6 |
| Release notes, CHANGELOG 2.2.0 | the loadings; no number moves from them; the data hash and identifier change |

## 10. For the consumer (item 10; the Liaison relays this section)

> **Assembly loadings in toybwr 2.2.0 (names as proposed; no rename)**
>
> - Every fuel type in the three shipped data files (A, B and the 40 library types) carries two keys in its `fuel_types` record: `u235_kg_per_m` (U-235, kg per metre of active height of one assembly) and `gd2o3_kg_per_m` (Gd2O3, kg per metre; 0.0 for a type without Gd rods). Floats, stored to 6 decimals.
> - The basis is the top-level block `loading_basis`: `{"active_height_m": 3.81, "n_fuel_rods": 92}`. The uranium mass per assembly is the existing `cycle.assembly_mass_tHM` (0.18 tHM = 180 kgU), not repeated in the block. All rods are full length and hold the same uranium; a gadolinia rod adds Gd2O3 at its stated wt% of the rod's oxide. The model checks every stored loading against this basis when it loads the file.
> - A and B now state their Gd2O3: A 5.0 wt% in 8 rods, B 3.75 wt% in 5 rods (`gd2o3_wt_pct` was null in 2.1.0). Their curves, costs and labels are unchanged.
> - Python: `ToyBWR.fuel_loadings(types=None)` returns `{name: {"u235_kg_per_m": float, "gd2o3_kg_per_m": float}}` for every fuel type in the data file (all 42, sorted by name), whatever fresh types the problem was built with; pass a list of names for a subset. It returns new dicts each call. An unknown name, or a single string instead of a list, raises `ToyBWRInputError` (a `ValueError`) naming the problem. The basis is not returned by the method; read it as `model.data["loading_basis"]` if needed.
> - A data file from 2.1.0 or earlier (no loadings) still loads exactly as before; `fuel_loadings` on it raises `ToyBWRInputError`: "the data file has no assembly loadings ...".
> - No result number changes because of the loadings; the data hash, and so the version identifier, changes. (The cycle-length change of the same release is in the separate note on the uncapped extrapolation.)
> - Example values: A 1.984252 / 0.245299; B 1.700787 / 0.11349; E45G4 2.125984 / 0.291294 (U-235 / Gd2O3, kg/m).

## 11. Proposed glossary entries

- **Assembly loading.** The mass of U-235 or Gd2O3 in one fuel assembly per metre of active fuel height, in kg/m, derived from the fuel type's enrichment, Gd2O3 content and Gd rod count on the data file's loading basis.
- **Loading basis.** The assembly dimensions the loadings are derived on: active height, number of fuel rods, and the uranium mass per assembly (`cycle.assembly_mass_tHM`).

## 12. Reuse ladder, per piece

| Piece | Rung |
|---|---|
| Uranium mass | reuse `cycle.assembly_mass_tHM` (no new key) |
| Checks | the existing `check_data` pattern, `_fail`, `_j`, `_is_number`, `_is_int`, the 3.8.1 forms |
| Formula | one function shared by the check and CALC-020 |
| Argument check | the E-L18 name-check pattern and full-list rule |
| Version, lock, proof | the FUELLIB 3.7 / FINAL 3 procedure as is |
| Data writing | CALC-017's writer (indent 1, no final newline) |

## 13. Findings raised

| Id | Type | Owner | Summary | State (v1.2) |
|---|---|---|---|---|
| F-0783 | research-request, minor | team | Sources for the basis values (3.81 m, 92 rods) and the molar masses, for the manual's Appendix J | closed (addendum-03; cited in 3.2 and 9) |
| F-0790 | spec-gap-technical, polish | team | The E-L20 example value 0.2453 does not fail the check | fixed-pending-confirmation (3.4; the Engineer confirms, T-MC02-3c) |
| F-0791 | spec-gap-technical, minor | team | The readers table missed two stops by design at L and X; gate 1 run notes | fixed-pending-confirmation (3.6; the Engineer confirms, T-MC02-3c) |
| F-0854 | citation, minor | team (D-0052) | The isotope masses are AME2003, not AME2020 | fixed-pending-confirmation, spec part (3.2, 9); code comment and notebook labels follow in T-MC02-3c; the Researcher confirms |
| F-0811 | spec-gap-technical, minor | team (D-0054) | 3.6 put the tag `2.2.0` on K, which is no longer the last code commit | v1.2: fixed-pending-confirmation (3.6: tag on M); QA confirms (T-MC02-5b) |
| F-0855 | design-concern, minor | customer | "92 rods treated as full length" against 78 full-length and 14 part-length rods | escalated, with the customer; 3.2 and 9 state the simplification on "keep" (text only) |
