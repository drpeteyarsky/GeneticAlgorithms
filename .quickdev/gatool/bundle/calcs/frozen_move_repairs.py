"""Decoder repairs that the shared and zero frozen shuffles trigger when the fresh slice goes first (S9).

Purpose: spec Section 5.7 promises to report how many decoder repairs each spe.frozen_move option
triggers when the SPE schedule opens the fresh genes first (the move genes are then frozen).  For
each core and seeds 0 to 9, I build gatool's first generation (population 75) for the schedule
stages = [["fresh"], ["move", "fresh", "dmax"]] with frozen_move = shared and = zero, and count the
decoder's interventions on each individual's map: equilibrium repairs (chain cut, loop cut,
first-cycle bundle moved on, Region 2 repair), Region 2 fills, poor-match and off-core discharges,
adjacency fallbacks, and the bundles left in their own location.  For reference I add the as-built
move-first slice (each individual its own random shuffle).
Inputs: the toybwr data files of the 240-, 560- and 764-bundle cores (src/toybwr/data/).
Assumptions: the counts of generation 0 stand for the frozen slice, because with the move genes
closed every individual of the slice keeps the same map (shared or zero shuffle) until the debut.
Run from the bundle root:  PYTHONPATH=src python3 calcs/frozen_move_repairs.py   (writes out/frozen_move_repairs.txt)
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from gatool.fom import make_fitness  # noqa: E402
from gatool.genomes import CPGenome, repair_counts  # noqa: E402
from gatool.settings import resolve, validate  # noqa: E402
from ssga import cpga as C  # noqa: E402
from toybwr import ToyBWR  # noqa: E402
from toybwr.model import core_data_path  # noqa: E402

KEYS = ("first_total", "first_n_rep_chain", "first_n_rep_loop", "first_n_rep_once", "first_n_rep_r2", "first_n_r2_fill",
        "first_n_poor", "first_n_offcore", "first_n_fallback", "total")


def gen0(model, stages, frozen_move, seed, pop=75):
    """Repair counts of each individual of generation 0: of the first decode of the drawn genome (what
    the frozen shuffle itself triggers) and of the expressed (written-back) genome; plus the bundles
    the first decode keeps in their own location and the destination map key."""
    user = {"run": {"variant": "cp+spe", "core": 240}, "spe": {"stages": stages, "debuts": [25],
                                                               "frozen_move": frozen_move}}
    cfg, info = resolve(user)
    errors, _, _ = validate(cfg, info, model)
    assert not errors, errors
    comp = CPGenome(model, cfg, make_fitness(cfg["fom"], model), cfg["spe"])
    raw = []
    orig_express = C.express
    C.express = lambda cl, g: (raw.append(g), orig_express(cl, g))[1]   # record the drawn genomes
    try:
        pop_ = comp.init_population(np.random.default_rng(seed), pop, tuple(stages[0]))
    finally:
        C.express = orig_express
    out = []
    for g, e in zip(raw, pop_):
        d0 = C.decode(comp.cl, g)
        rc = {f"first_{k}": v for k, v in repair_counts(d0).items()}
        rc.update(repair_counts(e.dec))
        rc["stay"] = int((d0["dest"] == np.arange(len(d0["dest"]))).sum())
        rc["key"] = d0["dest"].tobytes()
        out.append(rc)
    return out


def main():
    """Print and write the repair table."""
    cases = [("fresh first, shared", [["fresh"], ["move", "fresh", "dmax"]], "shared"),
             ("fresh first, zero", [["fresh"], ["move", "fresh", "dmax"]], "zero"),
             ("move first (as built)", [["move"], ["move", "fresh", "dmax"]], "shared")]
    lines = ["Decoder repairs in generation 0 (population 75, seeds 0-9): mean per individual over all seeds, of the "
             "first decode of the drawn genome (columns without a prefix: the expressed, written-back genome); "
             "'maps' = distinct shuffle maps per seed (mean)",
             f"{'core':5s} {'case':22s}" + "".join(f"{k.replace('first_', ''):>12s}" for k in KEYS[:-1])
             + f"{'expr_total':>11s}{'stay':>7s}{'maps':>7s}"]
    for core in (240, 560, 764):
        m = ToyBWR(core_data_path(core))
        for name, stages, fm in cases:
            rows, maps = [], []
            for seed in range(10):
                g = gen0(m, stages, fm, seed)
                rows += g
                maps.append(len({x["key"] for x in g}))
            lines.append(f"{core:5d} {name:22s}" + "".join(f"{np.mean([x[k] for x in rows]):12.2f}" for k in KEYS[:-1])
                         + f"{np.mean([x['total'] for x in rows]):11.2f}"
                         + f"{np.mean([x['stay'] for x in rows]):7.1f}{np.mean(maps):7.1f}")
    lines.append("total = equilibrium repairs (chain + loop + first-cycle move + Region 2); poor/offcore = once-burned "
                 "bundles discharged for a poor match / a target off the core; fallback = adjacency rule relaxed; "
                 "stay = bundles the first decode keeps in their own location (n_pos: 60, 140, 191)")
    text = "\n".join(lines) + "\n"
    print(text)
    os.makedirs("out", exist_ok=True)
    with open(os.path.join("out", "frozen_move_repairs.txt"), "w") as f:
        f.write(text)


if __name__ == "__main__":
    main()
