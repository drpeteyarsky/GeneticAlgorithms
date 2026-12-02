"""Shipped data files of the model (SPEC-TECH-001 10.1 ``test_data_files.py``; B-1.1, B-4.1, B-4.3;
test plan M4 TP-06, TP-24, TP-25).

M4.10 part: every shipped file in ``toybwr/data/`` has a ``label`` for every fuel type (3.5, 3.10), and
every shipped file loads (with the load rules of v0). The 1.0.0 parts (``core_data_path`` at M4.3, the
load rules of section 4.2 and the hot worth of TP-41 at 2.0.0-dev.1) are checked when the model has
them and skipped, naming the milestone, until then.

Assumption: the shipped files are the three of 9.2 (240, 560 and 764 assemblies).
"""
import json
import os

import pytest

import toybwr

DATA_DIR = os.path.dirname(toybwr.DATA_PATH)
FILES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}


def _load(name):
    """The parsed JSON of one shipped file."""
    with open(os.path.join(DATA_DIR, name), encoding="utf-8") as f:
        return json.load(f)


def test_data_folder_holds_the_shipped_files():
    """9.2: ``toybwr/data/`` holds the three shipped files, and ``toybwr.DATA_PATH`` names the 240 file."""
    assert set(FILES.values()) <= set(os.listdir(DATA_DIR))
    assert os.path.basename(toybwr.DATA_PATH) == FILES[240] and os.path.isfile(toybwr.DATA_PATH)


@pytest.mark.parametrize("name", sorted(FILES.values()))
def test_every_fuel_type_has_a_label(name):
    """SPEC-TECH-001 3.5, 3.10 (labels part of 10.1): every fuel type of the file has a non-empty
    string ``label``."""
    ft = _load(name)["fuel_types"]
    assert ft, "no fuel types"
    for t, rec in sorted(ft.items()):
        assert isinstance(rec.get("label"), str) and rec["label"].strip(), f"{name}: fuel type {t} has no label"


def test_labels_agree_between_files():
    """3.5, 3.10: a fuel type has the same label in every shipped file (one inventory of types)."""
    labels = {n: {t: r["label"] for t, r in _load(n)["fuel_types"].items()} for n in FILES.values()}
    first = labels[FILES[240]]
    for n, lab in labels.items():
        for t in set(first) & set(lab):
            assert lab[t] == first[t], f"{n}: label of {t} differs"


@pytest.mark.parametrize("size, name", sorted(FILES.items()))
def test_every_shipped_file_loads(size, name):
    """B-4.1, B-4.3, TP-06, TP-24: ``ToyBWR(path)`` loads each shipped file and gives the core size
    the file is named for (4 x n_pos assemblies)."""
    m = toybwr.ToyBWR(os.path.join(DATA_DIR, name))
    assert 4 * m.n_pos == size


@pytest.mark.parametrize("size", sorted(FILES))
def test_core_data_path(size):
    """B-4.2, TP-25 (from M4.3): ``core_data_path(size)`` gives the shipped file in ``toybwr/data/``."""
    if not hasattr(toybwr, "core_data_path"):
        pytest.skip("core_data_path arrives at M4.3 (SPEC-TECH-001 9.3 item 3)")
    assert os.path.samefile(toybwr.core_data_path(size), os.path.join(DATA_DIR, FILES[size]))
