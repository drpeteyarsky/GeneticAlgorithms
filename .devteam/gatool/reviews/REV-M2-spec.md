---
id: REV-M2-spec
type: review
author_role: qa-reviewer
milestone: M2
version: 3
status: draft
owner: team
inputs: [BRIEF-001, DECISIONS (decision log, #1 to #14), SPEC-REV3-DELTA v4, SPEC-BEH-001 v4, SPEC-TECH-001 v4, REV-M2-spec v2, F-0003, F-0009, F-0014, F-0015, F-0025, F-0026, F-0050, F-0051, F-0054, NOTE-TOYBWR-220 (toybwr 2.2.0 interface as the toybwr thread reports it; spec final, code not landed)]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison]
---
# QA review REV-M2-spec of the three M2 documents (spec revision 3 delta, behaviour, technical), version 3
Verdict: pass with fixes

## Summary (first person)
This is my review of the Architect's version 4 of `01-spec/spec-rev3-delta.md`, `01-spec/behaviour.md` and `01-spec/technical.md` (dispatch D-0004). I checked five things: each of decisions #8 to #14 against the log, in all three documents; that nothing new enters the delta without a source; that the toybwr 2.2.0 names are marked provisional; that the [F-0050] box gives the options of F-0050; and that the old gene is pinned (F-0054). The Liaison added the toybwr 2.2.0 interface note (NOTE-TOYBWR-220), and I used its final values where they differ from the documents.

What I found:
- Decisions #8, #9, #10, #12 and #14 are written in as Pete gave them, in all three documents.
- Decisions #11 and #13 are written in, except one point. The question Pete approved says "loadings from toybwr data with GA-config override". All three documents make `[fuel.<type>]` fill only what the data file lacks, and refuse a different value (E12 (b)). The delta's table for Pete states this reading, but does not mark it as a change to what he approved. **F-0073, major, owner customer.**
- The old gene is pinned (F-0054): pass.
- The 2.2.0 names are marked *provisional* everywhere: pass. But the toybwr thread now says its spec is final, with no renames. The flag is `L_extrapolated`, `L_efpd` has no cap, and A and B's `gd2o3_wt_pct` is fixed. So the provisional marks and the two "if 2.2.0 gives one" branches can be settled. The note also gives the extrapolation's accuracy, which the documents do not yet state. **F-0074, minor.**
- The note says `fuel_loadings` raises on a 2.1.0-format data file. Technical rules R5 and R15 call it whenever the method exists, and resolve loadings on every run. So under toybwr 2.2.0, a 2.1.0-format data file fails every run, even `ref`, and the table route of R15 is never reached. **F-0075, minor.**
- The [F-0050] box gives the finding's three options and its recommendation. One wording difference: the box's option 2 runs the old-gene cells "on each of the three cores", but F-0050 says "the 240-core matrix". The box's version is the one that agrees with the finding's own count of 60 seeds and 2 hours. Two smaller points: E17, a new refusal, is not in the table of what Pete is asked; and rows B-3.19 to B-3.26 have no *(rev 3)* mark although they rest only on the delta. **F-0076, minor.**

F-0073 is the only major finding I raised. F-0050 and F-0051 (major, escalated to Pete) are open, as planned.

## Spec compliance

### Decisions #8 to #14, against the log

The log's words are quoted verbatim. "Δ" is the delta, "B-" the behaviour layer, "R" and "§" the technical layer.

| # | Log: question as put; Pete's words (verbatim) | Delta v4 | Behaviour v4 | Technical v4 | Result |
|---|---|---|---|---|---|
| 8 | "F-0009: ties in the never-silent fresh step break as the snap (cheaper, then data-file order), exact equality"; "2. This sounds reasonable to me, approved as recommended." | Δ3.4 (spec 6.4) items 5 and 6 [D8]: cheaper, then earlier in data-file order; "exactly equal, with no tolerance". Also applied to the loading snap (the dispatch asked for this). Section 1, spec item 8, quotes Pete. | B-3.24 [D8] | R10 (key: squared scaled distance, cost, data-file index; exact); §3.10; test 9b | pass |
| 9 | "F-0014: allow a resume after the code changed; each run file records its code version"; "3. Yes" | Δ7.1 (spec 8.4) item 8 [D9]: not refused, no warning, each run file records the version and commit. Spec item 9. | B-3.34 [D9] | §7.3 item 5; test 11 | pass |
| 10 | "F-0015: summary reports the last command's wall time, labelled, plus total compute time"; "4. Yes" | Δ7.1 item 7 [D10]: "labelled 'wall time of the last command'", plus the sum of `time_s`. Spec item 10. | B-4.3 [D10] | §3.6 (`wall_time_last_command_s`, `compute_time_s`); test 11 | pass |
| 11 | "Rather than dropping descriptors can we clarify descriptors?" and "Perhaps we need an input when we call these libraries that calculates these U and Gd values as the assembly loading ... that way the snapping will be the assembly design that gives the closest masses." | Option 1 is gone. Δ3.3 (spec 6.3) item 1 [D11, D13]: descriptors are read and recorded, never dropped, and set no gene. Spec item 11 quotes Pete in full context. | B-3.22 | R3 ("nothing is ever dropped"); alternative 10 records the decline | pass |
| 12 | Pete's question: "can we just invoke the linear reactivity assumption to extrapolate?" Resulting change: "Explained (cap is cycle length, not bundle burnup). Pending: card ..." | Section 0 item 4, Section 9 heading and source line; settled by #14 | B-3.38, B-4.7 tags | §6 heading | pass (no text of its own; #14 carries it) |
| 13 | "CP fresh genes become assembly U-235 and Gd2O3 loadings (kg/m), library-wide scale, loadings from toybwr data with GA-config override, one-type problems keep their genes, identical loadings warn; cpga/specpga presets keep the old gene"; "OK, let's do Option A" | kg/m: Δ6.3 item 2. Library-wide scale: Δ6.4 item 3. Snap to the closest loadings: item 5. One type keeps its genes: items 8 and 13. Identical loadings warn: item 7 (W6; E12 (c) retired). Presets keep the old gene: items 1 and 10, and Table 11 (Δ3.8). **GA-config override: Δ6.3 item 3 and Table 13 say instead "fills what the data file lacks and never silently replaces it"; a different value is E12 (b).** | B-2.8, B-2.10, B-3.23 to B-3.26, B-3.35, B-3.36, B-5.12, B-5.25. B-2.8 and B-3.23 have the same fill-only reading. | R4 ("never replaces it"), R5 to R7, R9, R13, R14; alternative 13 states the reading and names F-0055 | pass, except the override: **F-0073** |
| 14 | "if the reactor remains supercritical at the end of the depletion steps, a linear extrapolation is used to estimate the cycle energy so that we have differentiation in the fitness evaluation ..."; card closed on "Flag, and ask for extrapolation" | Δ9.1 [D14]: toybwr extrapolates when still supercritical at the last state; the cycle length is used unchanged. Δ9.3: `efpd_extrapolated` per design. Δ9.4: counts and marks. Spec item 12 quotes Pete verbatim. | B-3.38, B-4.7, B-6.5 | §6 items 2 to 4; §3.3; §8 step 2; test 14 | pass. Settling its branches: F-0074 |

**Quotations.** I compared every quotation of Pete in delta Section 1 (spec items 8 to 12), Δ3.0 and Δ3.3 item 2 with the log, word for word. All are verbatim. Two harmless differences: the list numbers "2." to "4." that start Pete's answers are dropped, and in item 11 the double space after "something)." is single. The ellipsis in item 11 joins two parts of the same message.

### Nothing new without a source
I read every numbered item of delta v4 Sections 0 to 11 against its section's source line.
- Every new or changed rule traces to D6 to D14, an AC, an OQ reading approved by D7, a finding, README §4 or the toybwr proposal. This includes `cp.fresh_gene` (F-0050), W6 (D13), the one-type rules (D13 and F-0003's triage), the never-silent step's "values differ" candidate rule (D8 with W6), Δ11 item 4's seed count (F-0053), and the negative-loading error (E12 (e)).
- One exception: **E17** (the old gene refused with a selection; Δ3.4 item 10, Δ3.7). It is a new refusal in the customer-owned error table. Its reason is written in item 10, and technical alternative 15 gives it in full, but no decision or finding asks for it. It is also not in the table of what Pete is asked. It is listed only in Section 0 item 10. See F-0076.
- The fill-only reading of the override (F-0073) is sourced to rev 2 Section 6 and to "the dispatch". It is not sourced to D13, which it narrows.

### Provisional names
`u235_kg_per_m`, `gd2o3_kg_per_m`, `ToyBWR.fuel_loadings` and toybwr's extrapolation output are marked *provisional* in the following places:
- Delta: Section 0 item 6, Δ3.3 items 2 and 3, Δ3.6 (Table 13), the Section 3 source line, and Δ9.3.
- Behaviour: Section 1 item 4, B-2.8, B-3.23 and B-4.7.
- Technical: [B7], `LOADING_KEYS`, `EXTRAPOLATED_KEY`, R5, Section 8 item 5 and risk 1.

Each name lives in one constant, so a rename is one change. Pass.

The interface note now gives these names and values as final: the loading keys and `fuel_loadings(types=None)` unchanged; the flag `L_extrapolated` (bool, shape (P,)); `L_extrap_efpd`; `L_efpd` uncapped; A and B `gd2o3_wt_pct` 5.0 and 3.75; the basis read from `model.data["loading_basis"]`. The documents can drop the marks and settle their branches. Because the code has not landed, the M4.1d check against the code should stay. See F-0074.

### The [F-0050] box against F-0050

| F-0050 option | Box (after Δ3.4) | Result |
|---|---|---|
| 1 (recommended): the loading gene is the default; the presets set the old gene; the matrix runs the defaults; the report says which gene each used | Same, marked as the Team Lead's and the Architect's recommendation, and written into the text | pass |
| 2: "the 240-core matrix also runs `cp` and `cp+spe` with the old gene ... (adds about 60 seeds: roughly 2 hours of computing over the three cores, on 4 workers)" | "on each of the three cores ... (about 60 more seeds, roughly 2 hours of computing on 4 workers)" | differs in scope. I checked the count: 2 configurations × 10 seeds is 20 seeds per core, so 60 seeds means three cores. With S-Table 20's slowest per-seed times (2.1, 8 and 13 min), 20 × (2.1 + 8 + 13) / 4 = 115.5 min, about 2 hours. On the 240 core alone it would be 20 seeds, about 11 min. So the box agrees with the finding's numbers but not with its words. See F-0076. |
| 3: the old gene is the default without a selection, the loading gene with one | Same | pass |

The box also states, correctly, that under every option the presets use the old gene. The table in Section 0 (row 2) and technical M4.5 ("plus the old-gene cells under option 2") and risk 9 follow the box.

### The old gene pinned (F-0054)
F-0054 asks for:
- the old gene to be exactly (`enrichment_wt_pct`, `n_gd_rods`), in that order, whatever other descriptors the data file has;
- its values to come from the data file or Table 13;
- the descriptor keep-or-drop rules to set no gene;
- a test on a data file where A and B carry a `gd2o3_wt_pct`.

Where the documents give each one:
- **Delta:** Δ3.4 item 10. It gives the two keys in order, says `gd2o3_wt_pct` is not used, and gives revision 2's values (A = (4.2, 8), B = (3.6, 5)), bounds, order and draws. The keep-or-drop rules are gone (item 1 and Δ3.0).
- **Behaviour:** B-3.25.
- **Technical:**
  - R7 gives the constant `OLD_GENE` and says it "never `gd2o3_wt_pct`".
  - R13 gives revision 2's `U_B` and `D_B`.
  - §3.10 gives the bit-identity argument.
  - §8 step 3 requires `fuel.gene` to be equal across 2.0.0 and the frozen version.
- **Tests:** 9b and 10 on 2.2.0, with M3.5 (c) trying it first.

The note's final values for A and B (`gd2o3_wt_pct` 5.0, 3.75; `n_gd_rods` 8 and 5 unchanged) match the case F-0054 guards. Pass. I confirm F-0054's text fix. The build is confirmed at M3.5 and M4.2b.

### Confirmation of my own findings F-0025 and F-0026
- **F-0025.** Pete accepted topic (h) as a new output (decision #14). B-4.7 now cites D14 and F-0002. Table 8.1 puts it under "Decisions only, until the amended AC-4 is confirmed", so its trace no longer overstates its support. Text confirmed.
- **F-0026.** E12 (a) now asks only for the values that the gene in use needs. A one-type problem keeps its genes and needs those values like any other problem (Δ3.3 item 4, Δ3.4 items 8 and 10, Δ3.7; B-3.23, B-3.26, B-5.12; R6, R7, R9). The two rules can no longer conflict. Text confirmed.

Both stay fixed-pending-confirmation until Pete confirms the text at part 2 and the M4.2b or M4.3b Engineer confirms the build. I leave the status change to the Team Lead.

I also read F-0003, F-0009, F-0014 and F-0015's Resolutions against the text. Each place they name holds what they say.

### Other checks against the interface note
- The loading example values agree with the delta's "A about 1.98 and 0.25 kg/m" and with the library ranges of 1.70 to 2.32 and 0 to 0.61. I checked A's U-235 by hand: 180 kgU × 4.2 % / 3.81 m = 1.984 kg/m. B: 180 × 3.6 % / 3.81 = 1.701 kg/m. Both match the note.
- The note says the shortfall does not change, and the default 240 A/B problem stays bit-identical. This agrees with Δ9.2 and technical §6 item 4.
- The note says three baseline rows (560 row 0, 764 rows 0 and 1) move. This agrees with [B7] (g) and §6 item 5.
- Technical [B7] (b) says the basis block holds "180 kgU per bundle". The note says the uranium mass is the existing `cycle.assembly_mass_tHM` and is not repeated. This is a small detail; I put it in F-0074.

## Quality and security
- **Data loss and trust boundaries.** Unchanged from version 2, and still pass. The new loading values are validated before any seed starts: E12 (a), (b) and (e) cover them, including non-finite and negative values.
- **Failure on a supported input.** See F-0075. Under toybwr 2.2.0, a 2.1.0-format data file has a model with `fuel_loadings`, but the call raises. R5 calls the method on every run, so every run on such a file fails. The table route that R15 and technical alternative 16 promise is never reached. The fix is small: decide by whether the data file's records carry the loading keys, or catch the error `fuel_loadings` raises there (the note does not name its type; for other faults it is `ToyBWRInputError`) and treat it as "no loadings".
- **Fitness on extrapolated cycle lengths.** The note reports that the extrapolation overestimates by 150 to 400 EFPD for designs packed with fresh gadolinia fuel. `eoc` is a reward with no limit, so under a Gd-heavy selection the GA can prefer such designs for an estimate. Technical risk 7 and F-0056 already cover the reward on over-reactive designs. The note adds the measured size of the error, and the documents do not state it for Pete or the user guide. I put this in F-0074 as a statement to add, not a fitness change. The fitness is Pete's decision #14. M4.5 runs no selection, and the note rates A/B designs good (rank correlation 0.96 to 0.99), so the matrix is not affected.

## House standards (docstrings, voice, terms)
- **Voice.** All three documents are in the first person, and the text proposed for Pete's spec keeps its own voice ("the developers"). Pass.
- **Terms.** The following are defined in the delta's Section 0 item 7 and the technical glossary: assembly loading, loading gene, old gene, library-wide scale, extrapolated cycle length, cap, and unpickable type. Pass.
- **Glossary entry I propose:** "linear-reactivity assumption" (Δ9.1 uses it without a definition): *The assumption that core reactivity falls linearly with exposure near the end of a cycle, so the cycle length past the last computed state can be estimated from the last slope.*
- **Docstrings.** Not applicable (no code).

## Notebook audit (reproduced: not assigned)
No notebook was in scope. I did the arithmetic above by hand: the option 2 seed count and time, and A and B's U-235 loadings.

## Test coverage
Tests 9a, 9b, 10, 11, 14 and 18 cover decisions #8 to #14 and F-0054. Two gaps follow from my findings:
- Test 9a or 18 has no case for a 2.1.0-format data file under toybwr 2.2.0 (F-0075).
- Test 14 still checks against the k-eff fallback and a possible cap. Once the interface is final, it should check `efpd_extrapolated` against `L_extrapolated`, and check that no cap exists (F-0074).

## Load and lean (the load I assumed; lean findings)
- **Load assumed.** Unchanged from version 2: one person runs the tool, with up to 4 worker processes on one machine, in chunks under the 2-hour session limit. Option 2 of F-0050 adds about 2 hours (above). Pass.
- **Lean.** Under the final interface, two pieces are code that will never run:
  - the k-eff fallback for the flag (technical §3.3, §6 item 2, `EXTRAPOLATED_KEY = None` while toybwr gives none);
  - branch (a) of the cap (§6 item 3, `cap(model)`).
  Both were written for an open question, which was right then. They should be cut when the documents settle them (F-0074).

## Findings raised

| Id | Severity | Owner | Routed to | Summary | Status after this review |
|---|---|---|---|---|---|
| F-0073 (new) | major | customer | liaison | Decision #13's "GA-config override" is written as fill-only with a refusal (E12 (b)), not marked as a change for Pete | open |
| F-0074 (new) | minor | team | architect | toybwr 2.2.0 interface now final: provisional marks, flag and cap branches, A/B values, basis, extrapolation accuracy | open |
| F-0075 (new) | minor | team | architect | R5/R15: `fuel_loadings` raises on a 2.1.0-format file under toybwr 2.2.0, so every run on such a file fails | open |
| F-0076 (new) | minor | team | architect | What Pete is asked: E17 unsourced and not in the table; box option 2 scope against F-0050's words; missing *(rev 3)* marks | open |
| F-0054 | major | team | architect | Old gene pinned | text confirmed; build at M3.5 and M4.2b |
| F-0025 | minor | customer | architect | Topic (h) as a new output | text confirmed; awaits Pete's part 2 and M4.3b |
| F-0026 | minor | customer | architect | E12 (a) and one fresh type | text confirmed; awaits Pete's part 2 and M4.2b |
| F-0050, F-0051 | major | customer | liaison | Default gene; amended AC-4 | escalated (not mine); the box for F-0050 is correct apart from F-0076 item 2 |
