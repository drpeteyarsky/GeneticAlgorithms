---
id: REL-NOTES-2.2.0
type: release-notes
author_role: writer
milestone: MC-02
version: 2
status: draft
owner: team
inputs: ["D-0055 (T-MC02-6b): F-0867", "D-0050 (T-MC02-6)", "D-0051", "D-0052", "D-0053 (F-0857 option a)", "01-spec/behaviour.md (v5.9)", "01-spec/components/assembly-loadings.md (v1.1)", "01-spec/components/cycle-extrapolation.md (v1.1: For the Writer, 11)", "build/notes/T-MC02-3.md", "CALC-020 (results)", "CALC-021 (results)", "research/literature-addendum-03.md", findings/F-0701, findings/F-0781, findings/F-0857, release/release-notes-2.1.0.md (form)]
visible_to: [team-lead, liaison, release-manager, writer, qa-reviewer, beta-tester, engineer, test-engineer, architect, customer]
---

# Release notes 2.2.0

These notes describe version 2.2.0 of the toy BWR core model.  It is a minor release: it adds the assembly loadings of every fuel type, and it removes the upper limit on a cycle length that is extrapolated past the depletion window.  The second change moves numbers, but only the cycle lengths that reached that limit in version 2.1.0; every other result is unchanged, bit for bit.

## What this does for you

- **Describe fresh fuel by what it holds.**  Every fuel type now gives two assembly loadings: the U-235 and the Gd2O3 in one assembly per meter of active fuel height, in kg/m (`u235_kg_per_m`, `gd2o3_kg_per_m`).  Read them from the data file, or with `m.fuel_loadings()` for all 42 types, or `m.fuel_loadings(["E45G4"])` for the types you name.  The data file's new section `loading_basis` gives the basis: 3.81 m of active height and 92 fuel rods, with the 180 kg of uranium of `cycle.assembly_mass_tHM`.
- **A and B now state their Gd2O3 content:** 5.0 wt% in each of 8 gadolinia rods for A and 3.75 wt% in each of 5 for B, from the library's burnout rule of 2.4 GWd/t per wt% Gd2O3.  Their curves, costs and labels do not change.
- **Very reactive loadings are no longer tied.**  In version 2.1.0, a cycle still above the target k-eff two steps past the depletion window stopped at a cap, 880.43 EFPD with the 7-step window and 1271.74 EFPD with the 11-step window, so every such loading had the same cycle length.  Version 2.2.0 carries the remaining excess k-eff down to the target at the steeper of the last step's slope and the linear-reactivity slope, with no upper limit, so such loadings now differ.
- **See which cycle lengths were extrapolated.**  Two new result keys say whether the cycle length was extrapolated past the last depletion state, `L_extrapolated`, and how far, `L_extrap_efpd` in EFPD.
- **Every cycle length below the old cap is unchanged,** and so is every other result of every problem, bit for bit on the same machine.  `shortfall` does not move, so no loading changes feasibility.

## What's included

- **The package `toybwr`, version 2.2.0,** with the loadings and `loading_basis` in its three data files, the method `fuel_loadings(types=None)`, the result keys `L_extrapolated` and `L_extrap_efpd`, the new cycle-length rule, and new load-time and argument checks with their messages.
- **The manual,** `docs/bwr-toy/manual/bwr-toy-manual.md` and its PDF.  Section 4.7 gives the new rule and how far an extrapolated cycle length can be trusted, with Table 4-1.  New Appendix J.7, "Assembly Loadings", gives the basis and its sources, the formulas, a worked example, the loadings of all 42 types (Table J-4) and the load-time check.  Sections 7 and 8 describe the new keys, the method and the messages.  Appendix H.9 states what changed in 2.2.0 and which numbers moved.
- **The user guide,** `docs/bwr-toy/user-guide/bwr-toy-user-guide.md`.  New section 2.6 shows how to read the loadings, with code that runs.  Section 5.1 gives the new result keys and what to do with an extrapolated cycle length.  Sections 7.3 and 7.4 list the new messages.
- **The glossary,** with new entries for the assembly loading, the loading basis, the active fuel height, the part-length rod, the extrapolated cycle length and the Spearman rank correlation, as Appendix I of the manual and Appendix G of the guide.
- **The programmer's manual,** updated for the changed code, with its listings at the code of version 2.2.0.

**The identifiers of version 2.2.0 (default problem).**

| Core | Identifier |
|---|---|
| 240 assemblies | `bwr-toy-2.2.0+data.ad4809074f80` |
| 560 assemblies | `bwr-toy-2.2.0+data.dcbc85aa4eff` |
| 764 assemblies | `bwr-toy-2.2.0+data.8493e4f321f0` |

Both parts change: the version part becomes `2.2.0`, and the `+data.` part changes on every core, because the data files now hold the loadings.  A choice of fresh types keeps its selection part, for example `bwr-toy-2.2.0+data.ad4809074f80.types.60c2dbcdee2c` for E45G4 and E46G4.

**What moved.**  On the default problem, over the reference loading, the regression loadings and 300 random loadings of each core:

| Core | Loadings whose cycle length moved | New cycle length of those, smallest / median / largest (EFPD) |
|---|---|---|
| 240 assemblies | 0 of 321 | — |
| 560 assemblies | 7 of 311 | 887.6 / 939.1 / 1081.7 |
| 764 assemblies | 65 of 311 | 882.8 / 1013.3 / 1176.6 |

The reference loading of the 560-assembly core goes from 880.43 to 1081.68 EFPD, and that of the 764-assembly core from 880.43 to 1146.28 EFPD.  The 240-assembly reference loading keeps 717.42 EFPD.  On the command line, `python -m toybwr --random 5 --seed 0` on the 764-assembly core changes one number, the cycle length of loading 4, from 880.4 to 890.5 EFPD.

**What you need to do.**

- **Do not mix 2.1.0 and 2.2.0 results in one comparison,** even where the numbers agree.  Rerun results scored on 2.1.0 on 2.2.0 before you compare them with new results; the identifier tells them apart (manual Appendix H.9).
- **Expect a different order among very reactive loadings** if your objective uses `L_efpd`.  An objective that uses `shortfall`, such as the two ready-made objectives of the GA code, gives the same numbers.
- **Read `L_extrapolated` and `L_extrap_efpd` with `L_efpd`,** and treat a flagged cycle length that reaches far past the window as a sign of a very reactive loading, not as a predicted cycle length (guide section 5.1).
- **Data files of version 2.1.0 still load** and give the same results, with a `.local` identifier, but they have no loadings: `m.fuel_loadings()` on such a file stops with a message.  If you read files of both versions, keep testing `gd2o3_wt_pct` for `null` before an ordering comparison (guide section 2.3).
- **If you edit a fuel type in a data file of your own that has `loading_basis`,** recompute its loadings (manual Appendix J.7), or the model stops with a message that gives the computed value.

## Known limitations

- **An extrapolated cycle length overestimates the cycle length, more the further it reaches.**  The developers compared each extrapolated cycle length with the one the model gives when its window is long enough for the cycle to end inside it.  For the default problem on all three cores together, the median overestimate is +14, +92, +187, +300 and +370 EFPD at 0 to 1, 1 to 2, 2 to 3, 3 to 4 and 4 to 6 steps past the last state (manual Table 4-1).  For random keys with `["A", "B"]` on all three cores together, it is +406 EFPD at 6 steps and more.  The cause is gadolinia still burning at the last state: once it has burned out, k-eff falls faster than the straight line predicts.
- **On the 560- and 764-assembly cores, loadings packed with fresh gadolinia fuel are ordered only coarsely.**  On the default problem, the extrapolated cycle lengths order loadings at a Spearman rank correlation of 0.970 on the 560-assembly core and 0.962 on the 764-assembly core, against the cycle lengths resolved with a long window; version 2.1.0 gave 0.968 and 0.952.  For random keys with `["A", "B"]`, the correlation is 0.692 on the 560-assembly core and 0.526 on the 764-assembly core, against 0.373 and 0.355 in version 2.1.0.  On the 240-assembly core, the same choice ranks at 0.969, and few loadings of the default problem reach past the window.  A choice of all fuel types also gives loadings packed with fresh gadolinia fuel, like random keys with A and B, so a similar coarse ordering should be expected on the larger cores, and the final calculation did not measure it.  The extrapolation ranks designs; it does not predict their cycle length (manual Section 4.7).
- **All 92 rods are treated as full length.**  The published 92-rod 10x10 designs, GE14 and GNF2, have 78 full-length and 14 part-length rods.  If their gadolinia rods are full length, an assembly holds about 7% more Gd2O3 per meter than the basis gives (for type A, about 0.263 against 0.2453 kg/m).  No public source says whether they are.  The U-235 loading does not depend on the rod count (manual Appendix J.7).
- **The Gd2O3 content of A and B follows a rule, not a source.**  No source states it; the values follow from the library's burnout rule, which is graded weak (manual Appendix J.2).
- **The table of the command line does not show whether a cycle length was extrapolated.**  Read `L_extrapolated` and `L_extrap_efpd` in Python.
- **Two messages give advice that does not fit version 2.2.0.**  `m.fuel_loadings("all")` stops with a message that ends `(write ['all'])`, but `["all"]` is refused too: leave out the argument, `m.fuel_loadings()`, to get every fuel type (guide sections 2.6 and 7.4).  The lock message for a changed data file says to regenerate the baseline "only with an approved MAJOR version change"; that wording predates version 2.2.0, a minor release with a new baseline, because the baseline changes when released results change.  The action is unchanged: restore the released data file (guide section 9, "Read the lock messages").
- **The limitations of versions 2.1.0 and 2.0.0 still apply** (`release-notes-2.1.0.md` and `release-notes-2.0.0.md`, beside these notes, "Known limitations"), except those about the cap on the cycle length, which version 2.2.0 removes.

## Notable decisions

- **The cap is removed, not raised.**  The new rule keeps the 2.1.0 extrapolation for the first two steps past the window, so every cycle length below the old cap is unchanged, bit for bit, and continues past two steps at the steeper of the last step's slope and the linear-reactivity slope.  The cycle length therefore stays finite, grows with the excess k-eff at the last state, and is never below the old cap where it reached it.
- **The project lead approved this number-moving change inside a minor release,** because it moves only the cycle lengths that reached the old cap, changes no feasibility and adds to the interface.
- **The accuracy limits are stated, not corrected.**  The extrapolation is a straight line and does not model the burnout of gadolinia past the window.  The developers measured its error and how well it ranks loadings, and the manual states both, so that a user does not read a far-reaching extrapolated cycle length as a prediction.
- **Every loading is checked against its fuel type at load time.**  The model recomputes both loadings from the type's enrichment, Gd2O3 content and Gd rod count within 1 × 10⁻⁶ kg/m, so a loading cannot drift from its description; one implementation of the formulas serves both the check and the stored values.
- **The basis keeps the uranium mass in one place.**  `loading_basis` holds only the active height and the rod count; the uranium mass is `cycle.assembly_mass_tHM`, which also converts exposure to EFPD, so the two can never disagree.
- **All 92 rods are treated as full length,** as a stated simplification (Known limitations).  The developers kept the rod count of the published designs rather than an effective count that no source supports.
- **The uranium isotope masses are those of AME2003;** the later evaluation AME2020 differs by at most 1.8 × 10⁻⁶ g/mol and changes no stored loading.
- **No calculation reads the loadings,** so they move no number.  They describe fuel for an optimizer; they do not drive the physics.
