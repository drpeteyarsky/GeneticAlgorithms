# Presentation change note

This file records the revisions of the narrated presentation in this folder.  It is a workspace record.  It does not ship.

## Rebuild on version 2.0.0 (D-0039, T-M6-4, decision #23), Technical Writer

- **Basis.**  Copies of `narration.md`, `build_slides.py` and `README.md` from `/home/user/ga-team/docs/bwr-toy/presentation/` (the PR branch).  The slide count stays 13, and `narration.md` holds 13 blocks.
- **Content changes.**
  - Slide 3: the control-cell layout of 2.0.0 (blades centered on the core, edge cells without a blade, 22/17/11).
  - Slides 7 and 8: the rod rule of 2.0.0 (Haling target, octant rod groups, ceiling band, hot blade worth 0.22).
  - Slide 11: the bundle power limit and PBPR replace MFLCPR.  The figure is `fig-pbpr.png` (name to confirm with the Engineer).
  - Slide 12: the larger cores' PBPR and SDM.
  - Slide 13: the five directions of the manual's Section 14.
  - The footer names the package `toybwr`, not `ssga/bwr_toy.py`.
- **Text-to-speech spellings** in `narration.md`: "k-infinity", "k-effective", "effective full-power days", "one" for 1.000, "delta-k", "peak bundle power ratio" (never the bare acronym), "shutdown margin", and "beginning of the cycle" for BOC.
- **README.**  The "describes the original model" note is replaced by one line: what the presentation covers (2.0.0) and how to rebuild it.  The model is now named as the package `toybwr`, and the figure data as `toybwr/data/`.  The video's duration is dropped until the video is rendered again.
- **Formerly pending (F-0403).**  The ARO BOC peak (slide 6) and the exposure gains (slide 9) now trace to the Engineer's figure table, `build/logs/D-0039-eng/make_slide_figures.log`.  The slides and narration that ship already carry these values; only this record lagged.

## README note on slide 12 (D-0048, T-MC01-6g), Technical Writer

- **README.**  After the first paragraph, one note: slide 12 and its narration say the two larger reference patterns reach "at least 880 EFPD"; they reach the 880 EFPD cap of the 7-step window, and their cycle length can be shorter (manual Section 4.7).  The developers followed the 560 and 764 reference loadings for 11 steps and found 839.32 and 870.01 EFPD (F-0650).
- **Not changed.**  `narration.md`, `build_slides.py`, the slide PDF and the video stay as built on 2.0.0.  They are corrected at the next rebuild of the presentation (F-0672, with F-0464).
- **Provenance.**  The row "At least 880 EFPD (560 and 764 reference)" below records what slide 12 says.  Manual Table B-1 now reads "880 EFPD (the cap)".

## README note on slide 12 for 2.2.0 (D-0050, T-MC02-6), Technical Writer

- **README.**  The note on slide 12 now gives the 2.2.0 cycle lengths of the 560 and 764 reference patterns, 1081.68 and 1146.28 EFPD (manual Appendix H.9, from the `_2.2.0` baseline), says that both are extrapolated past the 7-step window, and says that an extrapolated length overestimates the cycle length (manual Section 4.7).  The 2.1.0 wording, "the 880 EFPD cap", no longer holds, because version 2.2.0 has no cap.
- **Not rebuilt.**  The slides, the narration and the video are unchanged and still say "at least 880 EFPD" on slide 12; the README note corrects them until the next rebuild (finding F-0821).

## Provenance of every number

"Manual" is `docs/bwr-toy/manual/bwr-toy-manual.md` (sections as restructured).  CALC-014 is v2.1 (`build/calcs/CALC-014-final-version-report.ipynb`); "cell n" is its notebook cell.  A number appears on the slide, in the narration, or both.

| Number | Slide | Source |
|---|---|---|
| Model version 2.0.0 | 1 | Manual Section 1 |
| 240, 560 and 764 assemblies | 1, 3, 12 | Manual Section 1; Appendix B |
| About 2 to 3 ms per pattern (base core, batches) | 2 | Manual Section 1; Table B-1 |
| 60 of 78 candidates | 2, 5, 13 | Manual Section 4.1, Table 2 |
| 7 steps of 2.5 GWd/t; eight states; 0 to 17.5 GWd/t | 2, 9 | Manual Section 4.6 |
| k-eff 1.000 (critical; cycle end) | 2, 7, 10, 13 | Manual Sections 4.5 and 4.7 |
| 60 nodes in the quarter core | 3 | Manual Section 4.1 |
| Node width 15.24 cm | 3 | Manual Section 4.1, Table 4 |
| 1, 2 and 4 quarter-core nodes per cell; four assemblies per bladed cell | 3 | Manual Section 4.1 |
| 22 cells, 17 bladed, 11 nodes never rodded (base core) | 3 | Manual Section 4.1; CALC-014 cell 39 ("Cells ... 240: 22/17/11") |
| About 45 percent void | 4 | Manual Section 4.3 |
| Type A burnout at 12 GWd/t; Table 3 values (1.04, 12.0, 1.21, 0.0090; 1.07, 9.0, 1.17, 0.0095) | 4 | Manual Section 4.3, Table 3 |
| 8 and 5 Gd rods | 4 | Manual Table 2 |
| Cold swing 0.030 − 0.0003 E | 4 | Manual Section 4.3, Equation 2 |
| 15 fresh A, 15 fresh B (30 fresh), 24 once-burned, 24 twice-burned | 5 | Manual Table 2 |
| 15 to 19 and 31 to 37 GWd/t | 5 | Manual Appendix B.1, item 2 (base ranges) |
| 40 percent reload; 24 of 60 fresh; 12 outer-boundary positions | 5 | Manual Section 4.1 |
| Fresh-fuel cost 28.80 M$ | 5 | Manual Section 4.1 |
| Albedo 0.85 | 6 | Manual Table 4 |
| ARO k-eff 1.062 at BOC (reference) | 6, 10 | Manual Section 11; CALC-014 cell 12 (keff state 0, 1.062163) |
| ARO BOC peak 1.84 | 6 | `make_slide_figures.py` at the tag; figure table `build/logs/D-0039-eng/make_slide_figures.log` (fig-power-boc, fig-power-aro: 1.84) |
| 10 rod groups | 7 | Manual Section 4.5 |
| Band width w = 0.4 | 7 | Manual Section 4.5, Equation 7 |
| Hot blade worth 0.22 | 7 | Manual Section 4.5, Equation 8 |
| Search tolerance ± 0.0005 | 7 | Manual Section 4.5 |
| Center blade fully inserted at BOC | 7 | Manual Section 11; CALC-014 cell 20 (BOC fraction 1.00 at the center) |
| 37 of 60 nodes rodded at BOC | 7 | CALC-014 cell 20 ("rodded nodes 37") |
| Rodded BOC peak 1.54 | 7 | Manual Section 11; CALC-014 cell 20 (max 1.537) |
| x 0.42 to 0.46 (states 0 to 5), 0.37 (state 6), 0.18 (state 7) | 8 | CALC-014 cell 12 (rod_x 0.463736, 0.450498, 0.432272, 0.420699, 0.461949, 0.457330, 0.370408, 0.175002) |
| 5 nodes rodded at 17.5 GWd/t | 8 | CALC-014 cell 20 ("rodded nodes 5") |
| Rodded peak 1.5 to 1.8 up to 15 GWd/t; Haling target peak 1.52 | 8 | Manual Section 11 |
| Exposure gained over the cycle: fresh 15–26, once-burned 10–22, twice-burned 8–12 GWd/t | 9 | `make_slide_figures.py` at the tag; figure table `build/logs/D-0039-eng/make_slide_figures.log` (fig-burnup: 14.6–26.2, 10.2–22.3, 8.0–12.2) |
| 0.18 tHM; 4.6 MWt; 39.13 EFPD per GWd/t | 10, 11, 13 | Manual Section 4.7, Equation 11 |
| Target 620 EFPD = 15.84 GWd/t | 10 | Manual Section 4.7 |
| k-eff peak 1.073 | 10 | CALC-014 cell 12 (keff state 3, 1.072743) |
| Crossing at about 18.3 GWd/t | 10 | Manual Section 11 |
| 717 EFPD; 97 EFPD past the target | 10 | Manual Section 11; CALC-014 cell 12 (L_efpd 717.42) |
| Bundle power limit 9.0 MWt; limit at a relative power of 1.96 | 11 | Manual Section 4.8 (1.957) |
| SDM limit 0.010 Δk | 11 | Manual Section 4.9 |
| Cold blade worth 0.16 | 11 | Manual Section 4.9 |
| PBPR 1.296; peak 2.54 at 17.5 GWd/t | 11, 12 | Manual Section 11; CALC-014 cell 12 (pbpr 1.29642) and cell 20 (state 7, max 2.536) |
| SDM +0.0141 Δk | 11 | Manual Section 11; CALC-014 cell 12 (sdm 0.0140827) |
| At least 880 EFPD (560 and 764 reference) | 12 | Manual Appendix B.3, Table B-1 |
| Dominance ratio 0.927 → 0.972 | 12 | Manual Table B-1 |
| PBPR 1.337 and 1.557 (560 and 764 reference) | 12 | Manual Appendix B.3, Table B-1; CALC-014 cell 39 |
| Every reference SDM meets the limit | 12 | Manual Appendix B.3 (+0.0141, +0.0212, +0.0234 Δk) |
| Five directions of future work | 13 | Manual Section 14 |
