"""Metadata of the final baseline ``_2.0.0`` (SPEC-COMP-M4.12-FINAL v1.1 sections 2, 3 and 4;
SPEC-TECH-001 7.3 and 7.6; finding F-0311 item 2, dispatch D-0025; from T2, SPEC-COMP-M4.13-CELLS 7,
dispatch D-0036: 2.0.0 carries the numbers of ``2.0.0-dev.2``, decisions #18 to #20).

What it checks
    * The final baseline pair ``bwr_toy_regression_baseline_2.0.0.npz`` and ``.json`` is in
      ``toybwr/tests/data/`` once the running version is 2.0.0 or later (it stays there, 7.6).
    * Its metadata pins the final version: ``model_version`` ``2.0.0``, the identifier
      ``bwr-toy-2.0.0+data.<h1>`` with the hot worth step's 240-core hash, and the final commit A
      of 2.0.0 (``48d33fd``, D-0036; FINAL 4). The first 2.0.0 baseline (commit A ``7975a4e``,
      numbers of ``2.0.0-dev.1``) was replaced at T2, when decision #18 folded the corrected control
      cells into 2.0.0.
    * Its ``decision`` cites decision #16 with #12 (1) (FINAL 3), and #18 to #20 (the control-cell
      step, CELLS 7). It does not cite #3: #3 is the hot worth step's decision, recorded in the step
      baseline ``_2.0.0-dev.1``.
    * Its data hashes are those of the hot worth step (FINAL 2: no data file changes; decision #20:
      no data change for the cells).
    * Against the step baseline ``_2.0.0-dev.2``, the step it carries, only the fields that FINAL 3
      allows differ.
    * While the running version is ``2.0.0``, the identifier equals the running model's own and the
      data hashes equal ``RELEASED_DATA_SHA256``.

Assumptions
    Imports only ``toybwr`` (the model-side rule of SPEC-TECH-001 9.8). The baseline files never
    change once committed (7.6), so pinning commit A's full hash is safe. Array equality with the
    step baseline is FINAL 3's check (CALC-014 and the lock); this file checks metadata only.
"""
import json
import os
import re

import pytest

import toybwr

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
FINAL = "2.0.0"
STEP = "2.0.0-dev.2"          # T2 (CELLS 7): 2.0.0 carries 2.0.0-dev.2's numbers (was 2.0.0-dev.1)
FINAL_JSON = os.path.join(DATA, f"bwr_toy_regression_baseline_{FINAL}.json")
FINAL_NPZ = os.path.join(DATA, f"bwr_toy_regression_baseline_{FINAL}.npz")
STEP_JSON = os.path.join(DATA, f"bwr_toy_regression_baseline_{STEP}.json")
#: Commit A of the final version: the commit the final baseline was generated from (FINAL 4). From T2
#: (D-0036) it is the final commit A after the control-cell step, ``48d33fd``; before, T-M4.12-5's ``7975a4e``.
COMMIT_A = "48d33fdcf45ebe4afb1c9aea9de1182836ee55c3"
#: The B0 commit (SPEC-TECH-001 7.3).
B0_COMMIT = "2de313f9fd1ecc6d00c83d6e9f746afc47066b52"
#: Data hashes (5.3) of the hot worth step's three files; 2.0.0 changes no data file (FINAL 2).
STEP_DATA_SHA256 = {
    "bwr_toy_data.json": "4b40e548443b20a02fc84f534c582cc62347b86913117f5581af29a10bedfd74",
    "bwr_toy_data_560.json": "563ac062b072ae4e170543dda6ef6be8d4c64dca175705f82a683f297943c1ed",
    "bwr_toy_data_764.json": "7aee4f6596df19ee1700d248365670b9eec35d869073ca36e0105dea2885fe16",
}
#: The identifier of the 240 core at 2.0.0 (FINAL 2: ``bwr-toy-2.0.0+data.<h1>``).
FINAL_IDENTIFIER = "bwr-toy-2.0.0+data." + STEP_DATA_SHA256["bwr_toy_data.json"][:12]
#: Metadata fields that may differ from the step baseline (FINAL 3, v1.1): the run's own fields and
#: the environment fields of SPEC-TECH-001 7.3.
MAY_DIFFER = {"identifier", "model_version", "date_utc", "commit", "decision",
              "python", "numpy", "scipy", "platform", "machine", "blas"}


def _at_least_final():
    """Return True when the running ``MODEL_VERSION`` is 2.0.0 or a later release.

    A pre-release of 2.0.0 (``2.0.0-dev.N``) and every 1.x version come before 2.0.0, so they return
    False. A missing or unparsable version also returns False.
    """
    v = getattr(toybwr, "MODEL_VERSION", None)
    m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)(-.+)?", v or "")
    if not m:
        return False
    core = tuple(int(x) for x in m.groups()[:3])
    # A pre-release sorts before its release (semantic versioning), so 2.0.0-dev.1 < 2.0.0.
    return core > (2, 0, 0) or (core == (2, 0, 0) and m.group(4) is None)


def _need_final():
    """Skip before 2.0.0: the final baseline is added by commit B of the final version (FINAL 4)."""
    if not _at_least_final():
        pytest.skip("the final baseline _2.0.0 exists from 2.0.0 on (SPEC-COMP-M4.12-FINAL 4)")


def _load(path):
    """Return the JSON metadata dict at ``path``."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def test_final_baseline_pair_present():
    """7.6, FINAL 2 change 2: from 2.0.0 on, both files of the final baseline are present."""
    _need_final()
    assert os.path.isfile(FINAL_NPZ) and os.path.isfile(FINAL_JSON)


def test_final_baseline_version_and_identifier():
    """FINAL 2 and 3: ``model_version`` is ``2.0.0`` and the identifier is ``bwr-toy-2.0.0+data.<h1>``,
    with the same ``+data`` part as the step baseline."""
    _need_final()
    m = _load(FINAL_JSON)
    assert m["model_version"] == FINAL
    assert m["identifier"] == FINAL_IDENTIFIER, m["identifier"]
    assert m["identifier"].split("+", 1)[1] == _load(STEP_JSON)["identifier"].split("+", 1)[1]


def test_final_baseline_commit_is_commit_a():
    """FINAL 3 and 4: the metadata names commit A (``48d33fd`` from T2), the commit it was generated from."""
    _need_final()
    c = _load(FINAL_JSON)["commit"]
    assert re.fullmatch(r"[0-9a-f]{40}", c) and c != B0_COMMIT
    assert c == COMMIT_A


def test_final_baseline_cites_decision_16():
    """FINAL 3: the decision is #16, with #12 (1), and from T2 #18 to #20 (CELLS 7); #3 (the hot
    worth step's decision) is not cited."""
    _need_final()
    d = _load(FINAL_JSON)["decision"]
    assert d.startswith("#16"), d
    assert re.search(r"#12 \(1\)", d), d
    assert re.search(r"#18 to #20", d), d
    assert not re.search(r"#3\b", d), d


def test_final_baseline_data_hashes():
    """FINAL 2: no data file changes, so the data hashes are the hot worth step's."""
    _need_final()
    files = _load(FINAL_JSON)["data_files"]
    assert {k: v["sha256_canonical"] for k, v in files.items()} == STEP_DATA_SHA256


def test_final_baseline_only_allowed_fields_differ():
    """FINAL 3 (v1.1, F-0305 item 1): against the step baseline (``_2.0.0-dev.2`` from T2) the same
    fields exist, and only the run's own fields and the environment fields may differ."""
    _need_final()
    final, step = _load(FINAL_JSON), _load(STEP_JSON)
    assert set(final) == set(step)
    differ = {k for k in final if final[k] != step[k]}
    assert differ <= MAY_DIFFER, sorted(differ - MAY_DIFFER)


def test_final_baseline_matches_running_version():
    """7.6: at ``2.0.0`` the baseline's identifier is the running model's (shipped 240 file, no
    ``.local``) and ``RELEASED_DATA_SHA256`` is unchanged from the hot worth step."""
    if getattr(toybwr, "MODEL_VERSION", None) != FINAL:
        pytest.skip("checked only while the running version is 2.0.0")
    assert toybwr.MODEL_VERSION == _load(FINAL_JSON)["model_version"]
    assert dict(toybwr.RELEASED_DATA_SHA256) == STEP_DATA_SHA256
    assert toybwr.ToyBWR().version == FINAL_IDENTIFIER
