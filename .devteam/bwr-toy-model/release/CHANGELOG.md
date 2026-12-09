---
id: CHANGELOG
type: release-notes
author_role: writer
milestone: MC-02
version: 3
status: draft
owner: team
inputs: ["D-0050 (T-MC02-6)", "D-0053", release/release-notes-2.2.0.md (v1), "D-0048 (T-MC01-6g)", findings/F-0677, "D-0047 (T-MC01-6f)", release/release-notes-2.1.0.md (v5), release/release-notes.md (2.0.0, v2.4)]
visible_to: [team-lead, liaison, release-manager, writer, qa-reviewer, beta-tester, engineer, test-engineer, architect, customer]
---

# Changelog

This file lists the changes in each version of the toy BWR core model, newest first.  The release notes of each version give the full detail.

## 2.2.0

A minor release.  It adds the assembly loadings of every fuel type, and it removes the upper limit on an extrapolated cycle length; only the cycle lengths that reached that limit in version 2.1.0 move.  Full detail: `release-notes-2.2.0.md`, beside this file.

**Added**

- **Assembly loadings.**  Every fuel type of the three data files carries `u235_kg_per_m` and `gd2o3_kg_per_m`, the U-235 and Gd2O3 of one assembly per meter of active height, on the basis of the new data-file section `loading_basis` (3.81 m, 92 rods) and `cycle.assembly_mass_tHM` (manual Appendix J.7).
- **`m.fuel_loadings(types=None)`** returns the loadings of every fuel type of the data file, or of the named types.
- **`L_extrapolated` and `L_extrap_efpd`,** two result keys that say whether the cycle length was extrapolated past the last depletion state and how far, in EFPD.
- **New checks and messages** for the loadings and their basis at load time, and for the argument of `fuel_loadings`.

**Changed**

- **The cycle length past the depletion window has no upper limit.**  Past two steps beyond the window, the remaining excess k-eff is carried down to the target at the steeper of the last step's slope and the linear-reactivity slope (manual Section 4.7).  A cycle length that reached the cap of version 2.1.0 (880.43 or 1271.74 EFPD) is now at least that value and differs from one loading to the next; the 560 and 764 reference loadings give 1081.68 and 1146.28 EFPD.
- **A and B state their Gd2O3 content,** 5.0 and 3.75 wt%, instead of `null`.
- **The identifier.**  The version part becomes `2.2.0`, and the `+data.` part changes on every core because the data files now hold the loadings.  A data file of version 2.1.0 still loads, as `.local`.

**Not changed**

- **Every other result.**  Every cycle length below the old cap, `shortfall`, and every other result of every problem are the same as in version 2.1.0, bit for bit on the same machine.

**Known limitations**

- An extrapolated cycle length overestimates the cycle length, more the further it reaches, and on the 560- and 764-assembly cores it orders loadings packed with fresh gadolinia fuel only coarsely (manual Section 4.7).
- All 92 rods of the loading basis are treated as full length; published 92-rod designs have 14 part-length rods.

## 2.1.0

A minor release.  It adds a library of fuel types and a way to choose the fresh fuel of a problem, and it moves no number of the default problem.  Full detail: `release-notes-2.1.0.md`, beside this file.

**Added**

- **A fuel-type library.**  Each of the three data files now holds 40 fuel types besides A and B: 4.2 to 4.9 wt% U-235 in steps of 0.1, each without gadolinia or with 2, 4, 6 or 8 wt% Gd2O3 in each of 12 gadolinia rods (manual Appendix J).
- **Descriptors on every fuel type.**  Every fuel-type record, A and B included, carries a `library` key and three descriptors: `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods`.  The values of A and B do not change.
- **A choice of fresh fuel types.**  Build the model with `ToyBWR(path, fresh_types=[...])` or `fresh_types="all"`, or add `--fresh-types` on the command line.  Each chosen type gets as many fresh candidates as the data file has fresh entries.  `m.fresh_types` gives the fresh types of any problem.
- **New checks and messages** for the descriptors, for the choice of fresh types and for fresh positions, with a hint when `"all"` is written in other letter case or inside a list.

**Changed**

- **The depletion window.**  A problem whose choice of fresh types holds at least one library type depletes over 11 steps instead of the data file's 7, whatever the data file's `cycle.n_steps` says.  Its cycle lengths are resolved up to a cap of 1271.74 EFPD instead of 880.43 EFPD, and its step-by-step results have 12 states instead of 8.  `m.n_steps` gives the window.  The default problem, and a choice of A and B only, keep 7 steps.
- **The identifier.**  Both parts change: the version part becomes `2.1.0`, and the `+data.` part changes on every core because the data files now hold the library.  A model built with a choice adds a selection part, `.types.<12 hex>`.

**Not changed**

- **The default problem is bit-identical to version 2.0.0.**  Without a choice of fresh types, every result on all three cores is the same as in version 2.0.0, bit for bit on the same machine.  Only the identifier differs.

**Known limitations**

- The library values are assumed: they come from a few scaling rules anchored on type A, and most coefficients are graded weak or assumed.
- The cold swing of every library type is assumed equal to that of A and B.
- Gadolinia has no price, and the cost is a relative index, not a market price.
- The library is not a continuation of A or B.
- The beginning-of-cycle k-inf of the gadolinia types is low (1.002 to 1.049).
- An optimizer written for the default problem must build its loadings from the problem's inventory or from `m.fresh_types` on a problem with a choice.
- There is no reference loading under a choice.
- Under `"all"`, loadings made from random keys all sit at the cap of 1271.74 EFPD, so their cycle lengths do not tell them apart.  Whatever generates the loadings must control the number of fresh bundles.
- Under A and B only, loadings made from random keys can also sit at the cap of 880.43 EFPD, most of all on the 560- and 764-assembly cores.  The same advice applies.
- A cycle length at the cap is not a lower bound: the true cycle length is at least 684.78 EFPD with the 7-step window and 1076.09 EFPD with the 11-step window, and can be below or above the cap.
- The fuel curves are used beyond the 0 to 40 GWd/t over which their accuracy is stated.
- A choice that holds a library type costs up to about 1.5 times as much to evaluate.
- The limitations of version 2.0.0 still apply.

## 2.0.0

The first release of the model as a package of its own, `toybwr`, with a corrected hot blade worth (0.22 Δk) and corrected control cells, which move numbers; see `release-notes-2.0.0.md`, beside this file.

## Before 2.0.0

The model was part of the GA code and had no release notes of its own; `release-notes-2.0.0.md` describes what changed from it.
