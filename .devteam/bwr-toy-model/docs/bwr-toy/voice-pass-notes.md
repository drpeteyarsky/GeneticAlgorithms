# Voice pass change note (Liaison, D-0026, 2026-12-02)

Settings: active voice, self-reference "the developers", staff technical report register (user guide adapted to a task guide: imperative steps and "you" kept). Fidelity check (voice_check.py) passes on both files; code, tables, headings, PENDING lines and the draft-notes box are byte-identical.

## Manual: sentences where meaning could have shifted (for Pete)
1. Section 2: "is very large" -> "is large".
2. Section 9 item 2: "can differ very slightly" -> "can differ slightly".
3. 8.6: "keeps no state between your calls.  Two calls ... give the same numbers" -> "... between calls, so two calls ... give the same numbers".
4. 8.6: identifier unchanged by moving/renaming a file "because the model recognizes a released file by its content" (link made causal).
5. 12.1: "The model keeps these numbers, because the developers decided to document the error rather than change the solve (decision #14)."
6. F.3: Monticello kept "because it is a U.S. BWR, reported in the same table on the same basis"; "US" -> "U.S.".
7. 8.6: "whether you change a released file or make your own copy" -> "whether a user changes a released file or makes a separate copy".
8. 8.6: "If you change those, do not rely on the identifier to show it" -> "... therefore, the identifier cannot be relied on to show a change to those attributes".
9. 8.6 and Section 9 item 3: imperatives -> "The user should save ...", "should be checked ... should be saved".
10. 12.1: "Do not read the bundle powers ... as closer than about 2 × 10⁻⁴" -> "However, the bundle powers ... should not be read as closer than ...".
11. B.3: the one-search sentence split in two; the original's ambiguity (one search or one per core) is kept.

Open points: Kendall tau and Richardson value are defined after first use; "the brief for this model" (4.4) and "decision #N" have no index in the manual; dominance ratio used in 4.4 before 12.1 explains it; Appendix G names "Pete" as decision-maker.

## User guide: sentences where meaning could have shifted (for Pete)
1. 3.4 and 12: "can differ very slightly" -> "can differ slightly".
2. Section 13 terms: "is the very same object as" -> "is the same object as" (glossary row still says "very same").
3. 13.8 step 2: "If you really want to combine them" -> "If you still want to combine them".
4. 15.3: "That gives k-eff about 57 to 84 pcm too high" -> "..., which results in a k-eff about 57 to 84 pcm too high"; "However, it matters only when ...".
5. 13.4: joined, with "Instead, each eigenvalue solve goes through ...".
6. 3.3 warning: "which results in a fresh-fuel cost and a fresh-bundle count of zero.  Therefore, pass `fresh` ...".

Open points: "Haling target", k-inf, pcm and Δk are used in the body before the glossary defines them.
18. Appendix G: 'Pete' -> 'the project lead' (TL ruling D-0027; Writer makes the change).
19. 'The customer accepted' -> 'The project lead accepted' (manual 12.1, Table 12-1, guide 15.1; Liaison, consistent with point 18).
20. D-0032 (Writer): every "decision #N" in the manual and the guide is replaced with plain words (F-0362 a4). In manual 12.1, "because the developers decided to document the error" becomes "because the project lead decided …", as the decision log records it. For Pete: this changes who is named as deciding.
21. D-0032 (Writer): new prose in manual 10.1, 12.1, 13.5, Appendix G's introduction, the Figure 3 caption and section 11; guide 9 and 15.1; the note at the top of `report.md`. Written in the same register, with two spaces after each sentence. Ready for the Liaison's two-space check.
