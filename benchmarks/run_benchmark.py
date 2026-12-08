"""Run every algorithm on every problem for many seeds and save the raw results.

Usage:  python benchmarks/run_benchmark.py [--seeds 31] [--gens 200] [--pop 100] [--out results/confirmation/raw.json.gz]
"""
import argparse
import gzip
import json
import os
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from ssga import ALGORITHMS, PROBLEMS, run  # noqa: E402


def job(args):
    """Run one (problem, algorithm, seed) job and return its row.

    The row holds problem, algorithm, seed, the ``run`` summary keys and trace; when the problem carries
    a model version (the toy BWR problems, SPEC-TECH-001 5.7), the row also holds ``model_version``,
    just before trace, stamped by the process that scored the run. Rows of other problems are unchanged.
    """
    prob, alg, seed, pop, gens, extra = args
    kw = dict(extra) if extra else {}
    name = alg if not extra else f"{alg}{json.dumps(extra, sort_keys=True)}"
    summary, trace, _ = run(PROBLEMS[prob], alg, seed=seed, pop=pop, gens=gens, **kw)
    stamp = getattr(PROBLEMS[prob], "model_version", None)
    if stamp is None:
        return dict(problem=prob, algorithm=name, seed=seed, **summary, trace=trace)
    return dict(problem=prob, algorithm=name, seed=seed, **summary, model_version=stamp, trace=trace)


def main(argv=None):
    """Run every job and save ``{"config", "rows"}`` plus, when any problem run carries a model version,
    ``"model_versions": {problem: identifier}`` (SPEC-TECH-001 5.7). ``argv`` defaults to sys.argv."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=31)
    ap.add_argument("--seed-offset", type=int, default=0, help="first seed (tuning used 0; confirmation uses 1000)")
    ap.add_argument("--gens", type=int, default=200)
    ap.add_argument("--pop", type=int, default=100)
    ap.add_argument("--problems", nargs="*", default=list(PROBLEMS))
    ap.add_argument("--algorithms", nargs="*", default=list(ALGORITHMS))
    ap.add_argument("--sweep-k", nargs="*", type=int, default=[], help="extra SSGA runs with these pool sizes k")
    ap.add_argument("--sweep-tol", nargs="*", type=float, default=[],
                    help="extra FeasFirst and EpsLex runs with the tolerance they are told scaled by these factors")
    ap.add_argument("--out", default="results/confirmation/raw.json.gz")
    a = ap.parse_args(argv)
    jobs = [(p, g, s, a.pop, a.gens, None) for p in a.problems for g in a.algorithms for s in range(a.seed_offset, a.seed_offset + a.seeds)]
    jobs += [(p, "SSGA", s, a.pop, a.gens, {"k": k}) for p in a.problems for k in a.sweep_k for s in range(a.seed_offset, a.seed_offset + a.seeds)]
    jobs += [(p, alg, s, a.pop, a.gens, {"tol_scale": f}) for p in a.problems for alg in ("FeasFirst", "EpsLex")
             for f in a.sweep_tol for s in range(a.seed_offset, a.seed_offset + a.seeds)]
    with Pool() as pool:
        rows = pool.map(job, jobs, chunksize=4)
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    with (gzip.open(a.out, "wt") if a.out.endswith(".gz") else open(a.out, "w")) as f:
        out = dict(config=vars(a), rows=rows)
        versions = {p: getattr(PROBLEMS[p], "model_version", None) for p in a.problems}
        versions = {p: v for p, v in versions.items() if v is not None}
        if versions:
            out["model_versions"] = versions
        json.dump(out, f, default=float)
    print(f"wrote {len(rows)} runs to {a.out}")


if __name__ == "__main__":
    main()
