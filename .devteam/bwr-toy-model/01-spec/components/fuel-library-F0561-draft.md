---
id: SPEC-COMP-MC01-FUELLIB-F0561-DRAFT
type: component
author_role: architect
milestone: MC-01 (release 2.1.0)
version: 1
status: superseded
owner: team
inputs: ["D-0044 (T-MC01-2g)", findings/F-0561, findings/F-0564, "SPEC-COMP-MC01-FUELLIB (v1.3)", "SPEC-TECH-001 (v7.22)", "SPEC-BEH-001 (v5.7)", "toybwr/ (model.py decode, encode, reference_keys, __init__ inventory lines; checks.py check_fresh_types, as_pattern; cli.py; data/*.json counts; read only)"]
visible_to: [team-lead, architect, planner, engineer, test-engineer, qa-reviewer, writer, researcher, release-manager]
---

# Draft: the fresh cap in the random-key decoder (F-0561 option 0), and the F-0564 message

**Status: draft. Not in force until the customer's decision on F-0561 is recorded in `log/decisions.md`.** When it is recorded, the texts of sections 3 and 4 become SPEC-COMP-MC01-FUELLIB v1.4 and SPEC-TECH-001 v7.23, and the Liaison records the B-item wording of section 5 with the decision. If the customer picks option 1 or 2, section 7 says what changes.

## 1. What I was asked, and what I decided

F-0561: on a problem with two or more chosen fresh types, a random key vector decodes to a loading that is mostly fresh, because fresh candidates are most of the problem inventory (1260 of 1308 with `"all"` on the 240 core). The customer is choosing between:
- **(0, recommended)** cap the fresh candidates the decoder takes at F, the data file's fresh count;
- (1) one shared fresh pool split across the chosen types;
- (2) keep as built and document it.

This draft states option 0 completely (sections 3 to 6), gives the F-0564 message (section 3.6), proposes B-item wording (section 5) and describes options 1 and 2 (section 7). The option-0 rule needs no further customer choice. Option 1 does (F-0585, section 7.1).

## 2. Terms

- **F (the fresh cap):** the number of entries with batch `"fresh"` in the data file's own `inventory`: 30, 70 and 95 in the 240, 560 and 764 files. It is the same F that SPEC-COMP-MC01-FUELLIB 3.4 uses to size each chosen type's fresh candidates.
- **Capped decode:** the decode rule of 3.1 below: candidates are taken in key order, but a fresh candidate is skipped once F fresh candidates are taken.
- **Key order:** candidates sorted by key value, smallest first; equal keys in candidate-id order (a stable sort).

Proposed glossary entry (for the Writer): **Fresh cap:** the largest number of fresh bundles the random-key decoder puts in one loading: the data file's number of fresh candidates (30, 70 or 95). It only matters on a problem with two or more chosen fresh types.

## 3. Option 0: text for SPEC-COMP-MC01-FUELLIB v1.4

### 3.0 Change note (new first block of section 0)

Version 1.4 (dispatch D-00xx, cycle MC-01; customer decision #nn on F-0561, option 0). The random-key decoder takes at most F fresh candidates per loading (new section 3.4.1). `encode` refuses a pattern with more than F fresh candidates (E-E13). `fresh_types` given as `"all"` apart from letter case gets a "did you mean 'all'?" hint (F-0564; 3.3 table). No change to the inventory, `n_cand`, key length, the identifier, the data files or any result of the default problem or of a one-type choice. The behaviour spec changes in B-13.6 and B-13.8 (decision #nn). SPEC-TECH-001 v7.23 follows this note in 3.3, 4.2, 4.3, 5.6 and 16.3.

| Finding | Section | Change |
|---|---|---|
| F-0561 | 3.4.1 (new), 3.4 "What follows", 4, 7 | capped decode; `encode` refusal (E-E13); tests T-19 to T-24 |
| F-0564 | 3.3 (E-L18 table) | two rows: a str equal to `"all"` apart from case; a one-name list whose name is `"all"` apart from case and is not a defined type |

### 3.1 New section 3.4.1 "The fresh cap in the decoder (v1.4; F-0561, decision #nn)"

**Rule.** `decode(keys)` builds each loading as follows, row by row:
1. Sort the candidates by key, smallest first. Equal keys keep candidate-id order (stable sort, as in 2.0.0). Values outside [0, 1] are allowed, as before (E-E02).
2. Walk the sorted list. Take a burned candidate always. Take a fresh candidate (`cand_fresh` true) only if fewer than F fresh candidates are taken so far; otherwise skip it. A skipped candidate is not loaded, exactly like a candidate past the last position.
3. Stop when n_pos candidates are taken. The k-th taken candidate goes to the k-th position of the fixed centre-outward `order`, as in 2.0.0.

So a decoded loading holds at most F fresh bundles. Which fresh candidates are loaded is decided by their keys alone: the F (or fewer) fresh candidates with the smallest keys among those reached before n_pos are taken.

**It always fills the core.** The problem inventory holds F × k fresh candidates and every burned entry of the file. A capped loading can use up to F fresh plus every burned candidate, which is the file's own `n_cand`; E-L13 already requires that to be at least n_pos (78 ≥ 60, 182 ≥ 140, 247 ≥ 191). So step 3 always reaches n_pos, and every decoded loading has n_pos distinct candidates. On the shipped cores a capped loading holds between n_pos − (burned count) and F fresh bundles: 12 to 30, 28 to 70 and 39 to 95.

**What does not change.** `n_cand`, the key length, the problem inventory (3.4: F fresh candidates per chosen type, then the burned entries), the candidate ids, `cand_*`, `tp`, `types`, `fresh_types`, E-E01 and E-E02. Keys are still one value per candidate. Physics and evaluation are untouched; the cap acts only in `decode`.

**Where F comes from.** F is counted once at construction from the data file's `inventory` (entries with batch `"fresh"`), the same count 3.4 uses. It is not a new option and not a new data key. It is stored privately (`self._fresh_cap`); no public attribute is added (skipped: a GA developer can read it as the number of fresh candidates of the default problem, and the user guide gives the numbers; a public attribute can be added later as an additive change if a user asks).

**Default problem and one-type choices are unchanged, bit for bit.** On the default problem the inventory holds exactly F fresh candidates; with one chosen type it holds exactly F as well (3.4). With F or fewer fresh candidates in total, step 2 never skips, so the capped rule gives the 2.0.0 decode. To make the identity hold by construction, not only by argument, `decode` uses the 2.0.0 lines unchanged when the problem inventory holds F or fewer fresh candidates (`cand_fresh.sum() <= F`), and the capped lines otherwise. The regression lock (`_2.1.0`, default problem only) is therefore unchanged. A choice of two or more types, including `["A", "B"]` (60 fresh candidates on the 240 core), is capped.

**`encode(pattern)`, `evaluate_patterns`, `reference_keys` for a loading with more than F fresh bundles.** Such a loading exists only on a problem with two or more chosen types.

| Method | Outcome | Why |
|---|---|---|
| `encode(pattern)` | **refused**: `ToyBWRInputError` (E-E13), message below | `encode`'s contract is that `decode` maps its result back to the same pattern (its docstring, SPEC-TECH-001 3.3). No key vector decodes to a loading with more than F fresh bundles, so any result would break the contract silently. A message is better than a key vector that decodes to something else. |
| `evaluate_patterns(pat)`, `evaluate_loading(...)` | **accepted**, evaluated as today; not reachable by `decode` | The cap belongs to the random-key encoding, not to the problem. The problem still allows up to min(n_pos, k × F) fresh bundles (3.4, B-13.6), and an optimizer that builds loadings directly (by candidate id, or by fuel type and exposure) may use them. Refusing here would change the problem, which is option 1's ground, not option 0's. The fresh-fuel cost still prices every fresh bundle. |
| `reference_keys()` | **unchanged** | Under a choice it already raises (v1.3, F-0486). On the default problem the reference loading holds 24, 56 and 76 fresh bundles, at most F, and the cap is not applied there anyway. |

**E-E13 message** (after the E-E03 checks pass, so the pattern is valid):
`ToyBWR.encode(pattern) [bwr_toy_data.json]: pattern loads 31 fresh candidates; decode loads at most 30 (the data file's number of fresh candidates), so no key vector gives this loading; evaluate it with evaluate_patterns`

The two numbers are the pattern's fresh count and F. The check runs only when the problem inventory holds more than F fresh candidates, so no 2.0.0 or one-type call is checked differently.

**Round trip.** For any valid pattern with at most F fresh candidates, `decode(encode(p))` equals `p`. Reason: `encode` gives the pattern's candidates keys 0.01 to 0.5 in loading order and every other candidate a key from 0.6 to 0.99, so the first n_pos candidates in key order are exactly the pattern's, with at most F fresh, and step 2 never skips before n_pos.

**Implementation sketch (informative; the Engineer may write it differently if the results are equal).**
```python
order_ = np.argsort(keys, axis=1, kind="stable")                  # key order, ties by id
fr = self.cand_fresh[order_]
keep = ~fr | (np.cumsum(fr, axis=1) <= self._fresh_cap)           # skip fresh past the F-th
ranked = np.take_along_axis(order_, np.argsort(~keep, axis=1, kind="stable")[:, : self.n_pos], axis=1)
```
`np.argsort(~keep, kind="stable")` puts the kept candidates first, in key order, so its first n_pos entries are steps 2 and 3.

**Command line.** No option changes. `--random N` and `--keys FILE.csv` decode with the capped rule on a selected problem. So the F-0561 example `python -m toybwr --fresh-types E45G4,E46G4 --random 2` prints different numbers than the current build. The standard-output format is unchanged. Without `--fresh-types`, or with one type, every output byte is as now.

**Identifier and version.** No change. `MODEL_VERSION` stays `2.1.0` (not released; the capped decoder is part of 2.1.0). The selection part of the identifier names the set of types, which the cap does not change. The `_2.1.0` baseline is unchanged (it holds the default problem only). **Risk:** any result saved by a test or beta run on a selected problem with the current build carries the same identifier as a capped run of the same choice but came from the uncapped decoder. Such results are internal, but they must be discarded, not compared (section 8).

### 3.2 Change to 3.4 "What follows from the rule" (first bullet replaced)

Old: "With k selected types, a loading can hold up to min(n_pos, k × F) fresh assemblies, so a problem with two or more fresh types allows more fresh assemblies than the default problem (at most F). The fresh-fuel cost already prices this."

New: "With k selected types, a loading evaluated by candidate id or by fuel type and exposure can hold up to min(n_pos, k × F) fresh assemblies. A loading decoded from random keys holds at most F, the default problem's maximum (3.4.1, v1.4), so a random key vector gives a loading with a share of fresh fuel in the default problem's range, whatever the choice. The fresh-fuel cost prices every fresh assembly."

### 3.3 Change to 3.3, E-L18 table (F-0564)

Replace the row "a str other than "all"" by two rows, and add one row after "an unknown name":

| Case | Message |
|---|---|
| a str equal to `"all"` apart from letter case (`s.casefold() == "all"`, `s != "all"`), for example `"ALL"`, `"All"` | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types must be None, 'all' or a list of fuel-type names; got 'ALL' (did you mean 'all'?)` |
| any other str other than `"all"` | unchanged: `...; got 'E45G4' (put one name in a list: ['E45G4'])` |
| a list or tuple of exactly one name that is not a defined fuel type and equals `"all"` apart from letter case (this is what `--fresh-types ALL` passes) | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?` |
| the same, where the name is exactly `"all"` (Python only: `["all"]`) | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'all' is not a fuel type of this data file; give 'all' on its own, not in a list` |

Notes:
- The test is made only when the name is not a defined fuel type, so a user data file that defines a type called `All` can still choose it.
- A longer list holding such a name (`["E45G4", "ALL"]`) keeps the unknown-name message with the full list of defined types: "all" cannot be combined with names, so the hint would mislead.
- On the command line, `--fresh-types ALL` (or ` All `, spaces stripped) passes `["ALL"]`, so it prints `error: ToyBWRInputError: ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?`, exit 2. No CLI-only rule is added: the model's check knows the defined types and the CLI does not. The CLI check order of 3.5 is unchanged (empty name, then `--reference`, then E-L18).
- No list hint and no 42-name list in these three messages.

### 3.4 Change to section 7 (test hooks): new rows

| Hook | Item | Check | Side |
|---|---|---|---|
| T-19 | B-13.6 | **cap holds**: on each core, for `fresh_types=["E45G4", "E46G4"]` and `"all"`, decode 300 random key vectors (`default_rng(19240)`, `19560`, `19764`, shape (300, n_cand)) plus the edge rows below; every loading holds at most F fresh candidates (30, 70, 95), n_pos distinct ids, and at least n_pos − burned fresh. Edge rows: all keys equal (ties: candidates in id order, so the first F fresh ids, then burned ids in order); every fresh key below every burned key (exactly F fresh); every burned key below every fresh key (no cap effect); keys outside [0, 1] | M |
| T-20 | B-13.6 | **capped decode is the rule of 3.4.1**: on each core for `"all"`, for 50 random rows, the result equals a plain Python reference implementation of steps 1 to 3 (a loop, written in the test) | M |
| T-21 | B-13.6 | **round trip**: on each core for `["E45G4", "E46G4"]` and `"all"`, for 50 loadings with at most F fresh (built from `decode` of random keys, and some built by hand with exactly F fresh and with n_pos − burned fresh), `decode(encode(p))` equals `p` | M |
| T-22 | B-13.8 | **E-E13**: on the 240 core with `["E45G4", "E46G4"]`, a valid pattern with F + 1 fresh candidates gives the E-E13 message exactly, as a `ValueError`; the same pattern is accepted by `evaluate_patterns`; on the default problem and with one type, `encode` of every pattern the T-21 generator makes raises nothing | M |
| T-23 | B-13.4, B-13.6 | **identity**: on each core, `decode` on the default problem and on `fresh_types=["E45G4"]` returns arrays equal (`np.array_equal`, same dtype) to the 2.0.0 rule (`argsort(stable)[:, :n_pos]` placed by `order`) for the 300 rows of T-19; the `_2.1.0` lock still passes unchanged (T-6) | M |
| T-24 | B-13.8 | **F-0564**: the three new E-L18 messages exactly (`"ALL"`, `"All"` as str; `["ALL"]`; `["all"]`); `["E45G4", "ALL"]` keeps the unknown-name message; a copied data file with a type named `All` accepts `["All"]`; CLI `--fresh-types ALL --random 1` prints the `error:` line of 3.3, exit 2 | M; G for `python -m ssga.bwr_toy` |

T-16 (CLI) keeps passing: its `--fresh-types E45G4 --random 2` is a one-type choice, so its output does not change.

### 3.5 Change to section 5 (what the build changes)

| File | Change |
|---|---|
| `toybwr/model.py` | `__init__`: store `self._fresh_cap` (F). `decode`: capped lines when `cand_fresh.sum() > F`, 2.0.0 lines otherwise; docstring states the rule. `encode`: E-E13 after `as_pattern`; docstring states the refusal |
| `toybwr/checks.py` | `check_fresh_types`: the F-0564 rows of 3.3 |
| `toybwr/cli.py` | no change (module docstring may say that random keys on a choice are capped; optional) |

## 4. Option 0: text for SPEC-TECH-001 v7.23

**4.0 Change note** (new first block of section 0): "Version 7.23 (dispatch D-00xx, cycle MC-01, decision #nn on F-0561, option 0). Follows SPEC-COMP-MC01-FUELLIB v1.4 (its section 0 holds the Engineer actions). The decoder takes at most F fresh candidates (16.3, 3.3); `encode` refuses a pattern with more (E-E13, 4.3); E-L18 gains the F-0564 hint (4.2). No interface name, data value, identifier rule or default-problem result changes." Then a table with the rows 3.3, 4.2, 4.3, 5.6, 16.3, each "Basis: F-0561 (decision #nn) / F-0564; FUELLIB 3.3, 3.4.1".

**4.1 Section 3.3, `decode(keys)` row**, Returns column: "(P, n_pos) int candidate ids. From 2.1.0: at most F fresh candidates per loading, F = the data file's fresh count (16.3); on the default problem and with one chosen type this is the 2.0.0 rule".
**`encode(pattern)` row**, Returns column: "(n_cand,) float keys; from 2.1.0 `ToyBWRInputError` (E-E13) if the pattern loads more than F fresh candidates".

**4.2 Section 4.2, E-L18 row**, Exception message example column, append: "; `"ALL"` → `...; got 'ALL' (did you mean 'all'?)`; `["ALL"]` → `...: fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?` (FUELLIB 3.3, F-0564)".

**4.3 Section 4.3, new row after E-E12:**

| Rule | Where | Check | Exception message example |
|---|---|---|---|
| E-E13 (v7.23) | `encode(pattern)` on a problem whose inventory holds more than F fresh candidates | the pattern loads at most F fresh candidates; runs after E-E03; not run on the default problem or with one chosen type | `ToyBWR.encode(pattern) [bwr_toy_data.json]: pattern loads 31 fresh candidates; decode loads at most 30 (the data file's number of fresh candidates), so no key vector gives this loading; evaluate it with evaluate_patterns` |

The "Context form" paragraph's range "E-E01 to E-E07" is unchanged (E-E13 follows the same form, as E-E12 does).

**4.4 Section 5.6, row 5 (`2.1.0`)**, change column: after "`fresh_types` (argument and attribute)," insert "the fresh cap in `decode` and E-E13 (decision #nn),". Compared-with column unchanged ("`2.0.0`, bit-identical"): the cap cannot bind on the default problem.

**4.5 Section 16.3, new paragraph at the end:** "**The fresh cap in the decoder (v7.23; F-0561, decision #nn).** `decode` takes candidates in key order (stable, ties by id), skips a fresh candidate once F are taken, and stops at n_pos; the k-th taken goes to the k-th position of `order`. So a decoded loading holds at most F fresh bundles. F + the burned count is the file's `n_cand` ≥ n_pos (E-L13), so every loading is full. `n_cand`, key length and the inventory are unchanged. With F or fewer fresh candidates in the inventory (the default problem, any one-type choice) `decode` runs the 2.0.0 lines, bit for bit. `encode` refuses a pattern with more than F fresh (E-E13); `evaluate_patterns` and `evaluate_loading` accept it. Details: SPEC-COMP-MC01-FUELLIB 3.4.1."

**4.6 Section 1.3 (terms), new entry:** "**Fresh cap (v7.23):** F, the data file's number of fresh candidates; the most fresh bundles `decode` loads (16.3)."

## 5. Proposed behaviour-spec wording (for the Liaison to record with the decision; I do not edit SPEC-BEH-001)

**B-13.6**, insert after "...several chosen types together allow more fresh bundles than the default problem.":
"*(decision #nn, F-0561)* When I decode random keys, the model loads at most as many fresh bundles as the data file has fresh candidates in all (30, 70 and 95): it takes candidates in order of their keys, skips a fresh candidate once that many are taken, and fills the rest of the core with burned fuel. So random keys give loadings with a share of fresh fuel like the default problem's, whatever I choose. The number of candidates and the length of a key vector do not change. Loadings with more fresh bundles than that can still be evaluated by candidate id or by fuel type and exposure, but no key vector gives them, so the encoder refuses them with a message. On the default problem and with one chosen type, decoding is unchanged."

**B-13.8 item 1**, replace "a single name not in a list (the message shows how to write it);" by: "a single name not in a list (the message shows how to write it); *(F-0564)* "all" written in other letter case, such as "ALL" (the message asks whether I meant "all"), in Python or on the command line;"

**B-13.8, new item 4:** "*(decision #nn, F-0561)* encoding, on a problem with a choice, a loading with more fresh bundles than the decoder can give (B-13.6)."

**B-13.4:** no wording change needed; it already promises the default problem bit for bit. B-1.2, B-3.9 and B-13.7: unchanged.

## 6. Engineer actions, and the doc places that change

**Engineer actions** (one line each; after the decision is recorded):
1. `toybwr/model.py` `__init__`: set `self._fresh_cap = sum(1 for a in d["inventory"] if a["batch"] == "fresh")` (the file's inventory, before the selection replaces `inv`).
2. `toybwr/model.py` `decode`: after `as_keys`, if `self.cand_fresh.sum() <= self._fresh_cap` run the existing two lines unchanged; else the capped lines (3.1 sketch). Docstring: the rule of 3.4.1 in plain words, and that it is the 2.0.0 rule on the default problem and with one type.
3. `toybwr/model.py` `encode`: after `as_pattern`, if `self.cand_fresh.sum() > self._fresh_cap` and `self.cand_fresh[pattern].sum() > self._fresh_cap`, raise `ToyBWRInputError` with the E-E13 text (context `self._ctx("encode(pattern)")`). Docstring "Raises" line.
4. `toybwr/checks.py` `check_fresh_types`: the F-0564 rows of 3.3 (the str branch tests `casefold()` before the list hint; the list branch, for a one-element list whose name is not defined and whose `casefold()` is `"all"`, gives the hint before the unknown-name message). Docstring update.
5. Tests T-19 to T-24 (3.4) with the Test Engineer's plan.
6. Build note: reuse rung 3 (numpy `argsort`, `cumsum`, `take_along_axis`) for the cap; rung 2 for the messages (`_fail`, `_ctx`).
7. No change to: data files, `version.py`, `cli.py` (apart from an optional docstring line), the baselines, `ssga/*.py`.

**Doc places that change** (Writer; I have not read the docs, so the section numbers are those given in F-0561, F-0564 and the dispatch, and the Writer should confirm each):
- User guide 2.1 (choosing fresh types): one sentence on the fresh cap of random keys.
- User guide 2.2 (what a choice does to the candidates): after "several chosen types together allow more fresh assemblies than the default problem", add that random keys load at most F (30, 70, 95), and that more fresh bundles are reachable only by candidate id or by fuel type and exposure.
- User guide 3.1 (random keys for continuous-space optimizers): the decode rule with the cap, ties by candidate id, and the `encode` refusal.
- User guide 4.2 (command line `--random`, `--keys`): on a choice of two or more types, decoded loadings hold at most F fresh bundles.
- User guide 8 (and the message lists in 2.5 and 7.4 that F-0564 names): the E-E13 message and the two F-0564 messages.
- Manual 8.x, wherever decoding is described: the cap and why (F-0561).
- Programmer's manual, decoding section: the regenerated listings of `decode`, `encode` and `check_fresh_types`, cross-referenced to B-13.6 and B-13.8.
- Appendix H.8: the decode description (cap, tie rule, identity on the default problem).
- Release notes and changelog for 2.1.0: the cap, E-E13, the F-0564 hint.
- Glossary: "Fresh cap" (section 2).

The Table 7 `L_efpd` cap sentence (T-MC01-6d) does not depend on this draft.

## 7. The other options

### 7.1 Option 1: one shared fresh pool split across the chosen types

Option 1 changes the problem inventory, not the decoder. SPEC-COMP-MC01-FUELLIB 3.4 step 1 would become: F fresh candidates in all, shared among the k chosen types, instead of F per type. So `n_cand` would be the file's own (78, 182, 247) for every choice, and the key length would no longer depend on the choice. One-type choices and the default problem would be unchanged. `decode` and `encode` would stay as built; no E-E13; `evaluate_patterns` would see at most F fresh candidates on every path, so the problem itself would allow at most F fresh bundles (B-13.6's "several chosen types together allow more fresh bundles" would be withdrawn, and 3.4's option (c), rejected in v1, would return). The rule cannot be stated without a further customer choice: **when k does not divide F, and above all when k > F** (`"all"` is 42 types against F = 30 on the 240 core), some types get fewer candidates or none, so a chosen type might not be loadable at all, or the split would favour types by name order. I raised this as **F-0585** (`owner: customer`) with options. The identifier would not change; T-7 to T-9 and T-16's expected `n_cand` values would change; the F-0564 text of 3.3 would be the same.

### 7.2 Option 2: keep as built and document it

No rule changes, no code change for F-0561, and F-0564 goes to the backlog (its triage says so). The only spec change is one sentence, added as a new last bullet of SPEC-COMP-MC01-FUELLIB 3.4 "What follows from the rule" (the dispatch says 3.3; the consequences of the inventory rule are listed in 3.4, so I place it there; it fits equally after 3.3's "Other attributes under a selection"):

"*(v1.4, F-0561, decision #nn)* The decoder does not limit fresh bundles. With two or more chosen types, fresh candidates are most of the inventory, so a random key vector decodes to a loading that is mostly fresh (for example 57 to 59 of 60 positions with `"all"` on the 240 core), often at the longest cycle the model reports; the user guide warns about this and advises seeding a search with loadings built from the problem."

The Writer then adds the warning to user guide 2.2, 3.1 and 4.2, as F-0561's Expected section asks.

## 8. Risks

- **Results saved before the change** on a selected problem carry the same identifier as capped results of the same choice (the identifier does not change; 2.1.0 is not released). Any such results from tests or beta runs must be discarded. I recommend the Team Lead state this in the dispatch that starts the build.
- **The cap will often bind.** Without the cap, on the 240 core with two types the expected fresh count among the first 60 of 108 candidates is 60 × 60 / 108 ≈ 33, above F = 30; with `"all"` nearly every candidate is fresh. So I expect most random loadings on a multi-type choice to hold exactly F fresh bundles, placed mostly toward the core centre (fresh candidates fill the early, central positions of `order`). Random populations would then be less varied in fresh count than on the default problem (19 to 24 of 60 in F-0561's table). Option 0 removes the saturation F-0561 reports, but I have not measured whether it does so far enough. I raised **F-0586** (calc-notebook, team) to measure it before the docs describe the effect.

## 9. Findings raised

- **F-0585** (spec-gap-behaviour, `owner: customer`, minor): option 1 needs a rule for how F fresh candidates are split among k chosen types when k does not divide F or k > F. Only relevant if the customer picks option 1.
- **F-0586** (calc-notebook, team, minor): measure, in a calculation notebook, the fresh-count and `L_efpd` distributions of random-key loadings under the capped decoder, on the three cores, for one type, two types and `"all"`, against the default problem.
