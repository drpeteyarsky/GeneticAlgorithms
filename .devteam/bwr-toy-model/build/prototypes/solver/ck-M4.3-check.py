"""Smoke checks of the M4.3 prototype checks build ``ck/`` (T-M4.3-12; SPEC-COMP-M4.3-CHECKS 4, 5, 7).

What it does
    Imports ``toybwr`` from the workspace export ``ck/`` and checks, printing one line per result:
    (1) a sample of evaluation-time rules raise ``ToyBWRInputError`` with their message; (2) a batch
    of one given as 1D arrays gives results equal bit for bit to the same loading as a (1, ...) batch;
    (3) ``power_iteration`` and ``_power_iteration`` agree bit for bit; (4) every shipped file loads;
    (5) a few load rules fire on edited copies of the 240 file.
    It is a prototype smoke test, not the full ``test_errors.py`` of note section 7.

Usage
    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -B ck-M4.3-check.py

Returns exit code 0 when every line passes.
"""
import copy
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "ck"))
import numpy as np  # noqa: E402
import toybwr  # noqa: E402
import toybwr.model as tm  # noqa: E402

assert os.path.dirname(toybwr.__file__) == os.path.join(HERE, "ck", "toybwr"), toybwr.__file__
E = toybwr.ToyBWRInputError
ok = True


def check(label, cond):
    """Print one result line and record a failure."""
    global ok
    ok &= bool(cond)
    print(f"{'PASS' if cond else 'FAIL'}  {label}")


def raises(label, fn, part):
    """Check that fn() raises ToyBWRInputError whose message contains part."""
    try:
        fn()
    except E as e:
        check(f"{label}: {e}", part in str(e))
        return
    except Exception as e:  # noqa: BLE001
        check(f"{label}: wrong type {type(e).__name__}: {e}", False)
        return
    check(f"{label}: no error", False)


m = toybwr.ToyBWR()
X = np.random.default_rng(2026).random((4, m.n_cand))
pat = m.decode(X)
t, E0 = m.cand_type[pat], m.cand_E0[pat]
raises("E-E01 shape", lambda: m.decode(np.zeros((5, m.n_cand + 1))), f"keys must have shape (P, {m.n_cand})")
raises("E-E01 finite", lambda: m.decode(np.full((1, m.n_cand), np.nan)), "finite")
raises("E-E01 empty", lambda: m.decode(np.zeros((0, m.n_cand))), "at least one loading is needed")
check("E-E02 values outside [0, 1] allowed", m.decode(X * 3 - 1).shape == (4, m.n_pos))
bad = pat.copy(); bad[3, 22] = bad[3, 7]
raises("E-E04 duplicate", lambda: m.evaluate_patterns(bad), f"loading 3 loads candidate {pat[3, 7]} at positions 7 and 22")
raises("E-E04 dtype", lambda: m.evaluate_patterns(pat.astype(float)), "integer")
tb = t.copy(); tb[0, 5] = -1
raises("E-E05 range", lambda: m.evaluate_loading(tb, E0), "fuel-type index must be 0..1 (A, B); got -1 at loading 0, position 5")
Eb = E0.copy(); Eb[2, 0] = 15000.0
raises("E-E06 MWd/t hint", lambda: m.evaluate_loading(t, Eb), "was MWd/t passed?")
raises("E-E07 fresh shape", lambda: m.evaluate_loading(t, E0, fresh=np.zeros(m.n_pos, bool)), "fresh must have shape")
raises("E-E03 encode", lambda: m.encode(np.r_[pat[0, :-1], pat[0, 0]]), f"candidate {pat[0, 0]} appears twice")
raises("E-E09", lambda: tm.power_iteration(m.Ainv_hot, np.ones((1, 140))), f"last dimension must be {m.n_pos}")
raises("E-E10", lambda: tm.build_operator(m.mask, dict(m.hot, symmetry="half")), "symmetry must be 'quarter' or 'none'; got 'half'")
raises("core_data_path", lambda: toybwr.core_data_path(241), "240, 560 or 764")
check("ToyBWRInputError is a ValueError", issubclass(E, ValueError))

# F-0022 A: batch of one
r1 = m.evaluate_patterns(pat[1])
r2 = m.evaluate_patterns(pat[1:2])
same = all((r1[k] is None and r2[k] is None) or np.array_equal(np.asarray(r1[k]), np.asarray(r2[k])) for k in r2)
check("1D evaluate_patterns == (1, n_pos) bit for bit", same and r1["L_efpd"].shape == (1,))
fr = m.cand_fresh[pat[1]]
r3 = m.evaluate_loading(t[1], E0[1], fresh=fr)
r4 = m.evaluate_loading(t[1:2], E0[1:2], fresh=fr[None])
check("1D evaluate_loading == (1, n_pos) bit for bit",
      all((r3[k] is None and r4[k] is None) or np.array_equal(np.asarray(r3[k]), np.asarray(r4[k])) for k in r4))
check("1D decode == (1, n_cand)", np.array_equal(m.decode(X[0]), m.decode(X[:1])))
kin = m.kinf_hot(t, E0)
a = tm.power_iteration(m.Ainv_hot, kin, tol=1e-6, beta=m.beta_hot)
b = tm._power_iteration(m.Ainv_hot, kin, tol=1e-6, beta=m.beta_hot)
check("power_iteration == _power_iteration", np.array_equal(a[0], b[0]) and np.array_equal(a[1], b[1]))

# load rules
for n in (240, 560, 764):
    check(f"shipped {n} loads", toybwr.ToyBWR(toybwr.core_data_path(n)).n_pos > 0)
d0 = json.load(open(toybwr.DATA_PATH))
cases = [("E-L03", lambda d: d.pop("cycle"), "missing section 'cycle'"),
         ("E-L04", lambda d: d["cycle"].pop("k_target"), "missing key 'cycle.k_target'"),
         ("E-L05/09", lambda d: d["cycle"].__setitem__("n_steps", 0), "cycle.n_steps must be an integer >= 1; got 0"),
         ("E-L07", lambda d: d["diffusion"]["hot"].__setitem__("albedo", 1.2), "diffusion.hot.albedo must be in [0, 1]; got 1.2"),
         ("E-L08", lambda d: d["fuel_types"]["B"].__setitem__("b", -0.01), "fuel_types.B.b must be a finite number >= 0; got -0.01"),
         ("E-L10", lambda d: d["limits"].__setitem__("SDM_min", 0), "limits.SDM_min must be > 0; got 0"),
         ("E-L12", lambda d: d["inventory"][17].__setitem__("type", "C"), "inventory[17].type 'C' is not a defined fuel type (defined: A, B)")]
with tempfile.TemporaryDirectory() as tmp:
    for label, edit, part in cases:
        d = copy.deepcopy(d0)
        edit(d)
        p = os.path.join(tmp, "bwr_toy_data.json")
        json.dump(d, open(p, "w"))
        raises(label, lambda: toybwr.ToyBWR(p), part)
    p = os.path.join(tmp, "bwr_toy_data.json")
    open(p, "w").write('{"a": 1,\n "b" 2}')
    raises("E-L02", lambda: toybwr.ToyBWR(p), "bwr_toy_data.json: not valid JSON at line 2")
print("ALL PASS" if ok else "SOME CHECKS FAILED")
sys.exit(0 if ok else 1)
