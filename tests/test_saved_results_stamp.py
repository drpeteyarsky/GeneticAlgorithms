"""The model version in saved GA results (SPEC-TECH-001 5.7; decision #13, B-5.9; SPEC-COMP-M4.4-STAMP 6).

What it checks (SPEC-COMP-M4.4-STAMP 6.3 items 1 to 4; item 5 is ``test_row_problem_model_version`` in
``tests/test_bwr_toy_adapter.py``):

1. ``benchmarks/run_benchmark.py``: ``job`` on BWR-cost gives a row with ``model_version`` equal to
   ``ssga.bwr_toy.model().version``; ``job`` on T1 gives a row without the key.
2. ``benchmarks/analyze.py`` on a synthetic raw file with no stamps writes exactly the ``results.md``
   text of the code at B0 (``2de313f9``), kept here as a literal, plus ``model_versions.json`` with
   "not recorded". This test runs today too: it pins the unstamped text before M4.4 changes the script.
3. ``analyze.py`` on a raw file with two identifiers for one problem exits with code 2 and the 5.7
   message; with ``--allow-mixed-models`` it writes the warning line at the top of ``results.md``. With
   one identifier it adds ``Model version: <identifier> (<n> runs)`` under the problem's heading.
4. ``benchmarks/run_reference_ga.py`` ``main(["--pop", "2", "--gen", "0", "--cycles", "2", "--out", <tmp>])``
   writes ``run_seed0.json`` with ``model_version`` equal to the model's ``version``, and the text
   report (file and standard output) ends with the line ``model: <identifier>``.

When these tests run
    The stamp in the scripts arrives at M4.4 commit 3 (SPEC-COMP-M4.4-STAMP 8). Until
    ``BWR_PROBLEMS["BWR-cost"].model_version`` exists, every test except the unstamped ``analyze``
    text skips and names M4.4.

Assumptions
    Run from the repository with ``python -m pytest tests``. The RB job uses population 6, not the 4 of
    SPEC-COMP-M4.4-STAMP 6.3 item 1: the GA on BWR-cost with population 4 and one generation stops with
    "zero-size array" on v0 already (F-0281 item 1). ``analyze.main`` is called with ``sys.argv`` set,
    which works before and after it gains ``argv=None``. The synthetic raw file holds every algorithm
    that ``analyze`` reads (``MAIN``), three seeds each, on problems T1 and T2, with made-up numbers.
"""
import json
import os
import re
import sys

import numpy as np
import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "benchmarks"))
from ssga import bwr_toy as b  # noqa: E402
import analyze  # noqa: E402
import run_benchmark  # noqa: E402
import run_reference_ga  # noqa: E402

M44 = "the model version in saved GA results arrives at M4.4 commit 3 (SPEC-TECH-001 5.7; SPEC-COMP-M4.4-STAMP 8)"
ID_A = "bwr-toy-1.0.0+data.45cbb63666ac"
ID_B = "bwr-toy-2.0.0-dev.1+data.0123456789ab"


def _need_stamp():
    """Skip (naming M4.4) until the BWR problems carry ``model_version``."""
    if getattr(b.BWR_PROBLEMS["BWR-cost"], "model_version", None) is None:
        pytest.skip(M44)


# =============================================================== 1. run_benchmark.job

@pytest.fixture
def bwr_registered():
    """The BWR problems in ``ssga.PROBLEMS`` for one test, as ``run_bwr_benchmark`` registers them at its
    import (SPEC-TECH-001 3.1 ``register``, 3.11); removed afterwards, so no other test sees them."""
    import ssga
    before = set(ssga.PROBLEMS)
    probs = b.register()
    added = [k for k in b.BWR_PROBLEMS if k not in before]
    yield probs
    for k in added:
        probs.pop(k, None)


def test_rb_job_stamps_bwr_row_only(bwr_registered):
    """5.7 RB row, SPEC-COMP-M4.4-STAMP 6.3 item 1: the worker's row for BWR-cost carries
    ``model_version`` = ``ssga.bwr_toy.model().version``; a T1 row has no such key; the other keys are
    those of v0 (problem, algorithm, seed, the summary keys, trace). The BWR problems are registered
    first, as ``run_bwr_benchmark.py`` does; ``run_benchmark`` alone knows only T1 to T4."""
    _need_stamp()
    row = run_benchmark.job(("BWR-cost", "GA", 0, 6, 1, None))
    assert row["model_version"] == b.model().version
    t1 = run_benchmark.job(("T1", "GA", 0, 6, 1, None))
    assert "model_version" not in t1
    assert set(row) - {"model_version"} == set(t1)
    assert list(row)[-1] == "trace"


# =============================================================== 2 and 3. analyze

ALGS = analyze.MAIN


PROBS = ("T1", "T2")


def _rows(ids=None):
    """Synthetic raw rows: problems T1 and T2 (``analyze``'s figures need two), every algorithm of
    ``analyze.MAIN``, seeds 0 to 2, made-up but fixed numbers; ``ids``, when given, is a function
    (problem, algorithm index, seed) -> identifier or None."""
    rng = np.random.default_rng(57)
    rows = []
    for prob, (ia, alg), seed in [(p, a, s) for p in PROBS for a in enumerate(ALGS) for s in range(3)]:
        best_c = float(rng.uniform(0.01, 2.0))
        s = float(rng.uniform(1.0, 5.0))
        ok = rng.random() < 0.7
        trace = [[float(e), best_c * (3 - j), s if ok else float("inf"), s * (1 + 0.1 * (2 - j)),
                  float(rng.uniform(0, 1))] for j, e in enumerate((100, 200, 300))]
        r = dict(problem=prob, algorithm=alg, seed=seed, best_c=best_c, s_acc=s if ok else float("inf"),
                 s_rel=s * 1.05, acc_frac=0.5 if ok else 0.0, hv=float(rng.uniform(0, 1)),
                 diversity=float(rng.uniform(0, 1)))
        if ids is not None and ids(prob, ia, seed) is not None:
            r["model_version"] = ids(prob, ia, seed)
        r["trace"] = trace
        rows.append(r)
    return rows


def _run_analyze(tmp_path, rows, monkeypatch, extra=()):
    """Write ``rows`` as raw.json and run ``analyze.main`` with ``--raw`` and ``--out``; return
    (exit code, out folder). Exit code 0 when ``main`` returns."""
    raw = os.path.join(str(tmp_path), "raw.json")
    out = os.path.join(str(tmp_path), "out")
    with open(raw, "w") as f:
        json.dump(dict(config={}, rows=rows), f, default=float)
    monkeypatch.setattr(sys, "argv", ["analyze.py", "--raw", raw, "--out", out, *extra])
    try:
        analyze.main()
        rc = 0
    except SystemExit as e:
        rc = e.code
    return rc, out


def _read(path):
    """Text of a file."""
    with open(path, encoding="utf-8") as f:
        return f.read()


#: results.md written by benchmarks/analyze.py at 2de313f9 for ``_rows()`` (generated once with that code;
#: the file is unchanged between 2de313f9 and the team branch before M4.4, ``git diff`` empty).
EXPECTED_RESULTS_MD = "\n".join([
    '# Benchmark results',
    '',
    'Runs per configuration: 3 (seeds 0 to 2).  Values are medians over runs.  "Acceptable" is the share of runs whose final population holds at least one solution with c <= c_star + tol.  A dash means fewer than half of the runs found an acceptable solution.',
    '',
    '## T1',
    '',
    '| Algorithm | best c | acceptable runs | best s (acceptable) | best s (within tol of own best c) | hypervolume | diversity |',
    '|---|---|---|---|---|---|---|',
    '| GA-plain | 0.5888 | 67% | 2.348 | 2.466 | 0.5499 | 0.6450 |',
    '| GA | 1.058 | 100% | 2.975 | 3.124 | 0.6208 | 0.5877 |',
    '| Lex | 0.6085 | 67% | 3.578 | 3.757 | 0.8537 | 0.7353 |',
    '| EpsLex | 1.391 | 67% | 4.007 | 4.208 | 0.0448 | 0.6662 |',
    '| FeasFirst | 1.340 | 100% | 2.366 | 2.484 | 0.3928 | 0.2712 |',
    '| Weighted | 1.303 | 67% | 4.736 | 2.485 | 0.3935 | 0.6269 |',
    '| NSGA-II | 0.5957 | 67% | 3.913 | 4.108 | 0.1342 | 0.9519 |',
    '| SSGA | 1.040 | 67% | 2.739 | 2.876 | 0.0892 | 0.5926 |',
    '| SSGA-anneal | 0.2296 | 100% | 2.251 | 2.363 | 0.6360 | 0.0720 |',
    '| SSGA-2sex | 1.755 | 67% | 4.083 | 2.543 | 0.7397 | 0.2808 |',
    '',
    '## T2',
    '',
    '| Algorithm | best c | acceptable runs | best s (acceptable) | best s (within tol of own best c) | hypervolume | diversity |',
    '|---|---|---|---|---|---|---|',
    '| GA-plain | 0.6678 | 67% | 2.086 | 2.190 | 0.2541 | 0.4175 |',
    '| GA | 0.9932 | 100% | 2.308 | 2.423 | 0.3448 | 0.1297 |',
    '| Lex | 0.8094 | 67% | 3.296 | 1.874 | 0.7795 | 0.6666 |',
    '| EpsLex | 0.4217 | 100% | 3.596 | 3.776 | 0.8153 | 0.2908 |',
    '| FeasFirst | 1.613 | 100% | 1.555 | 1.633 | 0.5253 | 0.5486 |',
    '| Weighted | 1.917 | 67% | 3.297 | 1.882 | 0.7972 | 0.0827 |',
    '| NSGA-II | 0.4839 | 67% | 4.468 | 3.431 | 0.7779 | 0.3527 |',
    '| SSGA | 1.202 | 67% | 2.998 | 2.974 | 0.3815 | 0.3355 |',
    '| SSGA-anneal | 1.427 | 33% | — | 2.714 | 0.6547 | 0.5380 |',
    '| SSGA-2sex | 0.6590 | 67% | 4.768 | 4.342 | 0.2096 | 0.6461 |',
    '',
    '# Significance tests',
    '',
    'Two-sided Mann-Whitney U tests of each SSGA variant against each baseline, Holm-corrected within each problem and measure.  A is the Vargha-Delaney effect size (probability the SSGA run is better; 0.5 = no difference, above 0.71 or below 0.29 is a large effect).  Runs with no acceptable solution count as the worst value for the acceptable-set measure.  Cells show A, with ▲ (SSGA significantly better), ▼ (significantly worse) or a blank (not significant at 0.05).',
    '',
    '## best critical value (`best_c`)',
    '',
    '| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |',
    '|---|---|---|---|---|---|---|---|---|',
    '| T1 | SSGA | 0.44 | 0.67 | 0.44 | 0.67 | 0.67 | 0.89 | 0.44 |',
    '| T1 | SSGA-anneal | 0.56 | 0.78 | 0.56 | 0.67 | 0.67 | 0.78 | 0.44 |',
    '| T1 | SSGA-2sex | 0.33 | 0.56 | 0.33 | 0.33 | 0.44 | 0.33 | 0.22 |',
    '| T2 | SSGA | 0.33 | 0.33 | 0.44 | 0.22 | 0.67 | 0.89 | 0.44 |',
    '| T2 | SSGA-anneal | 0.11 | 0.22 | 0.44 | 0.11 | 0.78 | 0.89 | 0.33 |',
    '| T2 | SSGA-2sex | 0.56 | 0.67 | 0.56 | 0.33 | 0.89 | 1.00 | 0.33 |',
    '',
    '## best nice-to-have among acceptable (`s_acc`)',
    '',
    '| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |',
    '|---|---|---|---|---|---|---|---|---|',
    '| T1 | SSGA | 0.50 | 0.56 | 0.61 | 0.72 | 0.44 | 0.50 | 0.72 |',
    '| T1 | SSGA-anneal | 0.67 | 0.78 | 0.78 | 1.00 | 0.67 | 0.67 | 1.00 |',
    '| T1 | SSGA-2sex | 0.50 | 0.33 | 0.50 | 0.50 | 0.33 | 0.50 | 0.50 |',
    '| T2 | SSGA | 0.28 | 0.22 | 0.50 | 0.44 | 0.00 | 0.50 | 0.72 |',
    '| T2 | SSGA-anneal | 0.22 | 0.00 | 0.22 | 0.00 | 0.00 | 0.22 | 0.33 |',
    '| T2 | SSGA-2sex | 0.28 | 0.00 | 0.28 | 0.00 | 0.00 | 0.28 | 0.39 |',
    '',
    "## best nice-to-have within tol of run's best (`s_rel`)",
    '',
    '| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |',
    '|---|---|---|---|---|---|---|---|---|',
    '| T1 | SSGA | 0.44 | 0.56 | 0.56 | 0.67 | 0.44 | 0.33 | 0.78 |',
    '| T1 | SSGA-anneal | 0.67 | 0.78 | 0.78 | 1.00 | 0.67 | 0.56 | 1.00 |',
    '| T1 | SSGA-2sex | 0.44 | 0.56 | 0.67 | 0.78 | 0.44 | 0.44 | 0.78 |',
    '| T2 | SSGA | 0.33 | 0.44 | 0.33 | 0.78 | 0.00 | 0.33 | 1.00 |',
    '| T2 | SSGA-anneal | 0.22 | 0.33 | 0.22 | 0.67 | 0.00 | 0.22 | 0.78 |',
    '| T2 | SSGA-2sex | 0.22 | 0.22 | 0.22 | 0.33 | 0.22 | 0.22 | 0.44 |',
    '',
    '## hypervolume (`hv`)',
    '',
    '| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |',
    '|---|---|---|---|---|---|---|---|---|',
    '| T1 | SSGA | 0.22 | 0.44 | 0.11 | 0.67 | 0.33 | 0.22 | 0.56 |',
    '| T1 | SSGA-anneal | 0.44 | 0.44 | 0.33 | 0.67 | 0.67 | 0.56 | 0.67 |',
    '| T1 | SSGA-2sex | 0.56 | 0.67 | 0.44 | 0.78 | 0.78 | 0.67 | 1.00 |',
    '| T2 | SSGA | 0.56 | 0.56 | 0.33 | 0.22 | 0.33 | 0.33 | 0.33 |',
    '| T2 | SSGA-anneal | 0.67 | 0.78 | 0.44 | 0.00 | 0.67 | 0.44 | 0.56 |',
    '| T2 | SSGA-2sex | 0.33 | 0.33 | 0.33 | 0.22 | 0.33 | 0.33 | 0.33 |',
    '',
])


def test_analyze_unstamped_text_unchanged(tmp_path, monkeypatch, capsys):
    """5.7 AN row, SPEC-COMP-M4.4-STAMP 6.3 item 2, AC-2: a raw file with no stamps gives exactly the B0
    ``results.md`` text; ``significance.json`` and the figures are written as before; from M4.4,
    ``model_versions.json`` holds "not recorded" with 30 runs for T1 and T2."""
    rc, out = _run_analyze(tmp_path, _rows(), monkeypatch)
    assert rc == 0
    assert _read(os.path.join(out, "results.md")) == EXPECTED_RESULTS_MD
    assert os.path.isfile(os.path.join(out, "significance.json"))
    assert os.path.isfile(os.path.join(out, "fig2-convergence.png"))
    mv = os.path.join(out, "model_versions.json")
    if getattr(b.BWR_PROBLEMS["BWR-cost"], "model_version", None) is not None:
        assert json.loads(_read(mv)) == {p: {"not recorded": 3 * len(ALGS)} for p in PROBS}
    else:
        assert not os.path.exists(mv)


def test_analyze_single_identifier(tmp_path, monkeypatch):
    """5.7 AN row: when every row of a problem carries one identifier, ``results.md`` gains
    ``Model version: <identifier> (<n> runs)`` under that problem's heading of the median table, and
    nothing else changes; ``model_versions.json`` counts the runs."""
    _need_stamp()
    n = 3 * len(ALGS)
    rc, out = _run_analyze(tmp_path, _rows(lambda p, ia, s: ID_A), monkeypatch)
    assert rc == 0
    text = _read(os.path.join(out, "results.md"))
    line = f"Model version: {ID_A} ({n} runs)"
    assert text.count(line) == 2
    for p in PROBS:
        i_head = text.index(f"## {p}")
        assert i_head < text.index(line, i_head) < text.index("| Algorithm |", i_head), p
    squeeze = lambda t: re.sub(r"\n{3,}", "\n\n", t)      # the added line may bring its own blank line
    assert squeeze(text.replace(line, "")) == squeeze(EXPECTED_RESULTS_MD)
    assert json.loads(_read(os.path.join(out, "model_versions.json"))) == {p: {ID_A: n} for p in PROBS}


@pytest.mark.parametrize("other", [ID_B, None], ids=["two identifiers", "identifier and not recorded"])
def test_analyze_mixed_refused(tmp_path, monkeypatch, capsys, other):
    """5.7 "Mixed identifiers": rows of one problem with two values ("not recorded" counts as a value)
    stop ``analyze`` with exit code 2 and the 5.7 message on standard error, before anything is written."""
    _need_stamp()
    rows = _rows(lambda p, ia, s: ID_A if (s < 2 or p == "T2") else other)
    n_a, n_b = 2 * len(ALGS), len(ALGS)
    rc, out = _run_analyze(tmp_path, rows, monkeypatch)
    err = capsys.readouterr().err
    assert rc == 2
    assert not os.path.exists(os.path.join(out, "results.md"))
    b_name = other or "not recorded"
    head = "error: results for T1 come from more than one model version: "
    tail = "; analyse them separately, or pass --allow-mixed-models to combine them"
    pair1 = f"{ID_A} ({n_a} runs), {b_name} ({n_b} runs)"
    pair2 = f"{b_name} ({n_b} runs), {ID_A} ({n_a} runs)"
    assert (head + pair1 + tail) in err or (head + pair2 + tail) in err, err


def test_analyze_mixed_allowed(tmp_path, monkeypatch):
    """5.7: with ``--allow-mixed-models`` the analysis goes on; ``results.md`` starts with a line naming
    the mixed problem and both identifiers; ``model_versions.json`` lists both with their counts."""
    _need_stamp()
    rows = _rows(lambda p, ia, s: ID_A if (s < 2 or p == "T2") else ID_B)
    rc, out = _run_analyze(tmp_path, rows, monkeypatch, extra=["--allow-mixed-models"])
    assert rc == 0
    head = _read(os.path.join(out, "results.md")).split("\n")[:3]
    # build note K5 5: the exact first line, one blank line, then the usual heading
    want = ("Warning: results combine more than one model version (--allow-mixed-models): "
            f"T1: {ID_A} ({2 * len(ALGS)} runs), {ID_B} ({len(ALGS)} runs)")
    assert head == [want, "", "# Benchmark results"], head
    assert json.loads(_read(os.path.join(out, "model_versions.json"))) == \
        {"T1": {ID_A: 2 * len(ALGS), ID_B: len(ALGS)}, "T2": {ID_A: 3 * len(ALGS)}}


# =============================================================== 4. run_reference_ga

def test_rrg_main_stamps_json_and_text(tmp_path, capsys):
    """5.7 RRG row, SPEC-COMP-M4.4-STAMP 6.3 item 4: ``main`` with a tiny run writes ``run_seed0.json``
    with top-level ``model_version`` = ``ToyBWR(<default data>).version`` (no ``.modified``), and the
    text report, in the file and on standard output, ends with ``model: <identifier>``."""
    _need_stamp()
    out = str(tmp_path)
    assert run_reference_ga.main(["--pop", "2", "--gen", "0", "--cycles", "2", "--out", out]) == 0
    want = b.ToyBWR(os.path.join(ROOT, "ssga", "data", "bwr_toy_data.json")).version
    with open(os.path.join(out, "run_seed0.json")) as f:
        run = json.load(f)
    assert run["model_version"] == want and not want.endswith(".modified")
    text = _read(os.path.join(out, "run_seed0.txt"))
    assert text.rstrip("\n").split("\n")[-1] == f"model: {want}"
    stdout = capsys.readouterr().out
    assert f"model: {want}" in stdout.rstrip("\n").split("\n")[-1:] + stdout.split("\n")


def test_rrg_multiseed_rows_carry_stamp(tmp_path, capsys):
    """5.7 RRG row: with two seeds, each row of ``multiseed_summary.json`` carries ``model_version`` and
    the summary text ends with ``model: <identifier>``. (Two seeds start a pool of 2 worker processes.)"""
    _need_stamp()
    out = str(tmp_path)
    assert run_reference_ga.main(["--seeds", "0", "1", "--pop", "2", "--gen", "0", "--cycles", "2",
                                  "--workers", "2", "--out", out]) == 0
    want = b.model().version
    with open(os.path.join(out, "multiseed_summary.json")) as f:
        rows = json.load(f)
    assert [r["model_version"] for r in rows] == [want, want]
    assert _read(os.path.join(out, "multiseed_summary.txt")).rstrip("\n").split("\n")[-1] == f"model: {want}"
