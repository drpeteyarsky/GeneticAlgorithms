#!/usr/bin/env python3
"""Generate the adversarial loading set of the toy BWR model (SPEC-TECH-001 v3 section 6.6, step 2).

What it does
    For each of the three cores (240, 560 and 764 assemblies) it builds a fixed set of deliberately
    difficult loadings, stored as candidate-id patterns (one candidate id per core position):

    * 300 seeded random-key loadings;
    * the data file's reference loading;
    * decoupled designs: fresh fuel in two clusters far apart, with twice-burned fuel between;
    * strong checkerboards: the most reactive candidates on one parity of positions, the least
      reactive on the other;
    * all-fresh-periphery designs: fresh fuel on the outermost positions;
    * three dominance-ratio (DR) searches, one per solve type (F-0112 item 3):
        - ``hot_aro``: hot all-rods-out at state 0 (BOC exposures, unrodded hot k-inf);
        - ``hot_rod``: hot rodded at state 0 (the k-inf map after the state-0 critical search);
        - ``cold``: cold stuck-rod (the larger DR of the two stuck-cell maps of the SDM evaluation).
      Each search ranks a seeded sample of random-key loadings (5,000 by default) by its own DR,
      keeps the top 20, and then takes 200 single-swap uphill steps from each of them. A loading
      found by more than one search, or already in the set, is kept once.

    For every loading it then reports, each computed with the loading alone (a batch of one, so the
    numbers do not depend on the rest of the set): the DR of all three solve types, and the number of
    Chebyshev iterations of the public ``power_iteration`` (GA settings: tol 1e-6, the model's beta,
    flat start) for the hot all-rods-out, hot rodded and cold stuck-rod solves.

    The DR of a solve is lambda_2 / lambda_1 of the symmetric matrix K^1/2 A^-1 K^1/2, with
    K = diag(k-inf of the solved map) and A^-1 the model's hot or cold inverse loss matrix
    (SPEC-TECH-001 6.6 step 1).

Output
    ``<out>/bwr_toy_adversarial_set.npz`` with, per core label ``c240``, ``c560``, ``c764``:

    * ``<core>/patterns`` (N, n_pos) int: the loadings (candidate ids in the model's ``nodes`` order);
    * ``<core>/label`` (N,) str: what each loading is (``random[17]``, ``search:hot_aro+cold`` ...);
    * ``<core>/kind`` (N,) str: random, reference, decoupled, checkerboard, fresh_periphery, search;
    * ``<core>/found_by`` (N, 3) bool: found by the hot_aro, hot_rod, cold search;
    * ``<core>/random_keys`` (300, n_cand): the keys of the 300 random loadings;
    * ``<core>/search_<type>_keys`` (<=20, n_cand): the final keys of each search;
    * ``<core>/v0_dr`` (N, 3) and ``<core>/v0_dr_cold_maps`` (N, 2): DRs (hot_aro, hot_rod, cold);
    * ``<core>/v0_iters`` (N, 3) int: Chebyshev iteration counts (hot_aro, hot_rod, cold, the larger
      of the two cold maps);
    * ``<core>/v0_beta`` (2,): beta_hot, beta_cold of the model;
    * ``<core>/search_<type>_sample_dr`` (n_random,): the DR of every sampled loading, for the record;
    * ``meta/json``: a JSON string with the seeds, the search size, the commit, versions, the data
      hashes, the script hash and the timings.

    The ``v0_`` arrays are diagnostics of the code that generated the set. The set itself is the
    patterns; later model versions recompute their own DRs and iteration counts.

    The committed ``toybwr/tests/data/bwr_toy_adversarial_set.npz`` is the record made at commit
    ``2de313f`` under the v0 model. It is not regenerated, because the fast-set records
    (``V13_FAST_SET``, ``V13_MAP_RECORD``, CALC-006) index it by position; a run under a later model
    gives other search loadings. Run the script into a scratch folder with ``--out``.

Usage
    python make_bwr_adversarial_set.py [--repo DIR] [--out DIR] [--n-random N] [--n-steps N]
                                       [--top N] [--cores c240 c560 c764] [--commit HASH]

    ``--repo`` is the checkout or ``git archive`` export whose ``ssga`` package is used; the default is
    the parent of this script's folder (the repository root once the script is at
    ``tests/make_bwr_adversarial_set.py``). ``--out`` defaults to ``<repo>/toybwr/tests/data``.

Budget guard (SPEC-TECH-001 6.6)
    If the three searches of all cores take more than 30 minutes in all with ``--n-random 5000``, the
    sample may drop to 2,000 per type. The script measures the time of each search and prints and
    records it. It does not change the sample size by itself, because the set must be regenerable
    from its arguments; a rerun with ``--n-random 2000`` is the documented fallback, and the metadata
    records the size used.

Assumptions
    * BLAS threads are pinned to 1 before numpy is imported (unless the caller set them), as for the
      regression baseline. The hot rodded maps of the search come from batched critical searches,
      whose stopping test is batch-wide (F-0021), so the batch size (``CHUNK``) is fixed here. The
      reported ``v0_`` numbers are always computed one loading at a time.
    * Only public names of ``ssga.bwr_toy`` on main are used: ``ToyBWR`` (its constructor, ``decode``,
      ``kinf_hot``, ``kinf_cold``, ``haling_shape``, ``critical_search``, the attributes ``Ainv_hot``,
      ``Ainv_cold``, ``beta_hot``, ``beta_cold``, ``nodes``, ``mask``, ``cand_*``, ``importance``,
      ``cell``, ``cell_onehot``, ``cell_bladed`` (if present), ``n_cells``, ``lim``, ``ctl``,
      ``reference_pattern``), ``DATA_PATH`` and ``power_iteration``. The state-0 rodded map and the
      cold stuck-cell maps are rebuilt exactly as ``evaluate_loading`` builds them; ``check_maps``
      confirms bit-for-bit that the rebuilt maps give the k-eff values the model reports.

Errors
    Exits with status 2 and a message on standard error if the repository has no ``ssga`` package,
    a k-inf map is not positive, or a rebuilt map does not reproduce the model's own k-eff.
"""
import os

_THREAD_VARS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")
for _v in _THREAD_VARS:
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import datetime  # noqa: E402
import hashlib  # noqa: E402
import importlib  # noqa: E402
import json  # noqa: E402
import platform  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402

#: Core label, data file name, numeric code used in the seeds.
CORES = (("c240", "bwr_toy_data.json", 240), ("c560", "bwr_toy_data_560.json", 560),
         ("c764", "bwr_toy_data_764.json", 764))
#: The three solve types, in the column order of every (N, 3) array.
SOLVE_TYPES = ("hot_aro", "hot_rod", "cold")
#: Seed bases; the seed of a draw is base + the core code (for example 61240 for the 240 core).
SEED_BASES = dict(random300=61000, search_hot_aro=62000, search_hot_rod=63000, search_cold=64000,
                  climb_hot_aro=65000, climb_hot_rod=66000, climb_cold=67000, fresh_periphery_fill=68000)
N_RANDOM_SET = 300
CHUNK = 250          # batch size for the batched DR evaluations of the search (fixed: F-0021)
GA_TOL = 1e-6        # GA-path tolerance of every Chebyshev solve (SPEC-TECH-001 8.8)
BUDGET_S = 30 * 60   # budget guard of SPEC-TECH-001 6.6


class GeneratorError(RuntimeError):
    """Raised when the set cannot be produced as SPEC-TECH-001 6.6 requires."""


class CountingArray(np.ndarray):
    """A view of a matrix that counts how often it is the right operand of ``@``.

    ``power_iteration`` applies its operator as ``(v * kinf) @ Ainv``. Passing ``Ainv`` as this view
    makes Python call ``__rmatmul__`` first (a subclass's reflected method wins), which counts the call
    and returns exactly ``np.matmul(v, Ainv)``, so the arithmetic is unchanged. One call of
    ``power_iteration`` makes one product per iteration plus one final product for k-eff.
    """

    count = 0

    def __rmatmul__(self, other):
        """Count one product and return ``other @ self`` as a plain ndarray."""
        CountingArray.count += 1
        return np.matmul(other, self.view(np.ndarray))


def import_model(repo):
    """Import ``ssga.bwr_toy`` from the checkout at ``repo``.

    Args:
        repo: path of a repository checkout or export that holds the ``ssga`` package.

    Returns:
        The imported module ``ssga.bwr_toy``.

    Raises:
        GeneratorError: if ``repo`` has no ``ssga`` package, or ``ssga`` was imported from elsewhere.
    """
    repo = os.path.abspath(repo)
    if not os.path.isfile(os.path.join(repo, "ssga", "bwr_toy.py")):
        raise GeneratorError(f"{repo} has no ssga/bwr_toy.py")
    if repo not in sys.path:
        sys.path.insert(0, repo)
    bt = importlib.import_module("ssga.bwr_toy")
    where = os.path.dirname(os.path.dirname(os.path.abspath(bt.__file__)))
    if os.path.realpath(where) != os.path.realpath(repo):
        raise GeneratorError(f"ssga was imported from {where}, not from {repo}")
    return bt


def canonical_data_sha256(path):
    """Return the canonical data hash of SPEC-TECH-001 5.3 (JSON without ``about``, sorted, compact)."""
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    d.pop("about", None)
    text = json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def file_sha256(path):
    """Return the SHA-256 of a file's bytes."""
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


# ----------------------------------------------------------------------------
# Maps and dominance ratios
# ----------------------------------------------------------------------------

def dominance_ratios(Ainv, K, chunk=500):
    """Return lambda_2 / lambda_1 of K^1/2 A^-1 K^1/2 for each row of K.

    Args:
        Ainv: (n, n) symmetric inverse loss matrix.
        K: (P, n) positive nodal k-inf maps.
        chunk: rows per stacked eigenvalue call (memory only; the result does not depend on it).

    Returns:
        (P,) float array of dominance ratios.

    Raises:
        GeneratorError: if any k-inf value is not positive (the matrix would not be the iteration's).
    """
    K = np.atleast_2d(K)
    if not np.all(K > 0):
        raise GeneratorError("a k-inf map has a value <= 0; its DR is not defined")
    out = np.empty(len(K))
    for a in range(0, len(K), chunk):
        s = np.sqrt(K[a:a + chunk])
        w = np.linalg.eigvalsh(s[:, :, None] * Ainv[None] * s[:, None, :])
        out[a:a + chunk] = w[:, -2] / w[:, -1]
    return out


def boc_maps(m, pat):
    """Return (t, E0, hot unrodded k-inf) at state 0 for patterns ``pat`` (P, n_pos)."""
    t, E0 = m.cand_type[pat], m.cand_E0[pat]
    return t, E0, m.kinf_hot(t, E0)


def hot_rodded_maps(m, pat):
    """Rebuild the state-0 hot rodded k-inf maps exactly as ``evaluate_loading`` makes them.

    ``evaluate_loading`` calls ``haling_shape`` (when ``rank_by`` is "haling"), then ``state_solve``
    at state 0 with no warm start and ``x0 = x_guess``; ``state_solve`` makes the all-rods-out solve and
    calls ``critical_search``. The rodded map is kin - W_hot * f.

    Args:
        m: a ``ToyBWR``.
        pat: (P, n_pos) patterns; the rows are solved as one batch.

    Returns:
        tuple (rodded k-inf (P, n_pos), k-eff rodded (P,)).
    """
    t, E0, kin = boc_maps(m, pat)
    p_hal = m.haling_shape(t, E0) if m.ctl.get("rank_by", "haling") == "haling" else None
    bt = sys.modules[type(m).__module__]
    k_aro, phi = bt.power_iteration(m.Ainv_hot, kin, phi0=None, tol=GA_TOL, beta=m.beta_hot)
    if not m.ctl["enabled"]:
        return kin, k_aro
    x0 = np.full(len(kin), m.ctl["x_guess"])
    _, k_rod, _, f = m.critical_search(kin, phi, k_aro, x0, None, p_hal)
    return kin - m.ctl["rod_worth_hot_dk_inf"] * f, k_rod


def cold_stuck_maps(m, pat):
    """Rebuild the two cold stuck-cell k-inf maps exactly as ``evaluate_loading`` makes them.

    Args:
        m: a ``ToyBWR``.
        pat: (P, n_pos) patterns.

    Returns:
        (P, 2, n_pos) cold k-inf maps: all rods in except the cell with the highest, then the second
        highest, first-order worth score.
    """
    t, E0 = m.cand_type[pat], m.cand_E0[pat]
    kc = m.kinf_cold(t, E0)
    # Only bladed nodes are rodded cold and only a bladed cell can be stuck, as in the model since
    # 2.0.0-dev.2 (F-0550); a model without ``cell_bladed`` (v0) blades every cell.
    bladed = getattr(m, "cell_bladed", np.ones(m.n_cells, bool))
    rodded = kc - m.lim["rod_worth_dk_inf"] * bladed[m.cell]
    score = (kc * m.importance) @ m.cell_onehot
    score[:, ~bladed] = -np.inf
    top = np.argsort(-score, axis=1)[:, :2]
    maps = np.empty((len(pat), 2, m.n_pos))
    for j in range(2):
        stuck = m.cell[None, :] == top[:, j:j + 1]
        maps[:, j] = np.where(stuck, kc, rodded)
    return maps


def dr_of_type(m, pat, solve_type):
    """Return the DR (P,) of one solve type for patterns ``pat`` evaluated as one batch."""
    if solve_type == "hot_aro":
        return dominance_ratios(m.Ainv_hot, boc_maps(m, pat)[2])
    if solve_type == "hot_rod":
        return dominance_ratios(m.Ainv_hot, hot_rodded_maps(m, pat)[0])
    maps = cold_stuck_maps(m, pat)
    return np.maximum(dominance_ratios(m.Ainv_cold, maps[:, 0]), dominance_ratios(m.Ainv_cold, maps[:, 1]))


def chebyshev_iterations(bt, Ainv, beta, kin):
    """Return (iterations, k-eff) of one GA-setting Chebyshev solve of one map, alone and flat-started."""
    CountingArray.count = 0
    k, _ = bt.power_iteration(Ainv.view(CountingArray), kin[None], tol=GA_TOL, beta=beta)
    return CountingArray.count - 1, float(k[0])


def diagnostics_alone(bt, m, pat):
    """DRs and iteration counts of every loading, each loading evaluated alone (P = 1).

    Returns:
        dict with ``dr`` (N, 3), ``dr_cold_maps`` (N, 2) and ``iters`` (N, 3) int.
    """
    N = len(pat)
    dr = np.empty((N, 3))
    drc = np.empty((N, 2))
    it = np.empty((N, 3), int)
    for i in range(N):
        p = pat[i:i + 1]
        kin = boc_maps(m, p)[2][0]
        krod = hot_rodded_maps(m, p)[0][0]
        cm = cold_stuck_maps(m, p)[0]
        dr[i, 0] = dominance_ratios(m.Ainv_hot, kin)[0]
        dr[i, 1] = dominance_ratios(m.Ainv_hot, krod)[0]
        drc[i] = dominance_ratios(m.Ainv_cold, cm)
        dr[i, 2] = drc[i].max()
        it[i, 0] = chebyshev_iterations(bt, m.Ainv_hot, m.beta_hot, kin)[0]
        it[i, 1] = chebyshev_iterations(bt, m.Ainv_hot, m.beta_hot, krod)[0]
        it[i, 2] = max(chebyshev_iterations(bt, m.Ainv_cold, m.beta_cold, cm[j])[0] for j in range(2))
    return dict(dr=dr, dr_cold_maps=drc, iters=it)


def check_maps(bt, m, pat):
    """Confirm that the rebuilt maps reproduce the model's own k-eff bit for bit (P = 1 each).

    Raises:
        GeneratorError: if the state-0 rodded k-eff or the stuck-rod k-eff differs from
            ``evaluate_patterns`` for any of the given patterns.
    """
    for i in range(len(pat)):
        p = pat[i:i + 1]
        r = m.evaluate_patterns(p)
        k_rod = hot_rodded_maps(m, p)[1]
        cm = cold_stuck_maps(m, p)[0]
        ks = max(float(bt.power_iteration(m.Ainv_cold, cm[j][None], tol=GA_TOL, beta=m.beta_cold)[0][0])
                 for j in range(2))
        if not (k_rod[0] == r["keff_rod"][0, 0] and ks == r["k_stuck"][0]):
            raise GeneratorError(f"rebuilt maps do not reproduce the model's k-eff for pattern {i}")


# ----------------------------------------------------------------------------
# Designed loadings
# ----------------------------------------------------------------------------

def _boc_kinf_of_candidates(m):
    """Hot BOC k-inf of every candidate (n_cand,)."""
    return m.kinf_hot(m.cand_type, m.cand_E0)


def _place(m, order_pos, order_cand):
    """Put candidates ``order_cand`` into positions ``order_pos`` (same length n_pos); return a pattern."""
    pat = np.empty(m.n_pos, int)
    pat[np.asarray(order_pos)] = np.asarray(order_cand)
    if len(np.unique(pat)) != m.n_pos:
        raise GeneratorError("a designed loading reuses a candidate")
    return pat


def _outer_faces(m):
    """Number of outer (non-fuel, non-symmetry) faces of each position (n_pos,)."""
    mask = m.mask
    nx, ny = mask.shape
    out = np.zeros(m.n_pos, int)
    for k, (i, j) in enumerate(m.nodes):
        for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ii, jj = i + di, j + dj
            if 0 <= ii < nx and 0 <= jj < ny and mask[ii, jj]:
                continue
            if (di == -1 and i == 0) or (dj == -1 and j == 0):
                continue  # symmetry plane
            out[k] += 1
    return out


def _cands_by(m, batch, reactive_first):
    """Candidate ids of one batch ("fresh", "once", "twice"), by BOC hot k-inf (ties by id)."""
    kb = _boc_kinf_of_candidates(m)
    ids = np.flatnonzero(m.cand_batch == batch)
    key = -kb[ids] if reactive_first else kb[ids]
    return ids[np.lexsort((ids, key))]


def decoupled_designs(m):
    """Fresh fuel in two clusters far apart, twice-burned fuel between (SPEC-TECH-001 6.6).

    Cluster centres (quarter-core node coordinates, the core centre is node (0, 0)):
    ``centre`` (0, 0); ``diag`` the outermost fuel node on the diagonal; ``axis_row`` the outermost
    node of row 0; ``axis_col`` the outermost node of column 0. The fresh bundles go to the positions
    nearest a cluster centre (alternating between the two clusters, most reactive first), then the
    positions farthest from both clusters get the twice-burned bundles (least reactive first), and
    once-burned bundles fill what is left. Variant ``min-fresh`` uses only as many fresh bundles as
    the positions force (n_pos minus the burned bundles available).

    Returns:
        list of (label, pattern).
    """
    nodes = m.nodes.astype(float) + 0.5
    diag = m.nodes[(m.nodes[:, 0] == m.nodes[:, 1])]
    d_far = diag[np.argmax(diag[:, 0])] + 0.5
    row0 = m.nodes[m.nodes[:, 0] == 0]
    col0 = m.nodes[m.nodes[:, 1] == 0]
    centres = dict(centre=np.array([0.5, 0.5]), diag=d_far,
                   axis_row=row0[np.argmax(row0[:, 1])] + 0.5, axis_col=col0[np.argmax(col0[:, 0])] + 0.5)
    fresh = _cands_by(m, "fresh", True)
    once = _cands_by(m, "once", False)
    twice = _cands_by(m, "twice", False)
    n_burned = len(once) + len(twice)
    pairs = (("centre", "diag", len(fresh)), ("centre", "axis_row", len(fresh)),
             ("axis_row", "axis_col", len(fresh)), ("diag", "axis_row", len(fresh)),
             ("centre", "diag", max(m.n_pos - n_burned, 2)))
    out = []
    for a, b, n_fr in pairs:
        n_fr = min(n_fr, m.n_pos)
        da = np.hypot(*(nodes - centres[a]).T)
        db = np.hypot(*(nodes - centres[b]).T)
        oa = list(np.lexsort((np.arange(m.n_pos), da)))
        ob = list(np.lexsort((np.arange(m.n_pos), db)))
        taken, pos_fresh = set(), []
        while len(pos_fresh) < n_fr:   # alternate between the clusters, nearest positions first
            for lst in (oa, ob):
                while lst and lst[0] in taken:
                    lst.pop(0)
                if lst and len(pos_fresh) < n_fr:
                    taken.add(lst[0])
                    pos_fresh.append(lst.pop(0))
        rest = np.array([k for k in range(m.n_pos) if k not in taken])
        far = np.minimum(da, db)[rest]
        rest = rest[np.lexsort((rest, -far))]          # farthest from both clusters first
        burned = list(twice) + list(once)               # least reactive first
        n_rest = len(rest)
        fill = burned[:n_rest]
        if len(fill) < n_rest:                          # not enough burned bundles: unused fresh last
            fill += list(fresh[n_fr:n_fr + n_rest - len(fill)])
        tag = "min-fresh" if n_fr < len(fresh) else "all-fresh"
        out.append((f"decoupled:{a}+{b}:{tag}", _place(m, pos_fresh + list(rest), list(fresh[:n_fr]) + fill)))
    return out


def checkerboard_designs(m):
    """The n_pos/2 most reactive candidates on one parity of positions, the least reactive on the other.

    Reactivity is the BOC hot k-inf. Within a parity, the most reactive candidate goes nearest the
    centre. Two variants: most reactive on even (i + j) and on odd (i + j).

    Returns:
        list of (label, pattern).
    """
    kb = _boc_kinf_of_candidates(m)
    ids = np.arange(m.n_cand)
    by_k = ids[np.lexsort((ids, -kb))]                  # most reactive first
    r = np.hypot(m.nodes[:, 0] + 0.5, m.nodes[:, 1] + 0.5)
    par = (m.nodes[:, 0] + m.nodes[:, 1]) % 2
    out = []
    for hot_par in (0, 1):
        ph = np.flatnonzero(par == hot_par)
        pc = np.flatnonzero(par != hot_par)
        ph = ph[np.lexsort((ph, r[ph]))]
        pc = pc[np.lexsort((pc, r[pc]))]
        hot = by_k[:len(ph)]
        cold = by_k[::-1][:len(pc)][::-1]               # least reactive, most reactive of them first
        if set(hot) & set(cold):
            raise GeneratorError("checkerboard: hot and cold candidate sets overlap")
        out.append((f"checkerboard:reactive-on-{'even' if hot_par == 0 else 'odd'}",
                    _place(m, list(ph) + list(pc), list(hot) + list(cold))))
    return out


def fresh_periphery_designs(m, seed):
    """All fresh bundles on the outermost positions.

    Positions are ordered from the outside in: positions with an outer face first, by distance from
    the centre (largest first). Variant ``reverse``: fresh outside, then once-burned, then twice-burned
    in the centre (the reverse of the reference loading). Variant ``random-rest``: fresh outside, the
    other positions filled with the burned bundles (and any unused fresh) in a seeded random order.

    Returns:
        list of (label, pattern).
    """
    r = np.hypot(m.nodes[:, 0] + 0.5, m.nodes[:, 1] + 0.5)
    outer = _outer_faces(m)
    pos = np.lexsort((np.arange(m.n_pos), -r, -(outer > 0).astype(int)))   # outermost first
    fresh = _cands_by(m, "fresh", True)
    once = _cands_by(m, "once", True)
    twice = _cands_by(m, "twice", True)
    n_fr = min(len(fresh), m.n_pos)
    rev = list(fresh[:n_fr]) + list(once) + list(twice)
    rev = rev[:m.n_pos]
    out = [("fresh_periphery:reverse", _place(m, pos, rev))]
    rng = np.random.default_rng(seed)
    pool = np.array(list(once) + list(twice) + list(fresh[n_fr:]))
    rest = list(rng.permutation(pool)[:m.n_pos - n_fr])
    out.append(("fresh_periphery:random-rest", _place(m, pos, list(fresh[:n_fr]) + rest)))
    return out


# ----------------------------------------------------------------------------
# Searches
# ----------------------------------------------------------------------------

def batched_dr(m, keys, solve_type):
    """DR of one solve type for key vectors ``keys`` (P, n_cand), in fixed batches of ``CHUNK``."""
    out = np.empty(len(keys))
    for a in range(0, len(keys), CHUNK):
        out[a:a + CHUNK] = dr_of_type(m, m.decode(keys[a:a + CHUNK]), solve_type)
    return out


def dr_search(m, solve_type, n_random, n_steps, top, seed_sample, seed_climb):
    """Random sample plus single-swap uphill steps, ranked by one solve type's DR.

    1. Draw ``n_random`` key vectors from ``default_rng(seed_sample)`` and compute their DR.
    2. Keep the ``top`` largest (distinct patterns; ties by sample index).
    3. From each kept key vector, take ``n_steps`` single-swap steps: swap the key of one loaded
       candidate with the key of any other candidate (both drawn from ``default_rng(seed_climb)``),
       and keep the swap if the DR rises. The ``top`` climbers move together as one batch per step.
    4. Climbers that end on the same pattern are kept once; the next sample loadings fill the gap.

    Returns:
        dict with ``keys`` (<= top, n_cand), ``dr`` (batched, for the record), ``sample_dr``
        (n_random,), ``n_accepted`` (number of accepted swaps), ``seconds``.
    """
    t0 = time.perf_counter()
    X = np.random.default_rng(seed_sample).random((n_random, m.n_cand))
    sdr = batched_dr(m, X, solve_type)
    order = np.lexsort((np.arange(n_random), -sdr))
    pats = m.decode(X)
    chosen, seen = [], set()
    for i in order:
        b = pats[i].tobytes()
        if b not in seen:
            seen.add(b)
            chosen.append(i)
        if len(chosen) == top:
            break
    keys = X[chosen].copy()
    cur = sdr[chosen].copy()
    rng = np.random.default_rng(seed_climb)
    n_acc = 0
    for _ in range(n_steps):
        prop = keys.copy()
        for c in range(len(prop)):
            loaded = np.argsort(prop[c], kind="stable")[:m.n_pos]
            a = loaded[rng.integers(len(loaded))]
            b = rng.integers(m.n_cand - 1)
            b = b + (b >= a)                               # any candidate other than a
            prop[c, [a, b]] = prop[c, [b, a]]
        pdr = dr_of_type(m, m.decode(prop), solve_type)
        up = pdr > cur
        keys[up], cur[up] = prop[up], pdr[up]
        n_acc += int(up.sum())
    # distinct final patterns; fill from the sample ranking if climbers met
    fin_pats = m.decode(keys)
    keep, seen = [], set()
    for c in np.lexsort((np.arange(len(keys)), -cur)):
        b = fin_pats[c].tobytes()
        if b not in seen:
            seen.add(b)
            keep.append(c)
    keys, cur = list(keys[keep]), list(cur[keep])
    for i in order:
        if len(keys) >= top:
            break
        b = pats[i].tobytes()
        if b not in seen:
            seen.add(b)
            keys.append(X[i])
            cur.append(sdr[i])
    return dict(keys=np.array(keys), dr=np.array(cur), sample_dr=sdr, n_accepted=n_acc,
                seconds=time.perf_counter() - t0)


# ----------------------------------------------------------------------------
# One core and the whole set
# ----------------------------------------------------------------------------

def build_core(bt, path, code, n_random, n_steps, top, log):
    """Build the adversarial set of one core.

    Returns:
        tuple (arrays dict without the core prefix, metadata dict for the core).
    """
    m = bt.ToyBWR(path)
    seeds = {k: v + code for k, v in SEED_BASES.items()}
    pats, labels, kinds, found = [], [], [], []
    index = {}

    def add(p, label, kind, fb=(False, False, False)):
        """Add one pattern, or merge its label and search flags into an equal one already present."""
        b = np.asarray(p, int).tobytes()
        if b in index:
            j = index[b]
            labels[j] += "|" + label
            found[j] = [x or y for x, y in zip(found[j], fb)]
            return
        index[b] = len(pats)
        pats.append(np.asarray(p, int))
        labels.append(label)
        kinds.append(kind)
        found.append(list(fb))

    rkeys = np.random.default_rng(seeds["random300"]).random((N_RANDOM_SET, m.n_cand))
    for i, p in enumerate(m.decode(rkeys)):
        add(p, f"random[{i}]", "random")
    if m.reference_pattern is not None:
        add(m.reference_pattern, "reference", "reference")
    for lab, p in decoupled_designs(m):
        add(p, lab, "decoupled")
    for lab, p in checkerboard_designs(m):
        add(p, lab, "checkerboard")
    for lab, p in fresh_periphery_designs(m, seeds["fresh_periphery_fill"]):
        add(p, lab, "fresh_periphery")
    arrays, search_meta = {}, {}
    for si, st in enumerate(SOLVE_TYPES):
        res = dr_search(m, st, n_random, n_steps, top, seeds[f"search_{st}"], seeds[f"climb_{st}"])
        log(f"  search {st}: {res['seconds']:.1f} s, sample max DR {res['sample_dr'].max():.6f}, "
            f"final max DR {res['dr'].max():.6f}, accepted swaps {res['n_accepted']}")
        fb = [False, False, False]
        fb[si] = True
        for j, p in enumerate(m.decode(res["keys"])):
            add(p, f"search:{st}[{j}]", "search", tuple(fb))
        arrays[f"search_{st}_keys"] = res["keys"]
        arrays[f"search_{st}_sample_dr"] = res["sample_dr"]
        search_meta[st] = dict(seconds=round(res["seconds"], 2), n_accepted=res["n_accepted"],
                               sample_max_dr=float(res["sample_dr"].max()),
                               final_max_dr_batched=float(res["dr"].max()), n_kept=len(res["keys"]))
    pat = np.array(pats)
    t0 = time.perf_counter()
    check_maps(bt, m, pat[[N_RANDOM_SET] + list(range(0, N_RANDOM_SET, 50))])
    diag = diagnostics_alone(bt, m, pat)
    log(f"  diagnostics of {len(pat)} loadings alone: {time.perf_counter() - t0:.1f} s")
    arrays.update(patterns=pat, label=np.array(labels), kind=np.array(kinds), found_by=np.array(found, bool),
                  random_keys=rkeys, v0_dr=diag["dr"], v0_dr_cold_maps=diag["dr_cold_maps"],
                  v0_iters=diag["iters"], v0_beta=np.array([m.beta_hot, m.beta_cold]))
    meta = dict(n_pos=int(m.n_pos), n_cand=int(m.n_cand), n_loadings=int(len(pat)),
                counts={k: int(np.sum(np.array(kinds) == k)) for k in sorted(set(kinds))},
                seeds=seeds, searches=search_meta, beta_hot=float(m.beta_hot), beta_cold=float(m.beta_cold))
    return arrays, meta


def main(argv=None):
    """Build the set for the chosen cores and write it; return the exit status."""
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="Generate the toy BWR adversarial loading set (SPEC-TECH-001 6.6).")
    ap.add_argument("--repo", default=os.path.dirname(here))
    ap.add_argument("--out", default=None)
    ap.add_argument("--n-random", type=int, default=5000)
    ap.add_argument("--n-steps", type=int, default=200)
    ap.add_argument("--top", type=int, default=20)
    ap.add_argument("--cores", nargs="+", default=[c[0] for c in CORES])
    ap.add_argument("--commit", default=None, help="commit of the checkout (read from COMMIT.txt if absent)")
    a = ap.parse_args(argv)
    out = a.out or os.path.join(a.repo, "toybwr", "tests", "data")
    try:
        bt = import_model(a.repo)
        commit = a.commit
        ct = os.path.join(a.repo, "COMMIT.txt")
        if commit is None and os.path.isfile(ct):
            for line in open(ct):
                if line.startswith("commit:"):
                    commit = line.split(":", 1)[1].strip()
        folder = os.path.dirname(bt.DATA_PATH)
        arrays, cores_meta, t_all = {}, {}, time.perf_counter()
        for label, fname, code in CORES:
            if label not in a.cores:
                continue
            print(f"{label}: building", flush=True)
            arr, meta = build_core(bt, os.path.join(folder, fname), code, a.n_random, a.n_steps, a.top,
                                   lambda s: print(s, flush=True))
            meta["data_file"] = fname
            meta["data_sha256_canonical"] = canonical_data_sha256(os.path.join(folder, fname))
            meta["data_sha256_file"] = file_sha256(os.path.join(folder, fname))
            cores_meta[label] = meta
            arrays.update({f"{label}/{k}": v for k, v in arr.items()})
        search_s = sum(s["seconds"] for c in cores_meta.values() for s in c["searches"].values())
        guard = ("within budget" if search_s <= BUDGET_S else
                 f"over the 30-minute budget ({search_s / 60:.1f} min): rerun with --n-random 2000 is allowed")
        print(f"three searches, all cores: {search_s / 60:.2f} min ({guard})")
        try:
            from threadpoolctl import threadpool_info
            blas = [dict(api=i.get("internal_api"), version=i.get("version"), threads=i.get("num_threads"))
                    for i in threadpool_info()]
        except ImportError:
            blas = "threadpoolctl not installed"
        meta = dict(
            what="toy BWR adversarial loading set (SPEC-TECH-001 v3 6.6 step 2; T-M3.2-1, T-M3.2-2)",
            generator=os.path.basename(__file__), generator_sha256=file_sha256(os.path.abspath(__file__)),
            commit=commit, date=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
            python=platform.python_version(), numpy=np.__version__, platform=platform.platform(),
            blas=blas, thread_env={v: os.environ.get(v) for v in _THREAD_VARS},
            n_random=a.n_random, n_steps=a.n_steps, top=a.top, chunk=CHUNK, ga_tol=GA_TOL,
            solve_types=list(SOLVE_TYPES), search_minutes=round(search_s / 60, 3), budget_guard=guard,
            total_minutes=round((time.perf_counter() - t_all) / 60, 3), cores=cores_meta,
            cold_dr_rule="larger DR of the two stuck-cell maps",
            iteration_count_rule="products with A^-1 in one power_iteration call, minus the final k-eff product")
        arrays["meta/json"] = np.array(json.dumps(meta, indent=1, sort_keys=True))
        os.makedirs(out, exist_ok=True)
        np.savez(os.path.join(out, "bwr_toy_adversarial_set.npz"), **arrays)
        print(f"wrote {os.path.join(out, 'bwr_toy_adversarial_set.npz')} ({len(arrays)} arrays)")
    except GeneratorError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
