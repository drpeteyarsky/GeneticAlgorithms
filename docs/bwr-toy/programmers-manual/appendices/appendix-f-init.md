# Appendix F. `toybwr/__init__.py`

- Version 2.2.0, commit `56387cb` (`56387cb5943600fa8f157bd597e81aa8e42cc649`).
- SHA-256 of the whole file `toybwr/__init__.py` at the commit: `a0e59fa481f8b86a50aace530b0635979520512220007cd591d5c4324a5c2c90`.
- Lines 1 to 30 of 30.

This listing is exact for version 2.2.0 (commit `56387cb`).  It is generated from that commit by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

````{.listing}
 1  """``toybwr``: the toy BWR core model as its own package (AC-15, SPEC-TECH-001 2.1 and 9).
 2  
 3  The package imports nothing from any optimizer's code. Importing it builds no model, reads no data
 4  file and registers nothing (SPEC-TECH-001 3.8, 9.3).
 5  
 6  Public names (each is the object defined in ``toybwr.model`` or ``toybwr.cli``):
 7  
 8  * ``ToyBWR``: the model class; ``ToyBWR()`` loads ``DATA_PATH``.
 9  * ``DATA_PATH``: absolute path of the model's own 240-assembly data file, ``toybwr/data/``.
10  * ``kinf_two_mode``, ``build_operator``, ``dominance_estimate``, ``power_iteration``,
11    ``solve_core``: the physics functions.
12  * ``main``: the command line (``python -m toybwr``).
13  * ``ToyBWRInputError``: the exception for bad inputs, a ``ValueError`` (``toybwr/checks.py``,
14    SPEC-TECH-001 4.1).
15  * ``core_data_path(n_assemblies)``: the shipped data file of the 240, 560 or 764 core.
16  * ``MODEL_VERSION``, ``__version__`` (the same object), ``RELEASED_DATA_SHA256`` and
17    ``data_sha256``: the version stamp (``toybwr/version.py``, SPEC-TECH-001 5).
18  
19  To change or instrument the model, patch the name where it is defined, ``toybwr.model.<name>``
20  (SPEC-TECH-001 9.5).
21  """
22  from .checks import ToyBWRInputError
23  from .version import MODEL_VERSION, RELEASED_DATA_SHA256, __version__, data_sha256
24  from .model import (DATA_PATH, ToyBWR, build_operator, core_data_path, dominance_estimate, kinf_two_mode,
25                      power_iteration, solve_core)
26  from .cli import main
27  
28  __all__ = ["DATA_PATH", "ToyBWR", "kinf_two_mode", "build_operator", "dominance_estimate",
29             "power_iteration", "solve_core", "main", "ToyBWRInputError", "core_data_path",
30             "MODEL_VERSION", "__version__", "RELEASED_DATA_SHA256", "data_sha256"]
````
