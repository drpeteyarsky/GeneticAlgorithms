---
id: BUILD-T-M4.7-6
type: build-note
author_role: engineer
milestone: M4.7
version: 1
status: draft
owner: team
inputs: [D-0019, SPEC-COMP-M4.7-PROV v1 section 4, DOCS-FRAG-M4.7-provenance-and-rationale v2 (row 11), SPEC-COMP-M4.4-STAMP 3.1]
visible_to: [team-lead, engineer, writer, test-engineer, qa-reviewer]
---

# Build note T-M4.7-6: the data `about` strings

## Commit

`aa27be7` on `toybwr-hardening` (parent `afba95a`). Six files, one line each: `toybwr/data/bwr_toy_data{,_560,_764}.json` and the same three in `ssga/data/`.

## The new string (240 core; the 560 and 764 files differ only in the core size)

> Made-up toy BWR data, 240-assembly core (quarter core, mirror symmetry). Not a real plant. Units in keys. Hot lattice k-inf curves are for about 45% void, rods out; every fuel type carries gadolinium. Sources for every input: see the manual, 'Where the model inputs come from'.

Source of each part:

| SPEC-COMP-M4.7-PROV 4.2 item | Text | From |
|---|---|---|
| 1. What the file is | "Made-up toy BWR data, 240-assembly core … Units in keys." | the existing string, unchanged |
| 2. Void condition | "Hot lattice k-inf curves are for about 45% void, rods out" | the fragment's provenance table, row 11 ("at about 45% void, rods out"); it was "roughly representative of 45% void" |
| 3. Pointer | "Sources for every input: see the manual, 'Where the model inputs come from'." | 4.2 item 3, word for word |

The Writer's fragment holds no ready-made `about` string, so I kept the existing text and changed only items 2 and 3. "every fuel type carries gadolinium" is kept from the existing string. The Writer and QA may want to check the wording (K4).

## Checks

| Check | Result |
|---|---|
| Canonical data hash (5.3, `about` removed), before and after | unchanged: `45cbb63666ac…`, `fc2c1902f102…`, `4aca1f6e3775…` (equal to SPEC-COMP-M4.4-STAMP 3.1) |
| Raw file SHA-256 | changes (for example `5d7719ef…` to `16dd9a57…` for the 240 file), as 4.3 expects |
| `toybwr/data/` against `ssga/data/` | byte-identical (`cmp`) |
| Lock and data-copy guard (`tests/test_bwr_toy_regression.py`, `tests/test_bwr_toy_data_copies.py`), on a `git archive` export of `aa27be7`'s tree | 24 passed, 1 skipped |
| `python -m pytest tests` / `toybwr/tests`, same export | 144 passed, 41 skipped / 156 passed, 210 skipped; the same counts as the parent `afba95a` |

The commit message records the same checks.
