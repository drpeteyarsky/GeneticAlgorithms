"""Test set-up for the model's own tests (SPEC-TECH-001 10.1 items 1 to 3, 9.8 check 4).

What it does, in order, when pytest loads it:

1. **Own process (10.1 item 3).** If the GA package ``ssga`` (or any ``ssga.*`` module) is already in
   ``sys.modules``, it stops the run with ``pytest.exit``: a module already imported cannot be
   blocked, so the run could not show that the model stands alone.
2. **Path rule (10.1 item 1).** It puts the parent folder of the ``toybwr`` folder first on
   ``sys.path``, so the tests find the package with no install file and from any working directory.
3. **Blocker (10.1 item 2).** It installs a ``sys.meta_path`` finder that raises
   ``ModuleNotFoundError`` for ``ssga`` and every ``ssga.*`` module, so no test can import GA code.
4. **One BLAS thread (F-0274).** The B0 baseline was made with one BLAS thread, and the bit-identity
   checks of ``test_regression.py`` hold only then. It sets ``OMP_NUM_THREADS``,
   ``OPENBLAS_NUM_THREADS`` and ``MKL_NUM_THREADS`` to 1 (for every subprocess a test starts) and,
   because pytest imports the package ``toybwr`` (and so NumPy) before this file runs, it also sets
   the thread count of the OpenBLAS library that is already loaded (``pin_blas_threads``). The
   header of the pytest report states the result.

Assumptions: the folder layout is ``<parent>/toybwr/tests/conftest.py``. The runtime pin works for
the OpenBLAS builds that NumPy wheels ship (Linux, where ``/proc/self/maps`` lists the loaded
library); elsewhere the variables still apply when NumPy loads after them, for example in subprocesses.
"""
import ctypes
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
            # User terms (F-0344): no internal document id in a message a user can meet
            raise ModuleNotFoundError(f"No module named {fullname!r} (blocked: the model's own tests run "
                                      "without the GA code)", name=fullname)
        return None


#: Thread variables pinned to 1 (F-0274): B0 was made with one BLAS thread.
THREAD_VARIABLES = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")
#: Setter names of the OpenBLAS builds NumPy ships (scipy-openblas, 64- and 32-bit) and plain OpenBLAS.
_SETTERS = ("scipy_openblas_set_num_threads64_", "scipy_openblas_set_num_threads",
            "openblas_set_num_threads64_", "openblas_set_num_threads")


def pin_blas_threads():
    """Set every thread variable to 1 and limit an already-loaded OpenBLAS to one thread (F-0274).

    Returns:
        A short text for the report header: which library was limited, or why none was.

    Errors are not raised: if no loaded OpenBLAS is found (for example on a platform without
    ``/proc/self/maps``), the variables alone apply, and the text says so.
    """
    for v in THREAD_VARIABLES:
        os.environ[v] = "1"
    try:
        with open("/proc/self/maps", encoding="utf-8", errors="replace") as f:
            libs = sorted({ln.split()[-1] for ln in f if "openblas" in ln.lower() and "/" in ln})
    except OSError:
        return "thread variables set to 1; loaded OpenBLAS not inspected (no /proc/self/maps)"
    done = []
    for path in libs:
        try:
            lib = ctypes.CDLL(path)
        except OSError:
            continue
        for name in _SETTERS:
            if hasattr(lib, name):
                getattr(lib, name)(1)
                done.append(f"{os.path.basename(path)}:{name}(1)")
                break
    return "thread variables set to 1; " + (", ".join(done) if done else "no loaded OpenBLAS found")


BLAS_PIN = pin_blas_threads()


def pytest_report_header(config):
    """Show the BLAS thread pin (F-0274) at the top of the pytest report."""
    return f"toybwr tests: one BLAS thread ({BLAS_PIN})"


_already = sorted(n for n in sys.modules if _is_blocked(n))
if _already:
    pytest.exit(OWN_PROCESS_MESSAGE, returncode=4)

#: The folder that holds the ``toybwr`` folder.
PACKAGE_PARENT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if sys.path[:1] != [PACKAGE_PARENT]:
    sys.path.insert(0, PACKAGE_PARENT)

if not any(isinstance(f, SsgaBlocker) for f in sys.meta_path):
    sys.meta_path.insert(0, SsgaBlocker())
