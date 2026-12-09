# Appendix D. `toybwr/version.py`

- Version 2.2.0, commit `576c314` (`576c314f2d1a644bb950e01d6f88c56221a1fa87`).
- SHA-256 of the whole file `toybwr/version.py` at the commit: `dc786d643dc66563031dd94f772c618e3d4f1183ac97500b8de3a7a414402447`.
- Lines 1 to 82 of 82.

This listing is exact for version 2.2.0 (commit `576c314`).  It is generated from that commit by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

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
19  #: fresh-type selection (decisions #24 and #25; SPEC-COMP-MC01-FUELLIB 3.6). 2.2.0-dev.1 (internal):
20  #: the assembly loadings, a data change with no number moving (decisions #31 and #32;
21  #: SPEC-COMP-MC02-LOADINGS 3.6). 2.2.0 (MINOR): the uncapped cycle-length extrapolation, which moves
22  #: ``L_efpd`` only on the loadings that reached the old two-step cap, and the result keys
23  #: ``L_extrapolated`` and ``L_extrap_efpd`` (decision #33; SPEC-COMP-MC02-EXTRAP 3.7).
24  MODEL_VERSION = "2.2.0"
25  __version__ = MODEL_VERSION
26  
27  #: Data hashes (5.3) of the data files of 2.2.0: the three files with the assembly loadings, the
28  #: ``loading_basis`` block and A/B ``gd2o3_wt_pct``, written by CALC-020
29  #: (``build/calcs/CALC-020-assembly-loadings.ipynb``; SPEC-COMP-MC02-LOADINGS 3.6), keyed by base name
30  #: so they cover both data folders. 2.1.0's hashes are replaced, not kept (7.6); they stay recorded in
31  #: the ``_2.1.0`` baseline metadata.
32  RELEASED_DATA_SHA256 = {
33      "bwr_toy_data.json": "ad4809074f80290efd3df931c46881bc6bdbd8bc4c5d098aac4f31280ae077d3",
34      "bwr_toy_data_560.json": "dcbc85aa4eff4281660888acb2018fafad8ce0b31100d494c7b121a3f32f1689",
35      "bwr_toy_data_764.json": "8493e4f321f0e6cf79085d5490d34717672e1d0fa62eb692ab8bd6c5c0b86b0c",
36  }
37  
38  
39  def data_sha256(data):
40      """Return the canonical data hash of a loaded data file (SPEC-TECH-001 5.3).
41  
42      SHA-256 of ``json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
43      allow_nan=False)`` encoded as UTF-8, where ``d`` is ``data`` without its top-level ``about`` key.
44  
45      Args:
46          data: the loaded data dict. It is not changed (a shallow copy drops ``about``).
47  
48      Returns:
49          The hash as 64 lower-case hex characters.
50  
51      Raises:
52          ValueError: the dict holds NaN or an infinity (``allow_nan=False``); ``ToyBWR`` checks the
53              file first, so a model build never meets this.
54          TypeError: a value that JSON cannot encode.
55      """
56      d = {k: v for k, v in data.items() if k != "about"}
57      text = json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)
58      return hashlib.sha256(text.encode("utf-8")).hexdigest()
59  
60  
61  def _identifier(sha, released, fresh_types=None):
62      """Return ``bwr-toy-<MODEL_VERSION>+data.<sha[:12]>``, plus the selection part and ``.local`` (5.1).
63  
64      Args:
65          sha: the data hash (64 hex).
66          released: True when the hash is one of ``RELEASED_DATA_SHA256``'s values.
67          fresh_types: None for the default problem (no selection part); otherwise the problem's fresh
68              types, sorted and expanded, which add ``.types.<12 hex>`` right after the data part, the hex
69              being the first 12 characters of ``sha256(",".join(fresh_types))`` (SPEC-COMP-MC01-FUELLIB
70              3.6).
71  
72      Returns:
73          The identifier as a ``str``, for example ``bwr-toy-1.0.0+data.45cbb63666ac``. It has no
74          ``.modified`` suffix; that is added per result (5.4).
75  
76      Raises:
77          Nothing for a ``str`` ``sha`` and a list of ``str``; it assumes ``sha`` is the 64-hex data
78          hash of 5.3.
79      """
80      sel = "" if fresh_types is None else \
81          ".types." + hashlib.sha256(",".join(fresh_types).encode("utf-8")).hexdigest()[:12]
82      return f"bwr-toy-{MODEL_VERSION}+data.{sha[:12]}{sel}" + ("" if released else ".local")
````
