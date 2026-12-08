---
id: BETA-WALK-M5b
type: review
author_role: beta-tester
milestone: M5
version: 1
status: draft
owner: team
inputs: ["D-0036 (T-M5b-1, T-M4.14-6; plan v6.5 Phase D step 7)", "clean export of 4416000 (docs commit; parent dbafa59 = tag 2.0.0)", "docs/bwr-toy/user-guide/bwr-toy-user-guide.md", "docs/bwr-toy/manual/bwr-toy-manual.md and .pdf (90 pages)", "docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md", "docs/glossary.md", "README.md", "toybwr/ and ssga/reference_ga.py (programmer's-manual read only)"]
visible_to: [team-lead, liaison, writer, engineer, test-engineer, qa-reviewer, beta-tester]
---

# Beta report M5b: re-walk on the corrected control cells, and a downstream developer's read of the programmer's manual

I worked as a new user on a clean export of the docs commit `4416000`. I installed from `requirements.txt` into a fresh virtual environment, which gave numpy 2.5.5 and scipy 1.18.1, with Python 3.13. I ran every `python` block of the user guide in order, in one session, and the command lines of sections 1, 8 and 9 and Appendices B and D. I read the rebuilt PDF with its four figures.

For the programmer's-manual part, I read the manual and the code only, as the task says. I pushed nothing and ran no git command that writes.

## Use cases

| Use case | Result | Findings |
|---|---|---|
| UC-001 Score a batch of loadings (Appendix A) | succeeded | F-0381 item 3 (section 12 bullet) |
| UC-002 Reference from the command line (Appendix B) | succeeded | – |
| UC-003 Switch to the 560- or 764-assembly core (Appendix C) | succeeded | – |
| UC-004 Confirm the model is healthy (Appendix D) | succeeded, with a wrong count | F-0381 item 1 |
| UC-005 Inspect one design (Appendix E) | succeeded | – |
| UC-006 Find where an input comes from (Appendix F) | succeeded | F-0381 items 2 and 4 (glossary) |

**What worked.**
- **Command line.** `python -m toybwr --reference` printed exactly the guide's row: `717.4 0.0 24 28.80 1.296 2.536 0.0141 0.296`. The 764 core gave its own identifier. A bad `--data` path gave one `error:` line and exit code 2.
- **Guide examples.** All 37 `python` blocks ran, and every "You should see" held. Among them:
  - `22 (60,) 17` in the new section 13.10;
  - `[0] True` for the diagnostics;
  - `(75,) (75, 8, 60)`;
  - `[0.] [0]` without `fresh`;
  - `182 140` and `(3, 8, 140)` for the 560 core.
- **Test suites.** The whole suite gave `228 passed, 1 skipped`. The model-only run gave `406 passed, 8 skipped`, bit-identical on numpy 2.5.5, which is a newer numpy than the baseline's. The skip reasons are those in the guide's table.
- **Manual figures and text against the model.**
  - Section 4.1 and Figure 1 match the model: 22 cells, 17 bladed (1 center, 8 on a symmetry plane, 8 interior), 10 rod groups and 11 unrodded nodes. Figure 1's 11 hatched nodes are the model's unrodded nodes.
  - Figure 4 matches the variants: 44/39 cells for 560 and 62/52 for 764.
  - Figure 2's BOC peak is 1.54, which is `rpf_states[0,0].max()` = 1.537.
  - Figure 3 shows the cycle ending at 717 EFPD, which is 18.33 GWd/t, with R = 0.0106. Its caption now describes the extension line.
  - The SDM of +0.0141 meets the limit, as section 11 says.
- **Decision text.** No "decision #" id and no PENDING mark remains in the shipped Markdown.

**What confused me or was wrong.** Recorded as F-0381:
1. **Test count.** The guide's model-only count is stale: it says 405 (397 passed); I got 414 (406 passed).
2. **Glossary map count.** The glossary still says "eight maps" in "Map" and "Project lead". The docs now say five.
3. **Section 12 bullet.** It still says `pbpr`, `cv` and `E_target` drift beyond their limits, which contradicts 15.2.
4. **Rod group definition.** The glossary says a rod group is "two" cells, but 3 of the 10 groups are a single cell.

## Programmer's manual, read as a downstream developer

I read it as someone adding a simulated-annealing optimizer or changing the rod search.

**What worked.**
- **Theory to code.** Sections 4 to 13 and the map in Table 3 take each equation of the manual to a named function, its data keys and its shapes. I could follow every row into `toybwr/model.py`. The four places of 8.2 are where the manual says (the rod map, the group means, the cold rodded map and the stuck-rod score).
- **Public interface.** `toybwr.__all__` has the 14 names of section 2. All 44 attributes of Table 6 exist on a built model, and the signatures of the public methods match.
- **Which tests to extend.** Table 2 and the "Which tests to extend" table name real files, and the count in section 18, 406 passed and 8 skipped, is right.
- **The optimizer example.** The random-search example of section 17 printed exactly the documented output in 0.7 s. It ends with `L_efpd 545.7 cv 0.0`.
- **`cell` and `cell_bladed` from GA-style code.** I wrote a small GA with region crossover over the bladed cells, on candidate ids. It ran for 5 generations with healthy diagnostics. I also checked through `rod_fraction` that unbladed nodes are never rodded (largest fraction 0.0, against 1.0 on bladed nodes).

**What confused me.** Recorded as F-0381 items 5 to 9:
- **Discoverability.** No document links to the programmer's manual, so its readers will not find it (item 5).
- **Crossover regions.** Section 8.4 says the GAs "exchange whole cells", but it does not say whether to include unbladed cells. It also does not say that copying a cell's candidate ids between parents creates duplicates, which `evaluate_patterns` rejects. My first crossover failed for that reason, and I had to write a repair step. Reading `ssga/reference_ga.py` showed that the reference GA uses every cell, bladed or not, and avoids duplicates through its own genome (item 6).
- **`cell_group` of −1.** It is a valid numpy index and silently selects the last rod group (item 7).
- **Concurrency.** Section 17 never says that `ToyBWR` is not thread-safe. Only the class docstring says so (item 8).
- **Naming.** "User manual" in the programmer's manual means the theory manual, which the other documents call "the manual" (item 9).

**Smaller friction (no item).**
- Section 17's example says "run it from the repository root". If you save it as a file outside the root and run `python file.py` from the root, the import fails (`No module named toybwr`), because Python looks in the script's folder. Pasting it into Python, or saving it in the root, works.
- `help(toybwr.ToyBWR)` and the code comments cite internal specification and decision ids. For a developer reading the code, this is acceptable.
