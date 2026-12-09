"""pytest settings of the gatool tests: the ``slow`` marker (technical spec Section 9: long tests are marked
``slow`` and run at M4.4 and M5).  A slow test runs only when the environment variable GATOOL_SLOW is set
to 1; otherwise it is skipped with a message that says so.  Also the ``file_210`` fixture: a data file in
toybwr 2.1.0's format, made from the released one (tests 9a and 18)."""
import os

import pytest


def pytest_configure(config):
    """Register the slow marker."""
    config.addinivalue_line("markers", "slow: long test; runs only with GATOOL_SLOW=1")


def pytest_collection_modifyitems(config, items):
    """Skip every slow test unless GATOOL_SLOW=1."""
    if os.environ.get("GATOOL_SLOW") == "1":
        return
    skip = pytest.mark.skip(reason="slow test: set GATOOL_SLOW=1 to run it")
    for item in items:
        if "slow" in item.keywords:
            item.add_marker(skip)


@pytest.fixture
def file_210(tmp_path):
    """Factory of 2.1.0-format data files (technical spec Section 9, tests 9a and 18; F-0066).

    Returns a function ``make(core=240)`` that writes a copy of toybwr's released data file for that core
    without what toybwr 2.2.0 added (the ``loading_basis`` block, both loading keys of every record, and
    A's and B's ``gd2o3_wt_pct``, null at 2.1.0) into ``tmp_path`` and returns its path.  Apart from the
    ``about`` text, this equals toybwr 2.1.0's released file (checked at M4.1d on all three cores).  On a
    toybwr before 2.2.0 the released file already has this format, and the copy is the same.

    Raises:
        OSError if the released file cannot be read or the copy cannot be written.
    """
    import json

    from toybwr.model import core_data_path

    def make(core=240):
        """Write the 2.1.0-format copy of the released file of ``core``; return its path (str)."""
        with open(core_data_path(core)) as f:
            data = json.load(f)
        data.pop("loading_basis", None)
        for rec in data["fuel_types"].values():
            rec.pop("u235_kg_per_m", None)
            rec.pop("gd2o3_kg_per_m", None)
        for t in ("A", "B"):
            data["fuel_types"][t]["gd2o3_wt_pct"] = None
        path = tmp_path / f"bwr_toy_data_{core}_210format.json"
        path.write_text(json.dumps(data))
        return str(path)
    return make
