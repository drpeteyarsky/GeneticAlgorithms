---
id: SPEC-COMP-MC02-EXTRAP
type: component
author_role: architect
milestone: MC-02 (release 2.2.0)
version: 1.3
status: approved
owner: team
inputs: ["D-0050 (T-MC02-2, Part 2; Notes section 2, the proceed rule)", log/feedback/FB-0003.md, findings/F-0780, findings/F-0781, "log/decisions.md rows 24 to 33 (#26, #29, #33)", "SPEC-BEH-001 (v5.8)", "SPEC-TECH-001 (v7.23)", "SPEC-COMP-MC01-FUELLIB (v1.5)", "SPEC-COMP-M4.12-FINAL (3, 4)", "SPEC-COMP-M4.4-STAMP (7.1)", "SPEC-COMP-M4.1-LOCK (3, 4)", build/calcs/CALC-019-depletion-window-prototype.ipynb, build/calcs/CALC-021-proto-extrapolation.ipynb, "toybwr/ and tests/ at b1a28ca (read only; run from a scratch export)", "docs/bwr-toy/ and docs/glossary.md at b1a28ca (read only)", "v1.1: D-0051 (Notes section 1; T-MC02-2b, T-MC02-3 items A and B)", "D-0052 (T-MC02-2b items E and F)", findings/F-0782, findings/F-0784, findings/F-0792, "build/notes/T-MC02-3.md (CALC-021 (c) tables, guard)", "repository at b2be786 (read only)", "v1.2: D-0053 (T-MC02-2c; Notes section 1)", "D-0054 (T-MC02-2c items A to D; Notes sections 1 and 2)", findings/F-0800, findings/F-0811, findings/F-0857, findings/F-0860, "build/notes/T-MC02-3.md (final, after T-MC02-3e)", "build/calcs/CALC-021-cycle-extrapolation.ipynb (cells 33, 35, 37)", "docs/ at repository commit 433a6d5 (read only: manual 4.7, 12.4, H.9 and J.1, user guide 5.1 and 15.4, release notes 2.2.0)", "v1.3: D-0055 (T-MC02-2d)", findings/F-0873, "repository commit D2 3ab1fdf (read only: user guide 15.4; git log --stat 433a6d5..3ab1fdf)"]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, writer, liaison, release-manager]
---

# Component note: the uncapped cycle-length extrapolation (release 2.2.0)

## 0. Change note

Version 1.3 (dispatch D-0055, task T-MC02-2d, cycle MC-02, 2026-12-09). Text only. No rule, key, value or test row changes. It adds the second docs commit, D2, to the commit list.

| Section | Change | Basis |
|---|---|---|
| 3.7 | D2 `3ab1fdf` follows D in both tables and in the 5.6 step 6 paragraph: D and D2 are the docs commits; D2 is from D-0055 and touches `docs/` only | D-0055 T-MC02-2d; F-0811 |
| 14 | F-0873 closed on my confirmation against the user guide at D2 | D-0055 T-MC02-2d |

SPEC-TECH-001 v7.27 (5.6) carries the same commit list.

Version 1.2 (dispatch D-0053 and D-0054, task T-MC02-2c, cycle MC-02, 2026-12-09). Text only. No rule, key, value or test row changes. It records the Team Lead's rulings on F-0857 (D-0053), F-0811 and F-0860 (D-0054), and names the command in each statement of the CLI change (F-0800).

| Section | Change | Basis |
|---|---|---|
| 3.5 | Each CLI statement names its command: `--random 5 --seed 0` changes only the 764 core's row 4; `--reference` on the 560 and 764 cores prints the new reference lengths. The baselines' CLI texts are the `--random 5 --seed 0` texts | D-0054 item C; F-0800 |
| 3.7 | The commits in order, L, X, K, S, M, S2, D, with what each touches; S2 is the listings commit; the tag `2.2.0` goes on M `576c314`, the last code commit, made locally by the Release Manager and pushed by the customer | D-0054 items A and B, Notes 1; F-0811, F-0860 |
| 4 | The CLI row names the commands | D-0054 item C; F-0800 |
| 11 | The F-0857 ruling replaces the open sentence on `"all"`; "coarsely" is said for the 560 and 764 cores | D-0053 item 1, Notes 1; F-0857 |
| 12 | The relayed text stays as the record of what was sent; a dated "Final figures" bullet below it replaces the accuracy bullet's prototype figures | D-0053 item 1, Notes 1; F-0857 |
| 14 | F-0857 closed on my confirmation; F-0873 raised | D-0053 item 2 |

The findings this version handles: F-0800 and F-0811 (`fixed-pending-confirmation`, spec part), F-0857 (closed), F-0860 (recorded; closed by the Engineer in T-MC02-3e). SPEC-COMP-MC02-LOADINGS v1.2 (3.6) and SPEC-TECH-001 v7.26 (5.6, 17.3) carry the same tag and commit text.

Version 1.1 (dispatch D-0051 and D-0052, task T-MC02-2b, cycle MC-02, 2026-12-09). It records the Team Lead's ruling on F-0782 (D-0051, Notes section 1): **R4 stands**, built exactly as section 3.2 states; item 3 of the D-0050 proceed rule (Spearman ≥ 0.9 on each core) is replaced by the measured limits and a guard. No rule, key, value or test behaviour changes. The one test-row wording change (T-12b′, section 7) brings the text into line with the test already built at X (F-0792).

| Section | Change | Basis |
|---|---|---|
| 0, 3.4 | The ruling: R4 stands; item 3 replaced by the measured ranking (CALC-021 (c)) and the guard; the guard passed at X | D-0051 Notes 1; F-0782 |
| 3.5 | F-0784 recorded as corrected (only the 764 CLI text changes, row 4) | D-0051 Notes 4; F-0784 |
| 3.7 | The 5.6 step 6 gate cites D-0051 | D-0051 T-MC02-2b item 1 |
| 7 | T-12b′: the "at least state S's exposure" bound applies to rows flagged `L_extrapolated` | D-0052 item E; F-0792 |
| 8 (c) | Adds the `["A", "B"]` set, the R4 / R0 Spearman columns and the guard | D-0051 T-MC02-3 items A and B |
| 9 | The risk is accepted with documented limits | D-0051 Notes 1 |
| 11 | The accuracy passage rests on the CALC-021 (c) cells; the `"all"` example has no cell there (F-0857) | D-0051 T-MC02-6; F-0857 |
| 12 | Drops "The team lead may still adjust the slope rule before the build" | D-0051 T-MC02-2b item 1 |
| 14 | Findings, with their state | D-0052 item F |

The loadings findings of the same run (F-0790, F-0791, F-0854, F-0855, text only) are in SPEC-COMP-MC02-LOADINGS v1.1; none touches this note.

Version 1 (dispatch D-0050, task T-MC02-2, cycle MC-02, 2026-12-09). First version. Authority: decision #33 (FB-0003): the cap removed, the LRM-slope fallback, the extrapolation flagged and sized in the results, numbers moving only where today's cap is reached. Evidence: the rule prototype CALC-021-proto (`build/calcs/CALC-021-proto-extrapolation.ipynb`).

**Status under the proceed rule (D-0050 Notes, section 2), as written in v1; superseded by the ruling in 3.4 (v1.1).** The chosen rule (R4, section 3.2) meets items 1 and 2 on every loading tested. Item 3 (Spearman ≥ 0.9 on each core) holds on the 240 core (0.978) and fails on the 560 (0.779) and 764 (0.886) cores; no rule tested meets it there (section 3.4). I raise F-0782 for the Team Lead, who decides before commit X whether the rule changes or the limits go to the customer. Nothing else in this note waits on that ruling; if the Team Lead changes the rule, only sections 3.2, 3.4 and the accuracy paragraph of section 11 change.

## 1. What this note is

It fixes, for the Engineer (commit X), the Test Engineer and the Writer, how `ToyBWR._cycle_length` treats a loading that is still at or above `k_target` at the last depletion state, the two result keys that report it, what does not move, the version and lock steps, the tests that change, and the interface of CALC-021. It does not touch the loadings (SPEC-COMP-MC02-LOADINGS), which land first, in commit L.

## 2. Terms

| Term | Meaning here |
|---|---|
| S | the problem's `n_steps` (7, or 11 on a choice with a library type; SPEC-TECH-001 3.2) |
| Ex[−1] | the last state's core-average exposure, S · dE (GWd/t) |
| k_last, k_prev | hot all-rods-out k-eff at states S and S − 1 |
| "end" case | k_last ≥ `k_target`: the cycle ends past the window (`_cycle_length`'s case `"end"`) |
| old cap | Ex[−1] + 2 · dE, in EFPD (S + 2) · dE · EFPD per GWd/t: 880.43 (S = 7) or 1271.74 (S = 11) |
| capped row | an "end" row whose 2.1.0 distance d = (k_last − k_target) / −min((k_last − k_prev)/dE, −1e-4) is at least 2 · dE, so 2.1.0 returned the old cap |
| LRM slope | `cycle.linear_slope_dk_per_GWd_t` (`self.lin_slope`), 0.008 per GWd/t in the shipped files |
| resolved length | the model's own cycle length with the window forced longer (`n_steps` set after construction, as T-20 and CALC-019 do) |

## 3. Decisions

### 3.1 Where the change sits (item 1)

Only the `"end"` branch of `ToyBWR._cycle_length` changes. The `"mid"` branch (interpolation between two states) and the `"none"` branch (back-extrapolation from the peak with the LRM slope) are the 2.1.0 lines, unchanged. `_cycle_length` keeps its signature (`keff` in, L in GWd/t out) and stays unchecked on the hot path (SPEC-TECH-001 4.5).

### 3.2 The rule, exactly (items 1 and 2)

For the rows r of the `"end"` case, in `toybwr/model.py`, the two 2.1.0 lines

```python
                slope = np.minimum((keff[r, -1] - keff[r, -2]) / self.dE, -1e-4)
                L[r] = Ex[-1] + np.minimum((keff[r, -1] - self.k_target) / -slope, 2 * self.dE)
```

become

```python
                slope = np.minimum((keff[r, -1] - keff[r, -2]) / self.dE, -1e-4)   # 2.1.0, unchanged
                d = (keff[r, -1] - self.k_target) / -slope                         # 2.1.0 distance past the last state
                # past the old cap (Ex[-1] + 2 dE): the rest of the excess, at the steeper of the
                # last step's slope and the LRM slope (SPEC-COMP-MC02-EXTRAP 3.2)
                past = 2 * self.dE + np.maximum(keff[r, -1] - self.k_target + 2 * self.dE * slope, 0.0) \
                    / np.maximum(-slope, self.lin_slope)
                L[r] = Ex[-1] + np.where(d >= 2 * self.dE, past, d)
```

In words: follow the 2.1.0 line (the last step's slope, floored at −1e-4 per GWd/t) up to the old cap; if k-eff is still above `k_target` there, extrapolate the remaining excess, k_cap − k_target with k_cap = k_last − 2 · dE · a and a = −slope, at the steeper of a and the LRM slope. There is no upper limit.

**"Clearly negative" (item 2).** The last step's slope counts as clearly negative when its decline a is at least the LRM slope. Then the two segments are one line: L = Ex[−1] + d, the 2.1.0 extrapolation without the cap. Otherwise (a flat, rising or gently falling last step, typically gadolinia not yet burned out) the part past the old cap uses the LRM slope. The fallback applies only past the old cap; below it nothing changes.

**Why this rule** (CALC-021-proto, Conclusions 3): it is the only rule tested that keeps every non-capped row byte-identical, never returns less than the old cap, leaves no row tied at the old cap, is continuous at the cap and in the slope (both branches give d at a = LRM slope), and bounds the sensitivity of L to k-eff past the cap by 1/LRM slope (so the B-8.2 batch-dependence ceiling of 0.1 EFPD still holds: 1e-5 in k moves L by at most 1e-5 / 0.008 · 39.13 ≈ 0.05 EFPD). The literal removal of the cap (R1) overshoots by up to tens of thousands of EFPD where the slope sits at the −1e-4 floor and breaks that bound. A one-segment LRM fallback floored at the cap (R3) ranks about the same but leaves rows tied at the old cap, which defeats decision #33.

**Properties, each shown in CALC-021-proto and proved by CALC-021 (section 8):**
1. *Below the cap, byte-identical.* Where d < 2 · dE, `np.where` returns d, and `Ex[-1] + d` is the 2.1.0 value bit for bit (2.1.0's `np.minimum(d, 2 * dE)` returned d itself). `slope` and `d` are computed by the 2.1.0 expressions in the 2.1.0 order.
2. *Never below the cap where 2.1.0 reached it.* Where d ≥ 2 · dE, `past` = 2 · dE + (a non-negative term), so L ≥ Ex[−1] + 2 · dE. The `np.maximum(..., 0.0)` guards the case where rounding makes the excess at the cap a negative ulp.
3. *Finite and positive.* The divisor is at least the LRM slope (> 0 by E-L09), and the numerator is finite.
4. *Ordered.* At a fixed slope, L increases with k_last; across slopes it is continuous.

### 3.3 The capped set (item 3)

The capped set of a 2.1.0 result is computed from its `keff` alone, with the 2.1.0 expressions in the 2.1.0 order:

```python
last = keff[:, -1]
slope = np.minimum((last - keff[:, -2]) / dE, -1e-4)
capped = (last >= k_target) & ((last - k_target) / -slope >= 2 * dE)
```

It is exact because the 2.1.0 code made the same floating-point decision: `np.minimum(d, 2 * dE)` returns 2 · dE exactly when d ≥ 2 · dE, and d is the same bits here. The alternative, "`L_efpd` equals the cap bit for bit", is not exact in principle: a row with d one ulp below 2 · dE could still round to the cap in `(Ex[-1] + d) * efpd_per_gwdt`. On every stored case of `_2.1.0` the two sets agree (c560_base row 0; c764_base rows 0 and 1; CALC-021-proto), and proof 2 reports both. The permanent lock test (section 6.4) and proof 2 use the recomputation.

### 3.4 Evidence and the proceed rule (item 9)

CALC-021-proto, at b1a28ca from a scratch export, compares five rules on the stored `_2.1.0` results, the live baseline loadings and 100 random key vectors per core and case (`default_rng(20261209)`), resolved with the window forced to 25 steps (every loading resolves; states 0 to S bit-identical to the short run). The three numbers of the proceed rule for R4, pooled over the baseline loadings, the default problem and `["A", "B"]`:

| Core | Item 1: non-capped rows byte-identical | Item 2: capped rows finite and ≥ old cap | Item 3: Spearman over the extrapolated rows | 2.1.0 (R0) for comparison |
|---|---|---|---|---|
| 240 | yes, 204 of 221 rows | yes, 17 rows, none tied | **0.978** (79 rows) pass | 0.974 |
| 560 | yes, 112 of 211 rows | yes, 99 rows, none tied | **0.779** (128 rows) fail | 0.728 |
| 764 | yes, 93 of 211 rows | yes, 118 rows, none tied | **0.886** (170 rows) fail | 0.806 |

Item 1 also holds end to end: with the rule and the keys patched into a copy, every output of every case equals the stock model's bit for bit except `L_efpd`, which changes on exactly the capped rows, to the rule's value.

On the default problem (baseline plus random loadings) the ranking is 0.989 (560) and 0.960 (764); the 240 default problem has one extrapolated loading. The pooled value fails because of the `["A", "B"]` random loadings, which hold nearly every position fresh, are nearly all capped, and sit in a narrow band of resolved lengths: on them no rule ranks well (R4 0.595 and 0.500; best tested, R3, 0.701 and 0.490). The window does not hold the information: most capped loadings still have fresh gadolinia burning at the last state, so k-eff turns over after the window. F-0782 gives the Team Lead the options.

**The Team Lead's ruling (v1.1; D-0051, Notes section 1, on F-0782): option (a).** R4 stands as 3.2 states it. Item 3 was the Team Lead's internal quality gate, not a customer acceptance criterion; decision #33's reading asks for no ties, the LRM-slope fallback, the flag and distance, numbers moving only where the old cap is reached, and documented accuracy limits, and R4 meets each. Option (b), R3, brings back ties at the old cap. Option (c), a longer window, is customer-owned and is recorded as F-0853 (not blocking). Item 3 is replaced by:
1. **Measured limits.** CALC-021 (c) measures the ranking on the default problem, `["E45G4", "E46G4"]` and `["A", "B"]`, with 2.1.0's (R0) beside R4's (section 8), and the docs state them (section 11).
2. **The guard** (checked after X, before K). The Engineer stops if (a) on the 560 or 764 core the default problem (reference, regression and 300 random loadings) gives a Spearman below 0.90 over its extrapolated rows, or (b) on any core and set with at least 10 extrapolated rows R4's Spearman is more than 0.02 below R0's. A Spearman below 0.9 on `["A", "B"]` or `"all"` is expected and is not a stop.

**Result at X (build note T-MC02-3, CALC-021 (c)): the guard passed.** Spearman over the extrapolated rows, R4 against R0:

| Core | Default problem | `["E45G4", "E46G4"]` | `["A", "B"]` |
|---|---|---|---|
| 240 | 1.000 / 1.000 (3 rows) | no extrapolated row | 0.969 / 0.967 (216 rows) |
| 560 | **0.970** / 0.968 (67 rows) | 1.000 / 1.000 (7 rows) | 0.692 / 0.373 (306 rows) |
| 764 | **0.962** / 0.952 (197 rows) | 0.980 / 0.980 (29 rows) | 0.526 / 0.355 (307 rows) |

R4 is never below R0. The `["A", "B"]` values below 0.9 on 560 and 764 are expected (not a stop).

### 3.5 Result keys (item 4)

Two keys, added to every result dict of `evaluate_patterns` and `evaluate_loading`, computed in `ToyBWR._cycle` right after `L = self._cycle_length(keff)`:

| Key | dtype, shape | Meaning | Value on "mid" and "none" rows |
|---|---|---|---|
| `L_extrapolated` | bool (P,) | True when the cycle length was extrapolated past the last depletion state: `keff[:, -1] >= self.k_target` (the "end" case) | False |
| `L_extrap_efpd` | float (P,) | how far past the last state the cycle length reaches, EFPD: `np.where(ext, (L - S * self.dE) * self.efpd_per_gwdt, 0.0)` with `ext` the flag and S the problem's `n_steps` | 0.0 |

```python
        ext = keff[:, -1] >= self.k_target
        ...  # in the returned dict, after E_target:
                    L_extrapolated=ext,
                    L_extrap_efpd=np.where(ext, (L - S * self.dE) * self.efpd_per_gwdt, 0.0))
```

(`S = self.n_steps` is the local `_cycle` already sets for the window. `S * self.dE` equals `_cycle_length`'s `Ex[-1]` bit for bit; CALC-021-proto checks the key against this definition on every case.) The flag marks every extrapolated row, below and past the old cap; it does not separately mark rows that used the LRM fallback: that is a property of the rule, derivable from `keff` (section 3.3 and a < LRM slope), and no use case asks for it (lean). An "end" row with k_last exactly `k_target` has the flag True and distance 0.0. The distance is the extrapolated distance in EFPD; in steps it is `L_extrap_efpd / (dE · EFPD per GWd/t)`, which the docs state rather than a third key.

**No CLI change.** The table's columns stay as they are; no use case needs the flag on the command line. The CLI text moves only where `L_efpd` moves. *(v1.2, F-0800: each statement names its command.)* On the shipped files:
- `--random 5 --seed 0` changes one line, the 764 core's row 4 (880.4 → 890.5 EFPD). The 240 and 560 texts **of that command** do not change (CALC-021-proto; proof 2).
- `--reference` on the 560 and 764 cores prints the new reference lengths, 1081.7 and 1146.3 EFPD in place of 880.4 (row 0; the reference loadings are capped rows, B-14.7). The 240 reference (717.4 EFPD) does not change.

The CLI texts stored in the baselines, which proof 2 (6.2 item 5), the permanent test (6.4 (d)) and test row X-11 compare, are the `--random 5 --seed 0` texts. F-0780's triage expected the 560 text to change too; F-0784 corrects that (v1.1: corrected by the Team Lead in D-0051, in F-0780 and the task texts; the build confirms it, proof 2).

### 3.6 What does not move, and why (item 5)

| Output | Moves? | Why |
|---|---|---|
| `L_efpd` | only on capped rows | section 3.2, property 1 |
| `shortfall` | no | It is max(0, target − `L_efpd`). Every "end" row has L ≥ Ex[−1] = S · dE: 684.78 EFPD at S = 7 (1076.09 at S = 11), already past `target_EFPD` 620, so `shortfall` is 0 before and after. In general it could move only if the old cap were below the target, which no shipped file allows (E-L15 keeps S at the file's 7 or at 11) |
| `E_target` | no | `_exposure_at_target` interpolates the state exposures at the target exposure (15.84 GWd/t), not at the cycle length; it never reads L. Its docstring's "extrapolated with the last step if the target lies past the last state" refers to the target exposure past the window (17.5 GWd/t is the last state at S = 7, so it never happens on the shipped files) and needs no change |
| `n_lim`, `R`, `pbpr`, `rpf_max`, `sdm`, `k_stuck`, `cost`, `n_fresh`, `violations`, `cv`, state arrays, `p_haling`, `rpf_boc`, diagnostics | no | none reads L (`_cycle` uses L for `L_efpd` and `shortfall` only) |

Downstream: in the model nothing else reads L. In the GA code, objectives built on `L_efpd` move for capped loadings (for example `ssga/reference_ga.py`, `f_eoc = L_efpd / 620`, and the CPGA, AFGA, SpecPGA and BWR benchmark scripts that read `L_efpd`); the `ssga.bwr_toy` problems BWR-cost and BWR-margin read `shortfall`, so their numbers do not move. No `ssga` file changes.

### 3.7 Version and lock (item 6, with LOADINGS 6)

| Commit | What | `MODEL_VERSION` | Lock |
|---|---|---|---|
| L | loadings: code, data (both folders), version, `RELEASED_DATA_SHA256`, loadings tests; proof 1 kept under `build/logs/T-MC02-3/proof-1/` | `2.2.0-dev.1` (internal) | stops by design: no `_2.2.0-dev.1` baseline (STAMP 7.1 rule 5 message) |
| X | the rule (3.2), the two keys (3.5), docstrings, the cap tests rewritten (section 7), the lock limits of the new keys (section 6.3) | `2.2.0` | stops by design: `_2.2.0` not yet present |
| K | `_2.2.0` generated from a clean checkout of X with `--commit`, compared (proof 2, CALC-021 (a)); the lock switch; the permanent test (6.4) | `2.2.0` (unchanged) | passes against `_2.2.0` |
| S | listings pinned to X (programmer's manual) | unchanged | — |
| M | *(v1.2; T-MC02-3c, F-0854)* the molar-mass source comment in `toybwr/checks.py` (lines 491–492) | unchanged | passes |
| S2 | *(v1.2; F-0860)* listings pinned to M (programmer's manual) | unchanged | — |
| D | *(v1.2; T-MC02-8a)* the 2.2.0 docs, release notes and changelog | unchanged | — |
| D2 | *(v1.3; T-MC02-8a2, D-0055)* the docs fix round: user guide, manual (Markdown and PDF), programmer's manual PDF, glossary, release notes | unchanged | — |

*(v1.2; D-0054, F-0811 and F-0860.)* **The commits, in order** (branch history from b1a28ca):

| Order | Commit | Touches |
|---|---|---|
| 1 | L `51388a4` | `toybwr/` (code, `data/`, `tests/`), `ssga/data/`, `tests/` |
| 2 | X `56387cb` | `toybwr/` (code, `tests/`) |
| 3 | K `0aa00f4` | `toybwr/tests/` only (the `_2.2.0` lock pair and the permanent test): the lock switch |
| 4 | S `b2be786` | `docs/bwr-toy/programmers-manual/` only: listings pinned to X |
| 5 | M `576c314` | `toybwr/checks.py` only (a comment): **the last code commit** |
| 6 | S2 `dbd59c3` | `docs/bwr-toy/programmers-manual/` only: listings pinned to M |
| 7 | D (`433a6d5` as made in T-MC02-8a) | `docs/` only |
| 8 | D2 `3ab1fdf` *(v1.3; T-MC02-8a2, D-0055)*, parent D | `docs/` only |

S2 exists because a commit cannot pin its own hash: the listings quote the comment that M changes, and `make_listings.py` pins a full commit hash, which is known only after M is made. So the listings follow M in their own commit, as S followed X and K. S, S2, D and D2 change neither `toybwr/` nor `tests/` (v1.3: D and D2 are the docs commits; D2 from D-0055).

Nothing between b1a28ca and M is released on its own; L, X, K and S are internal steps. **The tag `2.2.0` goes on M `576c314`, the last code commit** (v1.2, D-0054 ruling on F-0811; v1 and v1.1 named K). K stays the lock switch: the commit at which `_2.2.0` is added and the lock passes. K is not the tag commit, because M changes `toybwr/` after it, and the manual's listings are pinned to M ("exact for version 2.2.0 (commit `576c314`)"). This follows both precedents: in 2.0.0 the lock switch was commit B (`4871a68`) and the tag went on a later commit T (SPEC-COMP-M4.12-FINAL v1.3, 4; SPEC-TECH-001 5.6 step 4); in 2.1.0 the tag went on its code commit and the docs commits came after it. The Release Manager makes the tag locally, annotated, in T-MC02-8b, after the customer's MX5 sign-off; this environment cannot push tags, so the customer pushes it from his clone with the commands the manifest gives (D-0054). The release is commit `576c314` whether or not the tag is pushed. `-dev.1` at L is the 5.5 pre-release form: L moves no number but changes the data hash, and a distinct identifier keeps a result scored at L from being taken for a 2.2.0 result.

**SPEC-TECH-001 5.5, new row** (written in v7.24): *A customer-approved number-moving change inside a MINOR maintenance release* (decision #33): needs the customer's decision in `log/decisions.md`; its own baseline (`_2.2.0`); a B-8.6 before/after report (CALC-021 (b)); and a proof that only the stated set moved (CALC-021 (a)). Results outside the stated set stay bit-identical, so the release stays MINOR.

**SPEC-TECH-001 5.6, step 6** (written in v7.24): `2.2.0` (released, MINOR): loadings (no number moves) and the uncapped extrapolation (`L_efpd` moves on capped rows only); baseline `_2.2.0`; report CALC-021; compared with `2.1.0`; gate: decisions #31 to #33, proofs 1 and 2, the Team Lead's ruling on F-0782 (D-0051, Notes section 1: R4 with measured limits and the guard; v1.1). *(v1.2; written in v7.26)* The row lists the commits L, X, K, S, M, S2 and D as above *(v1.3; written in v7.27: and D2 after D; D and D2 are the docs commits, D2 from D-0055)* and puts the tag `2.2.0` on M `576c314` (D-0054; F-0811, F-0860).

### 3.8 The B-8.6 report and what it says to the customer

CALC-021 (b) is the report (section 8). Its plain-words summary for the Liaison's one-page note (B-8.7): which loadings moved (only those still critical two steps past the window), by how much, that `shortfall` and every other output did not move, how rankings of the moved loadings changed (they no longer tie), and the accuracy limits of section 11.

## 4. Interface summary (2.2.0, additive except `L_efpd` on capped rows)

| Name | Kind | Change |
|---|---|---|
| `L_efpd` | result key | uncapped on "end" rows past the old cap (3.2) |
| `L_extrapolated` | result key, bool (P,) | new |
| `L_extrap_efpd` | result key, float (P,) | new |
| `ToyBWR._cycle_length` | internal | "end" branch and docstring |
| CLI | — | no change of form. `--random 5 --seed 0`: only the 764 core's row 4 moves (880.4 to 890.5 EFPD); the 240 and 560 texts of that command do not change. `--reference`: the 560 and 764 cores print the new reference lengths (1081.7 and 1146.3 EFPD in place of 880.4); the 240 reference does not change (3.5; v1.2, F-0800) |

## 5. What the build changes (commit X)

1. `toybwr/model.py`: the `"end"` branch of 3.2; `_cycle_length`'s docstring (replace "at most two extra steps ... the cap is (n_steps + 2) * dE" with the two-segment rule and "no upper limit"); the flag and distance in `_cycle` and its returned dict (3.5).
2. `toybwr/tests/lock_limits.py`: `TOLERANCES` `"L_extrap_efpd": 1e-3, "L_extrapolated": 0`; `B82_CEILING` `"L_extrap_efpd": 0.1, "L_extrapolated": 0.0` (REPRODUCIBILITY_LIMITS follows). Without these, the lock's `tolerance()` raises KeyError on `_2.2.0` and `test_batch_dependence` fails (CALC-021-proto, suites on the patched copy).
3. The tests of section 7. `MODEL_VERSION` "2.2.0" (`version.py`), with its comment.
4. No data, CLI, `ssga` or generator change. `tests/make_bwr_regression_baseline.py` stores every result key, so `_2.2.0` holds the two new keys with no edit.

## 6. Proofs and the permanent test

### 6.1 Proof 1 (commit L): see SPEC-COMP-MC02-LOADINGS 6.
### 6.2 Proof 2 (commit K, CALC-021 (a))
`_2.2.0` (generated at X) against the proof-1 candidate and `_2.1.0`, element by element: (1) every array other than `L_efpd` byte-identical; (2) the rows where `L_efpd` differs equal the capped set of 3.3 computed from the stored `keff`, case by case, and also equal "`L_efpd` equals the cap" (both reported); (3) each changed value equals `(Ex[-1] + past) * efpd_per_gwdt` recomputed from the stored `keff` bit for bit; (4) the new keys are absent from `_2.1.0` and equal their definition (3.5) from the stored `keff` and `L_efpd`; (5) the CLI texts differ only in the lines whose `L_efpd` moved, and only in that column. Selection identity at X: on all three cores, the default problem, `["A", "B"]`, one library-only choice and `"all"`, reference and seeded random keys: every output byte-identical to L except `L_efpd` on capped rows and the two new keys.
### 6.3 Lock limits: section 5 item 2.
### 6.4 The permanent test (replaces D-0049's "byte-identical arrays")
A model-side test, `toybwr/tests/test_regression.py` (or a new `test_extrapolation.py`): for every case of `_2.2.0` and `_2.1.0`, (a) every array key of `_2.1.0` other than `L_efpd` is byte-identical in `_2.2.0`; (b) `L_efpd` is byte-identical on every row outside the capped set (3.3, from `_2.1.0`'s `keff`), and on the capped set equals the rule recomputed from `keff`; (c) `L_extrapolated` and `L_extrap_efpd` are in `_2.2.0` only and match their definitions; (d) the CLI texts differ only in lines whose `L_efpd` moved. The `_2.1.0` tests keep passing or skip as FUELLIB section 7 designed (the hash half of T-6 skips unless the version is 2.1.0; T-16 compares with `_2.1.0` and changes, section 7).

## 7. Tests that lock the cap today, and their new rows (item 7)

From the patched suites of CALC-021-proto (the rule and keys patched in, no test edited): 12 model-side and 5 GA-side failures. Each changes in commit X, except the lock readers, which are switched in K.

| Test | Why it fails at X | New row (commit) |
|---|---|---|
| `test_fuel_library.py::test_t12b_physics_on_all_with_the_longer_window` [240, 560, 764] | asserts `L_efpd` ≤ the cap (13 steps) | T-12b′ (v1.1, F-0792): on `"all"`, `L_efpd` finite; every row flagged `L_extrapolated` has `L_efpd` at least state S's exposure (1076.09 EFPD at S = 11); and every such row capped by 3.3 has `L_efpd` at least (S + 2)·dE·EFPD (X) |
| `test_fuel_library.py::test_t23_cap_value` | asserts every `"all"` random loading is at 1271.74 | T-23′: on `"all"` random keys, every `L_efpd` finite, ≥ 1271.74, flagged `L_extrapolated`, `L_extrap_efpd` > 0, and not all equal (at least 90 distinct values of 100) (X) |
| `test_fuel_library.py::test_t16_cli_without_option_matches_baseline` | compares the three CLI texts with `_2.1.0` | reads the baseline of the running version (STAMP 7.1), as `test_cli.py` does (X); passes from K |
| `test_cycle.py::test_diagnostics_cost_nothing_else` | asserts the exact key set `V0_KEYS` + diagnostics | the key set adds `L_extrapolated`, `L_extrap_efpd` (X) |
| `test_batch_dependence.py::test_in_batch_within_b82_ceiling` [built, reversed] | a B-8.2 ceiling for every result key | section 5 item 2 (X) |
| `test_cli.py::test_random_table_equals_version_baseline[764]`, `test_regression.py::test_case_bit_identical` [c560_base, c764_base], `::test_cli_text_bit_identical[c764]` | `_2.1.0` while the running version has no baseline: by design these stop at L and X with the rule-5 message; at the prototype's 2.1.0 version they fail on the moved numbers | pass from K against `_2.2.0` |
| GA side: `tests/test_bwr_toy_regression.py` (c560_base, c764_base, c764 CLI), `tests/test_bwr_toy_adapter.py::test_cli_equivalence` [both 764 paths] | the same lock against `_2.1.0`; the adapter test compares the 764 CLI text with the baseline's | pass from K (the adapter test reads the running version's baseline; if it names `_2.1.0`, it changes in X like T-16) |

New rows (X): one per new behaviour, in section 10.

## 8. CALC-021 (`build/calcs/CALC-021-cycle-extrapolation.ipynb`; Engineer, after K; template C13) (item 8)

Inputs: `_2.1.0`, the proof-1 candidate, `_2.2.0`, a worktree of b1a28ca and the code at X. Sections:
- **(a) Proof 2** (6.2), and the selection-identity check at X.
- **(b) B-8.6 report**, items 1 to 4 and 7 (SPEC-TECH-001 7.7): change and versions; reference loading per core (old / new / difference, all outputs: only `L_efpd` moves, on 560 and 764); the regression loadings and 300 random loadings per core (`default_rng(3240)`, `3560`, `3764`): largest and median change per output (zero except `L_efpd`), feasibility changes (none, `cv` does not move), 620-EFPD crossings (none, 3.6); rank agreement: Kendall tau and top-10% overlap of BWR-cost and BWR-margin (unchanged: they read `shortfall`), and of the reference GA fitness on the CALC-002 population (it reads `L_efpd`; report the change). Item 5 (core maps): not applicable, no power or rod output moves (one line). Item 6 (solver): not applicable, no solver change (one line). Item 7: results of 2.1.0 and 2.2.0 are not mixed; the identifier tells them apart. Plus the plain-words summary for B-8.7 (3.8).
- **(c) Accuracy limits.** Per core, on the reference, regression and 300 random loadings of the default problem and of `["E45G4", "E46G4"]`: the extrapolated length against the resolved length (window forced to 25 steps); error by band of extrapolated distance (0–1, 1–2, 2–3, 3–4, 4–6, > 6 steps); Spearman over the extrapolated rows; the share of capped rows that used the fallback; causes (unburned gadolinia at the last state, effective decline rate against the last step and the LRM slope, nodal exposure at the resolved end against the 40 GWd/t range of the curves). Reuse the prototype's functions.
  - *(v1.1, D-0051 T-MC02-3 item A)* **A third set, `["A", "B"]`,** with the same 300 random key vectors per core as the other sets.
  - *(v1.1)* **R4 / R0 Spearman columns:** for every core and set, the Spearman over the extrapolated rows for R4 (the build) and for the 2.1.0 lengths (R0, from `_2.1.0` or the proof-1 candidate) on the same rows, side by side, with their difference. The docs' ranking claims rest on these cells.
  - *(v1.1, D-0051 T-MC02-3 item B)* **The guard,** checked and recorded with a verdict: stop after X, before K, if the default problem on 560 or 764 gives a Spearman below 0.90, or if on any core and set with at least 10 extrapolated rows R4 is more than 0.02 below R0. A Spearman below 0.9 on `["A", "B"]` or `"all"` is reported, not a stop.

## 9. Riskiest assumption

That a ranking which is good on the default problem but coarse on loadings packed with fresh gadolinia fuel is useful enough to the optimizer. CALC-021-proto measured it; F-0782 put it to the Team Lead; section 11 states it to the consumer.

**v1.1: the risk is accepted with documented limits** (D-0051, Notes section 1). CALC-021 (c) measured it at X (3.4): Spearman 0.970 (560) and 0.962 (764) on the default problem, 0.692 and 0.526 on `["A", "B"]`, and R4 never below 2.1.0. The guard passed. The docs state the limits (section 11). A longer window, the only route to better ordering of gadolinia-heavy loadings, is customer-owned and recorded as F-0853 (later option, not blocking).

## 10. Test hooks (item 12)

| Row | Behaviour | Check | Commit |
|---|---|---|---|
| X-1 | below the old cap, byte-identical (constraint 2, MC-02) | default problem of each core against `_2.1.0`: every non-capped row of every array byte-identical (6.4) | K |
| X-2 | `["A", "B"]`, a library-only choice, `"all"`: identical to L except capped `L_efpd` and the new keys | selection identity of 6.2 | X (CALC-021 (a)) |
| X-3 | past the cap, the two-segment rule | synthetic `keff` rows: a ≥ LRM slope gives `Ex[-1] + d` exactly; a < LRM slope gives `Ex[-1] + 2 dE + (k_cap − kt)/lin`; k_cap = kt gives the old cap exactly; a rising last step (a = 1e-4) gives a finite value | X |
| X-4 | never below the old cap; finite | every capped row of the 300-loading sets ≥ old cap, finite | X |
| X-5 | continuity | a = LRM slope (to the ulp) gives equal values on both branches; L increases with k_last at fixed slope | X |
| X-6 | `L_extrapolated` | True exactly on rows with `keff[:, -1] >= k_target`; False on mid and none rows | X |
| X-7 | `L_extrap_efpd` | equals `(L_efpd − S·dE·EFPD)` on flagged rows (to 1e-9 EFPD) and 0.0 elsewhere; ≥ 0 | X |
| X-8 | dtype and shape | bool (P,), float64 (P,), for P = 1 and P > 1, both entry points | X |
| X-9 | shortfall unchanged | equal to 2.1.0's on every row of the 300-loading sets | X |
| X-10 | T-12b′, T-23′ | section 7 | X |
| X-11 | the CLI text | only the 764 row 4 differs from `_2.1.0` | K |
| X-12 | the permanent test | 6.4 | K |

## 11. For the Writer (item 10)

Every place below quotes the cap, the tie or "two extra steps". Each must now say: a cycle still critical at the last state is extrapolated with no upper limit; up to two steps past the window with the last step's slope as before; beyond that with the steeper of the last step's slope and the LRM slope (0.008 Δk per GWd/t); results flag it (`L_extrapolated`) and say how far (`L_extrap_efpd`); and the accuracy limits from CALC-021 (c). Numbers below the old cap are unchanged.

| Place (at b1a28ca) | Now says | Must say |
|---|---|---|
| Manual 4.7 (line 211) | the cap of two steps | the rule above; the old cap now only marks where the LRM fallback starts |
| Manual Table 7 (line 500), 12.4 (lines 1026–1027), Appendix B table (line 1143) | reference results with 880.4 EFPD at the cap (560, 764) | the 2.2.0 values from CALC-021 (b) (560 reference row 0; 764 rows 0 and 1), marked extrapolated |
| Manual Appendix H (lines 1493, 1549) | version history; the cap | a 2.2.0 entry: loadings and the uncapped extrapolation |
| Manual Appendix I glossary (line 1594), J (line 1702) | the cap in "depletion window"; the cap under `"all"` | the extrapolation; `"all"` lengths are distinct and flagged |
| User guide window table and notes (lines 184–200, 313, 432, 1386–1388, 1786) | the cap per window; `L_efpd` row; "every cycle length is at the cap" | the two new keys in the result table; the "at the cap" notes replaced by the accuracy limits |
| `docs/glossary.md` "Depletion window" (line 36) | the cap | as the manual's glossary |
| Programmer's manual Eq. 10 (lines 279–285, 562) and Appendix B `_cycle_length` (lines 988–1020) | the capped formula | the two-segment formula (3.2), listings pinned to X |
| Release notes 2.1.0 (lines 11, 59–61), CHANGELOG (lines 18, 34–36) | the cap | unchanged (history); new 2.2.0 notes state what moved |
| `docs/bwr-toy/manual/variants.json` (2 hits), `variants_560.json` (1), `variants_764.json` (1) | the cap | as the manual |
| Presentation README and narration ("at least 880 EFPD") | the cap | the extrapolation, or the 2.2.0 values |

**Where the accuracy limits go:** the manual's 4.7 (one paragraph and the CALC-021 (c) table by distance band) and the user guide's `L_efpd` note (one paragraph). Plain words: the extrapolation is linear in k-eff against exposure; past the window it knows nothing about gadolinia still to burn out, power-shape changes or the k-inf curves' stated range (40 GWd/t); it overestimates, more the further it reaches; it ranks loadings of the default problem well and, on the 560 and 764 cores, loadings packed with fresh gadolinia fuel coarsely (v1.2: core scope, F-0857).

*(v1.1, D-0051)* Every number in the passage comes from a CALC-021 (c) cell (build note T-MC02-3):
- **Error by distance band** (default problem, all three cores, median error in EFPD): +14 (0 to 1 step), +92 (1 to 2), +187 (2 to 3), +300 (3 to 4), +370 (4 to 6). On `["A", "B"]` the 6-steps-and-more band gives +406.
- **Ranking** (Spearman over the extrapolated rows, R4 with 2.1.0 beside it): the table in 3.4. Default problem 0.970 (560) and 0.962 (764). `["A", "B"]` 0.692 (560) and 0.526 (764): "coarse" holds there. On the 240 core `["A", "B"]` ranks at 0.969, so the passage says "coarsely" for the 560 and 764 cores, not for every core.
- **`"all"`** has no cell in CALC-021 (c) (its sets are the default problem, `["E45G4", "E46G4"]` and `["A", "B"]`). *(v1.2)* **The Team Lead's ruling on F-0857: option (a)** (D-0053, Notes section 1):
  - `"all"` is described in words only, with no ranking number: a choice of all fuel types also gives loadings packed with fresh gadolinia fuel, like random keys with A and B, so a similar coarse ordering should be expected on the larger cores; the final calculation did not measure it. No prototype value (0.887, 0.370, 0.302, "0.3 to 0.9") is cited anywhere.
  - "Coarsely" is said for the 560 and 764 cores only; on the 240 core `["A", "B"]` ranks at 0.969.
  - No ranking is cited from a cell with fewer than 10 extrapolated rows (the guard's threshold): not the 240 default problem (3 rows; the docs may say that few default loadings reach past the window), not 560 `["E45G4", "E46G4"]` (7 rows).
  - Each band number names its pooling ("default problem, all three cores", or the `["A", "B"]` all-cores "6 steps and more" band); no table or sentence mixes poolings.
- **Advice:** a flagged, far-reaching length means "very reactive"; it is not a predicted cycle length.

## 12. For the consumer (item 11; the Liaison relays this section)

> **Uncapped cycle length in toybwr 2.2.0 (no rename; two new result keys)**
>
> - `L_efpd` (float, EFPD, shape (P,)) is no longer capped. When hot k-eff is still at or above 1.0 at the last depletion state, the model extrapolates: up to two steps past the window with the last step's slope, exactly as in 2.1.0; beyond that with the steeper of the last step's slope and the model's linear-reactivity slope (0.008 Δk per GWd/t). There is no upper limit, so loadings that used to tie at 880.43 EFPD (1271.74 EFPD on a choice with a library type) now get distinct lengths. Every loading below the old cap gets exactly the 2.1.0 number, bit for bit.
> - New key `L_extrapolated` (bool, shape (P,)): True when the cycle length was extrapolated past the last depletion state.
> - New key `L_extrap_efpd` (float, EFPD, shape (P,)): how far past the last state the cycle length reaches; 0.0 when not extrapolated. In steps: divide by 97.83 EFPD (one 2.5 GWd/t step).
> - `shortfall` does not change: every extrapolated loading is already past the 620 EFPD target. So the new spread shows only in objectives that use `L_efpd`, not in ones that use `shortfall`.
> - Accuracy (prototype numbers; CALC-021 gives the final ones): within one step past the window the extrapolated length is close to the length found by depleting further (median error about +8 EFPD); within two steps, about +70 EFPD. Beyond the old cap it overestimates, by about +150 EFPD at 2 to 3 steps out up to about +400 EFPD at 6 or more, because fresh gadolinia still burning at the end of the window makes k-eff turn over later and faster than any straight line from the window predicts. It ranks loadings of the default A/B problem well (rank correlation 0.96 to 0.99 against fully depleted lengths) but ranks loadings packed with fresh gadolinia fuel (for example random keys with A and B chosen, or `"all"`) only coarsely (0.3 to 0.9). Treat a large `L_extrap_efpd` as "very reactive", not as a predicted cycle length; if your optimizer needs better ordering there, depleting further (a longer window) is the accurate route.

The text above is the record of what was relayed (v1); it is not changed. Its accuracy bullet holds prototype figures, and the bullet below replaces them.

- **Final figures (CALC-021 (c); D-0053), 2026-12-09.** These replace the accuracy bullet's prototype figures above. Error by distance past the last state, default problem, all three cores (median error; cell 35): +14 EFPD (0 to 1 step), +92 (1 to 2), +187 (2 to 3), +300 (3 to 4), +370 (4 to 6). For random keys with A and B, all three cores, 6 steps and more: +406 EFPD. Ranking (Spearman over the extrapolated rows; cell 33), default problem: 0.970 on the 560 core and 0.962 on the 764 core (2.1.0: 0.968 and 0.952). Random keys with A and B: 0.692 (560) and 0.526 (764), the coarse ordering (2.1.0: 0.373 and 0.355); 0.969 on the 240 core. `"all"`: not measured in the final calculation; it gives loadings packed with fresh gadolinia fuel like random keys with A and B, so a similar coarse ordering should be expected on the 560 and 764 cores.

## 13. Reuse ladder, per piece

| Piece | Rung |
|---|---|
| The rule | edit of the existing `"end"` branch; reuses `lin_slope`, already read and checked (E-L09) |
| The keys | two lines in `_cycle`, from values it already has |
| Lock limits | new entries in the existing dicts |
| Proofs, report | the FINAL 3 comparison and the SPEC-TECH-001 7.7 report, reused; the prototype's functions reused in CALC-021 |
| Tests | existing tests rewritten in place (T-12b, T-23, T-16, the key set); new rows beside them |

## 14. Findings raised

| Id | Type | Owner | Summary | State (v1.2) |
|---|---|---|---|---|
| F-0782 | design-concern | team (Team Lead) | Proceed rule item 3 fails on the 560 and 764 cores for every rule tested; options | closed: ruled in D-0051 (R4, measured limits, guard); the guard passed at X (3.4) |
| F-0784 | docs-gap, polish | team | F-0780's triage says the 560 CLI text changes; only the 764 text does | closed: corrected in D-0051 and F-0780 |
| F-0792 | spec-gap-technical, polish | team | T-12b′'s "at least state S's exposure" bound holds only for flagged rows | fixed-pending-confirmation (section 7; the Engineer confirms, T-MC02-3c) |
| F-0857 | docs-gap, minor | team | The "coarse" ranking claim for `"all"` has no CALC-021 (c) cell, and `["A", "B"]` ranks at 0.969 on the 240 core | v1.2: closed. Ruled in D-0053 (option (a)); recorded in 11 and 12; confirmed against the docs at commit `433a6d5` and the build note (T-MC02-2c) |
| F-0873 | docs-gap, polish | team | *(v1.2)* User guide 15.4's heading says loadings are "ordered coarsely under `"all"` or A and B only", with no core scope and as a measured fact for `"all"`; its body is correct | v1.3: closed. Fixed by the Writer (T-MC02-6b); confirmed against the user guide at D2 `3ab1fdf` (T-MC02-2d): the heading now scopes the claim to the larger cores and drops `"all"`; the guide has no contents list |
| F-0853 | new-scope (Team Lead) | customer | A longer window for far-reaching extrapolations (option (c) of F-0782) | escalated, not blocking (MX5) |
