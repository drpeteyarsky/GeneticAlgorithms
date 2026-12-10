"""Resume tests (technical spec Section 9, test 11; spec rev 3 Section 8.4; M4.3a).

A run stopped part-way and repeated into the same folder gives the files of an unbroken run, except the
run-time fields (``time_s`` per seed, the summary's two times) and the output folder named in the
configuration; complete seeds are skipped with one printed line and never rewritten; leftovers of a
complete seed are removed; the summary gives the wall time of the last command and the total compute
time (decision #10, F-0015); a resume after a code change is allowed, gives no warning, and each run file
keeps its own commit (decision #9, F-0014).  The seed states themselves, partial (a) and (b), and E9 with
the folder left byte for byte are tested in ``test_hardening.py`` (``test_seed_states``,
``test_partial_seeds_rerun``, ``test_e9_refuses_and_never_deletes``).
Run from the repository root:  python3 -m pytest -q tests/gatool/test_resume.py
"""
import json
import os
import signal
import subprocess
import sys
import time

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import gatool  # noqa: E402
from gatool import runner  # noqa: E402

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SHORT = {"pop_size": 10, "n_gen": 3, "n_cycles": 2}
SEEDS = [0, 1, 2]


def short(out, seeds=SEEDS, variant="ref"):
    """The short configuration (S§8.3) writing into folder out, one worker."""
    return gatool.config(variant=variant, seeds=list(seeds), ga=dict(SHORT), run={"workers": 1, "out": str(out)})


def run_json(path):
    """A run file's JSON without the fields that may differ between two runs of the same seed: its run
    time and the output folder (spec Section 8.4, item 9)."""
    d = json.loads(path.read_text())
    d.pop("time_s")
    d["config"]["run"].pop("out")
    return d


def run_text(path):
    """A run text file without its run-time line."""
    return [x for x in path.read_text().splitlines() if not x.startswith("run time ")]


def summary_json(path):
    """summary.json without its run-time fields and output folder."""
    d = json.loads(path.read_text())
    for k in ("wall_time_last_command_s", "compute_time_s"):
        d.pop(k)
    d["stats"].pop("time_s")
    d["config"]["run"].pop("out")
    for r in d["rows"]:
        r.pop("time_s")
    return d


def summary_text(path):
    """summary.txt without the line of the two times and without each row's run time (last column)."""
    lines = path.read_text().splitlines()
    return [lines[0]] + [x.rsplit(None, 1)[0] if x[:4].strip().isdigit() else x for x in lines[2:]]


def assert_same_as_unbroken(r, u):
    """Folder r holds the same files as the unbroken run's folder u, equal apart from the run-time fields."""
    assert sorted(os.listdir(r)) == sorted(os.listdir(u))
    for s in SEEDS:
        assert run_json(r / f"run_seed{s}.json") == run_json(u / f"run_seed{s}.json"), s
        assert run_text(r / f"run_seed{s}.txt") == run_text(u / f"run_seed{s}.txt"), s
    assert summary_json(r / "summary.json") == summary_json(u / "summary.json")
    assert summary_text(r / "summary.txt") == summary_text(u / "summary.txt")


@pytest.fixture(scope="module")
def unbroken(tmp_path_factory):
    """Folder of an unbroken short run, seeds 0 to 2."""
    out = tmp_path_factory.mktemp("unbroken") / "run"
    gatool.run(short(out))
    return out


def test_stop_and_resume_equals_unbroken(tmp_path, unbroken, monkeypatch, capsys):
    """A run stopped while seed 2 was writing (its text file written, its JSON file not), then repeated:
    seeds 0 and 1 are skipped with one line each and their files are not rewritten; seed 2 (partial) runs
    from scratch; every file equals the unbroken run's apart from the run-time fields."""
    out = tmp_path / "run"
    real = runner._seed

    def stop_at_seed_2(cfg, seed, *rest):
        """Behaves as runner._seed, but at seed 2 leaves its text file and stops the process."""
        if seed == 2:
            (out / "run_seed2.txt").write_text("half written")
            raise KeyboardInterrupt
        return real(cfg, seed, *rest)
    monkeypatch.setattr(runner, "_seed", stop_at_seed_2)
    with pytest.raises(KeyboardInterrupt):
        gatool.run(short(out))
    monkeypatch.setattr(runner, "_seed", real)
    assert not (out / "run_seed2.json").exists() and not (out / "summary.json").exists()
    kept = {fn: (out / fn).read_bytes() for fn in ("run_seed0.json", "run_seed0.txt", "run_seed1.json", "run_seed1.txt")}
    capsys.readouterr()
    rows = gatool.run(short(out))
    printed = capsys.readouterr().out
    for s in (0, 1):
        assert printed.count(f"seed {s}: complete in {out}; skipped") == 1, printed
    assert "seed 2: complete" not in printed
    assert {fn: (out / fn).read_bytes() for fn in kept} == kept          # complete seeds not rewritten
    assert [r["seed"] for r in rows] == SEEDS and not any("error" in r for r in rows)
    assert_same_as_unbroken(out, unbroken)


def test_killed_process_resumes(tmp_path, unbroken):
    """A real stop: the command-line run is killed (SIGKILL) once seed 0 is complete, at whatever point seed
    1 has reached; the same command again completes the folder, equal to the unbroken run's apart from
    the run-time fields."""
    out = tmp_path / "run"
    cmd = [sys.executable, "-m", "gatool", "run", "--variant", "ref", "--seeds", "0-2", "--workers", "1",
           "--out", str(out), "--set", "ga.pop_size=10", "--set", "ga.n_gen=3", "--set", "ga.n_cycles=2"]
    p = subprocess.Popen(cmd, cwd=SRC, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    t_end = time.time() + 300
    while not (out / "run_seed0.json").exists() and p.poll() is None and time.time() < t_end:
        time.sleep(0.01)
    os.kill(p.pid, signal.SIGKILL)
    p.wait()
    assert not (out / "summary.json").exists(), "the run finished before it could be killed"
    r = subprocess.run(cmd, cwd=SRC, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert "seed 0: complete" in r.stdout
    assert_same_as_unbroken(out, unbroken)


def test_complete_seed_leftovers_removed(tmp_path, unbroken):
    """A complete seed is skipped even when a temporary file and an error file of it are left in the
    folder (for example from a stop during an earlier rerun); both are removed and its run file is kept."""
    out = tmp_path / "run"
    out.mkdir()
    for fn in ("run_seed0.json", "run_seed0.txt"):
        (out / fn).write_bytes((unbroken / fn).read_bytes())
    (out / "run_seed0.json.tmp").write_text('{"config_hash"')
    (out / "run_seed0.error.txt").write_text("old traceback")
    before = (out / "run_seed0.json").read_bytes()
    gatool.run(short(out, seeds=[0]))
    assert sorted(os.listdir(out)) == ["run_seed0.json", "run_seed0.txt", "summary.json", "summary.txt"]
    assert (out / "run_seed0.json").read_bytes() == before


def test_summary_times(tmp_path, unbroken):
    """The summary gives the wall time of the last command, labelled so, and the total compute time, the
    sum of time_s over the seeds it covers (decision #10).  After a command that only adds seed 2 to a
    folder holding seeds 0 and 1, the compute time still covers all three seeds and the wall time is
    the last command's."""
    summ = json.loads((unbroken / "summary.json").read_text())
    times = [json.loads((unbroken / f"run_seed{s}.json").read_text())["time_s"] for s in SEEDS]
    assert summ["compute_time_s"] == pytest.approx(sum(times), rel=1e-12)
    assert summ["wall_time_last_command_s"] >= max(times) and "wall_time_s" not in summ
    text = (unbroken / "summary.txt").read_text()
    assert "wall time of the last command" in text and "total compute time" in text
    out = tmp_path / "run"
    out.mkdir()
    for s in (0, 1):
        for e in ("json", "txt"):
            (out / f"run_seed{s}.{e}").write_bytes((unbroken / f"run_seed{s}.{e}").read_bytes())
    gatool.run(short(out))                                               # runs seed 2 only
    summ2 = json.loads((out / "summary.json").read_text())
    t2 = json.loads((out / "run_seed2.json").read_text())["time_s"]
    assert summ2["seeds"] == SEEDS
    assert summ2["compute_time_s"] == pytest.approx(times[0] + times[1] + t2, rel=1e-12)
    assert summ2["wall_time_last_command_s"] >= t2


def test_resume_after_code_change(tmp_path, monkeypatch, capsys):
    """A resume after the code changed (another git commit) is neither refused nor warned about; each run
    file keeps the commit that made it (decision #9, F-0014)."""
    out = tmp_path / "run"
    monkeypatch.setattr(runner, "git_commit", lambda: "a" * 40)
    gatool.run(short(out, seeds=[0]))
    first = capsys.readouterr().out
    monkeypatch.setattr(runner, "git_commit", lambda: "b" * 40)
    rows = gatool.run(short(out, seeds=[0, 1]))
    second = capsys.readouterr().out
    assert not any("error" in r for r in rows)
    recs = [json.loads((out / f"run_seed{s}.json").read_text()) for s in (0, 1)]
    assert [r["git_commit"] for r in recs] == ["a" * 40, "b" * 40]
    # no warning added by the resume (W4's text names the seed count, so only the codes are compared)
    assert [c for c, _ in recs[0]["warnings"]] == [c for c, _ in recs[1]["warnings"]]
    codes = lambda text: sorted(x.split(":")[0] for x in text.splitlines() if x.startswith("warning "))  # noqa: E731
    assert codes(first) == codes(second)
    assert json.loads((out / "summary.json").read_text())["seeds"] == [0, 1]
