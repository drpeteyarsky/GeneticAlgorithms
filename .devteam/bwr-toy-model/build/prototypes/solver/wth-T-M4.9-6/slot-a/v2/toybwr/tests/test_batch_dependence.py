"""Batch dependence, fast subset (SPEC-TECH-001 6.9 item 6, V-14 (b); B-1.9, B-10.7; TP-13).

What it checks
    On the 240 core, the stored seed loadings and the first stored batch of
    ``toybwr/tests/data/bwr_toy_batch_set.json`` (CALC-012), evaluated as built and reversed, against
    each seed evaluated alone (P = 1). For every result key, |in-batch - alone| must stay within the
    B-8.2 ceiling (SPEC-TECH-001 7.4). Per-loading convergence is not adopted (decision #16), so the
    B-8.2 ceiling is the bound in every model version. This is the permanent form of the check.

Runtime
    Under one second on one core (two P = 75 calls and eight P = 1 calls; 6.9 item 6).

Assumptions
    The batch set's ``seed_of_row`` gives, per row of a batch, the seed number or -1 for a filler.
"""
import json
import os

import numpy as np
import pytest

import toybwr

HERE = os.path.dirname(os.path.abspath(__file__))
BATCH_SET = os.path.join(HERE, "data", "bwr_toy_batch_set.json")

#: B-8.2 ceiling per result key (SPEC-TECH-001 7.4): k-type 1e-5; powers 1e-4; exposures and rod_x
#: 1e-3 (GWd/t); cycle length 0.1 EFPD; violations 1e-4; counts and costs identical (0).
CEILING = {
    "keff": 1e-5, "keff_rod": 1e-5, "k_stuck": 1e-5, "R": 1e-5, "sdm": 1e-5,
    "pbpr": 1e-4, "rpf_max": 1e-4, "rpf_boc": 1e-4, "rpf_states": 1e-4, "p_haling": 1e-4,
    "E_states": 1e-3, "E_target": 1e-3, "rod_x": 1e-3,
    "L_efpd": 0.1, "shortfall": 0.1,
    "violations": 1e-4, "cv": 1e-4,
    "cost": 0.0, "n_fresh": 0.0, "n_lim": 0.0,
}


@pytest.fixture(scope="module")
def batch_case():
    """Model, first stored 240-core batch, seed rows and the three evaluations (built, reversed, alone).

    Returns:
        dict with ``pat`` (75, n_pos), ``seed_rows`` {row: seed number}, ``built``, ``reversed``
        (result dicts of the batch) and ``alone`` {row: result dict of that loading alone}.
    """
    with open(BATCH_SET, encoding="utf-8") as f:
        core = json.load(f)["cores"]["c240"]
    first = core["batches"][0]
    m = toybwr.ToyBWR(toybwr.DATA_PATH)
    pat = np.asarray(first["patterns"], int)
    seed_rows = {i: s for i, s in enumerate(first["seed_of_row"]) if s != -1}
    seeds = {s["number"]: np.asarray(s["pattern"], int) for s in core["seeds"]}
    return dict(m=m, pat=pat, seed_rows=seed_rows, seeds=seeds,
                built=m.evaluate_patterns(pat), reversed=m.evaluate_patterns(pat[::-1]),
                alone={i: m.evaluate_patterns(pat[i:i + 1]) for i in seed_rows})


def test_batch_set_is_consistent(batch_case):
    """6.9 item 2: the first batch holds 75 loadings of the 240 core, and every stored seed appears
    in it exactly once, at the row ``seed_of_row`` names."""
    pat, rows, seeds = batch_case["pat"], batch_case["seed_rows"], batch_case["seeds"]
    assert pat.shape == (75, batch_case["m"].n_pos)
    assert sorted(rows.values()) == sorted(seeds)
    for i, s in rows.items():
        assert np.array_equal(pat[i], seeds[s]), f"row {i} is not seed {s}"


#: Result keys that are not physics outputs and have no B-8.2 ceiling: the version stamp and the two
#: diagnostic keys of 1.0.0 (SPEC-TECH-001 3.4). The diagnostic keys are checked separately below.
DIAGNOSTIC = ("model_version", "n_solve_unconverged", "search_converged")


@pytest.mark.parametrize("order", ["built", "reversed"])
def test_in_batch_within_b82_ceiling(batch_case, order):
    """6.9 item 6, B-1.9, decision #16: for each seed and each result key, |in-batch - alone| is
    within the B-8.2 ceiling, with the batch as built and reversed."""
    res, n = batch_case[order], len(batch_case["pat"])
    assert set(CEILING) >= {k for k, v in res.items() if v is not None and k not in DIAGNOSTIC}, \
        "a result key has no B-8.2 ceiling in this test"
    msgs = []
    for i in batch_case["seed_rows"]:
        row = i if order == "built" else n - 1 - i
        alone = batch_case["alone"][i]
        if "n_solve_unconverged" in res:
            # The 1.0.0 diagnostic keys have no B-8.2 ceiling: no solve at its cap and no unconverged
            # search, in the batch and alone (SPEC-COMP-M4.4-STAMP 5, 9 item 4).
            assert res["n_solve_unconverged"][row] == 0 and alone["n_solve_unconverged"][0] == 0, i
            assert res["search_converged"][row].all() and alone["search_converged"][0].all(), i
    for i, s in sorted(batch_case["seed_rows"].items()):
        row = i if order == "built" else n - 1 - i
        alone = batch_case["alone"][i]
        for k, bound in CEILING.items():
            a, b = alone.get(k), res.get(k)
            if a is None or b is None:
                assert a is None and b is None, k
                continue
            a, b = np.asarray(a, float), np.asarray(b, float)
            got = b if b.ndim == 0 else b[row]
            want = a if a.ndim == 0 else a[0]
            d = float(np.max(np.abs(got - want)))
            if not d <= bound:
                msgs.append(f"seed {s} (row {i}), {order}, {k}: |in-batch - alone| = {d:.3e} > {bound:g}")
    assert not msgs, "\n".join(msgs)
