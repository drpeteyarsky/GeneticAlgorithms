---
id: REV-M2-spec
type: review
author_role: qa-reviewer
milestone: M2
version: 2
status: draft
owner: team
inputs: [BRIEF-001, UC-001, SPEC-REV3-DELTA v2, SPEC-BEH-001 v2, SPEC-TECH-001 v2, PLAN-MS-001 v3, REV-M2-spec v1, F-0002, F-0003, F-0023 to F-0030, F-0038, docs/gatool/spec.md rev 2]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison]
---
# QA review REV-M2-spec of the three M2 documents (spec revision 3 delta, behaviour, technical), version 2
Verdict: pass with fixes

## Summary (first person)
This is my confirmation review for dispatch D-0002. I reran my M2 checks on version 2 of `01-spec/spec-rev3-delta.md`, `01-spec/behaviour.md` and `01-spec/technical.md`, and on the plan's M4.1 row (milestones version 3). This time I had the brief and the use cases, so I also checked every AC-n and OQ-n citation in the three documents against the brief.

All my version 1 findings are resolved:
- I closed F-0023, F-0024, F-0027, F-0028, F-0029 and F-0030.
- For F-0025 (team part) and F-0026 (wording only), I confirmed the fixes. Both stay escalated, because Pete's answer at check-in 1 is still open.
- I checked F-0038's fix (the toybwr window change at 119ea0c) and found no defect. I left its status for the Team Lead, who raised it.

Both major findings of version 1 are closed. As far as my findings go, no major finding is open on the M2 documents.

The citation check found two small mismatches, which I recorded as one polish finding (F-0043):
- the delta cites AC-5 and OQ-2 for the normalization rule, which neither names;
- three constraint rows of the behaviour layer are mapped to acceptance criteria that do not contain them.

Nothing else blocks M2. The remaining customer points are marked and listed for Pete in the delta's Section 0 table.

## Spec compliance

### Confirmation of my findings

| Finding | What I checked | Result |
|---|---|---|
| F-0023 (major) | Δ7.1 item 1 defines five states (complete, foreign, unreadable, partial, absent), and item 2 and E9 (Δ7.2) use them. B-3.28, B-5.9 and behaviour Section 7 match. In technical 7.1, I listed every combination of files: JSON absent, unparsable, parsable with another hash or identifier, or parsable for this run, each with and without the text, temporary and error files. Each combination falls in exactly one state. My concrete case is now foreign, so E9 fires and the folder is unchanged. E9 is decided in `validate` before any file is removed. Test 11 covers partial (a) and (b), foreign and unreadable. | closed |
| F-0024 (major) | Δ6.3 item 1 and technical R1 give one rule: toybwr's three keys in a fixed order, then keys named in `[fuel.<type>]`. No other record key is a descriptor, and technical Section 1 fact 8 lists the cost and curve keys. The rule matches AC-4's named keys and rev 2 Section 6 ("The descriptor names are not fixed"). Test 9 and Δ11 item 3.9 test it. | closed |
| F-0025 (team part) | B-4.7 cites "Δ9; F-0002". Its AC column is "—", and table 8.1 lists it under "No AC". The delta marks topic (h) [F-0025] and gives Pete three options (Δ0 row 6). | team part confirmed; stays escalated for Pete |
| F-0026 (wording) | E12 (a) is limited to two or more fresh types in Δ3.7, technical R7 and B-5.12. This agrees with Δ3.4 item 10 and B-3.26. The text is consistent under all three options of Δ0 row 2. | wording confirmed; stays escalated with F-0003 |
| F-0027 | Technical 3.6: `gatool.run` prints each warning once, and the CLI does not print them again. 3.8, Section 5 row 11, the M4.1 row and test 1 agree, and B-4.9 holds for both entry points. | closed (spec). I did not see the code commit. |
| F-0028 | Plan v3 M4.1 row: "PBPR limit in one place (`fom.PBPR_LIMIT`), with the reason ...". It matches technical Section 5 row 1b and the technical M4.1 row. | closed |
| F-0029 | I compared all 86 rows with tables 8.1 and 8.2 by script, and both match exactly. The "all" rows and the rows with no use case are explained. | closed |
| F-0030 | "Snap order", ARO, toybwr's codes, `cap1`, `cap2` and `n_lim` are now defined (delta Section 0 item 6; behaviour Section 7; technical Sections 1, 3.9 and 13). | closed |

### Check of F-0038's fix (toybwr at 119ea0c)
- **Window and cap follow `m.n_steps`.** The window is `m.n_steps * m.dE * m.efpd_per_gwdt` and the cap is `(m.n_steps + 2) * m.dE * m.efpd_per_gwdt`, both from the problem's model. They are stated in technical Section 1 fact 3, Section 3.3 (`window(model)`) and Section 6 item 1; in Δ2.3 item 6 and Δ9.1; and in B-6.5. All of them give 7 steps on the default problem and on `["A", "B"]`, and 11 steps on a selection that holds a library type. Pass.
- **Arithmetic.** I used efpd_per_gwdt = 1000 × 0.18 / 4.6 = 39.1304. With 7 steps, the window is 684.78 EFPD and the cap 880.43 EFPD. With 11 steps, they are 1076.09 and 1271.74 EFPD. The documents agree. Pass.
- **At the cap.** Δ9.1, B-4.7, behaviour Section 7, and technical Sections 1, 6 and 13 all say that at the cap, EFPD and cost per EFPD are "neither values nor bounds", and that designs at the cap must not be ranked by cycle length. I searched the three documents and the plan for "bound". The only hits are "not a lower bound" and the descriptor bounds, so no text calls EFPD at the cap a bound. Pass.
- **Freeze, risk and selection.** Technical Section 8 records the toybwr git commit and where toybwr is imported from. Its cap check adds `"all"` on the 240 core. Risk 1 and Section 6 item 4 say the identifier does not separate pre-release commits. Δ2.3 item 4, B-3.21 and the M4.6 row say that `["A", "B"]` is a selection. F-0002's Resolution item 4 is corrected. Pass.
- **Not checked.** toybwr itself was not in my inputs. I took the values of `LIBRARY_N_STEPS`, `dE`, toybwr's test T-23 and `n_lim` (8 states) from the documents. The M3.2b notebook is where they are measured.

### Citation check: AC-n and OQ-n against the brief

**Delta (15 citing lines).**

| Place | Cited | Result |
|---|---|---|
| Δ0 item 2 | Definitions of AC-n, OQ-n, D7 | pass |
| Δ1, Section 12 item 7 | OQ-1 to OQ-4 readings | pass: the text matches the brief's four readings |
| Δ2.1, Δ2.2 | AC-5, D6 (UC-004) | pass |
| Δ2.3 | AC-5, D6, OQ-2 | pass for items 1 to 6, except item 2 (c). Neither AC-5 nor OQ-2 names the normalizations; the support is AC-1 ("per-core normalizations"). See F-0043. |
| Δ2.4 | AC-2, AC-5, UC-004, OQ-1 | pass. AC-2 names E1 to E12 only, so for E13 to E16 it supplies only the rule "before any run starts". AC-5 and the UC-004 edge cases give the direct support. OQ-1 supports E16 (toybwr 2.0.0 may still be on main). |
| Δ2.5 | AC-5, README §4 (AC-9) | pass |
| Δ2.6 | AC-2 | pass |
| Δ3 source | AC-4, AC-3, AC-8, AC-2; rev 2 Section 6 quotations | pass. I found both quotations verbatim in rev 2 Section 6. Two readings are already escalated under F-0003: the per-value table fallback against AC-4's "fallback", and dropping a one-value descriptor. |
| Δ5.1 | OQ-3 | pass ("the first selected type in data-file order unless the user names one") |
| Δ6.1 | OQ-4, AC-9 | pass |
| Δ7.2 | brief constraint (cloud runs) | pass. The constraint is quoted verbatim. |
| Δ8.1 | AC-4 | pass. The quotation is verbatim. |
| Δ10 | AC-9 | pass |
| Δ11 items 1 to 4 | AC-5; AC-9; AC-2, AC-4, AC-5; F-0001 | pass |

**Behaviour (86 rows, plus tables 8.1 and 8.2).** I read every row's AC column against the brief's wording.
- AC-1 rows: these are rev 2 Sections 3 to 8 behaviours, which AC-1 lists. Pass.
- AC-2 rows: E1 to E12 and W1 to W5. Pass. E13 to E16, B-5.22 and B-5.23 extend AC-2's "before any run starts" rule and also cite their direct source. Pass.
- AC-3 rows: B-3.25, B-3.31 and B-3.32. B-3.31 restates AC-3's thresholds exactly. Pass.
- AC-4 and AC-5 rows: pass.
- AC-6 rows: these include resume (B-3.28, B-3.29, B-3.34, B-6.6). Resume serves AC-6's long runs under the brief's cloud constraint. Pass.
- AC-7, AC-8 and AC-9 rows: pass.
- B-4.7 is mapped to no AC. Pass (F-0025).
- Exceptions: B-6.9 (PR 18) is mapped to AC-7, B-6.1 (Python, no new package) to AC-8, and B-6.2 (toybwr never changed) to AC-4 and AC-5. None of these criteria contains the constraint. See F-0043.
- OQ citations: none in the behaviour layer.

**Technical (17 citing lines).**
- AC-9 (Sections 2 and 5), AC-8 (R12, 3.10, M4.1, Section 8 item 4, test 17), AC-4 and AC-5 (M4.2), AC-2 (M4.3), AC-6 (row 2b; Section 6 item 5, "no selection" = default parameters), AC-3 (alternative 7, risk 2): pass.
- OQ-1 (Section 8 item 1; alternatives 3 and 8) and OQ-2 (alternative 2): pass.

**Other checks against the brief.**
- AC-6 asks for "the four parameter-set demonstrations of spec Section 10.3 item 4". The technical spec and the plan count five configurations × 10 seeds. Rev 2 Section 10.3 item 4 explains this: demonstration (d) runs on both `ref` and `cp`, so 410 seeds is right.
- Every UC-001 to UC-006 edge case is covered:
  - E9 (UC-001);
  - E1 (UC-002);
  - E6 and E11 (UC-003);
  - an unknown type (E13) and a selection without the frozen design (E15 and the Δ5.1 default) (UC-004);
  - mixed identifiers refused (UC-005);
  - the unverified warning W3 (UC-006).

### Rerun of my version 1 checks
- **(a) to (i) coverage, and support for every change.** Unchanged from version 1 except where the fixes above apply. Topics (b) and (c) are now one section (Δ3), and the old Section 4 heading is kept so later numbers do not move. Pass.
- **Behaviour maps every AC and UC.** Pass, checked by script (F-0029).
- **Technical: README §4, F-0002, M4 rows.** Every register row has a disposition. Row 11 now matches F-0027, and row 1b matches the plan (F-0028). The M4.1 to M4.6 rows follow plan v3, including the cap check on a library selection at M4.4. Pass.

## Quality and security
- **Data loss.** Data loss was the main risk in version 1. Resume now removes only seeds of this run (same hash and identifier). E9 refuses foreign or unreadable seeds before any removal, and test 11 checks that the folder is unchanged byte for byte. Pass.
- **Trust boundaries.** The data files and TOML files are validated before any seed starts. New E12 (e) refuses non-numeric descriptor values. Pass.
- **Freeze provenance.** The freeze now records the toybwr commit and import path, and the `-dirty` flag covers `toybwr`. This closes the gap that the unchanged identifier opened (F-0038). Pass.

## House standards (docstrings, voice, terms)
- **Voice:** all three documents are in the first person. The text proposed for Pete's spec keeps its own voice ("the developers"). Pass.
- **Terms:** the F-0030 terms are now defined, as are the new terms "depletion window", "cap", "cap hit" and "seed state". Pass.
- **Docstrings:** not applicable (no code in this deliverable).

## Notebook audit (reproduced: not assigned)
No notebook was in scope. I recomputed the window and cap arithmetic by hand (above).

## Test coverage
Technical Section 9 now covers the gaps I named in version 1:
- test 11 covers all five seed states, partial (b) included;
- test 1 covers the Python path for warnings;
- test 9 covers the descriptor-key rule, including the constant against toybwr's;
- test 14 covers the window per problem (7 and 11 steps).

No new gap.

## Load and lean (the load I assumed; lean findings)
- **Load assumed:** unchanged from version 1. One person runs the tool, with up to 4 worker processes on one machine, in chunks under the 2-hour session limit. The 11-step window affects only runs with a selection, and M4.5 has none. Pass.
- **Lean:** the descriptor rules now sit in one module and one spec section instead of four places, which removes near-copies. I found no lean finding.

## Findings raised

| Id | Severity | Owner | Routed to | Summary | Status after this review |
|---|---|---|---|---|---|
| F-0023 | major | team | architect | Resume seed states and E9 | closed |
| F-0024 | major | team | architect | Descriptor-key rule | closed |
| F-0025 | minor | customer | liaison | Topic (h) cap flags rest on F-0002 only | escalated (team part confirmed) |
| F-0026 | minor | customer | liaison | One fresh type against E12 (a) | escalated with F-0003 (wording confirmed) |
| F-0027 | minor | team | architect | Warnings printed once on the Python path | closed |
| F-0028 | minor | team | team-lead | PBPR limit: plan M4.1 against technical 1b | closed |
| F-0029 | polish | team | architect | UC index of behaviour 8.2 | closed |
| F-0030 | minor | team | architect | Undefined terms | closed |
| F-0038 | major | team | architect | toybwr 119ea0c window change; cap wording | checked, no defect; left for the Team Lead (finder) to close |
| F-0043 (new) | polish | team | architect | Citations: Δ2.3 item 2 (c) lacks AC-1; B-6.1, B-6.2 and B-6.9 mapped to ACs that do not contain them | open |

### Confirmation of F-0043 (2026-12-09, dispatch D-0004)
On 2026-12-09 I confirmed F-0043 against delta version 3 and behaviour version 3, and I closed it. Delta Section 2.3's source line now cites AC-1 and spec rev 2 Section 5.2 for item 2 (c), which agrees with B-3.11. B-6.1, B-6.2 and B-6.9 read "brief constraint" in the AC column, and table 8.1 lists them in their own row and no longer under AC-4, AC-5, AC-7 or AC-8. Version 3 changed no point for Pete: the delta's Section 0 table and the marked items stand as in version 2, and the one other change, Section 2.4's source line on toybwr 2.1.0 being on main, follows OQ-1 as approved by D7. I raised no new finding. I had no version 2 copies, so I checked "no proposed text changed" against my version 2 review, not by a line-by-line comparison.
