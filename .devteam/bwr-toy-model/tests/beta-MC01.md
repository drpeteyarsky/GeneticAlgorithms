---
id: BETA-MC01
type: test-results
author_role: beta-tester
milestone: MC-01
version: 1
status: draft
owner: team
inputs: [UC-001, "_runs/D-0043-beta-tester/sandbox (release candidate 2.1.0: repo/ and .venv/)", "D-0043 (T-MC01-7)"]
visible_to: [team-lead, beta-tester, writer, liaison]
---
# Beta report MC01

I used release candidate 2.1.0 in the sandbox only, with `source sandbox/.venv/bin/activate` (Python 3.13) and every command run from `sandbox/repo/`. I followed only the user guide (`docs/bwr-toy/user-guide/bwr-toy-user-guide.md`, "UG"), the manual (`docs/bwr-toy/manual/bwr-toy-manual.md`) and `README.md`. I did not read code or specs. The sandbox has no GA code, so I skipped UG section 13 ("From GA code"), Appendix A step 7 and the whole-suite run of section 9 (see F-0566).

| Use case | Result (succeeded / stuck at step n / failed) | Findings |
|---|---|---|
| UC-001 Score a batch in Python, default problem and choices | Succeeded. Every printed result in UG 1, 2.1 to 2.5, 3.1 to 3.4 and Appendix A matched. A choice works as documented, but random keys on a choice give nearly all-fresh cores that sit at the cycle-length cap. | F-0561, F-0564, F-0567 |
| UC-002 Command line, with and without `--fresh-types` | Succeeded. Every message in UG 7.5 matched word for word, with exit code 2. | F-0561, F-0564 |
| UC-003 560- and 764-assembly cores with a choice | Succeeded | F-0561 |
| UC-004 Health check, version and identifier, with and without a choice | Succeeded with the model-only run (474 passed, 9 skipped, 35 s). Stuck at Appendix D step 1 (`python -m pytest tests`) in a copy without the GA code. The documented test counts are unfilled placeholders. | F-0560, F-0565, F-0566 |
| UC-005 Inspect one design on a choice (quick pass) | Stuck at step 1 as written (reference loading is `None` on a choice). Succeeded with my own loading. | F-0563 |
| UC-006 Library provenance via the manual's Appendix J | Succeeded. Every curve, Table J-1, the rules, sources and grades are there. The user guide's route did not name Appendix J, and the cost column cannot be reproduced. | F-0562, F-0568 |

## UC-001: score a batch of loadings in Python

**Followed:** UG section 1 steps 3 to 4, section 2 and 2.1 to 2.5, section 3, Appendix A steps 1 to 6 and "Other ways to pass loadings", and section 5.

**Default problem.** I saw `78 60`, shapes `(75,) (75, 8, 60)`, `True True` for the diagnostics, 8 of 75 feasible, the identifier `bwr-toy-2.1.0+data.2516412fdf24`, `True` for the type-and-exposure path against candidate ids, `[0.] [0]` without `fresh`, `(1,)` for one loading, and `True True` on rescoring. The reference loading gave 717.42 EFPD, PBPR 1.2964, SDM 0.01408 and cv 0.2964, as in UG step 2. A batch of 75 took 0.18 s.

**With a choice.** `ToyBWR(fresh_types=["E45G4", "E46G4"])` gave `['E45G4', 'E46G4'] ['A', 'B', 'E45G4', 'E46G4'] 108`. `fresh_types="all"` gave `42 1308`. The identifiers were `....types.60c2dbcdee2c` (as UG 2.4 says) and `....types.885c52b49288`. I checked what a choice does to the candidates (UG 2.2):
- The first 60 candidates are fresh at 0 GWd/t, 30 per type.
- The 48 burned candidates are identical, in the same order, to those of the default problem.
- Name order made no difference.
- `["A", "B"]` gave 108 candidates and its own selection part, and 78-wide keys were refused with the shape message.
- `reference_keys()` gave the documented message.

The UG 2.2 code example ran. The model priced the fresh types from their `cost_Musd` (1.39 and 1.42 M$): `evaluate_patterns` gave 50.67 and 49.16 M$, which I recomputed by hand. With `fresh` given and no `cost`, `evaluate_loading` priced the loading itself. A fresh position with type A gave exactly the UG 2.5 message. All the `fresh_types` mistakes in UG 7.4 gave the documented messages: `3`, a bare string, an unknown name, an empty list, a name twice, a non-string element and wrong case (`e45g4`). A tuple is accepted.

Units and outputs held as Table 7 says: EFPD, M$, Δk, ratios, shapes (P,), (P, 8, n_pos).

**What a choice does to random candidates.** Random keys load 35 to 36 fresh bundles with two types and 57 to 59 of 60 with `"all"`, against 19 to 24 on the default problem. Every such loading reports `L_efpd` 880.43 and a `cv` of 5 to 12 (F-0561).

## UC-002: the command line

**Followed:** UG 1 step 2, 2.1 "On the command line", 6.3, 7.5, 8 and Appendix B.

`--reference` printed the `model:` line and the documented row exactly (717.4, 0.0, 24, 28.80, 1.296, 2.536, 0.0141, 0.296), exit 0. Other runs:
- `--random 5 --seed 0` printed five rows.
- `--keys keys.csv` (made with the UG 8 snippet) printed two rows.
- `--reference --data ..._764.json` gave 880.4 EFPD and 91.20 M$, as the manual's Appendix D states.
- `--version` gave `bwr-toy-2.1.0+data.2516412fdf24`.

With `--fresh-types`:
- `E45G4,E46G4 --random 2` gave a table and the selection part.
- `all --version` gave `.types.885c52b49288`.
- `--version --data ..._560.json --fresh-types E45G4` worked.
- A key file of 108 values worked.
- A key file of 78 values gave `each key row needs 108 values; got shape (2, 78)`.

Mistakes I tried, all with the documented message and exit 2:
- unknown name `E45G9`;
- empty value `""`;
- `E45G4,,E46G4`;
- trailing comma `E45G4,`;
- `--fresh-types E45G4 --reference`, which gave exactly UG 7.5's message;
- no value, which gave argparse's usage message;
- a name twice;
- `--reference --random 2`.

Running from `/tmp` gave `No module named toybwr` (exit 1), as the docs say. `"E45G4, E46G4"` with a space after the comma was accepted; the guide does not say whether spaces are allowed. `ALL` in capitals is refused with an unhelpful hint (F-0564).

## UC-003: the 560- and 764-assembly cores with a choice

**Followed:** UG 2.1 step 3, 2.2, 4.1 to 4.3 and Appendix C.

Appendix C steps 1 to 2 gave `182 140` and `(3, 8, 140)` with `data.1906666a4259`. With a choice:

| Core | Choice | `n_cand` |
|---|---|---|
| 560 | E45G4 | 182 |
| 560 | two types | 252 |
| 560 | `"all"` | 3052 |
| 764 | E45G4 | 247 |
| 764 | two types | 342 |
| 764 | `"all"` | 4142 |

Each matches UG 2.2's rule (burned entries plus 70 or 95 per chosen type). Each model built in about 1 s and scored 3 loadings in 0.2 to 0.35 s. The diagnostics were clean. Default-sized keys were refused with the shape message naming the file and the new width. The selection part is the same on every core for the same choice, and the data part tells the cores apart.

Friction:
- UG 4.2's table and Appendix C quote `n_cand` for the default problem only. I had to work out the numbers under a choice from UG 2.2.
- On these cores, random loadings with a choice mostly sit at 880.4 EFPD (F-0561).

## UC-004: the health check

**Followed:** UG 1 step 5, section 9 ("Before you start", "Run the whole test suite", "Run only the model's own tests", the skip table), 6.1 to 6.4 and Appendix D.

- `python -m pytest tests` gave `ERROR: file or directory not found: tests`, exit 4, because the sandbox has no GA code (F-0566).
- `python -m pytest toybwr/tests` gave `474 passed, 9 skipped in 34.92s`, well within the five minutes stated.
- The skip reasons from `-rs` match UG's skip table exactly.
- The counts the guide promises are still `PENDING (count, TEST-RESULTS-2.1.0)` placeholders (F-0560).

`--version` with and without a choice gave the expected identifiers. `m.data_is_released` is `True` with and without a choice. `toybwr.MODEL_VERSION` and `__version__` give `2.1.0`, and `RELEASED_DATA_SHA256` holds the three hashes whose first 12 characters match UG 6.1.

**Can I tell which problem a result belongs to?** I can tell that results come from different problems. I recomputed all four selection parts from UG 2.4's rule, and they match. I cannot tell which types a saved result used unless I saved them separately, and the guide does not ask me to (F-0565).

## UC-005 (quick pass): inspect one design on a choice

**Followed:** Appendix E and UG 10.

Step 1 as written fails on a choice with an unrelated-looking dtype message (F-0563). With `m.decode(X[0])` instead:
- `keff`, `keff_rod` (about 1) and `rod_x` came back as three rows of 8.
- `n_lim` was 8.
- `sdm` −0.012, `k_stuck` 0.939 and `R` 0.073 were returned.
- The map was (9, 9). `p_haling`, `E_states` and `E_target` were present.
- `rpf_max` equals the peak of `rpf_states` over the first `n_lim` states, as UG 5.1 says.

## UC-006: where the library curves come from

**Followed:** UG 11 and Appendix F, then the manual's section 5 and Appendix J (J.1 to J.7).

UG 11 sent me to manual section 5. Row 10a there sent me to Appendix J, which neither UG 11 nor Appendix F names. UG 11 and Appendix F also still say "value in version 2.0.0" (F-0562). Appendix J gives:
- every type's curve (Figures J-1 to J-8, all present);
- Table J-1, which matches all three data files in every column for all 42 types;
- the rules (Table J-2), which I reproduced for k0, E_bo, k_peak and b within rounding (5e-5);
- the claim "19 of them below 1.03", which I confirmed;
- for each rule its basis, evidence and range with grade, the published trends with References J1 to J12, and the cost basis (J.5, J.6).

I could not reproduce the cost column, because the assays behind C(e) are not stated (F-0568).

## Friction notes (first person)

- I lost time when every random loading on `"all"` showed exactly 880.4 EFPD. I suspected a broken model until I found, in the manual and not the user guide, that 880.43 is the longest cycle the model reports.
- A script kept in its own folder cannot import `toybwr` even when I run it from the root. The guide's recovery advice ("change to the root") did not help (F-0567).
- The guide does not say whether `--fresh-types "E45G4, E46G4"` (with spaces) is allowed. It is.
- The `fresh_types` "not a fuel type" message lists all 42 names on one very long line. It is useful, but hard to read in a terminal.
- Where the docs led me somewhere else:
  - Appendix D step 1 failed in a model-only copy (F-0566).
  - Appendix E step 1 failed on a choice (F-0563).
- Where I had to guess:
  - how to get past the import error above;
  - the candidate counts on the larger cores under a choice, which I worked out from UG 2.2.
- Not checked:
  - UG section 13 and Appendix A step 7 (no GA code);
  - the whole-suite run;
  - the lock-failure message paths (I did not modify data files).
