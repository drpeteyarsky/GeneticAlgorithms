"""Correlated phenotype GA (CPGA) on the toy BWR model, after the approved spec docs/cpga/spec.md.

Genome: one gene g_k = (dr_k, dth_k, u_k, d_k) per quarter-core location k plus one global gene
D_max with a freeze flag.  (dr_k, dth_k) is the polar move of the bundle that is in location k at
EOC; (u_k, d_k) is the fresh design (wt% U-235, Gd rods) wanted at k if k is left empty.

Decoder (once per genome, the same map in every equilibrium cycle):
* Reference state: the data file's reference pattern, depleted once to the 620 EFPD target.  The
  EOC k-inf of each location's bundle sets the snap order (highest first) and its batch sets the
  reference age (1 = loaded fresh, 2 = loaded once-burned, 3 = loaded twice-burned).
* Target: r* = r_k + dr_k, th* = th_k + dth_k, folded into the quarter core by mirror reflection.
* Rules, bundle by bundle in snap order: (1) reference age 3 -> discharged; (2) target outside the
  fuel outline -> discharged if reference age 2 (a reference-age-1 bundle is never discharged and
  goes on to rule 3); (3) otherwise the nearest allowed free location (never one of the 8 Region 0
  locations; a Region 2 location (twice-burned periphery) only for a reference-age-2 bundle; inside
  the periphery, never a face neighbour of a location already taken by a reference-age-1 bundle,
  unless no such location is left); (4) if that location is farther than D_max from the target and
  the bundle has reference age 2 -> discharged; (5) Region 2 locations still empty take, in location
  order, the unplaced reference-age-2 bundle whose target is nearest.
* Equilibrium repair, until none occurs: a chain longer than 3 locations loses the bundle in its
  third location; a closed loop loses its lowest-reference-k-inf bundle; a chain head (first-cycle
  bundle) that is discharged moves to the nearest equilibrium-fresh location outside Regions 0 and
  2 (preferring one whose chain is at most 2 long); a Region 2 location not in the third position
  of its chain takes the bundle of the nearest second-position location outside Region 2
  (preferring a discharged one, else one not moving into Region 2).
* Every location with no incoming bundle is fresh and takes design A or B, whichever is nearer to
  (u_k, d_k) in coordinates scaled to the B-to-A range.
* Write-back: the moved bundles' (dr, dth) become the exact canonical displacement to the snapped
  location and the fresh locations' (u, d) become the snapped design's values.  Unexpressed parts
  and D_max are left as they are.

Equilibrium evaluation: cycle 1 is the reference pattern (the same for every genome, depleted once);
cycles 2..N_CYCLES apply the genome's fixed map to the previous EOC state.  Fitness, weights, F0,
selection, elitism, hall of fame and GA sizes are imported from ssga.reference_ga.
"""
import time

import numpy as np

from . import reference_ga as R
from .bwr_toy import ToyBWR

# ---------------------------------------------------------------------------------------------
# Settings: the shared ones are the reference GA's own objects (imported, not copied)
# ---------------------------------------------------------------------------------------------
POP_SIZE, N_GEN, P_CROSS, P_MUT, N_HOF, N_CYCLES = R.POP_SIZE, R.N_GEN, R.P_CROSS, R.P_MUT, R.N_HOF, R.N_CYCLES
F0, F_FLOOR = R.F0, R.F_FLOOR

DR_B = (-9.0, 9.0)          # pitches
DTH_B = (-90.0, 90.0)       # degrees
U_B = (3.6, 4.2)            # wt% U-235 (B to A)
D_B = (5.0, 8.0)            # Gd rods (B to A)
DMAX_B = (0.5, 4.0)         # pitches
DMAX_FROZEN = 2.0           # frozen D_max value (spec Section 3.2)
DR_INIT = 3.0               # initial dr drawn from [-3, +3] (spec Section 5.3)
SIG_DR, SIG_DTH, SIG_FRESH, SIG_DMAX = 1.0, 15.0, 0.25, 0.5   # mutation standard deviations (Section 5.2)
MUT_DRAWS, MUT_PARTS = 20, 10   # never-silent mutation: draws per part, parts tried (Section 5.2)
MUTATIONS = ("never_silent", "gaussian")
DESIGN_UD = {"A": (4.2, 8.0), "B": (3.6, 5.0)}                  # design values written back

MOVED, FORCED, OFFCORE, POOR, REP_CHAIN, REP_LOOP, R2_FILL, REP_MOVE = range(8)
REASONS = ("moved", "forced", "off-core", "poor match", "repair chain", "repair loop", "region 2 fill",
           "repair move")
MAX_REPAIRS = 1000          # guard on the equilibrium repair loop
MAX_EXPRESS = 10            # guard on the decode / write-back fixed point
EXACT = 1e-6                # a target this close to a location centre is an exact (written-back) move


# ---------------------------------------------------------------------------------------------
# Geometry and the reference state
# ---------------------------------------------------------------------------------------------
class CLayout:
    """Geometry, reference state and snap order of the CPGA for one toy core.

    Attributes: m (ToyBWR); lay (reference GA Layout, for the regions); x, y, r, th (n_pos,)
    location centres in pitches / degrees; adj (n_pos, n_pos) face neighbours in the quarter core;
    interior (n_pos,) True inside the twice-burned periphery (not Region 2); region0 (n_pos,);
    ref_type, ref_E0, ref_E_eoc, ref_kinf, ref_age (n_pos,) the reference state; order (n_pos,)
    snap order; ref_res (dict) the reference cycle's scalar results; fresh_types (the fresh types
    of the problem, the snap's and the step's candidates; every type of m by default) and menu (their
    indices into m.types); design_ud (n_fresh, 2) each fresh type's two gene values; u_b, d_b the
    fresh-gene bounds and span (2,) their ranges (1 where a range is zero); cost (n_fresh,) and pref
    (the tie order: cheaper, then earlier); one_pickable (the fresh parts leave mutation); draw_idx
    (indices into fresh_types of the types the even first draw picks among, or None for the uniform
    draw in the bounds); adj_zone (n_pos,) where the no-adjacent-once-burned rule applies; sig_dr,
    sig_dth, sig_fresh, sig_dmax, mut_draws, mut_parts, dr_init the operator settings (the module
    constants unless given).

    gatool's technical spec, Section 3.10 and rules R9, R10, R13 and R14 of Section 3.2, defines the
    optional arguments; with all of them left at their defaults the layout is revision 2's.
    """

    def __init__(self, m, checkerboard=True, twice_burned_periphery=True, no_adjacent_once=True,
                 design=None, bounds=None, fresh_types=None, one_pickable=False, pickable=None, ref_model=None,
                 **settings):
        """Build the layout for ToyBWR ``m`` and deplete its reference pattern once.

        Optional (gatool), each default giving the module's behaviour: checkerboard,
        twice_burned_periphery (heuristic switches, passed to the reference GA Layout);
        no_adjacent_once (False drops the no-adjacent-once-burned decoder rule); settings: any of
        sig_dr, sig_dth, sig_fresh, sig_dmax, mut_draws, mut_parts, dr_init (default the module
        constants).  Fresh gene (gatool technical spec, Section 3.10):
        design: dict fresh type -> its two gene values (the assembly loadings, or the old gene's
            (wt% U-235, Gd rods)); default DESIGN_UD, checked against the types' labels.
        bounds: ((lo1, hi1), (lo2, hi2)); default the minimum and maximum over the design rows of the
            fresh types (revision 2's U_B and D_B on the default problem).
        fresh_types: the fresh types of the problem in data-file order (the snap's and the step's
            candidates); default every type of m.
        one_pickable: True when the problem has one pickable fresh type: the fresh parts leave
            mutation (R9).
        pickable: the pickable fresh types in data-file order; given, the first draw of the fresh genes
            is the even draw among them (R13, ``fresh_draw``); default None, the uniform draw.
        ref_model: the model whose reference pattern gives the regions and the cycle-1 reference state
            (gatool passes the default model under a selection); default m.

        Raises:
            ValueError: the module's own table disagrees with a type's label; a fresh or pickable type
                is not known; ``pickable`` is empty; or the reference GA Layout refuses the model.
            TypeError: an unknown setting.
        """
        self.m = m
        self.lay = R.Layout(m, checkerboard, twice_burned_periphery, region_model=ref_model, fresh_types=fresh_types)
        self.fresh_types = list(self.lay.fresh_types)
        self.menu = np.asarray(self.lay.fresh_idx)          # index into fresh_types -> index into m.types
        n = m.n_pos
        ii, jj = m.nodes[:, 0], m.nodes[:, 1]
        self.x, self.y = ii + 0.5, jj + 0.5
        self.r = np.hypot(self.x, self.y)
        self.th = np.degrees(np.arctan2(self.y, self.x))
        self.adj = (np.abs(ii[:, None] - ii[None, :]) + np.abs(jj[:, None] - jj[None, :])) == 1
        self.interior = self.lay.region != 2
        self.region0 = self.lay.region == 0
        self.region2 = self.lay.region == 2
        self.adj_zone = self.interior if no_adjacent_once else np.zeros(n, bool)
        table = DESIGN_UD if design is None else design
        self.design_ud = np.array([table[t] for t in self.fresh_types], float)
        if bounds is None:
            bounds = [(self.design_ud[:, j].min(), self.design_ud[:, j].max()) for j in (0, 1)]
        self.u_b, self.d_b = ((float(bounds[0][0]), float(bounds[0][1])), (float(bounds[1][0]), float(bounds[1][1])))
        # R13: a zero range is taken as 1, so that value scales nothing and decides no snap
        self.span = tuple((b[1] - b[0]) or 1.0 for b in (self.u_b, self.d_b))
        self.cost = m.tp["cost_Musd"][self.menu]
        self.pref = np.lexsort((np.arange(len(self.cost)), self.cost))    # R10 tie order: cheaper, then file order
        self.one_pickable = bool(one_pickable)
        if pickable is not None and not pickable:
            raise ValueError("pickable is empty: the even draw needs at least one pickable fresh type")
        self.draw_idx = None if pickable is None else np.array([self.fresh_types.index(t) for t in pickable])
        defaults = dict(sig_dr=SIG_DR, sig_dth=SIG_DTH, sig_fresh=SIG_FRESH, sig_dmax=SIG_DMAX,
                        mut_draws=MUT_DRAWS, mut_parts=MUT_PARTS, dr_init=DR_INIT)
        unknown = set(settings) - set(defaults)
        if unknown:
            raise TypeError(f"unknown CLayout settings {sorted(unknown)}")
        for k, v in defaults.items():
            setattr(self, k, settings.get(k, v))
        for t, (u, d) in zip(self.fresh_types, self.design_ud if design is None else ()):   # revision 2's table only
            lab = m.data["fuel_types"][t].get("label", "")
            if lab and not (f"{u:.1f} wt%" in lab and f"{int(d)} Gd" in lab):
                raise ValueError(f"design {t} label {lab!r} does not match ({u}, {d})")
        rm = m if ref_model is None else ref_model
        ref = rm.reference_pattern
        rm_type = rm.cand_type[ref]                          # type indices of rm
        self.ref_E0 = rm.cand_E0[ref].astype(float)
        fr = rm.cand_batch[ref] == "fresh"
        r = rm.evaluate_loading(rm_type[None], self.ref_E0[None], fresh=fr[None])
        self.ref_E_eoc = r["E_target"][0].copy()
        self.ref_kinf = rm.kinf_hot(rm_type, self.ref_E_eoc)
        # the reference bundles in m's type indices, mapped by name (the identity when rm is m)
        self.ref_type = rm_type.copy() if rm is m else np.array([m.types.index(t) for t in rm.types])[rm_type]
        code = {"fresh": 1, "once": 2, "twice": 3}
        self.ref_age = np.array([code[b] for b in rm.cand_batch[ref]])
        self.order = np.argsort(-self.ref_kinf, kind="stable")
        self.ref_res = dict(L_efpd=float(r["L_efpd"][0]), pbpr=float(r["pbpr"][0]), sdm=float(r["sdm"][0]),
                            n_fresh=int(fr.sum()))
        self.n = n

    def inside(self, x, y):
        """True if the point (x, y) (pitches, quarter core, x, y >= 0) lies inside the fuel outline."""
        i, j = int(np.floor(x)), int(np.floor(y))
        mk = self.m.mask
        return 0 <= i < mk.shape[0] and 0 <= j < mk.shape[1] and bool(mk[i, j])


def fold(r, th):
    """Fold a polar target (pitches, degrees) into the quarter core by mirror reflection.

    A negative r is replaced by |r| (the opposite point is the mirror image in both planes); th is
    reflected at the 0 and 90 degree symmetry planes.  Returns (r, th) with th in [0, 90].
    """
    r = abs(r)
    t = th % 180.0
    if t > 90.0:
        t = 180.0 - t
    return r, t


def _scaled(cl, x, j):
    """Gene value(s) x of the fresh gene's value j (0 or 1) scaled by its bounds, (x - lo) / span."""
    lo = (cl.u_b, cl.d_b)[j][0]
    return (np.asarray(x, float) - lo) / cl.span[j]


def snap_design(cl, u, d):
    """Index into cl.fresh_types of the fresh design nearest to the gene values (u, d), both scaled by
    their bounds: the smallest (squared scaled distance, cost, data-file index), compared exactly with no
    tolerance (gatool technical spec R10; on the default problem revision 2's B-to-A scaling and its
    cheaper-first tie order).  Works on scalars or arrays."""
    su, sd = _scaled(cl, u, 0), _scaled(cl, d, 1)
    s_des = np.stack([_scaled(cl, cl.design_ud[:, 0], 0), _scaled(cl, cl.design_ud[:, 1], 1)], axis=1)  # (n_fresh, 2)
    dist = (su[..., None] - s_des[:, 0]) ** 2 + (sd[..., None] - s_des[:, 1]) ** 2
    return cl.pref[np.argmin(dist[..., cl.pref], axis=-1)]


# ---------------------------------------------------------------------------------------------
# Genome
# ---------------------------------------------------------------------------------------------
class Genome:
    """CPGA genome: dr, dth, u, d (n_pos,) float arrays and dmax (float).  ``dec`` holds the decoded
    map once ``express`` has run (None before)."""

    __slots__ = ("dr", "dth", "u", "d", "dmax", "dec")

    def __init__(self, dr, dth, u, d, dmax):
        """Store copies of the gene parts."""
        self.dr, self.dth = np.array(dr, float), np.array(dth, float)
        self.u, self.d = np.array(u, float), np.array(d, float)
        self.dmax = float(dmax)
        self.dec = None

    def copy(self):
        """Independent copy (the decoded map is shared, it is never changed in place)."""
        g = Genome(self.dr, self.dth, self.u, self.d, self.dmax)
        g.dec = self.dec
        return g

    def key(self):
        """Hashable key of the genome values."""
        return (self.dr.tobytes(), self.dth.tobytes(), self.u.tobytes(), self.d.tobytes(), self.dmax)

    def as_dict(self):
        """Gene values as plain lists (for JSON)."""
        return dict(dr=self.dr.tolist(), dth=self.dth.tolist(), u=self.u.tolist(), d=self.d.tolist(), dmax=self.dmax)


def fresh_draw(cl, rng, n):
    """First draw of the two fresh gene values at n locations: (u, d), two (n,) float arrays.

    Without ``cl.draw_idx`` (revision 2, the old gene): u and d uniform in their bounds (spec Section
    5.3).  With it (gatool's loading gene, technical spec R13, the even first-generation draw): each
    location gets one of the pickable types of ``cl.draw_idx``, each with probability 1/k, and u, d are
    that type's two values exactly.  The even draw takes the same random numbers as the uniform one,
    two arrays of n doubles (``Generator.uniform(lo, hi, n)`` is lo + (hi - lo) * ``random(n)``), so every
    later random number of the run is the same as with the uniform draw, also with one pickable type.
    The decoder decides later which locations are fresh, so every location is drawn.  Raises nothing."""
    if cl.draw_idx is None:
        return rng.uniform(*cl.u_b, n), rng.uniform(*cl.d_b, n)
    v, _ = rng.random(n), rng.random(n)          # the second array is drawn only to keep the stream in step
    k = len(cl.draw_idx)
    j = cl.draw_idx[np.minimum((v * k).astype(int), k - 1)]
    return cl.design_ud[j, 0].copy(), cl.design_ud[j, 1].copy()


def random_genome(cl, rng, dmax=DMAX_FROZEN, freeze=True):
    """Draw an initial genome (spec Section 5.3): dr in [-3, 3], dth uniform in its bounds, the fresh
    genes u, d by ``fresh_draw``; D_max the frozen value, or uniform in [0.5, 4] if not frozen.  Not yet
    decoded."""
    n = cl.n
    dr, dth = rng.uniform(-cl.dr_init, cl.dr_init, n), rng.uniform(*DTH_B, n)
    u, d = fresh_draw(cl, rng, n)
    return Genome(dr, dth, u, d, dmax if freeze else rng.uniform(*DMAX_B))


# ---------------------------------------------------------------------------------------------
# Decoder
# ---------------------------------------------------------------------------------------------
def _chains(dest):
    """Chains of a shuffle map: (heads, pos) where pos (n,) is the 1-based position of each location
    in its chain (0 for locations on a closed loop)."""
    n = len(dest)
    has_pred = np.zeros(n, bool)
    has_pred[dest[dest >= 0]] = True
    pos = np.zeros(n, int)
    heads = np.flatnonzero(~has_pred)
    for h in heads:
        k, a = h, 1
        while k >= 0:
            pos[k] = a
            k, a = dest[k], a + 1
    return heads, pos


def decode(cl, g, trace=None):
    """Decode genome g into its fixed shuffle map (spec Sections 4.2 to 4.5, revision 2).

    Returns a dict: dest (n_pos,) destination of each location's bundle (-1 = discharged);
    reason (n_pos,) one of REASONS (index); snap_dist (n_pos,) distance from the target to the
    location the bundle went to (nan if not placed); fresh (n_pos,) bool; design (n_pos,) fresh
    design index into cl.fresh_types (-1 where burned); tdesign (n_pos,) design nearest to each location's (u, d) (used
    for transient refills in the first cycles); pred (n_pos,) source of each location's bundle
    (-1 = fresh); age (n_pos,) equilibrium age 1..3; n_fallback (adjacency rule relaxed); n_r2_fill,
    n_rep_chain, n_rep_loop, n_rep_once, n_rep_r2; key (hashable phenotype).
    """
    n = cl.n
    dest = np.full(n, -1)
    reason = np.full(n, MOVED)
    snap = np.full(n, np.nan)
    taken = np.zeros(n, bool)
    blocked = np.zeros(n, bool)
    tx = np.zeros(n)
    ty = np.zeros(n)
    n_fb = 0
    for k in range(n):
        rs, ts = fold(cl.r[k] + g.dr[k], cl.th[k] + g.dth[k])
        tx[k], ty[k] = rs * np.cos(np.radians(ts)), rs * np.sin(np.radians(ts))
    for k in cl.order:
        age = cl.ref_age[k]
        if age >= 3:
            reason[k] = FORCED
            continue
        if age == 2 and not cl.inside(tx[k], ty[k]):
            reason[k] = OFFCORE
            continue
        free = ~taken & ~cl.region0
        dist = np.hypot(cl.x - tx[k], cl.y - ty[k])
        exact = free & (dist < EXACT)
        if exact.any():                    # a gene that points exactly at a free location keeps it
            j = int(np.argmin(np.where(exact, dist, np.inf)))
        else:
            if age != 2:
                free &= ~cl.region2
            cand = free & ~(blocked & cl.adj_zone)
            if not cand.any():
                cand = free
                n_fb += 1
            dist[~cand] = np.inf
            j = int(np.argmin(dist))
        if age == 2 and dist[j] > g.dmax:
            reason[k] = POOR
            continue
        dest[k] = j
        snap[k] = dist[j]
        taken[j] = True
        if age == 1:
            blocked |= cl.adj[j]
    n_fill = 0
    for j in np.flatnonzero(cl.region2 & ~taken):          # rule 5: fill Region 2
        cand = np.flatnonzero((cl.ref_age == 2) & (dest < 0))
        if not len(cand):
            break
        dd = np.hypot(tx[cand] - cl.x[j], ty[cand] - cl.y[j])
        k = int(cand[np.argmin(dd)])
        dest[k], reason[k], snap[k] = j, R2_FILL, float(dd.min())
        taken[j] = True
        n_fill += 1
    n_chain = n_loop = n_once = n_r2 = 0
    for _ in range(MAX_REPAIRS):                           # equilibrium repair (Section 4.4)
        heads, pos = _chains(dest)
        long_ = np.flatnonzero(pos > 3)
        if len(long_):                                     # chain longer than 3: cut at position 3
            k = int(np.flatnonzero(dest == long_[0])[0])   # predecessor of the first position-4 location
            dest[k], reason[k], snap[k] = -1, REP_CHAIN, np.nan
            n_chain += 1
            if trace is not None: trace.append(('chain', k))
            continue
        loop = np.flatnonzero(pos == 0)
        if len(loop):                                      # closed loop: drop its lowest-k-inf bundle
            cyc = [int(loop[0])]
            while dest[cyc[-1]] != cyc[0]:
                cyc.append(int(dest[cyc[-1]]))
            k = min(cyc, key=lambda q: (cl.ref_kinf[q], q))
            dest[k], reason[k], snap[k] = -1, REP_LOOP, np.nan
            n_loop += 1
            if trace is not None: trace.append(('loop', k))
            continue
        bad = heads[(dest[heads] < 0) & ~cl.region2[heads]]
        if len(bad):                                       # first-cycle bundle discharged: move it on
            k = int(bad[0])
            clen = np.zeros(n, int)
            for h in heads:
                c, q = 0, h
                while q >= 0:
                    c, q = c + 1, dest[q]
                clen[h] = c
            base = (pos == 1) & ~cl.region0 & ~cl.region2
            base[k] = False
            cand = base & (clen <= 2)
            if not cand.any():
                # every other chain is 3 long: take the third location of a 3-chain outside Region 2
                # and discharge that chain's second bundle instead (both chains are then 2 long)
                cand = (pos == 3) & ~cl.region2
            if cand.any():
                dd = np.hypot(cl.x - tx[k], cl.y - ty[k])
                dd[~cand] = np.inf
                j = int(np.argmin(dd))
                if pos[j] == 3:
                    q = int(np.flatnonzero(dest == j)[0])
                    dest[q], reason[q], snap[q] = -1, REP_MOVE, np.nan
                dest[k], reason[k], snap[k] = j, REP_MOVE, float(dd[j])
                n_once += 1
                if trace is not None: trace.append(('once', k, j))
                continue
        r2bad = np.flatnonzero(cl.region2 & (pos != 3))
        if len(r2bad):                                     # Region 2 must hold a third-cycle bundle
            j = int(r2bad[0])
            sec = (pos == 2) & ~cl.region2
            cand = sec & (dest < 0)
            if not cand.any():
                ok_dest = np.zeros(n, bool)
                ok_dest[sec] = dest[sec] >= 0
                ok_dest[ok_dest] = ~cl.region2[dest[ok_dest]]
                cand = ok_dest
            if cand.any():
                old = np.flatnonzero(dest == j)
                if len(old):                               # its current bundle loses this destination
                    q = int(old[0])
                    dest[q], reason[q], snap[q] = -1, REP_MOVE, np.nan
                dd = np.hypot(tx - cl.x[j], ty - cl.y[j])
                dd[~cand] = np.inf
                k = int(np.argmin(dd))
                dest[k], reason[k], snap[k] = j, REP_MOVE, float(dd[k])
                n_r2 += 1
                if trace is not None: trace.append(('r2', k, j))
                continue
        break
    else:
        raise RuntimeError("CPGA equilibrium repair did not converge")
    pred = np.full(n, -1)
    pred[dest[dest >= 0]] = np.flatnonzero(dest >= 0)
    fresh = pred < 0
    age = np.zeros(n, int)
    for h in np.flatnonzero(fresh):
        k, a = h, 1
        while k >= 0:
            age[k] = a
            k, a = dest[k], a + 1
    tdesign = snap_design(cl, g.u, g.d)
    design = np.where(fresh, tdesign, -1)
    return dict(dest=dest, reason=reason, snap_dist=snap, fresh=fresh, design=design, tdesign=tdesign,
                pred=pred, age=age, n_fallback=n_fb, n_r2_fill=n_fill, n_rep_chain=n_chain, n_rep_loop=n_loop,
                n_rep_once=n_once, n_rep_r2=n_r2, key=(dest.tobytes(), design.tobytes()))


def write_back(cl, g, dec):
    """Return a copy of g whose expressed genes hold the snapped values (spec Section 4.6).

    Moved bundles: (dr, dth) = exact displacement from location k to its destination (both quarter-core
    locations, so the canonical unfolded form).  Fresh locations: (u, d) = the snapped design's values.
    Everything else, and D_max, is left unchanged.
    """
    h = Genome(g.dr, g.dth, g.u, g.d, g.dmax)
    mv = dec["dest"] >= 0
    j = dec["dest"][mv]
    h.dr[mv] = cl.r[j] - cl.r[mv]
    h.dth[mv] = cl.th[j] - cl.th[mv]
    f = dec["fresh"]
    h.u[f] = cl.design_ud[dec["design"][f], 0]
    h.d[f] = cl.design_ud[dec["design"][f], 1]
    return h


def express(cl, g):
    """Decode g, write the snapped values back, and return the written-back genome with ``dec`` set.
    The decoded map of the written-back genome is the same as that of g (tested)."""
    h = g
    for n_pass in range(1, MAX_EXPRESS + 1):
        dec = decode(cl, h)
        h2 = write_back(cl, h, dec)
        dec2 = decode(cl, h2)
        h = h2
        if dec2["key"] == dec["key"]:
            break
    converged = dec2["key"] == dec["key"]
    if n_pass > 1:
        # an earlier pass may have written a move that a later repair discharged: put the original
        # (unexpressed) value back where that keeps the same map
        mv = dec2["dest"] >= 0
        fr = dec2["fresh"]
        hr = Genome(np.where(mv, h.dr, g.dr), np.where(mv, h.dth, g.dth), np.where(fr, h.u, g.u),
                    np.where(fr, h.d, g.d), h.dmax)
        dr_ = decode(cl, hr)
        if dr_["key"] == dec2["key"]:
            h, dec2 = hr, dr_
    dec2["n_pass"] = n_pass
    dec2["converged"] = bool(converged)
    h.dec = dec2
    return h


def phenotype(cl, g):
    """Equilibrium loading of an expressed genome as two (n_pos,) int arrays: batch (0 fresh, 1 once,
    2 twice) and extra (fresh design index where fresh, else the source location of the bundle)."""
    dec = g.dec
    extra = np.where(dec["fresh"], dec["design"], dec["pred"])
    return dec["age"] - 1, extra


def adjacent_once_pairs(cl, age):
    """Number of face-adjacent pairs of once-burned (age 2) bundles with both locations inside the
    periphery, for an equilibrium age map (n_pos,)."""
    o = (age == 2) & cl.interior
    return int(np.triu(cl.adj & o[:, None] & o[None, :]).sum())


# ---------------------------------------------------------------------------------------------
# Operators
# ---------------------------------------------------------------------------------------------
def blend(rng, ga, gb, freeze=True):
    """Blend crossover (spec Section 5.1): w ~ U(0, 1); child 1 = w a + (1 - w) b, child 2 =
    (1 - w) a + w b, on all four numbers of every gene and on D_max (unless frozen).  Children are
    not yet decoded.  Returns (child 1, child 2, w)."""
    w = rng.random()
    kids = []
    for p, q in ((w, 1 - w), (1 - w, w)):
        dm = ga.dmax if freeze else p * ga.dmax + q * gb.dmax
        kids.append(Genome(p * ga.dr + q * gb.dr, p * ga.dth + q * gb.dth, p * ga.u + q * gb.u,
                           p * ga.d + q * gb.d, dm))
    return kids[0], kids[1], w


def mutable_parts(cl, g, freeze=True):
    """Expressed parts of a decoded genome that mutation may change: ('move', k) for every bundle
    that is not force-discharged, ('fresh', k) for every fresh location, ('dmax', -1) if not frozen."""
    dec = g.dec
    parts = [("move", int(k)) for k in np.flatnonzero(dec["reason"] != FORCED)]
    if not cl.one_pickable:          # R9: with one pickable fresh type a fresh part cannot change the loading
        parts += [("fresh", int(k)) for k in np.flatnonzero(dec["fresh"])]
    if not freeze:
        parts.append(("dmax", -1))
    return parts


def mutate(cl, rng, g, freeze=True):
    """Mutate one randomly chosen expressed part of decoded genome g (spec Section 5.2); values are
    clipped to their bounds.  Returns (new undecoded Genome, (kind, location))."""
    parts = mutable_parts(cl, g, freeze)
    kind, k = parts[int(rng.integers(len(parts)))]
    h = Genome(g.dr, g.dth, g.u, g.d, g.dmax)
    U_B, D_B = cl.u_b, cl.d_b
    if kind == "move":
        h.dr[k] = np.clip(h.dr[k] + rng.normal(0, cl.sig_dr), *DR_B)
        h.dth[k] = np.clip(h.dth[k] + rng.normal(0, cl.sig_dth), *DTH_B)
    elif kind == "fresh":
        h.u[k] = np.clip(h.u[k] + rng.normal(0, cl.sig_fresh * (U_B[1] - U_B[0])), *U_B)
        h.d[k] = np.clip(h.d[k] + rng.normal(0, cl.sig_fresh * (D_B[1] - D_B[0])), *D_B)
    else:
        h.dmax = float(np.clip(h.dmax + rng.normal(0, cl.sig_dmax), *DMAX_B))
    return h, (kind, k)


def _step(cl, rng, g, kind, k):
    """One never-silent mutation draw on part (kind, k) of decoded genome g: a Gaussian move or D_max
    step as in mutate, or, for a fresh location, the nearest other fresh design.  Returns a Genome."""
    h = Genome(g.dr, g.dth, g.u, g.d, g.dmax)
    if kind == "move":
        h.dr[k] = np.clip(h.dr[k] + rng.normal(0, cl.sig_dr), *DR_B)
        h.dth[k] = np.clip(h.dth[k] + rng.normal(0, cl.sig_dth), *DTH_B)
    elif kind == "fresh":
        # R10: the nearest fresh type whose two values differ from the current type's, by the squared
        # scaled distance, ties to the cheaper, then the earlier in data-file order (with two types, as on
        # the default problem, there is one candidate, so the distance decides nothing)
        cur = g.dec["design"][k]
        su, sd = _scaled(cl, cl.design_ud[:, 0], 0), _scaled(cl, cl.design_ud[:, 1], 1)
        dd = (su - su[cur]) ** 2 + (sd - sd[cur]) ** 2
        dd[(cl.design_ud == cl.design_ud[cur]).all(axis=1)] = np.inf
        h.u[k], h.d[k] = cl.design_ud[int(cl.pref[np.argmin(dd[cl.pref])])]
    else:
        h.dmax = float(np.clip(h.dmax + rng.normal(0, cl.sig_dmax), *DMAX_B))
    return h


def mutate_never_silent(cl, rng, g, freeze=True):
    """Never-silent mutation (spec Section 5.2, revision 3): pick one expressed part of decoded genome
    g at random and redraw its step until the decoded loading differs from g's, up to MUT_DRAWS draws
    per part; if a part cannot change the loading, try another part, up to MUT_PARTS parts.  A fresh
    part switches to the nearest other design, so it changes the loading at its first draw.
    Returns (expressed Genome, (kind, location, draws)); the loading is unchanged only if every try failed."""
    parts = mutable_parts(cl, g, freeze)
    order = rng.permutation(len(parts))[:cl.mut_parts]
    draws = 0
    for i in order:
        kind, k = parts[int(i)]
        for _ in range(1 if kind == "fresh" else cl.mut_draws):
            draws += 1
            e = express(cl, _step(cl, rng, g, kind, k))
            if e.dec["key"] != g.dec["key"]:
                return e, (kind, k, draws)
    return e, (kind, k, draws)


# ---------------------------------------------------------------------------------------------
# Equilibrium evaluation
# ---------------------------------------------------------------------------------------------
def evaluate_population(cl, genomes, n_cycles=N_CYCLES, keep_loadings=False, fitness=None):
    """Evaluate expressed genomes over n_cycles cycles, the whole population per cycle in one batch.

    Cycle 1 is the reference pattern (depleted once in CLayout).  In each later cycle every location
    takes the bundle its map sends to it; a location with no incoming bundle, or whose incoming
    bundle has already been in the core 3 cycles (possible only while reference-state bundles are
    still in the core), takes a fresh bundle of its gene's nearest design.  Fitness uses the last
    cycle (reference GA fitness_terms).  Returns one dict per genome with the reference GA's result
    keys plus the CPGA diagnostics (n_forced, n_offcore, n_poor, n_rep_chain, n_rep_loop, n_fallback,
    mean_snap, n_adj_once, n_trans_fresh, n_old) and, if keep_loadings, the per-cycle loadings.
    fitness (optional, default None = the reference GA's fitness_terms): a callable fitness(m, r) with
    the same return keys; any further (P,) arrays it returns are copied into each result as floats
    (as in reference_ga.evaluate_population).  Each result also carries n_fresh_by_type.
    """
    m = cl.m
    P = len(genomes)
    if n_cycles < 2:
        raise ValueError("the CPGA needs n_cycles >= 2 (cycle 1 is the reference pattern)")
    decs = [g.dec for g in genomes]
    pred = np.array([d["pred"] for d in decs])
    tdes = cl.menu[np.array([d["tdesign"] for d in decs])]      # fresh-type index -> type index of m
    T = np.repeat(cl.ref_type[None], P, 0)
    E = np.repeat(cl.ref_E_eoc[None], P, 0)
    N = np.repeat(cl.ref_age[None], P, 0)
    E_boc = np.repeat(cl.ref_E0[None], P, 0)
    hist = dict(L=[[cl.ref_res["L_efpd"]] * P], pbpr=[[cl.ref_res["pbpr"]] * P], sdm=[[cl.ref_res["sdm"]] * P],
                nf=[[cl.ref_res["n_fresh"]] * P])
    loads = [[] for _ in range(P)]
    n_trans = np.zeros(P, int)
    n_old = np.zeros(P, int)          # bundles that would exceed 3 cycles (transient only)
    boc_prev = None
    rows = np.arange(P)[:, None]
    for cyc in range(1, n_cycles):
        src = np.where(pred >= 0, pred, 0)
        old = (pred >= 0) & (N[rows, src] >= 3)
        ok = (pred >= 0) & ~old
        n_old += old.sum(1)
        T0 = np.where(ok, T[rows, src], tdes)
        E0 = np.where(ok, E[rows, src], 0.0)
        N0 = np.where(ok, N[rows, src] + 1, 1)
        FR = ~ok
        n_trans += (FR & (pred >= 0)).sum(1)
        r = m.evaluate_loading(T0, E0, fresh=FR)
        boc_prev, E_boc = E_boc, E0
        T, E, N = T0, r["E_target"], N0
        hist["L"].append(r["L_efpd"].tolist())
        hist["pbpr"].append(r["pbpr"].tolist())
        hist["sdm"].append(r["sdm"].tolist())
        hist["nf"].append(FR.sum(1).tolist())
        if keep_loadings:
            for i in range(P):
                loads[i].append(dict(age=N0[i].copy(), type=T0[i].copy(), E0=E0[i].copy(), E_eoc=E[i].copy(),
                                     fresh=FR[i].copy()))
    ft = (fitness or R.fitness_terms)(m, r)
    keys = ["F", "F_raw", "f_k", "f_pbpr", "f_sdm", "f_eoc", "f_cost"]
    keys += [k for k in ft if k not in keys and k != "pbpr_states"]
    out = []
    for i, dec in enumerate(decs):
        d = {k: float(ft[k][i]) for k in keys}
        d["F_sel"] = max(d["F"], F_FLOOR)
        age = N[i]
        fr = age == 1
        rs = dec["reason"]
        d.update(pbpr=float(r["pbpr"][i]), sdm=float(r["sdm"][i]), L_efpd=float(r["L_efpd"][i]),
                 cost=float(r["cost"][i]), n_fresh=int(fr.sum()), n_once=int((age == 2).sum()),
                 n_twice=int((age == 3).sum()), n_A=int((fr & (T[i] == 0)).sum()), n_B=int((fr & (T[i] == 1)).sum()),
                 n_fresh_by_type=np.bincount(T[i][fr], minlength=len(m.types))[cl.menu].tolist(),
                 resid_max=float(np.abs(E_boc[i] - boc_prev[i]).max()) if n_cycles > 2 else float("nan"),
                 resid_mean=float(np.abs(E_boc[i] - boc_prev[i]).mean()) if n_cycles > 2 else float("nan"),
                 cyc_L_efpd=[h[i] for h in hist["L"]], cyc_pbpr=[h[i] for h in hist["pbpr"]],
                 cyc_sdm=[h[i] for h in hist["sdm"]], cyc_n_fresh=[h[i] for h in hist["nf"]],
                 n_forced=int((rs == FORCED).sum()), n_offcore=int((rs == OFFCORE).sum()),
                 n_poor=int((rs == POOR).sum()), n_rep_chain=dec["n_rep_chain"], n_rep_loop=dec["n_rep_loop"],
                 n_r2_fill=dec["n_r2_fill"], n_rep_once=dec["n_rep_once"], n_rep_r2=dec["n_rep_r2"], n_pass=dec.get("n_pass", 1), converged=dec.get("converged", True),
                 n_fallback=dec["n_fallback"],
                 mean_snap=float(np.nanmean(dec["snap_dist"][dec["dest"] >= 0])) if (dec["dest"] >= 0).any() else float("nan"),
                 n_adj_once=adjacent_once_pairs(cl, age), n_trans_fresh=int(n_trans[i]), n_old=int(n_old[i]),
                 map_age_match=bool(np.array_equal(age, dec["age"])),
                 pbpr_states=ft["pbpr_states"][i].tolist(), keff_rod=r["keff_rod"][i].tolist())
        if keep_loadings:
            d["loadings"] = loads[i]
        out.append(d)
    return out


class Evaluator:
    """Evaluates expressed genomes with a cache keyed by phenotype (decoded map and fresh designs), so
    genomes that differ only in unexpressed genes share one evaluation; n_eval counts the distinct
    phenotypes evaluated."""

    def __init__(self, cl, n_cycles=N_CYCLES, fitness=None):
        """Store the layout, the cycle count and the fitness (None = the reference GA's
        fitness_terms); start an empty cache."""
        self.cl, self.n_cycles, self.cache, self.n_eval = cl, n_cycles, {}, 0
        self.fitness = fitness

    def __call__(self, genomes):
        """Return the result dicts for genomes, evaluating the new phenotypes in one batch."""
        keys = [g.dec["key"] for g in genomes]
        new, seen = [], set()
        for g, k in zip(genomes, keys):
            if k not in self.cache and k not in seen:
                new.append(g)
                seen.add(k)
        if new:
            for g, res in zip(new, evaluate_population(self.cl, new, self.n_cycles, fitness=self.fitness)):
                self.cache[g.dec["key"]] = res
            self.n_eval += len(new)
        return [self.cache[k] for k in keys]


# ---------------------------------------------------------------------------------------------
# The GA
# ---------------------------------------------------------------------------------------------
def run(seed=0, pop_size=POP_SIZE, n_gen=N_GEN, p_cross=P_CROSS, p_mut=P_MUT, n_hof=N_HOF,
        n_cycles=N_CYCLES, model=None, verbose=False, dmax=DMAX_FROZEN, freeze=True, hook=None, cl=None,
        mutation="never_silent"):
    """Run the CPGA.  Returns a dict with best (genome, result), hof, history, n_eval, time_s.

    The generation loop is the reference GA's: one elite kept unchanged; roulette-selected parents
    (weights max(F, F_FLOOR)); blend crossover with probability p_cross, else copies; each child
    decoded and written back, then mutated with probability p_mut (one expressed part) and decoded
    and written back again.  mutation: "never_silent" (default; the step is redrawn until the loading
    changes) or "gaussian" (one Gaussian step, as in revisions 1 and 2 of the spec).  dmax / freeze: D_max value and freeze flag.  hook (optional): called
    after each generation as hook(gen, parents, parent_results, children, child_results, lineage),
    lineage[i] = (parent a, parent b or None, crossed, mutation (kind, location) or None); it draws
    no random numbers.  history per generation: best_F, mean_F, n_feasible, the best design's pbpr,
    sdm, L_efpd, cost, n_fresh, D_max (best_dmax), population mean n_fresh, n_eval so far, and
    diagnostic means (mean_dmax is the population mean D_max).
    """
    if mutation not in MUTATIONS:
        raise ValueError(f"mutation must be one of {MUTATIONS}")
    t0 = time.perf_counter()
    if cl is None:
        cl = CLayout(model if model is not None else ToyBWR())
    rng = np.random.default_rng(seed)
    ev = Evaluator(cl, n_cycles)
    pop = [express(cl, random_genome(cl, rng, dmax, freeze)) for _ in range(pop_size)]
    res = ev(pop)
    hof, history = {}, []

    def update(pop, res):
        """Update the hall of fame (keyed by phenotype) and the history with one generation."""
        for g, r in zip(pop, res):
            hof[g.dec["key"]] = (g, r)
        for k in sorted(hof, key=lambda k: -hof[k][1]["F"])[n_hof:]:
            del hof[k]
        F = np.array([r["F"] for r in res])
        i = int(np.argmax(F))
        b = res[i]
        history.append(dict(
            best_F=float(F[i]), mean_F=float(F.mean()),
            n_feasible=int(sum(r["f_pbpr"] == 0 and r["f_sdm"] == 0 and r["f_k"] < 1e-3 for r in res)),
            pbpr=b["pbpr"], sdm=b["sdm"], L_efpd=b["L_efpd"], cost=b["cost"], n_fresh=b["n_fresh"],
            mean_n_fresh=float(np.mean([r["n_fresh"] for r in res])), n_eval=ev.n_eval,
            mean_snap=float(np.nanmean([r["mean_snap"] for r in res])),
            mean_offcore=float(np.mean([r["n_offcore"] for r in res])),
            mean_poor=float(np.mean([r["n_poor"] for r in res])),
            mean_rep=float(np.mean([r["n_rep_chain"] + r["n_rep_loop"] for r in res])),
            mean_dmax=float(np.mean([g.dmax for g in pop])), best_dmax=float(pop[i].dmax)))
        if verbose:
            h = history[-1]
            print(f"gen {len(history) - 1:3d}  best F {h['best_F']:9.4f}  mean F {h['mean_F']:9.3f}  "
                  f"EFPD {h['L_efpd']:6.1f}  fresh {h['n_fresh']}", flush=True)

    update(pop, res)
    for gen in range(n_gen):
        F = np.array([r["F"] for r in res])
        w = np.array([r["F_sel"] for r in res])
        elite = int(np.argmax(F))
        new = [pop[elite]]
        lineage = [(elite, None, False, None)]
        while len(new) < pop_size:
            a, b = rng.choice(pop_size, 2, p=w / w.sum())
            crossed = rng.random() < p_cross
            if crossed:
                c1, c2, _ = blend(rng, pop[a], pop[b], freeze)
                kids = (express(cl, c1), express(cl, c2))
            else:
                kids = (pop[a].copy(), pop[b].copy())
            for kid, (pa, pb) in zip(kids, ((a, b), (b, a))):
                mv = None
                if rng.random() < p_mut:
                    if mutation == "never_silent":
                        kid, mv = mutate_never_silent(cl, rng, kid, freeze)
                        mv = mv[:2]
                    else:
                        kid, mv = mutate(cl, rng, kid, freeze)
                        kid = express(cl, kid)
                if len(new) < pop_size:
                    new.append(kid)
                    lineage.append((int(pa), int(pb) if crossed else None, bool(crossed), mv))
        old_pop, old_res = pop, res
        pop = new
        res = ev(pop)
        update(pop, res)
        if hook is not None:
            hook(gen + 1, old_pop, old_res, pop, res, lineage)
    hof_list = sorted(hof.values(), key=lambda gr: -gr[1]["F"])
    return dict(best=hof_list[0], hof=hof_list, history=history, n_eval=ev.n_eval,
                time_s=time.perf_counter() - t0, clayout=cl, seed=seed, dmax=dmax, freeze=freeze,
                mutation=mutation)
