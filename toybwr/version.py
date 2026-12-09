"""Version stamp of the toy BWR model (SPEC-TECH-001 5; SPEC-COMP-M4.4-STAMP 3).

* ``MODEL_VERSION``: the code-and-physics version, semantic versioning with an optional ``-dev.N``
  pre-release part (5.1, 5.6). ``__version__`` is the same object.
* ``RELEASED_DATA_SHA256``: {base name: data hash} of the three data files of the running version
  (SPEC-COMP-M4.4-STAMP 3.1). It is a literal, so importing the package reads no data file (9.3), and
  it is replaced, not extended, when a version changes the data (7.6).
* ``data_sha256(data)``: the canonical data hash of a loaded data dict (5.3).
* ``_identifier(sha, released, fresh_types=None)``: the identifier
  ``bwr-toy-<MODEL_VERSION>+data.<12 hex>[.types.<12 hex>][.local]`` (5.1; the selection part from
  2.1.0, SPEC-COMP-MC01-FUELLIB 3.6); ``ToyBWR`` adds ``.modified`` per result (5.4).

Nothing here may be changed at run time (SPEC-TECH-001 9.5 rule 4).
"""
import hashlib
import json

#: The code-and-physics version (SPEC-TECH-001 5.1, 5.6). 2.1.0: the fuel-type library and the
#: fresh-type selection (decisions #24 and #25; SPEC-COMP-MC01-FUELLIB 3.6). 2.2.0-dev.1 (internal):
#: the assembly loadings, a data change with no number moving (decisions #31 and #32;
#: SPEC-COMP-MC02-LOADINGS 3.6). 2.2.0 (MINOR): the uncapped cycle-length extrapolation, which moves
#: ``L_efpd`` only on the loadings that reached the old two-step cap, and the result keys
#: ``L_extrapolated`` and ``L_extrap_efpd`` (decision #33; SPEC-COMP-MC02-EXTRAP 3.7).
MODEL_VERSION = "2.2.0"
__version__ = MODEL_VERSION

#: Data hashes (5.3) of the data files of 2.2.0: the three files with the assembly loadings, the
#: ``loading_basis`` block and A/B ``gd2o3_wt_pct``, written by CALC-020
#: (``build/calcs/CALC-020-assembly-loadings.ipynb``; SPEC-COMP-MC02-LOADINGS 3.6), keyed by base name
#: so they cover both data folders. 2.1.0's hashes are replaced, not kept (7.6); they stay recorded in
#: the ``_2.1.0`` baseline metadata.
RELEASED_DATA_SHA256 = {
    "bwr_toy_data.json": "ad4809074f80290efd3df931c46881bc6bdbd8bc4c5d098aac4f31280ae077d3",
    "bwr_toy_data_560.json": "dcbc85aa4eff4281660888acb2018fafad8ce0b31100d494c7b121a3f32f1689",
    "bwr_toy_data_764.json": "8493e4f321f0e6cf79085d5490d34717672e1d0fa62eb692ab8bd6c5c0b86b0c",
}


def data_sha256(data):
    """Return the canonical data hash of a loaded data file (SPEC-TECH-001 5.3).

    SHA-256 of ``json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    allow_nan=False)`` encoded as UTF-8, where ``d`` is ``data`` without its top-level ``about`` key.

    Args:
        data: the loaded data dict. It is not changed (a shallow copy drops ``about``).

    Returns:
        The hash as 64 lower-case hex characters.

    Raises:
        ValueError: the dict holds NaN or an infinity (``allow_nan=False``); ``ToyBWR`` checks the
            file first, so a model build never meets this.
        TypeError: a value that JSON cannot encode.
    """
    d = {k: v for k, v in data.items() if k != "about"}
    text = json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _identifier(sha, released, fresh_types=None):
    """Return ``bwr-toy-<MODEL_VERSION>+data.<sha[:12]>``, plus the selection part and ``.local`` (5.1).

    Args:
        sha: the data hash (64 hex).
        released: True when the hash is one of ``RELEASED_DATA_SHA256``'s values.
        fresh_types: None for the default problem (no selection part); otherwise the problem's fresh
            types, sorted and expanded, which add ``.types.<12 hex>`` right after the data part, the hex
            being the first 12 characters of ``sha256(",".join(fresh_types))`` (SPEC-COMP-MC01-FUELLIB
            3.6).

    Returns:
        The identifier as a ``str``, for example ``bwr-toy-1.0.0+data.45cbb63666ac``. It has no
        ``.modified`` suffix; that is added per result (5.4).

    Raises:
        Nothing for a ``str`` ``sha`` and a list of ``str``; it assumes ``sha`` is the 64-hex data
        hash of 5.3.
    """
    sel = "" if fresh_types is None else \
        ".types." + hashlib.sha256(",".join(fresh_types).encode("utf-8")).hexdigest()[:12]
    return f"bwr-toy-{MODEL_VERSION}+data.{sha[:12]}{sel}" + ("" if released else ".local")
