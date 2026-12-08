"""The model's command line, ``python -m toybwr`` (SPEC-TECH-001 3.6, 4.4, 9.7, 10.1 ``test_cli.py``;
B-3.1 to B-3.3, B-3.6, B-3.8, B-9.11; test plan M4 TP-20, TP-22, TP-23, TP-39).

Most tests call ``toybwr.cli.main(argv)`` in this process (fast); two run ``python -m toybwr`` in a
fresh process to check the module entry point. Options of 1.0.0 (``--version``, ``--reference``) are
checked when the command line has them and skipped, naming M4.4, until then.

The table tests compare with the CLI text of the baseline that the running ``toybwr.MODEL_VERSION``
selects (SPEC-TECH-001 7.6, the rule of ``test_regression._baseline_tag``): B0 (``_v0``) on v0 and on
1.x without its own file, ``_2.0.0-dev.1`` on the hot worth step, and so on (F-0304 (b), the Team
Lead's D-0023 ruling). Before F-0304 they read the B0 text directly, so they failed on every
number-moving step.

The baseline is looked up when a test uses it, not at import (F-0302 item 4). On a version with no
baseline of its own, such as commit A of a number-moving step (SPEC-COMP-M4.5-HOTWORTH 4), only the
tests that compare with the baseline fail, each with the rule-5 message of ``_baseline_tag``
(SPEC-COMP-M4.4-STAMP 7.1); the other tests of this module still run.

Assumptions: one BLAS thread (``conftest.py``), as for the baseline texts.
"""
import functools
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


def _cli_text(tag):
    """CLI text of ``--random 5 --seed 0`` per data-file base name, from the baseline ``tag``.

    Raises:
        OSError: the baseline's ``.json`` is missing. KeyError: it holds no ``cli`` record.
    """
    with open(os.path.join(HERE, "data", f"bwr_toy_regression_baseline_{tag}.json"), encoding="utf-8") as f:
        return {rec["argv"][-1]: rec["stdout"] for rec in json.load(f)["cli"].values()}


@functools.lru_cache(maxsize=None)
def _running_baseline():
    """The running version's baseline tag and its CLI text (7.6; F-0304 (b)), read at first use.

    Returns:
        (tag, {data-file base name: stdout text}).

    Raises:
        LookupError: the running version has no baseline of its own (rule 5 of SPEC-COMP-M4.4-STAMP
            7.1), from ``_baseline_tag``. The model-side lock module raises it on import, so it is
            imported here and not at the top of this module (F-0302 item 4).
    """
    from toybwr.tests.test_regression import _baseline_tag
    tag = _baseline_tag(getattr(toybwr, "MODEL_VERSION", None), os.path.join(HERE, "data"))
    return tag, _cli_text(tag)


def _baseline():
    """``_running_baseline()`` inside a test: a version with no baseline fails that test only, with the
    rule-5 message (F-0302 item 4)."""
    try:
        return _running_baseline()
    except LookupError as e:
        message = str(e)
    pytest.fail(message, pytrace=False)   # outside ``except``, so the report shows the message once


def run(argv, capsys):
    """Run ``toybwr.cli.main(argv)``; return (exit code, standard output, standard error)."""
    rc = toybwr.cli.main(argv)
    out, err = capsys.readouterr()
    return rc, out, err


def _error_line(err):
    """The ``error:`` lines of a standard-error text."""
    return [ln for ln in err.splitlines() if ln.startswith("error:")]


@pytest.mark.parametrize("name", FILES)
def test_random_table_equals_version_baseline(name, capsys):
    """B-3.1, B-3.2, TP-20; F-0304 (b): ``--random 5 --seed 0 --data <core>`` prints the table of the
    running version's baseline (``_baseline``; B0 on v0 and 1.x), exit 0."""
    tag, want = _baseline()
    rc, out, _ = run(["--random", "5", "--seed", "0", "--data", os.path.join(DATA_DIR, name)], capsys)
    assert rc == 0
    assert out == want[name], f"differs from the _{tag} baseline text"
    lines = out.splitlines()
    assert lines[0] == HEADER and len(lines) == 6


def test_cli_baseline_follows_running_version():
    """F-0304 (b) regression test (SPEC-TECH-001 7.6): the table tests read the baseline that the
    running ``toybwr.MODEL_VERSION`` selects: ``v0`` with no version or at MAJOR 1, the version's own
    file otherwise; that file holds the text for all three cores. Where it is not B0, each core's text
    differs from B0's, so a step baseline that held B0's text would fail here (F-0302 item 5; the same
    check as the GA side's test of this name)."""
    v = getattr(toybwr, "MODEL_VERSION", None)
    tag, want = _baseline()
    assert tag == ("v0" if v is None or v.split(".")[0] == "1" else v)
    assert set(want) == set(FILES)
    if tag != "v0":
        b0 = _cli_text("v0")
        # User terms (F-0351): the message names both baselines by their tags
        assert all(want[name] != b0[name] for name in FILES), (
            f"_{tag}, the baseline of this model version, holds the same command-line text as _v0, "
            f"the baseline of the original model")


def test_baseline_lookup_is_lazy(monkeypatch):
    """F-0302 item 4 regression test: the module imports on a version with no baseline of its own
    (commit A of a number-moving step), and a baseline test then fails with the rule-5 message, not
    at collection. Checked with a version string that has no files."""
    monkeypatch.setattr(toybwr, "MODEL_VERSION", "9.0.0-no-such-baseline", raising=False)
    _running_baseline.cache_clear()
    try:
        with pytest.raises(pytest.fail.Exception, match="no regression baseline for model version 9.0.0"):
            _baseline()
    finally:
        _running_baseline.cache_clear()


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
    """B-3.8, TP-23; F-0304 (b): ``python -m toybwr --random 5 --seed 0`` from another folder prints the
    running version's baseline table (``_baseline``) for the 240 core and exits 0; a missing
    ``--data`` file exits 2 with one ``error:`` line."""
    tag, want = _baseline()
    p = subprocess.run([sys.executable, "-m", "toybwr", "--random", "5", "--seed", "0"], cwd=str(tmp_path),
                       env=_env(), capture_output=True, text=True, timeout=600)
    assert p.returncode == 0 and p.stdout == want["bwr_toy_data.json"], (tag, p.stderr[-800:])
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
