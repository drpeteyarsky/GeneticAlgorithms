---
id: SPEC-COMP-MC01-FUELLIB
type: component
author_role: architect
milestone: MC-01 (MX2-MX4 merged; release 2.1.0)
version: 1.5
status: draft
owner: team
inputs: ["D-0047 (T-MC01-2i)", findings/F-0635, findings/F-0650, "D-0046 (T-MC01-2h)", "log/decisions.md row 26 and the Liaison's ruling within it", "build/calcs/CALC-019-depletion-window-prototype.ipynb", "build/calcs/CALC-018-fresh-cap-prototype.ipynb", "build/notes/T-MC01-3 (T-MC01-3f, T-MC01-3g)", "MC01-library-basis (v1.3)", findings/F-0561, findings/F-0564, findings/F-0580, findings/F-0586, findings/F-0595, findings/F-0596, "SPEC-COMP-MC01-FUELLIB-F0561-DRAFT (superseded)", "toybwr/ at a440f31 (model.py, cli.py, version.py, checks.py, tests; read only)", "D-0043 (T-MC01-2e)", findings/F-0490, findings/F-0486, "tests/TEST-RESULTS-2.1.0.md (MC-R4b, MC-5f)", "D-0042 (T-MC01-2d)", findings/F-0429, findings/F-0431, findings/F-0432, findings/F-0433, findings/F-0440, findings/F-0441, findings/F-0442, findings/F-0443, findings/F-0444, findings/F-0453, "build/notes/T-MC01-3", "reviews/QA-CIT-005", "SPEC-TECH-001 (v7.20)", "toybwr/ at 9c10cb3 (checks.py, cli.py; read only)", "D-0041 (T-MC01-2c)", "D-0040 (T-MC01-2)", "log/decisions.md (rows 24 and 25)", findings/F-0406, findings/F-0407, findings/F-0408, BRIEF-001 (v5), UC-001, "SPEC-BEH-001 (v5.6)", "SPEC-TECH-001 (v7.19)", "SPEC-COMP-M4.4-STAMP (v1.1)", "SPEC-COMP-M4.3-CHECKS (v1.1)", "SPEC-COMP-M4.1-LOCK (v1.1)", "SPEC-COMP-M4.10-SPLIT (v1)", "SPEC-COMP-M4.12-FINAL (v1.5)", "RES-LIT-001 (v3.2)", "RES-BEN-001 (v3)", "toybwr/ at 2.0.0 (model.py, checks.py, cli.py, version.py, data/*.json, tests/; read only)", "ssga/data/ and tests/ that read data hashes (read only)", "RES-LIT-003 (v1, from v1.1)", "findings/F-0409, F-0411, F-0419, F-0420 (from v1.1)"]
visible_to: [team-lead, architect, planner, engineer, test-engineer, qa-reviewer, writer, researcher, release-manager]
---

# Component note: the fuel-type library and the per-problem selection of fresh types (release 2.1.0)

## 0. Change note

Version 1.5 (dispatch D-0047, task T-MC01-2i, cycle MC-01, 2026-12-08). F-0635: I rewrote test row T-12b (section 7) to the bound the build tests (state 7's exposure, 684.78 EFPD, to the cap), and added to 3.4.1 item 3 that neither the cap nor the N = 7 value is a lower bound on the cycle length; nothing else changes.

Version 1.4 (dispatch D-0046, task T-MC01-2h, cycle MC-01, 2026-12-08). **The longer depletion window, rule (a), in force.** Authority: decision #26 (card 2, option 0, "Longer window when types are chosen", 21:07:48Z) and the Liaison's ruling within it (N = 11 when any chosen fresh type is a library type, otherwise the data file's `cycle.n_steps`; E-L15 unchanged; `"all"` stays at the new cap and the docs say so). Evidence: CALC-019 (build note T-MC01-3, section T-MC01-3g). This version replaces the fresh-cap draft `fuel-library-F0561-draft.md` (now `superseded`); only its F-0564 rows are carried over, unchanged. The behaviour spec is not edited; section 9.2 gives the proposed B-item wording for the Liaison, and 9.1 the doc places. SPEC-TECH-001 v7.23 follows this note in 3.2, 3.4, 4.2, 8.6 and 16.

| Finding / decision | Section | Change |
|---|---|---|
| #26, F-0561, F-0580 | 3.4.1 (new) | Rule (a): the window, where it lives, who gets which N, what follows, the identifier, E-L15 |
| F-0595 | 3.4.2 (new) | Stated limitation: `"all"` stays at the cap 1271.74 EFPD; why N stops at 11 |
| F-0596 | 3.4.3 (new) | Stated limitation: the range of exposures the curves are used over |
| F-0564 | 3.3 (E-L18 table) | The draft's rows for `"ALL"`, `"All"`, `["ALL"]`, `["all"]`, carried over unchanged |
| — | 4, 5, 7 (T-12 changed; T-19 to T-26 new), 9, 10, 11 | Interface row for `n_steps`; build changes; test rows; doc places; glossary; findings |

**Engineer actions** (commit G; one line each):
1. `toybwr/model.py`: add the module constant `LIBRARY_N_STEPS = 11`, after `_CORE_FILES`, with the attribute docstring of 3.4.1 item 1.
2. `toybwr/model.py` `ToyBWR.__init__`: replace `self.dE, self.n_steps = cy["dE_step_GWd_t"], cy["n_steps"]` by the two lines of 3.4.1 item 1 (same place: after the problem inventory, before `_validate()`). Nothing else in the evaluation path changes.
3. `toybwr/model.py` docstrings: `__init__` (the `fresh_types` paragraph gains one sentence: "If any chosen type is a library type, the problem depletes `LIBRARY_N_STEPS` steps instead of the file's `cycle.n_steps` (decision #26)"; `Raises` unchanged), `evaluate_patterns` (result shapes say `(P, n_steps + 1)` and `(P, n_steps + 1, n_pos)`, with "`n_steps` is the problem's window, 3.4.1"), `_cycle_length` (one line: "the cap is (n_steps + 2) · dE, so it follows the problem's window").
4. `toybwr/checks.py` `check_fresh_types`: the F-0564 rows of 3.3 (three new messages; the test is made only when the name is not a defined fuel type).
5. `toybwr/tests/test_fuel_library.py`: change T-12 as section 7 says; add T-19, T-20, T-22, T-23, T-25, T-26. Hand T-21 and T-24 (slow rows) to the Test Engineer.
6. No change to: the three data files and their `ssga/data/` copies, `RELEASED_DATA_SHA256`, `MODEL_VERSION` (2.1.0), the `_2.1.0` baseline pair and its metadata, `toybwr/version.py`, `toybwr/cli.py` (it prints no window and no cap; its errors come from the model), any `ssga/*.py` file, E-L15's expression and message.
7. Regenerate the programmer's manual listings (`make_listings.py`) for `model.py` and `checks.py` after the change, and run `make_listings.py --check`.
8. Any result computed on a choice at `a440f31` or earlier carries the same identifier as a result of commit G but a shorter window (3.4.1 item 4). Discard such results; do not commit any.

Version 1.3 (dispatch D-0043, task T-MC01-2e, cycle MC-01, 2026-12-08). Two wording changes. No interface, key, data value, identifier rule or check result changes. The behaviour spec is unchanged. SPEC-TECH-001 v7.22 follows this note in 4.4 and 9.7.

| Finding | Section | Change |
|---|---|---|
| F-0490 | 3.5 "Unchanged" | The promise "every output byte is as in 2.0.0" covers standard output, the `model:` line and every `error:` line. Argparse's own usage text and program name are outside it, as SPEC-TECH-001 4.4 already accepts argparse's form for option clashes. Reason: argparse builds its usage line from the options, so adding `--fresh-types` must change it. No product change. |
| F-0486 | 3.3 "Other attributes under a selection" | Under a selection, `reference_keys()` raises `ToyBWRInputError` (a `ValueError`) with the message `this model was built with fresh_types and has no reference_pattern; the reference loading belongs to the default problem`. On the default problem the existing message is unchanged. Reason: the old message named the data file, which is not the cause. T-9 is unchanged (it names the exception type, not the message). |

**Engineer actions** (T-MC01-3d): the F-0486 message in `ToyBWR.reference_keys`, with a test that pins it (already assigned). Otherwise none.

Version 1.2 (dispatch D-0042, task T-MC01-2d, cycle MC-01, 2026-12-08). I answer the Engineer's, Test Engineer's and QA Reviewer's findings on v1.1. I changed only what a finding needs. No interface, key, data value, identifier rule or check result changes. One load-time rule grows (E-L16 (g), F-0440) and one message changes (E-L12, F-0431). The behaviour spec is unchanged. SPEC-TECH-001 v7.21 follows this note in 4.2 to 4.4.

| Finding | Section | Change |
|---|---|---|
| F-0429 | 3.2 | The file format is `json.dumps(d, indent=1)` with **no** final newline, as the 2.0.0 files are. I dropped "with a final newline". The build already follows the 2.0.0 files. |
| F-0432 | 3.7 item 2 | The generator runs with `--commit <commit A>`, as `_2.0.0` was made, so `commit_source` is `"--commit"` in both files. `commit_source` is not a field that may differ. The committed `_2.1.0` was made this way. |
| F-0431 | 3.8 (E-L12) | The undefined-type message lists only the types the inventory may use (the non-library types), not all 42. New text: `inventory[17].type 'C' is not a defined fuel type (the inventory may use: A, B)`. Reason: 40 of the 42 names would be refused by the next sentence of E-L12, so listing them points the user at names that fail. |
| F-0433 | 3.8 (E-L16 (f), (g); 3.8.1) | I confirm the Engineer's two reverse-direction messages word for word. I state the value-printing rule (3.8.1): values print as the parsed file value, so a file's `1.30` prints `1.3`. The E-L17 example now reads `got k0 1.32, k_peak 1.3`. |
| F-0440 | 3.8 (E-L16 (g)) | I agree with the Team Lead's reading of B-13.8 item 2: "a type with Gd whose curve has none" means no rise, so a type with Gd must have `k_peak` > `k0`. E-L16 (g) gains a third case with its message. Every shipped type passes (A 1.04 < 1.21, B 1.07 < 1.17, and all 32 library types with Gd; I checked the three 2.1.0 files at `9c10cb3`). |
| F-0442 | 3.5 | A missing value of `--fresh-types` gives argparse's own error and exit code 2, as SPEC-TECH-001 4.4 accepts for option clashes. No B-3.9 change is needed: B-3.9 names three cases (with `--reference`, an empty name, an unknown name), and a missing value is none of them; it is a usage error of the command line, like `--reference` with `--keys`. |
| F-0444 | 3.8.1 | Every list of fuel-type names in a message is written in full, sorted, with no elision, whatever its length. For E-E05 the names are in index order, which is sorted order, so the list also maps each index to its name. |
| F-0453 | 3.9 check 5 | The bracket is now [R11; R55 consistent], with R12 and R13 dropped. The `k0`-against-w part of check 5 tests the assumed −0.002·w term (RES-LIT-003 LR-4.1), not a published trend. No check result changes. |
| F-0441 | — | Customer-owned. My recommendation is in F-0441 ("Architect's recommendation"): read B-9.12 with B-13.8's condition, and keep the build's trigger keys. No build change. |
| F-0443 | — | Nothing from me; the Team Lead answered it (3.7 item 4 is correct). |
| Root cause (F-0431, F-0433, F-0440, F-0444) | 3.8.2 | I swept every rule of 3.3, 3.5 and 3.8 and E-L12, E-L18, E-E05 and E-E12 for a direction or case without a message. The sweep is recorded in 3.8.2. Apart from the findings above, I found one case without a stated outcome (a repeated `--fresh-types`, 3.5) and stated it. |

**Engineer actions** (T-MC01-3c; one line each):
1. `toybwr/checks.py` `_check_descriptors`: after the E-L16 (g) "Gd rods but E_bo 0" check and before (h), add: if `n_gd_rods` > 0 and `E_bo` > 0 and `k_peak` <= `k0`, fail with `fuel_types.<T> has <n> Gd rods but k_peak <k_peak> is not above k0 <k0>; a type with Gd has a burnable-absorber rise (k_peak > k0)` (values by `_j`). Update the docstring's rule list.
2. `toybwr/checks.py` `_check_inventory` (E-L12): change the undefined-type message to `inventory[<i>].type <t!r> is not a defined fuel type (the inventory may use: <names>)`, where `<names>` is the sorted non-library types (`ft[t].get("library") is not True`), joined by ", ".
3. `toybwr/tests/test_errors.py` "E-L12 undefined type": expected text `bwr_toy_data.json: inventory[17].type 'C' is not a defined fuel type (the inventory may use: A, B)`.
4. `toybwr/tests/test_fuel_library.py` T-15: add exact-text cases for E-L16 (f) reverse, (g) reverse and the new (g) rise case (3.8 table), and one case that A or B with `k_peak` set equal to `k0` is refused by the rise case.
5. `build/calcs/CALC-017-fuel-library.ipynb`, check 5 cell: mirror the new 3.9 check 5 wording (citation [R11; R55 consistent]; the `k0`-against-w part tests the assumed −0.002·w term). Re-run; check 4 now also exercises the rise case, and every result stays PASS.
6. No change to: the data files, `--commit` procedure (done), the (f) and (g) reverse messages (confirmed as built), the E-L18, E-E05 and E-E12 lists (already in full), `toybwr/cli.py` (the missing-value and repeated-option outcomes are argparse's, as built).

Version 1.1 (dispatch D-0041, task T-MC01-2c, cycle MC-01, 2026-12-08). I checked the CALC-017 rule set (the Team Lead's decision on F-0411: anchor on A alone, RES-LIT-003 section 9 central values, the optional `k0` term of −0.002 per wt% Gd2O3, and the RES-LIT-003 cost rule) against 3.9 and against E-L16 and E-L17. It meets every input, every check and the rounding rule as written. No interface, key, file, load-time rule or test hook changes. **Two text changes only, for the Engineer to apply:**
1. **3.9 input 3, last sentence.** Old: "Where RES-LIT-003 gives no rule for the cold swing or the cost, the cell states the assumption and its reasoning, and F-0419 records it." New: "RES-LIT-003 gives a rule for the cold swing and for the cost (LR-4.6, LR-4.7; F-0419 closed). The cold-swing cell and the gadolinia cost term `G` carry the grade "assumed, no published source found", as does the optional `k0` term in w."
2. **3.9 check 5, one clause added:** at fixed enrichment and g > 0, "`k_peak` falls as Gd rises", citing RES-LIT-003 LR-4.3 (a heavier loading peaks later and lower, R11). The rule set already meets it. It guards the F-0410 point if the coefficients change later.

Section 11 now notes that F-0419 is closed. Everything else is as in version 1.

Version 1 (dispatch D-0040, cycle MC-01, 2026-12-08). First version. It settles items 1 to 11 of T-MC01-2. The authority is decision #24 (the customer's "now" on FB-0001) for every behaviour change, and decision #25 for the reading of the Gd levels. SPEC-BEH-001 v5.7 and SPEC-TECH-001 v7.20 follow this note.

## 1. What this note is

The customer asked for a library of fresh fuel types and for a way to choose, per problem, which of them may be loaded. His words (decision #24): "I want to increase the library of fuel types that are options for loading into the cores. They should all use the two-mode approach, unless a single mode does the trick, for the k-inf vs. burnup. I want enrichments ranging from 4.2 percent to 4.9 percent in 0.1 percent increments with and without Gd with Gd loadings ranging from 2 to 8 percent in increments of 2." And: "These types should be available for selection, but for any problem, the user should be able to specify what types are available for consideration on a problem specific basis."

Decision #25 fixes the reading of the Gd levels: wt% Gd2O3 in each of 12 gadolinia rods per assembly. Types A (8 Gd rods) and B (5 Gd rods) stay as they are and are not members of the library.

So the library has 8 enrichments (4.2 to 4.9 wt% U-235) × 5 Gd levels (0, 2, 4, 6, 8 wt% Gd2O3) = **40 types**. With A and B, a data file defines 42 fuel types.

This note gives the data format, the selection option, the inventory rule, the command-line option, the version and identifier, the regression lock, the checks, the interface of the generator notebook CALC-017, and the test hooks. The numbers of the 40 curves come from the research addendum RES-LIT-003 through CALC-017. This note fixes the interface and the checks, not those numbers.

**Hard constraints I design to** (T-MC01-2):
1. With no option, `m.types == ["A", "B"]`, `n_cand` is unchanged (78, 182, 247), the inventory and its order are unchanged, and every result on all three cores is bit-identical to 2.0.0. Only the identifier changes.
2. `toybwr` imports nothing from `ssga`.
3. No `ssga/*.py` file changes.
4. The docs stay GA-agnostic.

## 2. Terms

- **Fuel type:** one entry of the data file's `fuel_types` section: a name and a record that holds its k-inf curve, its cold swing, its cost and its descriptors.
- **Fuel-type library (library):** the 40 fuel types of decision #24, marked `"library": true` in the data file. A and B are not library members (decision #25).
- **Descriptors:** the three numeric keys that say what a fuel type is made of: `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods` (3.2).
- **Gadolinia rod (Gd rod):** a fuel rod that holds gadolinium oxide (Gd2O3) as a burnable absorber.
- **wt% Gd2O3:** the weight percent of Gd2O3 in the fuel of each Gd rod (decision #25).
- **Single-mode curve:** a k-inf curve that only falls with exposure: `E_bo` = 0 and `k_peak` = `k0`. A fuel type without Gd has one (the customer's "unless a single mode does the trick").
- **Fresh-type selection (selection):** the list of fuel types that may be loaded fresh in one problem. It is given when the model is built.
- **Default problem:** the model built with no selection. Its inventory is the data file's own, and its fresh types are A and B.
- **Problem inventory:** the candidates a model offers to the decoder (`n_cand`, `cand_type`, `cand_E0`, `cand_batch`). Without a selection it is the data file's `inventory`. With one, it is built by the rule of 3.4.
- **Selection part of the identifier:** the `.types.<12 hex>` part that a model built with a selection adds to its identifier (3.6).

## 3. Decisions

### 3.1 Where the library lives (item 1)

**Decision.** In each core data file, in the existing `fuel_types` section, next to A and B. Each library type carries `"library": true`. The three files hold the same 42 records, as today they hold the same two. The canonical copies in `toybwr/data/` and the byte-identical copies in `ssga/data/` change in the same commit (SPEC-TECH-001 9.2).

**The default rule changes by one condition.** Today `ToyBWR.__init__` sets `self.types = sorted(d["fuel_types"])`. With no selection it becomes `sorted(t for t in d["fuel_types"] if not d["fuel_types"][t].get("library", False))`. For the shipped files that is `["A", "B"]`. For a user data file with no `library` key, it is every type, exactly as in 2.0.0.

| Option | For | Against | Verdict |
|---|---|---|---|
| **(A) In each core file's `fuel_types`, library types marked `library: true`** | The customer's reading: "an outside tool must be able to read fuel types generically from the data file". One section and one record format for all 42 types, so `data["fuel_types"][T]` works for every name in `types` (the CPGA reads `label` this way, 3.10). The data hash (5.3) already covers the section, so the identifier names the library with no new rule. Each file stands alone. A user data file without the key behaves exactly as in 2.0.0. | The three data hashes change, so `RELEASED_DATA_SHA256` is replaced and a new baseline `_2.1.0` is needed (3.7). The 40 records are written three times. CALC-017 writes them and checks that all six files hold them (3.9), so they cannot drift. | **Chosen.** |
| (B) One shared library file, `toybwr/data/fuel_library.json` (plus its copy in `ssga/data/`) | The core files stay byte-identical, so their hashes, `RELEASED_DATA_SHA256` and the `_2.0.0` baseline metadata keep working unchanged. One copy of the 40 records. | The identifier names only the core file's content (5.1, 5.3, B-5.4). A second file needs a second hash in the identifier and a new grammar, a second released-hash table, a second copy-guard row, and a rule for finding the file next to a user's own data file. An outside tool must read two files. A model built from a copied core file elsewhere loses the library. | Rejected: more new rules than (A), against "in the data file". |
| (C) A new top-level section `fuel_library` in each core file, `fuel_types` keeping only A and B | The default rule needs no code change. | Two sections to merge in every reader, and `data["fuel_types"][T]` breaks for a library type in `types` under a selection, so code that reads labels this way breaks on the first non-default problem. | Rejected. |
| (D) Default `types` = the types used by the inventory | No marker key. | A user data file that defines a type its inventory does not use would silently lose that type from `types`, and every later index would shift. That breaks B-9.11 without a message. | Rejected. |

**What (A) touches, and how each is handled.**
- **Data hash and identifier (5.1 to 5.6).** The three hashes change. `RELEASED_DATA_SHA256` is **replaced** by the three 2.1.0 hashes (its rule since 2.0.0-dev.1: it holds the files of the running version, 7.6). The 2.0.0 files, loaded by 2.1.0, are then not released, and their identifier ends `.local`. That is correct: 2.1.0 released different files.
- **`ssga/data/` copies (9.2).** Copied over in the same commit. `tests/test_bwr_toy_data_copies.py` needs no change: it compares bytes and reads `RELEASED_DATA_SHA256`.
- **Saved-results stamp (5.7).** No change. The identifier is longer in its `+data` part only by value; its form is unchanged for the default problem.
- **2.0.0 baseline metadata.** `_2.0.0.json` records the 2.0.0 hashes. It stays unchanged as the record of 2.0.0. The lock at 2.1.0 reads a new `_2.1.0` (3.7).
- **The outside reader.** Reads `fuel_types` and filters on `library` and the descriptors (3.2).
- **The `about` text.** It says today "every fuel type carries gadolinium". That is false once Gd-free types exist (SPEC-TECH-001 8.4 also says it). New text, the same in the three files apart from the core size: "Made-up toy BWR data, <N>-assembly core (quarter core, mirror symmetry). Not a real plant. Units in keys. Hot lattice k-inf curves are for about 45% void, rods out. Fuel types A and B carry gadolinium and are the default fresh types. The 40 types marked library are 4.2 to 4.9 wt% U-235 with 0, 2, 4, 6 or 8 wt% Gd2O3 in each of 12 gadolinia rods. Sources for every input: see the manual, 'Where the model inputs come from'." `about` is outside the hash (5.3), so this text does not change the identifier.

**Reuse ladder.** Rung 2: the existing `fuel_types` section, record format, loader, checks (E-L04, E-L08) and hash rule. No new file, no new loader.

### 3.2 Descriptor keys, the `library` key, the label rule and the names (item 2)

**Keys of every fuel-type record in the shipped files** (A, B and the 40). Bold keys are new in 2.1.0.

| Key | Type | Unit / meaning | A | B | Library type |
|---|---|---|---|---|---|
| `label` | str | description; rule below | unchanged: "4.2 wt% U-235, 8 Gd rods" | unchanged: "3.6 wt% U-235, 5 Gd rods" | rule below |
| **`library`** | bool | true for a library member (decision #25); optional in user files, absent means false | false | false | true |
| **`enrichment_wt_pct`** | number | U-235 enrichment, wt% | 4.2 | 3.6 | 4.2 to 4.9, step 0.1 |
| **`gd2o3_wt_pct`** | number or null | wt% Gd2O3 in the fuel of each Gd rod (decision #25); 0 for a type without Gd; **null means not stated** | null | null | 0, 2, 4, 6 or 8 |
| **`n_gd_rods`** | int | number of Gd rods per assembly | 8 | 5 | 0 (Gd-free) or 12 |
| `k0`, `E_bo`, `k_peak`, `b`, `cold_swing0`, `cold_swing_slope`, `cost_Musd` | number | as SPEC-TECH-001 3.5 | unchanged | unchanged | from CALC-017 (3.9) |

**How A and B fill `gd2o3_wt_pct`.** No source states their Gd2O3 content, and the customer did not give one. A number would be invented data, and 0 would say "no Gd", which is false. So it is JSON `null`, meaning "not stated". Every record has every key, so a reader never meets a missing key. A reader that compares the value must treat null as "unknown". The user guide shows the safe filter, for example `[t for t, r in ft.items() if r["gd2o3_wt_pct"] == 4]` (null never equals a number), and says that ordering comparisons (`<`, `>`) need a null test first. I considered and rejected a placeholder number such as −1 (a reader that forgets to test it gets a wrong answer with no error, which is worse than a `TypeError`), and leaving the key out for A and B (a reader must then handle a missing key, the case the Team Lead asked me to avoid).

The model does not use the descriptors in any calculation. They describe the type, drive the load-time consistency checks (3.8) and serve readers and the docs.

**Label rule** (library types only; A and B keep their 2.0.0 labels, which the CPGA reads):
- with Gd: `"<e> wt% U-235, 12 Gd rods at <g> wt% Gd2O3"`, for example `"4.5 wt% U-235, 12 Gd rods at 4 wt% Gd2O3"`;
- without Gd: `"<e> wt% U-235, no Gd"`, for example `"4.5 wt% U-235, no Gd"`.

`<e>` is the enrichment with one decimal; `<g>` the Gd2O3 level as a whole number.

**Names.** `E<ee>G<g>`: `E` and the enrichment in tenths of a percent (two digits), `G` and the Gd2O3 wt% (one digit). Examples: `E42G0` (4.2 wt%, no Gd), `E45G4` (4.5 wt%, 4 wt% Gd2O3), `E49G8`. They are short (5 characters), ASCII, fixed width, readable ("enrichment 4.5, Gd 4"), and they sort by enrichment and then by Gd level. They also sort after `A` and `B` (`"A" < "B" < "E..."` in ASCII), so in any sorted list of types A and B come first, at indices 0 and 1. That keeps the indices of A and B fixed in every problem that holds them (3.3). The full list, in sorted order: `E42G0, E42G2, E42G4, E42G6, E42G8, E43G0, …, E49G8`.

**Record key order in the file** (for readability only; the hash sorts keys): `label`, `library`, `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`, `k0`, `E_bo`, `k_peak`, `b`, `cold_swing0`, `cold_swing_slope`, `cost_Musd`. In `fuel_types`: A, B, then the 40 in sorted name order. The file keeps its present format: `json.dumps(d, indent=1)` with no final newline, as the 2.0.0 files are written (v1.2, F-0429).

### 3.3 The selection option (item 3)

**Python.** `ToyBWR(path=DATA_PATH, *, fresh_types=None)`. The new argument is keyword-only, so the frozen positional `path` (3.1) and every existing call stay as they are. One class serves both names (`toybwr.ToyBWR is ssga.bwr_toy.ToyBWR`, 9.4), so GA code reaches the option with no `ssga` change.

| `fresh_types` | Meaning |
|---|---|
| `None` (default) | The default problem: the data file's own inventory, `types` = the non-library types (`["A", "B"]` in the shipped files), no selection part in the identifier. Bit-identical to 2.0.0. |
| `"all"` | Every fuel type of the data file, library and non-library (42 in the shipped files). |
| a list or tuple of names | Exactly those fuel types, in any order. A and B may be named or left out. |

**Why "all" includes A and B.** They are fuel types available for loading too. A user who wants the library alone writes the 40 names, or in Python `[t for t, r in m.data["fuel_types"].items() if r.get("library")]`. I did not add a second keyword such as `"library"`: the spec does not need it, and it is one line in Python.

**A and B may be left out of the fresh types.** The customer asked that the user choose "what types are available for consideration". Burned fuel in the shipped inventories is A and B, so A and B stay in `types` whenever the problem's inventory holds burned A or B, but they are not fresh options unless selected.

**New public attribute `fresh_types`** (list of str, sorted): the types that may be loaded fresh in this problem. Default problem: the types of the file inventory's fresh entries, sorted (`["A", "B"]` in the shipped files). With a selection: the selection, expanded ("all") and sorted.

**`types` and the meaning of a type index.**
- Default problem: `sorted(non-library types)`, as 3.1 says.
- With a selection: `sorted(set(fresh_types) | {types of the file inventory's non-fresh entries})`.
- A type index is always an index into `types`. Because `A` and `B` sort first, they are 0 and 1 in every shipped-file problem. For example `fresh_types=["E45G4"]` gives `types == ["A", "B", "E45G4"]`, and `fresh_types="all"` gives the 42 names with A at 0 and B at 1.

**Per-type arrays.** `tp[k]` holds one entry per name in `types`, in that order, built by the existing line `np.array([ft[t][k] for t in self.types])`. With no selection they are the 2.0.0 arrays, bit for bit.

**Other attributes under a selection.** `n_cand`, `cand_type`, `cand_E0`, `cand_batch`, `cand_fresh` and `cand_cost` describe the problem inventory (3.4). `data` stays the loaded JSON, unchanged (so `data["inventory"]` is the file's inventory, and the data hash is the file's). `reference_pattern` is `None`, because the reference loading names candidates of the file's own inventory (3.4); *(v1.3, F-0486)* `reference_keys()` then raises `ToyBWRInputError` (a `ValueError`) with the message `this model was built with fresh_types and has no reference_pattern; the reference loading belongs to the default problem`. On the default problem the existing message is unchanged.

**Checks on the argument (E-L18).** They run after `check_data` (so the file is known to be valid) and before any table is built. The context is `ToyBWR(fresh_types) [<data file>]`, in the form of SPEC-TECH-001 4.1 and 4.3. All raise `ToyBWRInputError`.

| Case | Message |
|---|---|
| wrong kind (not None, a str, a list or a tuple) | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types must be None, 'all' or a list of fuel-type names; got 3` |
| *(v1.4, F-0564)* a str equal to `"all"` apart from letter case (`s.casefold() == "all"`, `s != "all"`), for example `"ALL"`, `"All"` | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types must be None, 'all' or a list of fuel-type names; got 'ALL' (did you mean 'all'?)` |
| any other str other than "all" | unchanged: `...: fresh_types must be None, 'all' or a list of fuel-type names; got 'E45G4' (put one name in a list: ['E45G4'])` |
| an element that is not a str | `...: fresh_types[2] must be a fuel-type name (str); got 7` |
| empty list | `...: fresh_types must name at least one fuel type; got []` |
| a name twice | `...: fresh_types names 'E45G4' twice` |
| an unknown name | `...: fresh_types[1] 'E45G9' is not a fuel type of this data file (defined: A, B, E42G0, ..., E49G8)`. The list names every defined type, in sorted order, without elision. |
| *(v1.4, F-0564)* a list or tuple of exactly one name that is not a defined fuel type and equals `"all"` apart from letter case (this is what `--fresh-types ALL` passes) | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?` |
| *(v1.4, F-0564)* the same, where the name is exactly `"all"` (Python only: `["all"]`) | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'all' is not a fuel type of this data file; give 'all' on its own, not in a list` |
| the file inventory has no fresh entry (so 3.4 has no count) | `...: fresh_types needs at least one fresh entry in the inventory to set the number of fresh candidates per type; this data file has none` |

*(v1.4, F-0564; carried over unchanged from the superseded draft 3.3)* Notes on the three new rows:
- The test is made only when the name is not a defined fuel type, so a user data file that defines a type called `All` can still choose it.
- A longer list holding such a name (`["E45G4", "ALL"]`) keeps the unknown-name message with the full list of defined types: "all" cannot be combined with names, so the hint would mislead.
- On the command line, `--fresh-types ALL` (or ` All `, spaces stripped) passes `["ALL"]`, so it prints `error: ToyBWRInputError: ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?`, exit 2. No CLI-only rule is added: the model's check knows the defined types and the CLI does not. The CLI check order of 3.5 is unchanged (empty name, then `--reference`, then E-L18).
- No list hint and no 42-name list in these three messages.

**Reuse ladder.** Rung 2: the existing `_fail` helper and message form of `toybwr/checks.py`, the existing table-building lines and the existing `_validate`. New code: one check function and one inventory builder (3.4), each a few lines.

### 3.4 What a selection does to the candidate inventory (item 4)

**Decision.** With no selection, the problem inventory is the data file's `inventory`, unchanged (78, 182, 247 candidates). With a selection, the problem inventory is:
1. **fresh candidates first:** for each type in `fresh_types` (sorted), **F** fresh candidates at exposure 0.0 GWd/t, batch `"fresh"`, where **F is the number of fresh entries in the file's inventory** (30, 70 and 95 on the 240, 560 and 764 cores);
2. **then every non-fresh entry of the file's inventory**, in file order, unchanged (type, exposure, batch).

Candidate ids are the positions in this list, 0 to n_cand − 1, as in the shipped files (fresh entries first, then burned). So `n_cand` = (number of non-fresh entries) + F × (number of fresh types): for example 48 + 30 = 78 for one type on the 240 core, 48 + 60 = 108 for two, and 48 + 42 × 30 = 1308 for "all".

**Why this rule.** The customer asked that the selected types be the ones "available for consideration" on the problem. Most optimizers reach the model through keys and the inventory (B-1.2), and the reference GA builds its loadings from `cand_type` (SPEC-TECH-001 3.7), so a selection that left the inventory as A and B would change nothing on that path. That is option (a) of the Team Lead's list, rejected. Giving each selected type F candidates means that any one type can fill every fresh position the default problem can fill. The reference loadings load 24, 56 and 76 fresh assemblies, more than the file's per-type counts (15, 35, 47 or 48), so a per-type count taken from the file would make a one-type problem unable to reach the reference batch size. The burned fuel is the core's history, not a choice, so it stays.

| Option | Verdict |
|---|---|
| (a) Leave the inventory as is; widen only the menu for evaluation by fuel type and exposure | Rejected: the selection would do nothing on the keys and candidate-id paths (B-1.2), which most optimizers use. |
| (b) Add a stated number of fresh candidates per selected type (chosen: F, the file's fresh count) | **Chosen**, with the burned entries kept and the file's fresh A and B replaced by the selection's. |
| (b') The same with the file's per-type count (15, 35, 47 or 48) | Rejected: a one-type problem could not load the reference batch size. The 764 file's counts are also unequal (48 A, 47 B), so no single per-type number reproduces it. |
| (b'') The same with a user-given count (a second option) | Not built: the spec does not need it, and it adds a frozen option. It can be added later as a MINOR change if a user asks. |
| (c) Replace the fresh A and B candidates by the selection's, keeping the total fresh count F | Rejected: with more than F types (for example "all") some types would get no candidate. |

**What follows from the rule** (stated in the user guide, B-13.6):
- With k selected types, a loading can hold up to min(n_pos, k × F) fresh assemblies, so a problem with two or more fresh types allows more fresh assemblies than the default problem (at most F). The fresh-fuel cost already prices this.
- `fresh_types=["A", "B"]` is **not** the default problem: it gives 30 + 30 fresh candidates (n_cand 108 on the 240 core), not the file's 15 + 15, and its identifier carries the selection part. Keys sized 78 are then rejected by the existing shape check (E-E01), which names the expected shape, so the difference cannot pass unnoticed.
- The selected problem depends only on the set of names: the order the user lists them in, and "all" against the full explicit list, give the same inventory and the same identifier.

**Evaluation by fuel type and exposure under a selection (E-E12).** When a model was built with a selection and the caller passes `fresh`, every position marked fresh must hold a type in `fresh_types`. Otherwise `ToyBWRInputError`: `ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: loading 0, position 5 is marked fresh with type A, which is not a fresh type of this problem (fresh types: E45G4, E46G4)`. Without a selection the rule does not run, so no 2.0.0 call is checked differently. Without `fresh`, nothing is checked (B-1.6 is unchanged).

**Not a customer finding.** The customer's reading (decision #24, the Liaison's readings) leaves the inventory open, but the answer follows from his words: a selected type must be loadable on every path, and the default problem must not change. The choice of F is a team default with a stated reason. I record it here, and ask the Liaison to tell the customer as information (section 9). If he wants a different count, (b'') is a MINOR change.

### 3.4.1 The depletion window on a problem with a choice (v1.4; decision #26, rule (a))

**Terms.** The *depletion window* is the number of depletion steps N of one evaluation: the model computes states 0 to N, each dE = 2.5 GWd/t of core-average exposure apart. A *library type* is defined in item 1. The *cap* is the largest cycle length `_cycle_length` can return when hot k-eff is still at or above k_target at the last state: it extrapolates at most two extra steps, so the cap is (N + 2) · dE · EFPD per GWd/t.

**1. Where N lives.** N is derived in `ToyBWR.__init__`. There is no data key. The three data files, their hashes, `RELEASED_DATA_SHA256`, the `_2.1.0` baseline pair and its metadata, and the `ssga/data/` copies do not change.
- **The constant.** One module constant in `toybwr/model.py`, after `_CORE_FILES`:
  ```python
  LIBRARY_N_STEPS = 11
  """Depletion steps of a problem whose chosen fresh types include a library type (decision #26, rule (a)).
  Basis: CALC-019. 11 resolves the cycle length on every one- and two-type choice measured and passes
  E-L15 with margin 0.12; E-L15 fires from 13 on every problem (burned B near 37 GWd/t)."""
  ```
  It is not added to `toybwr.__all__` and not re-exported by `ssga.bwr_toy`: it is not frozen interface. Tests read it as `toybwr.model.LIBRARY_N_STEPS`.
- **Library type (the definition the code tests).** A chosen fresh type `t` is a library type when `d["fuel_types"][t].get("library") is True`. This is the data's own marker (3.1, 3.2), the same one the default `types` rule (3.1) and E-L12 already read; E-L16 (b) makes the key a bool when present, so absent and `false` both mean "not a library type". I rejected "a type that is not a fresh type of the file's inventory": it gives the same answer on the shipped files, but on a user file it would switch the window on for any type the inventory does not happen to use, which CALC-019 did not measure, and it would tie the window to the inventory instead of to the marker the docs already explain.
- **The lines** (replacing `self.dE, self.n_steps = cy["dE_step_GWd_t"], cy["n_steps"]`, at the same place):
  ```python
  self.dE = cy["dE_step_GWd_t"]
  # decision #26 rule (a): a choice that holds a library type depletes LIBRARY_N_STEPS steps; otherwise the file's
  self.n_steps = LIBRARY_N_STEPS if sel is not None and any(ft[t].get("library") is True for t in sel) else cy["n_steps"]
  ```
- **Exposure.** `m.n_steps` is the effective window N (the existing frozen attribute, SPEC-TECH-001 3.2; its meaning "depletion steps S" is unchanged, its value now depends on the problem). The file's value is not given a new attribute: it stays readable as `m.data["cycle"]["n_steps"]`, because `data` is the loaded JSON, unchanged (3.3). I add no second attribute: nothing in the product or the GA code needs it (reuse ladder rung 1).
- **Order in `__init__`.** `check_data` (E-L03 to E-L12, E-L16, E-L17), then `check_fresh_types` (E-L18, which gives `sel`), then the tables and the problem inventory, then N (the lines above), then `_validate()` (E-L13 to E-L15). So E-L15 is checked at the effective N, on the problem inventory, with no change to its expression or message.

**2. Who gets which N** (shipped files; all three cores have `cycle.n_steps` = 7):

| Problem | Holds a library type? | N (`m.n_steps`) | Cap (EFPD) |
|---|---|---|---|
| default problem (no option) | — | 7 | 880.43 |
| `["A", "B"]`, `["A"]`, `["B"]` | no | 7 | 880.43 |
| any choice holding at least one library type, for example `["E45G4"]`, `["A", "E45G4"]`, `["E45G4", "E46G4"]` | yes | 11 | 1271.74 |
| `"all"` | yes (40 of 42) | 11 | 1271.74 |
| a user data file with no `library` key, any choice | no | its `cycle.n_steps` | (n_steps + 2) · dE · EFPD per GWd/t |

**Identity.** Every problem with N = 7 runs the same code with the same numbers as at `a440f31`, so every result of it is bit-identical to its own 2.1.0 result at `a440f31`, on all three cores: the default problem, `["A", "B"]`, `["A"]` and `["B"]`. The default problem is also bit-identical to the `_2.1.0` baseline (so to `_2.0.0`), and the lock passes unchanged (T-6). CALC-019 showed the default case (the rule patched in, against an untouched model, every output, three cores; the `_2.1.0` lock tests pass).

**3. What follows on a problem with N = 11.**
- **Cap.** (N + 2) · dE · EFPD per GWd/t = 13 · 2.5 · 39.1304… = **1271.74 EFPD** (880.43 at N = 7). EFPD per GWd/t = 1000 · 0.18 / 4.6 = 39.13 on all three files.
- **Grown outputs.** `keff`, `keff_rod`, `rod_x` have N + 1 = 12 states, shape (P, 12); `rpf_states` and `E_states` have shape (P, 12, n_pos). States 0 to 7 of each are bit-identical to an N = 7 run of the same loading on the same problem (CALC-019).
- **Unchanged definitions.** `n_lim`, `R`, `pbpr`, `sdm`, `E_target`, `cv` (and `rpf_max`, `k_stuck`, `cost`, `n_fresh`, `violations`, `p_haling`, `rpf_boc`) keep their definitions. On the shipped files their values do not depend on N (CALC-019: bit-identical at every N from 9 to 25; `n_lim` = 8 at every N ≥ 7, because it counts the states up to the first one at or past the target exposure).
- **`L_efpd` and `shortfall`.** Bit-identical to an N = 7 run when the cycle ended inside the N = 7 window (last state with k-eff ≥ k_target among states 0 to 6). Otherwise the longer window resolves the cycle length, up to the new cap. Neither the cap nor the N = 7 value is a lower bound on the cycle length: the N = 7 value extrapolates past state 7 with the last slope, and the resolved cycle can end earlier (F-0635); a cycle that ends past the last state is only known to be at least that state's exposure, N · dE · EFPD per GWd/t.
- **Cost.** An evaluation on a choice with a library type costs about 0.94 to 1.54 times an N = 7 evaluation (CALC-019; up to about 1.5 times).
- **E-L15** is checked at N = 11 (item 1, order). Lowest hot k-inf at `cand_E0 + 3 · N · dE` over every chosen type and every burned bundle on `"all"`: 0.12 at N = 11 on all three cores (CALC-019). Every shipped-file problem passes. On a user data file, E-L15 can now stop a choice with a library type that the same file's default problem passes; the message is the existing one (`k-inf curves go non-positive within the exposure range of a cycle`). B-9.11 still holds: the default problem of a file 2.0.0 accepted is built as before.
- **Tests and locks that pin a result of a problem with a library choice today** (so their expected values move; 2.1.0 is unreleased and no released lock breaks):
  - `toybwr/tests/test_fuel_library.py::test_t12_physics_unchanged_by_a_selection` (T-12): compares the reference loading on `"all"` with the default model, whole result dict, bit for bit. Under rule (a) the five state arrays grow and `L_efpd` may differ, so it fails as written. It changes as section 7 says.
  - No other test or lock pins a value. I checked every test that builds a choice at `a440f31`: T-11 (`test_t11_identifier_selection_part`) evaluates one loading on `["E45G4"]` but asserts only `model_version`; T-16 (`test_t16_cli_selection_table`) and `tests/test_bwr_toy_fresh_types.py::test_t16_ga_command_line_selection` count lines and columns of `--fresh-types E45G4 --random 2`, not values; `toybwr/tests/test_isolation.py` evaluates on `"all"` without asserting values; `tests/test_cpga_usage_shim.py` checks shapes against `m.n_steps + 1` and runs on the default problem. The `_2.1.0` lock, the adversarial set and the batch set are default-problem records.
  - Records outside the tests that quote a choice's numbers at N = 7: CALC-018 (all its 880.43 figures) and the "N = 7" columns of CALC-019. They stay as historical records; the docs must not quote them as the 2.1.0 behaviour (section 9).

**4. Identifier.** `.types.<12 hex>` already distinguishes every problem whose window differs from the default. N is a function of three things only: whether there is a choice, the chosen set (in `.types.<12 hex>`, the hash of the sorted expanded names), and the data file's `library` markers and `cycle.n_steps` (both inside the data hash `+data.<12 hex>`, 5.3). The rule itself, including the constant 11, is code of model version 2.1.0, named by `bwr-toy-2.1.0`. Every problem with N ≠ the file's `cycle.n_steps` has a choice, so it carries a `.types.` part; two models with the same identifier always have the same N. No identifier change is needed and the version stays 2.1.0. One consequence: results computed on a choice by a build at or before `a440f31` carry the same identifier as results of commit G with a different window. 2.1.0 is unreleased, so no released result is affected; any such development results must be discarded (Engineer action 8).

**5. Command line and messages.** The command line prints no window and no cap. `--fresh-types` with a library type now evaluates with N = 11, so its `L_EFPD` column can show values up to 1271.74; the table's form, the `model:` line and every error line are unchanged. No new message: rule (a) cannot fail on its own; a too-long window is reported by E-L15's existing message. The F-0564 rows of 3.3 (v1.4) are new messages of E-L18, not of the window.

### 3.4.2 Stated limitation: `"all"` stays at the cap (v1.4; F-0595)

Plain words for the docs (user guide 2.2 and 3.1, manual 8.x, release notes):
- With `fresh_types="all"`, the problem offers 42 × F fresh candidates (1260 of 1308 on the 240 core). A loading built from random keys by `decode` takes candidates in key order, so almost every position gets a fresh bundle: in CALC-018 (decoder without a cap, 300 random key vectors), the median was **58 of 60** positions fresh on the 240 core (range 53 to 60), 135 of 140 on the 560 core (126 to 139) and 184 of 191 on the 764 core (177 to 190).
- Such a core is still above k_target at the end of the 11-step window. So `L_efpd` is at the cap, 1271.74 EFPD, for every one of them (CALC-019: 100 % of 300 loadings on each core at N = 11), and the cycle length does not tell them apart. The other outputs still differ between loadings.
- **What you must do.** Whatever generates the loadings must control the number of fresh bundles (for example, place a chosen number of fresh bundles and burned bundles in the rest), or choose fewer types. The model does not cap the fresh count.
- **Why N stops at 11.** E-L15 requires hot k-inf to stay positive at `cand_E0 + 3 · N · dE` for every candidate. Burned B bundles near 37 GWd/t reach −0.02 at N = 13 (0.05 at N = 12, 0.12 at N = 11) on every problem, the default included, so N = 13 or more would stop every model build. Resolving `"all"` needs N = 15 to 17 (CALC-019), which E-L15 does not allow. The customer's ruling keeps E-L15 unchanged.

### 3.4.3 Stated limitation: the range of exposures the curves are used over (v1.4; F-0596)

Plain words for the docs (manual 4.7 and Appendix J, user guide 8, release notes):
- The library basis states the accuracy of the linear-reactivity description over 0 to 40 GWd/t (MC01-library-basis v1.3). The manual's curve figures go to 60 GWd/t, and CALC-017 checks k-inf positive from 0 to 120 GWd/t.
- Nodal exposures in an evaluation already go past 40 GWd/t: 52 to 65 GWd/t at N = 7, the default problems included (burned bundles start near 37 GWd/t), and 58 to 68 GWd/t at N = 11 (CALC-019, 300 random loadings per case).
- So the late part of each cycle, and more of it on a choice with a library type, rests on the curves beyond their stated accuracy range. k-inf stays positive there: the lowest nodal hot k-inf reached is 0.42.
- This is a property of the toy model's curves, not a check. No model change follows.

### 3.5 The command-line option (item 5)

`--fresh-types SPEC` on `python -m toybwr`, and so on `python -m ssga.bwr_toy`, which runs the same `toybwr.cli.main` (9.7; no `ssga` change). `SPEC` is `all` or a comma-separated list of names, for example `--fresh-types E45G4,E46G4`. Spaces around names are stripped. The CLI passes `"all"` or the list to `ToyBWR(..., fresh_types=...)`, so the checks and messages are those of E-L18, printed as `error: ToyBWRInputError: <message>` with exit code 2 (3.6, 4.4).

| Combination | Result |
|---|---|
| with `--random N`, `--keys FILE.csv` | evaluates on the selected problem; key rows must hold that problem's n_cand values (the existing message names the number) |
| with `--version` | prints the selected problem's identifier, with its selection part, and exits 0 |
| with `--reference` | `error: ToyBWRInputError: --reference evaluates the data file's own inventory; it cannot be combined with --fresh-types`, exit 2 |
| an empty item, for example `E45G4,,E46G4` or `""` | `error: ToyBWRInputError: --fresh-types has an empty name; give 'all' or names separated by commas`, exit 2 |
| *(v1.2, F-0442)* no value: `--fresh-types` last on the line, or followed by another option | argparse's own error: its usage line, then `<prog>: error: argument --fresh-types: expected one argument`, exit 2. This is the form SPEC-TECH-001 4.4 accepts for option clashes (`--reference` with `--keys`); it is a usage error of the command line, not one of the three cases B-3.9 names. |
| *(v1.2, sweep)* the option given twice | argparse's rule: the last value is used, as for every other option of this command line. No message. |

*(v1.2)* **Order of the command-line checks:** an empty name first, then `--reference`, then the E-L18 checks of the model (3.3). So `--reference --fresh-types ""` reports the empty name.

**Unchanged:** the standard-output table (header and line format) and the standard-error line `model: <identifier>`. Without the option, every output byte is as in 2.0.0 apart from the identifier's version and data hash. *(v1.3, F-0490)* This promise covers standard output, the `model:` line and every `error:` line, byte for byte. It does not cover argparse's own usage text or its program name. Argparse builds the usage line from the options, so the usage line now lists `[--fresh-types SPEC]` (for `python -m toybwr` it grows from two lines to three). The program name comes from `sys.argv[0]`, so it differs between `python -m toybwr` and `python -m ssga.bwr_toy`, as at 2.0.0 (SPEC-TECH-001 9.7). This is the same allowance SPEC-TECH-001 4.4 makes for argparse's form on option clashes. With the option, the identifier on the error line carries the selection part (3.6). No option lists the library: the manual chapter and the user guide list the 40 names, and the unknown-name message lists every defined name.

### 3.6 Version and identifier (item 6)

- **`MODEL_VERSION` = `2.1.0`.** It is a MINOR change under SPEC-TECH-001 5.5: additive interface (an option, an attribute, data keys, a CLI option) with every output of the default problem bit-identical to 2.0.0. It is released, like 2.0.0; there are no internal steps.
- **`RELEASED_DATA_SHA256`** is replaced by the canonical hashes (5.3) of the three 2.1.0 files, as built by CALC-017 (3.9). The 2.0.0 hashes are kept in `_2.0.0.json` (unchanged) and in the tests that pin them (section 7).
- **The selection part of the identifier.** A model built with a selection adds `.types.<12 hex>` right after `+data.<12 hex>`, where the hex is the first 12 characters of `sha256(",".join(fresh_types).encode("utf-8")).hexdigest()`, with `fresh_types` sorted and expanded. Grammar (extends SPEC-TECH-001 5.1): `bwr-toy-<MODEL_VERSION>+data.<12 hex>[.types.<12 hex>][.local][.modified]`. Everything after `bwr-toy-` stays one valid semantic version (build-metadata identifiers `types` and the hex). The default problem has no selection part, so its identifier has the 2.0.0 form. `ToyBWR.version`, each result's `model_version`, `--version` and the `model:` line all carry the part.
- **Why in the identifier.** Every saved GA result already records the identifier (5.7), and `analyze.py` already refuses to mix identifiers (5.7). Putting the selection there makes results from different menus impossible to mix unnoticed, with no change to any GA script (constraint 3). A separate result key was considered: it would need a change in each saving script to be recorded, and `analyze.py` would not see it.
- **Model-version sequence (5.6), new step 5.** `2.1.0` (released, MINOR; decisions #24 and #25): the library in the three data files and their copies, the `about` text, `fresh_types` (argument and attribute), E-L16 to E-L18 and E-E12, `--fresh-types`, the selection part of the identifier, `RELEASED_DATA_SHA256`, `MODEL_VERSION`. Baseline `_2.1.0`, byte-identical in every array to `_2.0.0`. No before/after report (no number moves); CALC-017 is the library's notebook. Compared with 2.0.0: bit-identical. Gate: CALC-017's checks pass (3.9); the lock passes against `_2.1.0`; the 3.7 check passes.

### 3.7 The regression lock for 2.1.0 (item 7)

The readers choose the baseline by `MODEL_VERSION` (SPEC-COMP-M4.4-STAMP 7.1), and the data-hash check compares with the chosen baseline's metadata. So 2.1.0 needs its own pair, `_2.1.0`, and otherwise no reader change.

1. **Commit A** (the Engineer): the data files (both folders), `toybwr/model.py`, `toybwr/checks.py`, `toybwr/cli.py`, `toybwr/version.py` (`MODEL_VERSION` `2.1.0`, new `RELEASED_DATA_SHA256`). The lock then stops with the rule-5 message ("no regression baseline for model version 2.1.0"), by design, as at 2.0.0 (SPEC-COMP-M4.12-FINAL 4).
2. **The check, before commit B.** Generate `_2.1.0` with `tests/make_bwr_regression_baseline.py`, unchanged, from a clean checkout of A, then compare it with `_2.0.0` by the FINAL 3 rule:
   - every array byte-identical (same names, shapes, dtypes and `tobytes()`);
   - metadata fields that may differ, and only these: `identifier` (`bwr-toy-2.1.0+data.<h21>`), `model_version` (`2.1.0`), `data_files` (the three new hashes, equal to the new `RELEASED_DATA_SHA256`), `commit` (commit A), `date_utc`, `decision` (`#24, with #25 ...`), and the environment fields (printed if they differ, not judged). The seeds, the case list and the CLI text must be equal.
   *(v1.2, F-0432)* The generator runs with `--commit <commit A>`, as `_2.0.0` was made, so its `commit_source` field is `"--commit"` in both files. `commit_source` is not among the fields that may differ.
   If anything else differs, the Engineer stops and reports to the Team Lead.
3. **Commit B:** the `_2.1.0` pair only. The lock passes through both readers against `_2.1.0`. This is the lock switch.
4. **Kept:** `_v0`, `_2.0.0-dev.1`, `_2.0.0-dev.2` and `_2.0.0`, unchanged (7.6). Their pin tests keep passing: `test_final_baseline_metadata.py` reads the unchanged `_2.0.0` file, and its one running-version test skips unless the version is 2.0.0.
5. **A permanent identity test** (new, model side): `_2.1.0` and `_2.0.0` hold byte-identical arrays, and `_2.1.0`'s data hashes equal `RELEASED_DATA_SHA256` while the running version is 2.1.0. This keeps the default-problem identity to 2.0.0 asserted after the switch, not just checked once.

The lock covers only the default problem, which is all it must cover: a selection makes a new problem with its own identifier, not a new version of an old one. Section 7 adds the tests that hold a selected problem's physics to the default's.

### 3.8 Load-time checks on library values (item 8)

Two new load-time rules, E-L16 and E-L17. They apply to **every fuel type that has at least one descriptor key or a `library` key**. A 2.0.0 user data file has none, so no file 2.0.0 accepted is newly refused (B-9.11). They run inside `check_data`, after E-L08. Context: the file's base name and the key path, as E-L08.

| Rule | Check | Message example |
|---|---|---|
| E-L16 (a) | the three descriptor keys are all present | `bwr_toy_data.json: missing key 'fuel_types.E45G4.n_gd_rods'` |
| E-L16 (b) | `library`, if present, is a bool | `...: fuel_types.E45G4.library must be true or false; got 1` |
| E-L16 (c) | `enrichment_wt_pct` a number in (0, 20] | `...: fuel_types.E45G4.enrichment_wt_pct must be a number in (0, 20]; got 45` |
| E-L16 (d) | `n_gd_rods` an integer ≥ 0 | `...: fuel_types.E45G4.n_gd_rods must be an integer >= 0; got 12.5` |
| E-L16 (e) | `gd2o3_wt_pct` null or a number in [0, 20]; null only when `n_gd_rods` > 0 | `...: fuel_types.E45G0.gd2o3_wt_pct must be a number in [0, 20] (null only for a type with Gd rods); got null` |
| E-L16 (f) | no Gd in one descriptor means no Gd in the other: `n_gd_rods` = 0 exactly when `gd2o3_wt_pct` = 0. Two cases, checked in this order: | |
| (f1) | `n_gd_rods` = 0 and `gd2o3_wt_pct` ≠ 0 | `...: fuel_types.E45G4 has n_gd_rods 0 but gd2o3_wt_pct 4; a type without Gd rods has gd2o3_wt_pct 0` |
| (f2) *(v1.2, F-0433)* | `n_gd_rods` > 0 and `gd2o3_wt_pct` = 0 | `...: fuel_types.E45G4 has n_gd_rods 12 but gd2o3_wt_pct 0; a type with Gd rods has gd2o3_wt_pct > 0 (or null when not stated)` |
| E-L16 (g) | a type with Gd has a two-mode curve with a rise, and a type without Gd a single-mode one: `E_bo` > 0 exactly when `n_gd_rods` > 0, and *(v1.2, F-0440)* `k_peak` > `k0` when `n_gd_rods` > 0 (B-13.8 item 2, "a type with Gd whose curve has none"). Three cases, checked in this order: | |
| (g1) | `n_gd_rods` = 0 and `E_bo` > 0 | `...: fuel_types.E45G0 has no Gd rods but E_bo 6.0; a type without Gd has E_bo 0` |
| (g2) *(v1.2, F-0433)* | `n_gd_rods` > 0 and `E_bo` = 0 | `...: fuel_types.E45G4 has 12 Gd rods but E_bo 0; a type with Gd has E_bo > 0 (a two-mode curve)` |
| (g3) *(v1.2, F-0440)* | `n_gd_rods` > 0, `E_bo` > 0 and `k_peak` ≤ `k0` | `...: fuel_types.E45G4 has 12 Gd rods but k_peak 1.02 is not above k0 1.03; a type with Gd has a burnable-absorber rise (k_peak > k0)` |
| E-L16 (h) | `cost_Musd` > 0 (E-L08 allows 0 for user files; a described fuel type has a price) | `...: fuel_types.E45G4.cost_Musd must be > 0; got 0` |
| E-L17 | single-mode curve is continuous: when `E_bo` = 0, `k_peak` equals `k0` exactly | `...: fuel_types.E45G0 has E_bo 0, so k_peak must equal k0 (a single-mode curve); got k0 1.32, k_peak 1.3` |

E-L17 is exact equality because CALC-017 writes the same number to both keys. Without it, `kinf_two_mode` gives `k0` at E = 0 and `k_peak` just above, a jump (SPEC-TECH-001 8.4).

The existing rules still apply to every type: E-L08 (`k0` > 0, `k_peak` > 0, `E_bo` ≥ 0, `b` ≥ 0, finite values, `label` a string) and E-L15 (k-inf positive over a cycle, now over the problem inventory, so a selected type with a curve that goes non-positive within a cycle is refused when it is selected). E-L12 is extended by one sentence: an inventory entry's `type` must not be a library type. The library is a menu for fresh fuel; the file's own inventory is the default problem, and its types must be in the default `types` or `cand_type` could not be built. Message: `...: inventory[17].type 'E45G4' is a library type; the data file's inventory uses non-library types only`. The shipped files pass.

*(v1.2, F-0431)* **E-L12, undefined type.** The message lists the types the inventory may use, which are the non-library types, not every defined type: `bwr_toy_data.json: inventory[17].type 'C' is not a defined fuel type (the inventory may use: A, B)`. For a data file with no `library` key (every 2.0.0 file) the list is every defined type, as at 2.0.0; only the words before the list change. I rejected the 42-name list (the v1.1 build): 40 of its names would be refused by the library sentence above, so it points the user at names that fail.

*(v1.2, F-0440)* The new case (g3) also applies to A and B, which carry descriptors. Both pass (A: `k0` 1.04, `k_peak` 1.21; B: 1.07, 1.17). A type with Gd and `k_peak` = `k0` now fails (g3); before v1.2 it passed every rule. E-L17 now meets only types without Gd rods, because (g2) stops a type with Gd and `E_bo` = 0 first.

#### 3.8.1 How messages print values and lists (v1.2; F-0433, F-0444)

- **Values from the data file** print as the parsed value: `null`, `true` and `false` for the JSON literals, otherwise Python's `repr` of the parsed number or string (numpy scalars as plain numbers). So a file value written `1.30` prints `1.3`, `6.0` prints `6.0`, and `6` prints `6`. This is the 2.0.0 rule (`repr`), with the three JSON literals added. The spec's examples follow it.
- **Values from a Python argument** (E-L18, E-E05, E-E12) print by `repr`, as 2.0.0's evaluation-time messages do.
- **Lists of fuel-type names** (E-L12, E-L18 unknown name, E-E05, E-E12) are written in full, sorted, separated by ", ", with no elision, whatever their length (up to 42 names with the shipped files). Where this spec writes "A, B, E42G0, ..., E49G8", the "..." is shorthand in the spec only; the message holds every name. In E-E05 the names follow the index order, which is sorted order, so the list also maps each index to its name: under `fresh_types="all"` it reads `fuel-type index must be 0..41 (A, B, E42G0, E42G2, <every name>, E49G8); got -1 at loading 0, position 5`.

#### 3.8.2 Sweep of every rule for a direction or case without a message (v1.2, root cause of F-0431, F-0433, F-0440, F-0444)

The root cause was that two-way rules ("exactly when") were given one message, and name lists were written for two types. I checked each rule against the build at `9c10cb3`.

| Rule | Cases | Each case has a stated message? | v1.2 action |
|---|---|---|---|
| E-L16 (a) | each of three keys missing | yes, one form names the key | none |
| E-L16 (b) | `library` not a bool | yes | none |
| E-L16 (c) | not a number; ≤ 0; > 20 | yes, one form covers all three | none |
| E-L16 (d) | not an integer; < 0 | yes, one form | none |
| E-L16 (e) | null with no Gd rods; not a number; out of [0, 20] | yes, one form names both conditions | none |
| E-L16 (f) | two directions | v1.1 gave one | (f2) added, the build's text confirmed |
| E-L16 (g) | two directions, and a Gd type with no rise | v1.1 gave one; the no-rise case had no rule | (g2) confirmed; (g3) added |
| E-L16 (h) | `cost_Musd` = 0 (E-L08 already refuses < 0) | yes | none |
| E-L17 | `k_peak` above or below `k0` with `E_bo` = 0 | yes, one form prints both values | example value corrected (3.8.1) |
| E-L12 | undefined type; library type | yes | undefined-type list sized to the allowed types |
| E-L18 | the seven rows of 3.3 | yes; the unknown-name list is in full | list rule stated once (3.8.1) |
| E-E05 | below 0; at or above n_types | yes, one form gives the range and names | list rule stated (3.8.1) |
| E-E12 | a fresh position with a non-fresh type | yes; the fresh-type list is in full | list rule stated (3.8.1) |
| CLI (3.5) | empty name; with `--reference`; no value; given twice | the last two had no stated outcome | stated in 3.5 (argparse's error; last value used) |

The word `all` inside a list (for example `--fresh-types all,E45G4`) is reported by E-L18 as an unknown name `'all'`. That message is accurate, so I left it.

The trend checks (k0 rises with enrichment, falls with Gd, and so on) are not load-time rules. They hold the generated values to the research basis, so they live in CALC-017 (3.9), where a failure points at the rule that broke it.

### 3.9 The generator notebook `build/calcs/CALC-017-fuel-library.ipynb` (item 9)

The Engineer writes it after the research addendum RES-LIT-003, under template C13. It is the only source of the 40 records. Its interface:

**Inputs (each in its own cell, stated once):**
1. **The decision #25 reading:** `ENRICHMENTS_WT = [4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9]`, `GD2O3_WT = [0, 2, 4, 6, 8]` (0 = no Gd), `N_GD_RODS = 12` for every type with Gd, with the quote of decision #25. A later change of reading changes this cell only.
2. **The A and B anchors:** the A and B records read from the 2.0.0 data file at tag `2.0.0` (or `git show 2.0.0:toybwr/data/bwr_toy_data.json`), with an assertion that the three 2.0.0 files hold the same A and B.
3. **The scaling rules of RES-LIT-003,** one cell per parameter, each with its citation and its evidence grade: `k0(e, g)`, `k_peak(e, g)`, `E_bo(e, g)`, `b(e, g)`, `cold_swing0(e, g)`, `cold_swing_slope(e, g)`, and `cost_Musd(e, g)`. For g = 0 the rules give a single-mode curve: `E_bo` = 0 and `k_peak` = `k0`. RES-LIT-003 gives a rule for the cold swing and for the cost (LR-4.6, LR-4.7; F-0419 closed). The cold-swing cell and the gadolinia cost term `G` carry the grade "assumed, no published source found", as does the optional `k0` term in w.
4. **The rounding rule:** `k0`, `k_peak` to 4 decimals; `E_bo` to 0.1 GWd/t; `b` to 5 decimals; `cold_swing0` to 4 decimals; `cold_swing_slope` to 6 decimals; `cost_Musd` to 0.01 M$. Rounding happens before writing, so the file holds exactly what the notebook computed.

**Output keys, exactly, per library type** (in this order): `label` (3.2 rule), `library` (true), `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`, `k0`, `E_bo`, `k_peak`, `b`, `cold_swing0`, `cold_swing_slope`, `cost_Musd`. No other key. For A and B it adds only `library` (false), `enrichment_wt_pct`, `gd2o3_wt_pct` (null) and `n_gd_rods`, and copies every other value from the anchor unchanged.

**Output files:**
- `build/calcs/CALC-017-fuel-library.json`: `{"fuel_types": {<42 records>}, "fuel_types_sha256": <hex>}`, where the hash is the SHA-256 of `json.dumps(fuel_types, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)`. The repository test holds this hash as a literal (section 7, T-10).
- The three data files, written by the notebook: each 2.0.0 file with `fuel_types` replaced by the 42 records and the new `about` text (3.1), everything else unchanged; then copied to `ssga/data/`.
- For the manual (F-0408): eight figures, one per enrichment, hot k-inf against exposure from 0 to 60 GWd/t for the five Gd levels, with A drawn on the 4.2 figure and B on none (B is 3.6 wt%) for reference; and a parameter table of the 42 types in Markdown.

**Checks in the notebook (all must pass; the notebook prints each verdict):**
1. A and B: every 2.0.0 value unchanged, in all three files.
2. The three files' `fuel_types` sections, in both folders, equal the notebook's 42 records exactly (parsed equality), and their hash equals `fuel_types_sha256`.
3. Every other key of each file equals the 2.0.0 file (canonical JSON without `about` and `fuel_types`).
4. Every record passes E-L08, E-L16 and E-L17: the notebook builds `ToyBWR(path, fresh_types="all")` on each of the three files.
5. Trends from the research basis: at fixed Gd level, `k0` and `k_peak` rise with enrichment; at fixed enrichment and g > 0, `k0` falls, `E_bo` rises and `k_peak` falls as Gd rises (RES-LIT-003 LR-4.3: a heavier loading peaks later and lower, R11); at each enrichment the Gd-free `k0` is above every Gd type's `k0`. The peak trends follow the published behaviour that heavier gadolinia loadings peak later and lower [R11; R55 consistent, for the larger residual at heavier loadings in PWR designs], and the fall with exposure follows the linear reactivity model [R1 to R4]. *(v1.2, F-0453)* R11's "heavier" loading means more rods at a higher concentration; the library varies the concentration at a fixed 12 rods, where RES-LIT-003 LR-4.1 finds the hold-down depends very little on w. So the part of this check that has `k0` fall as Gd rises at fixed enrichment tests the assumed −0.002·w term of LR-4.1 (graded "assumed, no published source found"), not a published trend. No check result changes. A break is reported, not hidden: if RES-LIT-003 gives a rule that breaks one, the notebook names it and the Engineer raises a finding.
6. Hot and cold k-inf positive for every type from 0 to 120 GWd/t (so E-E06 and E-L15 hold for any exposure a cycle can reach; A and B stay positive to about 131 GWd/t, SPEC-TECH-001 4.7).
7. The default problem of each core built from the new files gives `types == ["A", "B"]` and the 2.0.0 `n_cand`, `cand_type`, `cand_E0` and `cand_batch`.

## 4. Interface summary (2.1.0, all additive)

| Item | Kind | Default problem | With a selection |
|---|---|---|---|
| `ToyBWR(path, *, fresh_types=None)` | constructor argument | `None` | `"all"` or a list of names |
| `fresh_types` | attribute, list of str | `["A", "B"]` | the selection, sorted |
| `types` | attribute (frozen) | `["A", "B"]` | sorted(selection ∪ burned types) |
| `tp`, `n_cand`, `cand_*` | attributes (frozen) | 2.0.0 values | the problem inventory (3.4) |
| `reference_pattern` | attribute (frozen) | the file's | `None` |
| `n_steps` *(v1.4)* | attribute (frozen name) | the file's `cycle.n_steps` (7) | 11 (`LIBRARY_N_STEPS`) if the choice holds a library type, else the file's (3.4.1) |
| `version`, `model_version` | identifier | `bwr-toy-2.1.0+data.<h>` | `bwr-toy-2.1.0+data.<h>.types.<s>` |
| `fuel_types.<T>.library`, `.enrichment_wt_pct`, `.gd2o3_wt_pct`, `.n_gd_rods` | data keys | present for all 42 types in shipped files; optional in user files | same |
| `--fresh-types SPEC` | CLI option | absent | `all` or names |

No result key, method, module name or default changes. `ssga/*.py` does not change: the adapter re-exports the same class and runs the same CLI function.

## 5. What the build changes

| File | Change |
|---|---|
| `toybwr/data/*.json` (3) and `ssga/data/*.json` (3) | the 40 library records, the four new keys on A and B, the `about` text; written by CALC-017 |
| `toybwr/model.py` *(v1.4, commit G)* | `LIBRARY_N_STEPS`; the `n_steps` lines of 3.4.1; three docstrings (section 0, v1.4 Engineer actions) |
| `toybwr/checks.py` *(v1.4, commit G)* | the F-0564 rows of E-L18 (3.3) |
| `toybwr/model.py` | `fresh_types` keyword; default `types` rule (3.1); selection `types` rule and the problem inventory (3.3, 3.4); `fresh_types` attribute; `reference_pattern` `None` under a selection; identifier selection part (calls into `version.py`); E-E12 in `evaluate_loading` |
| `toybwr/checks.py` | E-L16, E-L17 (in `check_data`), the E-L12 sentence, E-L18 (a new `check_fresh_types`), E-E12 (in `as_loading`, given the fresh types when a selection exists) |
| `toybwr/version.py` | `MODEL_VERSION = "2.1.0"`; `RELEASED_DATA_SHA256` replaced; `_identifier` takes an optional selection hash |
| `toybwr/cli.py` | `--fresh-types`; the two CLI-only checks of 3.5 |
| `toybwr/tests/`, `tests/` | section 7 |
| `toybwr/tests/data/` | `_2.1.0` pair (commit B) |
| docs | F-0408, after the build (section 9) |

Not changed: `ssga/*.py`, `benchmarks/*`, the generator scripts in `tests/`, the solve, every tolerance.

## 6. Riskiest assumption

That the default problem stays bit-identical with 42 records in the file. It rests on two facts: the default `types` filter gives `["A", "B"]`, so `tp` and `cand_type` are the 2.0.0 arrays; and nothing else in an evaluation reads `fuel_types`. The prototype test is the 3.7 check: generate `_2.1.0` and compare it byte for byte with `_2.0.0` on all three cores, before anything else is built on it. A second, smaller risk: that evaluating A and B on a selected problem gives the default problem's numbers bit for bit (T-12). The arithmetic per row is the same, and `tp` gives the same values at the same indices, so I expect identity; the test shows it.

## 7. Test hooks (item 11)

One check per new or changed behaviour item. "M" = model side (`toybwr/tests/`), "G" = GA side (`tests/`).

| Hook | Item | Check | Side |
|---|---|---|---|
| T-1 | B-13.1 | each shipped file (both folders) defines 42 types: A, B and the 40 names of 3.2, exactly; the 40 have `library` true, A and B false | M (`toybwr/data`), G (`ssga/data`, via the copy test) |
| T-2 | B-13.2 | every record has all keys of 3.2; descriptors of each library name match the name (`E45G4` → 4.5, 4, 12); label follows the 3.2 rule; A and B labels unchanged; A and B `gd2o3_wt_pct` is null | M |
| T-3 | B-13.2 | A and B physics values equal the 2.0.0 literals (SPEC-TECH-001 3.5 table) in all three files | M |
| T-4 | B-13.3 | single-mode rule: every Gd-free type has `E_bo` 0 and `k_peak` = `k0`; every Gd type has `E_bo` > 0 | M |
| T-5 | B-13.4, B-13.9 | default problem on each core: `types == ["A", "B"]`, `fresh_types == ["A", "B"]`, `n_cand` 78/182/247, `cand_type`, `cand_E0`, `cand_batch` equal the 2.0.0 file's inventory, `reference_pattern` unchanged; identifier has no `.types.` part | M |
| T-6 | B-13.9 | the lock passes against `_2.1.0` through both readers; `_2.1.0` arrays byte-identical to `_2.0.0`; `_2.1.0` hashes equal `RELEASED_DATA_SHA256` (3.7 item 5) | M, G |
| T-7 | B-13.5 | `fresh_types="all"` gives 42 fresh types; a list gives exactly those, sorted; order of the list and "all" vs the explicit full list give the same `types`, inventory and identifier | M |
| T-8 | B-13.5 | `types` under a selection is sorted(selection ∪ {A, B}) on each core; A is index 0 and B index 1; `len(tp[k]) == len(types)`; `tp` values match the file records | M |
| T-9 | B-13.6 | problem inventory: F fresh per selected type (30, 70, 95), exposure 0, batch "fresh", fresh first in sorted type order, then the file's non-fresh entries in file order; `n_cand` formula; `reference_pattern` None; `reference_keys()` raises `ValueError` | M |
| T-10 | B-13.1 | the canonical hash of each file's `fuel_types` equals the literal from CALC-017's `fuel_types_sha256` | M |
| T-11 | B-13.7 | identifier grammar: `IDENTIFIER_RE` of `test_version.py` extended with `(\.types\.[0-9a-f]{12})?`; a selected model's `version` and `model_version` carry the part, computed by the 3.6 rule; `.local` and `.modified` still follow it | M |
| T-12 | B-13.5 | physics unchanged by a selection: on each core, the reference loading's types and exposures (as names) evaluated by `evaluate_loading` on `fresh_types="all"` (type indices mapped by name) give results bit-identical to the default model, apart from `model_version` | M |
| T-13 | B-13.8, B-9.12 | E-L18: each row of the 3.3 table gives `ToyBWRInputError` with its message; it is a `ValueError` | M |
| T-14 | B-13.8 | E-E12: on a selection without A, `evaluate_loading` with `fresh` marking an A position raises with the message; the same call without `fresh` passes; on the default problem no such check runs | M |
| T-15 | B-13.8, B-9.12 | E-L16 (a) to (h), including both cases of (f) and the three cases of (g) (v1.2), E-L17, the E-L12 sentence and the E-L12 undefined-type message: a copied file with one broken value gives the message of 3.8; a 2.0.0 file (no descriptor keys) still loads, with identifier ending `.local` | M |
| T-16 | B-3.9 | CLI: `--fresh-types E45G4 --random 2` prints the table with 9 columns and `model: ...types...` on standard error, exit 0; `--fresh-types all --version` prints the selected identifier; `--reference --fresh-types all` and an empty item give the 3.5 error lines, exit 2; an unknown name gives the E-L18 line, exit 2; without the option, standard output equals the `_2.1.0` CLI text | M; G for `python -m ssga.bwr_toy` |
| T-17 | B-13.5 | a model built with a selection imports nothing from `ssga` (the existing isolation test, run once with `fresh_types="all"`) | M |
| T-18 | B-13.10 | docs (Writer's checks): the manual chapter lists 42 types with their parameters and figures; the user guide shows `fresh_types`, `--fresh-types`, the inventory rule and the null rule | docs review |

*(v1.4)* **Changed T-12** (B-13.5; decision #26). T-12 splits in two:
- **T-12a.** The reference loading by type name and exposure, evaluated on `fresh_types=["A", "B"]` (N = 7), gives the default model's whole result dict bit for bit, apart from `model_version` (the old T-12 assertion, on a choice without a library type).
- **T-12b.** The same loading on `fresh_types="all"` (N = 11): every output except `keff`, `keff_rod`, `rod_x`, `rpf_states`, `E_states`, `L_efpd`, `shortfall` is bit-identical to the default model; states 0 to 7 of the five state arrays are bit-identical; `L_efpd` and `shortfall` are bit-identical when the default result's last state with `keff` ≥ k_target is among states 0 to 6, and otherwise `L_efpd` on `"all"` lies between the exposure of state 7 (7 · dE · EFPD per GWd/t = 684.78 EFPD) and the cap 1271.74 EFPD.

*(v1.4)* **New rows** (decision #26, rule (a); F-0564, F-0595):

| Hook | Item | Check | Side |
|---|---|---|---|
| T-19 | B-13.6 (proposed) | **the rule, all three cores**: `toybwr.model.LIBRARY_N_STEPS == 11`; `m.n_steps` is 7 for the default problem, `["A", "B"]`, `["A"]`, `["B"]`, and 11 for `["E45G4"]`, `["A", "E45G4"]`, `["E45G4", "E46G4"]` and `"all"`; `m.data["cycle"]["n_steps"] == 7` in every case; a copied 240 file with `"library": false` on E45G4 and a choice of `["E45G4"]` gives `n_steps` 7 (if a load-time rule refuses that file, the Engineer drops this clause and says so in the build note) | M |
| T-20 | B-13.4, B-13.6 (proposed) | **N = 7 problems unchanged**: on each core, 20 random key vectors (`default_rng(20)`), `fresh_types=["A", "B"]`: result dict bit-identical to the same model with `n_steps` forced to the file's value (guards the rule's branch); the `_2.1.0` lock passes unchanged (T-6) | M |
| T-21 | B-13.4, B-13.6 (proposed) | **slow, Test Engineer, not in the suites**: commit G against `a440f31`, on each core: default problem (reference loading and 300 random key vectors, seed 20261208), `["A", "B"]`, `["A"]`, `["B"]` (300 random key vectors each): every output key bit-identical, one BLAS thread | TE |
| T-22 | B-13.6 (proposed) | **output lengths**: on each core, `fresh_types=["E45G4"]`, 3 random loadings: `keff`, `keff_rod`, `rod_x` shape (3, 12); `rpf_states`, `E_states` shape (3, 12, n_pos); `n_lim` 8; on `["A", "B"]` the same shapes have 8 states | M |
| T-23 | B-13.6 (proposed) | **cap value**: on the 240 core, `"all"`, 20 random key vectors (`default_rng(23)`): every `L_efpd` equals `13 * m.dE * m.efpd_per_gwdt` (1271.739…, `np.isclose`, rtol 1e-12) and `round(.., 2) == 1271.74`; on the default problem the same expression with 9 is 880.43 | M |
| T-24 | B-13.6 (proposed) | **slow, Test Engineer, not in the suites**: CALC-019's seven cases, rerun on commit G (no patching): the share at the cap, the share extrapolated and the `L_efpd` median (IQR) at N = 11 on each choice, and at N = 7 on each default problem, equal CALC-019's figures (same seed 20261208, 300 vectors) | TE |
| T-25 | B-13.6 (proposed), E-L15 | **E-L15 at N = 11**: `ToyBWR(core, fresh_types="all")` builds on all three cores, and the lowest `kinf_hot(cand_type, cand_E0 + 3 * n_steps * dE)` is > 0.1; with `toybwr.model.LIBRARY_N_STEPS` monkeypatched to 13, building `"all"` on the 240 core raises `ToyBWRInputError` with the E-L15 message (why N stops at 11) | M |
| T-26 | B-13.8 | **F-0564 messages** (3.3, v1.4): `"ALL"` and `"All"` as str; `["ALL"]`; `["all"]` give their messages exactly; `["E45G4", "ALL"]` keeps the unknown-name message with the full list; a copied data file defining a type named `All` accepts `["All"]`; CLI `--fresh-types ALL --random 1` prints the `["ALL"]` message as one `error:` line, exit 2, on both command lines | M; G for `python -m ssga.bwr_toy` |

T-16 (CLI) keeps passing unchanged: it checks lines and columns, not values.

**Callers the regression must cover** (every caller of a changed function or attribute):
- `ToyBWR.__init__`: `toybwr.ToyBWR()` and `ssga.bwr_toy.ToyBWR()` (same class); `ssga.bwr_toy.model()` and `BWR_PROBLEMS` (built at import from `ssga/data`); `toybwr.cli.main` and `ssga.bwr_toy.main`; `benchmarks/run_reference_ga.py` (`ToyBWR(path)`, `m.types`, `cand_*`); `ssga/reference_ga.py` (`len(m.types)`, `cand_type`, `cand_E0`, `cand_batch`, `n_cand`); the CPGA (`types`, `data["fuel_types"][T]["label"]`, `tp["cost_Musd"]`, `cand_*`); `tests/make_bwr_regression_baseline.py`; `tests/make_bwr_adversarial_set.py`.
- `checks.check_data`, `checks.as_loading`: every evaluation path (`evaluate_loading`, `evaluate_patterns` through `_evaluate_loading`), the CPGA and RG calls of `evaluate_loading(T, E0, fresh=FR)`.
- `version._identifier`, `RELEASED_DATA_SHA256`: `ToyBWR.version`, `model_version` in results, `--version`, `make_problems` (`Problem.model_version`), `run_benchmark.py`, `run_reference_ga.py`, `analyze.py` (5.7).
- Tests that pin 2.0.0 data hashes or versions and must still pass unchanged at 2.1.0: `toybwr/tests/test_version.py` (`RELEASED_1_0_0`, skips at major 2; only `IDENTIFIER_RE` changes, T-11), `test_step_baseline_metadata.py` (`_2.0.0-dev.1` file), `test_final_baseline_metadata.py` (`_2.0.0` file; its running-version test skips at 2.1.0), `tests/test_bwr_toy_data_copies.py` (reads `RELEASED_DATA_SHA256`), `toybwr/tests/test_regression.py` and `tests/test_bwr_toy_regression.py` (read `_2.1.0` from commit B), `tests/test_saved_results_stamp.py`, `tests/test_cpga_usage_shim.py`, `tests/test_bwr_toy_adapter.py`, and the three frozen test files of B-2.3.

## 8. Reuse ladder, per piece

| Piece | Rung | Note |
|---|---|---|
| Library storage | 2 (codebase) | the `fuel_types` section and its loader |
| Descriptors and checks | 2 | `checks._fail`, `_positive`, the E-L08 pattern |
| Selection argument and check | 6 (minimum new code) | no existing helper parses a menu; a few lines |
| Problem inventory | 6 | a list built from the file's entries; the existing table lines then run unchanged |
| Identifier part | 2 + 3 | `version._identifier`; `hashlib` |
| CLI option | 2 + 3 | the existing parser; `argparse` |
| Lock | 2 | the existing generator, readers and the FINAL 3 check |
| Generator | 4 | numpy, json and matplotlib (already used for the manual's figures) in a notebook |

Skipped as not needed: a `"library"` keyword for the selection, a per-type count option, a CLI option that lists the types, a separate result key for the selection, a separate library file.

## 9. For the Writer and the Liaison

**Writer (F-0408, after the build).** The basis text comes from RES-LIT-003 through a docs fragment; the figures and table from CALC-017.
- A new manual chapter: the fuel-type library. Every type's LRM curve (one figure per enrichment), the parameter table of all 42 types, the descriptors and the null rule, how the curves were derived (the scaling rules and their sources, with evidence grades), and the single-mode rule for Gd-free types. The `about` change and SPEC-TECH-001 8.4's sentence ("every fuel type carries gadolinium") are corrected there.
- The main body keeps its A and B examples; the manual's input table (B-7.1) gains a row for the library curves pointing to the chapter.
- The user guide: `fresh_types`, `--fresh-types`, the inventory rule of 3.4 and its consequences (more fresh assemblies possible with several types; `["A", "B"]` is not the default problem), E-L18 and E-E12 messages, the identifier's selection part, a generic reader example.
- The programmer's manual: regenerated line-numbered listings of the changed files, with cross-references from the new behaviour items to the code.
- Release notes and changelog for 2.1.0.
- GA-agnostic throughout; "the developers" voice.

**Liaison (information for the customer, no decision needed).** On a problem with a selection, each selected type gets as many fresh candidates as the data file has fresh entries (30 on the 240 core), so one type can fill every fresh position of the default problem. Several types together allow more fresh assemblies than the default problem. If the customer wants another count, it is a small later change.

**Proposed acceptance criterion (for the Liaison to present at MX5; the brief is not changed).** "AC-16 (proposed) Fuel-type library and selection. The data files define 40 library fuel types (4.2 to 4.9 wt% U-235 in steps of 0.1; 0, 2, 4, 6 and 8 wt% Gd2O3 in 12 Gd rods) with numeric descriptors, each with a k-inf curve of the two-mode form (single mode without Gd) derived by a documented, reproducible method. A user can choose the fresh types of a problem in Python and on the command line. With no choice the model gives results bit-identical to 2.0.0. The manual has a chapter on the library with every type's curve and its basis."

### 9.1 Doc places that change with v1.4 (decision #26, rule (a); F-0595, F-0596)

For the Writer (task 6e). Every figure comes from 3.4.1 to 3.4.3; do not quote CALC-018's 880.43 figures for a choice as 2.1.0 behaviour.
- **User guide, Table 7** (the attributes and result shapes): `n_steps` is the problem's window (7, or 11 on a choice holding a library type); the state arrays have `n_steps + 1` states; the file's value is `m.data["cycle"]["n_steps"]`.
- **User guide 2.2** (choosing fresh types): the rule-(a) table of 3.4.1 item 2; `["A", "B"]` keeps 7; the `"all"` limitation (3.4.2) and what the user must do.
- **User guide 3.1** (results): the cap is (n_steps + 2) · dE · EFPD per GWd/t, 880.43 or 1271.74 EFPD; what "at the cap" means.
- **User guide 4.2** (key vectors and decoding): under `"all"`, random keys load nearly every position fresh (58 of 60 median on the 240 core) and every loading sits at the cap; control the fresh count.
- **User guide 8** (limits / known limitations): both limitations, 3.4.2 and 3.4.3, and the F-0564 messages in the message list.
- **Manual 4.7** (inputs and their range of use): the 0 to 40 GWd/t accuracy statement and the exposures reached (3.4.3).
- **Manual 8.x evaluation text** (depletion and cycle length): the window is the file's `cycle.n_steps` (7) on the default problem and on choices without a library type, 11 on a choice with one; the cap formula; E-L15 checked at the effective window, margin 0.12 at N = 11.
- **Manual Appendix J** (the library): the range-of-use paragraph (3.4.3); that a choice with a library type depletes 11 steps.
- **Manual Appendix H.8**: the rule-(a) entry and its basis (CALC-019; decision #26).
- **Programmer's manual**: the constructor section (the `LIBRARY_N_STEPS` constant, the two lines, the order of 3.4.1 item 1), `evaluate_patterns` (result shapes with `n_steps + 1`), `_cycle_length` (the cap follows the window); regenerated listings.
- **Release notes 2.1.0**: what is new (a choice holding a library type depletes 11 steps, so cycle lengths of such choices resolve up to 1271.74 EFPD; the default problem and choices of A and B only are unchanged); known limitations (3.4.2, 3.4.3); evaluation cost up to about 1.5 times on a choice with a library type.

### 9.2 Proposed B-item wording (for the Liaison; decision #26)

I do not edit the behaviour spec. The Liaison records these under decision #26.

- **B-13.5, last sentence, replaced:** "Choosing types does not change any type's physics: a loading of A and B evaluated by fuel type and exposure gives the same numbers with a choice of A and B as on the default problem; with a choice that holds a library type it gives the same numbers for the first 7 depletion steps, and its cycle length is the same whenever the cycle ends within those 7 steps (B-13.6)."
- **B-13.6, new sentences at the end:** "*(decision #26)* When my choice holds at least one library type, the model follows the cycle for 11 depletion steps instead of the data file's 7, so a cycle longer than the default window is resolved: the longest cycle length it can report is 1271.74 EFPD instead of 880.43 EFPD, and the step-by-step results have 12 states instead of 8. A choice of A and B only, and the default problem, keep 7 steps and give exactly the 2.1.0 numbers. The window is set by the model from my choice and the data file; there is no data key for it. Evaluating such a problem takes up to about 1.5 times as long."
- **B-13.8:** no change. Rule (a) adds no error of its own (a too-long window would be reported by the existing load-time check that k-inf stays positive). The F-0564 hints are messages within item 1 ("the message shows how to write it"); if the Liaison wants them named: "a single name not in a list, or 'all' written with other letter case or inside a list (the message shows how to write it)".
- **B-13.9:** no change (version 2.1.0; the lock covers the default problem, unchanged).
- **Limitation, `"all"` (F-0595), one sentence for B-13.6 or the documentation item:** "With 'all', a loading made from random keys holds nearly every position fresh and every such loading reaches the end of the 11-step window, so its cycle length shows 1271.74 EFPD and does not tell loadings apart; whatever makes the loadings must control how many fresh bundles they hold."
- **Limitation, range of use (F-0596), one sentence for B-13.10 or B-13.3:** "The documentation says that the fuel curves are stated to be accurate up to 40 GWd/t, while bundles in a cycle reach 52 to 68 GWd/t (more on a choice with library types), so late-cycle results rest on the curves beyond that range; k-inf stays positive there."

## 10. Proposed glossary entries

- **Fuel-type library:** the 40 fuel types, 4.2 to 4.9 wt% U-235 with 0 to 8 wt% Gd2O3 in 12 gadolinia rods, defined in each data file and marked `library`.
- **Fresh-type selection:** the fuel types a user allows to be loaded fresh on one problem (`fresh_types`, `--fresh-types`).
- **Default problem:** the model built with no selection: the data file's own inventory, with fresh types A and B.
- **Descriptors:** `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`: what a fuel type is made of.
- **Gadolinia rod (Gd rod):** a fuel rod with Gd2O3 as burnable absorber.
- **wt% Gd2O3:** weight percent of gadolinium oxide in the fuel of each Gd rod.
- **Single-mode curve:** a k-inf curve with no burnable-absorber rise (`E_bo` = 0, `k_peak` = `k0`).
- **Problem inventory:** the candidates a built model offers to the decoder.
- **Depletion window** *(v1.4)*: the number of depletion steps of one evaluation (`n_steps`): 7, or 11 on a choice holding a library type.
- **Cycle-length cap** *(v1.4)*: the longest cycle length the model reports, (n_steps + 2) · dE · EFPD per GWd/t: 880.43 or 1271.74 EFPD.
- **Library type** *(v1.4)*: a fuel type whose record has `"library": true`.

## 11. Findings raised

- **F-0419** (research-request, team): the basis for the library's cold swing and fresh cost, if RES-LIT-003 gives none, and the fallback CALC-017 uses. Closed in v1.1 (D-0041): RES-LIT-003 LR-4.6 and LR-4.7 answer it; the fallback is not used.
- **F-0420** (design-concern, team): GA code under a selection. The reference GA and the CPGA assume A and B as fresh types (hard-coded design values for A and B in the CPGA; `len(m.types)` in the reference GA). They work unchanged on the default problem, which is all this release promises them, but not on a selected problem. Outside this work (no `ssga` change). Closed by the Team Lead (D-0043): the Liaison's notice is sent and the user guide carries the sentence ("Build your loadings from the problem"); I left it closed.
- **F-0470** (docs-gap, team, v1.2): the user guide's message list must carry the v1.2 messages (E-L16 (f2), (g2), (g3); the E-L12 undefined-type text; the value and list rules of 3.8.1).
- **F-0459** (docs-gap, team, v1.1): the cost rule gives every Gd level of one enrichment the same cost (G = 0); the docs should say so. Closed in v1.3 (D-0043): CALC-017's cost cell and the manual's Appendix J (J.4, J.6) say so.
- *(v1.4)* **F-0595** (design-concern, team, Engineer's): Resolution filled (3.4.2 and the Liaison's ruling); `fixed-pending-confirmation`; the Engineer confirms.
- *(v1.4)* **F-0596** (calc-notebook, team, Engineer's): Resolution filled (3.4.3); `fixed-pending-confirmation`; the Engineer confirms.
- *(v1.4)* **F-0586** (mine): confirmed and closed on CALC-019.
- *(v1.4)* **F-0625** (design-concern, team, minor): rule (a) sets N = 11 even when a user data file's `cycle.n_steps` is larger, so such a file's choice would deplete fewer steps than its default problem. Not reachable with the shipped files (7). I specify the rule as ruled and recommend no change now.
