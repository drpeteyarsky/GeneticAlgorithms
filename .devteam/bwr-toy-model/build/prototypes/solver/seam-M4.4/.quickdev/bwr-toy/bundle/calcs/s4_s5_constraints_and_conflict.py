"""Do the constraints bind but can be met, and do cycle length and fresh-fuel cost conflict?

Purpose:
  (1) evaluate 2,000 uniformly random loading patterns (random keys) and report the share
      that violates each constraint and at least one;
  (2) run all ten harness algorithms once (seed 0, harness defaults) on BWR-cost and report
      whether each finds a feasible pattern with c = 0 (meets the target cycle length);
  (3) run a cost-only search (the harness GA on a helper problem whose critical value is the
      fresh-fuel cost, all constraints kept) to find the cheapest feasible pattern, and report
      whether it meets the target;
  (4) pool every feasible pattern from (1) to (3) and count the distinct non-dominated points of
      (cycle length, fresh-fuel cost) and of (shortfall, fresh-fuel cost).
Inputs: data/bwr_toy_data.json through src/bwr_toy.py; algorithms from src/ssga (vendored, unchanged).
Assumptions: "random loading pattern" = uniform random keys in [0, 1]^64, decoded as the GA does.
How to run (from the bundle root):  python3 calcs/s4_s5_constraints_and_conflict.py
Writes out/s4_s5.txt, out/s4_s5.json, out/s5_front.png and out/s4_s5_feasible_points.csv.
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
import bwr_toy as b  # noqa: E402
from ssga import ALGORITHMS, Problem, run  # noqa: E402

OUT = os.path.join(ROOT, "out")
os.makedirs(OUT, exist_ok=True)
m = b.model()
P = b.BWR_PROBLEMS["BWR-cost"]
target = m.target_E * m.efpd_per_gwdt
lines, res = [], {}


def say(s=""):
    """Print a line and keep it for the text output."""
    print(s)
    lines.append(s)


pool_X = []

# (1) random sample
X = np.random.default_rng(12345).random((2000, m.n_cand))
r = m.evaluate_patterns(m.decode(X))
names = ["MFLCPR", "MAPLHGR", "peaking", "cold SDM"]
viol = r["violations"] > 0
say(f"(1) 2000 random patterns: share violating " + ", ".join(f"{n} {v:.1%}" for n, v in zip(names, viol.mean(0)))
    + f"; at least one: {viol.any(1).mean():.1%}")
say(f"    feasible random patterns: {int((r['cv'] <= 0).sum())}, of which meeting the target "
    f"({target:.0f} EFPD): {int(((r['cv'] <= 0) & (r['shortfall'] <= 0)).sum())}")
res["random_violating_share"] = float(viol.any(1).mean())
res["random_violating_by_constraint"] = dict(zip(names, map(float, viol.mean(0))))
pool_X.append(X)

# (2) all ten algorithms, seed 0
say("\n(2) All ten algorithms on BWR-cost, seed 0 (pop 100, 200 generations):")
res["algorithms"] = {}
for alg in ALGORITHMS:
    summ, _, (Xf, c, s, cv) = run(P, alg, seed=0)
    hit = bool(((cv <= 0) & (c <= 0)).any())
    res["algorithms"][alg] = dict(best_c=summ["best_c"], s_acc=summ["s_acc"], feasible_c0=hit)
    say(f"    {alg:12s} best c = {summ['best_c']:.1f} EFPD, feasible with c = 0: {hit}, "
        f"cheapest acceptable cost = {summ['s_acc']:.2f} M$")
    pool_X.append(Xf)

# (3) cost-only search for the cheapest feasible pattern
def _cost_only(Xk):
    rr = m.evaluate_patterns(m.decode(Xk))
    return rr["cost"], np.zeros(len(Xk)), rr["cv"]


cheap = Problem("cost-only", "helper: fresh-fuel cost with constraints", P.lower, P.upper, _cost_only,
                c_star=0.0, tol=0.0, s_best_acceptable=float("nan"), hv_ref=(30.0, 1.0), hv_ideal=(0.0, 0.0), weight=0.0)
say("\n(3) Cost-only search (GA, constraints kept, cycle length ignored), seeds 0-2:")
for seed in range(3):
    _, _, (Xf, c, s, cv) = run(cheap, "GA", seed=seed)
    pool_X.append(Xf)
    i = np.flatnonzero(cv <= 0)
    j = i[np.argmin(c[i])]
    rr = m.evaluate_patterns(m.decode(Xf[j:j + 1]))
    say(f"    seed {seed}: cheapest feasible cost {rr['cost'][0]:.2f} M$ ({int(rr['n_fresh'][0])} fresh), "
        f"cycle length {rr['L_efpd'][0]:.1f} EFPD (target {target:.0f})")

# (4) pooled feasible set and fronts
XX = np.vstack(pool_X)
rr = m.evaluate_patterns(m.decode(XX))
f = rr["cv"] <= 0
L, cost, short = rr["L_efpd"][f], rr["cost"][f], rr["shortfall"][f]


def nondominated(a_min, b_min):
    """Distinct non-dominated points when minimizing both a_min and b_min."""
    pts = np.unique(np.round(np.stack([a_min, b_min], 1), 6), axis=0)
    keep = [p for p in pts if not np.any(np.all(pts <= p, 1) & np.any(pts < p, 1))]
    return np.array(keep)


front_L = nondominated(-L, cost)
front_c = nondominated(short, cost)
k = np.argmin(cost)
cheapest_L = float(L[cost == cost.min()].max())
say(f"\n(4) Pooled feasible patterns: {int(f.sum())} (from {len(XX)} evaluated).")
say(f"    non-dominated (cycle length max, cost min): {len(front_L)} distinct points")
say(f"    non-dominated (shortfall min, cost min):    {len(front_c)} distinct points")
say(f"    cheapest feasible pattern: cost {cost.min():.2f} M$, cycle length {cheapest_L:.1f} EFPD, "
    f"meets the target: {cheapest_L >= target}")
say("    front (cycle length EFPD, cost M$): " + "; ".join(f"({-a:.0f}, {c_:.2f})" for a, c_ in front_L[np.argsort(front_L[:, 1])]))
res.update(pooled_feasible=int(f.sum()), front_L_points=len(front_L), front_shortfall_points=len(front_c),
           cheapest_cost=float(cost.min()), cheapest_L=cheapest_L, target_EFPD=target,
           cheapest_meets_target=bool(cheapest_L >= target))
np.savetxt(os.path.join(OUT, "s4_s5_feasible_points.csv"), np.stack([L, cost, short], 1), delimiter=",",
           header="cycle_length_EFPD,fresh_cost_Musd,shortfall_EFPD", comments="", fmt="%.4f")

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

fig, ax = plt.subplots(figsize=(5.5, 3.8), dpi=150)
ax.scatter(cost, L, s=4, color="#9a9a9a", alpha=0.4, label="feasible patterns")
o = np.argsort(front_L[:, 1])
ax.plot(front_L[o, 1], -front_L[o, 0], color="#257de0", lw=2, marker="o", ms=4, label="non-dominated")
ax.axhline(target, color="#f47230", ls="--", lw=1)
ax.annotate("target cycle length", (cost.min(), target), xytext=(0, 3), textcoords="offset points", fontsize=7)
ax.set_xlabel("fresh-fuel cost (M$)")
ax.set_ylabel("cycle length (EFPD)")
ax.legend(frameon=False, fontsize=7)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "s5_front.png"))
open(os.path.join(OUT, "s4_s5.txt"), "w").write("\n".join(lines) + "\n")
json.dump(res, open(os.path.join(OUT, "s4_s5.json"), "w"), indent=1, default=float)
