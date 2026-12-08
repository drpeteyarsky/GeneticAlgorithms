"""GA-side checks of the fuel-type library and the choice of fresh types (release 2.1.0).

GA-side halves of the test hooks of SPEC-COMP-MC01-FUELLIB section 7: T-1 on the copies in
``ssga/data/`` (B-13.1) and T-16 on ``python -m ssga.bwr_toy`` (B-3.9). T-6's GA half is the existing
lock, ``tests/test_bwr_toy_regression.py``, which reads ``_2.1.0`` at 2.1.0. No ``ssga`` file changes:
the adapter re-exports the same class and runs the same command-line function (SPEC-TECH-001 9.4, 9.7).
"""
import json
import os
import subprocess
import sys

import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, ROOT)
from ssga import bwr_toy as b  # noqa: E402

NAMES = ("bwr_toy_data.json", "bwr_toy_data_560.json", "bwr_toy_data_764.json")
LIB_NAMES = [f"E{ee}G{g}" for ee in range(42, 50) for g in (0, 2, 4, 6, 8)]


def _env():
    """Environment for a child interpreter: the repository root on PYTHONPATH and one BLAS thread."""
    env = dict(os.environ)
    env["PYTHONPATH"] = ROOT
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        env.setdefault(v, "1")
    return env


def _cli(*args):
    """Run ``python -m ssga.bwr_toy <args>`` from the repository root; return (code, stdout, stderr)."""
    p = subprocess.run([sys.executable, "-m", "ssga.bwr_toy", *args], cwd=ROOT, env=_env(), capture_output=True,
                       text=True, timeout=600)
    return p.returncode, p.stdout, p.stderr


@pytest.mark.parametrize("name", NAMES)
def test_t1_ssga_copies_define_42_types(name):
    """T-1 (B-13.1): each copy in ``ssga/data/`` defines A, B and the 40 library types, the 40 marked
    library and A and B not."""
    with open(os.path.join(os.path.dirname(b.DATA_PATH), name), encoding="utf-8") as f:
        ft = json.load(f)["fuel_types"]
    assert list(ft) == ["A", "B"] + LIB_NAMES
    assert [t for t, r in ft.items() if r["library"] is True] == LIB_NAMES


def test_t16_ga_command_line_selection():
    """T-16 (B-3.9): ``python -m ssga.bwr_toy --fresh-types E45G4 --random 2`` prints the table and a
    ``model:`` line with the selection part; exit 0. The default problem through the adapter keeps
    ``types`` A and B."""
    code, out, err = _cli("--fresh-types", "E45G4", "--random", "2")
    assert code == 0, err
    assert len(out.splitlines()) == 3 and all(len(ln.split()) == 9 for ln in out.splitlines())
    want = b.ToyBWR(fresh_types=["E45G4"]).version
    assert ".types." in want and err.strip() == f"model: {want}"
    assert b.ToyBWR().types == ["A", "B"]


def test_t16_ga_command_line_reference_refused():
    """T-16: ``--reference --fresh-types all`` prints the 3.5 error line; exit 2."""
    code, out, err = _cli("--reference", "--fresh-types", "all")
    assert code == 2 and out == ""
    assert err == ("error: ToyBWRInputError: --reference evaluates the data file's own inventory; it cannot be "
                   "combined with --fresh-types\n")
