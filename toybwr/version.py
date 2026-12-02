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
MODEL_VERSION = "1.0.0"
__version__ = MODEL_VERSION

#: Data hashes (5.3) of the released data files of 1.0.0: the three files as they are at the B0
#: commit 2de313f9 (SPEC-COMP-M4.4-STAMP 3.1), keyed by base name so they cover both data folders.
RELEASED_DATA_SHA256 = {
    "bwr_toy_data.json": "45cbb63666ac2dfa8dfaa213f3720783686c09723f1056d770aa7106314cc8b1",
    "bwr_toy_data_560.json": "fc2c1902f102b3c06c391e7c22d27df68888094b851a74d5061b5bf921f139b4",
    "bwr_toy_data_764.json": "4aca1f6e37756e1b3192c86b124504c732fdbb8af2e9223db6c219c99ab2dfc7",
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
