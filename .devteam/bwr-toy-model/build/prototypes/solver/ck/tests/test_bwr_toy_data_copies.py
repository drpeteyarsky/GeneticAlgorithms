"""Guard of the data copies (SPEC-TECH-001 9.2, B-12.6, B-5.6).

The canonical data files live in ``toybwr/data/``; ``ssga/data/`` holds byte-identical copies so that
every frozen ``ssga/data/...`` path keeps working. This test fails, naming both files, on any byte
difference. The hash check against ``RELEASED_DATA_SHA256`` arrives with ``toybwr/version.py`` at M4.4.
"""
import json
import os
import sys

import pytest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)
import toybwr  # noqa: E402
from ssga import bwr_toy as b  # noqa: E402

NAMES = ("bwr_toy_data.json", "bwr_toy_data_560.json", "bwr_toy_data_764.json")
#: Failure message of SPEC-TECH-001 9.2, word for word.
MESSAGE = ("ssga/data/{name} differs from toybwr/data/{name} (the canonical file): copy toybwr/data/{name} "
           "over ssga/data/{name}; data values change only with an approved version (SPEC-TECH-001 5.5)")


@pytest.mark.parametrize("name", NAMES)
def test_copy_is_byte_identical(name):
    """SPEC-TECH-001 9.2 guard test: ``ssga/data/<name>`` and ``toybwr/data/<name>`` have equal bytes."""
    ga = os.path.join(os.path.dirname(b.DATA_PATH), name)
    model = os.path.join(os.path.dirname(toybwr.DATA_PATH), name)
    with open(ga, "rb") as f1, open(model, "rb") as f2:
        assert f1.read() == f2.read(), MESSAGE.format(name=name)


def test_folders_hold_the_same_file_names():
    """SPEC-TECH-001 9.2: both folders hold the three shipped file names (and the copies exist)."""
    for folder in (os.path.dirname(b.DATA_PATH), os.path.dirname(toybwr.DATA_PATH)):
        assert set(NAMES) <= set(os.listdir(folder)), folder


def test_message_names_both_files():
    """SPEC-TECH-001 9.2, B-12.6: the failure message names both files and the fix."""
    msg = MESSAGE.format(name=NAMES[0])
    assert "ssga/data/bwr_toy_data.json" in msg and "toybwr/data/bwr_toy_data.json" in msg


def test_released_hashes():
    """SPEC-TECH-001 9.2, from M4.4: each of the six files hashes (``data_sha256``, 5.3) to
    ``RELEASED_DATA_SHA256[name]`` (F-0173 item 1).

    ``data_sha256`` takes a loaded data dict, not a path (SPEC-TECH-001 3.1, 5.3; F-0278 item 3), so
    each file is read with ``json.load`` and the dict is passed. The check runs as soon as ``toybwr``
    has both names; until then it skips, naming the M4.4 task that brings them.

    Raises:
        AssertionError: naming the file whose hash is not the released one.
    """
    if not (hasattr(toybwr, "RELEASED_DATA_SHA256") and hasattr(toybwr, "data_sha256")):
        pytest.skip("RELEASED_DATA_SHA256 and data_sha256 arrive with toybwr/version.py at M4.4 "
                    "(SPEC-TECH-001 9.3 item 3)")
    for folder in (os.path.dirname(b.DATA_PATH), os.path.dirname(toybwr.DATA_PATH)):
        for name in NAMES:
            p = os.path.join(folder, name)
            with open(p, encoding="utf-8") as f:
                data = json.load(f)
            assert toybwr.data_sha256(data) == toybwr.RELEASED_DATA_SHA256[name], p
