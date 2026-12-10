"""BLAS threads and the worker start method (technical spec Section 9, test 20; Section 3.6; F-0063; M4.3b).

A script run in a subprocess, with none of the three thread variables in its environment, imports numpy
before gatool (or gatool first), and runs seeds 0 and 1 of the short ``ref`` configuration under
``if __name__ == "__main__":``.  Each worker writes a probe file: whether it was forked (it sees a mark that
the script sets at run time, which a spawned worker, a new interpreter, does not have) and the three thread
variables it sees.  Expected:
* numpy first, 2 workers: ``gatool._NUMPY_FIRST`` true, workers spawned, each sees the three variables set to 1;
* gatool first, 2 workers: ``_NUMPY_FIRST`` false, workers forked, the variables 1;
* the run files of the three runs (numpy first on 2 workers, gatool first on 2 workers, gatool first on 1
  worker) are equal except the run-time fields (``time_s``, ``config.run.workers``, ``config.run.out``).
Run from the repository root:  python3 -m pytest -q tests/gatool/test_start_method.py
"""
import json
import os
import subprocess
import sys

import pytest

SRC = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
THREADS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")

SCRIPT = '''
import json, os, sys
{first}
from gatool import runner

REAL = runner._one       # bound at import, so probe never calls itself
MARK = None              # set at run time below: a forked worker inherits it, a spawned one re-imports this file


def probe(args):
    """Record how this worker started and its thread variables, then run the seed as runner._one does."""
    seed = args[1]
    with open(os.path.join(os.environ["PROBE_DIR"], f"probe{{seed}}.json"), "w") as f:
        json.dump(dict(forked=MARK is not None, pid=os.getpid(),
                       threads={{v: os.environ.get(v) for v in {threads!r}}}), f)
    return REAL(args)


if __name__ == "__main__":
    MARK = "set in the parent"
    runner._one = probe      # run() looks _one up when it starts the seeds
    with open(os.path.join(os.environ["PROBE_DIR"], "parent.json"), "w") as f:
        json.dump(dict(numpy_first=gatool._NUMPY_FIRST, pid=os.getpid()), f)
    gatool.run(gatool.config(variant="ref", seeds=[0, 1], ga=dict(pop_size=10, n_gen=3, n_cycles=2),
                             run=dict(workers=int(sys.argv[1]), out=sys.argv[2])))
'''
FIRST = {"numpy": "import numpy\nimport gatool", "gatool": "import gatool\nimport numpy"}


def run_script(tmp_path, first, workers):
    """Write and run the script; returns (parent record, {seed: probe record}, {seed: run file})."""
    d = tmp_path / f"{first}_{workers}"
    d.mkdir()
    script = d / "script.py"
    script.write_text(SCRIPT.format(first=FIRST[first], threads=THREADS))
    env = {k: v for k, v in os.environ.items() if k not in THREADS}
    env.update(PYTHONPATH=SRC, PROBE_DIR=str(d))
    p = subprocess.run([sys.executable, str(script), str(workers), str(d / "out")], cwd=str(d), env=env,
                       capture_output=True, text=True, timeout=300)
    assert p.returncode == 0, p.stdout + p.stderr
    parent = json.loads((d / "parent.json").read_text())
    probes = {s: json.loads((d / f"probe{s}.json").read_text()) for s in (0, 1)}
    runs = {s: json.loads((d / "out" / f"run_seed{s}.json").read_text()) for s in (0, 1)}
    return parent, probes, runs


def comparable(rec):
    """A run file without the fields that differ by construction between runs."""
    rec = json.loads(json.dumps(rec))
    rec.pop("time_s")
    rec["config"]["run"].pop("workers")
    rec["config"]["run"].pop("out")
    return rec


@pytest.fixture(scope="module")
def three(tmp_path_factory):
    """The three runs: numpy first on 2 workers, gatool first on 2 workers, gatool first on 1 worker."""
    tmp = tmp_path_factory.mktemp("start")
    return {k: run_script(tmp, *k) for k in (("numpy", 2), ("gatool", 2), ("gatool", 1))}


def test_numpy_first_spawns(three):
    """numpy first: _NUMPY_FIRST is true, the workers are spawned processes (not the parent) and see one BLAS
    thread through the three variables."""
    parent, probes, _ = three[("numpy", 2)]
    assert parent["numpy_first"] is True
    for p in probes.values():
        assert p["forked"] is False and p["pid"] != parent["pid"]
        assert p["threads"] == {v: "1" for v in THREADS}


def test_gatool_first_forks(three):
    """gatool first: _NUMPY_FIRST is false and the workers are forked (today's path), with the variables 1."""
    parent, probes, _ = three[("gatool", 2)]
    assert parent["numpy_first"] is False
    for p in probes.values():
        assert p["forked"] is True and p["pid"] != parent["pid"]
        assert p["threads"] == {v: "1" for v in THREADS}


def test_one_worker_runs_in_process(three):
    """One worker: the seeds run in the calling process."""
    parent, probes, _ = three[("gatool", 1)]
    assert all(p["pid"] == parent["pid"] for p in probes.values())


def test_same_run_files(three):
    """The run files do not depend on the start method or the worker count (run-time fields aside)."""
    files = {k: {s: comparable(r) for s, r in v[2].items()} for k, v in three.items()}
    assert files[("numpy", 2)] == files[("gatool", 2)] == files[("gatool", 1)]
