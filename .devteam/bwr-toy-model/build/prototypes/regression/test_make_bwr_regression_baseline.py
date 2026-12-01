"""Regression tests for the F-0155 fix of the baseline generator (T-M3.1-11).

Frontmatter (C0)
    id: TEST-M3.1-GEN-F0155 · type: test-plan (test code) · author_role: test-engineer · milestone: M3
    version: 2 · status: in-review · owner: team
    change note (v2, D-0010): test 5 for F-0184.
    inputs: [findings/F-0155.md, findings/F-0184.md, SPEC-TECH-001 v5 (7.3, 7.6), make_bwr_regression_baseline.py, B0, v0 export]
    visible_to: [team-lead, test-engineer, engineer, architect, qa-reviewer]

What it checks (each test traces to F-0155 "How to check the fix" and SPEC-TECH-001 v5)
    1. ``default_tag`` gives the right-hand column of the F-0155 table, and ``check_tag`` refuses a
       plain 1.x baseline without ``--tag`` and any non-v0 tag without ``--decision`` (7.6, 7.3).
    2. A step baseline's metadata records ``identifier`` and ``decision`` (7.3 (a), 7.6).
    3. ``find_commit`` records the HEAD of a git worktree (7.3, 11.1 rule 5), still takes the
       commit from ``COMMIT.txt`` for the v0 export inside the workspace repository, and still
       refuses the workspace repository's own commit for that export.
    4. (slow, about 3 s) The generator run on the v0 export gives every array byte-equal to the
       stored B0, the same command-line text, and metadata equal to B0's except the date.
    5. (slow, about 3 s; F-0184) A plain run on a copy of the export, with no
       ``PYTHONDONTWRITEBYTECODE`` and no ``-B``, leaves no ``__pycache__`` anywhere in the copy.

How to run
    From ``build/prototypes/regression/``: ``PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q
    test_make_bwr_regression_baseline.py``. ``BWR_V0_EXPORT`` overrides the v0 export path (default
    ``../v0``). Test 3 needs ``git``; it builds its scratch repository in pytest's ``tmp_path``.

Assumptions
    The v0 export has a ``COMMIT.txt`` with a ``commit:`` line (T-M3.1-1). Nothing is written to
    the export or to the workspace repository.
"""
import json
import os
import shutil
import subprocess
import sys
import types

import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_bwr_regression_baseline as gen  # noqa: E402

V0 = os.path.abspath(os.environ.get("BWR_V0_EXPORT", os.path.join(HERE, "..", "v0")))
B0_STEM = os.path.join(HERE, "bwr_toy_regression_baseline_v0")


def fake_module(model_version=None, version_attr=None):
    """Return a stand-in model module with an optional ``MODEL_VERSION`` and ``ToyBWR.version``.

    Args:
        model_version: value of ``MODEL_VERSION``, or None to leave it out (main).
        version_attr: value of the instance attribute ``version``, or None to leave it out.
    """
    class ToyBWR:
        """Stand-in class: records the data path and sets ``version`` when asked."""

        def __init__(self, path):
            self.path = path
            if version_attr is not None:
                self.version = version_attr

    mod = types.SimpleNamespace(ToyBWR=ToyBWR, DATA_PATH="data.json")
    if model_version is not None:
        mod.MODEL_VERSION = model_version
    return mod


# --- 1. Tags (F-0155 item 1) ------------------------------------------------------------------

@pytest.mark.parametrize("mv, expected", [
    (None, "v0"),
    ("1.1.0", "1.1.0"),
    ("2.0.0-dev.1", "2.0.0-dev.1"),
    ("2.0.0-dev.2", "2.0.0-dev.2"),
    ("2.0.0", "2.0.0"),
])
def test_default_tag_is_the_full_version(mv, expected):
    """F-0155 table, right-hand column: the tag is ``MODEL_VERSION`` itself (v0 on main)."""
    assert gen.default_tag(fake_module(mv)) == expected


def test_two_dev_steps_get_different_files():
    """F-0155 item 1: dev.2's default tag must not overwrite dev.1's file."""
    assert gen.default_tag(fake_module("2.0.0-dev.1")) != gen.default_tag(fake_module("2.0.0-dev.2"))


def test_1_0_0_writes_no_new_file():
    """F-0155 table: 1.0.0 uses ``_v0``; without ``--tag`` the generator refuses to write."""
    with pytest.raises(gen.GeneratorError, match="_v0"):
        gen.check_tag(fake_module("1.0.0"), None, "any decision")


@pytest.mark.parametrize("mv", ["1.1.0", "1.2.3"])
def test_plain_1x_needs_explicit_tag(mv):
    """F-0155 recommendation: a plain 1.x baseline only with ``--tag`` (7.3 (b))."""
    with pytest.raises(gen.GeneratorError, match="7.3 \\(b\\)"):
        gen.check_tag(fake_module(mv), None, "D-xx")
    assert gen.check_tag(fake_module(mv), mv, "Team Lead approval, 7.3 (b)") == mv


@pytest.mark.parametrize("mv", ["2.0.0-dev.1", "2.0.0"])
def test_non_v0_tag_needs_decision(mv):
    """F-0155 item 2: ``--decision`` is required whenever the tag is not v0."""
    with pytest.raises(gen.GeneratorError, match="--decision"):
        gen.check_tag(fake_module(mv), None, None)
    assert gen.check_tag(fake_module(mv), None, "log/decisions.md #14") == mv


def test_v0_needs_no_decision():
    """B0 (main) needs neither ``--tag`` nor ``--decision``."""
    assert gen.check_tag(fake_module(None), None, None) == "v0"


# --- 2. Identifier (F-0155 item 2) --------------------------------------------------------------

def test_identifier_read_from_toybwr_version():
    """7.3 (a), 5.1: the identifier comes from ``ToyBWR(DATA_PATH).version`` when it exists."""
    ident = "bwr-toy-2.0.0-dev.1+data.0123abcd"
    assert gen.model_identifier(fake_module("2.0.0-dev.1", ident)) == ident
    assert gen.model_identifier(fake_module("2.0.0-dev.1")) is None


# --- 3. Commit (F-0155 item 3) ------------------------------------------------------------------

def _git(*args, cwd):
    """Run git with a fixed identity and return its standard output (raises on failure)."""
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid",
               GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.invalid")
    return subprocess.run(["git", *args], cwd=cwd, env=env, check=True, capture_output=True, text=True).stdout.strip()


@pytest.mark.skipif(shutil.which("git") is None, reason="git not installed")
def test_worktree_head_is_recorded(tmp_path):
    """F-0155 check 2: a run on a scratch worktree records the worktree's HEAD (``.git`` is a file)."""
    main = tmp_path / "main"
    main.mkdir()
    _git("init", "-q", cwd=main)
    (main / "a.txt").write_text("1\n")
    _git("add", "a.txt", cwd=main)
    _git("commit", "-q", "-m", "one", cwd=main)
    wt = tmp_path / "wt"
    _git("worktree", "add", "-q", "-b", "side", str(wt), cwd=main)
    (wt / "b.txt").write_text("2\n")
    _git("add", "b.txt", cwd=wt)
    _git("commit", "-q", "-m", "two", cwd=wt)
    assert (wt / ".git").is_file()
    head_wt, head_main = _git("rev-parse", "HEAD", cwd=wt), _git("rev-parse", "HEAD", cwd=main)
    assert head_wt != head_main
    assert gen.find_commit(str(wt)) == (head_wt, "git rev-parse HEAD")
    assert gen.find_commit(str(main)) == (head_main, "git rev-parse HEAD")
    # A plain folder inside a repository must not take that repository's commit.
    sub = main / "export"
    sub.mkdir()
    assert gen.find_commit(str(sub)) == (None, "unknown")


def test_v0_export_still_uses_commit_txt():
    """F-0155 check 3: the v0 export (inside the workspace repository) records COMMIT.txt's commit."""
    with open(os.path.join(V0, "COMMIT.txt"), encoding="utf-8") as f:
        expected = [ln.split(":", 1)[1].strip() for ln in f if ln.startswith("commit:")][0]
    assert gen.find_commit(V0) == (expected, "COMMIT.txt")


def test_commit_option_wins():
    """``--commit`` is used as given."""
    assert gen.find_commit(V0, "abc123") == ("abc123", "--commit")


# --- 4. B0 regenerates byte-equal (slow) --------------------------------------------------------

def test_b0_regenerates_byte_equal(tmp_path):
    """F-0155 check 3 and T-M3.1-11: B0 from the fixed generator equals the stored B0.

    Arrays: same names, dtype, shape and bytes. CLI text: identical. Metadata: equal to B0's
    except ``date_utc``, so the fix changes nothing in B0 by design.
    """
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.run([sys.executable, os.path.join(HERE, "make_bwr_regression_baseline.py"),
                        "--repo", V0, "--out", str(tmp_path)], env=env, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    new_stem = os.path.join(str(tmp_path), "bwr_toy_regression_baseline_v0")
    with np.load(B0_STEM + ".npz") as a, np.load(new_stem + ".npz") as b:
        assert sorted(a.files) == sorted(b.files)
        bad = [k for k in a.files
               if not (a[k].dtype == b[k].dtype and a[k].shape == b[k].shape and a[k].tobytes() == b[k].tobytes())]
    assert bad == []
    with open(B0_STEM + ".json", encoding="utf-8") as f:
        ja = json.load(f)
    with open(new_stem + ".json", encoding="utf-8") as f:
        jb = json.load(f)
    differ = sorted(k for k in set(ja) | set(jb) if ja.get(k) != jb.get(k))
    assert differ == ["date_utc"], differ


# --- 5. No bytecode in the export (F-0184, slow) ------------------------------------------------

def test_plain_run_writes_no_pycache_into_the_export(tmp_path):
    """F-0184: a plain run (caller without PYTHONDONTWRITEBYTECODE or -B) leaves the export as it was.

    The generator runs on a copy of the v0 export's ``ssga`` package and ``COMMIT.txt``, with the
    command-line cases on, so both the generator's own import and the CLI children are covered.
    """
    export = tmp_path / "export"
    shutil.copytree(os.path.join(V0, "ssga"), export / "ssga",
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    shutil.copy2(os.path.join(V0, "COMMIT.txt"), export / "COMMIT.txt")
    before = sorted(str(p.relative_to(export)) for p in export.rglob("*"))
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONDONTWRITEBYTECODE", "PYTHONPYCACHEPREFIX")}
    p = subprocess.run([sys.executable, os.path.join(HERE, "make_bwr_regression_baseline.py"),
                        "--repo", str(export), "--out", str(tmp_path / "out")],
                       env=env, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    assert list(export.rglob("__pycache__")) == [] and list(export.rglob("*.pyc")) == []
    assert sorted(str(p.relative_to(export)) for p in export.rglob("*")) == before
