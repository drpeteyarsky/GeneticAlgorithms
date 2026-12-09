---
id: BETA-MC01-7b
type: test-results
author_role: beta-tester
milestone: MC-01
version: 1
status: draft
owner: team
inputs: [UC-001, UC-002, UC-003, UC-004, UC-005, UC-006, BETA-MC01, "_runs/D-0046-beta-tester/sandbox (release candidate 2.1.0: repo/ and .venv/)", "F-0560 to F-0568", "D-0046 (T-MC01-7b)"]
visible_to: [team-lead, beta-tester, writer, liaison]
---
# Beta report MC01-7b

I used release candidate 2.1.0 in the sandbox only, with `source sandbox/.venv/bin/activate` (Python 3.13, numpy 2.5.3, pytest 9.1.1) and no network. I followed only the user guide (`docs/bwr-toy/user-guide/bwr-toy-user-guide.md`, "UG") and the manual (`docs/bwr-toy/manual/bwr-toy-manual.md`). I did not read code or specs. I kept my scripts outside the repository, in `/tmp/b7b/`, and ran them from the repository root with `PYTHONPATH` set to it, as UG 1 now says. The sandbox has no GA code, so I skipped UG section 13 ("From GA code"), Appendix A step 7 and the whole-suite run (`python -m pytest tests`, 276 tests).

| Use case | Result (succeeded / stuck at step n / failed) | Findings |
|---|---|---|
| UC-001 Score a batch: default problem, one and two library types, `"all"` | Succeeded. Every printed result I checked in UG 1, 2.1 to 2.5 matched. The 11-step window and the caps behave as UG 2.2 and Table 7 say. | F-0561 and F-0564 closed; new F-0665, F-0666 |
| UC-002 Command line with `--fresh-types`, mistakes, `ALL` | Succeeded. Every message matched UG 2.5 and 7.5 word for word, exit code 2. | F-0564 closed; F-0665 |
| UC-003 560 and 764 cores with a choice | Succeeded. | F-0561 closed; F-0665 |
| UC-004 Health check, version and identifier | Succeeded with the model-only run: `499 passed, 9 skipped in 44.93s`, as UG 9 states (508 tests). `python -m pytest tests` fails in a model-only copy, as Appendix D now warns. | F-0560, F-0565, F-0566 closed |
| UC-005 Inspect one design on a library choice (quick pass) | Succeeded: 12 states, and the guide says why. | F-0563 closed |
| UC-006 Library curves: source and exposure range (quick pass) | Succeeded. Route from UG 11 to manual Appendix J works; cost column reproduces. | F-0562, F-0568 closed |

## UC-001: score a batch of loadings

**Followed:** UG 1 steps 2 to 5 and the `No module named toybwr` advice, UG 2 ("What you need", the attributes table), 2.1 to 2.5, 3.1, 5.1 (Table 7) and 15.4.

**Default problem.** The reference loading gave 717.42 EFPD, shortfall 0, PBPR 1.2964, SDM 0.01408, cv 0.2964, `[0] True` for the diagnostics and `bwr-toy-2.1.0+data.2516412fdf24`, as UG 1 says. 20 random loadings: 383 to 676 EFPD, `m.n_steps` 7, 8 states.

**With a choice.** UG 2.1 step 1 printed `['E45G4', 'E46G4'] ['A', 'B', 'E45G4', 'E46G4'] 108`; step 2 printed `42 1308`. The UG 2.2 code example ran and printed two costs per call and the identifier `...types.60c2dbcdee2c`. `reference_keys()` on a choice gave the documented message. Random keys (20 per case, seed 0):

| Choice | `m.n_steps` | States | Fresh per loading | `L_efpd` (EFPD) | At the cap |
|---|---|---|---|---|---|
| default | 7 | 8 | 19 to 28 | 384 to 676 | 0 of 20 |
| `["E45G4"]` | 11 | 12 | 19 to 28 | 474 to 820 | 0 of 20 |
| `["E45G4", "E46G4"]` | 11 | 12 | 30 to 40 | 741 to 1076 | 0 of 20 (0 of 300, median 891) |
| `["A", "E45G4"]` | 11 | 12 | 30 to 40 | 714 to 1042 | 0 of 20 |
| `["A"]` | 7 | 8 | 19 to 28 | 414 to 784 | 0 of 20 |
| `["A", "B"]` | 7 | 8 | 30 to 40 | 617 to 880.43 | 6 of 20 (52 of 300) |
| `"all"` | 11 | 12 | 53 to 60 | 1271.74 for all | 20 of 20 |

This is what UG 2.2's window table, Table 7's `L_efpd` row and 15.4 say: one- and two-type library choices now give cycle lengths that tell loadings apart, and `"all"` sits at 1271.74 EFPD, which the guide states plainly with what to do about it. Diagnostics were clean everywhere. The `["A", "B"]` row is not covered by the warning (F-0665).

**The window and the physics.** I scored the reference loading by fuel type and exposure on the default problem and on `["A", "B", "E45G4"]`. The first 8 k-eff states are bit-identical, PBPR and cost agree, and the cycle length is 717.42 against 711.51 EFPD. That agrees with UG 2.2 once I worked out that 7 steps end at 684.8 EFPD, but the guide does not give that figure (F-0666).

**Mistakes.** `"ALL"`, `"All"`, `["ALL"]`, `["all"]`, `["E45G4", "ALL"]` and `"E45G4"` each gave the message in UG 2.5 (F-0564).

## UC-002: the command line

**Followed:** UG 2.1 "On the command line", 7.5 and 8.

`--reference` printed the documented row (717.4, 0.0, 24, 28.80, 1.296, 2.536, 0.0141, 0.296), exit 0. `--fresh-types E45G4,E46G4 --random 2` printed 1007.3 and 921.6 EFPD (before the fix: 880.4 twice). `--fresh-types all --random 3` printed 1271.7 three times, as UG 15.4 warns. `--fresh-types all --version` gave `.types.885c52b49288`. Mistakes, all with the documented message and exit 2: `ALL`, `All` (with `--version`), `all,E45G4` (unknown-name message with 42 names, as UG 2.5 says for a longer list), `E45G9`, `""`, and `E45G4 --reference`. `--fresh-types A,B --random 3` printed 880.4 for the first loading (F-0665).

## UC-003: the 560 and 764 cores with a choice

**Followed:** UG 2.1 step 3, 2.2, 4.1 to 4.3 and Appendix C.

| Core | Choice | `n_cand` | `n_steps` | `L_efpd` of 10 random loadings | At the cap |
|---|---|---|---|---|---|
| 560 | default | 182 | 7 | 612 to 810 | 0 |
| 560 | E45G4 | 182 | 11 | 733 to 842 | 0 |
| 560 | E45G4, E46G4 | 252 | 11 | 977 to 1036 | 0 |
| 560 | A, B | 252 | 7 | 880.4 for all | 10 |
| 560 | `"all"` | 3052 | 11 | 1271.7 for all | 10 |
| 764 | default | 247 | 7 | 638 to 880.4 | 2 |
| 764 | E45G4 | 247 | 11 | 743 to 882 | 0 |
| 764 | E45G4, E46G4 | 342 | 11 | 925 to 1099 | 0 |
| 764 | A, B | 342 | 7 | 880.4 for all | 10 |
| 764 | `"all"` | 4142 | 11 | 1271.7 for all | 10 |

Candidate counts follow UG 2.2's rule. 240-sized keys were refused with the shape message naming the file and the core's width. Identifiers carry the core's data part and the same selection part for the same choice. Building a 560 or 764 model took 4 to 5 s here (about 1 s in my earlier run); scoring 10 loadings took 0.5 to 1.5 s. The guide states no build time, so this is not a finding.

## UC-004: the health check

**Followed:** UG 1 step 5, 9 ("Before you start", "Run the whole test suite", "Run only the model's own tests", skip table), 6.5 and Appendix D.

- Following Appendix D's prerequisites, I ran `python -m pytest -rs toybwr/tests`: `499 passed, 9 skipped in 44.93s`, exactly UG 9's 508 tests (499 passed, 9 skipped). The nine skip reasons match the skip table. Well within five minutes.
- `python -m pytest tests` gave `ERROR: file or directory not found: tests` and `no tests ran`, which Appendix D now lists, with the fix (F-0566).
- `toybwr.MODEL_VERSION` and `__version__` are `2.1.0`. `m.data_is_released` is `True` for the default problem, `["E45G4", "E46G4"]` and `"all"`. `--version` gave `...data.2516412fdf24`, with a choice `...types.60c2dbcdee2c`, and on the 560 core with E45G4 `...data.1906666a4259.types.0df3d3f8e58a`.
- UG 6.5's one-line check gave `60c2dbcdee2c`, matching the identifier (F-0565).
- I did not check the whole-suite counts (no GA code).

## UC-005 (quick pass): inspect one design on a library choice

**Followed:** UG 10 and Appendix E.

On `["E45G4", "E46G4"]`, step 1 as written works. `keff`, `keff_rod` and `rod_x` have 12 values, `n_lim` is 8, `sdm` −0.0025, `k_stuck` 0.921, `R` 0.081, and the map is (9, 9). UG 10 step 2 says 12 values on a library choice and 8 on the default problem (which I saw), and points to 2.2 for the reason (the 11-step window). `rpf_max` equals the peak over the first `n_lim` states, as UG 5.1 says, so I could tell which states count.

## UC-006 (quick pass): where the library curves come from and over what range

**Followed:** UG 11, Appendix F, UG 15.5, then the manual's section 5 table and Appendix J.5.

UG 11 step 3 names Appendix J and what it holds; Appendix F and the manual say version 2.1.0. Appendix J.5 states the curves' accuracy over 0 to 40 GWd/t, and that cycles reach 52 to 65 GWd/t with the 7-step window and 58 to 68 GWd/t with the 11-step window, with k-inf staying positive (lowest 0.42). UG 15.5 says the same. I recomputed Table J-3 and the cost of all 40 library types from J.5's formulas: all match the data file (F-0568).

## Findings

- Closed after rerun: F-0560, F-0561, F-0562, F-0563, F-0564, F-0565, F-0566, F-0567, F-0568.
- New: F-0665 (documentation, minor): an explicit `["A", "B"]` choice keeps the 7-step window and puts random loadings at the 880.43 cap (all of them on the 560 and 764 cores), with no warning. F-0666 (documentation, polish): the guide does not say where the 7-step window ends (684.8 EFPD), so the 717.42 against 711.51 EFPD difference for the same loading is unexplained.

## Friction notes (first person)

- F-0561 now feels right: a two-type library choice gives a spread of cycle lengths, and when I saw 1271.7 three times under `"all"` the guide had already told me why.
- I was surprised that `["A", "B"]` still gives 880.4 everywhere on the larger cores, because the guide's warning made me think only `"all"` does that (F-0665).
- My scripts in `/tmp/b7b/` worked with `PYTHONPATH`, as the guide says, but one that used a relative data path failed with `FileNotFoundError` when I started it from `/tmp`. The guide's examples use relative paths; it is easy to recover from.
- UG 2.5 says a longer list holding `"all"` "gets that message too"; I had to reread it to see that "that message" means the unknown-name message, not the last row of the table.
- The unknown-name message still lists all 42 names on one long line.
- Where the docs led me elsewhere: nowhere this time.
- Where I had to guess: the end of the 7-step window in EFPD (F-0666), worked out from Table 7.
- Not checked: UG 13 and Appendix A step 7 (no GA code); the whole-suite run and its count of 276; the lock-failure messages (I did not modify data files).

## 7c: confirmation of F-0665 and F-0666 (D-0047, T-MC01-7c)

I used the refreshed sandbox (`_runs/D-0047-beta-tester/sandbox`) with no network. I reread user guide 2.2, 3.1 and 15.4 at the new docs, then reran one case for each finding. My scripts were in `/tmp/b7c/`, outside the repository.

| Use case | Result (succeeded / stuck at step n / failed) | Findings |
|---|---|---|
| UC-001 / UC-003: `["A", "B"]` with random keys on the 560- and 240-assembly cores | Succeeded. 560: 76 to 84 fresh bundles, 10 of 10 at 880.43 EFPD. 240: 52 of 300 (17%) at the cap. The guide now warns about this in 2.2, 3.1 and 15.4. | F-0665 closed |
| UC-002: `--fresh-types A,B --random 3` on the 764-assembly core | Succeeded. Printed 880.4 three times, as the guide now warns. | F-0665 closed |
| UC-001: reference loading on the 7- and 11-step windows | Succeeded. First 8 k-eff states bit-identical. 717.42 against 711.51 EFPD, as 2.2 now explains, with the 684.78 EFPD end of the 7-step window. | F-0666 closed |

No new findings (F-0682 to F-0684 not used).

### Friction notes (first person)

- The new 2.2 paragraph on A and B answered the surprise I had in 7b. It also helps that the 15.4 title now names both cases.
- On the 240-assembly core, my 300 random loadings had 27 to 42 fresh bundles. The guide says 30 to 40, which came from 20 loadings, and it does not say how many loadings that range covers. This is too small for a finding.
- Not checked: the release notes, the changelog and manual Section 12.4, which the Resolution of F-0665 mentions. My task listed only user guide 2.2, 3.1 and 15.4.
