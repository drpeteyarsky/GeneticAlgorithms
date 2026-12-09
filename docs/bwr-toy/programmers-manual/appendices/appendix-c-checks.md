# Appendix C. `toybwr/checks.py`

- Version 2.2.0, commit `576c314` (`576c314f2d1a644bb950e01d6f88c56221a1fa87`).
- SHA-256 of the whole file `toybwr/checks.py` at the commit: `7d23f6ff2c6f3f0f71026ffb18ffb2bc2d02325fd52623350eb84ce4a78f3647`.
- Lines 1 to 1112 of 1112.

This listing is exact for version 2.2.0 (commit `576c314`).  It is generated from that commit by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

````{.listing}
   1  """Input checks of the toy BWR model (SPEC-TECH-001 4; SPEC-COMP-M4.3-CHECKS 3 to 6).
   2  
   3  Every rule of SPEC-TECH-001 section 4 that runs in Python lives here, so the model code calls one
   4  function per entry point and keeps its own arithmetic unchanged.
   5  
   6  * ``ToyBWRInputError``: the one exception class for bad inputs. It is a ``ValueError``, so every
   7    caller that catches ``ValueError`` today still catches it (SPEC-TECH-001 3.9, OI-4).
   8  * Load-time rules (4.2): ``json_error`` (E-L02) and ``check_data`` (E-L03 to E-L12, with E-L16 and
   9    E-L17 after E-L08; SPEC-COMP-MC01-FUELLIB 3.8; and E-L19, E-L20 last, the assembly loadings,
  10    SPEC-COMP-MC02-LOADINGS 3.4, with their formulas in ``loadings_from_descriptors``). E-L13 to E-L15
  11    need derived values and stay in ``ToyBWR._validate``. ``check_fresh_types`` (E-L18) checks the
  12    ``fresh_types`` argument of ``ToyBWR`` (FUELLIB 3.3).
  13  * Evaluation-time rules (4.3): ``as_keys`` (E-E01, E-E02), ``as_pattern`` (E-E03), ``as_patterns``
  14    (E-E04), ``as_loading`` (E-E05 to E-E07, and E-E12 on a problem with a fresh-type selection), ``check_solve_core`` (E-E08), ``check_power_iteration``
  15    (E-E09), ``check_operator`` (E-E10) and ``as_fuel_type_names`` (E-E13, the ``types`` argument of
  16    ``ToyBWR.fuel_loadings``; SPEC-COMP-MC02-LOADINGS 3.5). Each returns the input in the form the model computes with,
  17    or raises ``ToyBWRInputError``.
  18  
  19  Message pattern (4.1): ``<context>: <what> must be <rule>; got <value or shape>``. A data-file context
  20  is the file's base name; a method context names the method, the argument and the data file, for
  21  example ``ToyBWR.decode(keys) [bwr_toy_data.json]``. Messages that existed before 1.0.0 keep their
  22  wording (4.1).
  23  
  24  A one-dimensional loading is a batch of one (F-0022 option A; SPEC-COMP-M4.3-CHECKS 5): the
  25  ``as_*`` functions of the evaluation entry points return it with a leading axis of length 1.
  26  
  27  Assumptions: the functions do not change their arguments. They are cheap element-wise passes (plus
  28  one row-wise sort for E-E04); CALC-004 measures their cost (SPEC-TECH-001 4.6, 11.2).
  29  """
  30  import math
  31  import numbers
  32  
  33  import numpy as np
  34  
  35  
  36  class ToyBWRInputError(ValueError):
  37      """A bad input to the toy BWR model: a data file, an argument of a public function or a
  38      command-line value (SPEC-TECH-001 4.1).
  39  
  40      It is a subclass of ``ValueError``. The message follows the pattern
  41      ``<context>: <what> must be <rule>; got <value>``, or keeps the wording of a check that existed
  42      before 1.0.0.
  43      """
  44  
  45  
  46  # ----------------------------------------------------------------------------
  47  # Small helpers
  48  # ----------------------------------------------------------------------------
  49  
  50  def _is_number(v):
  51      """Return True when ``v`` is an int or float (Python or numpy), not a bool, and finite (E-L05)."""
  52      return (isinstance(v, (numbers.Integral, numbers.Real)) and not isinstance(v, (bool, np.bool_))
  53              and math.isfinite(v))
  54  
  55  
  56  def _is_int(v):
  57      """Return True when ``v`` is an integer (Python or numpy), not a bool (E-L05 "integer")."""
  58      return isinstance(v, numbers.Integral) and not isinstance(v, (bool, np.bool_))
  59  
  60  
  61  def _fail(ctx, text):
  62      """Raise ``ToyBWRInputError`` with ``"<ctx>: <text>"``."""
  63      raise ToyBWRInputError(f"{ctx}: {text}")
  64  
  65  
  66  def _r(v):
  67      """``repr`` of a value for a message, with numpy scalars shown as plain Python numbers."""
  68      return repr(v.item() if isinstance(v, np.generic) else v)
  69  
  70  
  71  def _shape(a):
  72      """The shape of ``a`` as Python prints it, for messages."""
  73      return str(tuple(np.shape(a)))
  74  
  75  
  76  # ----------------------------------------------------------------------------
  77  # Load-time rules (SPEC-TECH-001 4.2)
  78  # ----------------------------------------------------------------------------
  79  
  80  #: Sections of the data file (E-L03): name -> required Python type.
  81  SECTIONS = (("geometry", dict), ("diffusion", dict), ("fuel_types", dict), ("cycle", dict),
  82              ("limits", dict), ("control", dict), ("inventory", list))
  83  #: Required keys of each fuel type (E-L04; ``label`` is optional).
  84  FUEL_KEYS = ("k0", "E_bo", "k_peak", "b", "cold_swing0", "cold_swing_slope", "cost_Musd")
  85  #: Required keys of ``cycle`` (E-L04).
  86  CYCLE_KEYS = ("assembly_power_MWt", "assembly_mass_tHM", "dE_step_GWd_t", "n_steps", "k_target",
  87                "target_EFPD", "linear_slope_dk_per_GWd_t")
  88  #: Required keys of ``limits`` (E-L04).
  89  LIMIT_KEYS = ("bundle_power_limit_MWt", "SDM_min", "rod_worth_dk_inf")
  90  #: Required keys of ``control`` (E-L04; ``rank_by`` is optional, default "haling").
  91  CONTROL_KEYS = ("enabled", "mode", "ceiling_width", "k_crit", "rod_worth_hot_dk_inf", "search_tol_dk",
  92                  "max_iter", "x_guess", "pc")
  93  #: Required keys of each inventory entry (E-L04).
  94  INVENTORY_KEYS = ("id", "type", "batch", "exposure")
  95  #: Required keys of ``diffusion.hot`` and ``diffusion.cold`` (E-L04).
  96  DIFFUSION_KEYS = ("D_cm", "sigma_a_per_cm", "albedo")
  97  
  98  
  99  def json_error(name, err):
 100      """E-L02: the ``ToyBWRInputError`` for a data file that is not valid JSON.
 101  
 102      Args:
 103          name: the data file's base name.
 104          err: the ``json.JSONDecodeError`` raised by the parser.
 105  
 106      Returns:
 107          The exception to raise, with the 4.2 message
 108          ``<name>: not valid JSON at line <l> column <c> (<parser message>)``.
 109      """
 110      return ToyBWRInputError(f"{name}: not valid JSON at line {err.lineno} column {err.colno} ({err.msg})")
 111  
 112  
 113  def _check_sections(d, name):
 114      """E-L03: the top level is an object holding every section, each of the right type.
 115  
 116      Args:
 117          d: the parsed JSON of the data file.
 118          name: the file's base name, used as the message context.
 119  
 120      Returns:
 121          None.
 122  
 123      Raises:
 124          ToyBWRInputError: the top level is not an object, a section of ``SECTIONS`` is missing, or a
 125              section is not of its type (object or list).
 126      """
 127      if not isinstance(d, dict):
 128          _fail(name, f"the top level must be an object; got {type(d).__name__}")
 129      for sec, kind in SECTIONS:
 130          if sec not in d:
 131              _fail(name, f"missing section {sec!r}")
 132          if not isinstance(d[sec], kind):
 133              what = "an object" if kind is dict else "a list"
 134              _fail(name, f"section {sec!r} must be {what}; got {type(d[sec]).__name__}")
 135  
 136  
 137  def _check_keys(d, name):
 138      """E-L04: every key of SPEC-TECH-001 3.5 is present, except the optional and legacy ones.
 139  
 140      Assumes ``_check_sections`` has passed, so every section exists with its type.
 141  
 142      Args:
 143          d: the parsed JSON of the data file.
 144          name: the file's base name, used as the message context.
 145  
 146      Returns:
 147          None.
 148  
 149      Raises:
 150          ToyBWRInputError: naming the first missing key by its full path (for example
 151              ``'cycle.n_steps'``), or a ``diffusion.<state>`` or ``fuel_types.<t>`` that is not an
 152              object.
 153      """
 154      def need(sec, keys, prefix):
 155          """Raise ``ToyBWRInputError`` for the first of ``keys`` missing from ``sec`` (path ``prefix + key``)."""
 156          for k in keys:
 157              if k not in sec:
 158                  _fail(name, f"missing key '{prefix}{k}'")
 159  
 160      g = d["geometry"]
 161      if "quarter_row_lengths" not in g and not ("quarter_grid" in g and "core_radius_nodes" in g):
 162          _fail(name, "missing key 'geometry.quarter_row_lengths' (or the legacy pair geometry.quarter_grid and "
 163                      "geometry.core_radius_nodes)")
 164      need(g, ("node_width_cm", "control_cell"), "geometry.")
 165      for state in ("hot", "cold"):
 166          if state not in d["diffusion"]:
 167              _fail(name, f"missing key 'diffusion.{state}'")
 168          p = d["diffusion"][state]
 169          if not isinstance(p, dict):
 170              _fail(name, f"diffusion.{state} must be an object; got {type(p).__name__}")
 171          need(p, DIFFUSION_KEYS, f"diffusion.{state}.")
 172      for t, rec in d["fuel_types"].items():
 173          if not isinstance(rec, dict):
 174              _fail(name, f"fuel_types.{t} must be an object; got {type(rec).__name__}")
 175          need(rec, FUEL_KEYS, f"fuel_types.{t}.")
 176      need(d["cycle"], CYCLE_KEYS, "cycle.")
 177      need(d["limits"], LIMIT_KEYS, "limits.")
 178      need(d["control"], CONTROL_KEYS, "control.")
 179      for i, e in enumerate(d["inventory"]):
 180          if isinstance(e, dict):              # a non-object entry is E-L12's fault
 181              need(e, INVENTORY_KEYS, f"inventory[{i}].")
 182  
 183  
 184  def _positive(name, path, v, strict=True, form="must be {rule}; got {v!r}"):
 185      """E-L05 then a lower bound: ``v`` is a finite number, > 0 (``strict``) or >= 0.
 186  
 187      Args:
 188          name: the file's base name, used as the message context.
 189          path: the key path of ``v`` in the file, for example ``diffusion.hot.D_cm``.
 190          v: the value to check.
 191          strict: True for > 0, False for >= 0.
 192          form: the text after ``path`` when the bound fails; ``{rule}`` and ``{v!r}`` are filled in.
 193  
 194      Returns:
 195          None.
 196  
 197      Raises:
 198          ToyBWRInputError: ``v`` is not a finite number (E-L05), or it breaks the bound.
 199      """
 200      rule = "> 0" if strict else ">= 0"
 201      if not _is_number(v):
 202          _fail(name, f"{path} must be a finite number {rule}; got {v!r}")
 203      if (v <= 0) if strict else (v < 0):
 204          _fail(name, f"{path} " + form.format(rule=rule, v=v))
 205  
 206  
 207  def _check_geometry(g, name):
 208      """E-L06 (with E-L05 on its keys): outline, its octant symmetry, node width and control cell.
 209  
 210      Args:
 211          g: the ``geometry`` section.
 212          name: the file's base name, used as the message context.
 213  
 214      Returns:
 215          None.
 216  
 217      Raises:
 218          ToyBWRInputError: at the first geometry rule broken; a bad ``quarter_row_lengths`` order keeps
 219              the v0 wording (4.1).
 220      """
 221      if "quarter_row_lengths" in g:
 222          rows = g["quarter_row_lengths"]
 223          if not isinstance(rows, list) or not all(_is_int(r) for r in rows):
 224              _fail(name, f"geometry.quarter_row_lengths must be a list of integers; got {rows!r}")
 225          if not rows or min(rows) < 1 or any(a < b for a, b in zip(rows, rows[1:])):
 226              # v0 wording kept (4.1)
 227              _fail(name, "quarter_row_lengths must be positive and non-increasing")
 228          n = max(len(rows), rows[0])
 229          mask = np.zeros((n, n), bool)
 230          for i, r in enumerate(rows):
 231              mask[i, :r] = True
 232          if not np.array_equal(mask, mask.T):
 233              _fail(name, "geometry.quarter_row_lengths must give an outline symmetric about the diagonal "
 234                          "(octant symmetry)")
 235      else:
 236          qg, rad = g["quarter_grid"], g["core_radius_nodes"]
 237          if not _is_int(qg) or qg < 1:
 238              _fail(name, f"geometry.quarter_grid must be an integer >= 1; got {qg!r}")
 239          _positive(name, "geometry.core_radius_nodes", rad)
 240          # the legacy circular outline is symmetric about the diagonal by construction
 241      _positive(name, "geometry.node_width_cm", g["node_width_cm"])
 242      cc = g["control_cell"]
 243      if not _is_int(cc) or cc < 1:
 244          _fail(name, f"geometry.control_cell must be an integer >= 1; got {cc!r}")
 245  
 246  
 247  def _check_diffusion(diff, name):
 248      """E-L07: ``D_cm`` > 0, ``sigma_a_per_cm`` > 0 and 0 <= ``albedo`` <= 1 for hot and cold.
 249  
 250      Args:
 251          diff: the ``diffusion`` section.
 252          name: the file's base name, used as the message context.
 253  
 254      Returns:
 255          None.
 256  
 257      Raises:
 258          ToyBWRInputError: naming the first value that is not a finite number or is out of range.
 259      """
 260      for state in ("hot", "cold"):
 261          p = diff[state]
 262          _positive(name, f"diffusion.{state}.D_cm", p["D_cm"])
 263          _positive(name, f"diffusion.{state}.sigma_a_per_cm", p["sigma_a_per_cm"])
 264          a = p["albedo"]
 265          if not _is_number(a) or not 0 <= a <= 1:
 266              _fail(name, f"diffusion.{state}.albedo must be in [0, 1]; got {a!r}")
 267  
 268  
 269  def _check_fuel_types(ft, name):
 270      """E-L08: at least one type; the v0 rules with their wording; ``b`` and ``cost_Musd`` >= 0;
 271      ``label`` a string when present.
 272  
 273      Args:
 274          ft: the ``fuel_types`` section, {type name: record}.
 275          name: the file's base name, used as the message context.
 276  
 277      Returns:
 278          None.
 279  
 280      Raises:
 281          ToyBWRInputError: at the first rule broken; the two v0 rules keep their v0 wording, without
 282              a file context (4.1).
 283      """
 284      if not ft:
 285          _fail(name, "fuel_types must define at least one fuel type; got none")
 286      types = sorted(ft)
 287      for k in FUEL_KEYS:
 288          if not all(_is_number(ft[t][k]) for t in types):
 289              raise ToyBWRInputError(f"fuel-type field {k!r} must be finite numbers")   # v0 wording (4.1)
 290      if any(ft[t]["k0"] <= 0 or ft[t]["k_peak"] <= 0 or ft[t]["E_bo"] < 0 for t in types):
 291          raise ToyBWRInputError("fuel types need k0 > 0, k_peak > 0 and E_bo >= 0")    # v0 wording (4.1)
 292      for t in types:
 293          for k in ("b", "cost_Musd"):
 294              _positive(name, f"fuel_types.{t}.{k}", ft[t][k], strict=False,
 295                        form="must be a finite number {rule}; got {v!r}")
 296          if "label" in ft[t] and not isinstance(ft[t]["label"], str):
 297              _fail(name, f"fuel_types.{t}.label must be a string; got {ft[t]['label']!r}")
 298  
 299  
 300  #: Descriptor keys of a fuel type (SPEC-COMP-MC01-FUELLIB 3.2), checked by E-L16.
 301  DESCRIPTOR_KEYS = ("enrichment_wt_pct", "gd2o3_wt_pct", "n_gd_rods")
 302  
 303  
 304  def _j(v):
 305      """A value for a message as the data file writes it: ``null``, ``true`` and ``false`` for None
 306      and the bools, ``repr`` (numpy scalars as plain numbers) otherwise."""
 307      if v is None or isinstance(v, (bool, np.bool_)):
 308          return {None: "null", True: "true", False: "false"}[None if v is None else bool(v)]
 309      return _r(v)
 310  
 311  
 312  def _check_descriptors(ft, name):
 313      """E-L16 and E-L17: the descriptor keys of a described fuel type agree with each other and with
 314      its curve (SPEC-COMP-MC01-FUELLIB 3.8).
 315  
 316      A fuel type is described when it has at least one of ``DESCRIPTOR_KEYS`` or a ``library`` key. A
 317      2.0.0 data file has no described type, so every file 2.0.0 accepted is still accepted (B-9.11).
 318      Assumes E-L08 has passed, so the curve keys are finite numbers.
 319  
 320      Args:
 321          ft: the ``fuel_types`` section, {type name: record}.
 322          name: the file's base name, used as the message context.
 323  
 324      Returns:
 325          None.
 326  
 327      Raises:
 328          ToyBWRInputError: at the first rule broken, types taken in sorted order and rules in the order
 329              E-L16 (a) to (e), (f1) and (f2), (g1) to (g3) (no Gd and E_bo > 0; Gd and E_bo 0; Gd,
 330              E_bo > 0 and k_peak <= k0), (h), then E-L17.
 331      """
 332      for t in sorted(ft):
 333          rec = ft[t]
 334          if "library" not in rec and not any(k in rec for k in DESCRIPTOR_KEYS):
 335              continue                                   # not described: the 2.0.0 rules only
 336          p = f"fuel_types.{t}"
 337          for k in DESCRIPTOR_KEYS:                                                       # (a)
 338              if k not in rec:
 339                  _fail(name, f"missing key '{p}.{k}'")
 340          if "library" in rec and not isinstance(rec["library"], (bool, np.bool_)):        # (b)
 341              _fail(name, f"{p}.library must be true or false; got {_j(rec['library'])}")
 342          e, g, n = rec["enrichment_wt_pct"], rec["gd2o3_wt_pct"], rec["n_gd_rods"]
 343          if not _is_number(e) or not 0 < e <= 20:                                          # (c)
 344              _fail(name, f"{p}.enrichment_wt_pct must be a number in (0, 20]; got {_j(e)}")
 345          if not _is_int(n) or n < 0:                                                       # (d)
 346              _fail(name, f"{p}.n_gd_rods must be an integer >= 0; got {_j(n)}")
 347          if (g is None and n == 0) or (g is not None and (not _is_number(g) or not 0 <= g <= 20)):   # (e)
 348              _fail(name, f"{p}.gd2o3_wt_pct must be a number in [0, 20] (null only for a type with Gd rods); "
 349                          f"got {_j(g)}")
 350          if n == 0 and g != 0:                                                             # (f)
 351              _fail(name, f"{p} has n_gd_rods 0 but gd2o3_wt_pct {_j(g)}; a type without Gd rods has "
 352                          f"gd2o3_wt_pct 0")
 353          if n > 0 and g == 0:
 354              _fail(name, f"{p} has n_gd_rods {n} but gd2o3_wt_pct 0; a type with Gd rods has gd2o3_wt_pct "
 355                          f"> 0 (or null when not stated)")
 356          if n == 0 and rec["E_bo"] > 0:                                                    # (g)
 357              _fail(name, f"{p} has no Gd rods but E_bo {_j(rec['E_bo'])}; a type without Gd has E_bo 0")
 358          if n > 0 and rec["E_bo"] == 0:
 359              _fail(name, f"{p} has {n} Gd rods but E_bo 0; a type with Gd has E_bo > 0 (a two-mode curve)")
 360          if n > 0 and rec["E_bo"] > 0 and rec["k_peak"] <= rec["k0"]:
 361              # (g3): a type with Gd has a burnable-absorber rise (B-13.8 item 2; SPEC-COMP-MC01-FUELLIB 3.8)
 362              _fail(name, f"{p} has {n} Gd rods but k_peak {_j(rec['k_peak'])} is not above k0 "
 363                          f"{_j(rec['k0'])}; a type with Gd has a burnable-absorber rise (k_peak > k0)")
 364          if rec["cost_Musd"] <= 0:                                                         # (h)
 365              _fail(name, f"{p}.cost_Musd must be > 0; got {_j(rec['cost_Musd'])}")
 366          if rec["E_bo"] == 0 and rec["k_peak"] != rec["k0"]:                               # E-L17
 367              # exact equality: CALC-017 writes the same number to both keys; anything else makes
 368              # kinf_two_mode jump at E = 0 (SPEC-TECH-001 8.4)
 369              _fail(name, f"{p} has E_bo 0, so k_peak must equal k0 (a single-mode curve); got k0 "
 370                          f"{_j(rec['k0'])}, k_peak {_j(rec['k_peak'])}")
 371  
 372  
 373  def _check_cycle(c, name):
 374      """E-L09: every cycle value > 0, ``n_steps`` an integer >= 1.
 375  
 376      Args:
 377          c: the ``cycle`` section.
 378          name: the file's base name, used as the message context.
 379  
 380      Returns:
 381          None.
 382  
 383      Raises:
 384          ToyBWRInputError: naming the first value that breaks its rule.
 385      """
 386      for k in ("assembly_power_MWt", "assembly_mass_tHM", "dE_step_GWd_t"):
 387          _positive(name, f"cycle.{k}", c[k])
 388      if not _is_int(c["n_steps"]) or c["n_steps"] < 1:
 389          _fail(name, f"cycle.n_steps must be an integer >= 1; got {c['n_steps']!r}")
 390      for k in ("k_target", "target_EFPD", "linear_slope_dk_per_GWd_t"):
 391          _positive(name, f"cycle.{k}", c[k])
 392  
 393  
 394  def _check_limits(lim, name):
 395      """E-L10: every value finite (v0 wording); the power limit and SDM_min > 0 (divisors); the cold
 396      blade worth >= 0.
 397  
 398      Args:
 399          lim: the ``limits`` section.
 400          name: the file's base name, used as the message context.
 401  
 402      Returns:
 403          None.
 404  
 405      Raises:
 406          ToyBWRInputError: a value that is not a finite number (v0 wording, 4.1), or a bound broken.
 407      """
 408      for k, v in lim.items():
 409          if not _is_number(v):
 410              raise ToyBWRInputError(f"limit {k!r} must be a finite number, got {v!r}")   # v0 wording (4.1)
 411      _positive(name, "limits.bundle_power_limit_MWt", lim["bundle_power_limit_MWt"])
 412      _positive(name, "limits.SDM_min", lim["SDM_min"])
 413      _positive(name, "limits.rod_worth_dk_inf", lim["rod_worth_dk_inf"], strict=False)
 414  
 415  
 416  def _check_control(c, name):
 417      """E-L11: the v0 control rules with their wording, then ``ceiling_width`` > 0 in ceiling mode.
 418  
 419      Args:
 420          c: the ``control`` section.
 421          name: the file's base name, used as the message context.
 422  
 423      Returns:
 424          None.
 425  
 426      Raises:
 427          ToyBWRInputError: at the first rule broken; the v0 rules keep their v0 wording, without a
 428              file context (4.1).
 429      """
 430      if c.get("mode") not in ("sequence", "ceiling"):
 431          raise ToyBWRInputError("control mode must be 'sequence' or 'ceiling'")
 432      if c.get("rank_by", "haling") not in ("haling", "kinf", "power"):
 433          raise ToyBWRInputError("control rank_by must be 'haling', 'kinf' or 'power'")
 434      for k in ("k_crit", "rod_worth_hot_dk_inf", "search_tol_dk", "x_guess", "ceiling_width"):
 435          if not _is_number(c[k]) or c[k] < 0:
 436              raise ToyBWRInputError(f"control field {k!r} must be a finite number >= 0")
 437      if not _is_int(c["max_iter"]) or c["max_iter"] < 1 or not all(isinstance(c[k], bool) for k in ("enabled", "pc")):
 438          raise ToyBWRInputError("control needs an integer max_iter >= 1 and booleans enabled and pc")
 439      if c["mode"] == "ceiling" and c["ceiling_width"] <= 0:
 440          _fail(name, f"control.ceiling_width must be > 0 in ceiling mode; got {c['ceiling_width']!r}")
 441  
 442  
 443  def _check_inventory(inv, ft, name):
 444      """E-L12: a non-empty list of objects; a defined type, a non-empty batch name, an exposure in
 445      0-70 GWd/t (v0 wording) and an id equal to the entry's index. From 2.1.0 the type must not be a
 446      library type (SPEC-COMP-MC01-FUELLIB 3.8).
 447  
 448      Args:
 449          inv: the ``inventory`` section (a list).
 450          ft: the ``fuel_types`` section, for the defined type names.
 451          name: the file's base name, used as the message context.
 452  
 453      Returns:
 454          None.
 455  
 456      Raises:
 457          ToyBWRInputError: naming the first entry that breaks a rule, by its index.
 458      """
 459      if not inv:
 460          _fail(name, "inventory must be a non-empty list; got 0 entries")
 461      # E-L12 lists only the types the inventory may use (non-library), not every defined one
 462      # (SPEC-COMP-MC01-FUELLIB 3.8, v1.2, F-0431)
 463      allowed = ", ".join(sorted(t for t in ft if ft[t].get("library") is not True))
 464      for i, e in enumerate(inv):
 465          if not isinstance(e, dict):
 466              _fail(name, f"inventory[{i}] must be an object; got {type(e).__name__}")
 467          t = e["type"]
 468          if not isinstance(t, str) or t not in ft:
 469              _fail(name, f"inventory[{i}].type {t!r} is not a defined fuel type (the inventory may use: {allowed})")
 470          if ft[t].get("library") is True:
 471              # the library is a menu for fresh fuel; the file's own inventory is the default problem,
 472              # whose types are the non-library ones (SPEC-COMP-MC01-FUELLIB 3.8)
 473              _fail(name, f"inventory[{i}].type {t!r} is a library type; the data file's inventory uses "
 474                          f"non-library types only")
 475          b = e["batch"]
 476          if not isinstance(b, str) or not b:
 477              _fail(name, f"inventory[{i}].batch must be a non-empty string; got {b!r}")
 478          x = e["exposure"]
 479          if not _is_number(x):
 480              _fail(name, f"inventory[{i}].exposure must be a finite number; got {x!r}")
 481          if x < 0 or x > 70:
 482              raise ToyBWRInputError("candidate exposures must lie in 0-70 GWd/t")      # v0 wording (4.1)
 483          if not _is_int(e["id"]) or e["id"] != i:
 484              _fail(name, f"inventory[{i}].id must equal its index {i}; got {e['id']!r}")
 485  
 486  
 487  #: Assembly-loading keys of a fuel type, in check order (SPEC-COMP-MC02-LOADINGS 3.1).
 488  LOADING_KEYS = ("u235_kg_per_m", "gd2o3_kg_per_m")
 489  #: Keys of the top-level ``loading_basis`` block, in check order (SPEC-COMP-MC02-LOADINGS 3.2).
 490  BASIS_KEYS = ("active_height_m", "n_fuel_rods")
 491  #: Molar masses, g/mol: U-235 and U-238 from the atomic mass evaluation AME2003 (Audi, Wapstra and
 492  #: Thibault 2003), O the IUPAC conventional atomic weight (SPEC-COMP-MC02-LOADINGS 3.2 formula 1).
 493  M_U235, M_U238, M_O = 235.0439299, 238.0507882, 15.999
 494  #: E-L20 tolerance, kg/m: stored values have 6 decimals, so a correct file is off by at most 5e-7
 495  #: (SPEC-COMP-MC02-LOADINGS 3.4; margins in CALC-020).
 496  LOADING_TOL = 1e-6
 497  
 498  
 499  def loadings_from_descriptors(e, w, n_gd, mass_thm, height_m, n_rods):
 500      """Return the unrounded assembly loadings of one fuel type (SPEC-COMP-MC02-LOADINGS 3.2).
 501  
 502      The one implementation of the formulas: E-L20 and the generator notebook CALC-020
 503      (``build/calcs/CALC-020-assembly-loadings.ipynb``) both call it, so the stored values and the
 504      check cannot drift apart. Every rod holds the same uranium mass; a gadolinia rod adds Gd2O3 at
 505      ``w`` wt% of its own oxide; U-234 is neglected. The float64 operations run in the order of 3.2.
 506  
 507      Args:
 508          e: U-235 enrichment, wt% of uranium (``enrichment_wt_pct``).
 509          w: Gd2O3, wt% of the oxide of one gadolinia rod (``gd2o3_wt_pct``); 0 for a type without Gd.
 510          n_gd: number of gadolinia rods (``n_gd_rods``).
 511          mass_thm: uranium mass per assembly, tHM (``cycle.assembly_mass_tHM``).
 512          height_m: active fuel height, m (``loading_basis.active_height_m``).
 513          n_rods: fuel rods per assembly, all full length (``loading_basis.n_fuel_rods``).
 514  
 515      Returns:
 516          ``(u235_kg_per_m, gd2o3_kg_per_m)`` as floats, kg per metre of active height.
 517  
 518      Raises:
 519          ZeroDivisionError: ``height_m`` or ``n_rods`` is 0, or ``w`` is 100; E-L19 refuses these
 520              before E-L20 calls it.
 521      """
 522      m_u = 1000.0 * mass_thm                                           # kg U per assembly
 523      a_u = 1.0 / ((e / 100.0) / M_U235 + (1.0 - e / 100.0) / M_U238)   # 1: g/mol at enrichment e
 524      m_uo2 = m_u / n_rods * (a_u + 2.0 * M_O) / a_u                    # 2, 3: kg UO2 per rod
 525      m_gd = m_uo2 * w / (100.0 - w)                                    # 4: kg Gd2O3 per Gd rod
 526      return (e / 100.0) * m_u / height_m, n_gd * m_gd / height_m       # 5
 527  
 528  
 529  def _check_loadings(d, name):
 530      """E-L19 and E-L20: the assembly loadings and their basis (SPEC-COMP-MC02-LOADINGS 3.4).
 531  
 532      E-L19 (presence and shape), in this order: ``loading_basis`` an object; its keys present; their
 533      values valid; then, types in sorted order, rules (a) to (f) per type. E-L20 (values) runs only
 534      when the file has a basis and E-L19 passed for every type: each stored loading must be within
 535      ``LOADING_TOL`` of ``loadings_from_descriptors``. A file with no basis and no loading keys (every
 536      2.1.0 and 2.0.0 file) passes untouched.
 537  
 538      Assumes E-L08, E-L16, E-L17 and E-L09 have passed, so the curve keys, the descriptors of described
 539      types and ``cycle.assembly_mass_tHM`` (> 0) are valid.
 540  
 541      Args:
 542          d: the parsed JSON of the data file.
 543          name: the file's base name, used as the message context.
 544  
 545      Returns:
 546          None.
 547  
 548      Raises:
 549          ToyBWRInputError: at the first rule broken, with the 3.4 message.
 550      """
 551      ft = d["fuel_types"]
 552      has = "loading_basis" in d
 553      if has:
 554          lb = d["loading_basis"]
 555          if not isinstance(lb, dict):                                                      # 1
 556              _fail(name, f"loading_basis must be an object; got {type(lb).__name__}")
 557          for k in BASIS_KEYS:                                                              # 2
 558              if k not in lb:
 559                  _fail(name, f"missing key 'loading_basis.{k}'")
 560          h, nr = lb["active_height_m"], lb["n_fuel_rods"]                                  # 3
 561          if not _is_number(h) or h <= 0:
 562              _fail(name, f"loading_basis.active_height_m must be a number > 0; got {_j(h)}")
 563          if not _is_int(nr) or nr <= 0:
 564              _fail(name, f"loading_basis.n_fuel_rods must be an integer > 0; got {_j(nr)}")
 565      for t in sorted(ft):                                                                  # 4
 566          rec, p = ft[t], f"fuel_types.{t}"
 567          if not has:
 568              for k in LOADING_KEYS:                                                        # (a)
 569                  if k in rec:
 570                      _fail(name, f"{p} has {k} but the file has no loading_basis; add the block or remove "
 571                                  f"the loadings")
 572              continue
 573          for k in LOADING_KEYS:                                                            # (b)
 574              if k not in rec:
 575                  _fail(name, f"missing key '{p}.{k}' (the file has loading_basis, so every fuel type has both "
 576                              f"loadings)")
 577          if not any(k in rec for k in DESCRIPTOR_KEYS):                                    # (c)
 578              _fail(name, f"{p} has no enrichment_wt_pct, gd2o3_wt_pct or n_gd_rods; a file with loading_basis "
 579                          f"describes every fuel type")
 580          if rec["gd2o3_wt_pct"] is None:                                                   # (d)
 581              _fail(name, f"{p} has gd2o3_wt_pct null, so its Gd2O3 loading cannot be checked; a file with "
 582                          f"loading_basis states gd2o3_wt_pct")
 583          if rec["n_gd_rods"] > nr:                                                         # (e)
 584              _fail(name, f"{p} has n_gd_rods {_j(rec['n_gd_rods'])}, more than loading_basis.n_fuel_rods "
 585                          f"{_j(nr)}")
 586          for k in LOADING_KEYS:                                                            # (f)
 587              v = rec[k]
 588              if not _is_number(v) or v < 0:
 589                  _fail(name, f"{p}.{k} must be a number >= 0; got {_j(v)}")
 590      if not has:
 591          return
 592      mass = d["cycle"]["assembly_mass_tHM"]
 593      for t in sorted(ft):                                                                  # E-L20
 594          rec = ft[t]
 595          e, w, n = rec["enrichment_wt_pct"], rec["gd2o3_wt_pct"], rec["n_gd_rods"]
 596          for k, x in zip(LOADING_KEYS, loadings_from_descriptors(e, w, n, mass, h, nr)):
 597              if abs(rec[k] - x) > LOADING_TOL:
 598                  _fail(name, f"fuel_types.{t}.{k} is {_j(rec[k])}, but enrichment_wt_pct {_j(e)}, gd2o3_wt_pct "
 599                              f"{_j(w)}, n_gd_rods {_j(n)} and loading_basis give {round(x, 6)!r} (tolerance "
 600                              f"{LOADING_TOL!r} kg/m)")
 601  
 602  
 603  def check_data(d, name):
 604      """Check a loaded data file against E-L03 to E-L12 (SPEC-TECH-001 4.2), in that order, with
 605      E-L16 and E-L17 right after E-L08 (SPEC-COMP-MC01-FUELLIB 3.8) and E-L19, E-L20 last
 606      (SPEC-COMP-MC02-LOADINGS 3.4).
 607  
 608      E-L05 (numbers are int or float, not bool, finite, integers where 3.5 says int) is applied by each
 609      of E-L06 to E-L12 to its own keys, as the first step of that rule (SPEC-COMP-M4.3-CHECKS 3).
 610  
 611      Args:
 612          d: the parsed JSON of the file. It is not changed.
 613          name: the file's base name, used as the message context.
 614  
 615      Returns:
 616          None.
 617  
 618      Raises:
 619          ToyBWRInputError: at the first rule the file breaks.
 620      """
 621      _check_sections(d, name)
 622      _check_keys(d, name)
 623      _check_geometry(d["geometry"], name)
 624      _check_diffusion(d["diffusion"], name)
 625      _check_fuel_types(d["fuel_types"], name)
 626      _check_descriptors(d["fuel_types"], name)
 627      _check_cycle(d["cycle"], name)
 628      _check_limits(d["limits"], name)
 629      _check_control(d["control"], name)
 630      _check_inventory(d["inventory"], d["fuel_types"], name)
 631      _check_loadings(d, name)
 632  
 633  
 634  def check_fresh_types(fresh_types, d, name):
 635      """E-L18: check the ``fresh_types`` argument of ``ToyBWR`` (SPEC-COMP-MC01-FUELLIB 3.3).
 636  
 637      Runs after ``check_data``, so ``d`` is a valid data file.
 638  
 639      Args:
 640          fresh_types: None, ``"all"``, or a list or tuple of fuel-type names (str).
 641          d: the checked data file (its ``fuel_types`` and ``inventory`` are read).
 642          name: the file's base name; the context is ``ToyBWR(fresh_types) [<name>]``.
 643  
 644      Returns:
 645          None for None (the default problem); otherwise the selected names, expanded ("all" gives
 646          every fuel type of the file) and sorted.
 647  
 648      Raises:
 649          ToyBWRInputError: a wrong kind, a str other than "all" (with a hint when it is "all" in
 650              another letter case), a non-str element, an empty list, a name given twice, an unknown
 651              name (with a hint when it is the only name and reads "all" in any letter case, F-0564),
 652              or a file whose inventory has no fresh entry (3.3 table).
 653      """
 654      if fresh_types is None:
 655          return None
 656      ctx = f"ToyBWR(fresh_types) [{name}]"
 657      ft = d["fuel_types"]
 658      kinds = "fresh_types must be None, 'all' or a list of fuel-type names"
 659      if isinstance(fresh_types, str):
 660          if fresh_types.casefold() == "all" and fresh_types != "all":   # F-0564: "ALL", "All"
 661              _fail(ctx, f"{kinds}; got {fresh_types!r} (did you mean 'all'?)")
 662          if fresh_types != "all":
 663              _fail(ctx, f"{kinds}; got {fresh_types!r} (put one name in a list: [{fresh_types!r}])")
 664          sel = sorted(ft)
 665      elif isinstance(fresh_types, (list, tuple)):
 666          if not fresh_types:
 667              _fail(ctx, f"fresh_types must name at least one fuel type; got {list(fresh_types)!r}")
 668          seen = set()
 669          for i, t in enumerate(fresh_types):
 670              if not isinstance(t, str):
 671                  _fail(ctx, f"fresh_types[{i}] must be a fuel-type name (str); got {_r(t)}")
 672              if t not in ft:
 673                  # F-0564: a lone undefined name that reads "all" (what --fresh-types ALL passes) gets a
 674                  # hint; in a longer list "all" cannot be combined with names, so the full list stays
 675                  if len(fresh_types) == 1 and t.casefold() == "all":
 676                      if t == "all":
 677                          _fail(ctx, f"fresh_types[0] {t!r} is not a fuel type of this data file; "
 678                                     "give 'all' on its own, not in a list")
 679                      _fail(ctx, f"fresh_types[0] {t!r} is not a fuel type of this data file; did you mean 'all'?")
 680                  _fail(ctx, f"fresh_types[{i}] {t!r} is not a fuel type of this data file "
 681                             f"(defined: {', '.join(sorted(ft))})")
 682              if t in seen:
 683                  _fail(ctx, f"fresh_types names {t!r} twice")
 684              seen.add(t)
 685          sel = sorted(str(t) for t in fresh_types)
 686      else:
 687          _fail(ctx, f"{kinds}; got {_r(fresh_types)}")
 688      if not any(e["batch"] == "fresh" for e in d["inventory"]):
 689          _fail(ctx, "fresh_types needs at least one fresh entry in the inventory to set the number of fresh "
 690                     "candidates per type; this data file has none")
 691      return sel
 692  
 693  
 694  # ----------------------------------------------------------------------------
 695  # Evaluation-time rules (SPEC-TECH-001 4.3)
 696  # ----------------------------------------------------------------------------
 697  
 698  def as_fuel_type_names(types, ft, ctx):
 699      """E-E13: check the ``types`` argument of ``ToyBWR.fuel_loadings`` (SPEC-COMP-MC02-LOADINGS 3.5).
 700  
 701      Args:
 702          types: None, or a list or tuple of fuel-type names (str).
 703          ft: the data file's ``fuel_types`` section, for the defined names.
 704          ctx: the message context, ``ToyBWR.fuel_loadings(types) [<file>]``.
 705  
 706      Returns:
 707          The names as a sorted list without duplicates; every name of ``ft`` for None; ``[]`` for an
 708          empty list.
 709  
 710      Raises:
 711          ToyBWRInputError: a str (with a hint to put it in a list), another kind, an element that is
 712              not a str, or a name the data file does not define (with every defined name, sorted,
 713              FUELLIB 3.8.1).
 714      """
 715      if types is None:
 716          return sorted(ft)
 717      kinds = "types must be None or a list of fuel-type names"
 718      if isinstance(types, str):
 719          _fail(ctx, f"{kinds}; got the str {types!r} (write [{types!r}])")
 720      if not isinstance(types, (list, tuple)):
 721          _fail(ctx, f"{kinds}; got {type(types).__name__}")
 722      for i, t in enumerate(types):
 723          if not isinstance(t, str):
 724              _fail(ctx, f"types[{i}] must be a fuel-type name (str); got {_r(t)}")
 725          if t not in ft:
 726              _fail(ctx, f"types[{i}] {t!r} is not a fuel type of this data file (defined: {', '.join(sorted(ft))})")
 727      return sorted(set(types))
 728  
 729  
 730  def _numeric(a, ctx, what):
 731      """Return ``a`` as an array; raise unless its dtype is an int or float type (bool is refused).
 732  
 733      Args:
 734          a: the argument as given (array-like).
 735          ctx: the message context.
 736          what: the argument's name in the message.
 737  
 738      Returns:
 739          ``np.asarray(a)`` (no copy when ``a`` already is an array).
 740  
 741      Raises:
 742          ToyBWRInputError: ``<ctx>: <what> must be numbers; got dtype <dtype>``.
 743      """
 744      a = np.asarray(a)
 745      if a.dtype.kind not in "iuf":
 746          _fail(ctx, f"{what} must be numbers; got dtype {a.dtype}")
 747      return a
 748  
 749  
 750  def _batch(a, width, ctx, what):
 751      """Return ``a`` as a (P, width) batch; a 1D array of length ``width`` is a batch of one (F-0022 A).
 752  
 753      P is the number of loadings (rows) in the batch.
 754  
 755      Args:
 756          a: an array.
 757          width: the required length of each row (n_cand or n_pos).
 758          ctx: the message context.
 759          what: the argument's name in the message.
 760  
 761      Returns:
 762          ``a`` itself when it is 2D, else a (1, width) view of it.
 763  
 764      Raises:
 765          ToyBWRInputError: for any other shape, and for P = 0 ("at least one loading is needed").
 766      """
 767      if a.ndim == 1 and a.shape[0] == width:
 768          return a[None, :]
 769      if a.ndim != 2 or a.shape[1] != width:
 770          _fail(ctx, f"{what} must have shape (P, {width}) or ({width},); got {_shape(a)}")
 771      if a.shape[0] == 0:
 772          _fail(ctx, f"at least one loading is needed; got shape {_shape(a)}")
 773      return a
 774  
 775  
 776  def _first(mask):
 777      """The index tuple of the first True of a bool array (row-major order)."""
 778      return np.unravel_index(int(np.argmax(mask)), mask.shape)
 779  
 780  
 781  def as_keys(keys, n_cand, ctx):
 782      """E-E01, E-E02: check the keys given to ``decode``.
 783  
 784      Args:
 785          keys: (P, n_cand) or (n_cand,) numbers; values outside [0, 1] are allowed (E-E02, B-9.11).
 786          n_cand: the number of candidates.
 787          ctx: the message context, e.g. ``ToyBWR.decode(keys) [bwr_toy_data.json]``.
 788  
 789      Returns:
 790          A float (P, n_cand) array (no copy when the input already is one).
 791  
 792      Raises:
 793          ToyBWRInputError: non-numeric, wrong shape, P = 0, or a value that is not finite.
 794      """
 795      a = _numeric(keys, ctx, "keys")
 796      if a.ndim != 1 and not (a.ndim == 2 and a.shape[1] == n_cand):
 797          _fail(ctx, f"keys must have shape (P, {n_cand}); got {_shape(a)}")
 798      a = _batch(a, n_cand, ctx, "keys")
 799      a = np.asarray(a, float)
 800      fin = np.isfinite(a)
 801      if not fin.all():
 802          i, j = _first(~fin)
 803          _fail(ctx, f"keys must be finite; got {_r(a[i, j])} at loading {i}, candidate {j}")
 804      return a
 805  
 806  
 807  def as_pattern(pattern, n_pos, n_cand, ctx):
 808      """E-E03: check the loading pattern given to ``encode``.
 809  
 810      Args:
 811          pattern: (n_pos,) integer candidate ids.
 812          n_pos, n_cand: core positions and candidates.
 813          ctx: the message context.
 814  
 815      Returns:
 816          The pattern as an integer (n_pos,) array.
 817  
 818      Raises:
 819          ToyBWRInputError: not integer, wrong shape, an id outside 0..n_cand-1, or an id twice.
 820      """
 821      p = np.asarray(pattern)
 822      if p.dtype.kind not in "iu":
 823          _fail(ctx, f"pattern must be integer candidate ids; got dtype {p.dtype}")
 824      if p.shape != (n_pos,):
 825          _fail(ctx, f"pattern must have shape ({n_pos},); got {_shape(p)}")
 826      bad = (p < 0) | (p >= n_cand)
 827      if bad.any():
 828          k = int(np.argmax(bad))
 829          _fail(ctx, f"candidate ids must be 0..{n_cand - 1}; got {int(p[k])} at position {k}")
 830      s = np.sort(p)
 831      dup = s[1:] == s[:-1]
 832      if dup.any():
 833          _fail(ctx, f"candidate {int(s[1:][dup][0])} appears twice")
 834      return p
 835  
 836  
 837  def _ids_list(pos):
 838      """'7 and 22', or '7, 22 and 30' for the positions of a repeated candidate."""
 839      pos = [str(int(x)) for x in pos]
 840      return pos[0] if len(pos) == 1 else ", ".join(pos[:-1]) + " and " + pos[-1]
 841  
 842  
 843  def as_patterns(pat, n_pos, n_cand, ctx):
 844      """E-E04: check the loading patterns given to ``evaluate_patterns``.
 845  
 846      Args:
 847          pat: (P, n_pos) or (n_pos,) integer candidate ids.
 848          n_pos, n_cand: core positions and candidates.
 849          ctx: the message context.
 850  
 851      Returns:
 852          An integer (P, n_pos) array (no copy when the input already is one).
 853  
 854      Raises:
 855          ToyBWRInputError: not integer, wrong shape, P = 0, an id outside 0..n_cand-1, or a candidate
 856              loaded twice in one loading (one row-wise sort finds it).
 857      """
 858      p = np.asarray(pat)
 859      if p.dtype.kind not in "iu":
 860          _fail(ctx, f"pat must be integer candidate ids; got dtype {p.dtype}")
 861      p = _batch(p, n_pos, ctx, "pat")
 862      bad = (p < 0) | (p >= n_cand)
 863      if bad.any():
 864          i, j = _first(bad)
 865          _fail(ctx, f"candidate ids must be 0..{n_cand - 1}; got {int(p[i, j])} at loading {i}, position {j}")
 866      s = np.sort(p, axis=1)
 867      dup = s[:, 1:] == s[:, :-1]
 868      if dup.any():
 869          i = int(np.argmax(dup.any(axis=1)))
 870          c = int(s[i, 1:][dup[i]][0])
 871          _fail(ctx, f"loading {i} loads candidate {c} at positions {_ids_list(np.flatnonzero(p[i] == c))}")
 872      return p
 873  
 874  
 875  def as_loading(t, E0, fresh, cost, n_fresh, *, n_pos, types, kinf_hot, kinf_cold, ctx, fresh_types=None):
 876      """E-E05 to E-E07, and E-E12: check the loadings given to ``evaluate_loading``.
 877  
 878      A batch of one (F-0022 A): ``t`` and ``E0`` both of shape (n_pos,), ``fresh`` (n_pos,), and
 879      ``cost`` and ``n_fresh`` scalars or shape (1,). The rule is all or nothing per call: a 1D
 880      ``fresh`` with a 2D ``t`` is a shape error.
 881  
 882      Args:
 883          t: fuel-type indexes, integer (or float with whole values), (P, n_pos) or (n_pos,).
 884          E0: BOC exposures in GWd/t, the shape of ``t``.
 885          fresh: None or a bool-like array of the shape of ``t``.
 886          cost, n_fresh: None or finite values of shape (P,).
 887          n_pos: core positions.
 888          types: the fuel-type names, in index order.
 889          kinf_hot, kinf_cold: the model's k-inf functions ``(t, E) -> k``, for the E-E06 rule.
 890          ctx: a function ``arg -> context string`` (the context names the argument).
 891          fresh_types: keyword only; None, or the fresh types of a problem built with a selection.
 892              When given with ``fresh``, every position marked fresh must hold one of them (E-E12,
 893              SPEC-COMP-MC01-FUELLIB 3.4). None runs no such check, as before 2.1.0.
 894  
 895      Returns:
 896          ``(t, E0, fresh, cost, n_fresh)`` in batch form: t int (P, n_pos), E0 float (P, n_pos),
 897          fresh bool (P, n_pos) or None, cost and n_fresh (P,) arrays or None.
 898  
 899      Raises:
 900          ToyBWRInputError: at the first rule broken, naming the argument, the loading and position.
 901      """
 902      n_types = len(types)
 903      # E-E05: fuel types
 904      ta = np.asarray(t)
 905      if ta.dtype.kind == "f":
 906          whole = np.isfinite(ta) & (ta == np.floor(ta))
 907          if whole.all():
 908              ta = ta.astype(np.int64)            # whole values are accepted (note 4, E-E05)
 909          else:
 910              # Batch form first, so the message can name loading and position (4.1 "got <value>");
 911              # an array of another shape stops here with the shape message instead.
 912              tb = _batch(ta, n_pos, ctx("t"), "t")
 913              i, j = _first(~whole.reshape(tb.shape))
 914              _fail(ctx("t"), f"fuel-type indexes must be whole numbers; got {_r(tb[i, j])} at loading {i}, "
 915                              f"position {j}")
 916      elif ta.dtype.kind not in "iu":
 917          _fail(ctx("t"), f"fuel-type indexes must be integers; got dtype {ta.dtype}")
 918      one = ta.ndim == 1
 919      ta = _batch(ta, n_pos, ctx("t"), "t")
 920      P = ta.shape[0]
 921      bad = (ta < 0) | (ta >= n_types)
 922      if bad.any():
 923          i, j = _first(bad)
 924          _fail(ctx("t"), f"fuel-type index must be 0..{n_types - 1} ({', '.join(types)}); got {int(ta[i, j])} "
 925                          f"at loading {i}, position {j}")
 926      # E-E06: exposures
 927      Ea = _numeric(E0, ctx("E0"), "E0")
 928      want = (n_pos,) if one else (P, n_pos)
 929      if Ea.shape != want:
 930          _fail(ctx("E0"), f"E0 must have shape {want} (the shape of t); got {_shape(Ea)}")
 931      Ea = np.asarray(Ea, float).reshape(P, n_pos)
 932      fin = np.isfinite(Ea)
 933      if not fin.all():
 934          i, j = _first(~fin)
 935          _fail(ctx("E0"), f"exposures must be finite; got {_r(Ea[i, j])} at loading {i}, position {j}")
 936      neg = Ea < 0
 937      if neg.any():
 938          i, j = _first(neg)
 939          _fail(ctx("E0"), f"exposures must be >= 0 GWd/t; got {Ea[i, j]:g} at loading {i}, position {j}")
 940      nonpos = (kinf_hot(ta, Ea) <= 0) | (kinf_cold(ta, Ea) <= 0)
 941      if nonpos.any():
 942          i, j = _first(nonpos)
 943          v = Ea[i, j]
 944          hint = "; exposures are in GWd/t (was MWd/t passed?)" if v > 1000 else ""
 945          _fail(ctx("E0"), f"exposure {v:g} GWd/t at loading {i}, position {j} gives non-positive k-inf for type "
 946                           f"{types[ta[i, j]]}{hint}")
 947      # E-E07: fresh mask, cost and fresh count
 948      fr = None
 949      if fresh is not None:
 950          fa = np.asarray(fresh)
 951          if fa.shape != want:
 952              _fail(ctx("fresh"), f"fresh must have shape {want}; got {_shape(fa)}")
 953          if fa.dtype.kind != "b":
 954              if fa.dtype.kind not in "iuf" or not np.all((fa == 0) | (fa == 1)):
 955                  _fail(ctx("fresh"), f"fresh must be bool (or 0 and 1); got dtype {fa.dtype}")
 956          fr = np.asarray(fa, bool).reshape(P, n_pos)
 957          if fresh_types is not None:
 958              # E-E12: a fresh position must hold a fresh type of this problem
 959              allowed = np.array([n in fresh_types for n in types])
 960              badf = fr & ~allowed[ta]
 961              if badf.any():
 962                  i, j = _first(badf)
 963                  _fail(ctx("fresh"), f"loading {i}, position {j} is marked fresh with type {types[ta[i, j]]}, which is "
 964                                      f"not a fresh type of this problem (fresh types: {', '.join(fresh_types)})")
 965      out = []
 966      for name, v in (("cost", cost), ("n_fresh", n_fresh)):
 967          if v is None:
 968              out.append(None)
 969              continue
 970          va = np.asarray(v)
 971          if not (va.shape == (P,) or (one and va.shape == ())):
 972              _fail(ctx(name), f"{name} must have shape ({P},); got {_shape(va)}")
 973          if va.dtype.kind not in "iuf" or not np.all(np.isfinite(va)):
 974              _fail(ctx(name), f"{name} must be finite numbers; got {_r(va.tolist())}")
 975          out.append(va.reshape(P))
 976      return ta, Ea, fr, out[0], out[1]
 977  
 978  
 979  def _check_params(params, ctx):
 980      """E-E10 on a parameter dict: ``D``, ``sigma_a``, ``h`` > 0, 0 <= ``albedo`` <= 1, ``symmetry``.
 981  
 982      Args:
 983          params: the dict given to ``build_operator`` or ``solve_core``; ``symmetry`` is optional
 984              (default "quarter").
 985          ctx: the message context, for example ``build_operator(params)``.
 986  
 987      Returns:
 988          None.
 989  
 990      Raises:
 991          ToyBWRInputError: ``params`` is not a dict, a key is missing, or a value breaks its rule.
 992      """
 993      if not isinstance(params, dict):
 994          _fail(ctx, f"params must be a dict; got {type(params).__name__}")
 995      for k in ("D", "sigma_a", "h"):
 996          if k not in params:
 997              _fail(ctx, f"params must have the key {_r(k)}")
 998          if not _is_number(params[k]) or params[k] <= 0:
 999              _fail(ctx, f"{k} must be a finite number > 0; got {_r(params[k])}")
1000      if "albedo" not in params:
1001          _fail(ctx, "params must have the key 'albedo'")
1002      a = params["albedo"]
1003      if not _is_number(a) or not 0 <= a <= 1:
1004          _fail(ctx, f"albedo must be in [0, 1]; got {_r(a)}")
1005      sym = params.get("symmetry", "quarter")
1006      if sym not in ("quarter", "none"):
1007          _fail(ctx, f"symmetry must be 'quarter' or 'none'; got {_r(sym)}")
1008  
1009  
1010  def check_operator(mask, params):
1011      """E-E10: check the inputs of ``build_operator``.
1012  
1013      Args:
1014          mask: 2D bool array with at least one True.
1015          params: dict with ``D``, ``sigma_a``, ``h`` (> 0), ``albedo`` (0 to 1), optional ``symmetry``.
1016  
1017      Raises:
1018          ToyBWRInputError: naming ``build_operator(mask)`` or ``build_operator(params)``.
1019      """
1020      m = np.asarray(mask)
1021      if m.dtype.kind != "b" or m.ndim != 2:
1022          _fail("build_operator(mask)", f"mask must be a 2D bool array; got dtype {m.dtype}, shape {_shape(m)}")
1023      if not m.any():
1024          _fail("build_operator(mask)", "mask must hold at least one fuel node (True); got none")
1025      _check_params(params, "build_operator(params)")
1026  
1027  
1028  def check_solve_core(kinf_map, params, tol):
1029      """E-E08: check the inputs of ``solve_core``.
1030  
1031      Args:
1032          kinf_map: (nx, ny) or (P, nx, ny) nodal k-inf, NaN where there is no fuel.
1033          params: as for ``build_operator`` (E-E10).
1034          tol: the stop tolerance, > 0.
1035  
1036      Returns:
1037          The maps as a float array of the given shape.
1038  
1039      Raises:
1040          ToyBWRInputError: wrong dimensions, no fuel, an infinity, k-inf <= 0, NaN layouts that differ
1041              between maps, bad params, or tol <= 0.
1042      """
1043      K = _numeric(kinf_map, "solve_core(kinf_map)", "kinf_map")
1044      if K.ndim not in (2, 3):
1045          _fail("solve_core(kinf_map)", f"kinf_map must be 2D (nx, ny) or 3D (P, nx, ny); got shape {_shape(K)}")
1046      K = np.asarray(K, float)
1047      K3 = K[None] if K.ndim == 2 else K
1048      if K3.shape[0] == 0:
1049          _fail("solve_core(kinf_map)", f"at least one map is needed; got shape {_shape(K)}")
1050      if np.isinf(K3).any():
1051          p, i, j = _first(np.isinf(K3))
1052          _fail("solve_core(kinf_map)", f"k-inf must not be infinite; got {_r(K3[p, i, j])} in map {p} at ({i}, {j})")
1053      fuel = ~np.isnan(K3[0])
1054      if not fuel.any():
1055          _fail("solve_core(kinf_map)", "kinf_map must hold at least one fuel node (a finite value); got none")
1056      for p in range(1, K3.shape[0]):
1057          diff = np.isnan(K3[p]) != ~fuel
1058          if diff.any():
1059              i, j = _first(diff)
1060              if fuel[i, j]:
1061                  _fail("solve_core(kinf_map)", f"map {p} has NaN at fuel position ({i}, {j}) of map 0")
1062              _fail("solve_core(kinf_map)", f"map {p} has a value at ({i}, {j}), where map 0 has no fuel")
1063      low = fuel[None] & (K3 <= 0)
1064      if low.any():
1065          p, i, j = _first(low)
1066          _fail("solve_core(kinf_map)", f"fuel k-inf must be > 0; got {_r(K3[p, i, j])} in map {p} at ({i}, {j})")
1067      _check_params(params, "solve_core(params)")
1068      if not _is_number(tol) or tol <= 0:
1069          _fail("solve_core(tol)", f"tol must be a finite number > 0; got {_r(tol)}")
1070      return K
1071  
1072  
1073  def check_power_iteration(Ainv, kinf, phi0, tol, max_iter, beta):
1074      """E-E09: check the inputs of ``power_iteration``.
1075  
1076      Args:
1077          Ainv: square 2D numeric array (n, n).
1078          kinf: (P, n) or (n,) k-inf, finite and > 0.
1079          phi0: None, or (P, n) with positive row sums (P = 1 for a 1D ``kinf``).
1080          tol: > 0.  max_iter: an integer >= 1.  beta: None or 0 <= beta < 1.
1081  
1082      Raises:
1083          ToyBWRInputError: naming ``power_iteration(<argument>)``.
1084      """
1085      A = _numeric(Ainv, "power_iteration(Ainv)", "Ainv")
1086      if A.ndim != 2 or A.shape[0] != A.shape[1] or A.shape[0] == 0:
1087          _fail("power_iteration(Ainv)", f"Ainv must be a square 2D array; got shape {_shape(A)}")
1088      n = A.shape[0]
1089      k = _numeric(kinf, "power_iteration(kinf)", "kinf")
1090      if k.ndim not in (1, 2):
1091          _fail("power_iteration(kinf)", f"kinf must have shape (P, {n}) or ({n},); got {_shape(k)}")
1092      if k.shape[-1] != n:
1093          _fail("power_iteration(kinf)", f"last dimension must be {n} to match Ainv; got {k.shape[-1]}")
1094      k2 = k.reshape(-1, n)
1095      if k2.shape[0] == 0:
1096          _fail("power_iteration(kinf)", f"at least one row is needed; got shape {_shape(k)}")
1097      if not np.all(np.isfinite(k2)) or not np.all(k2 > 0):
1098          i, j = _first(~(np.isfinite(k2) & (k2 > 0)))
1099          _fail("power_iteration(kinf)", f"kinf must be finite and > 0; got {_r(k2[i, j])} at row {i}, node {j}")
1100      if phi0 is not None:
1101          p = _numeric(phi0, "power_iteration(phi0)", "phi0")
1102          if p.shape != k2.shape:
1103              _fail("power_iteration(phi0)", f"phi0 must have shape {k2.shape}; got {_shape(p)}")
1104          s = p.sum(axis=1)
1105          if not np.all(np.isfinite(p)) or not np.all(s > 0):
1106              _fail("power_iteration(phi0)", "phi0 must be finite with a positive sum in every row")
1107      if not _is_number(tol) or tol <= 0:
1108          _fail("power_iteration(tol)", f"tol must be a finite number > 0; got {_r(tol)}")
1109      if not _is_int(max_iter) or max_iter < 1:
1110          _fail("power_iteration(max_iter)", f"max_iter must be an integer >= 1; got {_r(max_iter)}")
1111      if beta is not None and (not _is_number(beta) or not 0 <= beta < 1):
1112          _fail("power_iteration(beta)", f"beta must be None or in [0, 1); got {_r(beta)}")
````
