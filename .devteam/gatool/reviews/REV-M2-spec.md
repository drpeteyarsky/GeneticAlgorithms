---
id: REV-M2-spec
type: review
author_role: qa-reviewer
milestone: M2
version: 1
status: draft
owner: team
inputs: [SPEC-REV3-DELTA, SPEC-BEH-001, SPEC-TECH-001, PLAN-MS-001, F-0001, F-0002, F-0003, F-0004, docs/gatool/spec.md rev 2, .quickdev/gatool/bundle/README.md, .quickdev/gatool/bundle/report.md]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison]
---
# QA review REV-M2-spec of the three M2 documents (spec revision 3 delta, behaviour, technical)
Verdict: pass with fixes

## Summary (first person)
I reviewed `01-spec/spec-rev3-delta.md`, `01-spec/behaviour.md` and `01-spec/technical.md` (dispatch D-0001, task M2-QA) against spec revision 2, the bundle's README §4 and report, the milestone plan and F-0001 to F-0004. The three documents are thorough and mostly consistent. The delta covers topics (a) to (g), each with sources; the behaviour layer maps AC-1 to AC-9 and UC-001 to UC-006; the technical spec dispositions every README §4 item, answers F-0002 and gives input, output and done-when for M4.1 to M4.6.

I raised eight findings (F-0023 to F-0030). Two are major: the resume text of the delta contradicts itself so that E9, read literally, never fires and another configuration's results would be deleted (F-0023), and no document says which keys of a fuel-type record are descriptors, which decides the gene dimension and the preset identity (F-0024). The milestone's exit needs no open major finding, so M2 can close once those two are fixed. Both are text fixes in documents still in draft.

I did not have the brief (BRIEF-001) or the use-case file in my inputs. So I could not check the exact wording of AC-1 to AC-9, UC-001 to UC-006 or open questions 1 to 4 against the documents. Where I judge support for a change, I used the AC and OQ wording as quoted in F-0001, F-0003, the plan and the bundle README §6 (which lists the open questions in another numbering). The Team Lead should check the citations "OQ-1" to "OQ-4" and the AC numbers against the brief itself.

## Spec compliance

### Check 1: the delta covers topics (a) to (g)

| Topic | Where | Result |
|---|---|---|
| (a) Per-problem fresh fuel selection | Δ2.1 to Δ2.6 (scope, `fuel.fresh_types`, new Section 6.2, E13 to E16, E8, no new warning), Δ11 items 1 and 3 | pass |
| (b) n-dimensional CP fresh gene | Δ3.1 to Δ3.5 (Table 1, Table 12, Section 6.4 items 1 to 9, `cp.sig_fresh`); defaults kept exact (item 7) | pass, with F-0024 (which keys are descriptors) and F-0026 (one-type case against E12 (a)) |
| (c) Descriptor handling and E12 | Δ4.1 to Δ4.3 (Section 6.3, Table 13, E12 (a) to (d)) | pass, with F-0024 and F-0026 |
| (d) `spe.frozen_design` default | Δ5.1 (first fresh type of the problem in data-file order; E12 (d), E15; W3 not triggered by the default) | pass |
| (e) Batch-map repair rule with the periphery off | Δ6.1 (rules 1 to 3, evidence 106 of 2000, user-guide example, test that rule 3 never fires with the periphery on) | pass |
| (f) Resumable runs with E9 | Δ7.1, Δ7.2 | finding F-0023 (major): "complete" is defined with this run's hash, so "a complete seed with another hash" in E9 is empty; a literal reading deletes another configuration's results |
| (g) Per-type fresh counts | Δ8.1 (run files, summary, compare, stored-run reader with sum check) | pass |

### Check 2: the delta changes nothing in revision 2 without support
I went through every change of the delta and its stated source:
- Status line and Section 12 (Δ1): D6, D7 and F-0001 option 2. Pass. I could not compare the Section 12 item 7 wording with the brief's open questions (brief not given).
- Topic (a): AC-5, D6, UC-004; E13 to E16 from AC-2 and the UC-004 edge cases; E8 from README §4 (AC-9); normalizations and regions from the default model from OQ-2 and AC-5. Pass.
- Topic (b): AC-4 and AC-3. The change of the bounds and of `cp.sig_fresh` from "over the fuel library" (rev 2 Table 8, Table 12) to "over the fresh types of the problem" is supported: AC-4 bases the descriptors on the selected types, and only this reading keeps the presets exact on a 2.1.0 file (AC-3). Pass.
- Topic (c): AC-4 and rev 2 Section 6's cross-check sentence. The rename of `u235_wt`, `n_gd` to the data file's names is needed for that cross-check and is flagged to Pete. Pass.
- Topic (d): OQ-3. Pass.
- Topic (e): OQ-4 and AC-9. Pass.
- Topic (f): brief constraint (cloud runs), plan M3.3, rev 2 E9. Pass in substance; wording defect in F-0023.
- Topic (g): AC-4 and AC-9 (README §4 Checker row). Pass.
- Topic (h), cap flags: only F-0002 (a team finding) supports it. The delta flags it openly for Pete, but behaviour B-4.7 cites AC-6 as its basis. Finding F-0025 (minor, owner customer).
- Topic (i), feasibility criterion: AC-9 (README §4: "State the criterion in the spec, or take it from the figures-of-merit limits"). Pass.
- Δ11 items 1 to 4 (CLI example, failed seeds with exit code 1, new tests, F-0001 option 2 in Section 9.1): AC-5, AC-9, AC-2, D7. Pass.

### Check 3: behaviour.md maps every AC and UC
- Every one of AC-1 to AC-9 has behaviours in Section 8.1, and the index matches the AC column of every row exactly (I compared them by script). Pass.
- Every one of UC-001 to UC-006 has behaviours in Section 8.2, but the index leaves out B-3.27, B-4.9, B-6.5 and B-6.7 for use cases their rows name. Finding F-0029 (polish).
- Every behaviour cites spec text (S§ or Δ). Items resting only on the delta are marked *(rev 3)*, and F-0003 items are marked. Pass.
- I could not check that each AC's full text is covered, because the brief was not in my inputs.

### Check 4: technical.md
- **README §4 dispositions:** every row of the register (10 rows, split into 1a to 10) and the Checker's "warnings printed twice" note (row 11) has a disposition, a reason and a milestone. Pass. Row 1b keeps the PBPR limit as one constant with a reason, which departs from the plan's M4.1 criterion "PBPR limit from the data file": finding F-0028 (minor, routed to the Team Lead to align the plan). Row 11's fix creates a gap for the Python interface: finding F-0027 (minor).
- **F-0002 answered:** Section 6 (window and cap from model attributes, two flags, reporting, no change to the fitness, measurement) with Section 8 (cap check at the freeze) and Section 12 (risk 1). The arithmetic checks: 7 x 2.5 GWd/t x 1000 x 0.18 / 4.6 = 684.8 EFPD (window) and 9 x 2.5 x 39.13 = 880.43 EFPD (cap). Pass.
- **M4 milestones:** Section 4 gives input, output and done-when for M4.1 to M4.6. The seed count of M4.5 (12 x 10 x 3 + 5 x 10 = 410) agrees with the plan and with spec rev 2 Section 10.3. Pass. (Technical moves the resume work into M4.3, which the plan's M4.3 row does not name; the plan says the M4 rows are refined from the technical spec, so I do not raise it.)
- **Seed states for resume:** technical Section 7.1 has no state for a JSON file of this run without its text file; folded into F-0023.
- **Descriptor keys:** Section 3.2 does not say how descriptor keys are recognised; F-0024.

## Quality and security
- No secrets, credentials or unsafe input handling appear in the documents. The data files and TOML are trust boundaries; the documents keep validation before any seed (S§7.1) and add file-specific messages (technical 3b, 3c). Pass.
- The resume design deletes files of partly written seeds. With F-0023 fixed, deletion is limited to seeds of this run, and E9 leaves a foreign folder unchanged. Data loss is the main risk I found; see F-0023.
- Atomic writes with `os.replace` and the rejection of a lock file (technical 7.2) are reasonable for one user; the user guide must forbid two commands into one folder at once, as the technical spec says.

## House standards (docstrings, voice, terms)
- **Voice:** all three documents are in the first person ("I propose", "I keep", "I checked"). The text proposed for `docs/gatool/spec.md` uses "the developers" and Pete's voice, which matches the existing spec. Pass.
- **Terms:** the delta (Section 0 item 6), the behaviour layer (Section 7) and the technical spec (Section 13, glossary proposals) define the main new terms. Undefined: "snap order" (customer-facing, Δ2.3), "ARO", the toybwr error codes and some code names in the technical spec. Finding F-0030 (minor).
- **Docstrings:** not applicable (no code in this deliverable).

## Notebook audit (reproduced: not assigned)
No notebook was in scope. The technical spec (Section 11) lists the notebooks that will support its numbers (M3.1 to M3.3, M4.4, M4.5) and states that the cap and chunk estimates are arithmetic on toybwr data and the plan's measured times. I checked that arithmetic by hand above.

## Test coverage
Technical Section 9 has one test row for each S§8.3 item and for each revision 3 behaviour (selection, descriptors, n-dimensional identity, resume, untried options, worker failure, cap flags, compare). Two gaps follow from my findings: the resume test needs the corrected seed states (F-0023), and the warnings test needs the Python path (F-0027). Test 9 should cover the descriptor-key rule once F-0024 states it.

## Load and lean (the load I assumed; lean findings)
- **Load assumed:** one person running the tool, up to 4 worker processes on one machine, runs of up to about 10 hours split into chunks under the 2-hour session limit (plan and technical 7.3). No concurrent users. Under this load the design holds: the per-seed atomic write is the unit of recovery, and the chunk budget (95 minutes plus at most one 13-minute overrun) stays under 2 hours.
- **Lean:** the one new module (`gatool/fuel.py`) has a stated reason and a rejected alternative; the matrix script (`benchmarks/gatool_matrix.py`) has a reason (stop between waves). Aliases for the old descriptor names are rejected as speculative. I found no lean finding.

## Findings raised

| Id | Severity | Owner | Routed to | Summary |
|---|---|---|---|---|
| F-0023 | major | team | architect | Resume text: "complete" is defined with this run's hash, so E9 never fires and another configuration's seeds read as partly written (deleted); technical 7.1 lacks the "JSON without text file" state |
| F-0024 | major | team | architect | No rule says which keys of a fuel-type record are descriptors; decides the gene dimension and the preset identity |
| F-0025 | minor | customer | liaison | Topic (h) cap flags are supported only by F-0002; B-4.7 cites AC-6 |
| F-0026 | minor | customer | liaison | One fresh type needs no descriptors (Δ3.5 item 9) but E12 (a) refuses a type with none; decide with F-0003 |
| F-0027 | minor | team | architect | Warnings printed only by the CLI; `gatool.run` from Python prints none (rev 2 Table 15, B-4.9) |
| F-0028 | minor | team | team-lead | PBPR limit disposition (technical 1b) differs from the plan's M4.1 criterion |
| F-0029 | polish | team | architect | Behaviour Section 8.2 UC index omits four behaviours its rows name |
| F-0030 | minor | team | architect | Undefined terms: "snap order", "ARO", toybwr error codes, `cap1`, `cap2`, `n_lim` |
