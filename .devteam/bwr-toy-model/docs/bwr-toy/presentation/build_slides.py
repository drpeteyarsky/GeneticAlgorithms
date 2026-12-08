"""Build the slides of the toy BWR model presentation as 1920 x 1080 PNG images and one PDF.
Run from the repository root after make_slide_figures.py:
    python docs/bwr-toy/presentation/build_slides.py
Writes docs/bwr-toy/presentation/slides/slide-NN.png and docs/bwr-toy/presentation/toy-bwr-core-models-slides.pdf."""
import base64
import os

from playwright.sync_api import sync_playwright
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "figures")
OUT = os.path.join(HERE, "slides")
os.makedirs(OUT, exist_ok=True)


def img(name, style=""):
    data = base64.b64encode(open(os.path.join(FIG, name), "rb").read()).decode()
    return f'<img src="data:image/png;base64,{data}" style="{style}">'


CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { width: 1920px; height: 1080px; background: #ffffff; color: #191919;
       font-family: 'DejaVu Sans', 'Helvetica', sans-serif; overflow: hidden; }
.slide { position: relative; width: 1920px; height: 1080px; padding: 70px 90px 60px 90px; }
.bar { position: absolute; left: 0; top: 0; width: 1920px; height: 14px; background: #257de0; }
h1 { font-size: 56px; font-weight: 700; letter-spacing: -0.5px; margin-bottom: 10px; }
h2 { font-size: 30px; font-weight: 400; color: #555; margin-bottom: 40px; }
.cols { display: flex; gap: 60px; align-items: center; height: 820px; }
.left { flex: 0 0 640px; }
.right { flex: 1; display: flex; justify-content: center; align-items: center; }
.right img { max-width: 100%; max-height: 800px; }
ul { list-style: none; }
li { font-size: 31px; line-height: 1.35; margin-bottom: 26px; padding-left: 34px; position: relative; }
li:before { content: ""; position: absolute; left: 0; top: 15px; width: 14px; height: 14px; background: #f47230; }
.eq { font-family: 'DejaVu Serif', serif; font-size: 30px; background: #f2f6fc; border-left: 6px solid #257de0;
      padding: 16px 22px; margin: 6px 0 26px 0; line-height: 1.5; }
.foot { position: absolute; left: 90px; bottom: 34px; font-size: 20px; color: #888; }
.num { position: absolute; right: 90px; bottom: 34px; font-size: 20px; color: #888; }
table { border-collapse: collapse; font-size: 26px; margin-top: 6px; }
td, th { padding: 8px 18px; border-bottom: 1px solid #ddd; text-align: center; }
th { color: #555; font-weight: 600; }
.flow { display: flex; flex-wrap: wrap; gap: 22px; align-items: stretch; margin-top: 30px; }
.box { width: 410px; min-height: 300px; border-radius: 14px; background: #f2f6fc; border-top: 8px solid #257de0;
       padding: 26px 26px; font-size: 32px; line-height: 1.3; }
.box b { display: block; font-size: 22px; color: #257de0; margin-bottom: 8px; letter-spacing: 1px; }
.box.loop { border-top-color: #f47230; } .box.loop b { color: #f47230; }
.box.end { border-top-color: #2e9e6a; } .box.end b { color: #2e9e6a; }
.title { display: flex; flex-direction: column; justify-content: center; height: 940px; }
.title h1 { font-size: 80px; line-height: 1.1; margin-bottom: 30px; }
.title h2 { font-size: 38px; margin-bottom: 60px; }
.sum li { font-size: 38px; margin-bottom: 40px; }
.title p { font-size: 28px; color: #666; }
"""

FOOT = "Toy BWR core-loading model 2.0.0 · package toybwr · manual: docs/bwr-toy/manual"


def page(body, n):
    return (f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='slide'>"
            f"<div class='bar'></div>{body}" + (f"<div class='foot'>{FOOT}</div><div class='num'>{n}</div>" if n > 1 else "")
            + "</div></body></html>")


def bullets(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def two(title, sub, left, fig, left_w=640):
    return (f"<h1>{title}</h1><h2>{sub}</h2><div class='cols' style='height:{820 - 60}px'>"
            f"<div class='left' style='flex:0 0 {left_w}px'>{left}</div><div class='right'>{fig}</div></div>")


S = []
# 1 title
S.append("<div class='title'><h1>Toy BWR Core Model</h1>"
         "<h2>Power distribution, fuel loading, rod patterns, and how burnup sets the cycle energy</h2>"
         "<p>Model version 2.0.0 · 240-assembly base core, with 560- and 764-assembly variants</p>"
         "<p style='margin-top:14px'>December 2026</p></div>")
# 2 pipeline
S.append("<h1>One evaluation, step by step</h1><h2>A chain of simple physics models, about 2 to 3 ms per pattern in the base core</h2>"
         "<div class='flow'>"
         "<div class='box'><b>1 · LOAD</b>Decode the loading pattern: which 60 of 78 candidates, and where</div>"
         "<div class='box'><b>2 · REACTIVITY</b>Hot k-inf of each assembly from fuel type and exposure (two-mode linear reactivity)</div>"
         "<div class='box'><b>3 · POWER</b>All-rods-out k-eff and flux from 2D one-group coarse-mesh diffusion</div>"
         "<div class='box'><b>4 · RODS</b>Critical search: rod groups where power most exceeds the Haling target, until k-eff = 1.000</div>"
         "<div class='box loop'><b>5 · LIMIT</b>Peak bundle power ratio (PBPR) on the rodded power shape</div>"
         "<div class='box loop'><b>6 · DEPLETE</b>Burn each node by its rodded power; repeat steps 2 to 5 for 7 steps of 2.5 GWd/t</div>"
         "<div class='box end'><b>7 · CYCLE LENGTH</b>Exposure where all-rods-out k-eff falls to 1.000, converted to EFPD</div>"
         "<div class='box end'><b>8 · SHUTDOWN</b>Cold SDM at BOC with one stuck control cell</div>"
         "</div>")
# 3 cores and control cells
S.append("<h1>Three core sizes</h1><h2>Quarter core with mirror symmetry; one node per assembly; blades centered on the core</h2>"
         "<div style='display:flex;justify-content:center;margin-top:10px'>" + img("fig-cores.png", "height:470px") + "</div>"
         "<div style='margin-top:26px'>" + bullets([
             "Base core: 240 assemblies (60 in the quarter), the main problem; variants of 560 and 764 assemblies keep the same physics, fuel and rules",
             "Control cell: the four assemblies around one cruciform blade; the center cell holds 1 quarter-core node, a plane cell 2, an interior cell 4",
             "Edge cells with fewer than four assemblies have no blade: base core 22 cells, 17 bladed, 11 nodes never rodded"]) + "</div>")
# 4 kinf
S.append(two("Assembly reactivity", "Two-mode linear reactivity model at about 45% void, rods out",
             bullets(["Every assembly carries Gd: k-inf rises as the poison burns out, then falls linearly",
                      "Type A (8 Gd rods) starts lower, peaks later and higher than type B (5 Gd rods)",
                      "Cold k-inf adds a swing of 0.030 − 0.0003 E",
                      "No void feedback yet: node k-inf does not change with node power"])
             + "<table><tr><th>Type</th><th>k₀</th><th>E<sub>bo</sub></th><th>k<sub>peak</sub></th><th>b</th></tr>"
               "<tr><td>A</td><td>1.04</td><td>12.0</td><td>1.21</td><td>0.0090</td></tr>"
               "<tr><td>B</td><td>1.07</td><td>9.0</td><td>1.17</td><td>0.0095</td></tr></table>",
             img("fig-kinf.png", "width:1080px"), 620))
# 5 loading
S.append(two("Fuel loading", "Reference pattern: 40% reload, checkerboard interior, burned periphery",
             bullets(["78 candidates for 60 positions: 15 fresh A, 15 fresh B, 24 once-burned (15–19 GWd/t), 24 twice-burned (31–37 GWd/t)",
                      "Fresh fuel in 24 of 60 positions, in a checkerboard with once-burned fuel",
                      "Twice-burned fuel on every outer-boundary face (12) to limit leakage",
                      "Random keys: one key per candidate, sorted; smallest keys load center-outward",
                      "Fresh-fuel cost 28.80 M$"]),
             img("fig-loading.png", "height:790px"), 820))
# 6 power
S.append(two("Power distribution", "2D one-group coarse-mesh finite-difference diffusion, one node per assembly",
             bullets(["Same D and Σ<sub>a</sub> in every node; only k-inf varies"])
             + "<div class='eq'>φ<sub>i</sub> + (L²/h²) Σ<sub>j</sub> (φ<sub>i</sub> − φ<sub>j</sub>) + β<sub>out</sub> n<sub>out,i</sub> φ<sub>i</sub> = (k<sub>∞,i</sub> / k) φ<sub>i</sub></div>"
             + bullets(["Albedo 0.85 on outer faces replaces the reflector",
                        "Power iteration (Chebyshev-accelerated) for k-eff and flux",
                        "Relative power p<sub>i</sub> = k<sub>∞,i</sub> φ<sub>i</sub>, mean 1",
                        "Reference pattern, all rods out at BOC: k-eff 1.062, peak 1.84"]),
             img("fig-power-aro.png", "height:780px"), 820))
# 7 rods
S.append(two("Rod pattern: critical search", "Rod groups go in where the power most exceeds the Haling target",
             bullets(["Haling target: the shape that reproduces itself over the cycle, once per pattern",
                      "Octant symmetry: a bladed cell and its mirror form one rod group (10 in the base core)",
                      "κ<sub>g</sub> = group ARO power / Haling target power; band w = 0.4:"])
             + "<div class='eq'>f<sub>g</sub> = min[1, max(0, (κ<sub>g</sub>/κ<sub>max</sub> − 1 + x) / w)]<br>k<sub>∞</sub><sup>rod</sup> = k<sub>∞</sub> − 0.22 f<sub>g</sub></div>"
             + bullets(["Secant search on x to k-eff = 1.000 ± 0.0005",
                        "BOC: center blade fully in, 37 of 60 nodes rodded, rodded peak 1.54"]),
             img("fig-power-boc.png", "width:1150px"), 640))
# 8 rods over cycle
S.append("<h1>Rods through the cycle</h1><h2>The search is repeated at each of the eight exposure states</h2>"
         "<div style='display:flex;justify-content:center'>" + img("fig-rods-cycle.png", "height:560px") + "</div>"
         "<div style='margin-top:20px'>" + bullets([
             "x holds at 0.42 to 0.46 while the Gd burns out, then falls to 0.37 and 0.18; at 17.5 GWd/t only 5 central nodes are rodded",
             "Rodded peak 1.5 to 1.8 up to 15 GWd/t, against a Haling target peak of 1.52",
             "Rodded nodes burn slowly and peak later: the rod-shadow effect; a one-pass rule, no sequence exchanges"]) + "</div>")
# 9 burnup
S.append("<h1>Burnup: predictor-corrector depletion</h1><h2>7 steps of 2.5 GWd/t core-average exposure; each node burns by its rodded power</h2>"
         "<div style='display:flex;justify-content:center'>" + img("fig-burnup.png", "height:580px") + "</div>"
         "<div style='display:flex;gap:50px;align-items:center;margin-top:24px'>"
         "<div class='eq' style='flex:0 0 760px;margin:0'>E<sub>i</sub><sup>(s+1)</sup> = E<sub>i</sub><sup>(s)</sup> + ½ [p<sub>i</sub><sup>(s)</sup> + p̃<sub>i</sub><sup>(s+1)</sup>] ΔE</div>"
         "<div style='font-size:29px;line-height:1.4'>Predict the end-of-step shape with its own critical search, then deplete with the mean shape.  Fresh assemblies gain 15–26 GWd/t; once-burned 10–22; twice-burned, on the periphery, <span style='white-space:nowrap'>8–12</span>.</div></div>")
# 10 cycle energy
S.append(two("Cycle energy", "Cycle ends where the hot all-rods-out k-eff falls to 1.000",
             bullets(["Linear interpolation between states (extrapolation up to two steps past the last)"])
             + "<div class='eq'>L<sub>EFPD</sub> = L × 1000 m<sub>HM</sub> / P<sub>assy</sub> = 39.13 L</div>"
             + bullets(["m<sub>HM</sub> = 0.18 tHM, P<sub>assy</sub> = 4.6 MWt",
                        "Target 620 EFPD = 15.84 GWd/t",
                        "Reference: k-eff 1.062 → 1.073 (Gd burnout), crosses 1.000 at about 18.3 GWd/t = 717 EFPD"]),
             img("fig-keff.png", "width:1100px"), 600))
# 11 limits
S.append(two("Limits", "One thermal limit (bundle power) and one shutdown limit (SDM)",
             "<div class='eq'>PBPR = max<sub>s,i</sub> p<sub>i</sub><sup>(s)</sup> P<sub>assy</sub> / P<sub>lim</sub> ≤ 1</div>"
             + bullets(["P<sub>lim</sub> = 9.0 MWt for every bundle; P<sub>assy</sub> = 4.6 MWt, so the limit is a relative power of 1.96",
                        "Cold SDM = 1 − k<sub>stuck</sub> − R ≥ 0.010 Δk; cold blade worth 0.16",
                        "Reference: PBPR 1.296 (peak 2.54 at 17.5 GWd/t), SDM +0.0141 Δk: fails bundle power only"]),
             img("fig-pbpr.png", "width:1100px"), 620))
# 12 sizes
S.append("<h1>Larger cores: longer cycles, more peaking</h1><h2>Reference patterns, BOC rodded power on one color scale</h2>"
         "<div style='display:flex;justify-content:center'>" + img("fig-sizes.png", "height:460px") + "</div>"
         "<div style='margin-top:20px'>" + bullets([
             "Less leakage: both larger reference patterns reach at least 880 EFPD",
             "Looser coupling (dominance ratio 0.927 → 0.972): local excess reactivity tilts the flux",
             "Haling rod rule holds peaking down: reference PBPR 1.296, 1.337, 1.557; every reference SDM meets the limit",
             "Void feedback would limit the tilt; the model does not have it yet"]) + "</div>")
# 13 summary
S.append("<h1>Summary and future work</h1><h2>How a loading pattern becomes a cycle length</h2><div class='cols sum' style='align-items:flex-start;height:760px'>"
         "<div class='left' style='flex:0 0 860px'>" + bullets([
             "<b>Power:</b> 2D one-group coarse-mesh diffusion, p = k<sub>∞</sub>φ",
             "<b>Loading:</b> 60 of 78 candidates; 40% reload reference pattern",
             "<b>Rods:</b> octant rod groups toward the Haling target, critical at every state",
             "<b>Burnup:</b> rodded power drives predictor-corrector depletion",
             "<b>Cycle energy:</b> all-rods-out k-eff = 1.000 → GWd/t × 39.13 = EFPD"]) + "</div>"
         "<div class='right' style='display:block'><div style='font-size:34px;font-weight:700;margin-bottom:26px;color:#257de0'>Future work</div>" + bullets([
             "Void feedback on nodal k-inf",
             "Rod pattern designed by search toward the Haling target",
             "Rerun the independent check on the current data",
             "Two-group or pin-power treatment of local peaking",
             "Per-loading convergence, so a result does not depend on its batch"]) + "</div></div>")

with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or None)
    pg = br.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
    paths = []
    for n, body in enumerate(S, 1):
        pg.set_content(page(body, n))
        pg.wait_for_timeout(150)
        path = os.path.join(OUT, f"slide-{n:02d}.png")
        pg.screenshot(path=path)
        paths.append(path)
    br.close()
ims = [Image.open(x).convert("RGB") for x in paths]
ims[0].save(os.path.join(HERE, "toy-bwr-core-models-slides.pdf"), save_all=True, append_images=ims[1:], resolution=144)
print(len(paths), "slides")
