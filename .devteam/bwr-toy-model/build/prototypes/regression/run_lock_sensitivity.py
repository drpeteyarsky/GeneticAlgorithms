#!/usr/bin/env python3
"""Show that the regression lock tells a real change from noise (T-M3.1-5, SPEC-BEH-001 B-5.6, B-5.7).

What it does
    Runs ``test_bwr_toy_regression.py`` against four checkouts and prints each pytest summary and the
    failure messages:

    1. ``v0``: the v0 export as it is. Expected: every test passes.
    2. ``data-edit``: a copy of the v0 ``ssga`` package in which one value of
       ``ssga/data/bwr_toy_data.json`` is changed (fuel type A ``k0`` 1.04 -> 1.0401, edited as text so
       nothing else in the file changes). Expected: every test fails with the B-5.6 message naming the file.
    3. ``tol-1e-5``: a copy in which every GA-path power-iteration tolerance of ``ssga/bwr_toy.py``
       (``tol=1e-6`` in ``haling_shape``, ``critical_search``, ``state_solve`` and the cold stuck-rod
       solve of ``evaluate_loading``; four sites) is changed to ``tol=1e-5``. Expected: the output
       cases fail with B-5.7 messages naming case, key, loading, largest difference and numpy versions.
    4. ``tol-1e-5-state-only``: as 3, but only the ``state_solve`` site (the hot all-rods-out solve),
       to show the lock also sees a narrower change.

Parameters
    ``--v0 DIR`` (default ``../v0`` next to this folder), ``--work DIR`` (default: a new temporary
    folder; copies are made there, never in the v0 export), ``--baseline STEM``.

Returns
    Exit status 0 when every scenario behaves as expected, 1 otherwise.

Assumptions
    The copies hold only the ``ssga`` package and ``COMMIT.txt``, which is all the lock needs.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOL_SITES = ("haling_shape", "critical_search", "state_solve", "stuck")


def make_copy(v0, work, name):
    """Copy the v0 ``ssga`` package and ``COMMIT.txt`` into ``work/name`` and return that path."""
    dst = os.path.join(work, name)
    shutil.copytree(os.path.join(v0, "ssga"), os.path.join(dst, "ssga"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy2(os.path.join(v0, "COMMIT.txt"), dst)
    return dst


def replace_once(path, old, new, count=1):
    """Replace ``old`` by ``new`` in a text file, exactly ``count`` times.

    Raises:
        RuntimeError: if ``old`` does not occur exactly ``count`` times.
    """
    with open(path, encoding="utf-8") as f:
        s = f.read()
    if s.count(old) != count:
        raise RuntimeError(f"{path}: expected {count} occurrence(s) of {old!r}, found {s.count(old)}")
    with open(path, "w", encoding="utf-8") as f:
        f.write(s.replace(old, new))


def run_lock(repo, baseline):
    """Run the lock against ``repo``; return ``(exit code, output text)``."""
    env = dict(os.environ, BWR_REGRESSION_REPO=repo, BWR_REGRESSION_BASELINE=baseline, PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-rf",
                        os.path.join(HERE, "test_bwr_toy_regression.py")],
                       cwd=HERE, env=env, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def main(argv=None):
    """Build the scenarios, run the lock on each, print the results; return 0 if all behave as expected."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--v0", default=os.path.join(os.path.dirname(HERE), "v0"))
    ap.add_argument("--work", default=None)
    ap.add_argument("--baseline", default=os.path.join(HERE, "bwr_toy_regression_baseline_v0"))
    a = ap.parse_args(argv)
    v0 = os.path.abspath(a.v0)
    work = a.work or tempfile.mkdtemp(prefix="lock-sensitivity-")

    scen = {"v0": v0}
    d = make_copy(v0, work, "data-edit")
    replace_once(os.path.join(d, "ssga", "data", "bwr_toy_data.json"), '"k0": 1.04,', '"k0": 1.0401,')
    scen["data-edit"] = d
    d = make_copy(v0, work, "tol-1e-5")
    replace_once(os.path.join(d, "ssga", "bwr_toy.py"), "tol=1e-6,", "tol=1e-5,", count=4)
    scen["tol-1e-5"] = d
    d = make_copy(v0, work, "tol-1e-5-state-only")
    replace_once(os.path.join(d, "ssga", "bwr_toy.py"),
                 "k_aro, phi = power_iteration(self.Ainv_hot, kin, phi0=phi0, tol=1e-6,",
                 "k_aro, phi = power_iteration(self.Ainv_hot, kin, phi0=phi0, tol=1e-5,")
    scen["tol-1e-5-state-only"] = d

    expect = {"v0": "pass", "data-edit": "B-5.6", "tol-1e-5": "B-5.7", "tol-1e-5-state-only": "B-5.7"}
    ok_all = True
    for name, repo in scen.items():
        code, out = run_lock(repo, a.baseline)
        if expect[name] == "pass":
            ok = code == 0
        elif expect[name] == "B-5.6":
            ok = code != 0 and "differs from the released data file used for the baseline" in out
        else:
            ok = code != 0 and "exceeds the lock tolerance" in out and "for the baseline" in out
        ok_all &= ok
        summary = [ln for ln in out.splitlines() if re.search(r"\d+ (passed|failed|error)", ln)]
        print(f"===== scenario {name}: expected {expect[name]}, {'as expected' if ok else 'NOT AS EXPECTED'} "
              f"(exit {code}) =====")
        print("\n".join(summary))
        print(out)
    print(f"copies in {work}")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
