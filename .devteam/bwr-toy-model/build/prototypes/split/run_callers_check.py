#!/usr/bin/env python3
"""M3.5 callers check (T-M3.5-5; SPEC-TECH-001 9.6, 9.8, 9.9; B-2.3, B-12.3, B-12.4).

What it does (short settings throughout; light compute; never inside a timing window)
    1. Existing tests, unchanged: confirms ``tests/test_bwr_toy.py``, ``test_reference_ga.py``,
       ``test_ssga.py`` (and the CPGA's ``test_cpga.py``) are byte-identical to the export of the
       CPGA branch, then runs them in the split export.
    2. New tests: the adapter, data-copy and suite-runner tests; ``python -m pytest toybwr/tests``
       (``ssga`` blocked by its ``conftest.py``); and the same suite on a copy of ``toybwr/`` alone in an
       empty folder, where ``ssga`` does not exist at all.
    3. The GA-side regression lock (``build/prototypes/regression/test_bwr_toy_regression.py``) on the
       split export, against B0.
    4. ``benchmarks/run_bwr_benchmark.py run`` with pool workers under the default start method and
       under ``spawn``, on the split and on the v0 export; the result rows must be equal apart from
       timing fields.
    5. ``benchmarks/run_reference_ga.py`` with two seeds on two workers, split against v0, the same way.
    6. The CPGA branch's own code (``ssga/cpga.py``, ``ssga/pairlog.py``, ``ssga/reference_ga.py``,
       ``benchmarks/run_cpga.py``, ``tests/test_cpga.py`` from ``build/prototypes/cpga/``) in an overlay
       folder whose ``ssga/bwr_toy.py``, ``ssga/data/`` and ``toybwr/`` come from the split export:
       ``tests/test_cpga.py``; ``run_cpga.py`` with two seeds on two workers (compared with the
       unsplit CPGA export); and every call EXT-CPGA-001 lists, made directly and compared bit for bit
       with the unsplit export.
    7. Pickle round trips of 9.6 inside a spawn pool worker (a ``ToyBWR`` and a ``Problem`` sent to and
       from a worker).

Usage
    python run_callers_check.py WORKDIR      (WORKDIR: an empty scratch folder for outputs)

Exit status 0 when every check holds, 1 otherwise. The v0 and CPGA exports are only read
(``PYTHONDONTWRITEBYTECODE=1`` for every process that imports from them).
"""
import gzip
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROTO = os.path.dirname(HERE)
V0 = os.path.join(PROTO, "v0")
CPGA = os.path.join(PROTO, "cpga")
REGRESSION = os.path.join(PROTO, "regression")
EXISTING = ("tests/test_bwr_toy.py", "tests/test_reference_ga.py", "tests/test_ssga.py", "tests/test_cpga.py")
CPGA_FILES = ("ssga/cpga.py", "ssga/pairlog.py", "ssga/reference_ga.py", "benchmarks/run_cpga.py", "tests/test_cpga.py")
RESULTS = []


def env(extra=None, nobytecode=False):
    """Environment with one BLAS thread (and, for read-only exports, no bytecode writes)."""
    e = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    e.pop("PYTHONPATH", None)
    if nobytecode:
        e["PYTHONDONTWRITEBYTECODE"] = "1"
    e.update(extra or {})
    return e


def run(label, argv, cwd, ok_rc=0, **kw):
    """Run a command, record pass/fail with the tail of its output, and return the CompletedProcess."""
    p = subprocess.run(argv, cwd=cwd, capture_output=True, text=True, timeout=3600, **kw)
    tail = "\n".join((p.stdout + p.stderr).strip().splitlines()[-4:])
    ok = p.returncode == ok_rc
    RESULTS.append((label, ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {label}\n    $ {' '.join(os.path.relpath(a, cwd) if os.path.isabs(a) and a.startswith(PROTO) else a for a in argv)}"
          f"   (cwd {os.path.relpath(cwd, PROTO)}; exit {p.returncode})\n    " + tail.replace("\n", "\n    "))
    return p


def record(label, ok, detail):
    """Record one comparison result and print it."""
    RESULTS.append((label, ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {label}\n    {detail}")


def strip_times(obj):
    """Return a copy of a JSON value with every key that names a time removed (wall-clock noise)."""
    if isinstance(obj, dict):
        return {k: strip_times(v) for k, v in obj.items() if "time" not in k.lower()}
    if isinstance(obj, list):
        return [strip_times(v) for v in obj]
    return obj


def load_json(path):
    """Load a JSON or gzipped JSON file."""
    with (gzip.open(path, "rt") if path.endswith(".gz") else open(path)) as f:
        return json.load(f)


SPAWN_LAUNCHER = r'''
import multiprocessing as mp, runpy, sys
if __name__ == "__main__":
    # The start method is set before the script runs; runpy installs the script as __main__ while it runs,
    # so spawn workers re-import run_bwr_benchmark.py as their main module (SPEC-TECH-001 3.11, 9.6).
    mp.set_start_method("spawn")
    script = sys.argv[1]
    sys.argv = sys.argv[1:]
    runpy.run_path(script, run_name="__main__")
'''

CPGA_CALLS = r'''
"""Every model call EXT-CPGA-001 lists, made directly; outputs saved for a bit-for-bit comparison."""
import os, sys
import numpy as np
root, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, root)
from ssga import bwr_toy
from ssga import reference_ga as R
from ssga import cpga as C
m = bwr_toy.ToyBWR(os.path.join(root, "ssga", "data", "bwr_toy_data.json"))   # the CPGA's data file
m0 = bwr_toy.ToyBWR()                                                        # RG's ToyBWR()
a = {}
for mm, tag in ((m, "path"), (m0, "default")):
    a[f"{tag}/nodes"] = mm.nodes; a[f"{tag}/mask"] = mm.mask; a[f"{tag}/n_pos"] = np.array(mm.n_pos)
    a[f"{tag}/types"] = np.array(mm.types)
    a[f"{tag}/labels"] = np.array([mm.data["fuel_types"][t]["label"] for t in mm.types])
    a[f"{tag}/cost_Musd"] = mm.tp["cost_Musd"]
    for k in ("reference_pattern", "cand_type", "cand_E0", "cand_batch", "cell"):
        a[f"{tag}/{k}"] = np.asarray(getattr(mm, k))
    for k in ("n_cells", "n_cand", "dE", "n_steps", "target_E", "p_assy"):
        a[f"{tag}/{k}"] = np.array(getattr(mm, k))
    a[f"{tag}/SDM_min"] = np.array(mm.lim["SDM_min"]); a[f"{tag}/bpl"] = np.array(mm.lim["bundle_power_limit_MWt"])
    ref = mm.reference_pattern
    T = np.vstack([mm.cand_type[ref], mm.cand_type[ref][::-1]])
    E0 = np.vstack([mm.cand_E0[ref], mm.cand_E0[ref][::-1]]).astype(float)
    FR = np.vstack([mm.cand_batch[ref] == "fresh", (mm.cand_batch[ref] == "fresh")[::-1]])
    r = mm.evaluate_loading(T, E0, fresh=FR)                                   # (P, 60), P = 2
    r1 = mm.evaluate_loading(T[:1], E0[:1], fresh=FR[:1])                      # one loading as (1, 60)
    for k in ("E_target", "L_efpd", "pbpr", "sdm", "cost", "keff_rod", "rpf_states"):
        a[f"{tag}/batch/{k}"] = r[k]; a[f"{tag}/one/{k}"] = r1[k]
    a[f"{tag}/n_lim"] = np.array([r["n_lim"], r1["n_lim"]])
    a[f"{tag}/kinf_hot_1d"] = mm.kinf_hot(T[0], r1["E_target"][0])            # 1D (60,) call
lay = R.Layout(m0); cl = C.CLayout(m0)                                         # via RG and the CPGA's own layout
a["cl/ref_kinf"] = cl.ref_kinf; a["cl/ref_E_eoc"] = cl.ref_E_eoc
g = R.reference_genome(lay)
res = R.evaluate_population(lay, [g], 2)[0]
a["rg/F"] = np.array(res["F"]); a["rg/L_efpd"] = np.array(res["L_efpd"]); a["rg/pbpr"] = np.array(res["pbpr"])
np.savez(out, **a)
print("CPGA_CALLS_OK", len(a), "ToyBWR module:", type(m).__module__)
'''

SPAWN_PICKLE = r'''
"""9.6 round trips across a spawn worker: a ToyBWR and a Problem go to the worker and come back."""
import multiprocessing as mp, os, pickle, sys
import numpy as np
sys.path.insert(0, sys.argv[1])
from ssga import bwr_toy as b
import toybwr


def work(args):
    m, prob, X = args
    r = m.evaluate_patterns(m.decode(X))
    c, s, cv = prob.evaluate(X)
    return m, prob, r["L_efpd"], c


if __name__ == "__main__":
    mp.set_start_method("spawn")
    m = b.ToyBWR(b.DATA_PATH)
    X = np.random.default_rng(11).random((3, m.n_cand))
    with mp.Pool(2) as pool:
        m2, p2, L, c = pool.map(work, [(m, b.BWR_PROBLEMS["BWR-cost"], X)])[0]
    ok = (type(m2) is toybwr.ToyBWR and p2.func is b._f_cost
          and L.tobytes() == m.evaluate_patterns(m.decode(X))["L_efpd"].tobytes()
          and np.asarray(c).tobytes() == np.asarray(b._f_cost(X)[0]).tobytes())
    print("SPAWN_PICKLE_OK" if ok else "SPAWN_PICKLE_MISMATCH")
    sys.exit(0 if ok else 1)
'''


def main(work):
    """Run every check; return 0 when all pass."""
    work = os.path.abspath(work)
    os.makedirs(work, exist_ok=True)
    py = sys.executable

    print("# 1. Existing tests, unchanged")
    for f in EXISTING:
        with open(os.path.join(HERE, f), "rb") as a, open(os.path.join(CPGA, f), "rb") as b:
            record(f"{f} byte-identical to the export", a.read() == b.read(), "compared with build/prototypes/cpga/")
    run("existing tests pass in the split export", [py, "-m", "pytest", "-q", "-p", "no:cacheprovider", *EXISTING],
        HERE, env=env())

    print("\n# 2. New tests")
    run("adapter, data-copy and suite-runner tests", [py, "-m", "pytest", "-q", "-p", "no:cacheprovider",
        "tests/test_bwr_toy_adapter.py", "tests/test_bwr_toy_data_copies.py", "tests/test_toybwr_suite.py"],
        HERE, env=env())
    run("python -m pytest toybwr/tests (ssga blocked by conftest)", [py, "-m", "pytest", "-q", "-p", "no:cacheprovider",
        "toybwr/tests"], HERE, env=env())
    lifted = os.path.join(work, "lifted")
    shutil.rmtree(lifted, ignore_errors=True)
    shutil.copytree(os.path.join(HERE, "toybwr"), os.path.join(lifted, "toybwr"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    p = run("toybwr/tests on a copy of toybwr/ alone (no ssga anywhere)", [py, "-m", "pytest", "-q", "-p",
            "no:cacheprovider", "toybwr/tests"], lifted, env=env())
    probe = subprocess.run([py, "-c", "import importlib.util as u; print(u.find_spec('ssga'))"], cwd=lifted,
                           env=env(), capture_output=True, text=True)
    record("ssga not importable in the lifted folder", probe.stdout.strip() == "None", f"find_spec('ssga') -> {probe.stdout.strip()}")
    p = run("pytest refuses to run toybwr/tests in a process that already imported ssga",
            [py, "-c", "import sys; sys.path.insert(0, '.'); import ssga; import pytest; "
                       "sys.exit(pytest.main(['-q', '-p', 'no:cacheprovider', 'toybwr/tests']))"], HERE, ok_rc=4, env=env())

    print("\n# 3. GA-side regression lock against B0")
    run("regression lock (GA side) on the split export", [py, "-m", "pytest", "-q", "-p", "no:cacheprovider",
        os.path.join(REGRESSION, "test_bwr_toy_regression.py")], REGRESSION,
        env=env({"BWR_REGRESSION_REPO": HERE,
                 "BWR_REGRESSION_BASELINE": os.path.join(REGRESSION, "bwr_toy_regression_baseline_v0")},
                nobytecode=True))

    print("\n# 4. run_bwr_benchmark.py run with pool workers")
    launcher = os.path.join(work, "spawn_launcher.py")
    with open(launcher, "w") as f:
        f.write(SPAWN_LAUNCHER)
    rb_args = ["run", "--seeds", "2", "--gens", "3", "--pop", "12", "--problems", "BWR-cost", "BWR-margin"]
    outs = {}
    for tree, name in ((HERE, "split"), (V0, "v0")):
        for method in ("default", "spawn"):
            out = os.path.join(work, f"rbb_{name}_{method}.json.gz")
            script = os.path.join(tree, "benchmarks", "run_bwr_benchmark.py")
            argv = [py, script, *rb_args, "--out", out] if method == "default" else \
                   [py, launcher, script, *rb_args, "--out", out]
            run(f"run_bwr_benchmark.py run on {name}, start method {method}", argv, tree,
                env=env(nobytecode=name == "v0"))
            outs[(name, method)] = out
    for method in ("default", "spawn"):
        try:
            a = load_json(outs[("split", method)])
            b = load_json(outs[("v0", method)])
            same = strip_times(a["rows"]) == strip_times(b["rows"])
            record(f"run_bwr_benchmark rows equal to v0 ({method})", same,
                   f"{len(a['rows'])} runs; problems {sorted({r['problem'] for r in a['rows']})}; "
                   f"algorithms {sorted({r['algorithm'] for r in a['rows']})}")
        except (OSError, ValueError, KeyError) as e:
            record(f"run_bwr_benchmark rows equal to v0 ({method})", False, repr(e))

    print("\n# 5. run_reference_ga.py, two seeds on two workers")
    rrg = {}
    for tree, name in ((HERE, "split"), (V0, "v0")):
        out = os.path.join(work, f"rrg_{name}")
        run(f"run_reference_ga.py on {name}", [py, os.path.join(tree, "benchmarks", "run_reference_ga.py"),
            "--seeds", "0", "1", "--workers", "2", "--pop", "8", "--gen", "2", "--cycles", "2", "--out", out],
            tree, env=env(nobytecode=name == "v0"))
        rrg[name] = out
    for s in (0, 1):
        try:
            a = load_json(os.path.join(rrg["split"], f"run_seed{s}.json"))
            b = load_json(os.path.join(rrg["v0"], f"run_seed{s}.json"))
            record(f"run_reference_ga seed {s} result equal to v0", strip_times(a) == strip_times(b),
                   f"best F {a['ga_best_F']:.6f}; n_eval {a['n_eval']}")
        except (OSError, ValueError, KeyError) as e:
            record(f"run_reference_ga seed {s} result equal to v0", False, repr(e))

    print("\n# 6. The CPGA branch's own calls on the split")
    overlay = os.path.join(work, "cpga-on-split")
    shutil.rmtree(overlay, ignore_errors=True)
    os.makedirs(overlay)
    for d in ("ssga", "benchmarks", "tests"):
        shutil.copytree(os.path.join(CPGA, d), os.path.join(overlay, d), ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy2(os.path.join(HERE, "ssga", "bwr_toy.py"), os.path.join(overlay, "ssga", "bwr_toy.py"))
    shutil.rmtree(os.path.join(overlay, "ssga", "data"))
    shutil.copytree(os.path.join(HERE, "ssga", "data"), os.path.join(overlay, "ssga", "data"))
    shutil.copytree(os.path.join(HERE, "toybwr"), os.path.join(overlay, "toybwr"),
                    ignore=shutil.ignore_patterns("__pycache__", "tests"))
    for f in CPGA_FILES:
        with open(os.path.join(overlay, f), "rb") as a, open(os.path.join(CPGA, f), "rb") as b:
            record(f"overlay {f} is the CPGA branch's file", a.read() == b.read(), "byte comparison")
    run("CPGA's tests/test_cpga.py on the split adapter", [py, "-m", "pytest", "-q", "-p", "no:cacheprovider",
        "tests/test_cpga.py"], overlay, env=env())
    cp = {}
    for tree, name in ((overlay, "split"), (CPGA, "cpga-unsplit")):
        out = os.path.join(work, f"cpga_{name}")
        run(f"run_cpga.py on {name}, two seeds on two workers", [py, os.path.join(tree, "benchmarks", "run_cpga.py"),
            "--seeds", "0", "1", "--workers", "2", "--pop", "8", "--gen", "2", "--cycles", "3", "--out", out],
            tree, env=env(nobytecode=name != "split"))
        cp[name] = out
    for s in (0, 1):
        try:
            a = load_json(os.path.join(cp["split"], f"run_seed{s}.json"))
            b = load_json(os.path.join(cp["cpga-unsplit"], f"run_seed{s}.json"))
            record(f"run_cpga seed {s} result equal to the unsplit CPGA export", strip_times(a) == strip_times(b),
                   f"best F {a['ga_best_F']:.6f}; n_eval {a['n_eval']}")
        except (OSError, ValueError, KeyError) as e:
            record(f"run_cpga seed {s} result equal to the unsplit CPGA export", False, repr(e))
    calls = os.path.join(work, "cpga_calls.py")
    with open(calls, "w") as f:
        f.write(CPGA_CALLS)
    npz = {}
    for tree, name in ((overlay, "split"), (CPGA, "cpga-unsplit")):
        npz[name] = os.path.join(work, f"cpga_calls_{name}.npz")
        run(f"EXT-CPGA-001 calls on {name}", [py, calls, tree, npz[name]], work, env=env(nobytecode=name != "split"))
    try:
        import numpy as np
        with np.load(npz["split"]) as za, np.load(npz["cpga-unsplit"]) as zb:
            keys = sorted(za.files)
            bad = [k for k in keys if k not in zb.files or za[k].dtype != zb[k].dtype or za[k].shape != zb[k].shape
                   or za[k].tobytes() != zb[k].tobytes()]
            record("EXT-CPGA-001 call outputs bit-identical to the unsplit export", not bad and keys == sorted(zb.files),
                   f"{len(keys)} arrays compared; differing: {bad}")
    except (OSError, ValueError) as e:
        record("EXT-CPGA-001 call outputs bit-identical to the unsplit export", False, repr(e))

    print("\n# 7. Pickle round trips across a spawn worker (9.6)")
    sp = os.path.join(work, "spawn_pickle.py")
    with open(sp, "w") as f:
        f.write(SPAWN_PICKLE)
    run("ToyBWR and Problem through a spawn pool worker", [py, sp, HERE], work, env=env())

    n_fail = sum(1 for _, ok in RESULTS if not ok)
    print(f"\nRESULT: {len(RESULTS) - n_fail} of {len(RESULTS)} checks pass")
    return 0 if n_fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "callers-work"))
