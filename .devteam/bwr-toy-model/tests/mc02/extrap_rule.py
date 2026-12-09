"""The EXTRAP rule, written by the Test Engineer from SPEC-COMP-MC02-EXTRAP v1.1 3.2, 3.3 and 3.5 alone.

Used by ``compare_selection.py`` and ``proofs.py`` to judge results from the outside.

Functions:
    capped(keff, dE, kt): the capped set of 3.3, from ``keff`` (P, S+1) alone, with the 2.1.0
        expressions in the 2.1.0 order. Returns a bool array (P,).
    end_rows(keff, kt): the "end" case, ``keff[:, -1] >= kt`` (the flag of 3.5).
    rule_L_end(keff, dE, kt, lin): L (GWd/t) on every row by the R4 "end" branch of 3.2 (only
        meaningful on end rows). Returns float (P,).
    old_L_end(keff, dE, kt): L (GWd/t) by the 2.1.0 capped line (3.2, the two 2.1.0 lines).
    flag_dist(L_efpd, keff, dE, kt, efpd, S): the two keys of 3.5 recomputed from L_efpd:
        ``ext`` and ``np.where(ext, (L - S*dE)*efpd, 0.0)`` with ``L = L_efpd / efpd``. Since
        L itself is not stored, the distance is compared to a tolerance, not bit for bit.

Assumption: ``L_efpd = L * efpd_per_gwdt`` as one float multiplication (checked on the
non-capped end rows by ``proofs.py``, where 2.1.0's value is known).
"""
import numpy as np


def capped(keff, dE, kt):
    last = keff[:, -1]
    slope = np.minimum((last - keff[:, -2]) / dE, -1e-4)
    return (last >= kt) & ((last - kt) / -slope >= 2 * dE)


def end_rows(keff, kt):
    return keff[:, -1] >= kt


def rule_L_end(keff, dE, kt, lin):
    S = keff.shape[1] - 1
    Ex_last = S * dE
    slope = np.minimum((keff[:, -1] - keff[:, -2]) / dE, -1e-4)
    d = (keff[:, -1] - kt) / -slope
    past = 2 * dE + np.maximum(keff[:, -1] - kt + 2 * dE * slope, 0.0) / np.maximum(-slope, lin)
    return Ex_last + np.where(d >= 2 * dE, past, d)


def old_L_end(keff, dE, kt):
    S = keff.shape[1] - 1
    Ex_last = S * dE
    slope = np.minimum((keff[:, -1] - keff[:, -2]) / dE, -1e-4)
    return Ex_last + np.minimum((keff[:, -1] - kt) / -slope, 2 * dE)


def flag_dist(L_efpd, keff, dE, kt, efpd):
    S = keff.shape[1] - 1
    ext = end_rows(keff, kt)
    L = L_efpd / efpd
    return ext, np.where(ext, (L - S * dE) * efpd, 0.0)
