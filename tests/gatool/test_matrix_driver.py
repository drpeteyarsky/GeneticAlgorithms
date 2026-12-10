"""Unit test of the M4.5 matrix driver ``benchmarks/gatool_matrix.py`` (technical spec Sections 3.11 and 7.3):
the block lists, the output folders, and the wave rule with a stub run and a stub clock.  Runs no GA."""
import importlib.util
import os
import sys

import pytest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, ROOT)
from gatool.settings import resolve, validate  # noqa: E402

_spec = importlib.util.spec_from_file_location("gatool_matrix", os.path.join(ROOT, "benchmarks", "gatool_matrix.py"))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

VALID12 = ["ref", "cp", "af", "ss", "cp+spe", "cp+af", "cp+ss", "af+ss", "cp+af+ss", "cp+af+spe", "cp+ss+spe",
           "cp+af+ss+spe"]


@pytest.mark.parametrize("block,core,n", [("240", 240, 12), ("240-demo", 240, 5), ("560", 560, 12), ("764", 764, 12)])
def test_block_lists(block, core, n):
    """Each block lists its configurations (12, 5, 12, 12), on its core, seeds 0 to 9, each in
    results/gatool/<block>/<name>/ under the checkout; the 12 are spec Table 2's valid rows at the defaults."""
    c, configs = M.block_configs(block)
    assert c == core and len(configs) == n and len({name for name, _ in configs}) == n
    for name, user in configs:
        assert user["run"]["core"] == core and user["run"]["seeds"] == list(range(10))
        assert user["run"]["out"] == os.path.join(M.ROOT, "results", "gatool", block, name)
    if block != "240-demo":
        assert [name for name, _ in configs] == VALID12
        assert all(set(u) == {"run"} and u["run"]["variant"] == name for name, u in configs)   # defaults only


def test_demo_block_is_item_4():
    """240-demo: S§10.3 item 4's five configurations; each validates with no error and warns W3."""
    _, configs = M.block_configs("240-demo")
    users = dict(configs)
    assert users["cp+ss+spe_pbpr-worst"]["fom"] == {"pbpr": {"states": "worst"}}
    assert users["cp+ss+spe_fresh-first"]["spe"] == {"stages": [["fresh"], ["move", "fresh", "dmax"]]}
    assert users["cp+ss+spe_top-k-elite-3"]["ss"] == {"top_k_elite": 3}
    for name in ("ref_heuristics-off", "cp_heuristics-off"):
        assert users[name]["heuristics"] == {"checkerboard": False, "twice_burned_periphery": False}
    assert [u["run"]["variant"] for _, u in configs] == ["cp+ss+spe"] * 3 + ["ref", "cp"]
    for name, user in configs:
        cfg, info = resolve(dict(user, run=dict(user["run"], out=None)))
        errors, warns, _ = validate(cfg, info)
        assert errors == [] and "W3" in [c for c, _ in warns], (name, errors, warns)


def test_unknown_block():
    """An unknown block is refused."""
    with pytest.raises(KeyError):
        M.block_configs("480")


class Clock:
    """Stub clock in seconds; the stub wave advances it."""

    def __init__(self):
        """Start at 0."""
        self.t = 0.0

    def __call__(self):
        """Now."""
        return self.t


def waves(n_tasks, workers, budget, estimate, wave_time, t_start=0.0):
    """Run the wave rule on n_tasks with a stub wave of wave_time(i) seconds (i: wave index from 0).
    Returns (tasks done, waves run as lists)."""
    clock, ran = Clock(), []
    clock.t = t_start

    def stub(wave):
        """Record the wave and advance the clock."""
        clock.t += wave_time(len(ran))
        ran.append(list(wave))
    done, times = M.run_waves(list(range(n_tasks)), workers, budget, estimate, stub, clock=clock, t0=0.0)
    assert times == [wave_time(i) for i in range(len(ran))]
    return done, ran


def test_wave_rule():
    """A wave starts only if elapsed + estimate <= budget; the estimate is the given one before the first
    wave and the mean wave time after; the last wave may be short; equality is allowed."""
    # every wave 3 s, estimate 2.1, budget 10: waves at 0, 3, 6 -> 4 + 4 + 2 tasks, all done
    done, ran = waves(10, 4, 10, 2.1, lambda i: 3.0)
    assert ran == [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9]] and done == list(range(10))
    # every wave 4 s: waves at 0 and 4; at 8, 8 + 4 > 10 -> stop with 8 tasks done
    done, ran = waves(10, 4, 10, 2.1, lambda i: 4.0)
    assert done == list(range(8)) and len(ran) == 2
    # the first estimate alone stops the chunk: 0 + 2.1 > 2
    assert waves(10, 4, 2, 2.1, lambda i: 1.0) == ([], [])
    # equality starts the wave: 0 + 5 <= 5
    assert waves(3, 4, 5, 5, lambda i: 9.0)[0] == [0, 1, 2]
    # the estimate is the mean of the waves so far (waves of 2, 6, 1, 1 s; budget 12): at 2 the estimate is 2,
    # at 8 it is 4 (8 + 4 <= 12: runs; the last wave's 6 would stop it), at 9 it is 3 (runs), at 10 it is 2.5
    # (10 + 2.5 > 12: stops; the last wave's 1 or the first estimate would run it)
    done, ran = waves(20, 2, 12, 1, lambda i: [2.0, 6.0, 1.0, 1.0, 1.0][i])
    assert len(ran) == 4 and done == list(range(8))
    # elapsed counts from the chunk start t0, not from the first wave
    assert waves(10, 4, 10, 2.1, lambda i: 1.0, t_start=8.0)[0] == []
