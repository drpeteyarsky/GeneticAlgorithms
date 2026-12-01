"""Build the briefing slide deck as 1920x1080 PNGs and a PDF.

Each slide is a small HTML fragment rendered with headless Chromium.

Usage:
    python3 build_slides.py OUT_DIR
"""
import sys
from pathlib import Path


CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { width: 1920px; height: 1080px; font-family: Inter, sans-serif; background: #0f1b2d; color: #e8edf4; }
.s { width: 1920px; height: 1080px; padding: 90px 120px; position: relative; display: flex; flex-direction: column; }
.k { color: #f2a65a; font-size: 26px; letter-spacing: 4px; text-transform: uppercase; font-weight: 600; margin-bottom: 22px; }
h1 { font-size: 76px; line-height: 1.1; font-weight: 700; margin-bottom: 40px; }
h2 { font-size: 64px; line-height: 1.15; font-weight: 700; margin-bottom: 44px; }
p, li { font-size: 40px; line-height: 1.45; color: #cfd8e3; }
ul { list-style: none; }
li { margin-bottom: 26px; padding-left: 44px; position: relative; }
li::before { content: ""; position: absolute; left: 0; top: 18px; width: 18px; height: 18px; border-radius: 50%; background: #f2a65a; }
b { color: #ffffff; }
.foot { position: absolute; bottom: 50px; left: 120px; right: 120px; font-size: 22px; color: #7d8ca3; display: flex; justify-content: space-between; }
.cols { display: flex; gap: 60px; }
.card { flex: 1; background: #17263d; border-radius: 22px; padding: 44px; border-top: 8px solid #f2a65a; }
.card.blue { border-top-color: #5aa9f2; }
.card h3 { font-size: 40px; margin-bottom: 22px; color: #fff; }
.card p { font-size: 32px; }
table { border-collapse: collapse; width: 100%; font-size: 32px; }
th { text-align: left; color: #f2a65a; font-weight: 600; padding: 16px 20px; border-bottom: 3px solid #f2a65a; }
td { padding: 20px; border-bottom: 1px solid #2d3f5a; color: #cfd8e3; vertical-align: top; line-height: 1.35; }
td:first-child { color: #fff; font-weight: 600; width: 30%; }
.big { font-size: 46px; line-height: 1.4; color: #fff; font-weight: 500; }
.stat { font-size: 120px; font-weight: 800; color: #f2a65a; line-height: 1; }
.statl { font-size: 30px; color: #cfd8e3; margin-top: 12px; }
.title { justify-content: center; }
.title h1 { font-size: 92px; }
"""

FOOT = '<div class="foot"><span>GA Improvement · Literature review briefing</span><span>{n} / {t}</span></div>'

SLIDES = [
    # 1
    """<div class="s title"><div class="k">GA Improvement project · November 2026</div>
    <h1>Sexes and sexual attractiveness<br>in genetic algorithms</h1>
    <p style="font-size:42px">A literature review briefing</p></div>""",
    # 2
    """<div class="s"><div class="k">The idea under review</div><h2>Two dimensions, two selection channels</h2>
    <div class="cols"><div class="card"><h3>Fitness</h3><p>Scores the <b>critical</b> requirements.<br><br>Decides survival and elitism: the best individuals carry over to the next generation.</p></div>
    <div class="card blue"><h3>Attractiveness</h3><p>Scores a second, <b>nice-to-have</b> performance indicator.<br><br>Decides mate choice: elites preferentially breed with attractive partners.</p></div></div></div>""",
    # 3
    """<div class="s"><div class="k">How the review was done</div><h2>Scope and method</h2>
    <div class="cols" style="margin-bottom:50px"><div><div class="stat">41</div><div class="statl">verified references</div></div>
    <div><div class="stat">36</div><div class="statl">recorded searches</div></div><div><div class="stat">23</div><div class="statl">benchmark problems</div></div></div>
    <ul><li>Journals and conferences first, then reports, theses and flagged preprints</li>
    <li>Active search for negative results and abandoned directions</li>
    <li>An independent reviewer checked the key citations against their sources</li></ul></div>""",
    # 4
    """<div class="s"><div class="k">Bottom line</div><h2>No exact match found, and modest reported gains</h2>
    <ul><li><b>No published GA</b> keeps elites by a critical fitness while choosing mates by a separate nice-to-have score</li>
    <li>Several close neighbors each share <b>one part</b> of the idea</li>
    <li>Sexes and mate choice mostly improve <b>diversity</b>; fitness gains are often small or not significant</li>
    <li>Four early sources could not be read in full, so novelty is <b>provisional</b></li></ul></div>""",
    # 5
    """<div class="s"><div class="k">Family 1</div><h2>Sexes tied to objectives</h2>
    <ul><li>Lis and Eiben (1997): one sex per objective, one parent drawn from each sex</li>
    <li>Kowalczuk and Białaszewski (2017): "genetic genders" as subsets of objectives</li>
    <li>Dreżewski and Siwik (2008): agents with mate preferences, one sex per objective</li>
    <li>All objectives are <b>equal partners</b>; NSGA-II matched or beat them at the end of the run</li></ul></div>""",
    # 6
    """<div class="s"><div class="k">Family 2</div><h2>Different selection rules on the same fitness</h2>
    <ul><li>Sánchez-Velazco and Bullinaria (2003): males by fitness, females by fitness, offspring gain and age; 7% elitism</li>
    <li>Circle TSP at 50 cities: off-line measure <b>0.719 vs 0.237</b> for a standard GA</li>
    <li>Drezner and Drezner (2006), Varnamkhasti and Lee (2012): gains on combinatorial problems</li>
    <li>Aimed at <b>diversity on one objective</b>, not a second objective</li></ul></div>""",
    # 7
    """<div class="s"><div class="k">Family 3</div><h2>Mate choice by a second criterion</h2>
    <ul><li>Mate-choice GP (Leitão, Machado et al., 2013 to 2025): parent 1 by fitness, parent 2 by an evolved "ideal mate"</li>
    <li>Ratford's "seduction": fitness plus genetic distance to the first parent</li>
    <li>2013 model won on <b>5 of 6</b> symbolic regression problems and lost on Koza-1</li>
    <li>Later work: mixed fitness results, but <b>more unique solutions</b></li></ul></div>""",
    # 8
    """<div class="s"><div class="k">Without sexes</div><h2>Priority ranking already handles critical vs nice-to-have</h2>
    <ul><li><b>Lexicographic</b> selection: the secondary breaks ties on the primary</li>
    <li><b>Deb's feasibility rules</b> and NSGA-II constrained-domination: feasibility first</li>
    <li><b>Stochastic ranking</b>: the secondary wins comparisons with a set probability</li>
    <li><b>Priority-level NSGA-II</b> (2023): young, with no shared benchmark set</li></ul>
    <p style="margin-top:20px;color:#f2a65a;font-size:34px">These are the baselines any prototype must beat.</p></div>""",
    # 9
    """<div class="s"><div class="k">Novelty</div><h2>How close existing work comes</h2>
    <table><tr><th>Closest work</th><th>What matches</th><th>What differs</th></tr>
    <tr><td>Sánchez-Velazco and Bullinaria</td><td>Two parent criteria plus elitism</td><td>Second criterion built from the same fitness</td></tr>
    <tr><td>Mate-choice GP; seduction</td><td>Parent 1 by fitness, parent 2 by attractiveness</td><td>Attractiveness is evolved or a genetic distance</td></tr>
    <tr><td>Multi-sexual and gender MOEAs</td><td>Sexes handle several objectives</td><td>Objectives are equal; one sex per objective</td></tr>
    <tr><td>Lexicographic ranking</td><td>Critical criterion takes precedence</td><td>Secondary acts in selection, not mating</td></tr></table></div>""",
    # 10
    """<div class="s"><div class="k">Warnings</div><h2>Pitfalls the literature records</h2>
    <ul><li>One sex per objective splits the population into <b>specialists</b> and loses compromises</li>
    <li>Mating dissimilar parents <b>never helped</b> in one multi-objective study; strong bias slowed convergence</li>
    <li>Self-evolved preferences can <b>collapse</b> to trivial forms</li>
    <li>Gains vanish on easy problems; replication is rare</li>
    <li>No study of elitism on one criterion with mate choice on another</li></ul></div>""",
    # 11
    """<div class="s"><div class="k">Implications</div><h2>What a prototype needs</h2>
    <ul><li>Baselines: lexicographic tie-break GA, feasibility-first or stochastic ranking, and NSGA-II</li>
    <li>Same evaluation budget and matched mutation rates</li>
    <li>Moderate mating bias, or a <b>strong-to-weak schedule</b></li>
    <li>Report diversity, hypervolume and best fitness over <b>30 to 100 runs</b> with significance tests</li>
    <li>Adapt benchmarks: ZDT with one objective as primary; constrained problems with feasibility as critical</li></ul></div>""",
    # 12
    """<div class="s"><div class="k">Limitations and next steps</div><h2>What comes next</h2>
    <ul><li>Obtain full texts of Ronald 1995, Lis and Eiben 1997, Goh et al. 2003 and Allenson 1992</li>
    <li>Recheck the novelty conclusion, especially against Ronald's "When selection meets seduction"</li>
    <li>Define the prototype and an adapted benchmark set for the critical vs nice-to-have split</li></ul>
    <p class="big" style="margin-top:40px">Full review, benchmarks and briefing are in the GeneticAlgorithms repository.</p></div>""",
]


def main(out_dir):
    """Render every slide to OUT_DIR/slide-NN.png and a combined slides.pdf beside this script.

    Uses headless Chromium (path in CHROME, default /opt/pw-browsers/chromium).
    """
    import os
    import subprocess
    import tempfile
    chrome = os.environ.get("CHROME", "/opt/pw-browsers/chromium")
    out = Path(out_dir).resolve()
    out.mkdir(parents=True, exist_ok=True)
    total = len(SLIDES)
    tmp = Path(tempfile.mkdtemp())
    bodies = []
    for i, body in enumerate(SLIDES, 1):
        # add the footer inside the slide container (skip on the title slide)
        html = body if i == 1 else body[: body.rfind("</div>")] + FOOT.format(n=i, t=total) + "</div>"
        bodies.append(html)
        f = tmp / f"s{i:02d}.html"
        f.write_text(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{html}</body></html>", encoding="utf-8")
        subprocess.run([chrome, "--headless", "--no-sandbox", "--hide-scrollbars", "--window-size=1920,1080",
                        f"--screenshot={out / f'slide-{i:02d}.png'}", f.as_uri()], check=True, capture_output=True)
    deck = tmp / "deck.html"
    deck.write_text("<html><head><meta charset='utf-8'><style>" + CSS
                    + " @page{size:1920px 1080px;margin:0} .s{page-break-after:always;}</style></head><body>"
                    + "".join(bodies) + "</body></html>", encoding="utf-8")
    pdf = Path(__file__).resolve().parent / "slides.pdf"
    subprocess.run([chrome, "--headless", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", deck.as_uri()],
                   check=True, capture_output=True)
    print(f"rendered {total} slides to {out} and {pdf}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "png")
