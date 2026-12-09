"""Import-isolation tests of the model package (AC-15; SPEC-TECH-001 9.8 checks 1 to 3).

Each test names the spec item it checks. The checks travel with the model folder.

* Check 1 (fresh process): import and use ``toybwr`` in a new interpreter where ``ssga`` is
  importable on purpose, then list every ``ssga`` module in ``sys.modules``. None may appear.
* Check 2 (command line): ``python -X importtime -m toybwr ...`` must exit 0 and its import log
  must name no ``ssga`` module.
* Check 3 (static scan): no file under ``toybwr/`` imports ``ssga``, climbs above ``toybwr`` with a
  relative import, imports a ``ssga`` name by string, or holds a string literal that names ``ssga``
  (outside this file and ``conftest.py``).

Assumption: the folder layout is ``<parent>/toybwr/tests/test_isolation.py``; in the repository the
parent folder also holds ``ssga``.
"""
import ast
import os
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
PACKAGE_DIR = os.path.dirname(HERE)
PARENT = os.path.dirname(PACKAGE_DIR)
GA = "ssga"
#: Files allowed to name the GA package in a string (9.8 check 3).
ALLOWED_LITERAL_FILES = {os.path.join(HERE, "conftest.py"), os.path.join(HERE, "test_isolation.py")}

#: Script for check 1. It builds the three cores from the model's own data folder. SPEC-TECH-001 9.8
#: names ``core_data_path(n)``; that function is a 1.0.0 item that arrives at M4.3 (SPEC-TECH-001
#: 9.3 item 3), so until then the paths are built from ``DATA_PATH``'s folder (F-0173 item 5).
FRESH_SCRIPT = r"""
import os, sys
import numpy as np
import toybwr
folder = os.path.dirname(toybwr.DATA_PATH)
for name in ("bwr_toy_data.json", "bwr_toy_data_560.json", "bwr_toy_data_764.json"):
    m = toybwr.ToyBWR(os.path.join(folder, name))
    r = m.evaluate_patterns(m.decode(np.random.default_rng(0).random((2, m.n_cand))))
    assert r["L_efpd"].shape == (2,)
kmap = np.full((3, 3), 1.05)
kmap[2, 2] = np.nan
keff, flux, power = toybwr.solve_core(kmap, {"D": 1.3, "sigma_a": 0.013, "h": 15.24, "albedo": 0.85})
assert np.isfinite(keff)
print("GA_MODULES=" + ",".join(sorted(n for n in sys.modules if n == "%s" or n.startswith("%s."))))
""" % (GA, GA)


def _env():
    """Environment for a fresh interpreter: PYTHONPATH is the parent folder of ``toybwr`` only."""
    env = dict(os.environ)
    env["PYTHONPATH"] = PARENT
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        env.setdefault(v, "1")
    return env


def test_ga_package_is_importable_from_parent():
    """9.8 check 1 precondition: in this checkout the GA package sits next to ``toybwr``, so check 1
    is meaningful (the GA package could be imported, and must not be).

    Where the model was lifted out without the GA code, the precondition does not apply and the test
    passes without output. Before F-0344 it skipped there, and every model-only run printed a skip
    reason in internal terms; check 1 itself runs in both layouts, in the next test.
    """
    if not os.path.isdir(os.path.join(PARENT, GA)):
        return      # model-only layout: nothing to check here, and nothing to report (F-0344)


def test_fresh_process_imports_no_ga_module(tmp_path):
    """SPEC-TECH-001 9.8 check 1 (B-12.1): import, build three cores, evaluate, solve_core; no ``ssga``
    module in ``sys.modules``."""
    p = subprocess.run([sys.executable, "-c", FRESH_SCRIPT], cwd=str(tmp_path), env=_env(),
                       capture_output=True, text=True, timeout=600)
    assert p.returncode == 0, p.stderr[-2000:]
    line = [x for x in p.stdout.splitlines() if x.startswith("GA_MODULES=")]
    assert line == ["GA_MODULES="], f"GA modules were imported: {line}"


def test_fresh_process_with_selection_imports_no_ga_module(tmp_path):
    """SPEC-COMP-MC01-FUELLIB 7 T-17 (B-13.5): check 1 run once with ``fresh_types="all"``: a model built
    with a selection imports no ``ssga`` module."""
    script = FRESH_SCRIPT.replace("toybwr.ToyBWR(os.path.join(folder, name))",
                                  "toybwr.ToyBWR(os.path.join(folder, name), fresh_types=\"all\")")
    assert script != FRESH_SCRIPT
    p = subprocess.run([sys.executable, "-c", script], cwd=str(tmp_path), env=_env(),
                       capture_output=True, text=True, timeout=600)
    assert p.returncode == 0, p.stderr[-2000:]
    line = [x for x in p.stdout.splitlines() if x.startswith("GA_MODULES=")]
    assert line == ["GA_MODULES="], f"GA modules were imported: {line}"


@pytest.mark.parametrize("args", [["--random", "1", "--seed", "0"]], ids=["random1"])
def test_command_line_imports_no_ga_module(tmp_path, args):
    """SPEC-TECH-001 9.8 check 2 (B-3.8): ``python -X importtime -m toybwr --random 1 --seed 0`` exits 0
    and its import log names no ``ssga`` module."""
    p = subprocess.run([sys.executable, "-X", "importtime", "-m", "toybwr", *args], cwd=str(tmp_path),
                       env=_env(), capture_output=True, text=True, timeout=600)
    assert p.returncode == 0, p.stderr[-2000:]
    imported = [ln.rsplit("|", 1)[-1].strip() for ln in p.stderr.splitlines() if ln.startswith("import time:")]
    assert "toybwr" in imported, "the import log does not show toybwr; check the -X importtime output"
    bad = [n for n in imported if n == GA or n.startswith(GA + ".")]
    assert not bad, f"python -m toybwr imported GA modules: {bad}"


def _cli_has_option(option):
    """Return True when ``python -m toybwr --help`` lists ``option`` (a 1.0.0 option may be missing)."""
    p = subprocess.run([sys.executable, "-m", "toybwr", "--help"], cwd=PARENT, env=_env(),
                       capture_output=True, text=True, timeout=600)
    return p.returncode == 0 and option in p.stdout


def test_command_line_version_imports_no_ga_module(tmp_path):
    """SPEC-TECH-001 9.8 check 2, ``--version`` case (B-3.4, B-3.8); F-0173 item 1.

    The check runs as soon as ``python -m toybwr`` has the option; until then it skips, naming the
    M4.4 task that brings it, so the skip ends by itself at M4.4."""
    if not _cli_has_option("--version"):
        pytest.skip("--version is a 1.0.0 option that arrives with toybwr/version.py at M4.4 "
                    "(SPEC-TECH-001 3.6, 9.3 item 3)")
    p = subprocess.run([sys.executable, "-X", "importtime", "-m", "toybwr", "--version"], cwd=str(tmp_path),
                       env=_env(), capture_output=True, text=True, timeout=600)
    assert p.returncode == 0, p.stderr[-2000:]
    imported = [ln.rsplit("|", 1)[-1].strip() for ln in p.stderr.splitlines() if ln.startswith("import time:")]
    assert "toybwr" in imported
    bad = [n for n in imported if n == GA or n.startswith(GA + ".")]
    assert not bad, f"python -m toybwr --version imported GA modules: {bad}"


def _py_files():
    """Every ``.py`` file under the ``toybwr`` folder, tests included, sorted."""
    out = []
    for root, dirs, files in os.walk(PACKAGE_DIR):
        dirs[:] = sorted(d for d in dirs if d != "__pycache__")
        out += [os.path.join(root, f) for f in sorted(files) if f.endswith(".py")]
    return out


def _package_depth(path):
    """Number of package levels from ``toybwr`` down to the module's own package (toybwr itself = 1)."""
    rel = os.path.relpath(os.path.dirname(path), PARENT)
    return len(rel.split(os.sep))


def scan_file(path, text=None):
    """Return the 9.8 check 3 violations of one file as ``"<file>:<line>: <what>"`` strings.

    Args:
        path: a ``.py`` file under ``toybwr/`` (sets the package depth and the allow-list).
        text: the source to parse; None reads ``path`` (the self-test passes planted text).

    Returns:
        A list of messages; empty when the file passes.

    Raises:
        SyntaxError: if the file does not parse.
    """
    if text is None:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    tree = ast.parse(text, filename=path)
    rel = os.path.relpath(path, PARENT)
    depth = _package_depth(path)
    msgs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name == GA or a.name.startswith(GA + "."):
                    msgs.append(f"{rel}:{node.lineno}: import {a.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if node.level == 0 and (mod == GA or mod.startswith(GA + ".")):
                msgs.append(f"{rel}:{node.lineno}: from {mod} import ...")
            if node.level > depth:
                # level 1 is the module's own package; a level above the depth leaves toybwr
                msgs.append(f"{rel}:{node.lineno}: relative import of level {node.level} climbs above toybwr")
        elif isinstance(node, ast.Call):
            fn = node.func
            name = fn.attr if isinstance(fn, ast.Attribute) else getattr(fn, "id", "")
            if name in ("import_module", "__import__") and node.args:
                a0 = node.args[0]
                if isinstance(a0, ast.Constant) and isinstance(a0.value, str) and a0.value.startswith(GA):
                    msgs.append(f"{rel}:{node.lineno}: {name}({a0.value!r})")
        if (isinstance(node, ast.Constant) and isinstance(node.value, str) and GA in node.value
                and path not in ALLOWED_LITERAL_FILES):
            msgs.append(f"{rel}:{node.lineno}: string literal names {GA!r}")
    return msgs


def test_static_scan_finds_no_ga_reference():
    """SPEC-TECH-001 9.8 check 3: the ``ast`` scan of every ``.py`` file under ``toybwr/`` is clean."""
    files = _py_files()
    assert os.path.join(PACKAGE_DIR, "model.py") in files
    msgs = [m for p in files for m in scan_file(p)]
    assert not msgs, "\n".join(msgs)


def test_static_scan_catches_planted_violations():
    """SPEC-TECH-001 9.8 check 3, self-test: the scan reports each kind of violation it must catch.
    The planted text is parsed in memory as if it were a module of ``toybwr``; nothing is written."""
    target = os.path.join(PACKAGE_DIR, "_planted_for_scan_test.py")
    bad = (f"import {GA}.bwr_toy\nfrom {GA} import problems\nfrom ... import x\n"
           f"import importlib\nimportlib.import_module('{GA}.problems')\np = '{GA}/data/x.json'\n")
    kinds = " | ".join(scan_file(target, text=bad))
    for want in (f"import {GA}.bwr_toy", f"from {GA} import", "climbs above toybwr", "import_module(",
                 "string literal"):
        assert want in kinds, f"scan missed {want!r}: {kinds}"


#: Top-level packages a ``toybwr`` module may import besides the standard library (B-0.3).
ALLOWED_THIRD_PARTY = {"numpy", "scipy"}
#: Test-only packages allowed in ``toybwr/tests/`` (the test runner itself).
ALLOWED_IN_TESTS = {"pytest", "toybwr"}
#: GA words that new names and messages in ``toybwr`` must not use (9.11, B-12.10).
GA_WORDS = ("population", "genome", "fitness", "generation")


def _top_level_imports(path):
    """Return {(top-level package, line)} of the absolute imports of one file."""
    with open(path, encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    out = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            out |= {(a.name.split(".")[0], node.lineno) for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            out.add((node.module.split(".")[0], node.lineno))
    return out


def test_imports_only_standard_library_numpy_scipy():
    """TP-03, B-0.3: every import under ``toybwr/`` is from the standard library, ``numpy`` or
    ``scipy`` (tests may also import ``pytest`` and ``toybwr``)."""
    std = set(sys.stdlib_module_names)
    bad = []
    for p in _py_files():
        extra = ALLOWED_IN_TESTS if os.sep + "tests" + os.sep in p else {"toybwr"}
        for top, line in sorted(_top_level_imports(p)):
            if top not in std and top not in ALLOWED_THIRD_PARTY and top not in extra:
                bad.append(f"{os.path.relpath(p, PARENT)}:{line}: imports {top}")
    assert not bad, "\n".join(bad)


def test_model_text_has_no_ga_words():
    """TP-43, SPEC-TECH-001 9.11, B-12.10: the names, docstrings and message strings of the model
    code (``toybwr/*.py``, tests excluded) contain no GA word (population, genome, fitness,
    generation). Frozen names (section 3) contain none of these words, so no exemption is needed."""
    bad = []
    for p in _py_files():
        if os.sep + "tests" + os.sep in p:
            continue
        with open(p, encoding="utf-8") as f:
            tree = ast.parse(f.read(), filename=p)
        for node in ast.walk(tree):
            texts = []
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                texts.append(node.value)
            elif isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                texts.append(node.name)
            elif isinstance(node, ast.Name):
                texts.append(node.id)
            elif isinstance(node, ast.arg):
                texts.append(node.arg)
            for t in texts:
                hits = [w for w in GA_WORDS if w in t.lower()]
                if hits:
                    bad.append(f"{os.path.relpath(p, PARENT)}:{getattr(node, 'lineno', '?')}: {hits}")
    assert not bad, "\n".join(bad)
