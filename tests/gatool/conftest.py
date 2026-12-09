"""pytest settings of the gatool tests: the ``slow`` marker (technical spec Section 9: long tests are marked
``slow`` and run at M4.4 and M5).  A slow test runs only when the environment variable GATOOL_SLOW is set
to 1; otherwise it is skipped with a message that says so."""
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
