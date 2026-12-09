---
id: QA-REVIEW-MC02-docs
type: review
author_role: qa-reviewer
milestone: MC-02 (release 2.2.0)
version: 1
status: draft
owner: team
inputs: ["D-0050 (T-MC02-5b) as amended by D-0051, D-0053, D-0054 and D-0055 (assignment texts only)", "repository at D2 3ab1fdf: docs/bwr-toy/, docs/glossary.md (parent D 433a6d5, parent S2 dbd59c3); code at M 576c314", "SPEC-BEH-001", "SPEC-TECH-001 (v7.27: 5.6, 17.3)", "SPEC-COMP-MC02-LOADINGS (v1.2, 3.6)", "SPEC-COMP-MC02-EXTRAP (v1.3)", "CALC-020 (v1.2)", "CALC-021 (v1.1)", build/calcs/normalize_nb.py, "RES-LIT-004 (literature-addendum-03)", reviews/QA-REVIEW-MC02.md, "F-0701, F-0781, F-0810 to F-0814, F-0841 to F-0845, F-0857, F-0867, F-0869, F-0870, F-0873", "build/notes/T-MC02-3.md (for F-0870 only)", "release/release-notes-2.2.0.md, release/CHANGELOG.md"]
visible_to: [team-lead, qa-reviewer, writer, engineer, architect, liaison]
---

# QA review QA-REVIEW-MC02-docs of the 2.2.0 documentation (commits D and D2)

Verdict: **pass with fixes** (one polish fix, F-0830)

This is the docs addendum to `reviews/QA-REVIEW-MC02.md` that D-0050 asks for. I wrote it as its own file, as the Team Lead's relay asked, after the MC-01 pattern (`QA-REVIEW-MC01-docs.md`).

## Summary (first person)

I reviewed the committed docs at D2 `3ab1fdf` from a clean worktree, against the code at M `576c314`, CALC-020, CALC-021, the specs and addendum 03. I ran every number I could at M. I changed no tracked file and made no git write other than temporary `/tmp` worktrees, which I removed afterwards.

The docs are right:
- Table J-4 equals CALC-020 for all 42 types, cell for cell.
- The accuracy passage (manual 4.7, Table 4-1) and every ranking number equal CALC-021 (c) cells, each with its core and set. None is given for `"all"`, and no prototype figure is left.
- The 560 and 764 reference numbers equal CALC-021 and `_2.2.0`.
- No stale cap claim is left in the committed `docs/`.
- Formulas, tolerance, keys and messages match the code.
- `check_citations.py` passes.
- The addendum-03 sources say what Appendix J cites them for.

I confirmed and closed all eight findings assigned to me: F-0701, F-0781, F-0810 to F-0814 and F-0870. Both notebooks reproduce byte for byte with `normalize_nb.py`.

The D-0055 changes are right too. Every new number equals the manual, CALC-021 or my run at M, and the λ row invents no source.

I raise one polish finding. **F-0830:** user guide 3.1 and 2.2 still say "coarsely" with no core scope, the same point F-0873 fixed in the 15.4 heading. I did not duplicate F-0882, F-0884 or F-0885.

## Spec compliance

**Commit ancestry and scope** (D-0054, D-0055):
- D2 `3ab1fdf` has parent D `433a6d5`, and D has parent S2 `dbd59c3` (`git log --format='%h %p'`).
- `git diff --name-only dbd59c3 3ab1fdf` lists only files under `docs/`.
- No `variants*.json` and no presentation slide file changed. The only presentation file is `presentation/README.md` (D): its note now gives the 2.2.0 numbers. That is F-0821's README note; the slides and `build_slides.py` are unchanged.
- In D2 the programmer's manual PDF changed in bytes but not in text: `pdftotext` gives the same text at D and D2. The manual PDF at D2 holds the D2 text, for example row 14a and the new "Loading" sentence.

**Both Writer lists** (the Resolutions of F-0701 and F-0781): I checked each item against the committed docs. Spot runs:
- the identifier `bwr-toy-2.2.0+data.ad4809074f80`;
- the 764 `--random 5 --seed 0` row 4, 890.5 at M against 880.4 at L, with the other rows unchanged;
- `--reference` on the 560 core, 1081.7;
- Table H-1, which equals CALC-021 cell 26 (7 of 311: 887.6 / 939.1 / 1081.7, +201.2; 65 of 311: 882.8 / 1013.3 / 1176.6, +296.1);
- the 240 reference loading, 32.64 EFPD past the last state (cell 22).

**Appendix J against CALC-020:**
- **Table J-4** is text-identical to CALC-020 cell 18 for all 42 rows. It also equals, value for value, the descriptors and loadings stored in `toybwr/data/bwr_toy_data.json` at M.
- **The type A worked example** equals cell 20: 237.9230, 1.956522, 2.219652, 0.116824, 0.245299, 1.984252.
- **The check margins** equal cell 22: worst 4.73e-7 kg/m, slack 2.11. So does Table J-5 (472, 31, 11,890, 446 and 9,449 times).
- **The 7% part-length remark** (about 0.263 against 0.2453 kg/m) equals addendum 03, Appendix A (0.2636 or 0.2629).

**The accuracy passage against CALC-021:**
- **Table 4-1** equals cell 35, default problem, all three cores: 267 rows; 145, 50, 35, 20 and 17 rows per band; medians +14, +92, +187, +300, +370; 95th percentiles 53, 147, 232, 336, 429; largest 64, 154, 241, 341, 434.
- **The "+406 at 6 steps and more" figure** for random keys with `["A", "B"]` equals the `["A", "B"]` table of cell 35.
- **Causes:** 100% and 97% unburned gadolinia; declines 0.0233 and 0.0289 against 0.0040 and 0.0025 last-step and 0.008; nodal exposures 55 to 66 GWd/t. These equal cell 37.
- **Ranking:** 0.970 and 0.962 against 0.968 and 0.952; 0.692 and 0.526 against 0.373 and 0.355; 0.969 on the 240 core. These equal cell 33, each with its core and set.
- No ranking number comes from a cell under 10 rows (240 default problem, 3 rows: words only). None is given for `"all"`.
- The same numbers in guide 5.1, release notes 2.2.0 and the changelog are equal. The workspace `release/` copies equal the committed ones apart from frontmatter.

**Prototype figures:** a grep of `docs/` and `release/` for "0.3 to 0.9", "+8", "+70", "+150", "+400", "about 70", "150 to 400" and "about 10 EFPD" finds nothing.

**"Coarsely":**
- It is scoped to the 560 and 764 cores in manual 4.7, 12.4 and H.9, guide 5.1, 12 and 15.4 (heading and body), the release notes and the changelog.
- Two guide sentences are not scoped: 3.1 (line 378) and 2.2 (line 200). See **F-0830**.

**The rule against the code:**
- Manual 4.7 gives a = max(slope, 10⁻⁴), d = excess / a, and the second segment over max(a, λ) with no upper limit. This is `_cycle_length` at M. The code's `max(·, 0)` on the excess is inactive whenever d ≥ 2ΔE, so the equation is exact.
- `L_extrap_efpd` in guide Table 7 (S × `dE_step_GWd_t` × 1000 × `assembly_mass_tHM` / `assembly_power_MWt`) equals `(L − S·dE)·efpd_per_gwdt`.
- Equations J-1 to J-5, the masses 235.0439299, 238.0507882 and 15.999, `LOADING_TOL` = 1e-6, `LOADING_KEYS` and `BASIS_KEYS` equal `checks.py` lines 488 to 526.

**Messages:**
- I made each data-file instance the manual (8.7) and the guide (7.3) quote and loaded it at M. All eleven E-L19/E-L20 lines are the exact code text, including the instances E42G2 with `n_fuel_rods` 10 and E45G4 at 4.6 wt%. Rule (c) is reachable: I hit it on a file whose types carry no descriptors.
- Every E-E13/E-E14 line of guide 7.4 is the exact text, including `got the str 'all' (write ['all'])` and the `["all"]` refusal that F-0867's row explains.

**The reference numbers.** The 560 and 764 numbers in the docs (1081.68 EFPD, 396.90 past; 1146.28, 461.49 past) and the 240 number (717.42, 32.64 past) equal CALC-021 cells 22 and 39 and my run at M. I compared them with CALC-021 and `_2.2.0`, not with the build note, which I read only for F-0870.

**Stale cap claims:** I grepped the committed `docs/` for 880.4, 1271.7, "cap", "tie" and "two extra steps". Every remaining hit is one of these:
- the 2.1.0 or 2.0.0 history (CHANGELOG 2.1.0 entry, manual H.3, H.8 and the H.9 history sentence, release notes 2.1.0 and 2.0.0);
- 2.2.0 text that names the old cap as such;
- the iteration cap;
- the `variants*.json` and slide text, which F-0820 and F-0821 cover.

Guide line 1076 ("differ from `_2.0.0` only in the cycle lengths that reached the old cap and in the two new keys") is true: I compared the two `.npz` files at M. They differ only in `c560_base/L_efpd` and `c764_base/L_efpd`, plus 18 added key arrays.

**Citation check** (D-0051: open each addendum-03 source as Appendix J cites it):

| Ref | Source | Cited value | Found |
|---|---|---|---|
| J13 (R62) | ORNL/SPR-2021/2093, Table 21; sec. 2.2.1.1 | 381 cm, 92 fuel rods, 2 water rods (GE14); 14 part-length rods, 213.36 cm | Yes |
| J14 (R63) | NEDO-33270 Rev. 2, sec. 2.0, 2.2.1, Table 2-1 | 92 fuel rods, two water rods, 10x10; 78 full length, 14 part length (GE14 and GNF2) | Yes |
| J15 (R64) | NEDO-33977 Rev. 1, sec. 2.0, Table 2-1 | 3810 mm typical BWR/4-6 and BWRX-300; 92 rods; 78 full length; GNF2 part-length rods 2591 and 1372 mm | Yes |
| J16 (R65) | NUREG/CR-7162, sec. 3.3.1, p. 25 | 14 partial-length rod locations in GE14 | Yes |
| J17 (R68) | AME2003 table `mass.mas03` (header: Audi, Wapstra, Thibault, Nucl. Phys. A729, 337) | 235 043929.918 and 238 050788.247 µu | Yes (235.0439299, 238.0507882) |
| J18 (R67) | AME2020 table `mass_1.mas20` (header: Wang et al., Chinese Physics C45, 030003) | 235 043928.117 and 238 050786.936 µu | Yes; differences 1.8e-6 and 1.3e-6, so "at most 1.8 × 10⁻⁶" holds |
| J19 (R69) | Meija et al. 2016, Pure Appl. Chem. 88(3) 265–291, Table 3 | oxygen 15.999, conventional atomic weight | Yes |
| J20 (R70) | Prohaska et al. 2022, Pure Appl. Chem. 94(5) 573–600, Table 1, sec. 6 | oxygen abridged 15.999 ± 0.001; abridged values replace the conventional ones | Yes |

Each source is the type the appendix claims: the national-laboratory reports, the vendor licensing reports (marked as such), the NRC contractor report, and the peer-reviewed tables and IUPAC reports. I read the PDFs through a fetch tool, because the proxy refused a direct download of the ORNL, NRC and CNSC hosts. I read the two mass tables as files. I have no citation finding.

**`check_citations.py`** at D2: "33 step rows, 0 table failures; 380 citations, 0 failures, 0 uncited Section 20 names". **`make_listings.py --check`:** "8 files, 0 differ; 0 modules at HEAD differ from 576c314".

**The D-0055 docs changes:**

| Finding | What D2 says | Checked against | Right? |
|---|---|---|---|
| F-0841 | Guide 2.2: the 7-step and 11-step lengths differ little only inside or just past the window; 240: 0.33 steps, 717.42 / 711.51; 560: 4.06 steps, 1081.68 / 839.32; 764: 4.72 steps, 1146.28 / 870.01 EFPD | My run at M: the reference loading by type (mapped by name) and exposure on `fresh_types=["A", "B", "E45G4"]` gives 711.5103, 839.3237 and 870.0051; the default problem gives 4.057 and 4.717 steps | Yes |
| F-0842 | Guide Table 7: the backward extrapolation, "can be negative", −310.6 EFPD for type A at 40 GWd/t; `L_extrapolated` `False` there too; `L_extrap_efpd` defined by the data keys | My run: −310.612, `False`, 0.0, shortfall 930.6; `_cycle_length` case "none" | Yes |
| F-0843 | Manual 5.1 rows 10b, 14a, 14b, 14c; the new "assumed; no source on record" sentence | Row 14a cites no source, and its wording is defined in "How to read the tables". The library `b` range 0.00853 to 0.009 is the data at M; 0.0233 and 0.0289 are cell 37; rows 14b and 14c cite J13 to J15, which I opened | Yes |
| F-0844 | Guide 10 step 2 (`542.951274577777 False`, `0.0`; `1081.684187385527 True`, `4.057053855564497`); Appendix E step 4, expected result and row; Appendix A row | My run at M, BLAS threads unpinned, prints exactly these. With one thread the last digits differ; that is F-0882, not raised again. +370 is the 4–6 step band of Table 4-1; "shortfall 0 for every loading extrapolated past the window" holds, because 684.78 > 620 | Yes |
| F-0845 | Guide 2.2 and 15.4: the keys `default_rng(0)`, 300 on the 240 core and 10 on the larger cores; 27 to 42 (18 to 28), 76 to 84 (52 to 61), 98 to 109 (68 to 81); 39 of 300 (13%); 10 of 10 | My run at M: the same counts. The 39 capped rows have L ≥ 883.98 EFPD | Yes |
| F-0867 | Guide 7.4 `"all"` row; guide 9 "MAJOR" sentence; release notes Known limitations bullet | `fuel_loadings("all")` and `(["all"])` messages at M | Yes |
| F-0869 | Glossary, manual Appendix I and guide Appendix G "Loading" sentence; guide 2.6 step 3 | The example prints `(78,) (60,) [0.11349  0.245299 0.11349  0.245299]` at M, and runs on a choice (`["E45G4"]`: 78 candidates) | Yes |
| F-0873 | Guide 15.4 heading scoped to the larger cores | Text | Yes (closed by the Architect); the same point remains in two body sentences, F-0830 |

The voice is right: the guide addresses the reader with imperatives, and the manual is plain and third person. Terms are defined. "Assembly loading" is kept apart from "Loading", and "Linear-reactivity slope" is defined in place with its value and data key.

**F-0811:**
- Every spec place names M `576c314` as the tag commit: EXTRAP v1.3 3.7, LOADINGS v1.2 3.6, and SPEC-TECH-001 v7.27 5.6 step 6, the sequence paragraph and 17.3. K remains the lock switch.
- The programmer's manual says "exact for version 2.2.0 (commit `576c314`)", which agrees.
- EXTRAP v1.3 and SPEC-TECH-001 v7.27 list D2.
- A note, not a finding: SPEC-TECH-001 17.3 still says "(after it, S2 and D touch only `docs/`)", without D2. That is true but incomplete, and it changes no rule.

## Quality and security

These are docs only. No secret, path or personal detail is in the committed text. Every code example I ran at M runs as written. The one exception is the last-digit spread under a pinned BLAS thread count, which F-0882 already covers.

## House standards (docstrings, voice, terms)

- **Voice:** the user documentation addresses the reader, and the steps are imperatives. The new sentences are short and plain.
- **Terms:** "Active fuel height", "Assembly loading", "Loading basis", "Part-length rod", "Extrapolated cycle length" and "Spearman rank correlation" are in `docs/glossary.md`.
- **Glossary copies:** the glossary is copied unchanged into guide Appendix G (all 139 rows) and manual Appendix I (135 rows; the four "(GA code)" rows are left out, as in 2.1.0).
- **Docstrings:** no code changed in D or D2, so I checked none.

## Notebook audit (reproduced: yes)

I tested the byte-identity claim (F-0812). I reran both notebooks from copies in a scratch folder with the how-to commands, then ran `normalize_nb.py`:
- **CALC-020** at a clean worktree of L (`TOYBWR_REPO=/tmp/wt-L`): **byte-identical** to the stored v1.2 notebook. The L worktree stayed clean, so the data files equal the notebook's output.
- **CALC-021** with its own worktrees (`/tmp/calc021-b1`, `/tmp/calc021-X`): **byte-identical** to the stored v1.1 notebook. This also proves that 3e changed Markdown only (F-0810, F-0813, F-0814).

The v1.1 and v1.2 changes are confirmed in the findings: F-0810, F-0812, F-0813 and F-0814 are closed.

## Test coverage

This is not in scope for a docs review. The printed test counts are the Test Engineer's row (T-MC02-4b).

## Load and lean (the load I assumed; lean findings)

**Load I assumed:** one reader following the docs on one machine, as for the 2.2.0 build (QA-REVIEW-MC02). The docs add one runnable example (guide 2.6, step 3), which is an O(n_cand) indexing step, and two print lines (guide 10). There are no lean findings, and docs are not product code.

## Findings raised

| Id | Type | Severity | Routed to | Summary |
|---|---|---|---|---|
| F-0830 | docs-gap | polish | writer | User guide 3.1 (line 378) and 2.2 (line 200) say "coarsely" with no core scope, and 3.1 states the `"all"` ordering as fact. This is against the D-0053 ruling and guide 5.1 (240 `["A", "B"]` ranks at 0.969). Two sentences, text only. |

**Confirmations** (each written in the finding, status closed): F-0701, F-0781, F-0810, F-0811, F-0812, F-0813, F-0814, F-0870. F-0811 closes the spec part; the tag on M is still the Release Manager's step (T-MC02-8b).

**Not duplicated:** F-0882 (guide 10 digits under a pinned BLAS thread count), F-0884 (the third "no source" wording in UC-006), F-0885 (lock message path), F-0820 and F-0821 (variants and slides).

## Addendum: commit D3 `758a31e` (F-0830)

I reviewed D3 against D2 `3ab1fdf`. The diff changes only the user guide, in two paragraphs: section 2.2, the `"all"` paragraph, and section 3.1. Both now limit "coarsely" to the 560- and 764-assembly cores. Section 3.1 gives 0.692, 0.526 and 0.969, which equal CALC-021 cell 33 and guide 5.1. Neither paragraph gives a ranking number for `"all"`. Both state its ordering as an expectation that was not measured, as 5.1 does. The voice is plain and in the guide's voice. The workspace guide (v14) equals the committed file, apart from its frontmatter. **F-0830 is confirmed and closed.** I raise no new finding, and D3 passes. I made no git write.
