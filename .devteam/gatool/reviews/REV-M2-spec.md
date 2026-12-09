---
id: REV-M2-spec
type: review
author_role: qa-reviewer
milestone: M2
version: 4
status: draft
owner: team
inputs: [BRIEF-001 version 2, D-0005 (Architect task items 1 to 8, Notes "Check-in 1 part 2"), D-0006 (Architect task items 1 to 6, Notes), SPEC-REV3-DELTA v6, SPEC-BEH-001 v6, SPEC-TECH-001 v6, REV-M2-spec v3, NOTE-TOYBWR-220 (with its 03:41Z and 05:10Z updates), BN-M3.4b, BN-M3.5b, F-0050, F-0051, F-0053, F-0055, F-0056, F-0062, F-0063, F-0064, F-0065, F-0066, F-0073, F-0074, F-0075, F-0076, F-0081, F-0086]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison]
---
# QA review REV-M2-spec of the three M2 documents (spec revision 3 delta, behaviour, technical), version 4
Verdict: pass with fixes

## Summary (first person)
This is my review of the Architect's version 6 of `01-spec/spec-rev3-delta.md`, `01-spec/behaviour.md` and `01-spec/technical.md`. Version 6 carries version 5's changes, so I checked it against both tasks: D-0005's Architect task (items 1 to 8) as D-0006 changed it, and D-0006's Architect task (items 1 to 6). I also checked Pete's decisions #15 to #17 in all three documents, and the text of the 16 findings the dispatch names.

The decision log was withheld from me. I quote decisions #15 to #17 as the delta's Section 0 table gives them ("decision log, verbatim"), and I checked those quotations against D-0005's questions and D-0006's Notes. I could not compare them with the log itself.

What I found:
- Every item of both tasks is done. No "For Pete to decide" box is left, and no open-point mark ([F-0050], [F-0053], [F-0055]) is left outside the version history. Decisions #15, #16 and #17 are written in and cited in all three documents. The options Pete did not choose are in technical Section 10, items 13 and 25 to 29, each "not chosen".
- Brief version 2's AC-4 is word for word the draft in D-0005's Notes (question 1 d, option A form). AC-3 has no `specpga` clause. F-0051 is confirmed.
- My own findings F-0073, F-0074, F-0075 (through F-0066's R5) and F-0076 are fixed. I close them.
- Two new minor findings:
  - **F-0111.** Two delta sentences say more than the design does for `cp+spe` and `specpga`. First, the plain sentence on what generation 0 is (Δ3.4 item 2), which the user guide is to quote, says that every fresh location's type is drawn evenly. In `cp+spe` at the defaults the fresh genes start closed on the frozen design, so generation 0 is all A (M3.5b). Second, Δ3.4 item 10 still says the `specpga` preset gives revision 2's numbers, tested bit for bit, on any toybwr that leaves the default problem unchanged. That clashes with Δ11 item 4 (c) and decision #16.
  - **F-0112.** M4.2b may build on toybwr 2.1.0. Once the loading gene is the default, every earlier test that runs `cp` at its defaults on a released 2.1.0 data file stops with E12 (a). Section 9 does not say how those tests behave before M4.1d.
- No major finding is open from this review. The majors F-0050, F-0051, F-0055, F-0064 and F-0073 close on the v6 text. F-0053 and F-0062 have confirmed text and close at the M4.4 freeze, as their triage says.

## Spec compliance

### Decisions #15 to #17 (quoted from the delta's Section 0 table)
"Δ" is the delta, "B-" the behaviour layer, "R" and "§" the technical layer.

| # | Question and Pete's answer, as the delta quotes the log | Delta v6 | Behaviour v6 | Technical v6 | Result |
|---|---|---|---|---|---|
| 15 | Confirm the revision 3 changes (override with a warning, E17, no upper limit) and the new AC-4. "Chose 'Confirm as written'" | Section 0 items 5 and 12; Δ1 item 13; Δ3.3 item 3 [D15]; Δ3.6 Table 13 [D15]; Δ3.7: E12 (b) for descriptors only, W7 [D15], E17; Δ9 has no cap. The fill-only box is gone. | B-2.8, B-3.23, B-5.12, B-5.24 (E17), B-5.26 (W7) | R4 (override and W7; R13's bounds follow the override), §3.1, test 1, test 9a; alternative 13 "not chosen, decision #15" | pass |
| 16 | How SPECPGA is verified. "Chose 'Statistical match on 2.2.0 only'"; the log records "no exact SPECPGA check; SPECPGA verified by the AC-3 statistical match on 2.2.0; a failed match is reported as toybwr's change. No AC-3 clause added." | Section 0 item 12; Δ1 item 14; Δ11 item 4 (c): seeds 0 to 9 against the 10 stored runs, pass or fail, with the extrapolated count; a failure is put down to toybwr's change and does not stop the freeze; Δ3.8 (W1) | B-3.31, B-3.32, B-3.37, B-5.17 | §8 items 1 and 2 (no 2.1.0 worktree), step 3 (b), step 4 (the S§9.1 rule written out), item 4 (`cp+spe` joins `VERIFIED_240_IDS` only on a pass); §4 rows M4.1d, M4.2b, M4.4; tests 1 (M4.4 part), 10, 16; risks 2 (closed) and 2a; alternatives 28 to 30 | pass. One wording clash in Δ3.4 item 10: F-0111 item 2 |
| 17 | The default CP gene. Pete's answer is quoted in full (generation 0 with random loadings, the checkerboard and periphery rules, "Or did I misunderstand ...?"). The log records it as option A: "M3.5b passed (t +0.40), so no fallback to B. No add-on runs. Card closed on A." | Δ1 item 15 (Pete's words in full); Δ3.4 items 1 and 2 [D17], with the plain sentence on generation 0; Δ3.5 Table 8; Δ3.8 (option B's sentence removed) | B-2.10, B-3.24, B-3.37, terms | §3.1 (`fresh_gene="loading"`), R7, R9, R11, R13 (items 1 to 4), R14, §3.10; §4 rows M4.2b and M4.5 (no add-on); test 9b; risks 3 (closed) and 3a; alternatives 21, 24 to 27 | pass. The generation-0 sentence is too broad: F-0111 item 1 |

D-0006's Notes describe #16 and #17 in the same terms. The delta keeps Pete's double spaces after full stops in #17. I can say no more about the quotations without the log.

### Nothing new without a source
Version 6 adds three things beyond the decisions' own words. Each is sourced, and I accept each:
- **The W1 rule for `specpga` on the frozen identifier** (Δ3.8; Δ11 item 4 (c)): a pass makes the stored runs count, a failure leaves W1. It is marked [D16], but Pete did not say it. It is the Team Lead's rule in D-0006 item 1, and it follows from #16: if the statistical match is the verification, a pass verifies. Technical §8 item 4 gives the reason. **For the Team Lead:** when you approve the delta on decisions #8 to #17 (D-0007), note that this W1 consequence is your derivation, not Pete's words.
- **The plain sentence on generation 0** (Δ3.4 item 2, [D17]). Its source is the Liaison's explanation, which Pete accepted by closing the card on A. It is too broad (F-0111).
- **The k-eff fallback for the flag** (Δ9.3, F-0081). Delta v4 had this, and Pete confirmed v4 (#15), so version 6 restores confirmed behaviour.

### D-0005's Architect task, items 1 to 8, as D-0006 changed them

| Item | What was asked (as changed by D-0006) | Where | Result |
|---|---|---|---|
| 1 | F-0050 with F-0064: option A written in. Even draw where the gene is drawn from scratch; snap, scale and steps as v4; presets on the old gene; the rules stay in technical 3.2. D-0006 item 2 makes it final, with no box. | Δ3.4 items 1, 2 and 9; R13; alternatives 21, 25 to 27 | pass |
| 2 | F-0053 with F-0062. Step 2 (c) counts at the old cap; a row-level check below the old cap; step 3 requires `efpd_extrapolated` equal; four presets, seed 0. D-0006 item 1 replaces the `specpga` part with #16. `VERIFIED_240_IDS` and W1 say how they treat `cp+spe`. Risk 2 updated. | §8 step 2 (a) to (c), step 3 (a) and (b), item 4; Δ11 item 4 (a) to (c); risks 2, 2a, 4 | pass. Step 2 (c) now counts on the frozen toybwr at or above `cap_2.1`, not on 2.1.0. Because 2.2.0 keeps 2.1.0's arithmetic below the old cap, a count of zero on the frozen toybwr implies a count of zero on 2.1.0. Step 2 (b) samples that property and step 3 (a) confirms the four runs. I accept it (alternative 30; F-0106 is the Architect's own). |
| 3 | F-0055 with F-0073: the override with W7, source "table", descriptors keep E12 (b); fill-only as the alternative (D-0006 item 3: not chosen) | Δ3.3 item 3, Table 13, Δ3.7; B-2.8, B-3.23, B-5.26; R4, R5, test 9a; alternative 13 | pass |
| 4 | Root-cause pass on the 2.2.0 interface. No provisional marks; `EXTRAPOLATED_KEY = "L_extrapolated"`; no cap branch; [B7] (a) and (b) corrected; R5 never catches an exception, and M4.2b's change to `resolve_fuel` is stated; Δ9.1 accuracy paragraph. D-0006 items 4 and 5: the fallback is kept (F-0081); 576c314 is cited; the 05:10Z figures are used. | [B7] with T1 to T16; R5, R15; §3.3; §6 items 2 to 4; Δ9.1, Δ9.3 | pass. The only "provisional" words left are in the version history and in M3.5's provisional loadings, which is correct. Δ9.1 has the 05:10Z figures (+14, +92, +187, +300, +370 EFPD; Spearman 0.970 and 0.962) and keeps the F-0056 sentence. T14 keeps the 03:41Z figures only as history. R5 reads the records with R3's helper, not by "every record carries both keys". Alternative 22 gives the reason: with E-L19 the two are the same on every file 2.2.0 accepts, and test 18 checks it. |
| 5 | F-0065: the debut keeps its draws on a one-pickable problem; R8's default is the first pickable type; W6 names an unpickable frozen design | R8, R9, R14; Δ3.4 items 7 and 8, Δ5.1; B-3.17, B-3.26, B-5.25; alternative 23 | pass |
| 6 | F-0063: one BLAS thread per worker whatever the import order, with no new dependency, built at M4.3b | §3.6 (`_NUMPY_FIRST`, fork or spawn), §3.8, §3.11, test 13 (fork forced), test 20, alternative 20, risk 8 | pass |
| 7 | F-0076: E17 in Section 3's source line and in the Section 0 table; B-3.19 to B-3.26 and B-6.5 marked *(rev 3)* | Δ3 source line ("E17 rests on D13 ..."); Section 0 table row D15; behaviour marks | pass |
| 8 | Section 0 table updated (v6: no open point; #15 to #17); Sections 4, 9, 11 and 12 follow the plan (v7) | Δ0 item 5 and its table; technical §4, §9, §11, §12 | pass on internal consistency. I did not have plan v7, so I checked these sections against D-0006's text, not against the plan. |

### D-0006's Architect task, items 1 to 6

| Item | Check | Result |
|---|---|---|
| 1 (#16) | §8 step 3 (b): seeds 0 to 9 by S§9.1, as a pass or a fail, with the count of `efpd_extrapolated`; a failure does not stop the freeze. Δ11 item 4 and Section 0, the M4.4 row, test 16 and test 1's M4.4 part all follow. §8 item 4: `cp+spe` is added only on a pass. Risk 2 is closed and 2a added. The 2.1.0 worktree and the 10-minute budget appear only in the history and in alternative 30. Test 10 keeps `specpga` for 2.1.0 only, and the M4.1d row matches. The Architect found the rule right (§8 item 4, last bullet), and so do I. | pass |
| 2 (#17, F-0086) | R13 items 1 to 4 as prototyped. The random-number form is two `rng.random(n)` arrays, with the type index `min(floor(v[i]·k), k−1)` taken from the first. `rng.integers` is not used (alternative 24), so no rerun is required. There is no third gene value and no run-file key (R11). The M4.2b row has the Gaussian information check with the 0.7 trigger. Δ3.4 has the plain sentence on generation 0. The form agrees with M3.5b's note ("taking the same random numbers"; unit check "random stream after the draw is unchanged"). | pass, apart from the sentence's scope (F-0111 item 1) |
| 3 (#15) | Box removed; fill-only is alternative 13, "not chosen, decision #15" | pass |
| 4 (F-0081) | The one-line fallback is in all the places F-0081 lists: Δ9.3, B-4.7, §3.3, §6 item 2, §8 step 3 (a) (compared in the run files on 2.0.0 and the frozen version), test 14's stub case and alternative 19. Section 1 fact 4 and F-0081's Resolution record the `git show` check on 2.0.0 (dbd6484) and 2.1.0 (119ea0c): `keff` is in the result, `k_target` is on the model, and both versions extrapolate exactly when `keff[:, -1] >= k_target`. | pass |
| 5 (toybwr 2.2.0) | 576c314 is cited in [B7] and Δ0 item 6, with "`toybwr/` equal to 433a6d5's", and M4.1d checks main against it. The 05:10Z figures are in Δ9.1, [B7] (h), T14 and §6 item 4. They agree with the interface note. | pass |
| 6 | The Section 0 table has no open point and lists #15 to #17. The M3.4b and M3.5b notebooks are marked done in §11. The delta is still `status: draft`, `owner: customer`. | pass |

The Resolutions D-0006 asked for are all written: F-0050, F-0064, F-0053, F-0055, F-0073, F-0081 and F-0086.

### Numbers I checked against the build notes and the interface note
- M3.4b: 63,308 rows below the old cap plus 1,052 at it make 64,360 rows replayed. This matches §8 step 2 (b) and §11. Its `specpga` designs extrapolated by 92.05 to 241.69 EFPD. At 97.83 EFPD per step, that is 0.94 to 2.47 steps (§6 item 4). Seed 8 at 926.47 EFPD is 241.69 past the 684.78 EFPD window.
- M3.5b: `cp` paired F_ref +0.056, t = +0.40; generation 0 is 0.507 A. This matches [B6], R13 item 3 and §11.
- M4.2b's row gives the prototype's seed 0 design (F_ref 799.425, EFPD 479.6, A 10, B 11). I could not check it: M3.5b's notebook was not among my inputs.

### Confirmation of the 16 findings' text

| Finding | What I checked in v6 | Result |
|---|---|---|
| F-0050 (major) | Option A final. Table 11 and the presets on the old gene. Options B and C and the add-on are not chosen (alternatives 25 to 27). The AC-6 matrix runs the loading gene with the even draw (M4.5 row). | text confirmed; close |
| F-0051 (major) | Brief v2's AC-4 equals D-0005's draft word for word (I compared them after normalising spaces). Brief v2's AC-3 is the statistical match with no `specpga` clause, as #16 says. I had no brief version 1, so I could check AC-3 only for the absence of the option-1 clause. Behaviour table 8.1 cites "AC-4 (brief version 2 ...)". | confirmed; close |
| F-0053 (major) | #16 written in (above) | text confirmed; stays fixed-pending-confirmation until M4.4 applies it |
| F-0055 (major) | #15 written in (above) | text confirmed; close |
| F-0056 (minor) | The Δ9.1 paragraph has the final figures, the `eoc` effect, "flags and counts" and "a limit would be a new decision". §6 item 4, risk 5 and the M4.6 row repeat it. | text confirmed; close |
| F-0062 (major) | Step 2 (c) counts at the old cap; step 2 (b) is the row-level check; step 3 (a) requires `efpd_extrapolated` equal, which the fallback now makes possible; four presets, seed 0 | text confirmed; the finder confirms at M4.4 |
| F-0063 (minor) | §3.6 rule, tests 13 and 20, the driver imports gatool first | text confirmed; the finder confirms at M4.3b |
| F-0064 (major) | Option 4 of this finding is the loading gene's draw; risk 3 closed; the Gaussian question moved to risk 3a | text confirmed; close |
| F-0065 (minor) | R8, R9, R14 (above) | text confirmed; the finder confirms at M4.2b |
| F-0066 (minor) | R5 reads the records; no `hasattr`, no `try`/`except`; M4.2b's change to `resolve_fuel` is stated; test 18 has the 2.1.0-format file under 2.2.0 (`ref`, `cp` on the old gene, the loading gene only with a full table); test 9a replaces the raising case | text confirmed; the M4.2b Engineer confirms the build |
| F-0073 (major, mine) | Merged into F-0055; #15 confirms the override as decision #13 was put | close |
| F-0074 (minor, mine) | Items 1 to 6 all done. Item 2's fallback is kept as one line by the Team Lead's choice (F-0081), which my Expected allowed. Item 6 has the final 05:10Z figures. | close |
| F-0075 (minor, mine) | Fixed through F-0066's R5 and test 18 (above) | close |
| F-0076 (minor, mine) | Items 1 and 3 done; item 2 answered on F-0050 | close |
| F-0081 (minor) | Option 2 in every place listed (above); test 14's stub case builds it at M4.3b | text confirmed; close |
| F-0086 (minor) | R13 items 1 to 4, the M4.2b row (item 5), test 9b | text confirmed; the finder confirms at M4.2b. F-0111 item 1 concerns the sentence added under it. |

## Quality and security
- **Trust boundaries.** The new rules keep their validation: E12 (e) for loadings that are not numbers, not finite or negative. W7 states both values. E17 is found before any model is built. R5 catches no exception, so a broken file is never hidden as "no loadings". Pass.
- **Data loss.** E9 and the seed states are unchanged from version 4. Pass.
- **Freeze evidence outside the repo.** §8 step 2 (b) replays M3.4b's 2.1.0 recordings from `/home/user/gatool-proto/m3.4b-work/rows210/`, a prototype folder that git does not track. The spec says how to rebuild them if they are lost (M3.4b's notebook, Section 9). That is enough; no finding.
- **The rerun rule of S§9.1.** B-3.31 says "a failed figure is rerun with 10 more seeds". §8 step 4 says the rerun does not cover the generation rule. D-0006's Notes, in the text for Pete, assume it does ("S§9.1 then reruns with 10 more seeds"). The Architect's F-0107 already asks this question. I raise nothing new, but the Team Lead should settle it before the M3 go-ahead is worded. Cell R4b shows every generation within two standard errors, so today it changes nothing.

## House standards (docstrings, voice, terms)
- **Voice.** All three documents are in the first person. Text proposed for Pete's spec keeps the spec's own voice ("the developers"). Pass.
- **Terms.** These are defined in Δ0 item 7 and the technical glossary: even first-generation draw, generation 0, old cap, pickable fresh type, linear-reactivity assumption (my v3 proposal, now in). Pass.
- **Docstrings.** Not applicable (no code).

## Notebook audit (reproduced: not assigned)
No notebook was in scope here. Group B reruns M3.4b and M3.5b. I did the arithmetic above by hand: row counts, steps past the window, and the AC-4 text comparison.

## Test coverage
- Tests 1, 9a, 9b, 10, 14, 16 and 18 cover #15 to #17 and F-0081. Test 9b checks the even draw's shares, where it applies and the random stream on three kinds of problem. Test 14 checks the fallback on a stub. Test 16 records `specpga`'s pass or fail.
- Gap: how the earlier tests behave on toybwr 2.1.0 once the loading gene is the default (F-0112).

## Load and lean (the load I assumed; lean findings)
- **Load assumed.** Unchanged from version 3: one person runs the tool, with up to 4 worker processes on one machine, in chunks under the 2-hour session limit. Version 6 removes the add-on runs and the 10-minute 2.1.0 `specpga` block, so the planned compute goes down. Pass.
- **Lean.** No finding.
  - The flag's fallback is one line. The Team Lead kept it for confirmed behaviour (F-0081), and test 14 exercises it.
  - R13's draw is one function of about ten lines (§3.10), with no new option and no run-file key.
  - §8 step 2 (b) reuses M3.4b's replay script (rung 2).
  - The spawn rule uses the standard library (rung 3).

## Findings raised

| Id | Severity | Owner | Routed to | Summary | Status after this review |
|---|---|---|---|---|---|
| F-0111 (new) | minor | team | architect | Delta wording too broad for `cp+spe` and `specpga`: the generation-0 sentence (Δ3.4 item 2) and the old gene's bit-identity sentence (Δ3.4 item 10) against Δ11 item 4 (c) | open |
| F-0112 (new) | minor | team | architect | Section 9: no route for earlier `cp` tests on a toybwr 2.1.0 data file once the loading gene is the default (M4.2b before M4.1d) | open |
| F-0073 | major | team | architect | Override as decision #13 was put | closed |
| F-0074 | minor | team | architect | toybwr 2.2.0 interface final | closed |
| F-0075 | minor | team | architect | `fuel_loadings` raising on a 2.1.0-format file | closed (through F-0066) |
| F-0076 | minor | team | architect | E17 source, option scope, *(rev 3)* marks | closed |
| F-0050, F-0051, F-0055, F-0056, F-0064, F-0081 | major, major, major, minor, major, minor | team | — | Text confirmed against #15 to #17 and brief v2 | closed |
| F-0053, F-0062 | major | team | — | Text confirmed | fixed-pending-confirmation (M4.4) |
| F-0063, F-0065, F-0066, F-0086 | minor | team | — | Text confirmed | fixed-pending-confirmation (their finders, at M4.3b or M4.2b) |
