"""Metadata of the step baseline ``_2.0.0-dev.1`` and the kept B0 (SPEC-TECH-001 7.3 (a) and 7.6;
SPEC-COMP-M4.5-HOTWORTH 2 and 3; dispatch D-0022 item 2, T-M4.5-6).

What it checks
    * The step baseline pair ``bwr_toy_regression_baseline_2.0.0-dev.1.npz`` and ``.json`` is in
      ``toybwr/tests/data/`` once the model is at MAJOR 2 or later (it stays there at 2.0.0, 7.6).
    * Its metadata records the step's own version and identifier, a commit, the decision (#3) and the
      data hashes of the three files of the hot worth step.
    * While the running version is ``2.0.0-dev.1``, those data hashes equal ``RELEASED_DATA_SHA256``
      and the identifier equals the running model's own.
    * B0 (``_v0``) is kept, byte for byte as it was at the 1.0.0 tag (``b1f1c6f``), with no
      ``identifier`` or ``decision`` field (7.3 lists neither for B0).

Assumptions
    Imports only ``toybwr`` (the model-side rule of SPEC-TECH-001 9.8). The B0 byte hashes below are
    those of the two files at the 1.0.0 tag; they never change (7.6, "All baseline files stay").
"""
import hashlib
import json
import os
import re

import pytest

import toybwr

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
STEP = "2.0.0-dev.1"
STEP_JSON = os.path.join(DATA, f"bwr_toy_regression_baseline_{STEP}.json")
STEP_NPZ = os.path.join(DATA, f"bwr_toy_regression_baseline_{STEP}.npz")
#: The B0 commit (SPEC-TECH-001 7.3).
B0_COMMIT = "2de313f9fd1ecc6d00c83d6e9f746afc47066b52"
#: SHA-256 of the B0 files' bytes at the 1.0.0 tag (b1f1c6f); B0 is kept unchanged (7.6).
B0_BYTES_SHA256 = {
    "bwr_toy_regression_baseline_v0.json": "1526c53446ae3ff01557b9e6a380d3610e53154b4a7884b73acc771e5e115a9e",
    "bwr_toy_regression_baseline_v0.npz": "16462e6a3f1b18b1b5acf1cefa7f01e6d891ed7c03637eca58a419649f55b999",
}
#: Data hashes (5.3) of the hot worth step's three files (SPEC-COMP-M4.5-HOTWORTH 2 change 3).
STEP_DATA_SHA256 = {
    "bwr_toy_data.json": "4b40e548443b20a02fc84f534c582cc62347b86913117f5581af29a10bedfd74",
    "bwr_toy_data_560.json": "563ac062b072ae4e170543dda6ef6be8d4c64dca175705f82a683f297943c1ed",
    "bwr_toy_data_764.json": "7aee4f6596df19ee1700d248365670b9eec35d869073ca36e0105dea2885fe16",
}


def _major():
    """Return the MAJOR part of the running ``MODEL_VERSION`` (0 when the code has none)."""
    v = getattr(toybwr, "MODEL_VERSION", None)
    return 0 if v is None else int(v.split(".")[0])


def _need_step():
    """Skip before the hot worth step: at 1.x the step baseline does not exist yet."""
    if _major() < 2:
        pytest.skip("the step baseline _2.0.0-dev.1 exists from 2.0.0-dev.1 on (SPEC-TECH-001 7.6)")


def _meta():
    """Return the step baseline's metadata dict."""
    with open(STEP_JSON, encoding="utf-8") as f:
        return json.load(f)


def test_step_baseline_pair_present():
    """7.6: from MAJOR 2 on, both files of the step baseline are in ``toybwr/tests/data/``."""
    _need_step()
    assert os.path.isfile(STEP_NPZ) and os.path.isfile(STEP_JSON)


def test_step_baseline_version_identifier_commit():
    """7.3 (a), 7.6, HOTWORTH 3: the metadata names the step's version, a full identifier of the 5.1
    grammar for that version, and a 40-hex commit that is not the B0 commit."""
    _need_step()
    m = _meta()
    assert m["model_version"] == STEP
    assert re.fullmatch(r"bwr-toy-2\.0\.0-dev\.1\+data\.[0-9a-f]{12}", m["identifier"]), m["identifier"]
    assert m["identifier"].endswith(STEP_DATA_SHA256["bwr_toy_data.json"][:12])
    assert re.fullmatch(r"[0-9a-f]{40}", m["commit"]) and m["commit"] != B0_COMMIT


def test_step_baseline_cites_decision_3():
    """7.3 (a), HOTWORTH 3: the metadata cites the approving decision, #3 (with #16 as the note)."""
    _need_step()
    d = _meta()["decision"]
    assert re.search(r"#3\b", d), d
    assert "#16" in d, d


def test_step_baseline_data_hashes():
    """7.6, HOTWORTH 3: the metadata holds the canonical data hashes of the step's three files."""
    _need_step()
    files = _meta()["data_files"]
    assert {k: v["sha256_canonical"] for k, v in files.items()} == STEP_DATA_SHA256


def test_step_baseline_matches_running_version():
    """7.6: at ``2.0.0-dev.1`` the baseline's hashes are ``RELEASED_DATA_SHA256`` and its identifier is
    the running model's (shipped 240 file, no ``.local``)."""
    if getattr(toybwr, "MODEL_VERSION", None) != STEP:
        pytest.skip("applies only to an intermediate development version of the model, not to this version")
    m = _meta()
    assert dict(toybwr.RELEASED_DATA_SHA256) == STEP_DATA_SHA256
    assert toybwr.ToyBWR().version == m["identifier"]


@pytest.mark.parametrize("name", sorted(B0_BYTES_SHA256))
def test_b0_kept_unchanged(name):
    """7.6 ("All baseline files stay"), HOTWORTH 2: B0 is kept, byte for byte as at the 1.0.0 tag."""
    with open(os.path.join(DATA, name), "rb") as f:
        assert hashlib.sha256(f.read()).hexdigest() == B0_BYTES_SHA256[name]


def test_b0_metadata_has_no_step_fields():
    """7.3: B0's metadata records the B0 commit and has neither ``identifier`` nor ``decision``."""
    with open(os.path.join(DATA, "bwr_toy_regression_baseline_v0.json"), encoding="utf-8") as f:
        m = json.load(f)
    assert m["commit"] == B0_COMMIT
    assert "identifier" not in m and "decision" not in m
