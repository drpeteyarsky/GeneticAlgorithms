# Toy BWR Core Models: Narrated Presentation

This presentation covers model version 2.0.0 of the toy BWR core model; to rebuild it, run the two commands at the end of this file and then render the video as described there.

Where slide 12 and its narration say that the two larger reference patterns reach "at least 880 EFPD" (effective full-power days), read this instead: both are still critical at the end of the 7-step window, and in model version 2.2.0 their cycle lengths are extrapolated past it, to 1081.68 EFPD (560 assemblies) and 1146.28 EFPD (764 assemblies).  An extrapolated cycle length overestimates the cycle length, more the further it reaches, so these numbers say that the two patterns are very reactive, not how long their cycles are (the manual, Section 4.7 and Appendix H.9).

The purpose of this folder is to hold a short narrated presentation of the toy boiling water reactor (BWR) core model, the package `toybwr`.  The presentation covers the power distribution, the fuel loading, the control-rod patterns, and how the burnup calculation determines the cycle energy in effective full-power days (EFPD).  It stands apart from any optimization method, as does the model manual in `docs/bwr-toy/manual/`.

| File | Contents |
|---|---|
| `toy-bwr-core-models.mp4` | Narrated video, 13 slides |
| `toy-bwr-core-models-slides.pdf` | The slides |
| `narration.md` | The narration, one block per slide, separated by `---` |
| `make_slide_figures.py` | Draws every figure from the model and the data files in `toybwr/data/` |
| `build_slides.py` | Renders the slides to `slides/slide-NN.png` and the PDF |
| `figures/` | The figures |

Every figure comes from the model itself.  The script `make_slide_figures.py` follows the reference loading pattern of each core state by state through the public methods that the model's cycle calls (`haling_shape`, `state_solve` and `critical_search`), so that the exposure and the rod insertion of every node can be drawn.  It checks that the traced k-eff, rod positions, power shapes and exposures match `evaluate_patterns`.  It takes the control cells from the model (`cell` and `cell_bladed`) and draws the edge assemblies without a blade hatched, as Figure 1 of the manual does.

To rebuild from the repository root:

```
python docs/bwr-toy/presentation/make_slide_figures.py
CHROME_PATH=/path/to/chromium python docs/bwr-toy/presentation/build_slides.py
```

The developers rendered the video from `slides/` and `narration.md` with a Kokoro text-to-speech voice (`am_onyx`, speed 1.1) at 1920 × 1080 and 30 frames per second.
