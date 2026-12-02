"""Version stamp of the toy BWR model (SPEC-TECH-001 5; SPEC-COMP-M4.4-STAMP 3).

* ``MODEL_VERSION``: the code-and-physics version, semantic versioning with an optional ``-dev.N``
  pre-release part (5.1, 5.6). ``__version__`` is the same object.
* ``RELEASED_DATA_SHA256``: {base name: data hash} of the three data files of the running version
  (SPEC-COMP-M4.4-STAMP 3.1). It is a literal, so importing the package reads no data file (9.3), and
  it is replaced, not extended, when a version changes the data (7.6).
* ``data_sha256(data)``: the canonical data hash of a loaded data dict (5.3).
* ``_identifier(sha, released)``: the identifier ``bwr-toy-<MODEL_VERSION>+data.<12 hex>[.local]``
  (5.1); ``ToyBWR`` adds ``.modified`` per result (5.4).

Nothing here may be changed at run time (SPEC-TECH-001 9.5 rule 4).
"""
import hashlib
import json

#: The code-and-physics version (SPEC-TECH-001 5.1, 5.6).
MODEL_VERSION = "2.0.0-dev.1"
__version__ = MODEL_VERSION

#: Data hashes (5.3) of the data files of 2.0.0-dev.1: the three files with the hot blade worth
#: ``control.rod_worth_hot_dk_inf`` 0.22 (SPEC-TECH-001 5.6 step 2), keyed by base name so they cover
#: both data folders. 1.0.0's hashes (the B0 files, SPEC-COMP-M4.4-STAMP 3.1) are replaced, not kept (7.6).
RELEASED_DATA_SHA256 = {
    "bwr_toy_data.json": "4b40e548443b20a02fc84f534c582cc62347b86913117f5581af29a10bedfd74",
    "bwr_toy_data_560.json": "563ac062b072ae4e170543dda6ef6be8d4c64dca175705f82a683f297943c1ed",
    "bwr_toy_data_764.json": "7aee4f6596df19ee1700d248365670b9eec35d869073ca36e0105dea2885fe16",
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


def _identifier(sha, released):
    """Return ``bwr-toy-<MODEL_VERSION>+data.<sha[:12]>``, plus ``.local`` when not released (5.1).

    Args:
        sha: the data hash (64 hex).
        released: True when the hash is one of ``RELEASED_DATA_SHA256``'s values.

    Returns:
        The identifier as a ``str``, for example ``bwr-toy-1.0.0+data.45cbb63666ac``. It has no
        ``.modified`` suffix; that is added per result (5.4).

    Raises:
        Nothing for a ``str`` ``sha``; it assumes ``sha`` is the 64-hex data hash of 5.3.
    """
    return f"bwr-toy-{MODEL_VERSION}+data.{sha[:12]}" + ("" if released else ".local")
