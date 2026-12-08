---
id: BUILD-T-M4.8-7-PDF-PROTOTYPE
type: build-note
author_role: engineer
milestone: M4.8
version: 1
status: draft
owner: team
inputs: [D-0024 item 5, "docs/bwr-toy/manual/ (workspace copy, read in place)", "docs/bwr-toy/manual/build_pdf.py", "docs/bwr-toy/manual/manual.css"]
visible_to: [team-lead, engineer, writer, test-engineer, qa-reviewer, release-manager]
---

# Build note T-M4.8-7 (PDF build prototype, D-0024 item 5)

## What was asked

Build the PDF from the Writer's workspace manual with `build_pdf.py`, in a scratch copy, off the critical path. Report anything missing and the page breaks in the provenance tables. Do not commit the PDF: T-M4.8-7 commits the docs and the PDF together, with figures 2 and 3 redrawn on 2.0.0.

## What I did

1. I copied the workspace folder `docs/bwr-toy/manual/` to a scratch folder outside the repository. The source `bwr-toy-manual.md` has SHA-256 `6a36b25a…1e76`. `build_pdf.py` and `manual.css` are byte-identical to the copies on `toybwr-hardening`.
2. I installed the Node packages in a scratch folder outside the repository: `npm install playwright@1.49.1 katex@0.16.11`, with `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1`. I pointed `NODE_PATH` at that folder.
3. `npx playwright install chromium` failed with "Download failure". The machine cannot fetch Playwright's own Chromium.
4. In the scratch copy only, I changed one line of `build_pdf.py`: `chromium.launch()` became `chromium.launch({ channel: 'chrome' })`. Playwright then uses the installed Google Chrome.
5. I ran `NODE_PATH=<scratch>/node_modules python build_pdf.py`. It wrote the PDF in about 4 s, with no pandoc or KaTeX error.

Tools used: pandoc 3.1.3, Node 22.23.5, npm 10.9.9, Google Chrome (HeadlessChrome 158), DejaVu fonts.

## Result

- 63 pages, US Letter.
- All 4 figures are embedded. They are the workspace figures as they stand, not redrawn.
- The equations are typeset: the KaTeX fonts are embedded, and the text holds no raw TeX.
- The text holds no replacement characters (U+FFFD).
- Fonts:
  - Georgia is not installed, so the body falls back to DejaVu Serif, as `manual.css` allows.
  - The headings use DejaVu Sans and the code uses DejaVu Sans Mono.
  - The page footer uses the system sans-serif (Inter), which is embedded.
- The text still holds 17 "PENDING" markers. Those are the Writer's, for T-M4.8-7.

## Missing or needed for the T-M4.8-7 build

1. **Browser.** `build_pdf.py` needs either Playwright's Chromium, which needs a download this machine cannot make, or a change to use the installed Chrome (`channel: 'chrome'`). The repository script is unchanged. F-0310 item 5 asks for one of the two.
2. **Node packages.** `playwright` and `katex` are not installed globally. The script's docstring says `require('playwright')` "resolves globally in the build environment", but here it does not. Setting `NODE_PATH`, or setting `KATEX_DIR` for KaTeX, works.

## Page breaks in the provenance tables (section 5)

| Page | What is on it |
|---|---|
| 12 | Section 5's introduction and "How to read the tables", then about two thirds blank. The table 5.1 is pushed to page 13. |
| 13 to 17 | Table 5.1 (rows 1 to 14). The header row repeats on each page. **Rows split across pages**: the Reasoning text of rows 4, 7 and 10 continues at the top of pages 14, 15 and 16 in an otherwise empty row. |
| 18 | The heading "5.2 Model form" and its one sentence alone; the rest of the page is blank. |
| 19 | Table 5.2 (rows 15 to 20). |

**Cause.** `manual.css` sets `table { page-break-inside: avoid }`. Chrome cannot keep a table that is taller than a page together, so it moves the table to a new page and then splits it anyway. This leaves the blank space on pages 12 and 18.

**Column widths.** The `Data key` column holds unbroken code strings, such as `fuel_types.<T>.k0, .k_peak, …`, so it takes about a fifth of the width. The Reasoning column is then about a twelfth, so each row runs to 20 or more short lines.

**Options for T-M4.8-7.** These are not tried, and none is in the repository.
- Allow page breaks inside long tables, for example `page-break-inside: auto` on the two provenance tables.
- Let code in table cells wrap (`td code { word-break: break-all; }` or `overflow-wrap: anywhere`).
- Give the Reasoning column a minimum width.

## Files

- The PDF and the edited `build_pdf.py` are in my scratch folder only. They are not committed and not in the workspace, as asked.
- Nothing in the repository or the workspace manual was changed by this prototype.
