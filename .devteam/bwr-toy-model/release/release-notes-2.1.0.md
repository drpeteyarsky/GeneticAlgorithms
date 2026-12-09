---
id: REL-NOTES-2.1.0
type: release-notes
author_role: writer
milestone: MC-01
version: 6
status: draft
owner: team
inputs: ["D-0048 (T-MC01-6g)", findings/F-0677, "D-0047 (T-MC01-6f)", findings/F-0650, findings/F-0665, "D-0046 (T-MC01-6e)", "01-spec/components/fuel-library.md (v1.4: 3.4.1 to 3.4.3, 9.1)", "01-spec/behaviour.md (v5.8: B-13.5, B-13.6)", findings/F-0630, findings/F-0564, "D-0042 (T-MC01-6a)", "D-0043 (T-MC01-6c)", findings/F-0485, findings/F-0486, findings/F-0525, "01-spec/behaviour.md (B-13.1 to B-13.10)", "01-spec/components/fuel-library.md (v1.3)", "01-spec/technical.md (v7.21: 4.2 to 4.4)", "docs/fragments/MC01-library-basis.md (v1.3)", "D-0044 (T-MC01-6d)", findings/F-0544, "build/calcs/CALC-017-library-table.md", findings/F-0410, findings/F-0411, findings/F-0412, findings/F-0420, findings/F-0439, findings/F-0441, findings/F-0459, release/release-notes.md (2.0.0)]
visible_to: [team-lead, liaison, release-manager, writer, qa-reviewer, beta-tester, engineer, test-engineer, architect, customer]
---

# Release notes 2.1.0

These notes describe version 2.1.0 of the toy BWR core model.  It is a minor release: it adds a library of fuel types and a way to choose the fresh fuel of a problem, and it moves no number of the default problem.

## What this does for you

- **Forty more fuel types.**  Each data file now holds a fuel-type library of 40 types besides A and B: 4.2 to 4.9 wt% U-235 in steps of 0.1, each without gadolinia or with 2, 4, 6 or 8 wt% Gd2O3 in each of 12 gadolinia rods.  Their names say what they are, for example `E45G4` for 4.5 wt% U-235 with 4 wt% Gd2O3.
- **You choose the fresh fuel of a problem.**  Build the model with `ToyBWR(path, fresh_types=[...])`, or `fresh_types="all"`, in Python, or add `--fresh-types` on the command line.  Each chosen type gets as many fresh candidates as the data file has fresh entries, so one type can fill every fresh position of the default problem.
- **Read the fuel types from the data file alone.**  Every fuel-type record now carries a `library` key and three descriptors: the enrichment (`enrichment_wt_pct`), the Gd2O3 content in each gadolinia rod (`gd2o3_wt_pct`) and the number of gadolinia rods (`n_gd_rods`).  A program outside the model can select types with them.
- **Your 2.0.0 numbers stay valid.**  Without a choice of fresh types, every result on all three cores is the same as in version 2.0.0, bit for bit on the same machine.  Only the identifier differs: both its version part and its `+data.` part change, because the data files now hold the library.
- **Longer cycles are resolved when you choose a library type.**  A problem whose choice of fresh types holds at least one library type depletes over 11 steps instead of the data file's 7, so its cycle lengths are resolved up to 1271.74 EFPD instead of the cap of 880.43 EFPD, and its step-by-step results have 12 states instead of 8.  `m.n_steps` gives the window of a built model.  The default problem, and a choice of A and B only, keep 7 steps and their results.
- **Results cannot be mixed by mistake.**  A model built with a choice carries a selection part, `.types.<12 hex>`, in its identifier.

## What's included

- **The package `toybwr`, version 2.1.0,** with the library in its three data files, the option `fresh_types` and the attribute `m.fresh_types`, the command-line option `--fresh-types`, the 11-step depletion window on a choice that holds a library type, and new load-time and evaluation-time checks with their messages, including a hint when `"all"` is written in other letter case or inside a list.
- **The manual,** `docs/bwr-toy/manual/bwr-toy-manual.md` and its PDF.  New Appendix J, "Fuel-Type Library", gives every type's k-inf curve (one figure per enrichment), the values and descriptors of all 42 types, and the basis for how the curves were derived, with the sources and the strength of the evidence, or the words "assumed, no published source found".  Section 5 has a new row (10a) for the library curves.  Section 8 describes the option, the identifier's selection part and the new messages.  Sections 4.6 and 4.7 describe the depletion window and the cap on the cycle length.  Section 12.4 adds the new limitations.  Appendix H.8 states what changed in 2.1.0.
- **The user guide,** `docs/bwr-toy/user-guide/bwr-toy-user-guide.md`.  New sections 2.1 to 2.5 show how to choose fresh types in Python and on the command line, what a choice does to the candidates, how to read the descriptors, the selection part and the new messages, with code that runs.  Section 2.2 also gives the depletion window of each kind of choice, and new sections 15.4 and 15.5 state the two new limitations.
- **The glossary,** with new entries for the library, the choice of fresh types and the depletion window, as Appendix I of the manual and Appendix G of the guide.
- **The programmer's manual,** updated for the changed code.

**The identifiers of version 2.1.0 (default problem).**

| Core | Identifier |
|---|---|
| 240 assemblies | `bwr-toy-2.1.0+data.2516412fdf24` |
| 560 assemblies | `bwr-toy-2.1.0+data.1906666a4259` |
| 764 assemblies | `bwr-toy-2.1.0+data.a9f9b90bd3d7` |

**What you need to do.**

- **Keep your 2.0.0 results.**  They stay tied to version 2.0.0 by their identifier.  Before you compare them with 2.1.0 results, rerun them on 2.1.0; the default problem gives the same numbers under the new identifier (manual Appendix H.8).
- **Treat a problem with a choice of fresh types as a new problem.**  Its candidates, its key length and its identifier differ from those of the default problem.  `["A", "B"]` given explicitly is not the default problem.
- **Size your keys with `m.n_cand`.**  On a problem with a choice, it follows from the number of chosen types (78 for one type and 108 for two on the 240-assembly core).
- **If you build loadings by fuel type and exposure on a problem with a choice,** take the fresh types from `m.fresh_types`, not from `m.types`, and pass `fresh` (guide section 2.2).
- **Read `gd2o3_wt_pct` with care.**  It is `null` (not stated) for A and B.  Test for `null` before an ordering comparison (guide section 2.3).

## Known limitations

- **The library values are assumed.**  The developers derived them from a few scaling rules anchored on type A.  The trends follow published sources, but most coefficients are graded weak or assumed; the cost scaling is graded moderate, and the size of the residual penalty weak to moderate (table below; manual Appendix J.5, Table J-2).  The library uses the central values.  The developers' sensitivity check spans the ranges in the table, and no shipped value uses the range ends.  Two coefficients have no range: the cost scaling and the cold swing (next item).

  | Coefficient | Central value | Range | Grade |
  |---|---|---|---|
  | Rise of k-inf with enrichment, without gadolinia | 0.05 per wt% U-235 | 0.04 to 0.06 | Weak (estimated) |
  | Exponent of the post-burnout slope | 0.35 | 0 to 0.5 | Weak; the exponent assumed |
  | Hold-down of 12 gadolinia rods | 0.30 | 0.27 to 0.33 | Assumed |
  | Further hold-down per wt% Gd2O3 | 0.002 per wt% Gd2O3 | 0 to 0.005 | Assumed |
  | Burnout exposure per wt% Gd2O3 | 2.4 GWd/t per wt% Gd2O3 | 1.8 to 2.9 (below 2.5 keeps the 8 wt% types below 20 GWd/t; 2.5 gives exactly 20.0) | Weak |
  | Residual penalty at the peak | 0.0006 per wt% Gd2O3 | 0 to 0.001 | Weak to moderate for the size (one PWR report); weak for the form |
  | Cost scaling with enrichment | Follows from published reference unit costs | No range given | Moderate |
  | Cost of the gadolinia | 0 M$ | 0 to 0.01 M$ | Assumed |

- **The cold swing is assumed.**  Every library type keeps the cold-swing values of A and B (0.03, falling by 0.0003 per GWd/t).  Published values for two older lattices are larger, about 0.05 to 0.06.  The cold-swing values are an open question with the project lead.  They matter only for the shutdown margin.
- **Gadolinia has no price.**  The cost is an assumed relative cost index, scaled with enrichment; it is not a market price.  The model does not price gadolinia (assumed, no published source found), so types of the same enrichment have the same cost.  The manual's Appendix J.5 gives the cost basis: the unit costs, the tails assay (0.25 wt%, the developers' assumption) and the feed and separative-work formulas.
- **The library is not a continuation of A or B.**  No library type equals A (8 against 12 gadolinia rods), and B (3.6 wt%) lies outside the library's range.  At 3.6 wt%, the library rules give a post-burnout k-inf 0.0325 above B's, and a cost of 1.119 M$ against B's 1.1 M$.
- **The library's beginning-of-cycle k-inf is low.**  `k0` of the gadolinia types is 1.002 to 1.049, near the low end of, or below, the targets published for higher-enrichment lattices.  The 2 wt% types are lighter than any published design loading the developers found.
- **Optimizers written for the default problem.**  An optimizer that takes A and B as its fresh types is supported on the default problem only.  On a problem with a choice, it must build its loadings from the problem's inventory or from `m.fresh_types`.
- **No reference loading under a choice.**  The reference loading belongs to the default problem, so `m.reference_keys()` stops with `this model was built with fresh_types and has no reference_pattern; the reference loading belongs to the default problem`.  `--fresh-types` cannot be combined with `--reference`.
- **Under `"all"`, random keys give every loading the same cycle length.**  Under `fresh_types="all"`, loadings made from random keys load nearly all fresh fuel (a median of 58 of 60 positions on the 240-assembly core) and still reach the end of the 11-step window, so their `L_efpd` all equal 1271.74 EFPD and do not tell them apart.  The model does not limit the number of fresh bundles: whatever generates the loadings must control it (guide sections 2.2 and 15.4).
- **Under A and B only, random keys can also reach the cap.**  `["A", "B"]` keeps the 7-step window, but it offers twice the fresh candidates of the default problem, so loadings made from random keys load more fresh fuel and can sit at the cap of 880.43 EFPD, most of all on the 560- and 764-assembly cores: 17% of 300 random loadings on the 240-assembly core, and 10 of 10 on each of the 560- and 764-assembly cores.  On the larger cores, the cycle length then does not tell random loadings apart.  Whatever generates the loadings must control the number of fresh bundles, as under `"all"` (guide sections 2.2 and 15.4).
- **A cycle length at the cap is not a lower bound.**  A loading at the cap is still above the target k-eff at the last depletion state, so its true cycle length is at least the exposure of that state, 684.78 EFPD with the 7-step window and 1076.09 EFPD with the 11-step window, and it can be below or above the cap.  Do not rank loadings at the cap by cycle length (manual Section 4.7; guide Table 7).
- **The fuel curves are used beyond their stated range.**  The accuracy of the curves is stated over 0 to 40 GWd/t, while nodal exposures in a cycle reach 52 to 65 GWd/t on every problem, the default problem included, and 58 to 68 GWd/t on a choice that holds a library type.  The late part of each cycle therefore rests on the curves beyond that range; k-inf stays positive there (manual Appendix J.5).
- **A choice that holds a library type costs more to evaluate.**  The 11-step window makes each evaluation cost up to about 1.5 times as much as a 7-step evaluation of the same loading.
- **The limitations of version 2.0.0 still apply** (`release-notes-2.0.0.md`, beside these notes, "Known limitations").

## Notable decisions

- **The library lives in the existing data files,** next to A and B, so one file describes every fuel type and the data hash names the library.  A and B keep their values and labels, and they are not library members.
- **The default problem does not change.**  Without a choice, the fresh types are A and B and the candidates are the data file's own.  The model's lock tests keep showing that its results are those of version 2.0.0.
- **Each chosen type gets the data file's full fresh count** (30, 70 and 95 fresh candidates on the three cores), so that one type can fill every fresh position.  A different count would be a small later change.
- **The depletion window follows the choice, not a data key.**  A choice that holds a library type depletes over 11 steps, so that the longer cycles of such fuel are resolved.  The window stops at 11 because, from 13 steps, the load-time check that k-inf stays above 0 over a cycle would stop every model build, the default problem included; that check is unchanged.  The data files, and so their hashes, do not change for the window, and the identifier needs no new part, because the selection part and the data part already determine the window.
- **The Gd2O3 content of A and B is `null`,** because no source states it; a made-up number or 0 would be wrong.
- **Descriptor checks apply only where descriptors are present.**  A data file whose fuel types use none of the keys `library`, `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods` is accepted exactly as by version 2.0.0.  A fuel type that uses any of them is checked as a 2.1.0 description.
- **The cost rule does not price gadolinia,** because no published source gives a gadolinia cost.
- **The cold swing keeps the A and B values for every type,** so that all types are treated alike.
