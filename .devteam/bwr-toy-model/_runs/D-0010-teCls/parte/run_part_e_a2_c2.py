#!/usr/bin/env python3
"""Rerun CALC-008 v2 Part E's changes under modes A2 and C2 of class_check.py (D-0010, F-0175), for the record.

What it does
    For each Part E case (adversarial set and the 300 random loadings of 7.7, three cores each) it
    evaluates v0, finds its sensitive loadings, computes their converged reference, and then, for each
    Part E change (uniform +/-0.1, +/-0.5, +/-1 pcm k-eff shift on every solve; per-loading stopping
    at 1e-6; odd loadings alone at 1e-7), evaluates the changed "candidate", its reruns at v0's and at
    the reference's rod positions, and judges it with ``class_check.report`` under all five modes.
    It writes ``part_e_a2_c2.json`` (per case and change) next to this script.

Parameters (command line)
    --workers N   forked worker processes (default 3).
    --out DIR     output folder (default: this script's folder).

Assumptions
    The v0 export and the adversarial set are at their workspace places (class_check defaults).
    The row changes are the CALC-008 ``make_row_wrapper`` rules, rewritten here to find the loading
    ids through ``class_check.Tracer`` (which sits between the search and the solve). BLAS is pinned
    to one thread. Nothing is written into the export.

Errors
    Any exception in a worker stops the run.
"""
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
sys.dont_write_bytecode = True

import argparse  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import time  # noqa: E402

WS = "/home/user/ga/.devteam/bwr-toy-model"
sys.path.insert(0, os.path.join(WS, "build", "prototypes", "solver"))
import numpy as np  # noqa: E402
import class_check as cc  # noqa: E402

V0 = os.path.join(WS, "build", "prototypes", "v0")
bt = cc.import_model(V0)
ORIG_PI = bt.power_iteration
CASES = [("adversarial", "adv_c240"), ("adversarial", "adv_c560"), ("adversarial", "adv_c764"),
         ("rank300", "r300_c240"), ("rank300", "r300_c560"), ("rank300", "r300_c764")]
CHANGES = {"+0.1 pcm": 1e-6, "-0.1 pcm": -1e-6, "+0.5 pcm": 5e-6, "-0.5 pcm": -5e-6, "+1 pcm": 1e-5,
           "-1 pcm": -1e-5, "per-loading stopping (1e-6)": "alone", "odd loadings alone at 1e-7": "odd"}


def _loading_ids(n_in_call, ids):
    """Loading ids of the current solve: the search's ``rows`` (or the fixed search's ``idx``), else all.

    ``ids`` maps batch positions to loading ids of the case (a subset run has its own ids).
    """
    f = sys._getframe(2)
    while f is not None:
        if f.f_code.co_name == "critical_search" and "rows" in f.f_locals:
            return ids[np.asarray(f.f_locals["rows"])]
        if f.f_code.co_name == "_critical_search" and "idx" in f.f_locals and "f_old" in f.f_locals:
            return ids[np.asarray(f.f_locals["idx"])]
        f = f.f_back
    return ids if n_in_call == len(ids) else None


def row_wrapper(rule, ids):
    """A ``power_iteration`` replacement applying CALC-008's per-loading rule ``rule`` ("alone" or "odd")."""
    def wrap(Ainv, kinf, phi0=None, tol=1e-7, max_iter=5000, beta=None):
        kinf = np.atleast_2d(kinf)
        lid = _loading_ids(len(kinf), ids)
        if lid is None:          # not a solve of the evaluation (e.g. ToyBWR's constructor): unchanged
            return ORIG_PI(Ainv, kinf, phi0=phi0, tol=tol, max_iter=max_iter, beta=beta)
        groups, rest = [], []
        for j, loading in enumerate(lid):
            if rule == "alone":
                groups.append(([j], tol))
            elif loading % 2 == 1:
                groups.append(([j], 1e-7))
            else:
                rest.append(j)
        if rest:
            groups.append((rest, tol))
        k, phi = np.empty(len(kinf)), np.empty_like(kinf)
        most = 0
        for g, t in groups:
            g = np.asarray(g)
            start = cc.CountingArray.count
            k[g], phi[g] = ORIG_PI(Ainv, kinf[g], phi0=None if phi0 is None else phi0[g], tol=t,
                                   max_iter=max_iter, beta=beta)
            most = max(most, cc.CountingArray.count - start)
        # Tracer counts the products of one call; split solves would add up to a false cap hit, so
        # leave the count of the longest group (each group is one solve with its own cap).
        cc.CountingArray.count = most
        return k, phi
    return wrap


def run(change, **kw):
    """``cc.collect`` with the Part E change ``change`` applied (shift or row rule)."""
    if isinstance(change, float):
        return cc.collect(bt, V0, shift=change, **kw)
    rows = kw.get("rows_from")
    case = next(iter(kw["only"]))
    P = {"adv": 370, "r300": 300}[case.split("_")[0]]
    ids = np.asarray(rows[case]) if rows else np.arange(P)
    bt.power_iteration = row_wrapper(change, ids)
    try:
        return cc.collect(bt, V0, **kw)
    finally:
        bt.power_iteration = ORIG_PI


def prepare(task):
    """Worker: v0, its sensitive loadings, the converged reference and v0 at the reference's positions."""
    st, name, d = task
    kw = dict(sets=(st,), only={name})
    t0 = time.time()
    files = dict(old=os.path.join(d, f"{name}_old.npz"), sens=os.path.join(d, f"{name}_sens.npz"))
    if all(os.path.isfile(f) for f in files.values()):          # resume: reuse a finished preparation
        if os.path.isfile(os.path.join(d, f"{name}_ofr.npz")):
            files["ref"], files["ofr"] = os.path.join(d, f"{name}_ref.npz"), os.path.join(d, f"{name}_ofr.npz")
        return name, files, 0.0
    old = cc.collect(bt, V0, **kw)
    sens = cc.sensitivity(bt, V0, old, **kw)
    S = np.flatnonzero(sens[0][f"sens/{name}/mask"])
    files = dict(old=os.path.join(d, f"{name}_old.npz"), sens=os.path.join(d, f"{name}_sens.npz"))
    cc.save_run(files["old"], *old)
    cc.save_run(files["sens"], *sens)
    if S.size:
        ref = cc.collect(bt, V0, rows_from={name: S}, reference=True, **kw)
        ofr = cc.collect(bt, V0, rows_from={name: S}, fixed_from=ref, **kw)
        files["ref"], files["ofr"] = os.path.join(d, f"{name}_ref.npz"), os.path.join(d, f"{name}_ofr.npz")
        cc.save_run(files["ref"], *ref)
        cc.save_run(files["ofr"], *ofr)
    return name, files, time.time() - t0


def judge_change(task):
    """Worker: one (case, change): candidate, reruns, report; returns a compact summary."""
    st, name, label, files = task
    change = CHANGES[label]
    kw = dict(sets=(st,), only={name})
    old, sens = cc.load_run(files["old"]), cc.load_run(files["sens"])
    ref = cc.load_run(files["ref"]) if "ref" in files else None
    ofr = cc.load_run(files["ofr"]) if "ofr" in files else None
    t0 = time.time()
    new = run(change, **kw)
    nf = run(change, fixed_from=old, **kw)
    nfr = None
    if ref is not None:
        rows = {name: cc.case_rows(ref[0], name)}
        nfr = run(change, fixed_from=ref, rows_from=rows, **kw)
    rep = cc.report(old, new, nf, None, sens=sens, ref=ref, new_fixed_ref=nfr, old_fixed_ref=ofr)
    P = old[1]["cases"][name]["n_loadings"]
    out_by_mode = {}
    for mode in cc.MODES:
        lst = [x for x in rep["outside_loadings"][mode] if x["case"] == name]
        keys = lst[0]["keys"] if lst else {}
        out_by_mode[mode] = dict(n=len(lst[0]["loadings"]) if lst else 0, keys={k: len(v) for k, v in keys.items()},
                                 loadings=lst[0]["loadings"] if lst else [])
    flipped = sorted(it["loading"] for it in rep["modeA"]["listed"])
    sens_items = [it for it in rep["modeA2"]["sensitive"]]
    return dict(set=st, case=name, change=label, loadings=P, flipped=len(flipped), flipped_loadings=flipped,
                verdicts=rep["verdicts"], outside=out_by_mode,
                n_sensitive=int(sens[0][f"sens/{name}/mask"].sum()),
                sensitive_candidate_worst=max([it["candidate_vs_reference"]["worst_ratio"] for it in sens_items], default=None),
                sensitive_v0_worst=max([it["replaced_vs_reference"]["worst_ratio"] for it in sens_items], default=None),
                max_keff_pcm_flipped_at_fixed=max([it.get("at_fixed_rods_keff_pcm", 0) for it in rep["modeA"]["listed"]],
                                                  default=None),
                seconds=time.time() - t0)


def main():
    """Run every case and change in a pool and write ``part_e_a2_c2.json``."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--out", default=os.path.dirname(os.path.abspath(__file__)))
    ap.add_argument("--rows-only", action="store_true",
                    help="rerun only the row changes and replace them in an existing part_e_a2_c2.json")
    a = ap.parse_args()
    d = os.path.join(a.out, "work")
    os.makedirs(d, exist_ok=True)
    t0 = time.time()
    ctx = mp.get_context("fork")
    with ctx.Pool(a.workers) as pool:
        prep = pool.map(prepare, [(st, n, d) for st, n in CASES[::-1]], chunksize=1)
        files = {n: f for n, f, _ in prep}
        print("prepared", {n: round(s) for n, _, s in prep}, f"{time.time() - t0:.0f} s", flush=True)
        tasks = [(st, n, label, files[n]) for st, n in CASES[::-1] for label in CHANGES
                 if not a.rows_only or isinstance(CHANGES[label], str)]
        tasks.sort(key=lambda t: -(("764" in t[1]) * 4 + ("560" in t[1]) * 2 + 1) * (8 if "stopping" in t[2] else 1))
        res = pool.map(judge_change, tasks, chunksize=1)
    sens_summary = {n: cc.load_run(files[n]["sens"])[1]["cases"][n] for _, n in CASES}
    if a.rows_only:
        with open(os.path.join(a.out, "part_e_a2_c2.json"), encoding="utf-8") as f:
            prev = json.load(f)["results"]
        res = [r for r in prev if not isinstance(CHANGES[r["change"]], str)] + res
    with open(os.path.join(a.out, "part_e_a2_c2.json"), "w", encoding="utf-8") as f:
        json.dump(dict(date=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), numpy=np.__version__,
                       workers=a.workers, seconds=time.time() - t0, sensitivity=sens_summary, results=res),
                  f, indent=1, default=cc._json_default)
    print(f"done in {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
