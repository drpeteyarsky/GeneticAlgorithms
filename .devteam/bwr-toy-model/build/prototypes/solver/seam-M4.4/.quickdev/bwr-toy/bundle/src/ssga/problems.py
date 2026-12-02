"""Test problems with a critical criterion c and a nice-to-have criterion s.

Every problem is minimized in both criteria.  ``evaluate`` returns
(c, s, cv) where cv >= 0 is the total normalized constraint violation
(cv == 0 means feasible).  A solution is "acceptable" when it is feasible and
c <= c_star + tol, where c_star is the known optimum of the critical criterion.
"""
from dataclasses import dataclass
from typing import Callable

import numpy as np


@dataclass
class Problem:
    name: str
    description: str
    lower: np.ndarray
    upper: np.ndarray
    func: Callable
    c_star: float          # known optimum of the critical criterion
    tol: float             # tolerance that defines an "acceptable" solution
    s_best_acceptable: float  # best nice-to-have value among acceptable solutions (known or estimated)
    hv_ref: tuple          # (c, s) reference point for hypervolume
    hv_ideal: tuple        # (c, s) ideal point used to normalize hypervolume
    weight: float          # weight on s for the weighted-sum baseline (c + weight*s)

    @property
    def n(self):
        return len(self.lower)

    def evaluate(self, X):
        X = np.atleast_2d(X)
        return self.func(X)

    def acceptable(self, c, cv):
        return (cv <= 0) & (c <= self.c_star + self.tol)


def _rastrigin(x):
    return 10 * x.shape[1] + np.sum(x * x - 10 * np.cos(2 * np.pi * x), axis=1)


# T1: separable, no conflict.  c = Rastrigin on the first half, s = sphere on the second half.
def _t1(X):
    h = X.shape[1] // 2
    c = _rastrigin(X[:, :h])
    s = np.sum(X[:, h:] ** 2, axis=1)
    return c, s, np.zeros(len(X))


# T2: ridge (shell) of equally good optima, coupled variables.
# c = (||x|| - 3)^2 is zero everywhere on the sphere of radius 3; s = ||x - p||^2
# with p = (3, 0, ..., 0) on that sphere picks one point of the ridge.
def _t2(X):
    r = np.linalg.norm(X, axis=1)
    c = (r - 3.0) ** 2
    p = np.zeros(X.shape[1])
    p[0] = 3.0
    s = np.sum((X - p) ** 2, axis=1)
    return c, s, np.zeros(len(X))


# T3: ZDT1 with roles assigned so that the two criteria conflict.
# c = ZDT1 f2 (needs every variable right), s = ZDT1 f1 = x1 (prefers x1 -> 0,
# while c = 0 needs x1 = 1).  With c <= tol the best s is (1 - tol)^2.
def _t3(X):
    n = X.shape[1]
    f1 = X[:, 0]
    g = 1 + 9 * np.sum(X[:, 1:], axis=1) / (n - 1)
    f2 = g * (1 - np.sqrt(f1 / g))
    return f2, f1, np.zeros(len(X))


# T4: welded beam design (Coello's formulation).  c = fabrication cost (critical,
# with all constraints), s = end deflection (nice-to-have stiffness).
# Known optimum cost 1.724852 at (0.205730, 3.470489, 9.036624, 0.205730).
def _t4(X):
    h, l, t, b = X[:, 0], X[:, 1], X[:, 2], X[:, 3]
    P, L, E, G = 6000.0, 14.0, 30e6, 12e6
    tau_max, sig_max, del_max = 13600.0, 30000.0, 0.25
    cost = 1.10471 * h ** 2 * l + 0.04811 * t * b * (14.0 + l)
    tau_p = P / (np.sqrt(2) * h * l)
    M = P * (L + l / 2)
    R = np.sqrt(l ** 2 / 4 + ((h + t) / 2) ** 2)
    J = 2 * (np.sqrt(2) * h * l * (l ** 2 / 12 + ((h + t) / 2) ** 2))
    tau_pp = M * R / J
    tau = np.sqrt(tau_p ** 2 + 2 * tau_p * tau_pp * l / (2 * R) + tau_pp ** 2)
    sigma = 6 * P * L / (b * t ** 2)
    delta = 4 * P * L ** 3 / (E * t ** 3 * b)
    Pc = (4.013 * E * np.sqrt(t ** 2 * b ** 6 / 36) / L ** 2) * (1 - t / (2 * L) * np.sqrt(E / (4 * G)))
    g = np.stack([
        (tau - tau_max) / tau_max,
        (sigma - sig_max) / sig_max,
        (h - b),
        (0.10471 * h ** 2 + 0.04811 * t * b * (14.0 + l) - 5.0) / 5.0,
        (0.125 - h),
        (delta - del_max) / del_max,
        (P - Pc) / P,
    ], axis=1)
    cv = np.sum(np.maximum(g, 0.0), axis=1)
    return cost, delta, cv


def _make():
    n1, n2, n3 = 20, 10, 30
    return {
        "T1": Problem(
            "T1", "Separable, no conflict: Rastrigin-10 (critical) + sphere-10 (nice-to-have)",
            np.full(n1, -5.12), np.full(n1, 5.12), _t1,
            c_star=0.0, tol=1.0, s_best_acceptable=0.0,
            hv_ref=(50.0, 150.0), hv_ideal=(0.0, 0.0), weight=0.01),
        "T2": Problem(
            "T2", "Ridge of optima: shell radius 3 in 10-D (critical) + distance to a point on the shell (nice-to-have)",
            np.full(n2, -5.0), np.full(n2, 5.0), _t2,
            c_star=0.0, tol=1e-3, s_best_acceptable=0.0,
            hv_ref=(1.0, 40.0), hv_ideal=(0.0, 0.0), weight=0.01),
        "T3": Problem(
            "T3", "Conflicting: ZDT1 f2 (critical) + ZDT1 f1 (nice-to-have), 30-D",
            np.zeros(n3), np.ones(n3), _t3,
            c_star=0.0, tol=0.05, s_best_acceptable=(1 - 0.05) ** 2,
            hv_ref=(1.1, 1.1), hv_ideal=(0.0, 0.0), weight=0.01),
        "T4": Problem(
            "T4", "Welded beam: fabrication cost with constraints (critical) + deflection (nice-to-have)",
            np.array([0.1, 0.1, 0.1, 0.1]), np.array([2.0, 10.0, 10.0, 2.0]), _t4,
            c_star=1.724852, tol=0.05 * 1.724852, s_best_acceptable=float("nan"),
            hv_ref=(5.0, 0.25), hv_ideal=(1.724852, 0.0), weight=1.0),
    }


PROBLEMS = _make()
