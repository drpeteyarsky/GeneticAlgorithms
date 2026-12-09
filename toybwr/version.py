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
#: fresh-type selection (decisions #24 and #25; SPEC-COMP-MC01-FUELLIB 3.6).
MODEL_VERSION = "2.1.0"
__version__ = MODEL_VERSION

#: Data hashes (5.3) of the data files of 2.1.0: the three files with the 40 library fuel types and
#: the descriptor keys, written by CALC-017 (SPEC-COMP-MC01-FUELLIB 3.6, 3.9), keyed by base name so
#: they cover both data folders. 2.0.0's hashes are replaced, not kept (7.6); they stay recorded in
#: the ``_2.0.0`` baseline metadata.
RELEASED_DATA_SHA256 = {
    "bwr_toy_data.json": "2516412fdf2489f02c4c91f1e826191acad938f121d356a197ad4b231a9f523e",
    "bwr_toy_data_560.json": "1906666a42598b62a30c7bfbca207a1331561e643926dd0f7def307b6624d4d1",
    "bwr_toy_data_764.json": "a9f9b90bd3d71cbe2426dee40b249f3c695236d78852bee6c4462352d199c542",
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
