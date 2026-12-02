"""Test set-up for the model's own tests (SPEC-TECH-001 10.1 items 1 to 3, 9.8 check 4).

What it does, in order, when pytest loads it:

1. **Own process (10.1 item 3).** If the GA package ``ssga`` (or any ``ssga.*`` module) is already in
   ``sys.modules``, it stops the run with ``pytest.exit``: a module already imported cannot be
   blocked, so the run could not show that the model stands alone.
2. **Path rule (10.1 item 1).** It puts the parent folder of the ``toybwr`` folder first on
   ``sys.path``, so the tests find the package with no install file and from any working directory.
3. **Blocker (10.1 item 2).** It installs a ``sys.meta_path`` finder that raises
   ``ModuleNotFoundError`` for ``ssga`` and every ``ssga.*`` module, so no test can import GA code.

Assumptions: the folder layout is ``<parent>/toybwr/tests/conftest.py``.
"""
import importlib.abc
import os
import sys

import pytest

#: The GA package that the model must never import (AC-15).
BLOCKED = "ssga"
#: Message of 10.1 item 3, word for word.
OWN_PROCESS_MESSAGE = ("toybwr tests must run in their own process (ssga is already imported): "
                       "python -m pytest toybwr/tests")


def _is_blocked(name):
    """Return True for ``ssga`` and every ``ssga.*`` module name."""
    return name == BLOCKED or name.startswith(BLOCKED + ".")


class SsgaBlocker(importlib.abc.MetaPathFinder):
    """A ``sys.meta_path`` finder that refuses to find the GA package.

    ``find_spec`` raises ``ModuleNotFoundError`` for ``ssga`` and ``ssga.*`` and returns None for
    every other name, so the normal finders handle them.
    """

    def find_spec(self, fullname, path=None, target=None):
        """Raise ``ModuleNotFoundError`` for a blocked name; otherwise return None.

        Args:
            fullname: the fully qualified module name being imported.
            path, target: unused (finder protocol).

        Raises:
            ModuleNotFoundError: for ``ssga`` and every ``ssga.*`` module.
        """
        if _is_blocked(fullname):
            raise ModuleNotFoundError(f"No module named {fullname!r} (blocked: the toybwr tests run "
                                      "without the GA code, SPEC-TECH-001 9.8)", name=fullname)
        return None


_already = sorted(n for n in sys.modules if _is_blocked(n))
if _already:
    pytest.exit(OWN_PROCESS_MESSAGE, returncode=4)

#: The folder that holds the ``toybwr`` folder.
PACKAGE_PARENT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if sys.path[:1] != [PACKAGE_PARENT]:
    sys.path.insert(0, PACKAGE_PARENT)

if not any(isinstance(f, SsgaBlocker) for f in sys.meta_path):
    sys.meta_path.insert(0, SsgaBlocker())
