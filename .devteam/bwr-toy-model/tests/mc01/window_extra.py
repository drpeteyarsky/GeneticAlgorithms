"""MC-7a, MC-7e, MC-7g clauses that ``window_rule.py rule`` does not cover (TEST-PLAN-MC01 v1.3, D-0046 4f).

Usage: ``python -I window_extra.py <tree>`` (one BLAS thread, no ``BWR_*`` variable).

Checks, against SPEC-COMP-MC01-FUELLIB v1.4 3.3 (v1.4 rows), 3.4.1 and section 7 (T-19, T-25, T-26):

- MC-7a: ``toybwr.model.LIBRARY_N_STEPS == 11``; ``m.data["cycle"]["n_steps"] == 7`` for every row of the
  rule table on every core; a copied 240 file with ``"library": false`` on E45G4 and ``["E45G4"]`` gives 7.
- MC-7e: ``"all"`` builds on every core; the lowest ``kinf_hot(cand_type, cand_E0 + 3 * n_steps * dE)`` is
  > 0.1 (printed); with ``LIBRARY_N_STEPS`` set to 13, ``"all"`` on 240 raises ``ToyBWRInputError`` with the
  E-L15 message (``k-inf curves go non-positive within the exposure range of a cycle``).
- MC-7g: the F-0564 messages, exact text: ``"ALL"``, ``"All"`` (str); ``["ALL"]``; ``["all"]``;
  ``["E45G4", "ALL"]`` keeps the unknown-name message with the full sorted list; a copied 240 file
  defining a type ``All`` accepts ``["All"]``.

Assumptions: ``toybwr`` exports ``ToyBWR``, ``ToyBWRInputError`` and ``core_data_path``; the message
prefix is ``ToyBWR(fresh_types) [<file name>]: `` (3.3). Prints one line per check; exits 0 when all pass.

Raises:
    SystemExit: exit 1 when any check fails.
"""
import copy
import json
import os
import sys
import tempfile

import numpy as np

FAILS = []


def check(name, ok, detail=""):
    """Record and print one check.

    Args:
        name: the check's label.
        ok: whether it passed.
        detail: text printed after the verdict.
    """
    print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")
    if not ok:
        FAILS.append(name)


def message(tb, path, fresh_types):
    """Return the ``ToyBWRInputError`` text of building ``path`` with ``fresh_types``, or None if it builds.

    Args:
        tb: the imported ``toybwr`` package.
        path: data file path.
        fresh_types: the selection.
    """
    try:
        tb.ToyBWR(path, fresh_types=fresh_types)
    except tb.ToyBWRInputError as exc:
        return str(exc)
    return None


def main(tree):
    """Run every check on the build at ``tree``; return the process exit code."""
    sys.path.insert(0, tree)
    import toybwr as tb
    import toybwr.model as tm

    check("MC-7a LIBRARY_N_STEPS", tm.LIBRARY_N_STEPS == 11, repr(tm.LIBRARY_N_STEPS))
    rows = [None, ["A", "B"], ["A"], ["B"], ["E45G4"], ["A", "E45G4"], ["B", "E42G0"], ["E45G4", "E46G4"], "all"]
    for core in (240, 560, 764):
        p = tb.core_data_path(core)
        vals = {str(r): tb.ToyBWR(p, fresh_types=r).data["cycle"]["n_steps"] for r in rows}
        check(f"MC-7a {core} data cycle.n_steps == 7 in every row", set(vals.values()) == {7}, str(set(vals.values())))

    p240 = tb.core_data_path(240)
    d = json.load(open(p240))
    tmp = tempfile.mkdtemp(prefix="mc01-4f-extra-")
    d1 = copy.deepcopy(d)
    d1["fuel_types"]["E45G4"]["library"] = False
    f1 = os.path.join(tmp, "bwr_toy_data.json")
    json.dump(d1, open(f1, "w"), indent=1)
    m1 = tb.ToyBWR(f1, fresh_types=["E45G4"])
    check("MC-7a copied 240, E45G4 library false, ['E45G4']", m1.n_steps == 7, f"n_steps {m1.n_steps}")

    for core in (240, 560, 764):
        m = tb.ToyBWR(tb.core_data_path(core), fresh_types="all")
        E = m.cand_E0 + 3 * m.n_steps * m.dE
        low = min(float(np.min(m.kinf_hot(t, E[m.cand_type == t]))) for t in np.unique(m.cand_type))
        check(f"MC-7e {core} 'all' builds; lowest hot k-inf at cand_E0 + 3 N dE > 0.1", low > 0.1, f"N {m.n_steps}, lowest {low:.4f}")
    saved = tm.LIBRARY_N_STEPS
    tm.LIBRARY_N_STEPS = 13
    try:
        msg = message(tb, p240, "all")
    finally:
        tm.LIBRARY_N_STEPS = saved
    check("MC-7e LIBRARY_N_STEPS = 13, 'all' on 240 raises E-L15",
          msg is not None and "k-inf curves go non-positive within the exposure range of a cycle" in msg, repr(msg))

    pre = "ToyBWR(fresh_types) [bwr_toy_data.json]: "
    names = ", ".join(sorted(d["fuel_types"]))
    cases = [
        ("'ALL' str", "ALL", pre + "fresh_types must be None, 'all' or a list of fuel-type names; got 'ALL' (did you mean 'all'?)"),
        ("'All' str", "All", pre + "fresh_types must be None, 'all' or a list of fuel-type names; got 'All' (did you mean 'all'?)"),
        ("['ALL']", ["ALL"], pre + "fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?"),
        ("['all']", ["all"], pre + "fresh_types[0] 'all' is not a fuel type of this data file; give 'all' on its own, not in a list"),
        ("['E45G4', 'ALL']", ["E45G4", "ALL"], pre + f"fresh_types[1] 'ALL' is not a fuel type of this data file (defined: {names})"),
    ]
    for label, ft, want in cases:
        got = message(tb, p240, ft)
        check(f"MC-7g {label}", got == want, repr(got))

    d2 = copy.deepcopy(d)
    d2["fuel_types"]["All"] = copy.deepcopy(d["fuel_types"]["E45G4"])
    tmp2 = tempfile.mkdtemp(prefix="mc01-4f-extra-")
    f2 = os.path.join(tmp2, "bwr_toy_data.json")
    json.dump(d2, open(f2, "w"), indent=1)
    try:
        m2 = tb.ToyBWR(f2, fresh_types=["All"])
        check("MC-7g file with a type 'All' accepts ['All']", True, f"fresh_types {m2.fresh_types}")
    except tb.ToyBWRInputError as exc:
        check("MC-7g file with a type 'All' accepts ['All']", False, str(exc))

    print("RESULT", "PASS" if not FAILS else f"FAIL {FAILS}")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
