"""Unit tests of the timing worker's rule 2c series design (D-0011; F-0186, F-0187; SPEC-TECH-001 v6 11.1).

What they check
    From a recorded call trace, with no timing: the start, load and warm-up order follows ``first``;
    the pairs keep R first in odd pairs; the slot assignment follows the fixed cycle of four series;
    every series gets two fresh worker processes, closed before the next series starts; the trace of
    a "C first" (and an "R first") series is the trace of CALC-011 v3's ``s3_series``; the rule 2c
    replacement and flag; the series interleaving across comparisons; the n_s floor; the v6 plan;
    and (D-0013) the contents of the WT-AA, WT-2 and WT-P plans, that a session passes each
    configuration's n_s to its series, and the ``session --plan-only`` listing; (D-0014, F-0245) that
    the WT-AA stop rule gates WT-P's judged series and not WT-2, that L4's headline is labelled with the
    class S bar 1.3x, and that a session checks that v0's slot tree equals ``va``'s.

How
    ``FakeWorker`` replaces ``timing_worker.Worker``. It starts no process. It appends one event per
    start, command and close to a shared trace and answers "call" with a time from ``FakeWorker.time_fn``.
    ``s3_series`` is read from the CALC-011 notebook's own cell (by ``ast``) and run against the same
    fake, so the comparison is with the code that timed S3, not with a copy of it.

Run
    ``python3 -m pytest -q -p no:cacheprovider test_timing_worker.py`` in this folder.
"""
import argparse
import ast
import datetime
import json
import os
import time

import pytest

import timing_worker as tw

HERE = os.path.dirname(os.path.abspath(__file__))
REAL_CHECK_SAME_TREE = tw.check_same_tree      # the fixture replaces it; the F-0245 tests use the real one
CALC011 = os.path.join(HERE, "..", "..", "calcs", "CALC-011-timing-calibration.ipynb")


class FakeWorker:
    """Stand-in for ``timing_worker.Worker``: no process, one trace event per start, command and close.

    Class attributes:
        trace: list of (worker serial, event, version) tuples, shared by all fake workers.
        serial: number of fake workers made so far.
        time_fn: function (worker, call number in this worker) -> seconds for a "call".
        fail_on: version string whose start raises ``WorkerError`` (None: never).
    """
    trace = []
    serial = 0
    time_fn = staticmethod(lambda w, n: 0.5)
    fail_on = None

    def __init__(self, version, threads, label=None):
        """Record a start; raise WorkerError if ``version`` is ``fail_on``."""
        if version == FakeWorker.fail_on:
            raise tw.WorkerError(f"{version}: fake start failure")
        self.id = FakeWorker.serial
        FakeWorker.serial += 1
        self.version = version
        self.label = label or version
        self.export = version.partition(":")[0]
        self.threads = threads
        self.calls = 0
        self.closed = False
        self.env = dict(pid=10000 + self.id, blas_threads=1)
        FakeWorker.trace.append((self.id, "start", version))

    def send(self, cmd, **kw):
        """Record the command; answer "call" with ``time_fn``'s time and anything else with {}."""
        assert not self.closed, "command sent to a closed worker"
        FakeWorker.trace.append((self.id, cmd, self.version))
        if cmd == "call":
            self.calls += 1
            return dict(t=FakeWorker.time_fn(self, self.calls))
        return {}

    def close(self):
        """Record the close."""
        self.closed = True
        FakeWorker.trace.append((self.id, "close", self.version))

    def void(self):
        """A fake worker always runs at one BLAS thread."""
        return False


@pytest.fixture(autouse=True)
def fake(monkeypatch):
    """Put ``FakeWorker`` in place of the real worker, with a fresh trace, for every test."""
    FakeWorker.trace = []
    FakeWorker.serial = 0
    FakeWorker.time_fn = staticmethod(lambda w, n: 0.5)
    FakeWorker.fail_on = None
    monkeypatch.setattr(tw, "Worker", FakeWorker)
    monkeypatch.setattr(tw, "check_slots", lambda versions, root=None: {"checked": sorted(set(versions))})
    monkeypatch.setattr(tw, "check_same_tree", lambda pairs, root=None: [{"checked": list(p)} for p in pairs])
    monkeypatch.setattr(tw, "machine_info", lambda: {"fake": True})
    return FakeWorker


def make_args(**kw):
    """Return worker options with the v6 rule 2 defaults (7 pairs, 10 s on R), changed by ``kw``."""
    a = dict(threads="1", min_pairs=7, min_time=10.0, min_time_on="reference", max_pairs=2000,
             stability_limit=0.25, slots=False)
    a.update(kw)
    return argparse.Namespace(**a)


CFG = dict(core=240, P=75, cycles=1)


def sides(trace, r_version, c_version):
    """Return the trace as (event, side) pairs, side "R" or "C" found from each event's version."""
    side = {r_version: "R", c_version: "C"}
    return [(ev, side[v]) for _, ev, v in trace]


# -- 1. start, load and warm-up order follow ``first`` ------------------------------------------------

@pytest.mark.parametrize("first,second", [("R", "C"), ("C", "R")])
def test_start_load_warmup_follow_first(first, second):
    """The worker started first is fully prepared first, then warms up first; R first in odd pairs."""
    rec = tw.paired_series("v0", "c1", CFG, make_args(min_pairs=2, min_time=0.0), first=first)
    ev = sides(FakeWorker.trace, "v0", "c1")
    assert ev[:8] == [("start", first), ("load", first), ("pop", first),
                      ("start", second), ("load", second), ("pop", second),
                      ("call", first), ("call", second)]           # the two warm-ups, in start order
    assert ev[8:12] == [("call", "R"), ("call", "C"), ("call", "C"), ("call", "R")]   # pairs 1 and 2
    assert ev[12:] == [("close", second), ("close", first)]
    assert rec["spawn_first"] == first
    assert rec["first_in_pair"] == ["R", "C"]
    # The record's own event log says the same thing as the trace.
    assert [tuple(e[:2]) for e in rec["events"]][:8] == [("start", first), ("load", first), ("pop", first),
                                                         ("start", second), ("load", second),
                                                         ("pop", second), ("warmup", first), ("warmup", second)]


def test_first_must_be_r_or_c():
    """Any other value of ``first`` is refused before a worker starts."""
    with pytest.raises(ValueError):
        tw.paired_series("v0", "c1", CFG, make_args(), first="X")
    assert FakeWorker.trace == []


def test_first_worker_closed_when_second_fails():
    """If the second worker fails to start, the first one is closed before the error is raised."""
    FakeWorker.fail_on = "c1"
    with pytest.raises(tw.WorkerError):
        tw.paired_series("v0", "c1", CFG, make_args(), first="R")
    assert [e[1] for e in FakeWorker.trace] == ["start", "load", "pop", "close"]


def test_n_s_floor_and_rule_2_stop():
    """A series stops when both n_s and rule 2 (7 pairs, 10 s on R) are met (v6)."""
    rec = tw.paired_series("v0", "c1", CFG, make_args(), n_s=30)        # 0.5 s calls: 10 s at 20 pairs
    assert len(rec["ratios"]) == 30
    rec = tw.paired_series("v0", "c1", CFG, make_args(), n_s=5)
    assert len(rec["ratios"]) == 20                                     # 10 s of R time decides
    rec = tw.paired_series("v0", "c1", CFG, make_args(min_time=0.0), n_s=None)
    assert len(rec["ratios"]) == 7                                      # the pair floor decides


# -- 2. slots follow the four-series cycle ----------------------------------------------------------

def test_series_cycle_is_the_spec_cycle():
    """The cycle is v6 rule 2c's, in its order, and repeats after four series."""
    assert [tw.series_cell(j) for j in range(8)] == [("R", "a"), ("C", "b"), ("C", "a"), ("R", "b")] * 2
    with pytest.raises(ValueError):
        tw.series_cell(-1)


def test_slot_assignment_in_a_session():
    """Over k = 8 series, spawn order and R's slot follow the cycle; C always runs from the other slot."""
    plan = dict(window="T", comparisons=[["v0", "c1"]], configurations=[dict(CFG, k=8, n_s=None)])
    rec = tw.run_session(plan, make_args(min_pairs=1, min_time=0.0, slots=True), slot_root="/slots")
    got = [(s["spawn_first"], s["r_slot"], s["c_slot"]) for s in rec["series"]]
    assert got == [(f, r, tw.other_slot(r)) for f, r in [tw.series_cell(j) for j in range(8)]]
    for s in rec["series"]:
        assert s["export_reference"] == f"/slots/slot-{s['r_slot']}/v0"
        assert s["export_candidate"] == f"/slots/slot-{s['c_slot']}/c1"
        assert s["reference"] == "v0" and s["candidate"] == "c1"        # labels stay the version names
    # Each slot pairing appears equally often with each spawn order (the crossing of rule 2c).
    assert sorted(got[:4]) == sorted([("R", "a", "b"), ("C", "b", "a"), ("C", "a", "b"), ("R", "b", "a")])


def test_slot_version_paths():
    """A slot version keeps its solver part; without a slot the spec is unchanged; paths are refused."""
    assert tw.slot_version("cheb-v0:cheb-v0-rowstop", "b", "/r") == "/r/slot-b/cheb-v0:cheb-v0-rowstop"
    assert tw.slot_version("c1", None) == "c1"
    with pytest.raises(ValueError):
        tw.slot_version("/abs/c1", "a")
    with pytest.raises(ValueError):
        tw.other_slot("c")


def test_tree_digest_sees_any_byte(tmp_path):
    """Two byte-identical folders share a tree digest; one changed byte or name changes it."""
    for d in ("a", "b"):
        (tmp_path / d / "ssga").mkdir(parents=True)
        (tmp_path / d / "ssga" / "x.py").write_bytes(b"print(1)\n")
    assert tw.tree_digest(tmp_path / "a") == tw.tree_digest(tmp_path / "b")
    (tmp_path / "b" / "ssga" / "x.py").write_bytes(b"print(2)\n")
    assert tw.tree_digest(tmp_path / "a") != tw.tree_digest(tmp_path / "b")


# -- 3. fresh worker processes per series -------------------------------------------------------------

def test_each_series_has_fresh_workers():
    """Every series starts two new workers, uses no other, and closes both before the next series starts."""
    plan = dict(window="T", comparisons=[["v0", "c1"], ["v0", "c4"]], configurations=[dict(CFG, k=3, n_s=None)])
    rec = tw.run_session(plan, make_args(min_pairs=2, min_time=0.0, slots=True))
    assert FakeWorker.serial == 2 * len(rec["series"]) == 12
    open_now, seen_closed, series_ids = set(), set(), []
    for wid, ev, _ in FakeWorker.trace:
        if ev == "start":
            assert wid not in seen_closed and wid not in open_now
            assert len(open_now) <= 1                    # at most the series' first worker is open
            open_now.add(wid)
            series_ids.append(wid)
        elif ev == "close":
            open_now.discard(wid)
            seen_closed.add(wid)
        else:
            assert wid in open_now                       # never a command to a worker of another series
    assert not open_now
    pids = [p for s in rec["series"] for p in (s["pid_reference"], s["pid_candidate"])]
    assert len(set(pids)) == len(pids)


def test_comparisons_interleave_series_by_series():
    """Inside a configuration: series 1 of each comparison, then series 2 of each (rule 2c, windows)."""
    plan = dict(window="T", comparisons=[["v0", "c1"], ["v0", "c1b"], ["v0", "c4"]],
                configurations=[dict(CFG, k=2, n_s=None), dict(core=560, P=16, cycles=1, k=1, n_s=None)])
    rec = tw.run_session(plan, make_args(min_pairs=1, min_time=0.0))
    got = [(s["cfg"]["core"], s["candidate"], s["series_index"]) for s in rec["series"]]
    assert got == [(240, "c1", 1), (240, "c1b", 1), (240, "c4", 1), (240, "c1", 2), (240, "c1b", 2), (240, "c4", 2),
                   (560, "c1", 1), (560, "c1b", 1), (560, "c4", 1)]


# -- 4. a "C first" series is CALC-011 v3's s3_series ---------------------------------------------------

def load_s3_series():
    """Return CALC-011's own ``s3_series`` function, read from the notebook cell that defines it.

    Only the function definition is executed (``ast``), never the cell's timing code. Its globals are
    the modules it uses, the worker module (with ``FakeWorker`` in place) and its two export names.
    """
    with open(CALC011) as f:
        nb = json.load(f)
    for cell in nb["cells"]:
        src = "".join(cell["source"])
        if cell["cell_type"] == "code" and "def s3_series(" in src:
            fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == "s3_series")
            ns = dict(os=os, time=time, datetime=datetime, tw=tw, REF="v0", AA="v0-aa")
            exec(compile(ast.Module(body=[fn], type_ignores=[]), CALC011, "exec"), ns)
            return ns["s3_series"]
    raise AssertionError("no s3_series cell in CALC-011")


@pytest.mark.skipif(not os.path.isfile(CALC011), reason="CALC-011 notebook not found next to the workspace")
@pytest.mark.parametrize("first", ["C", "R"])
@pytest.mark.parametrize("r_path", ["v0", "v0-aa"])
def test_trace_matches_calc011_s3_series(first, r_path):
    """Same inputs, same call trace: start/load/pop, warm-ups, every pair, stop and close, event by event."""
    s3 = load_s3_series()
    c_path = "v0-aa" if r_path == "v0" else "v0"
    # Uneven fake times, so that the stopping rule depends on which side is which.
    FakeWorker.time_fn = staticmethod(lambda w, n: 0.37 if w.version == r_path else 0.61)
    args = make_args(min_time_on="both")                       # S3 ran under the both-sides rule
    ref_rec = s3(CFG, first, r_path, args)
    s3_trace = sides(FakeWorker.trace, r_path, c_path)
    FakeWorker.trace = []
    rec = tw.paired_series(r_path, c_path, CFG, args, first=first)
    assert sides(FakeWorker.trace, r_path, c_path) == s3_trace
    for key in ("times_reference", "times_candidate", "first_in_pair", "ratios", "warmup_s"):
        assert rec[key] == ref_rec[key]
    assert rec["spawn_first"] == ref_rec["spawn_first"] == first


# -- 5. the rule 2c replacement and flag ----------------------------------------------------------------

def noisy_series(serials):
    """Return a time function that makes R's times swing (IQR / median of the ratios 0.5) in the series
    whose workers have the given serials (2 per series), and steady elsewhere."""
    def fn(w, n):
        """R swings between 1.0 and 2.0 s in a noisy series; everything else takes 0.5 s."""
        if w.id in serials and w.label == "v0":
            return 1.0 if n % 2 else 2.0
        return 0.5
    return fn


def test_replacement_same_cell_then_passes():
    """A series above the limit is replaced once, later in the window, in the same cell; not flagged."""
    FakeWorker.time_fn = staticmethod(noisy_series({2, 3}))     # series 2 (C first, R in slot b)
    plan = dict(window="T", comparisons=[["v0", "c1"]], configurations=[dict(CFG, k=3, n_s=None)])
    rec = tw.run_session(plan, make_args(min_pairs=8, min_time=0.0, slots=True))
    roles = [(s["id"], s["role"], s["replaces"], s["spawn_first"], s["r_slot"]) for s in rec["series"]]
    assert roles == [(1, "planned", None, "R", "a"), (2, "planned", None, "C", "b"), (3, "planned", None, "C", "a"),
                     (4, "replacement", 2, "C", "b")]
    c = rec["configurations"][0]
    assert c["replaced_series"] == [2] and c["judged_series"] == [1, 4, 3] and not c["flagged"]


def test_replacement_also_above_flags():
    """If the replacement is also above the limit, the configuration is flagged; every series is kept."""
    FakeWorker.time_fn = staticmethod(noisy_series({0, 1, 6, 7}))  # series 1 and its replacement (series 4)
    plan = dict(window="T", comparisons=[["v0", "c1"]], configurations=[dict(CFG, k=3, n_s=None)])
    rec = tw.run_session(plan, make_args(min_pairs=8, min_time=0.0))
    assert [s["role"] for s in rec["series"]] == ["planned"] * 3 + ["replacement"]
    c = rec["configurations"][0]
    assert c["flagged"] and c["judged_series"] == [4, 2, 3]


# -- 6. the v6 plan and the raw file ----------------------------------------------------------------------

def test_v6_plan_wt2():
    """WT-2: 24 configurations per comparison, the 11 rule 2b rows with their k x n_s, 13 at one series."""
    plan = tw.v6_plan("WT-2", [["v0", "c1"], ["v0", "c1b"], ["v0", "c4"]])
    cf = plan["configurations"]
    assert len(cf) == 24 and sum(c["k"] >= 3 for c in cf) == 11 and sum(c["k"] == 1 for c in cf) == 13
    hl = next(c for c in cf if (c["core"], c["P"], c["cycles"]) == (240, 75, 1))
    assert (hl["k"], hl["n_s"]) == (3, 65)
    length = tw.planned_length(plan)
    assert length["known_s"] == 3 * 2206 and length["judged_table_s"] == 3 * 1884


def test_v6_plan_wtp():
    """WT-P: the headline 4 x 65 for every comparison; the five information series for the first only."""
    plan = tw.v6_plan("WT-P", [["v0", "pl-cheb-v0"], ["c1", "pl-c1"]])
    hl = plan["configurations"][0]
    assert (hl["k"], hl["n_s"], hl.get("comparisons")) == (4, 65, None)
    assert all(c["comparisons"] == [0] and c["k"] == 1 for c in plan["configurations"][1:])
    length = tw.planned_length(plan)
    assert length["known_s"] == pytest.approx(86 + 86 + 98 / 4 + 136 / 3)
    assert len(length["unknown"]) == 3                       # P = 1 on each core: no v6 time per series


def test_raw_file_written_after_each_series(tmp_path, monkeypatch):
    """The raw file exists after the first series and holds every series and summary at the end."""
    raw = tmp_path / "raw.json"
    sizes = []
    orig = tw.write_json_atomic

    def spy(path, obj):
        """Write as the worker does, and note how many series the file held."""
        orig(path, obj)
        sizes.append(len(json.load(open(path))["series"]))
    monkeypatch.setattr(tw, "write_json_atomic", spy)
    plan = dict(window="T", comparisons=[["v0", "c1"]], configurations=[dict(CFG, k=2, n_s=None)])
    tw.run_session(plan, make_args(min_pairs=1, min_time=0.0), raw_path=str(raw))
    assert sizes == [1, 2, 2]
    rec = json.load(open(raw))
    assert rec["layout"] == tw.RAW_LAYOUT and len(rec["configurations"]) == 1
    keys = {"id", "window", "cfg", "comparison", "series_index", "cycle_position", "role", "replaces", "spawn_first",
            "r_slot", "c_slot", "export_reference", "export_candidate", "pid_reference", "pid_candidate", "events",
            "times_reference", "times_candidate", "first_in_pair", "ratios", "warmup_s", "loadavg_before",
            "loadavg_after", "env_reference", "env_candidate"}
    assert keys <= set(rec["series"][0])


def test_session_refuses_existing_raw_file(tmp_path):
    """The session subcommand never overwrites a raw file."""
    raw = tmp_path / "raw.json"
    raw.write_text("{}")
    rc = tw.main(["session", "--window", "WT-2", "--compare", "v0=L4", "--out", str(raw), "--dry-run",
                  "--configs", "240/75/1"])
    assert rc == 2 and raw.read_text() == "{}"


# -- 7. the D-0013 plans (decision #14; F-0233 option 1 reduced; F-0210) -----------------------------------

def plan_rows(plan):
    """Return the plan's configurations as (core, P, cycles, k, n_s, judged?) tuples, in run order."""
    return [(c["core"], c["P"], c["cycles"], c["k"], c["n_s"], c["judged"] is not None) for c in plan["configurations"]]


def test_d0013_plan_wtaa():
    """WT-AA: v0 against va, the headline only, 4 x 65, one comparison, the stop rule in the plan; 86 s."""
    plan = tw.d0013_plan("WT-AA")
    assert plan["comparisons"] == [["v0", "va"]]
    assert plan_rows(plan) == [(240, 75, 1, 4, 65, True)]
    hl = plan["configurations"][0]
    assert hl["k"] >= 4 and hl["n_s"] == tw.V6_RULE_2B[(240, 75, 1)][1] == 65     # rule 2b headline n_s
    assert "comparisons" not in hl and "F-0210" in hl["judged"]
    # v6.3 11.1 rule 2c (F-0245): the rule gates WT-P's judged series; it names WT-2 only to say it does not gate it.
    assert "excludes 1" in plan["stop_rule"] and "WT-P's judged series do not start" in plan["stop_rule"]
    assert "WT-2 candidate" not in plan["stop_rule"] and "does not gate WT-2" in plan["stop_rule"]
    assert plan["same_tree"] == [["v0", "va"]]
    assert tw.planned_length(plan) == dict(known_s=86, unknown=[])


def test_d0013_plan_wt2():
    """WT-2: v0 against L4; the headline 3 x 65 judged; P = 1 on each core, one series each, information."""
    plan = tw.d0013_plan("WT-2")
    assert plan["comparisons"] == [["v0", "L4"]]
    assert plan_rows(plan) == [(240, 75, 1, 3, 65, True), (240, 1, 1, 1, None, False), (560, 1, 1, 1, None, False),
                               (764, 1, 1, 1, None, False)]
    # L4 is the lean export of C4, class S: bar 1.3x (v6.3 11.3 "Under decision #14", 11.4; F-0245).
    assert plan["configurations"][0]["judged"] == tw.D0013_WT2_RULE == "11.3 (a), class S bar 1.3x (C4)"
    assert "1.1x" not in plan["configurations"][0]["judged"]
    assert tw.V6_RULE_2B[(240, 75, 1)][:2] == (3, 65)           # counts still from the rule 2b row
    length = tw.planned_length(plan)
    assert length["known_s"] == 65 and len(length["unknown"]) == 3 and "per_comparison_s" not in length


def test_d0013_plan_wtp():
    """WT-P: v0 against Lv; the headline 4 x 65 judged; the five 11.7 item 3 information series; about 222 s."""
    plan = tw.d0013_plan("WT-P")
    assert plan["comparisons"] == [["v0", "Lv"]]
    assert plan_rows(plan) == [(240, 75, 1, 4, 65, True), (560, 75, 1, 1, None, False), (764, 75, 1, 1, None, False),
                               (240, 1, 1, 1, None, False), (560, 1, 1, 1, None, False), (764, 1, 1, 1, None, False)]
    assert plan["configurations"][0]["judged"] == "11.7, 1.05"
    assert tw.planned_length(plan) == dict(known_s=86 + 25 + 45 + 3 * 22, unknown=[])


def test_d0013_plans_names_equal_length():
    """Every version name in each window has two characters (11.1 rule 2c); WT-AA's two names differ."""
    for w in ("WT-AA", "WT-2", "WT-P"):
        names = {v for c in tw.d0013_plan(w)["comparisons"] for v in c}
        assert {len(n) for n in names} == {2}
    assert tw.d0013_plan("WT-AA")["comparisons"][0][0] != tw.d0013_plan("WT-AA")["comparisons"][0][1]
    with pytest.raises(ValueError):
        tw.d0013_plan("WT-Q")


@pytest.mark.parametrize("r_time,pairs", [(0.5, 65), (0.2, 65), (0.1, 100), (0.05, 200)])
def test_session_passes_n_s(r_time, pairs):
    """WT-AA through ``run_session``: every series gets n_s = 65 and stops when both n_s and rule 2 are met.

    With R calls of 0.5 or 0.2 s, 10 s of R time is reached before 65 pairs, so n_s decides (65 pairs);
    with 0.1 or 0.05 s calls rule 2's 10 s decides (100 or 200 pairs). The four series fill the four
    cells of the cycle.
    """
    FakeWorker.time_fn = staticmethod(lambda w, n: r_time)
    rec = tw.run_session(tw.d0013_plan("WT-AA"), make_args(slots=True))
    assert [len(s["ratios"]) for s in rec["series"]] == [pairs] * 4
    assert all(s["n_s"] == 65 for s in rec["series"])
    assert [(s["spawn_first"], s["r_slot"]) for s in rec["series"]] == list(tw.SERIES_CYCLE)
    c = rec["configurations"][0]
    assert (c["k"], c["n_s"], c["reference"], c["candidate"]) == (4, 65, "v0", "va")


def test_session_wt2_info_series_use_rule_2_only():
    """WT-2: the headline series stop at n_s = 65; each P = 1 series at rule 2's own floor (7 pairs, 10 s)."""
    FakeWorker.time_fn = staticmethod(lambda w, n: 0.5)            # 10 s of R time at 20 pairs
    rec = tw.run_session(tw.d0013_plan("WT-2"), make_args(slots=True))
    got = [(s["cfg"]["core"], s["cfg"]["P"], len(s["ratios"]), s["n_s"]) for s in rec["series"]]
    assert got == [(240, 75, 65, 65)] * 3 + [(240, 1, 20, None), (560, 1, 20, None), (764, 1, 20, None)]


@pytest.mark.parametrize("window", ["WT-AA", "WT-2", "WT-P"])
def test_session_plan_only_listing(window, tmp_path, capsys):
    """``session --plan-only`` lists the D-0013 plan with its k and n_s, runs no worker, and accepts the
    window's own comparisons with ``--compare``."""
    out = tmp_path / "plan.json"
    comp = "=".join(tw.d0013_plan(window)["comparisons"][0])
    assert tw.main(["session", "--window", window, "--compare", comp, "--out", str(out), "--plan-only"]) == 0
    assert FakeWorker.serial == 0
    res = json.load(open(out))
    assert res["mode"] == "plan" and res["plan"] == tw.d0013_plan(window)
    assert "planned length" in capsys.readouterr().out


def test_session_refuses_other_comparisons(tmp_path):
    """A window runs only its own comparisons: any other ``--compare`` is refused before anything runs."""
    out = tmp_path / "raw.json"
    for window, comp in (("WT-AA", ["v0=v0"]), ("WT-2", ["v0=L1", "v0=L4"]), ("WT-P", ["v0=Lv", "L1=Lp"])):
        assert tw.main(["session", "--window", window, "--compare", *comp, "--out", str(out), "--plan-only"]) == 2
    assert not out.exists() and FakeWorker.serial == 0


# -- D-0014 (F-0245): v0's slot tree equals va's --------------------------------------------------------

def make_slot_tree(root, name, body=b"print(1)\n"):
    """Write a minimal export ``name`` (``ssga/bwr_toy.py`` holding ``body``) into both slots under ``root``."""
    for s in tw.SLOTS:
        d = root / f"slot-{s}" / name / "ssga"
        d.mkdir(parents=True)
        (d / "bwr_toy.py").write_bytes(body)


def test_check_same_tree_passes_for_byte_copies(tmp_path):
    """Byte-identical v0 and va in both slots pass, and the result names the common digest and count."""
    make_slot_tree(tmp_path, "v0")
    make_slot_tree(tmp_path, "va")
    got = REAL_CHECK_SAME_TREE([["v0", "va"]], str(tmp_path))
    assert got == [dict(versions=["v0", "va"], tree_sha256=tw.tree_digest(tmp_path / "slot-a" / "v0")[0], files=1)]


@pytest.mark.parametrize("slot", ["a", "b"])
def test_check_same_tree_refuses_a_difference(tmp_path, slot):
    """One changed byte in va, in either slot, is refused."""
    make_slot_tree(tmp_path, "v0")
    make_slot_tree(tmp_path, "va")
    (tmp_path / f"slot-{slot}" / "va" / "ssga" / "bwr_toy.py").write_bytes(b"print(2)\n")
    with pytest.raises(tw.WorkerError, match=f"slot-{slot}: v0 and va are not byte copies"):
        REAL_CHECK_SAME_TREE([["v0", "va"]], str(tmp_path))


def test_check_same_tree_refuses_a_missing_copy(tmp_path):
    """A missing va slot copy is refused."""
    make_slot_tree(tmp_path, "v0")
    with pytest.raises(tw.WorkerError, match="missing"):
        REAL_CHECK_SAME_TREE([["v0", "va"]], str(tmp_path))


def test_session_wtaa_checks_same_tree(monkeypatch):
    """A WT-AA session from the slots checks v0 against va before any worker starts and records the result;
    WT-2 and runs without slots do not call the check."""
    calls = []

    def spy(pairs, root=None):
        """Record the call and refuse, so that no series may start."""
        calls.append((pairs, root))
        raise tw.WorkerError("differ")

    monkeypatch.setattr(tw, "check_same_tree", spy)
    with pytest.raises(tw.WorkerError):
        tw.run_session(tw.d0013_plan("WT-AA"), make_args(slots=True), slot_root="/slots")
    assert calls == [([["v0", "va"]], "/slots")] and FakeWorker.serial == 0
    FakeWorker.time_fn = staticmethod(lambda w, n: 0.5)
    rec = tw.run_session(tw.d0013_plan("WT-2"), make_args(slots=True))
    assert rec["same_tree"] is None and len(calls) == 1
    # F-0253: a WT-AA run without slots does not call the check either (the spy would raise if it did)
    rec = tw.run_session(tw.d0013_plan("WT-AA"), make_args(slots=False))
    assert rec["same_tree"] is None and len(calls) == 1
    monkeypatch.setattr(tw, "check_same_tree", lambda pairs, root=None: [{"ok": pairs}])
    rec = tw.run_session(tw.d0013_plan("WT-AA"), make_args(slots=True))
    assert rec["same_tree"] == [{"ok": [["v0", "va"]]}]


def test_workspace_slots_v0_equals_va():
    """The workspace slots: va is a byte copy of v0 in slot a and in slot b (skipped if the slots are absent)."""
    if not all(os.path.isdir(os.path.join(tw.slot_dir(s), n)) for s in tw.SLOTS for n in ("v0", "va")):
        pytest.skip("workspace slot copies of v0 and va are not present")
    (res,) = REAL_CHECK_SAME_TREE([["v0", "va"]])
    assert res["versions"] == ["v0", "va"] and res["files"] > 0
