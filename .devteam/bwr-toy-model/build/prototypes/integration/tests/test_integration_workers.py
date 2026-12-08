"""Integration through ``ssga.bwr_toy`` with pool workers: the benchmark harness and the reference GA script
(SPEC-COMP-M4.9-INTEG items I-6 and I-7; SPEC-TECH-001 3.11, 5.7, 9.6, 10.2; T-M4.9-4, D-0025).

What it checks
    The repository's own scripts, run unchanged as command lines in fresh processes, reach the model
    through the shim in their worker processes and stamp the saved results with the model identifier:

    * I-6: ``benchmarks/run_bwr_benchmark.py run`` with BWR-cost, BWR-margin and T1, two seeds,
      population 10 and five generations, on a pool of two workers; once with the platform's default
      start method and once under ``spawn``. The test asserts that the script ran under the start
      method it asked for, as for I-7. Every BWR row carries ``model_version`` equal to
      ``ssga.bwr_toy.model().version``; T1 rows carry none; the raw file has top-level
      ``model_versions`` for the two BWR problems only. Then ``run_bwr_benchmark.py analyze`` on the raw
      file exits 0, writes ``model_versions.json``, and ``results.md`` has the line
      ``Model version: <identifier> (<n> runs)`` under each BWR heading and none under T1.
    * I-7: ``benchmarks/run_reference_ga.py --seeds 0 1 --workers 2`` with population 4, two
      generations and two cycles, with the default start method and under ``spawn``. Each run JSON has
      top-level ``model_version`` equal to the identifier, each summary row has it, and each text
      report, the summary text and standard output end with ``model: <identifier>``. The test also
      asserts that the script ran under the start method it asked for: ``spawn``, or the platform's
      default (the first of ``multiprocessing.get_all_start_methods()``).

How the start method and the worker count are set
    The scripts are not changed. Each run goes through a small wrapper written to the test's temporary
    folder. The wrapper imports the script as a module (so, as when the script itself is the main
    module, the BWR problems are registered at import in every spawned worker), sets the start method
    when asked, and calls the script's ``main``. The pool size of ``run_benchmark.py`` is ``Pool()``'s
    default, ``os.process_cpu_count()`` (Python 3.13); the wrapper's process gets
    ``PYTHON_CPU_COUNT=2`` so that default is 2. ``run_reference_ga.py`` takes ``--workers 2``.

Assumptions
    Python 3.13 or later (``PYTHON_CPU_COUNT``); on an older Python the harness pool takes every CPU,
    which still exercises the workers. Run from the repository root with ``python -m pytest tests``, with
    no ``BWR_*`` variable set. The I-6 settings are the smallest tried with which both ``run`` and
    ``analyze`` exit 0 (see ``RB_ARGS``). The four tests take about 17 s together on an otherwise idle
    machine with four logical processors, and longer when other work shares the processors.
"""
import gzip
import json
import multiprocessing
import os
import subprocess
import sys

import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, ROOT)
from ssga import bwr_toy  # noqa: E402

BWR = ("BWR-cost", "BWR-margin")
#: I-6 settings: the two BWR problems plus one T problem, two seeds, a small population and length that
#: ``analyze`` accepts (population 6 with 1 or 3 generations makes its log-scaled figure 2 fail, because
#: every plotted BWR median is inf, F-0323; population 10 with 5 generations is the smallest tried that passes).
RB_ARGS = ["--seeds", "2", "--pop", "10", "--gens", "5", "--problems", "BWR-cost", "BWR-margin", "T1"]
#: I-7 settings: two seeds on two workers, small population and length, the smallest cycle count.
RRG_ARGS = ["--seeds", "0", "1", "--workers", "2", "--pop", "4", "--gen", "2", "--cycles", "2"]

WRAPPER = r'''"""Run one repository script's main() with a chosen multiprocessing start method (test wrapper).

The repository root and the script name come from the environment (INTEG_ROOT, INTEG_SCRIPT), not from
the command line, because a spawned worker imports this file as __mp_main__ with its own sys.argv.
"""
import multiprocessing as mp
import os
import sys

ROOT, SCRIPT = os.environ["INTEG_ROOT"], os.environ["INTEG_SCRIPT"]
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "benchmarks"))
# imported at module level, so a spawned worker (which imports this file as __mp_main__) registers the
# BWR problems exactly as when the script itself is the main module
mod = __import__(SCRIPT)

if __name__ == "__main__":
    method = sys.argv[1]
    if method != "default":
        mp.set_start_method(method)
    print(f"wrapper: start method {mp.get_start_method()}, process cpu count {os.process_cpu_count()}", flush=True)
    sys.argv = [SCRIPT + ".py"] + sys.argv[2:]
    rc = mod.main()
    sys.exit(rc or 0)
'''


def _identifier():
    """The identifier every BWR result must carry: the shared model's ``version`` (SPEC-TECH-001 5.7)."""
    return bwr_toy.model().version


def _run(tmp_path, script, method, args):
    """Run ``benchmarks/<script>.py``'s ``main`` through the wrapper in a fresh process.

    Args:
        tmp_path: folder for the wrapper (the working directory is the repository root).
        script: ``run_bwr_benchmark`` or ``run_reference_ga``.
        method: ``default`` or a start method name for ``multiprocessing.set_start_method``.
        args: the script's own arguments.

    Returns:
        The finished ``subprocess.CompletedProcess`` (text output).
    """
    wrapper = tmp_path / "wrapper.py"
    wrapper.write_text(WRAPPER)
    env = {k: v for k, v in os.environ.items() if not k.startswith("BWR_")}
    env["PYTHON_CPU_COUNT"] = "2"   # Pool() in run_benchmark.py then starts two workers (Python 3.13)
    env["INTEG_ROOT"], env["INTEG_SCRIPT"] = ROOT, script
    return subprocess.run([sys.executable, str(wrapper), method, *args], cwd=ROOT, env=env,
                          capture_output=True, text=True, timeout=600)


def _expected_start_method(method):
    """The start method a wrapper run must report.

    Args:
        method: ``default`` or a start method name, as passed to ``_run``.

    Returns:
        ``method`` itself, or for ``default`` the platform's default start method. The multiprocessing
        documentation states that the first entry of ``get_all_start_methods()`` is the default; it is
        read here, not hard-coded, because the default differs by platform and Python version.
    """
    return multiprocessing.get_all_start_methods()[0] if method == "default" else method


def _ok(p):
    """Assert a finished process exited 0 with no traceback; return its standard output."""
    assert p.returncode == 0, p.stdout[-2000:] + p.stderr[-4000:]
    assert "Traceback" not in p.stderr, p.stderr[-4000:]
    return p.stdout


@pytest.mark.parametrize("method", ["default", "spawn"])
def test_i6_benchmark_harness_pool_workers(tmp_path, method):
    """I-6: the harness on BWR-cost, BWR-margin and T1 with two pool workers stamps BWR rows only, and
    ``analyze`` writes the per-problem model version line and ``model_versions.json``."""
    want = _identifier()
    raw = tmp_path / "raw.json.gz"
    out = _ok(_run(tmp_path, "run_bwr_benchmark", method, ["run", *RB_ARGS, "--out", str(raw)]))
    # The wrapper prints the start method in force when the script's main() runs. run_benchmark.py
    # builds its pool with Pool(), which uses that global method, so this line is the start method the
    # two workers ran under: spawn, or the platform's default (F-0329, as for I-7 under F-0327 Q-4).
    assert f"wrapper: start method {_expected_start_method(method)}," in out, out[:500]
    assert "process cpu count 2" in out   # Pool() holds two workers
    with gzip.open(raw, "rt") as f:
        data = json.load(f)
    rows = data["rows"]
    n_alg = len({r["algorithm"] for r in rows})
    assert len(rows) == 3 * 2 * n_alg and n_alg >= 2
    for r in rows:
        if r["problem"] in BWR:
            assert r["model_version"] == want, r["model_version"]
        else:
            assert r.get("model_version") is None, r["problem"]
    assert data["model_versions"] == {p: want for p in BWR}

    res = tmp_path / "res"
    _ok(_run(tmp_path, "run_bwr_benchmark", "default", ["analyze", "--raw", str(raw), "--out", str(res)]))
    with open(res / "model_versions.json") as f:
        mv = json.load(f)
    n = 2 * n_alg
    assert mv["BWR-cost"] == {want: n} and mv["BWR-margin"] == {want: n}
    text = (res / "results.md").read_text().split("\n")
    line = f"Model version: {want} ({n} runs)"
    for p in BWR:
        i = text.index(f"## {p}")
        assert text[i + 2] == line, text[i:i + 3]
    i = text.index("## T1")
    assert not text[i + 2].startswith("Model version:")


@pytest.mark.parametrize("method", ["default", "spawn"])
def test_i7_reference_ga_two_workers(tmp_path, method):
    """I-7: ``run_reference_ga.py`` with two seeds on two workers stamps each run JSON, each summary row,
    each text report, the summary text and standard output with the identifier."""
    want = _identifier()
    out_dir = tmp_path / "rrg"
    stdout = _ok(_run(tmp_path, "run_reference_ga", method, [*RRG_ARGS, "--out", str(out_dir)]))
    # The wrapper prints the start method in force when the script's main() runs. run_reference_ga.py
    # builds its pool with multiprocessing.Pool(), which uses that global method, so this line is the
    # start method the two workers ran under (F-0327 Q-4).
    assert f"wrapper: start method {_expected_start_method(method)}," in stdout, stdout[:500]
    last = f"model: {want}"
    for seed in (0, 1):
        with open(out_dir / f"run_seed{seed}.json") as f:
            assert json.load(f)["model_version"] == want
        assert (out_dir / f"run_seed{seed}.txt").read_text().rstrip("\n").split("\n")[-1] == last
    with open(out_dir / "multiseed_summary.json") as f:
        assert [r["model_version"] for r in json.load(f)] == [want, want]
    assert (out_dir / "multiseed_summary.txt").read_text().rstrip("\n").split("\n")[-1] == last
    assert stdout.rstrip("\n").split("\n")[-1] == last
    assert "on 2 workers" in stdout
