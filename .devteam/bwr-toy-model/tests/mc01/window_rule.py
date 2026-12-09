"""MC-7 rows (TEST-PLAN-MC01 v1.3): the depletion window of rule (a), decision #26.

Written before the build (D-0046); run on the build of T-MC01-3i (commit G or later).

Subcommands (run each tree in its own process, one BLAS thread, no ``BWR_*`` variable):

``python -I window_rule.py dump <tree> <out.npz>``
    MC-7b. On each core and for each choice in ``IDENTITY_CHOICES`` (default problem, ``["A", "B"]``,
    ``["A"]``, ``["B"]``): evaluate 300 random loadings (``default_rng(20261208).random((300, n_cand))``,
    decoded with ``m.decode``) and, on the default problem, the reference loading. Saves every result
    key as ``<core>/<choice>/<what>/<key>``, plus ``n_steps`` and the identifier.

``python -I window_rule.py compare <a.npz> <b.npz>``
    MC-7b. Bit-identical (dtype, shape, ``tobytes()``) for every key of both dumps; same key set.
    Exit 0 when all equal.

``python -I window_rule.py rule <tree>``
    MC-7a, MC-7c, MC-7d, MC-7e. For each core and each row of ``RULE_TABLE``: ``m.n_steps`` equals the
    expected N; on 5 random loadings (seed 0) ``keff``, ``keff_rod``, ``rod_x`` have N + 1 columns and
    ``rpf_states``, ``E_states`` have N + 1 states; every ``L_efpd`` is at most the cap for N (880.43 EFPD
    at N = 7, 1271.74 at N = 11, to 0.01 EFPD); building with ``"all"`` raises no E-L15 error (MC-7e);
    under ``"all"`` every ``L_efpd`` of 50 random loadings equals 1271.74 to 0.01 EFPD (MC-7d).
    Exit 0 when every check passes.

``python -I window_rule.py share <tree>``
    MC-7f (slow, not in the suites; v1.4 T-24). For each case (N = 11 on a choice, N = 7 on a default
    problem) of ``SHARE_CASES``: 300 random loadings, seed
    20261208, decoded with ``m.decode``; prints the share at the cap, the share extrapolated
    (k-eff at the last state at or above the data key ``cycle.k_target``), and the
    median and IQR of ``L_efpd``. The expected values are CALC-019's N = 11 column; the comparison is
    made against that notebook (values to the printed digits).

Assumptions (checked against SPEC-COMP-MC01-FUELLIB v1.4 3.4.1 and section 7, D-0046; recheck at the run): the effective window is
``m.n_steps``; the result keys are named as in 2.1.0; ``A`` and ``B`` are the only non-library types;
the seed and key generation of CALC-019 are ``default_rng(20261208).random((300, n_cand))``.
"""
import sys

import numpy as np

CORES = (240, 560, 764)
IDENTITY_CHOICES = {"default": None, "AB": ["A", "B"], "A": ["A"], "B": ["B"]}
#: (label, fresh_types, expected N) -- the "who gets which N" table of the dispatch rule (v1.4 item 2).
RULE_TABLE = [
    ("default", None, 7),
    ("AB", ["A", "B"], 7),
    ("A", ["A"], 7),
    ("B", ["B"], 7),
    ("E45G4", ["E45G4"], 11),
    ("A+E45G4", ["A", "E45G4"], 11),
    ("B+E42G0", ["B", "E42G0"], 11),
    ("E45G4+E46G4", ["E45G4", "E46G4"], 11),
    ("all", "all", 11),
]
CAP = {7: 880.43, 11: 1271.74}  # EFPD, (N + 2) * dE * EFPD per GWd/t, as the docs print them
SHARE_CASES = [
    (240, None), (240, ["E45G4", "E46G4"]), (240, "all"),
    (560, None), (560, ["E45G4"]), (560, "all"),
    (764, None), (764, ["E45G4", "E46G4"]), (764, "all"),
]  # the cases of the T-MC01-3g table; v1.4 T-24 names "seven": the run takes CALC-019's own list


def _load(tree):
    """Put ``tree`` first on ``sys.path`` and return the imported ``toybwr`` package."""
    sys.path.insert(0, tree)
    import toybwr
    return toybwr


def _eval(m, keys):
    """Decode ``keys`` and return ``evaluate_patterns``'s result as a dict of numpy arrays."""
    r = m.evaluate_patterns(m.decode(keys))
    return {k: np.asarray(v) for k, v in r.items()}


def dump(tree, out):
    """Save the MC-7b results of one tree (see module docstring)."""
    toybwr = _load(tree)
    arrs = {}
    for n in CORES:
        for lab, ft in IDENTITY_CHOICES.items():
            m = toybwr.ToyBWR(toybwr.core_data_path(n), fresh_types=ft) if ft else toybwr.ToyBWR(toybwr.core_data_path(n))
            arrs[f"{n}/{lab}/n_steps"] = np.asarray(m.n_steps)
            arrs[f"{n}/{lab}/version"] = np.asarray(m.version)
            keys = np.random.default_rng(20261208).random((300, m.n_cand))
            for k, v in _eval(m, keys).items():
                arrs[f"{n}/{lab}/random/{k}"] = v
            if ft is None:
                for k, v in _eval(m, m.reference_keys()[None, :]).items():
                    arrs[f"{n}/{lab}/reference/{k}"] = v
    np.savez(out, **arrs)
    print(f"wrote {len(arrs)} arrays to {out}")


def compare(a_path, b_path):
    """Compare two dumps bit for bit; return 0 when equal."""
    a, b = np.load(a_path), np.load(b_path)
    bad = sorted(set(a.files) ^ set(b.files))
    for k in sorted(set(a.files) & set(b.files)):
        x, y = a[k], b[k]
        if not (x.dtype == y.dtype and x.shape == y.shape and x.tobytes() == y.tobytes()):
            bad.append(k)
    print(f"{len(a.files)} / {len(b.files)} arrays; differing or missing: {len(bad)}")
    for k in bad[:50]:
        print("  DIFF", k)
    print("RESULT", "PASS" if not bad else "FAIL")
    return 0 if not bad else 1


def rule(tree):
    """Run MC-7a, 7c, 7d, 7e; return 0 when every check passes."""
    toybwr = _load(tree)
    fails = []
    for n in CORES:
        for lab, ft, want in RULE_TABLE:
            p = toybwr.core_data_path(n)
            try:
                m = toybwr.ToyBWR(p, fresh_types=ft) if ft else toybwr.ToyBWR(p)
            except Exception as e:  # MC-7e: "all" must build (E-L15 passes at N = 11)
                fails.append(f"{n} {lab}: build raised {type(e).__name__}: {e}")
                continue
            got = int(m.n_steps)
            r = _eval(m, np.random.default_rng(0).random((5, m.n_cand)))
            shapes = {k: r[k].shape for k in ("keff", "keff_rod", "rod_x", "rpf_states", "E_states")}
            ok_len = all(s[1] == want + 1 for s in shapes.values())
            ok_cap = bool(np.all(r["L_efpd"] <= CAP[want] + 0.01))
            line = f"{n} {lab}: n_steps {got} (want {want}); shapes {shapes}; L_efpd max {r['L_efpd'].max():.2f} cap {CAP[want]}"
            print(line)
            if got != want or not ok_len or not ok_cap:
                fails.append(line)
            if ft == "all":  # MC-7d (v1.4 T-23): every "all" loading sits at the cap
                L = _eval(m, np.random.default_rng(1).random((50, m.n_cand)))["L_efpd"]
                print(f"{n} all: L_efpd of 50 min {L.min():.2f} max {L.max():.2f} (want all 1271.74)")
                if np.any(np.abs(L - CAP[11]) > 0.01):
                    fails.append(f"{n} all: cap min {L.min():.4f} max {L.max():.4f}")
    for f in fails:
        print("FAIL", f)
    print("RESULT", "PASS" if not fails else "FAIL")
    return 0 if not fails else 1


def share(tree):
    """Print the MC-7f measures for each case (compare with CALC-019's N = 11 column)."""
    toybwr = _load(tree)
    for n, ft in SHARE_CASES:
        p = toybwr.core_data_path(n)
        m = toybwr.ToyBWR(p, fresh_types=ft) if ft else toybwr.ToyBWR(p)
        r = _eval(m, np.random.default_rng(20261208).random((300, m.n_cand)))
        L = r["L_efpd"]
        cap = CAP.get(int(m.n_steps))
        at_cap = 100 * np.mean(L >= cap - 0.01) if cap else float("nan")
        # k_target is a data key (cycle.k_target); D-0046 (4f) fix: the model has no lim["k_target"]
        kt = m.data["cycle"].get("k_target")
        ext = 100 * np.mean(r["keff"][:, -1] >= kt) if kt is not None else float("nan")
        q1, med, q3 = np.percentile(L, [25, 50, 75])
        print(f"{n} {ft}: N {m.n_steps}; at cap {at_cap:.1f} %; extrapolated {ext:.1f} %; "
              f"L_efpd min / median / max {L.min():.0f} / {med:.0f} / {L.max():.0f} (IQR {q3 - q1:.0f})")
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "dump":
        dump(sys.argv[2], sys.argv[3])
    elif cmd == "compare":
        sys.exit(compare(sys.argv[2], sys.argv[3]))
    elif cmd == "rule":
        sys.exit(rule(sys.argv[2]))
    elif cmd == "share":
        sys.exit(share(sys.argv[2]))
    else:
        sys.exit(f"unknown subcommand {cmd}")
