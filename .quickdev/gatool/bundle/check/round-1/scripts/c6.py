"""C6a cp+ss+spe 10 seeds at defaults; C6b comparison table vs my recomputation."""
import glob, re
from common import load
RO = "check/round-1/rerun-out/out/long"
OR = "check/round-1/originals"
GA = dict(pop_size=75, n_gen=75, p_cross=0.8, p_mut=0.2, n_elite=1, n_hof=5, n_cycles=8)
SS = dict(top_k_elite=10, top_k_final=10, p_elite=0.2, k_mate=3, rest_k=1)
SPE = dict(stages=[["move"], ["move", "fresh", "dmax"]], debuts=[25], frozen_design="A", frozen_move="shared",
           debut_mode="mutated", debut_parent="fitness_elite")
runs = [load(f) for f in sorted(glob.glob(f"{RO}/cp+ss+spe/run_seed*.json"))]
seeds = sorted(r["seed"] for r in runs)
bad = [r["seed"] for r in runs if r["config"]["ga"] != GA or r["config"]["ss"] != SS or r["config"]["spe"] != SPE
       or r["config"]["run"]["variant"] != "cp+ss+spe"]
print(f"cp+ss+spe seeds {seeds}; seeds not at defaults {bad}")
print("C6a:", "PASS" if seeds == list(range(10)) and not bad else "FAIL")
def block(fr, pb):
    over = [p > 1.0 for p in pb]
    within = [f for f, o in zip(fr, over) if not o]
    return sum(over), max(pb), (sum(within) / len(within) if within else float("nan"))
mine = {"cp+ss+spe": block([r["reported"]["F_ref"] for r in runs], [r["reported"]["pbpr"] for r in runs])}
for lab, files in {"Reference GA": ["reference-ga"], "CPGA": ["cpga", "cpga-seeds5-9"], "SSGA": ["ssga-bwr"], "SPECPGA": ["specpga"]}.items():
    st = [x for f in files for x in load(f"{OR}/{f}/multiseed_summary.json")]
    mine[lab] = block([x["F"] for x in st], [x["pbpr"] for x in st])
txt = open(f"{RO}/compare/comparison.txt").read()
ok = True
for lab, (n, mx, mw) in mine.items():
    rows = [l for l in txt.splitlines() if l.startswith(lab) and len(l) > 20]
    m = re.search(rf"^  {re.escape(lab)}\s+designs over the limit (\d+) of (\d+); max PBPR ([\d.]+);.*within the limit ([\d.]+)", txt, re.M)
    good = bool(rows) and m is not None and int(m.group(1)) == n and m.group(3) == f"{mx:.3f}" and m.group(4) == f"{mw:.3f}"
    ok &= good
    print(f"{lab:14s} row present {bool(rows)}; table: {m.groups() if m else None}; mine: over {n}, max {mx:.3f}, within {mw:.3f} -> {'agree' if good else 'DISAGREE'}")
print("C6b:", "PASS" if ok else "FAIL")
