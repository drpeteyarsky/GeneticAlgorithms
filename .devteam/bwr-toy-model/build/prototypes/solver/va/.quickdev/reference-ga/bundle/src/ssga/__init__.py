"""Sexual-selection genetic algorithm (SSGA) prototype and baselines.

Fitness (the critical criterion) decides survival and elitism; attractiveness
(a nice-to-have criterion) decides mate choice.  Both criteria are minimized.
"""
from .problems import PROBLEMS, Problem
from .algorithms import ALGORITHMS, run

__all__ = ["PROBLEMS", "Problem", "ALGORITHMS", "run"]
