"""GA-side check of the assembly loadings (release 2.2.0; SPEC-COMP-MC02-LOADINGS 8, LD-13).

The adapter ``ssga.bwr_toy`` re-exports the model's own class, so ``fuel_loadings`` reached through it
is the same method and reads the copies in ``ssga/data/`` (B-14.5, B-12.1). No ``ssga`` file changes
(SPEC-TECH-001 9.4). LD-12, the byte identity of the copies, is ``tests/test_bwr_toy_data_copies.py``.
"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, ROOT)
import toybwr  # noqa: E402
from ssga import bwr_toy as b  # noqa: E402


def test_ld13_same_method_through_the_adapter():
    """LD-13: ``ssga.bwr_toy.ToyBWR.fuel_loadings`` is ``toybwr.ToyBWR.fuel_loadings``; a model built from
    ``ssga/data/`` gives the 42 loadings of the shipped files, equal to the model package's."""
    assert b.ToyBWR is toybwr.ToyBWR and b.ToyBWR.fuel_loadings is toybwr.ToyBWR.fuel_loadings
    got = b.model().fuel_loadings()
    assert len(got) == 42 and got == toybwr.ToyBWR().fuel_loadings()
    assert got["A"] == {"u235_kg_per_m": 1.984252, "gd2o3_kg_per_m": 0.245299}
