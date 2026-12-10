"""Reference (baseline) genetic algorithm after Mueterthies et al. on the toy BWR model.

This module copies the loading-pattern GA of Mueterthies et al. (Nucl. Technol. 2026) as the
proposal docs/reference-optimizer/proposal.md adapts it to the 240-bundle toy core:

* Regions on the quarter core: Region 2 = the peripheral positions that hold twice-burned fuel in
  the data file's reference pattern; a 4 x 4 block at the core centre holds the reference pattern's
  fresh / once-burned checkerboard (Region 0 = fresh, Region 1 = once-burned); every other
  position is Region 3 (any batch).
* Genome (four parts): Region 3 batch genes (0 fresh, 1 once, 2 twice); fresh-type genes (one per
  fresh position in scan order, padded to the largest possible number of fresh positions); a
  once-burned and a twice-burned shuffle permutation, each padded to the largest supply possible.
  Labels larger than the cycle's supply are skipped when decoding.
* Fixed batch map: the decoder repairs each genome's batch map once, against the genome's own
  equilibrium counts, and uses that map in every cycle.  In equilibrium the once-burned supply is
  the map's own fresh count and the twice-burned supply its own once-burned count, so the map must
  have once <= fresh and twice <= once (which, with the 12 twice-burned Region 2 positions, also
  gives at least 12 once-burned).  Only Region 3 positions change, last in scan order first (see
  ``fixed_batch_map`` for the exact order).  Such a map never needs more than 24 once- or
  twice-burned bundles, so cycle 1 fits the data-file inventory with no adjustment.
* Equilibrium decoding: cycle 1 loads from the data-file inventory (once- and twice-burned
  candidates ordered by candidate number); each cycle is depleted to the 620 EFPD target and the
  EOC exposures at the target are carried forward (fresh -> once-burned supply, once -> twice-burned
  supply, both in raster order; twice-burned bundles and unpicked bundles are discharged).  The same
  genome and map are applied for N_CYCLES cycles.
* Exposure under-relaxation (Yarsky and Bielen, Trans. Am. Nucl. Soc. 120, 847 (2019)), off by
  default: the EOC exposures carried into cycle n+1 are the label-wise average of the EOC exposures
  of cycles 2..n (cycle 1, the inventory start, is left out) instead of cycle n's.
* Fitness on the last cycle only:
      F = -100 f_k - 160 f_pbpr - 160 f_sdm + 1 f_eoc - 0.2 f_cost + F0
  with a small positive floor for selection.
* GA: fitness-proportional (roulette) selection, region crossover on one control cell with
  duplicate-label swap plus two-point crossover on the fresh-type genes, one of six mutation moves,
  generational replacement with one elite, and a hall of fame.  The crossover regions are the
  model's control cells, ``m.cell`` / ``m.n_cells``, as decision #18 defines them: cells centred on
  the core centre, so a quarter-core cell holds 1 node (the centre cell), 2 nodes (a cell on a
  symmetry plane) or 4 nodes; every cell is a region, bladed or not.  ``m.cell_bladed`` marks the
  cells that have a blade; the GA does not use it.

Scan order = raster (row-major) order of the quarter-core nodes, which is the order of
``ToyBWR.nodes``.  Batch codes: 0 fresh, 1 once-burned, 2 twice-burned.
"""
import time

import numpy as np

from .bwr_toy import ToyBWR

# ---------------------------------------------------------------------------------------------
# Settings fixed by the proposal and Pete's decisions
# ---------------------------------------------------------------------------------------------
W_K, W_PBPR, W_SDM, W_EOC, W_COST = 100.0, 160.0, 160.0, 1.0, 0.2
PBPR_REF = 1.0              # PBPR reference (peak bundle power / 9.0 MWt)
COST_REF = 28.8             # M$ per quarter core: fresh cost of the data file's reference pattern
TARGET_EFPD = 620.0         # cycle-length normalization (toy model's target)
F0 = 800.0                  # offset that keeps F positive for nearly all genomes (calcs/choose_f0.py)
F_FLOOR = 1e-3              # selection weight of a genome with F <= F_FLOOR
N_CYCLES = 8
POP_SIZE, N_GEN, P_CROSS, P_MUT, N_HOF = 75, 75, 0.8, 0.2, 5
RELAX = False               # exposure under-relaxation option (off by default)
CENTRE = 4                  # side of the central checkerboard block (node rows / columns 0..3)


# ---------------------------------------------------------------------------------------------
# Regions and genome layout
# ---------------------------------------------------------------------------------------------
class Layout:
    """Regions, padding lengths and the cycle-1 inventory for one toy core.

    Attributes: region (n_pos,) region number 0-3; fixed (n_pos,) batch of Regions 0-2 (-1 in
    Region 3); r3 (n_r3,) Region 3 positions in scan order; Lf, L1, L2 padded lengths of the
    fresh-type genes and the once- and twice-burned permutations; once0 / twice0 the cycle-1
    supplies (dicts of type, E, id arrays ordered by candidate number); cells (n_pos,) control cell;
    fresh_types (names a fresh-type gene may take, in gene-value order), fresh_idx (their indices into
    m.types) and n_types (their number: a fresh-type gene is an integer in [0, n_types)).
    """

    def __init__(self, m, checkerboard=True, twice_burned_periphery=True, region_model=None, fresh_types=None):
        """Build the layout for ToyBWR ``m`` from a reference pattern and the node grid.

        checkerboard / twice_burned_periphery (optional, default True, the module's behaviour): with
        False, the central 4 x 4 block (Regions 0 and 1) or the twice-burned periphery (Region 2) joins
        Region 3 (gatool heuristic switches).
        region_model (optional, default m): the model whose reference pattern gives the regions.  gatool
        passes the default model when ``m`` has a fresh-type selection (toybwr 2.1.0), which has no
        reference pattern of its own.
        fresh_types (optional, default every type of m, the module's behaviour): the fuel types a
        fresh-type gene names, in this order (gatool: the fresh types of the problem in data-file order).
        Raises ValueError if the region model has no reference pattern, the target lies outside m's
        depletion states, a region rule fails, or fresh_types is empty or names a type not in m.types."""
        self.m = m
        n = m.n_pos
        rm = m if region_model is None else region_model
        if rm.reference_pattern is None:
            raise ValueError("the data file has no reference_pattern; the regions are taken from it")
        if not (0 < m.target_E <= m.n_steps * m.dE):
            raise ValueError(f"the target exposure {m.target_E:.2f} GWd/t must lie within the depletion states "
                             f"(0, {m.n_steps * m.dE:.2f}] GWd/t")
        ref_batch = rm.cand_batch[rm.reference_pattern]
        region = np.full(n, 3)
        if twice_burned_periphery:
            region[ref_batch == "twice"] = 2
        centre = (m.nodes[:, 0] < CENTRE) & (m.nodes[:, 1] < CENTRE)
        if checkerboard:
            if np.any(centre & (region == 2)):
                raise ValueError("the central block overlaps the twice-burned periphery")
            region[centre & (ref_batch == "fresh")] = 0
            region[centre & (ref_batch == "once")] = 1
            if (region == 0).sum() + (region == 1).sum() != CENTRE * CENTRE:
                raise ValueError("the reference pattern's centre block is not a fresh/once checkerboard")
        self.checkerboard, self.twice_burned_periphery = bool(checkerboard), bool(twice_burned_periphery)
        self.region = region
        self.fixed = np.where(region < 3, region, -1)
        self.r3 = np.flatnonzero(region == 3)
        self.n_r = np.bincount(region, minlength=4)
        once_ids = np.flatnonzero(m.cand_batch == "once")      # ordered by candidate number
        twice_ids = np.flatnonzero(m.cand_batch == "twice")
        self.once0 = dict(type=m.cand_type[once_ids], E=m.cand_E0[once_ids].astype(float), id=once_ids.copy())
        self.twice0 = dict(type=m.cand_type[twice_ids], E=m.cand_E0[twice_ids].astype(float), id=twice_ids.copy())
        # largest possible counts: Region 1 never turns fresh, Region 0 never turns burned
        self.Lf = n - self.n_r[1]
        self.L1 = max(len(once_ids), n - self.n_r[1])
        self.L2 = max(len(twice_ids), n - self.n_r[0])
        self.L = {0: self.Lf, 1: self.L1, 2: self.L2}
        self.cap1, self.cap2 = len(once_ids), len(twice_ids)     # cycle-1 supplies (fixed_batch_map rule 3)
        self.cells = m.cell
        self.fresh_types = list(m.types if fresh_types is None else fresh_types)
        if not self.fresh_types or any(t not in m.types for t in self.fresh_types):
            raise ValueError(f"fresh types {self.fresh_types} must be a non-empty list of types of the model {m.types}")
        self.fresh_idx = np.array([m.types.index(t) for t in self.fresh_types])   # gene value -> index in m.types
        self.n_types = len(self.fresh_types)


class Genome:
    """One loading-pattern genome: batch3 (n_r3,), ftype (Lf,), perm1 (L1,), perm2 (L2,) int arrays."""

    __slots__ = ("batch3", "ftype", "perm1", "perm2")

    def __init__(self, batch3, ftype, perm1, perm2):
        """Store the four gene parts as int arrays (copies)."""
        self.batch3 = np.array(batch3, int)
        self.ftype = np.array(ftype, int)
        self.perm1 = np.array(perm1, int)
        self.perm2 = np.array(perm2, int)

    def key(self):
        """Hashable key of the genome (used for the evaluation cache and the hall of fame)."""
        return (self.batch3.tobytes(), self.ftype.tobytes(), self.perm1.tobytes(), self.perm2.tobytes())

    def copy(self):
        """Return an independent copy."""
        return Genome(self.batch3, self.ftype, self.perm1, self.perm2)

    def as_dict(self):
        """Return the genome as a dict of plain lists (for JSON output)."""
        return dict(batch3=self.batch3.tolist(), ftype=self.ftype.tolist(), perm1=self.perm1.tolist(),
                    perm2=self.perm2.tolist())


def random_genome(lay, rng):
    """Draw a random genome: uniform batch genes and types, random permutations."""
    return Genome(rng.integers(0, 3, len(lay.r3)), rng.integers(0, lay.n_types, lay.Lf),
                  rng.permutation(lay.L1), rng.permutation(lay.L2))


def nominal_batch(lay, g):
    """Batch per position (n_pos,) that the genome asks for, before any supply repair."""
    b = lay.fixed.copy()
    b[lay.r3] = g.batch3
    return b


def is_valid(lay, g):
    """True if the genome has the right lengths, gene ranges and valid permutations."""
    return (g.batch3.shape == (len(lay.r3),) and g.ftype.shape == (lay.Lf,)
            and np.all((g.batch3 >= 0) & (g.batch3 <= 2)) and np.all((g.ftype >= 0) & (g.ftype < lay.n_types))
            and np.array_equal(np.sort(g.perm1), np.arange(lay.L1))
            and np.array_equal(np.sort(g.perm2), np.arange(lay.L2)))


# ---------------------------------------------------------------------------------------------
# Position view: genes attached to core positions (used by crossover and mutation moves 4-6)
# ---------------------------------------------------------------------------------------------
def to_pv(lay, g):
    """Genome -> position view (batch (n_pos,), val (n_pos,), tails {0,1,2: list}).

    The i-th position of a batch in scan order carries the i-th gene of that batch's part
    (fresh type, once label or twice label); the unused genes form the tail of each part.
    """
    b = nominal_batch(lay, g)
    val = np.zeros(lay.m.n_pos, int)
    parts = {0: g.ftype, 1: g.perm1, 2: g.perm2}
    tails = {}
    for c, arr in parts.items():
        pos = np.flatnonzero(b == c)
        val[pos] = arr[:len(pos)]
        tails[c] = list(arr[len(pos):])
    return b, val, tails


def from_pv(lay, b, val, tails):
    """Position view -> Genome (inverse of ``to_pv``)."""
    parts = {}
    for c in (0, 1, 2):
        pos = np.flatnonzero(b == c)
        parts[c] = np.concatenate([val[pos], np.array(tails[c], int)]).astype(int)
    return Genome(b[lay.r3], parts[0], parts[1], parts[2])


def _pv_change_batch(b, val, tails, k, c):
    """Change position k to batch c in a position view, in place.

    The gene that k carried goes to the front of its old batch's tail, and k takes the first gene
    of batch c's tail, so every part keeps its length and stays a valid permutation.
    """
    a = b[k]
    if a == c:
        return
    tails[a].insert(0, int(val[k]))
    b[k] = c
    val[k] = tails[c].pop(0)


def _pv_set_label(b, val, tails, k, label):
    """Put shuffle label ``label`` at position k (batch 1 or 2) and move the label it replaces to
    wherever ``label`` was before (another position of the same batch or the tail), in place."""
    c = b[k]
    old = int(val[k])
    if old == label:
        return
    same = np.flatnonzero((b == c) & (val == label))
    if len(same):
        val[same[0]] = old
    else:
        tails[c][tails[c].index(label)] = old
    val[k] = label


# ---------------------------------------------------------------------------------------------
# Decoder
# ---------------------------------------------------------------------------------------------
def fixed_batch_map(lay, g):
    """Repair the genome's batch map once against its own equilibrium counts.

    With nf, n1, n2 the map's fresh, once- and twice-burned counts, the map must have n2 <= n1
    (twice-burned supply = own once count) and n1 <= nf (once-burned supply = own fresh count).
    Because Region 2 always holds 12 twice-burned bundles, n2 <= n1 also gives n1 >= 12.
    Repair order, one position at a time, until neither rule is broken:
      1. if n2 > n1: the last Region 3 twice-burned position in scan order becomes once-burned;
         if Region 3 has no twice-burned position, the last Region 3 fresh position becomes
         once-burned instead;
      2. else if n1 > nf: the last Region 3 once-burned position in scan order becomes fresh;
      3. else if n1 or n2 exceeds the cycle-1 supply (lay.cap1, lay.cap2): the last Region 3
         once-burned position becomes fresh, or the last Region 3 twice-burned one once-burned.
         Rule 3 never fires with the twice-burned periphery on (the counts above cap n1 and n2 at
         the supply); it keeps cycle 1 loadable when a gatool heuristic switch removes Region 2.
    Regions 0-2 never change.  Returns (batch map (n_pos,), number of single-position changes).
    """
    b = nominal_batch(lay, g)
    r3 = lay.r3
    cap1, cap2 = getattr(lay, "cap1", None), getattr(lay, "cap2", None)
    changes = 0
    while True:
        n = np.bincount(b, minlength=3)
        if n[2] > n[1]:
            src = r3[b[r3] == 2]
            if not len(src):
                src = r3[b[r3] == 0]
            b[src[-1]] = 1
        elif n[1] > n[0]:
            b[r3[b[r3] == 1][-1]] = 0
        elif cap1 is not None and n[1] > cap1:
            b[r3[b[r3] == 1][-1]] = 0
        elif cap2 is not None and n[2] > cap2:
            b[r3[b[r3] == 2][-1]] = 1
        else:
            return b, changes
        changes += 1


def decode_cycle(lay, g, once, twice, b=None):
    """Decode genome g into one cycle's loading, given the once- and twice-burned supplies.

    once, twice: dicts with arrays type, E, id ordered by supply label (label = index).
    b: the genome's fixed batch map (computed with ``fixed_batch_map`` if None).
    Raises RuntimeError if the map needs more once- or twice-burned bundles than the supply (this
    cannot happen for a fixed map in cycle 1 or in later cycles; the check guards the rule).
    Returns a dict: batch (n_pos,), type (n_pos,), E0 (n_pos,), id (n_pos,) (-1 for fresh bundles,
    which the caller numbers), label (n_pos,) supply label used (-1 for fresh), n_repair.
    """
    n_rep = 0
    if b is None:
        b, n_rep = fixed_batch_map(lay, g)
    n = lay.m.n_pos
    typ = np.zeros(n, int)
    E0 = np.zeros(n)
    ids = np.full(n, -1)
    lab = np.full(n, -1)
    fpos = np.flatnonzero(b == 0)
    typ[fpos] = lay.fresh_idx[g.ftype[:len(fpos)]]       # the identity with the default fresh_types
    for c, perm, sup in ((1, g.perm1, once), (2, g.perm2, twice)):
        pos = np.flatnonzero(b == c)
        if len(pos) > len(sup["id"]):
            raise RuntimeError(f"batch {c} needs {len(pos)} bundles but the supply has {len(sup['id'])}")
        valid = perm[perm < len(sup["id"])][:len(pos)]   # labels above the supply are skipped
        typ[pos] = sup["type"][valid]
        E0[pos] = sup["E"][valid]
        ids[pos] = sup["id"][valid]
        lab[pos] = valid
    return dict(batch=b.copy(), type=typ, E0=E0, id=ids, label=lab, n_repair=n_rep)


# ---------------------------------------------------------------------------------------------
# Fitness
# ---------------------------------------------------------------------------------------------
def fitness_terms(m, r):
    """Fitness terms from one cycle's evaluate_loading result r (arrays over the population).

    f_k:    mean over the states up to the target of |1 - rodded k-eff|;
    f_pbpr: mean over the same states of max(0, PBPR_state / PBPR_REF - 1);
    f_sdm:  max(0, SDM_min - SDM) / SDM_min at BOC;
    f_eoc:  cycle length (EFPD) / 620;
    f_cost: fresh-fuel cost of the cycle / 28.8 M$.
    Returns a dict of the terms plus F_raw (without F0), F (with F0) and pbpr_states.
    """
    nl = r["n_lim"]
    f_k = np.abs(1.0 - r["keff_rod"][:, :nl]).mean(axis=1)
    pbpr_states = r["rpf_states"].max(axis=2) * m.p_assy / m.lim["bundle_power_limit_MWt"]
    f_pbpr = np.maximum(0.0, pbpr_states[:, :nl] / PBPR_REF - 1.0).mean(axis=1)
    sdm_min = m.lim["SDM_min"]
    f_sdm = np.maximum(0.0, sdm_min - r["sdm"]) / sdm_min
    f_eoc = r["L_efpd"] / TARGET_EFPD
    f_cost = r["cost"] / COST_REF
    F_raw = -W_K * f_k - W_PBPR * f_pbpr - W_SDM * f_sdm + W_EOC * f_eoc - W_COST * f_cost
    return dict(f_k=f_k, f_pbpr=f_pbpr, f_sdm=f_sdm, f_eoc=f_eoc, f_cost=f_cost, F_raw=F_raw, F=F_raw + F0,
                pbpr_states=pbpr_states)


# ---------------------------------------------------------------------------------------------
# Equilibrium evaluation
# ---------------------------------------------------------------------------------------------
def evaluate_population(lay, genomes, n_cycles=N_CYCLES, keep_loadings=False, relax=RELAX, fitness=None):
    """Evaluate genomes over n_cycles equilibrium cycles, the whole population per cycle in one batch.

    fitness (optional, default None = this module's ``fitness_terms``): a callable fitness(m, r) with
    the same return keys as ``fitness_terms``; any further (P,) arrays it returns (for example the
    AFGA's F_ref and safety parts, ssga/afga.py) are copied into each result dict as floats.

    Each genome's batch map is repaired once (``fixed_batch_map``) and used in every cycle.
    Cycle 1 loads from the data-file inventory; each cycle is depleted to the target and its EOC
    exposures at the target are carried forward.  With relax=True the exposures carried into cycle
    n+1 (n >= 2) are instead the label-wise average of the EOC exposures of cycles 2..n (the
    carry out of cycle 1 is cycle 1's own).  Fitness uses the last cycle only.
    Returns a list (one per genome) of dicts with scalar results: F, F_raw, the five terms, pbpr
    (worst state up to the target), sdm, L_efpd, cost, n_fresh / n_once / n_twice and n_A / n_B
    fresh of the last cycle, n_fresh_by_type (last-cycle fresh count per entry of lay.fresh_types),
    n_repair (positions changed when the map was repaired), relax, resid_max and resid_mean (BOC
    exposure change between the last two cycles, GWd/t), per-cycle lists cyc_L_efpd, cyc_pbpr,
    cyc_sdm, cyc_n_fresh, and (if keep_loadings) the decoded loadings, each with E_eoc (this cycle's EOC exposures at the target) and E_carry (the exposures carried on,
    by position; equal to E_eoc where carried unless relax is on).
    """
    m = lay.m
    P = len(genomes)
    maps = [fixed_batch_map(lay, g) for g in genomes]
    once = [lay.once0] * P
    twice = [lay.twice0] * P
    sums = [None] * P                      # running sums of carried EOC exposures (relaxation)
    next_id = m.n_cand
    hist = [dict(L=[], pbpr=[], sdm=[], nf=[], loads=[]) for _ in range(P)]
    boc_prev = boc = None
    for cyc in range(n_cycles):
        loads = [decode_cycle(lay, g, once[i], twice[i], b=maps[i][0]) for i, g in enumerate(genomes)]
        for ld in loads:                                    # number the new fresh bundles
            f = ld["batch"] == 0
            ld["id"][f] = np.arange(next_id, next_id + f.sum())
            next_id += f.sum()
        T = np.array([ld["type"] for ld in loads])
        E0 = np.array([ld["E0"] for ld in loads])
        FR = np.array([ld["batch"] == 0 for ld in loads])
        r = m.evaluate_loading(T, E0, fresh=FR)
        Eeoc = r["E_target"]
        boc_prev, boc = boc, E0
        new_once, new_twice = [], []
        for i, ld in enumerate(loads):
            Ecar = Eeoc[i].copy()
            if relax and cyc >= 1:                           # average over cycles 2..n, label-wise
                sums[i] = Eeoc[i].copy() if sums[i] is None else sums[i] + Eeoc[i]
                Ecar = sums[i] / cyc
            for c, lst in ((0, new_once), (1, new_twice)):
                pos = np.flatnonzero(ld["batch"] == c)       # raster order = supply label order
                lst.append(dict(type=ld["type"][pos], E=Ecar[pos], id=ld["id"][pos]))
            h = hist[i]
            h["L"].append(float(r["L_efpd"][i]))
            h["pbpr"].append(float(r["pbpr"][i]))
            h["sdm"].append(float(r["sdm"][i]))
            h["nf"].append(int(FR[i].sum()))
            if keep_loadings:
                h["loads"].append(dict(ld, E_eoc=Eeoc[i].copy(), E_carry=Ecar))
        once, twice = new_once, new_twice
    ft = (fitness or fitness_terms)(m, r)
    keys = ["F", "F_raw", "f_k", "f_pbpr", "f_sdm", "f_eoc", "f_cost"]
    keys += [k for k in ft if k not in keys and k != "pbpr_states"]
    out = []
    for i in range(P):
        b = loads[i]["batch"]
        d = {k: float(ft[k][i]) for k in keys}
        d["F_sel"] = max(d["F"], F_FLOOR)
        d.update(pbpr=float(r["pbpr"][i]), sdm=float(r["sdm"][i]), L_efpd=float(r["L_efpd"][i]),
                 cost=float(r["cost"][i]), n_fresh=int((b == 0).sum()), n_once=int((b == 1).sum()),
                 n_twice=int((b == 2).sum()), n_A=int(((b == 0) & (loads[i]["type"] == 0)).sum()),
                 n_B=int(((b == 0) & (loads[i]["type"] == 1)).sum()),
                 n_fresh_by_type=np.bincount(loads[i]["type"][b == 0],
                                             minlength=len(m.types))[lay.fresh_idx].tolist(),
                 n_repair=int(maps[i][1]), relax=bool(relax),
                 resid_max=float(np.abs(boc[i] - boc_prev[i]).max()) if boc_prev is not None else float("nan"),
                 resid_mean=float(np.abs(boc[i] - boc_prev[i]).mean()) if boc_prev is not None else float("nan"),
                 cyc_L_efpd=hist[i]["L"], cyc_pbpr=hist[i]["pbpr"], cyc_sdm=hist[i]["sdm"], cyc_n_fresh=hist[i]["nf"],
                 pbpr_states=ft["pbpr_states"][i].tolist(), keff_rod=r["keff_rod"][i].tolist())
        if keep_loadings:
            d["loadings"] = hist[i]["loads"]
        out.append(d)
    return out


def reference_genome(lay):
    """Genome whose cycle-1 decoding reproduces the data file's reference pattern.

    Region 3 batch genes and fresh types are the reference pattern's; the shuffle labels are the
    candidates' places in the once- and twice-burned supplies, in scan order, with the unused
    labels appended in ascending order.  Fresh-type padding is type 0.
    """
    m = lay.m
    ref = m.reference_pattern
    code = {"fresh": 0, "once": 1, "twice": 2}
    b = np.array([code[x] for x in m.cand_batch[ref]])
    if np.any((lay.fixed >= 0) & (b != lay.fixed)):
        raise ValueError("reference pattern does not respect the fixed regions")
    fpos = np.flatnonzero(b == 0)
    ftype = np.concatenate([m.cand_type[ref[fpos]], np.zeros(lay.Lf - len(fpos), int)])
    perms = []
    for c, sup, L in ((1, lay.once0, lay.L1), (2, lay.twice0, lay.L2)):
        pos = np.flatnonzero(b == c)
        lab = [int(np.flatnonzero(sup["id"] == ref[k])[0]) for k in pos]
        perms.append(np.array(lab + [x for x in range(L) if x not in lab]))
    return Genome(b[lay.r3], ftype, perms[0], perms[1])


# ---------------------------------------------------------------------------------------------
# Operators
# ---------------------------------------------------------------------------------------------
def region_crossover(lay, ga, gb, cell):
    """Child of ga that takes gb's batch, fresh type or shuffle label in every position of one
    control cell.  A label that is then duplicated elsewhere in the child is swapped with the label
    it replaced, so both permutations stay valid.  Regions 0-2 keep their batch (both parents
    agree there).  Returns a new Genome."""
    b, val, tails = to_pv(lay, ga)
    bb, vb, _ = to_pv(lay, gb)
    for k in np.flatnonzero(lay.cells == cell):
        _pv_change_batch(b, val, tails, k, bb[k])
        if bb[k] == 0:
            val[k] = vb[k]
        else:
            _pv_set_label(b, val, tails, k, int(vb[k]))
    return from_pv(lay, b, val, tails)


def two_point_crossover(rng, x, y):
    """Two-point crossover of equal-length int arrays x, y.  Returns two new arrays."""
    i, j = np.sort(rng.choice(len(x) + 1, 2, replace=False))
    cx, cy = x.copy(), y.copy()
    cx[i:j], cy[i:j] = y[i:j], x[i:j]
    return cx, cy


def crossover(lay, rng, ga, gb):
    """Region crossover on one randomly chosen control cell, ``m.cell`` / ``m.n_cells`` (1, 2 or 4
    quarter-core nodes under decision #18; bladed or not; both children use the same cell), then
    two-point crossover of the two children's fresh-type genes.  Returns two Genomes."""
    cell = int(rng.integers(lay.m.n_cells))
    c1, c2 = region_crossover(lay, ga, gb, cell), region_crossover(lay, gb, ga, cell)
    c1.ftype, c2.ftype = two_point_crossover(rng, c1.ftype, c2.ftype)
    return c1, c2


MOVES = ("change fresh type", "swap once labels", "swap twice labels", "add fresh", "add once", "add twice")


def mutate(lay, rng, g, move=None):
    """Apply one mutation move (random if move is None) to a copy of g.

    0: change the type of one fresh bundle (a random nominal fresh position); with one fresh type
       there is no other type, so a drawn move 0 is drawn again uniformly among moves 1 to 5 (gatool's
       one-type rule, technical Section 3.2, R9; never taken with two or more types);
    1 / 2: swap two once- / twice-burned shuffle genes (one at a loaded place in the permutation,
           the other anywhere in the padded permutation);
    3 / 4 / 5: one Region 3 position not already of that batch becomes fresh / once / twice
           (no change if there is none); the other positions keep their genes.
    Returns (new Genome, move number).
    """
    move = int(rng.integers(6)) if move is None else move
    if move == 0 and lay.n_types == 1:
        move = 1 + int(rng.integers(5))
    g = g.copy()
    b = nominal_batch(lay, g)
    if move == 0:
        nf = int((b == 0).sum())
        i = int(rng.integers(nf))
        g.ftype[i] = (g.ftype[i] + 1 + rng.integers(lay.n_types - 1)) % lay.n_types
    elif move in (1, 2):
        perm = g.perm1 if move == 1 else g.perm2
        n_act = int((b == move).sum())
        i = int(rng.integers(n_act))
        j = int(rng.integers(len(perm) - 1))
        j += j >= i
        perm[i], perm[j] = perm[j], perm[i]
    else:
        c = move - 3
        cand = lay.r3[g.batch3 != c]
        if len(cand):
            bb, val, tails = to_pv(lay, g)
            _pv_change_batch(bb, val, tails, int(rng.choice(cand)), c)
            g = from_pv(lay, bb, val, tails)
    return g, move


# ---------------------------------------------------------------------------------------------
# The GA
# ---------------------------------------------------------------------------------------------
class Evaluator:
    """Evaluates genomes with a cache keyed by genome, so an unchanged genome (e.g. the elite)
    keeps its fitness exactly; counts the distinct evaluations."""

    def __init__(self, lay, n_cycles=N_CYCLES, relax=RELAX, fitness=None):
        """Store the layout, cycle count, relaxation switch and fitness (None = ``fitness_terms``);
        start an empty cache."""
        self.lay, self.n_cycles, self.relax, self.cache, self.n_eval = lay, n_cycles, relax, {}, 0
        self.fitness = fitness

    def __call__(self, genomes):
        """Return the list of result dicts for genomes, evaluating the new ones in one batch."""
        keys = [g.key() for g in genomes]
        new, seen = [], set()
        for g, k in zip(genomes, keys):
            if k not in self.cache and k not in seen:
                new.append(g)
                seen.add(k)
        if new:
            for g, res in zip(new, evaluate_population(self.lay, new, self.n_cycles, relax=self.relax,
                                                           fitness=self.fitness)):
                self.cache[g.key()] = res
            self.n_eval += len(new)
        return [self.cache[k] for k in keys]


def run(seed=0, pop_size=POP_SIZE, n_gen=N_GEN, p_cross=P_CROSS, p_mut=P_MUT, n_hof=N_HOF,
        n_cycles=N_CYCLES, model=None, verbose=False, relax=RELAX, hook=None, fitness=None):
    """Run the reference GA.  Returns a dict with best (genome, result), hof (list of
    (genome, result)), history (per generation: best F, mean F, best terms), n_eval and time_s.

    Generation 0 is the random initial population; each of the n_gen generations keeps the most
    fit genome unchanged (one elite) and fills the rest with children of roulette-selected parents
    (crossover with probability p_cross, else copies; each child mutated with probability p_mut).
    relax switches on the exposure under-relaxation (off by default).
    hook (optional, default None): a logging callable, called once per generation after the new
    population is evaluated as hook(gen, parents, parent_results, children, child_results, lineage),
    where lineage[i] = (index of parent a, index of parent b or None, crossed, mutation move or None)
    for child i (the elite is (elite, None, False, None)).  The hook only reads; it uses no random
    numbers, so the results are the same with or without it.
    fitness (optional, default None = ``fitness_terms``): the fitness used for selection, the elite
    and the hall of fame (the AFGA, ssga/afga.py, passes its own).  When the results carry F_ref
    (the reference fitness of the same design), the history also records best_F_ref (best F_ref in
    the population) and F_ref_of_best (F_ref of the design with the best F).
    """
    t0 = time.perf_counter()
    m = model if model is not None else ToyBWR()
    lay = Layout(m)
    rng = np.random.default_rng(seed)
    ev = Evaluator(lay, n_cycles, relax, fitness)
    pop = [random_genome(lay, rng) for _ in range(pop_size)]
    res = ev(pop)
    hof = {}
    history = []

    def update(pop, res):
        """Update the hall of fame and the history with one generation."""
        for g, r in zip(pop, res):
            hof[g.key()] = (g, r)
        for k in sorted(hof, key=lambda k: -hof[k][1]["F"])[n_hof:]:
            del hof[k]
        F = np.array([r["F"] for r in res])
        i = int(np.argmax(F))
        history.append(dict(best_F=float(F[i]), mean_F=float(F.mean()), n_feasible=int(sum(
            r["f_pbpr"] == 0 and r["f_sdm"] == 0 and r["f_k"] < 1e-3 for r in res)),
            pbpr=res[i]["pbpr"], sdm=res[i]["sdm"], L_efpd=res[i]["L_efpd"], cost=res[i]["cost"]))
        if "F_ref" in res[i]:
            history[-1].update(best_F_ref=float(max(r["F_ref"] for r in res)), F_ref_of_best=res[i]["F_ref"])
        if verbose:
            h = history[-1]
            print(f"gen {len(history) - 1:3d}  best F {h['best_F']:9.4f}  mean F {h['mean_F']:9.3f}  "
                  f"PBPR {h['pbpr']:.3f}  SDM {h['sdm']:+.4f}  EFPD {h['L_efpd']:6.1f}  cost {h['cost']:5.2f}", flush=True)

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
                kids = crossover(lay, rng, pop[a], pop[b])
            else:
                kids = (pop[a].copy(), pop[b].copy())
            for kid, (pa, pb) in zip(kids, ((a, b), (b, a))):
                mv = None
                if rng.random() < p_mut:
                    kid, mv = mutate(lay, rng, kid)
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
                time_s=time.perf_counter() - t0, layout=lay, seed=seed, relax=relax)
