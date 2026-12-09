---
id: BETA-MC02
type: test-results
author_role: beta-tester
milestone: MC-02
version: 1
status: draft
owner: team
inputs: [UC-001, UC-002, UC-003, UC-004, UC-005, UC-006, README.md, docs/bwr-toy/user-guide/bwr-toy-user-guide.md, docs/bwr-toy/manual/bwr-toy-manual.md, docs/bwr-toy/release-notes-2.2.0.md, docs/glossary.md]
visible_to: [team-lead, beta-tester, test-engineer, qa-reviewer, engineer, liaison]
---
# Beta report MC02 (task T-MC02-7, release 2.2.0)

I used the released 2.2.0 files in my sandbox (`repo/`, Python 3.13 venv), guided only by the README, the user guide, the manual, the release notes and the glossary. I ran every use case from its appendix in the user guide, then the 2.2.0 additions: the assembly loadings and their basis, and the cycle length past the depletion window. I kept my own scripts and scratch data files in `sandbox/work/` and changed no released file. I did one lock test on a copy of the repository in `work/repo2`.

| Use case | Result (succeeded / stuck at step n / failed) | Findings |
|---|---|---|
| UC-001 Score a batch of loadings | Succeeded. Every step of Appendix A gave the stated output (`78 60`; `(75,) (75, 8, 60)`; `True True`; the identifier; `True` for type/exposure against candidate ids; `[0.] [0]` without `fresh`; `(1,)`). All the common mistakes gave the documented messages. The section 2.1 to 2.3 and 2.6 examples ran as written, with exact output. | F-0840, F-0841, F-0842, F-0844, F-0845 |
| UC-002 Reference loading from the command line | Succeeded. The table and identifier match the guide exactly. The 560 and 764 references give 1081.7 and 1146.3 EFPD, as the release notes say. `--random 5 --seed 0` on 764 gives 890.5 EFPD for loading 4. The documented mistakes (wrong folder, `--reference --random`, `--reference --fresh-types`, missing `--data` file) gave the documented messages and exit codes. | none |
| UC-003 Switch to the 560- or 764-assembly core | Succeeded. `182 140`, `(3, 8, 140)`, and the release-note identifiers for all three cores. Keys sized for 240 gave the shape message. `fuel_loadings()` gives the same 42 values on all three files. | F-0841 |
| UC-004 Confirm the model is healthy | Succeeded. My copy has no GA code, so `python -m pytest tests` gave `ERROR: file or directory not found: tests`, as Appendix D predicts. `python -m pytest toybwr/tests` gave 555 passed and 10 skipped in 42 s, the counts the guide states. `-rs` listed exactly the 10 documented skip reasons. `--version` and `m.data_is_released` were as documented. In a copy, a changed released data file gave the documented lock message and a `.local` identifier. | none |
| UC-005 Inspect one design | Succeeded with the steps as written, on the default problem and on a library choice (8 and 12 states, `(9, 9)` map, diagnostics clean). The steps never tell me to check whether the cycle length was extrapolated. | F-0842, F-0844 |
| UC-006 Find where an input comes from | Succeeded for the pre-2.2.0 inputs and, through Appendix J.7/J.2, for the loading basis and the A/B Gd2O3 content. Stuck at step 2 for `cycle.linear_slope_dk_per_GWd_t` (λ): it has no row, no source and no "assumed" statement, and 2.2.0 makes it set every cycle length extrapolated more than two steps. | F-0843 |

**What I checked on the 2.2.0 changes, beyond the appendices**

- **Assembly loadings.** I recomputed all 42 types × 3 data files from manual equations J-1 to J-5 and the file's descriptors and basis. The largest difference from the stored value is 4.73 × 10⁻⁷ kg/m, as J.7 states. Table J-4 matches the files and `fuel_loadings()` exactly. The type A worked example reproduces. Duplicates, an empty list, a tuple, a choice of fresh types (all 42 still returned), and returned dictionaries that cannot change the model all behave as documented.
- **Loading checks at load time.** I edited copies of the 240-assembly file 20 ways: changed enrichment, a wrong Gd2O3 loading, a changed uranium mass, `loading_basis` as a list, a missing key, zero height, 92.5 rods, 10 and 7 rods, a string height, 150 (inches), no basis with loadings, a missing loading, null and negative loadings, null `gd2o3_wt_pct`, an extra basis key, an `about`-only edit and a correctly recomputed edit. Every one gave the documented message or result. A 2.1.0-style file (no basis, no loadings, A/B `null`) loads as `.local`, gives 717.42 EFPD, and `fuel_loadings()` stops with the documented `[old.json]` message.
- **Argument errors of `fuel_loadings`.** `3`, `"E45G4"`, `[3]`, `["E45G9"]`, a set, a dict, an ndarray, an iterator, `[None]` and wrong letter case all gave documented messages, except that `"all"` gets a hint that leads to a second error (F-0840).
- **Cycle length past the window.** I checked the manual's two-segment formula (section 4.7) against `keff` for the default problem, `["A", "B"]`, `["E45G4"]` and `"all"` on all cores. The difference was 0.0 EFPD on every loading. `L_extrapolated` and `L_extrap_efpd` agree with it, and with my own data file's `dE_step_GWd_t`, `n_steps` and assembly power. `shortfall` was 0 for every extrapolated loading. The 560/764 references and the `"all"` floor of 1271.74 EFPD match the docs. The new keys are in the regression lock tolerance table.

## Friction notes (first person)

- **"Loading" means three things.** In the guide, a "loading" is an arrangement of bundles (`evaluate_loading`). An "assembly loading" is kg/m (`fuel_loadings`). The glossary's "Gd2O3 loading (wt% Gd2O3)" is a rod's weight percent. The glossary warns about the last two, but `m.fuel_loadings()` next to `m.evaluate_loading()` still made me stop and reread. A glossary note under "Loading" pointing to "Assembly loading" would help.
- **Using the loadings needs a step the guide does not show.** The release notes sell the loadings as a way to "describe fresh fuel by what it holds". To get the Gd2O3 of each candidate or position, I had to write `fl[m.types[k]]` over `m.cand_type`. It worked, but one line of example in section 2.6 would save a GA developer the guesswork.
- **`L_extrap_efpd` is defined with constants.** Table 7 says "`L_efpd` minus S × 2.5 GWd/t × 39.13 EFPD per GWd/t" and "one step is 97.83 EFPD". The product uses the data file's own step and conversion (I checked with my own file), so the definition is exact only for the shipped files. Also, 39.13 is rounded: 7 × 2.5 × 39.13 = 684.775, against the model's 684.783. This is within the reproducibility limit but noticeable.
- **The command-line table still gives no hint of extrapolation.** It is documented as a known limitation, but `--fresh-types all --random 3` prints 1521.0, 1523.4 and 1571.0 EFPD with nothing to say these are far-extrapolated values that the docs call "not a predicted cycle length". Even a trailing `*` would help.
- **`fuel_loadings` refuses a numpy array of names** ("got ndarray"), as the docs say. It is natural to have one, for example `np.array(m.types)[t]`. With `np.str_` elements in a list, the returned keys are `np.str_`, not `str`. This is harmless, but surprising when printed.
- **Letter case.** `fuel_loadings(["e45g4"])` lists all 42 names, but unlike `fresh_types="ALL"` there is no "did you mean 'E45G4'?".
- **The lock message says "regenerate the baseline only with an approved MAJOR version change"**, but 2.2.0 is a minor release with a new baseline `_2.2.0` and new data hashes. A user who has read the release notes may be puzzled. The guide's instructions for that message are still right.
- **The README's Quick Start** lists `python -m pytest tests`, `ssga` and `benchmarks` commands, which do not exist in a model-only copy. The user guide (section 9, Appendix D) handles this well. The README does not.
- **Good things.** Every number I tried from the release notes and the guide, apart from F-0845, came out exactly: identifiers, reference cycle lengths, the 890.5 EFPD CLI change, test counts and skip reasons. The load-time messages for edited loadings name the computed value, which makes them easy to fix. Section 5.1's "What you should do" list on extrapolated cycle lengths is clear and practical.
