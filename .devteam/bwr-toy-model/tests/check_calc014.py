#!/usr/bin/env python3
"""Independent check of CALC-014 v1 (T-M4.12-10; SPEC-COMP-M4.12-FINAL 5 "Engineer, checked by the Test Engineer").

What it does
    Recomputes, without CALC-014's worker, two of its tables and compares them with CALC-014's
    printed outputs, cell for cell, at CALC-014's printed precision:

    1. **Reference-loading table (SPEC-TECH-001 7.7 item 2; FINAL 5 item 2).** For each core, the
       reference loading evaluated alone on v0 and on 2.0.0: ``L_efpd``, ``shortfall``, ``pbpr``,
       ``rpf_max``, ``sdm``, ``k_stuck``, ``R``, ``cost``, ``n_fresh``, ``cv`` (``%.6g``) and per state
       ``keff`` and ``rod_x`` (``%.6f``), with the difference (``%+.4g``); and on 2.0.0
       ``n_solve_unconverged`` and whether every search converged.
    2. **Step contribution (FINAL 5 item 8; 7.7 item 3 sets).** The largest and median
       |2.0.0 - v0| of each scoring output, ``%.3g``, and the feasibility and 620 EFPD crossing
       counts, for (a) every regression result case pooled, taken from a different route than
       CALC-014: the stored lock baselines ``_v0.npz`` and ``_2.0.0.npz`` of commit B; and (b) 300
       random-key loadings per core (``default_rng(3240)``, ``3560``, ``3764``), one batch per core,
       evaluated here. CALC-014 prints this table twice (from CALC-009 v1.1, 1.0.0 against
       ``2.0.0-dev.1``, and from its own v0 against 2.0.0 run); both are compared.

Usage
    python -I check_calc014.py REPO CALC014_NOTEBOOK
    (internally it runs ``python -I check_calc014.py --worker <export root> <out.json>`` per version)

    REPO: the team-branch worktree (read with ``git archive`` only). The v0 side is commit 2de313f9
    (``ssga.bwr_toy``); the 2.0.0 side is commit B 4871a68 (``toybwr``).

Returns
    Exit status 0 when every compared cell agrees, 1 otherwise; prints every difference.

Assumptions
    One BLAS thread per process. Evaluations are deterministic on one machine. A table cell agrees
    when the string printed with CALC-014's format is the same.
"""
import json
import os
import re
import subprocess
import sys
import tarfile
import io
import tempfile

V0 = "2de313f9fd1ecc6d00c83d6e9f746afc47066b52"
B = "4871a68b0e00143b377750f4d25bb51b07226364"
CORES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}
SC = ("L_efpd", "shortfall", "pbpr", "rpf_max", "sdm", "k_stuck", "R", "cost", "n_fresh", "cv")
OUTS = ("L_efpd", "shortfall", "pbpr", "rpf_max", "sdm", "k_stuck", "R", "cost", "cv")
TARGET = 620.0


def worker(root, out):
    """Evaluate one exported version and write JSON: reference results and 300 random results per core.

    Args:
        root: export root holding ``toybwr`` (2.0.0) or only ``ssga`` (v0). out: JSON path.
    """
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = "1"
    sys.dont_write_bytecode = True
    sys.path.insert(0, root)
    import numpy as np
    if os.path.isdir(os.path.join(root, "toybwr")):
        import toybwr
        assert os.path.dirname(os.path.dirname(toybwr.__file__)) == root
        build = lambda c: toybwr.ToyBWR(os.path.join(root, "toybwr", "data", CORES[c]))
    else:
        from ssga import bwr_toy as bt
        assert os.path.dirname(os.path.dirname(bt.__file__)) == root
        build = lambda c: bt.ToyBWR(os.path.join(root, "ssga", "data", CORES[c]))
    res = {}
    for c in CORES:
        m = build(c)
        r = m.evaluate_patterns(m.reference_pattern[None])
        ref = {k: np.asarray(r[k]).tolist() for k in SC + ("keff", "rod_x")}
        for k in ("n_solve_unconverged", "search_converged"):
            if k in r:
                ref[k] = np.asarray(r[k]).tolist()
        X = np.random.default_rng(3000 + c).random((300, m.n_cand))
        rr = m.evaluate_patterns(m.decode(X))
        res[str(c)] = dict(ref=ref, rnd={k: np.asarray(rr[k]).tolist() for k in OUTS},
                           version=getattr(m, "version", None))
    with open(out, "w") as f:
        json.dump(res, f)


def export(repo, commit, dest):
    """``git archive`` of ``commit`` into ``dest`` (read-only for the repository)."""
    tar = subprocess.run(["git", "-C", repo, "archive", "--format=tar", commit], check=True, capture_output=True).stdout
    tarfile.open(fileobj=io.BytesIO(tar)).extractall(dest, filter="data")


def calc014_outputs(path):
    """Return {cell source prefix: printed text} for CALC-014's item 2, item 3 and item 8 cells."""
    nb = json.load(open(path))
    got = {}
    for c in nb["cells"]:
        src = "".join(c["source"])
        for key in ('"""Item 2:', '"""Item 3:', '"""Item 8:'):
            if c["cell_type"] == "code" and src.startswith(key):
                got[key] = "".join("".join(o.get("text", "")) for o in c.get("outputs", []))
    return got


def main(repo, nbpath):
    """Run both workers, build the two tables, compare with CALC-014. Returns the exit status."""
    import numpy as np
    tmp = tempfile.mkdtemp(prefix="check-calc014-")
    data = {}
    for name, commit in (("v0", V0), ("new", B)):
        root = os.path.join(tmp, name)
        os.makedirs(root)
        export(repo, commit, root)
        out = os.path.join(tmp, f"{name}.json")
        subprocess.run([sys.executable, "-I", os.path.abspath(__file__), "--worker", root, out], check=True)
        data[name] = json.load(open(out))
    printed = calc014_outputs(nbpath)
    bad = []

    # 1. reference-loading table
    n_cells = 0
    for c in CORES:
        a, b = data["v0"][str(c)]["ref"], data["new"][str(c)]["ref"]
        rows = [(k, float(a[k][0]), float(b[k][0]), "{:.6g}") for k in SC]
        S = len(a["keff"][0])
        rows += [(f"{k} state {s}", float(a[k][0][s]), float(b[k][0][s]), "{:.6f}") for k in ("keff", "rod_x") for s in range(S)]
        block = printed['"""Item 2:'].split(f"**{c} core, reference loading**")[1].split("**")[0]
        for label, x, y, fmt in rows:
            mine = f"| {label} | {fmt.format(x)} | {fmt.format(y)} | {y - x:+.4g} |"
            n_cells += 3
            if mine not in block:
                bad.append(("reference", c, label, mine))
        nsu, sc = int(b["n_solve_unconverged"][0]), bool(np.all(b["search_converged"]))
        for line in (f"| n_solve_unconverged | (not reported by v0) | {nsu} | |",
                     f"| search_converged (all states) | (not reported by v0) | {sc} | |"):
            if line not in block:
                bad.append(("reference", c, line))
        print(f"reference loading, {c} core: v0 {data['v0'][str(c)]['version']} / 2.0.0 {data['new'][str(c)]['version']}; "
              f"{len(rows)} rows recomputed; n_solve_unconverged {nsu}, all searches converged {sc}")
    print(f"reference-loading table: {n_cells} numbers compared, {len(bad)} rows differ")

    # 2. step contribution
    def row(pairs):
        """(largest, median) per output and the counts, over a list of (v0, new) dicts of arrays."""
        d = {k: np.concatenate([np.abs(np.asarray(q[k], float) - np.asarray(p[k], float)).ravel() for p, q in pairs]) for k in OUTS}
        cv0 = np.concatenate([np.asarray(p["cv"], float) for p, _ in pairs]); cv1 = np.concatenate([np.asarray(q["cv"], float) for _, q in pairs])
        L0 = np.concatenate([np.asarray(p["L_efpd"], float) for p, _ in pairs]); L1 = np.concatenate([np.asarray(q["L_efpd"], float) for _, q in pairs])
        f0, f1, t0, t1 = cv0 == 0, cv1 == 0, L0 >= TARGET, L1 >= TARGET
        cells = " | ".join(f"{d[k].max():.3g} / {np.median(d[k]):.3g}" for k in OUTS)
        feas = f"{int((f0 != f1).sum())} ({int((f0 & ~f1).sum())}, {int((~f0 & f1).sum())})"
        cross = f"{int((t0 != t1).sum())} ({int((~t0 & t1).sum())}, {int((t0 & ~t1).sum())})"
        return len(cv0), cells, feas, cross

    zb = {}
    for tag in ("v0", "2.0.0"):
        with np.load(os.path.join(tmp, "new", "toybwr/tests/data", f"bwr_toy_regression_baseline_{tag}.npz")) as z:
            zb[tag] = {k: z[k] for k in z.files}
    with open(os.path.join(tmp, "new", "toybwr/tests/data", "bwr_toy_regression_baseline_2.0.0.json")) as f:
        cases = json.load(f)["cases"]
    rcases = [c for c, d in cases.items() if d["kind"] == "result"]
    reg = [({k: zb["v0"][f"{c}/{k}"] for k in OUTS}, {k: zb["2.0.0"][f"{c}/{k}"] for k in OUTS}) for c in rcases]
    sets = [("regression, all result cases", reg)]
    sets += [(f"random {c} (300)", [(data["v0"][str(c)]["rnd"], data["new"][str(c)]["rnd"])]) for c in CORES]
    n_rows = 0
    for name, pairs in sets:
        n, cells, feas, cross = row(pairs)
        step = f"| {name} | {cells} | {feas} | {cross} |"           # CALC-014 item 8 (from CALC-009)
        own = f"| {name} | {n} | {cells} | {feas} | {cross} |"      # CALC-014 item 3 (its own run)
        print(f"step contribution, {name} ({n} loadings): {cells} | feasibility {feas} | 620 EFPD {cross}")
        n_rows += 1
        if step not in printed['"""Item 8:']:
            bad.append(("step table (item 8)", name, step))
        if own not in printed['"""Item 3:']:
            bad.append(("item 3 table", name, own))
    print(f"step contribution: {n_rows} rows x {len(OUTS)} outputs (largest and median) and 2 counts, compared with "
          f"CALC-014 item 8 and item 3")
    for b_ in bad:
        print("DIFFERS:", b_)
    print("CHECK", "PASSES" if not bad else "FAILS")
    return 0 if not bad else 1


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--worker":
        worker(sys.argv[2], sys.argv[3])
    elif len(sys.argv) == 3:
        sys.exit(main(sys.argv[1], sys.argv[2]))
    else:
        sys.exit(__doc__)
