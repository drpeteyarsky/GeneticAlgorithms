"""T-MC02-4c checks of the numbers and code lines that D-0055 (commit D2) added to the docs.

Usage (run from the code tree, so that relative data paths resolve as the guide writes them):
    cd /tmp/mc02-M && python -I <this file> /tmp/mc02-M /tmp/mc02-D2

Parameters (argv): <tree_code> the code head M (run), <tree_docs> commit D2 (read only).

Each check prints one line, "OK" or "FAIL", with the value the run gives and the text the docs
quote.  Traces: TEST-PLAN-MC02 MC2-D4 (quoted numbers), MC2-D6 (quoted messages), MC2-D7 (the
guide's code), MC2-D8 (extrapolation limits), MC2-D9 (glossary); B-14.5, B-14.7, B-14.9.

Assumptions: the docs' code is run exactly as written, in a fresh model, with one BLAS thread set
by the caller.  "A choice that holds a library type" (guide 2.2) is evaluated by fuel type and
exposure with ``evaluate_loading`` on two different choices, to show the result does not depend on
which library type is chosen.  Expected values come from the docs text; the model is not read.

Returns: exit code 0 if every check is OK, 1 otherwise.
"""
import contextlib
import io
import json
import re
import sys
import textwrap

import numpy as np

code, docs = sys.argv[1:3]
sys.path.insert(0, code)
import toybwr  # noqa: E402
from toybwr import ToyBWR, ToyBWRInputError  # noqa: E402

ug = open(f"{docs}/docs/bwr-toy/user-guide/bwr-toy-user-guide.md").read()
man = open(f"{docs}/docs/bwr-toy/manual/bwr-toy-manual.md").read()
rn = open(f"{docs}/docs/bwr-toy/release-notes-2.2.0.md").read()
glo = open(f"{docs}/docs/glossary.md").read()
bad = 0


def check(name, ok, got, doc):
    """Print one result line and count failures."""
    global bad
    bad += not ok
    print(f"{'OK  ' if ok else 'FAIL'} {name}: run {got}; docs {doc}")


def run_block(src):
    """Run a code block as written and return what it prints."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(src, {})
    return buf.getvalue()


def block_after(anchor, idx=0):
    """Return the idx-th ```python block after the first occurrence of anchor in the guide."""
    s = ug[ug.index(anchor):]
    return textwrap.dedent(re.findall(r"```python\n(.*?)[ ]*```", s, re.S)[idx])


def output_after(anchor):
    """Return the first plain ``` block after "You should see:" following anchor (printed output)."""
    s = ug[ug.index(anchor):]
    s = s[s.index("You should see:"):]
    return textwrap.dedent(re.search(r"```\n(.*?)[ ]*```", s, re.S).group(1))


# 1. Guide 2.6 step 3: map loadings onto candidates (MC2-D7).
src = block_after("3. To get the loading of each candidate")
out = run_block(src)
want = output_after("3. To get the loading of each candidate")
check("guide 2.6 step 3 output", out == want, repr(out), repr(want))
# Its claim: the same lines work on a choice, and gd_cand[pat] on a batch.
mc = ToyBWR(fresh_types=["E45G4", "A"])
fl = mc.fuel_loadings()
gd = np.array([fl[n]["gd2o3_kg_per_m"] for n in mc.types])[mc.cand_type]
pat = mc.decode(np.random.default_rng(0).random((3, mc.n_cand)))
check("guide 2.6 on a choice, batch shape", gd[pat].shape == (3, mc.n_pos) and len(gd) == mc.n_cand,
      gd[pat].shape, "(P, m.n_pos)")

# 2. Guide section 10, steps 1 and 2: the new lines (MC2-D7).
s1 = block_after("# 10. Inspect one design", 0)
s2 = block_after("Then read the cycle length, whether it was extrapolated", 0)
out = run_block(s1 + s2)
check("guide 10 step 2, step-1 loading", out == "542.951274577777 False\n0.0\n", repr(out),
      "'542.951274577777 False' and '0.0'")
s560 = ('import toybwr\nm = toybwr.ToyBWR("toybwr/data/bwr_toy_data_560.json")\n'
        'r = m.evaluate_patterns(m.reference_pattern)\n') + s2
out = run_block(s560)
check("guide 10 step 2, 560 reference", out == "1081.684187385527 True\n4.057053855564497\n", repr(out),
      "'1081.684187385527 True' and '4.057053855564497'")

# 3. Guide 2.2: the reference loadings on the 7- and 11-step windows (MC2-D4).
for n, d7, d11, steps in ((240, 717.42, 711.51, 0.33), (560, 1081.68, 839.32, 4.06), (764, 1146.28, 870.01, 4.72)):
    m0 = ToyBWR(toybwr.core_data_path(n))
    ref = m0.reference_pattern[None, :]
    r0 = m0.evaluate_patterns(ref)
    names = [m0.types[i] for i in m0.cand_type[ref][0]]
    E0 = m0.cand_E0[ref]
    vals = []
    for choice in (["E45G4"], ["E42G0", "E49G8"]):
        m1 = ToyBWR(toybwr.core_data_path(n), fresh_types=choice)
        t = np.array([[m1.types.index(x) for x in names]])
        r1 = m1.evaluate_loading(t, E0)
        vals.append((m1.n_steps, round(float(r1["L_efpd"][0]), 2)))
    st = float(r0["L_extrap_efpd"][0]) / 97.83
    ok = (round(float(r0["L_efpd"][0]), 2) == d7 and all(v == (11, d11) for v in vals) and round(st, 2) == steps)
    check(f"guide 2.2 reference {n}", ok, f"7-step {float(r0['L_efpd'][0]):.4f}, 11-step {vals}, steps past {st:.4f}",
          f"{d7} / {d11}, {steps} steps")

# 4. Guide 2.2 and 15.4: A and B only, random keys (MC2-D4; F-0845).
for n, P, fr_ab, fr_def, cnt in ((240, 300, (27, 42), (18, 28), 39), (560, 10, (76, 84), (52, 61), 10),
                                  (764, 10, (98, 109), (68, 81), 10)):
    mab = ToyBWR(toybwr.core_data_path(n), fresh_types=["A", "B"])
    pab = mab.decode(np.random.default_rng(0).random((P, mab.n_cand)))
    fab = mab.cand_fresh[pab].sum(axis=1)
    md = ToyBWR(toybwr.core_data_path(n))
    fdf = md.cand_fresh[md.decode(np.random.default_rng(0).random((P, md.n_cand)))].sum(axis=1)
    r = mab.evaluate_patterns(pab)
    far = int((r["L_efpd"] >= 880.43).sum())
    far2 = int((r["L_extrap_efpd"] >= 2 * 97.826 - 1e-9).sum())
    ok = (fab.min(), fab.max()) == fr_ab and (fdf.min(), fdf.max()) == fr_def and far == cnt
    check(f"guide 2.2 A/B keys {n}", ok,
          f"fresh A/B {fab.min()} to {fab.max()}, default {fdf.min()} to {fdf.max()}, L>=880.43 {far} of {P} "
          f"(>=2 steps past: {far2}; {100 * far / P:.1f}%)",
          f"{fr_ab[0]} to {fr_ab[1]}, {fr_def[0]} to {fr_def[1]}, {cnt} of {P}")

# 5. Guide Table 7: a never-critical loading gives a negative L_efpd (MC2-D4; F-0842).
m = ToyBWR()
t = np.full((1, m.n_pos), m.types.index("A"))
r = m.evaluate_loading(t, np.full((1, m.n_pos), 40.0))
v = float(r["L_efpd"][0])
check("guide Table 7, A at 40 GWd/t on 240", round(v, 1) == -310.6 and not bool(r["L_extrapolated"][0])
      and float(r["L_extrap_efpd"][0]) == 0.0,
      f"L_efpd {v:.4f}, L_extrapolated {bool(r['L_extrapolated'][0])}, L_extrap_efpd {float(r['L_extrap_efpd'][0])}",
      "-310.6 EFPD; L_extrapolated False")

# 6. Guide Table 7 constants from the data files (MC2-D4; F-0842).
for f in ("bwr_toy_data.json", "bwr_toy_data_560.json", "bwr_toy_data_764.json"):
    c = json.load(open(f"{code}/toybwr/data/{f}"))["cycle"]
    per = 1000 * c["assembly_mass_tHM"] / c["assembly_power_MWt"]
    step = c["dE_step_GWd_t"] * per
    ok = (round(per, 2), round(step, 2), round(7 * step, 2), round(11 * step, 2)) == (39.13, 97.83, 684.78, 1076.09) \
        and c["dE_step_GWd_t"] == 2.5 and c["assembly_mass_tHM"] == 0.18 and c["assembly_power_MWt"] == 4.6
    check(f"Table 7 constants {f}", ok, f"{per:.4f} EFPD/(GWd/t), {step:.4f}/step, {7 * step:.2f}, {11 * step:.2f}",
          "39.13, 97.83, 684.78, 1076.09")

# 7. Manual section 5 rows 10b, 14a, 14b, 14c (MC2-D4; F-0843).
lam, bs, basis, gdw = [], [], [], []
for f in ("bwr_toy_data.json", "bwr_toy_data_560.json", "bwr_toy_data_764.json"):
    d = json.load(open(f"{code}/toybwr/data/{f}"))
    ft = d["fuel_types"] if isinstance(d["fuel_types"], dict) else {x["name"]: x for x in d["fuel_types"]}
    lam.append(d["cycle"]["linear_slope_dk_per_GWd_t"])
    bs.append(sorted(x["b"] for k, x in ft.items() if k not in ("A", "B")))
    basis.append(d["loading_basis"])
    gdw.append((ft["A"]["gd2o3_wt_pct"], ft["A"]["n_gd_rods"], ft["A"]["E_bo"], ft["B"]["gd2o3_wt_pct"],
                ft["B"]["n_gd_rods"], ft["B"]["E_bo"]))
check("manual 14a lambda", lam == [0.008] * 3, lam, "0.008")
check("manual 14a library b range", all(round(b[0], 5) == 0.00853 and b[-1] == 0.009 and len(b) == 40 for b in bs),
      f"{bs[0][0]} to {bs[0][-1]} ({len(bs[0])} types)", "0.00853 to 0.009")
check("manual 14a past-window declines quote 4.7", "0.0233 and 0.0289 Δk per GWd/t, against" in man,
      "manual 4.7 text", "0.0233 and 0.0289")
check("manual 14b/14c basis", basis == [{"active_height_m": 3.81, "n_fuel_rods": 92}] * 3, basis[0], "3.81 m, 92 rods")
check("manual 10b A/B Gd2O3", gdw == [(5.0, 8, 12.0, 3.75, 5, 9.0)] * 3 and 12.0 / 2.4 == 5.0 and 9.0 / 2.4 == 3.75,
      gdw[0], "5.0 wt% in 8 rods, 3.75 in 5; 12.0 and 9.0 GWd/t at 2.4 per wt%")

# 8. New quoted messages: guide 7.4 and the release notes (MC2-D6; F-0867).
e1 = e2 = None
try:
    m.fuel_loadings("all")
except ToyBWRInputError as e:
    e1 = str(e)
try:
    m.fuel_loadings(["all"])
except ToyBWRInputError as e:
    e2 = str(e)
check("fuel_loadings('all') ends (write ['all'])", e1 is not None and e1.endswith("(write ['all'])"), repr(e1),
      "message ends `(write ['all'])`")
check("fuel_loadings(['all']) refused", e2 is not None, repr(e2), "`[\"all\"]` is refused too")
check("fuel_loadings() all 42", len(m.fuel_loadings()) == 42, len(m.fuel_loadings()), "every fuel type")
lock = open(f"{code}/toybwr/tests/test_regression.py").read()
check("lock message 'MAJOR' wording", "regenerate the baseline only with an approved MAJOR version change" in lock,
      "test_regression.py line 267", "\"only with an approved MAJOR version change\"")

# 9. Glossary: the new pointer, identical in the three copies (MC2-D9; F-0869).
row = [l for l in glo.splitlines() if l.startswith("| Loading (loading pattern) |")][0]
check("glossary 'Loading' row in guide App. G and manual App. I", row in ug and row in man and "Assembly loading" in row,
      "same row in all three", "pointer to 'Assembly loading'")
check("glossary has 'Assembly loading'", any(l.startswith("| Assembly loading |") for l in glo.splitlines()),
      "row present", "target of the pointer")

print("ALL OK" if not bad else f"{bad} CHECK(S) FAILED")
sys.exit(1 if bad else 0)
