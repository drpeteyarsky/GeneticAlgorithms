---
id: QA-REVIEW-M6-presentation
type: review
author_role: qa-reviewer
milestone: M6
version: 1
status: in-review
owner: team
inputs: ["D-0039 (T-M6-7)", "log/decisions.md row 23", "docs commit 5, d66ef30 (parent 7a5a22f), read by git archive", "tag 2.0.0 (dbafa59), read by git archive", "build/logs/D-0039-eng/docs-commit-5.txt", "build/logs/D-0039-eng/make_slide_figures.log", "docs/bwr-toy/presentation/CHANGES.md (workspace, provenance table)", "build/calcs/CALC-014-final-version-report.ipynb v2.1", "build/calcs/CALC-015-before-after-control-cells.ipynb v1.1", "docs/bwr-toy/manual/bwr-toy-manual.md at d66ef30"]
visible_to: [team-lead, writer, engineer, qa-reviewer, liaison, release-manager]
---

# QA review QA-REVIEW-M6-presentation of the rebuilt presentation (T-M6-7)
Verdict: **pass with one polish fix** (F-0403, a record only; nothing shipped changes)

The presentation in `d66ef30` describes model 2.0.0. Every number on the 13 slides and in the 13 narration blocks traces to the model at the tag, CALC-014 v2.1 or the manual. The figures regenerate byte for byte from the committed script and take the cells from the model. Nothing of the old model is left. The video's slides, order and timing match the slides PDF and the narration. The one fix is in the Writer's unshipped provenance table: two rows still say "Pending", and one gives the wrong ranges.

## 1. What I reviewed, and on what

- **The commit.** `d66ef30` (parent `7a5a22f`) changes only `docs/bwr-toy/presentation/`:
  - the README, `build_slides.py`, `make_slide_figures.py` and `narration.md`;
  - the slides PDF (13 pages) and the MP4;
  - eight changed figures, plus `fig-pbpr` added and `fig-mflcpr` deleted.
- **How I worked.** I used `git archive` exports of `/home/user/ga-team` and made no git writes. The slides are images in the PDF, so I read the slide text from `build_slides.py` and checked the rendered pages against it.

## 2. Numbers

- **The two numbers with no other source, checked against the model at the tag.** I used my own code on an export of `2.0.0`.
  - **The all-rods-out BOC peak, 1.84.** The reference pattern's `rpf_boc` maximum is 1.8426. A direct all-rods-out hot solve of the BOC map gives the same, with k-eff 1.06216.
  - **The exposure gained by the end of the cycle.** From `E_states`, state 0 to state 7 (17.5 GWd/t):

    | Batch | Nodes | Gain (GWd/t) | Slide and narration |
    |---|---|---|---|
    | Fresh | 24 | 14.62 to 26.17 | 15–26 |
    | Once-burned | 24 | 10.24 to 22.28 | 10–22 |
    | Twice-burned | 12 | 7.95 to 12.16 | 8–12 |

- **Slide by slide.**
  - **Slide 2:** "about 2 to 3 ms" (manual).
  - **Slide 3:** 22/17/11 (model).
  - **Slide 4:** the fuel table: A 1.04, 12.0, 1.21, 0.0090; B 1.07, 9.0, 1.17, 0.0095; the cold swing 0.030 − 0.0003 E (data file and manual Table 3).
  - **Slide 5:**
    - 60 of 78 candidates; 15 + 15 fresh; 24 once-burned at 15.17 to 18.81 GWd/t; 24 twice-burned at 31.01 to 36.72 GWd/t;
    - 24 fresh positions and 12 boundary positions;
    - 28.80 M$.
  - **Slide 6:** albedo 0.85; k-eff 1.062.
  - **Slide 7:**
    - 10 rod groups; w = 0.4; 0.22 hot worth; ± 0.0005 tolerance;
    - at BOC: center blade fully in, 37 of 60 nodes rodded, rodded peak 1.537.
  - **Slide 8:**
    - x is 0.464, 0.450, 0.432, 0.421, 0.462, 0.457, then 0.370 and 0.175;
    - 5 nodes are rodded at 17.5 GWd/t;
    - the rodded peak is 1.47 to 1.82 up to 15 GWd/t ("about 1.5 to 1.8");
    - the Haling target peak is 1.519.
  - **Slide 10:** 39.13 = 1000 × 0.18 / 4.6; 620 EFPD = 15.84 GWd/t; k-eff 1.062 → 1.073; 18.3 GWd/t; 717 EFPD, 97 past the target.
  - **Slide 11:** 9.0 MWt = a relative power of 1.96; SDM ≥ 0.010; cold worth 0.16; PBPR 1.296 with a peak of 2.54 at 17.5 GWd/t; SDM +0.0141.
  - **Slide 12:** ≥ 880 EFPD; dominance ratio 0.927 → 0.972; PBPR 1.296, 1.337, 1.557; every reference SDM meets the limit (manual Table B-1 and Appendix B.3; CALC-014).

  The narration repeats the same numbers, and adds 15.24 cm and "burns out at 12 GWd/t" (data file).
- **Provenance table.** Its other rows agree. The two "Pending" rows and the wrong gains row are F-0403.

## 3. Figures

- **Regenerated.** I ran `make_slide_figures.py` from the commit on a fresh export of the tag `2.0.0`. All 10 figures are byte-identical to the committed ones. Its printed figure table is identical to the Engineer's `make_slide_figures.log`.
- **Cells from the model.** The script reads `m.cell`, `m.cell_bladed` and `m.n_cells`. There is no copy of the cell rule: no `// 2` and no `% 2` cell arithmetic.
- **What I looked at.**
  - **`fig-cores`:** 22/17, 44/39 and 62/52 cells, with the never-rodded edge cells hatched.
  - **`fig-power-boc`:** ARO peak 1.84; rodded at x = 0.46 with peak 1.54; blades drawn as crosses on cell corners, centered on the core, with the unbladed cells hatched.
- **Old model gone.**
  - `fig-mflcpr.png` is deleted.
  - The shipped presentation text (README, narration, both scripts) contains no "MFLCPR", "MCPR", "OLMCPR", "CPR", `ssga`, "shift" or "156".
  - 0.16 appears only as the cold blade worth on slide 11, which is correct. The hot worth is 0.22 everywhere.
  - The README's old pre-2.0.0 note is replaced, and the README now points to `toybwr/data/`.

## 4. Narration against the slides, and the MP4

- **Blocks and slides.** `narration.md` has 13 blocks, and the PDF has 13 pages. Each block covers its slide's subject in order: title, pipeline, cores and cells, k-inf, loading, power, rods, rods through the cycle, burnup, cycle energy, limits, larger cores, summary.
- **Streams.** The video is h264 1920×1080 at 30 fps, 581.533 s, and the audio is AAC, 581.525 s. The two lengths agree to 8 ms.
- **Slide changes.** Scene detection finds 12 changes, at 34.6, 73.4, 125.3, 164.0, 204.5, 243.8, 298.6, 341.2, 379.8, 431.5, 488.6 and 539.0 s, so there are 13 slides. Each change falls inside one of the longer pauses in the audio, about 1.5 s each, found with silencedetect at −40 dB. So each slide changes between narration blocks.
- **Pacing.** Each block's word count over its slide's duration gives 160 to 194 words per minute. That is steady, so no block is cut short or runs onto the next slide.
- **Spot-check.** I extracted frames at 99 s, 271 s and 460 s and compared them with PDF pages 3, 7 and 11. Each frame matches its own page (mean pixel difference 0.9 to 1.6 out of 255) and not the others (12.7 to 22.1).
- I could not listen to the audio. Its level is normal: mean −19.2 dB, peak −1.2 dB.

## 5. Ids and validity

- **Ids.** No finding, dispatch, task, spec or CALC id, and no decision number, PENDING or "centre", appears in the README, the narration or the two scripts.
- **Validity.** `git diff --name-only dbafa59 d66ef30` lists only `docs/` and `README.md`. The README change is the programmer's manual row from `74b4848`.
- **Must-not-ship.** `git ls-tree` holds no `CHANGES.md`, `slides/` folder, `__pycache__`, `.pyc` or `.html`.

## Findings

| ID | Type | Severity | Routed to | Summary |
|---|---|---|---|---|
| F-0403 | docs | polish | writer | The workspace provenance table (CHANGES.md) still marks the 1.84 peak and the batch gains "Pending", and gives the gains as 16–25 / 11–18 / 8–12. The slides, the narration and the model say 15–26 / 10–22 / 8–12. Record only |
