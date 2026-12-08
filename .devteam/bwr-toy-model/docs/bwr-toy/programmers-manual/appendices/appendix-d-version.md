# Appendix D. `toybwr/version.py`

- Tag `2.0.0`, commit `dbafa59` (`dbafa5964614b95a5d227829987c99d0d2407fb8`).
- SHA-256 of the whole file `toybwr/version.py` at the tag: `e97019f15a62d4aaef75d7f33a92fc05a1403c200b08aff73ace72327db288d4`.
- Lines 1 to 67 of 67.

This listing is exact for version 2.0.0.  It is generated from the tag by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

````{.listing}
 1  """Version stamp of the toy BWR model (SPEC-TECH-001 5; SPEC-COMP-M4.4-STAMP 3).
 2  
 3  * ``MODEL_VERSION``: the code-and-physics version, semantic versioning with an optional ``-dev.N``
 4    pre-release part (5.1, 5.6). ``__version__`` is the same object.
 5  * ``RELEASED_DATA_SHA256``: {base name: data hash} of the three data files of the running version
 6    (SPEC-COMP-M4.4-STAMP 3.1). It is a literal, so importing the package reads no data file (9.3), and
 7    it is replaced, not extended, when a version changes the data (7.6).
 8  * ``data_sha256(data)``: the canonical data hash of a loaded data dict (5.3).
 9  * ``_identifier(sha, released)``: the identifier ``bwr-toy-<MODEL_VERSION>+data.<12 hex>[.local]``
10    (5.1); ``ToyBWR`` adds ``.modified`` per result (5.4).
11  
12  Nothing here may be changed at run time (SPEC-TECH-001 9.5 rule 4).
13  """
14  import hashlib
15  import json
16  
17  #: The code-and-physics version (SPEC-TECH-001 5.1, 5.6).
18  MODEL_VERSION = "2.0.0"
19  __version__ = MODEL_VERSION
20  
21  #: Data hashes (5.3) of the data files of 2.0.0-dev.1: the three files with the hot blade worth
22  #: ``control.rod_worth_hot_dk_inf`` 0.22 (SPEC-TECH-001 5.6 step 2), keyed by base name so they cover
23  #: both data folders. 1.0.0's hashes (the B0 files, SPEC-COMP-M4.4-STAMP 3.1) are replaced, not kept (7.6).
24  RELEASED_DATA_SHA256 = {
25      "bwr_toy_data.json": "4b40e548443b20a02fc84f534c582cc62347b86913117f5581af29a10bedfd74",
26      "bwr_toy_data_560.json": "563ac062b072ae4e170543dda6ef6be8d4c64dca175705f82a683f297943c1ed",
27      "bwr_toy_data_764.json": "7aee4f6596df19ee1700d248365670b9eec35d869073ca36e0105dea2885fe16",
28  }
29  
30  
31  def data_sha256(data):
32      """Return the canonical data hash of a loaded data file (SPEC-TECH-001 5.3).
33  
34      SHA-256 of ``json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
35      allow_nan=False)`` encoded as UTF-8, where ``d`` is ``data`` without its top-level ``about`` key.
36  
37      Args:
38          data: the loaded data dict. It is not changed (a shallow copy drops ``about``).
39  
40      Returns:
41          The hash as 64 lower-case hex characters.
42  
43      Raises:
44          ValueError: the dict holds NaN or an infinity (``allow_nan=False``); ``ToyBWR`` checks the
45              file first, so a model build never meets this.
46          TypeError: a value that JSON cannot encode.
47      """
48      d = {k: v for k, v in data.items() if k != "about"}
49      text = json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)
50      return hashlib.sha256(text.encode("utf-8")).hexdigest()
51  
52  
53  def _identifier(sha, released):
54      """Return ``bwr-toy-<MODEL_VERSION>+data.<sha[:12]>``, plus ``.local`` when not released (5.1).
55  
56      Args:
57          sha: the data hash (64 hex).
58          released: True when the hash is one of ``RELEASED_DATA_SHA256``'s values.
59  
60      Returns:
61          The identifier as a ``str``, for example ``bwr-toy-1.0.0+data.45cbb63666ac``. It has no
62          ``.modified`` suffix; that is added per result (5.4).
63  
64      Raises:
65          Nothing for a ``str`` ``sha``; it assumes ``sha`` is the 64-hex data hash of 5.3.
66      """
67      return f"bwr-toy-{MODEL_VERSION}+data.{sha[:12]}" + ("" if released else ".local")
````
