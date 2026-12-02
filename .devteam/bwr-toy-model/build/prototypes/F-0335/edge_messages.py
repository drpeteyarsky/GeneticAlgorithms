"""Edge checks of the F-0335/F-0343/F-0344 message texts, run from the root of a scratch export.

Usage: python edge_messages.py   (cwd = an export root that holds toybwr/ and, for the GA part, tests/)

Prints each message the change produces in the cases a normal run does not reach: shapes that differ,
equal values in another data type, -0.0 against 0.0, NaN on one side, a missing baseline, a ``_v0``
baseline with another commit, the blocked import of the GA package, and (v3, F-0351) the two
``test_physics.py`` messages: no stored fast set, and a model without ``_solve``. Each line is checked for
internal terms ("B0", "SPEC-", "-dev.", "check 1"). Exits 1 if any is found. Not a committed test.
"""
import os
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.getcwd())
from toybwr.tests import test_regression as rd  # noqa: E402  (module import loads the running baseline)

INTERNAL = ("B0", "SPEC-", "-dev.", "check 1")
lines = []


def show(label, text):
    """Print one message with its label and record it for the internal-term check.

    Args:
        label: what case the message is for.
        text: the message text.
    """
    print(f"[{label}] {text}")
    lines.append(text)


a = np.array([[1.0, 2.0], [3.0, 4.0]])
show("shape differs", rd.explain_difference("result", "keff", a, a[:1]))
show("equal values, other dtype", rd.explain_difference("result", "n_fresh", np.array([1, 2]), np.array([1.0, 2.0])))
show("-0.0 against 0.0", rd.explain_difference("result", "keff", np.array([0.0]), np.array([-0.0])))
show("NaN on one side", rd.explain_difference("result", "pbpr", np.array([1.0, np.nan]), np.array([1.0, 1.0])))
show("flag changed", rd.explain_difference("result", "search_converged", np.array([[True, True]]), np.array([[True, False]])))
show("solve_core power_map", rd.explain_difference("solve_core", "power_map", np.ones((2, 3)), np.ones((2, 3)) + 5e-5))
show("key with no bounds", rd.explain_difference("result", "new_key", np.array([1.0]), np.array([1.5])))
try:
    rd._baseline_tag("3.0.0", os.path.join("toybwr", "tests", "data"))
except LookupError as e:
    show("missing baseline (model side)", str(e))
show("_v0 with another commit (model side)", rd._metadata_mismatch("v0", {"commit": "0" * 40}, "1.0.0"))
if os.path.isdir("tests"):
    sys.path.insert(0, "tests")
    import test_bwr_toy_regression as ga  # noqa: E402
    try:
        ga._baseline_tag("3.0.0", os.path.join("toybwr", "tests", "data"))
    except LookupError as e:
        show("missing baseline (GA side)", str(e))
    show("_v0 with another commit (GA side)", ga._metadata_mismatch("v0", {"commit": "0" * 40}, "1.0.0"))
    assert ga.TOLERANCES is rd.lock_limits.TOLERANCES or ga.TOLERANCES == rd.lock_limits.TOLERANCES
# The import blocker: a pytest run that imports the GA package from a model test, in a scratch file
probe = os.path.join("toybwr", "tests", "test_zz_edge_probe.py")
with open(probe, "w") as f:
    f.write("def test_probe():\n    import importlib\n    importlib.import_module('s' + 'sga')\n")
try:
    p = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", probe],
                       capture_output=True, text=True)
    msg = [ln for ln in p.stdout.splitlines() if ln.startswith("E ") and "(blocked:" in ln]
    show("blocked import (conftest)", msg[0].strip() if msg else "NOT FOUND")
finally:
    os.remove(probe)
# v3 (F-0351): the two test_physics.py messages a 2.0.0 run cannot reach
from toybwr.tests import test_physics as ph  # noqa: E402
_real_major, _real_version = ph._major, getattr(ph.toybwr, "MODEL_VERSION", None)
ph._major = lambda: 9                         # a MAJOR version with no stored set
ph.toybwr.MODEL_VERSION = "9.0.0"
try:
    ph._v13_picks("c240")
except LookupError as e:
    show("no stored fast set (test_physics.py)", str(e))
finally:
    ph._major, ph.toybwr.MODEL_VERSION = _real_major, _real_version
try:
    ph.test_v13b_seam_fast_subset({"c240": object()}, "c240", None, None)   # a model without _solve
except BaseException as e:                     # pytest.skip raises Skipped, a BaseException
    show("model without _solve (test_physics.py skip)", getattr(e, "msg", str(e)))
bad = [t for t in lines if any(w in t for w in INTERNAL)]
print("internal terms found:", bad if bad else "none")
sys.exit(1 if bad else 0)
