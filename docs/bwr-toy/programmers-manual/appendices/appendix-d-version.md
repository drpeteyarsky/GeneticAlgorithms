# Appendix D. `toybwr/version.py`

- Version 2.1.0, commit `ea9583a` (`ea9583a50cfde9bcc8f824fd238ab7b048c60f79`).
- SHA-256 of the whole file `toybwr/version.py` at the commit: `741ea46bc33617bbd2dafda0e9a8be5089f39c20a7a3d35d0ffb4c1312de1e71`.
- Lines 1 to 77 of 77.

This listing is exact for version 2.1.0 (commit `ea9583a`).  It is generated from that commit by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

````{.listing}
 1  """Version stamp of the toy BWR model (SPEC-TECH-001 5; SPEC-COMP-M4.4-STAMP 3).
 2  
 3  * ``MODEL_VERSION``: the code-and-physics version, semantic versioning with an optional ``-dev.N``
 4    pre-release part (5.1, 5.6). ``__version__`` is the same object.
 5  * ``RELEASED_DATA_SHA256``: {base name: data hash} of the three data files of the running version
 6    (SPEC-COMP-M4.4-STAMP 3.1). It is a literal, so importing the package reads no data file (9.3), and
 7    it is replaced, not extended, when a version changes the data (7.6).
 8  * ``data_sha256(data)``: the canonical data hash of a loaded data dict (5.3).
 9  * ``_identifier(sha, released, fresh_types=None)``: the identifier
10    ``bwr-toy-<MODEL_VERSION>+data.<12 hex>[.types.<12 hex>][.local]`` (5.1; the selection part from
11    2.1.0, SPEC-COMP-MC01-FUELLIB 3.6); ``ToyBWR`` adds ``.modified`` per result (5.4).
12  
13  Nothing here may be changed at run time (SPEC-TECH-001 9.5 rule 4).
14  """
15  import hashlib
16  import json
17  
18  #: The code-and-physics version (SPEC-TECH-001 5.1, 5.6). 2.1.0: the fuel-type library and the
19  #: fresh-type selection (decisions #24 and #25; SPEC-COMP-MC01-FUELLIB 3.6).
20  MODEL_VERSION = "2.1.0"
21  __version__ = MODEL_VERSION
22  
23  #: Data hashes (5.3) of the data files of 2.1.0: the three files with the 40 library fuel types and
24  #: the descriptor keys, written by CALC-017 (SPEC-COMP-MC01-FUELLIB 3.6, 3.9), keyed by base name so
25  #: they cover both data folders. 2.0.0's hashes are replaced, not kept (7.6); they stay recorded in
26  #: the ``_2.0.0`` baseline metadata.
27  RELEASED_DATA_SHA256 = {
28      "bwr_toy_data.json": "2516412fdf2489f02c4c91f1e826191acad938f121d356a197ad4b231a9f523e",
29      "bwr_toy_data_560.json": "1906666a42598b62a30c7bfbca207a1331561e643926dd0f7def307b6624d4d1",
30      "bwr_toy_data_764.json": "a9f9b90bd3d71cbe2426dee40b249f3c695236d78852bee6c4462352d199c542",
31  }
32  
33  
34  def data_sha256(data):
35      """Return the canonical data hash of a loaded data file (SPEC-TECH-001 5.3).
36  
37      SHA-256 of ``json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
38      allow_nan=False)`` encoded as UTF-8, where ``d`` is ``data`` without its top-level ``about`` key.
39  
40      Args:
41          data: the loaded data dict. It is not changed (a shallow copy drops ``about``).
42  
43      Returns:
44          The hash as 64 lower-case hex characters.
45  
46      Raises:
47          ValueError: the dict holds NaN or an infinity (``allow_nan=False``); ``ToyBWR`` checks the
48              file first, so a model build never meets this.
49          TypeError: a value that JSON cannot encode.
50      """
51      d = {k: v for k, v in data.items() if k != "about"}
52      text = json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)
53      return hashlib.sha256(text.encode("utf-8")).hexdigest()
54  
55  
56  def _identifier(sha, released, fresh_types=None):
57      """Return ``bwr-toy-<MODEL_VERSION>+data.<sha[:12]>``, plus the selection part and ``.local`` (5.1).
58  
59      Args:
60          sha: the data hash (64 hex).
61          released: True when the hash is one of ``RELEASED_DATA_SHA256``'s values.
62          fresh_types: None for the default problem (no selection part); otherwise the problem's fresh
63              types, sorted and expanded, which add ``.types.<12 hex>`` right after the data part, the hex
64              being the first 12 characters of ``sha256(",".join(fresh_types))`` (SPEC-COMP-MC01-FUELLIB
65              3.6).
66  
67      Returns:
68          The identifier as a ``str``, for example ``bwr-toy-1.0.0+data.45cbb63666ac``. It has no
69          ``.modified`` suffix; that is added per result (5.4).
70  
71      Raises:
72          Nothing for a ``str`` ``sha`` and a list of ``str``; it assumes ``sha`` is the 64-hex data
73          hash of 5.3.
74      """
75      sel = "" if fresh_types is None else \
76          ".types." + hashlib.sha256(",".join(fresh_types).encode("utf-8")).hexdigest()[:12]
77      return f"bwr-toy-{MODEL_VERSION}+data.{sha[:12]}{sel}" + ("" if released else ".local")
````
