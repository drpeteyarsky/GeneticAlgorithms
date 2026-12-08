"""Runs the model's own tests in a fresh process (SPEC-TECH-001 9.8 check 4, 10.2, B-5.1, B-12.3).

``toybwr/tests`` must run where ``ssga`` has not been imported (its ``conftest.py`` blocks ``ssga``
and stops if it is already imported). So this GA-side test starts ``python -m pytest -q toybwr/tests``
in a subprocess from the repository root, asserts exit code 0, and shows the tail of the output on
failure. This is how ``python -m pytest tests`` keeps running the whole suite.
"""
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def test_toybwr_suite_passes_in_own_process():
    """SPEC-TECH-001 10.2 ``test_toybwr_suite.py``: the model suite passes in its own process."""
    env = dict(os.environ)
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        env.setdefault(v, "1")   # one BLAS thread, as for the B0 baseline
    p = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "toybwr/tests"],
                       cwd=ROOT, env=env, capture_output=True, text=True, timeout=1200)
    tail = "\n".join((p.stdout + p.stderr).splitlines()[-40:])
    assert p.returncode == 0, f"python -m pytest toybwr/tests exited {p.returncode}:\n{tail}"
