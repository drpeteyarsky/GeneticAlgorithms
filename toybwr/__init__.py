"""``toybwr``: the toy BWR core model as its own package (AC-15, SPEC-TECH-001 2.1 and 9).

The package imports nothing from any optimizer's code. Importing it builds no model, reads no data
file and registers nothing (SPEC-TECH-001 3.8, 9.3).

Public names (each is the object defined in ``toybwr.model`` or ``toybwr.cli``):

* ``ToyBWR``: the model class; ``ToyBWR()`` loads ``DATA_PATH``.
* ``DATA_PATH``: absolute path of the model's own 240-assembly data file, ``toybwr/data/``.
* ``kinf_two_mode``, ``build_operator``, ``dominance_estimate``, ``power_iteration``,
  ``solve_core``: the physics functions.
* ``main``: the command line (``python -m toybwr``).
* ``ToyBWRInputError``: the exception for bad inputs, a ``ValueError`` (``toybwr/checks.py``,
  SPEC-TECH-001 4.1).
* ``core_data_path(n_assemblies)``: the shipped data file of the 240, 560 or 764 core.
* ``MODEL_VERSION``, ``__version__`` (the same object), ``RELEASED_DATA_SHA256`` and
  ``data_sha256``: the version stamp (``toybwr/version.py``, SPEC-TECH-001 5).

To change or instrument the model, patch the name where it is defined, ``toybwr.model.<name>``
(SPEC-TECH-001 9.5).
"""
from .checks import ToyBWRInputError
from .version import MODEL_VERSION, RELEASED_DATA_SHA256, __version__, data_sha256
from .model import (DATA_PATH, ToyBWR, build_operator, core_data_path, dominance_estimate, kinf_two_mode,
                    power_iteration, solve_core)
from .cli import main

__all__ = ["DATA_PATH", "ToyBWR", "kinf_two_mode", "build_operator", "dominance_estimate",
           "power_iteration", "solve_core", "main", "ToyBWRInputError", "core_data_path",
           "MODEL_VERSION", "__version__", "RELEASED_DATA_SHA256", "data_sha256"]
