"""The model's command line, ``python -m toybwr`` (SPEC-TECH-001 3.6, 4.4, 9.7, 10.1 ``test_cli.py``;
B-3.1 to B-3.3, B-3.6, B-3.8, B-9.11; test plan M4 TP-20, TP-22, TP-23, TP-39).

Most tests call ``toybwr.cli.main(argv)`` in this process (fast); two run ``python -m toybwr`` in a
fresh process to check the module entry point. Options of 1.0.0 (``--version``, ``--reference``) are
checked when the command line has them and skipped, naming M4.4, until then.

Assumptions: one BLAS thread (``conftest.py``), as for the B0 text.
"""
import json
import os
import subprocess
import sys

import numpy as np
import pytest

import toybwr
import toybwr.cli

HERE = os.path.dirname(os.path.abspath(__file__))
PARENT = os.path.dirname(os.path.dirname(HERE))
DATA_DIR = os.path.dirname(toybwr.DATA_PATH)
FILES = ("bwr_toy_data.json", "bwr_toy_data_560.json", "bwr_toy_data_764.json")
HEADER = "pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv"
with open(os.path.join(HERE, "data", "bwr_toy_regression_baseline_v0.json"), encoding="utf-8") as _f:
    B0_CLI = {rec["argv"][-1]: rec["stdout"] for rec in json.load(_f)["cli"].values()}


def run(argv, capsys):
    """Run ``toybwr.cli.main(argv)``; return (exit code, standard output, standard error)."""
    rc = toybwr.cli.main(argv)
    out, err = capsys.readouterr()
    return rc, out, err


def _error_line(err):
    """The ``error:`` lines of a standard-error text."""
    return [ln for ln in err.splitlines() if ln.startswith("error:")]


@pytest.mark.parametrize("name", FILES)
def test_random_table_equals_b0(name, capsys):
    """B-3.1, B-3.2, TP-20: ``--random 5 --seed 0 --data <core>`` prints the B0 table, exit 0."""
    rc, out, _ = run(["--random", "5", "--seed", "0", "--data", os.path.join(DATA_DIR, name)], capsys)
    assert rc == 0
    assert out == B0_CLI[name]
    lines = out.splitlines()
    assert lines[0] == HEADER and len(lines) == 6


def test_no_data_uses_model_file(capsys):
    """B-3.8, TP-23: with no ``--data`` the command uses ``toybwr/data/bwr_toy_data.json``."""
    rc, out, _ = run(["--random", "3", "--seed", "4"], capsys)
    rc2, out2, _ = run(["--random", "3", "--seed", "4", "--data", toybwr.DATA_PATH], capsys)
    assert rc == rc2 == 0 and out == out2


def test_keys_file_equals_random(tmp_path, capsys):
    """B-3.3, TP-20: a ``--keys`` CSV of the same key vectors gives the same table as ``--random``."""
    m = toybwr.ToyBWR()
    X = np.random.default_rng(2).random((3, m.n_cand))
    f = tmp_path / "keys.csv"
    np.savetxt(f, X, delimiter=",", fmt="%.17g")
    rc1, out1, _ = run(["--keys", str(f)], capsys)
    rc2, out2, _ = run(["--random", "3", "--seed", "2"], capsys)
    assert rc1 == rc2 == 0 and out1 == out2


def _bad_keys(tmp_path, text):
    """Write a key file with ``text`` and return its path."""
    f = tmp_path / "keys.csv"
    f.write_text(text)
    return str(f)


@pytest.mark.parametrize("case", ["missing_data", "invalid_json", "missing_keys", "wrong_columns",
                                  "above_one", "below_zero", "not_finite", "empty_keys"])
def test_errors_give_one_error_line_and_exit_2(case, tmp_path, capsys):
    """B-3.6, B-9.11, TP-22, TP-39: each bad input gives no table, exactly one line on standard error
    that starts ``error: <ExceptionType>:``, and exit code 2; a missing file's line names the file."""
    n = toybwr.ToyBWR().n_cand
    row = ",".join(["0.5"] * n)
    argv = {
        "missing_data": ["--data", str(tmp_path / "missing.json")],
        "invalid_json": ["--data", _bad_keys(tmp_path, "{not json")],
        "missing_keys": ["--keys", str(tmp_path / "missing.csv")],
        "wrong_columns": ["--keys", _bad_keys(tmp_path, "0.1,0.2\n")],
        "above_one": ["--keys", _bad_keys(tmp_path, row.replace("0.5", "1.01", 1) + "\n")],
        "below_zero": ["--keys", _bad_keys(tmp_path, row.replace("0.5", "-0.01", 1) + "\n")],
        "not_finite": ["--keys", _bad_keys(tmp_path, row.replace("0.5", "nan", 1) + "\n")],
        "empty_keys": ["--keys", _bad_keys(tmp_path, "")],
    }[case]
    rc, out, err = run(argv, capsys)
    assert rc == 2 and out == ""
    lines = _error_line(err)
    assert len(lines) == 1 and lines[0].split(":")[1].strip(), err
    if case.startswith("missing"):
        assert os.path.basename(argv[1]) in lines[0]


def test_unknown_option_exits_2(capsys):
    """3.6: an unknown option stops in argparse with exit code 2 (as on v0)."""
    with pytest.raises(SystemExit) as e:
        toybwr.cli.main(["--no-such-option"])
    assert e.value.code == 2


def _env():
    """Environment for ``python -m toybwr``: the parent of ``toybwr`` on PYTHONPATH, one BLAS thread."""
    env = dict(os.environ, PYTHONPATH=PARENT)
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        env[v] = "1"
    return env


def test_module_entry_point(tmp_path):
    """B-3.8, TP-23: ``python -m toybwr --random 5 --seed 0`` from another folder prints the B0 table
    for the 240 core and exits 0; a missing ``--data`` file exits 2 with one ``error:`` line."""
    p = subprocess.run([sys.executable, "-m", "toybwr", "--random", "5", "--seed", "0"], cwd=str(tmp_path),
                       env=_env(), capture_output=True, text=True, timeout=600)
    assert p.returncode == 0 and p.stdout == B0_CLI["bwr_toy_data.json"], p.stderr[-800:]
    p = subprocess.run([sys.executable, "-m", "toybwr", "--data", str(tmp_path / "x.json")], cwd=str(tmp_path),
                       env=_env(), capture_output=True, text=True, timeout=600)
    assert p.returncode == 2 and p.stdout == "" and len(_error_line(p.stderr)) == 1


@pytest.mark.parametrize("option", ["--version", "--reference"])
def test_new_options(option, capsys):
    """B-3.1, B-3.4, B-3.5, TP-20, TP-21 (from M4.4): the option exits 0 and prints something; for
    ``--version`` the output holds ``toybwr.MODEL_VERSION``."""
    with pytest.raises(SystemExit):
        toybwr.cli.main(["--help"])
    if option not in capsys.readouterr().out:
        pytest.skip(f"{option} is a 1.0.0 option that arrives at M4.4 (SPEC-TECH-001 3.6, 9.3 item 3)")
    rc, out, _ = run([option], capsys)
    assert rc == 0 and out
    if option == "--version" and hasattr(toybwr, "MODEL_VERSION"):
        assert toybwr.MODEL_VERSION in out
