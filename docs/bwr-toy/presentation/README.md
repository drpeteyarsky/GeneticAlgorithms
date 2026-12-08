# Toy BWR Core Models: Narrated Presentation

> **Note on model version 2.0.0.**  This presentation describes the original model, before version 2.0.0, and its control-cell layout, in which the blades were shifted by one assembly from the core center and every edge cell had a blade.  Version 2.0.0 corrects the control cells: the blades are centered on the core, and an edge cell with fewer than four assemblies has no blade and is never rodded.  The slides, the narration and the video are unchanged, so their control-cell figures and their numbers are those of the original model.  For the model as it is now, see the manual in `docs/bwr-toy/manual/` (Section 4.1 and Section 13).

The purpose of this folder is to hold a short narrated presentation of the toy boiling water reactor (BWR) core models in `ssga/bwr_toy.py`.  The presentation covers the power distribution, the fuel loading, the control-rod patterns, and how the burnup calculation determines the cycle energy in effective full-power days (EFPD).  It stands apart from any optimization method, as does the model manual in `docs/bwr-toy/manual/`.

| File | Contents |
|---|---|
| `toy-bwr-core-models.mp4` | Narrated video, 13 slides, approximately 8.5 minutes |
| `toy-bwr-core-models-slides.pdf` | The slides |
| `narration.md` | The narration, one block per slide, separated by `---` |
| `make_slide_figures.py` | Draws every figure from the model and the data files in `ssga/data/` |
| `build_slides.py` | Renders the slides to `slides/slide-NN.png` and the PDF |
| `figures/` | The figures |

Every figure comes from the model itself.  The script `make_slide_figures.py` follows the reference loading pattern of each core state by state with the same steps as `ToyBWR.evaluate_patterns`, so that the exposure and the rod insertion of every node can be drawn, and it checks that the traced k-eff and power shapes match `evaluate_patterns`.

To rebuild from the repository root:

```
python docs/bwr-toy/presentation/make_slide_figures.py
CHROME_PATH=/path/to/chromium python docs/bwr-toy/presentation/build_slides.py
```

The developers rendered the video from `slides/` and `narration.md` with a Kokoro text-to-speech voice (`am_onyx`, speed 1.1) at 1920 × 1080 and 30 frames per second.
