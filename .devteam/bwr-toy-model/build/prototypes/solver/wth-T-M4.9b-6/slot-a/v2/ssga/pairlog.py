"""Parent-child logging for the locality measures (spec Section 6 item 4), for both GAs.

A PairLogger is passed to ``reference_ga.run`` or ``cpga.run`` as ``hook``.  For every child of every
generation (the elite excepted) it records the child's parents, whether it was crossed and mutated,
the fitness of child and parents, and the phenotype distance to each parent: the number of quarter-
core locations whose equilibrium contents differ.  The contents of a location are its batch (fresh,
once, twice) and, for a fresh bundle, its design, or, for a burned bundle, the location it came from
in the previous cycle.  The logger draws no random numbers, so the GA's results do not change.
"""
import numpy as np

from . import reference_ga as R


def ref_phenotype(lay, g):
    """Equilibrium loading of a reference GA genome as (batch (n_pos,), extra (n_pos,)): extra is the
    fresh type where fresh, else the source location (once-burned label l = the l-th fresh location in
    raster order of the fixed map; twice-burned label l = the l-th once-burned location)."""
    b, _ = R.fixed_batch_map(lay, g)
    extra = np.zeros(len(b), int)
    fpos = np.flatnonzero(b == 0)
    extra[fpos] = g.ftype[:len(fpos)]
    for c, perm in ((1, g.perm1), (2, g.perm2)):
        pos = np.flatnonzero(b == c)
        prev = np.flatnonzero(b == c - 1)
        valid = perm[perm < len(prev)][:len(pos)]
        extra[pos] = prev[valid]
    return b, extra


class PairLogger:
    """Hook that records parent-child pairs.  ``phen(g)`` returns (batch, extra) for a genome and
    ``key(g)`` the key under which the GA evaluates it (to count distinct evaluations); ``fresh_of``
    (optional) returns a bool fresh map, used for the CPGA's unexpressed-to-expressed count."""

    def __init__(self, phen, key, fresh_of=None):
        """Store the phenotype and key functions and start empty logs."""
        self.phen, self.key, self.fresh_of = phen, key, fresh_of
        self.cache = {}
        self.rows = []              # gen, child, pa, pb, crossed, mutated, mut kind, F, Fa, Fb, da, db, n_unexpr
        self.seen = set()
        self.n_eval = []            # distinct evaluations after each generation 0, 1, 2, ...

    def _ph(self, g):
        """Phenotype of g, cached by key."""
        k = self.key(g)
        if k not in self.cache:
            self.cache[k] = self.phen(g)
        return self.cache[k]

    def start(self, pop):
        """Count the initial population's distinct evaluations (generation 0); ``__call__`` does this
        on its first call, because the GAs call the hook only after generation 1."""
        for g in pop:
            self.seen.add(self.key(g))
        self.n_eval.append(len(self.seen))

    def __call__(self, gen, parents, pres, children, cres, lineage):
        """Record one generation (the hook signature of both GAs)."""
        if gen == 1:
            self.start(parents)
        for g in children:
            self.seen.add(self.key(g))
        self.n_eval.append(len(self.seen))
        for i, (a, b, crossed, mv) in enumerate(lineage):
            if i == 0:
                continue
            c = children[i]
            bc, xc = self._ph(c)
            da = db = -1
            ba, xa = self._ph(parents[a])
            da = int(((bc != ba) | (xc != xa)).sum())
            Fb = float("nan")
            if b is not None:
                bb, xb = self._ph(parents[b])
                db = int(((bc != bb) | (xc != xb)).sum())
                Fb = pres[b]["F"]
            nu = -1
            if self.fresh_of is not None:
                fc = self.fresh_of(c)
                was = self.fresh_of(parents[a])
                if b is not None:
                    was = was | self.fresh_of(parents[b])
                nu = int((fc & ~was).sum())
            kind = "" if mv is None else (str(mv[0]) if isinstance(mv, tuple) else R.MOVES[mv])
            self.rows.append([gen, i, int(a), -1 if b is None else int(b), int(bool(crossed)), int(mv is not None), kind,
                              cres[i]["F"], pres[a]["F"], Fb, da, db, nu])

    def as_dict(self):
        """Logged data as plain lists (for JSON)."""
        return dict(columns=["gen", "child", "pa", "pb", "crossed", "mutated", "mut_kind", "F", "Fa", "Fb", "da", "db",
                             "n_unexpr_expressed"], rows=self.rows, n_eval_by_gen=self.n_eval)
