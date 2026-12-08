# Appendix C. `toybwr/checks.py`

- Version 2.1.0, commit `9c10cb3` (`9c10cb3fd167ff1d1db5a7a137661ff8c948f332`).
- SHA-256 of the whole file `toybwr/checks.py` at the commit: `005d0c9045730026a4a9d92781efd976fe6ce56c464e8258996ecfae048dbd89`.
- Lines 1 to 942 of 942.

This listing is exact for version 2.1.0 (commit `9c10cb3`).  It is generated from that commit by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

````{.listing}
  1  """Input checks of the toy BWR model (SPEC-TECH-001 4; SPEC-COMP-M4.3-CHECKS 3 to 6).
  2  
  3  Every rule of SPEC-TECH-001 section 4 that runs in Python lives here, so the model code calls one
  4  function per entry point and keeps its own arithmetic unchanged.
  5  
  6  * ``ToyBWRInputError``: the one exception class for bad inputs. It is a ``ValueError``, so every
  7    caller that catches ``ValueError`` today still catches it (SPEC-TECH-001 3.9, OI-4).
  8  * Load-time rules (4.2): ``json_error`` (E-L02) and ``check_data`` (E-L03 to E-L12, with E-L16 and
  9    E-L17 after E-L08; SPEC-COMP-MC01-FUELLIB 3.8). E-L13 to E-L15 need derived values and stay in
 10    ``ToyBWR._validate``. ``check_fresh_types`` (E-L18) checks the ``fresh_types`` argument of
 11    ``ToyBWR`` (FUELLIB 3.3).
 12  * Evaluation-time rules (4.3): ``as_keys`` (E-E01, E-E02), ``as_pattern`` (E-E03), ``as_patterns``
 13    (E-E04), ``as_loading`` (E-E05 to E-E07, and E-E12 on a problem with a fresh-type selection), ``check_solve_core`` (E-E08), ``check_power_iteration``
 14    (E-E09) and ``check_operator`` (E-E10). Each returns the input in the form the model computes with,
 15    or raises ``ToyBWRInputError``.
 16  
 17  Message pattern (4.1): ``<context>: <what> must be <rule>; got <value or shape>``. A data-file context
 18  is the file's base name; a method context names the method, the argument and the data file, for
 19  example ``ToyBWR.decode(keys) [bwr_toy_data.json]``. Messages that existed before 1.0.0 keep their
 20  wording (4.1).
 21  
 22  A one-dimensional loading is a batch of one (F-0022 option A; SPEC-COMP-M4.3-CHECKS 5): the
 23  ``as_*`` functions of the evaluation entry points return it with a leading axis of length 1.
 24  
 25  Assumptions: the functions do not change their arguments. They are cheap element-wise passes (plus
 26  one row-wise sort for E-E04); CALC-004 measures their cost (SPEC-TECH-001 4.6, 11.2).
 27  """
 28  import math
 29  import numbers
 30  
 31  import numpy as np
 32  
 33  
 34  class ToyBWRInputError(ValueError):
 35      """A bad input to the toy BWR model: a data file, an argument of a public function or a
 36      command-line value (SPEC-TECH-001 4.1).
 37  
 38      It is a subclass of ``ValueError``. The message follows the pattern
 39      ``<context>: <what> must be <rule>; got <value>``, or keeps the wording of a check that existed
 40      before 1.0.0.
 41      """
 42  
 43  
 44  # ----------------------------------------------------------------------------
 45  # Small helpers
 46  # ----------------------------------------------------------------------------
 47  
 48  def _is_number(v):
 49      """Return True when ``v`` is an int or float (Python or numpy), not a bool, and finite (E-L05)."""
 50      return (isinstance(v, (numbers.Integral, numbers.Real)) and not isinstance(v, (bool, np.bool_))
 51              and math.isfinite(v))
 52  
 53  
 54  def _is_int(v):
 55      """Return True when ``v`` is an integer (Python or numpy), not a bool (E-L05 "integer")."""
 56      return isinstance(v, numbers.Integral) and not isinstance(v, (bool, np.bool_))
 57  
 58  
 59  def _fail(ctx, text):
 60      """Raise ``ToyBWRInputError`` with ``"<ctx>: <text>"``."""
 61      raise ToyBWRInputError(f"{ctx}: {text}")
 62  
 63  
 64  def _r(v):
 65      """``repr`` of a value for a message, with numpy scalars shown as plain Python numbers."""
 66      return repr(v.item() if isinstance(v, np.generic) else v)
 67  
 68  
 69  def _shape(a):
 70      """The shape of ``a`` as Python prints it, for messages."""
 71      return str(tuple(np.shape(a)))
 72  
 73  
 74  # ----------------------------------------------------------------------------
 75  # Load-time rules (SPEC-TECH-001 4.2)
 76  # ----------------------------------------------------------------------------
 77  
 78  #: Sections of the data file (E-L03): name -> required Python type.
 79  SECTIONS = (("geometry", dict), ("diffusion", dict), ("fuel_types", dict), ("cycle", dict),
 80              ("limits", dict), ("control", dict), ("inventory", list))
 81  #: Required keys of each fuel type (E-L04; ``label`` is optional).
 82  FUEL_KEYS = ("k0", "E_bo", "k_peak", "b", "cold_swing0", "cold_swing_slope", "cost_Musd")
 83  #: Required keys of ``cycle`` (E-L04).
 84  CYCLE_KEYS = ("assembly_power_MWt", "assembly_mass_tHM", "dE_step_GWd_t", "n_steps", "k_target",
 85                "target_EFPD", "linear_slope_dk_per_GWd_t")
 86  #: Required keys of ``limits`` (E-L04).
 87  LIMIT_KEYS = ("bundle_power_limit_MWt", "SDM_min", "rod_worth_dk_inf")
 88  #: Required keys of ``control`` (E-L04; ``rank_by`` is optional, default "haling").
 89  CONTROL_KEYS = ("enabled", "mode", "ceiling_width", "k_crit", "rod_worth_hot_dk_inf", "search_tol_dk",
 90                  "max_iter", "x_guess", "pc")
 91  #: Required keys of each inventory entry (E-L04).
 92  INVENTORY_KEYS = ("id", "type", "batch", "exposure")
 93  #: Required keys of ``diffusion.hot`` and ``diffusion.cold`` (E-L04).
 94  DIFFUSION_KEYS = ("D_cm", "sigma_a_per_cm", "albedo")
 95  
 96  
 97  def json_error(name, err):
 98      """E-L02: the ``ToyBWRInputError`` for a data file that is not valid JSON.
 99  
100      Args:
101          name: the data file's base name.
102          err: the ``json.JSONDecodeError`` raised by the parser.
103  
104      Returns:
105          The exception to raise, with the 4.2 message
106          ``<name>: not valid JSON at line <l> column <c> (<parser message>)``.
107      """
108      return ToyBWRInputError(f"{name}: not valid JSON at line {err.lineno} column {err.colno} ({err.msg})")
109  
110  
111  def _check_sections(d, name):
112      """E-L03: the top level is an object holding every section, each of the right type.
113  
114      Args:
115          d: the parsed JSON of the data file.
116          name: the file's base name, used as the message context.
117  
118      Returns:
119          None.
120  
121      Raises:
122          ToyBWRInputError: the top level is not an object, a section of ``SECTIONS`` is missing, or a
123              section is not of its type (object or list).
124      """
125      if not isinstance(d, dict):
126          _fail(name, f"the top level must be an object; got {type(d).__name__}")
127      for sec, kind in SECTIONS:
128          if sec not in d:
129              _fail(name, f"missing section {sec!r}")
130          if not isinstance(d[sec], kind):
131              what = "an object" if kind is dict else "a list"
132              _fail(name, f"section {sec!r} must be {what}; got {type(d[sec]).__name__}")
133  
134  
135  def _check_keys(d, name):
136      """E-L04: every key of SPEC-TECH-001 3.5 is present, except the optional and legacy ones.
137  
138      Assumes ``_check_sections`` has passed, so every section exists with its type.
139  
140      Args:
141          d: the parsed JSON of the data file.
142          name: the file's base name, used as the message context.
143  
144      Returns:
145          None.
146  
147      Raises:
148          ToyBWRInputError: naming the first missing key by its full path (for example
149              ``'cycle.n_steps'``), or a ``diffusion.<state>`` or ``fuel_types.<t>`` that is not an
150              object.
151      """
152      def need(sec, keys, prefix):
153          """Raise ``ToyBWRInputError`` for the first of ``keys`` missing from ``sec`` (path ``prefix + key``)."""
154          for k in keys:
155              if k not in sec:
156                  _fail(name, f"missing key '{prefix}{k}'")
157  
158      g = d["geometry"]
159      if "quarter_row_lengths" not in g and not ("quarter_grid" in g and "core_radius_nodes" in g):
160          _fail(name, "missing key 'geometry.quarter_row_lengths' (or the legacy pair geometry.quarter_grid and "
161                      "geometry.core_radius_nodes)")
162      need(g, ("node_width_cm", "control_cell"), "geometry.")
163      for state in ("hot", "cold"):
164          if state not in d["diffusion"]:
165              _fail(name, f"missing key 'diffusion.{state}'")
166          p = d["diffusion"][state]
167          if not isinstance(p, dict):
168              _fail(name, f"diffusion.{state} must be an object; got {type(p).__name__}")
169          need(p, DIFFUSION_KEYS, f"diffusion.{state}.")
170      for t, rec in d["fuel_types"].items():
171          if not isinstance(rec, dict):
172              _fail(name, f"fuel_types.{t} must be an object; got {type(rec).__name__}")
173          need(rec, FUEL_KEYS, f"fuel_types.{t}.")
174      need(d["cycle"], CYCLE_KEYS, "cycle.")
175      need(d["limits"], LIMIT_KEYS, "limits.")
176      need(d["control"], CONTROL_KEYS, "control.")
177      for i, e in enumerate(d["inventory"]):
178          if isinstance(e, dict):              # a non-object entry is E-L12's fault
179              need(e, INVENTORY_KEYS, f"inventory[{i}].")
180  
181  
182  def _positive(name, path, v, strict=True, form="must be {rule}; got {v!r}"):
183      """E-L05 then a lower bound: ``v`` is a finite number, > 0 (``strict``) or >= 0.
184  
185      Args:
186          name: the file's base name, used as the message context.
187          path: the key path of ``v`` in the file, for example ``diffusion.hot.D_cm``.
188          v: the value to check.
189          strict: True for > 0, False for >= 0.
190          form: the text after ``path`` when the bound fails; ``{rule}`` and ``{v!r}`` are filled in.
191  
192      Returns:
193          None.
194  
195      Raises:
196          ToyBWRInputError: ``v`` is not a finite number (E-L05), or it breaks the bound.
197      """
198      rule = "> 0" if strict else ">= 0"
199      if not _is_number(v):
200          _fail(name, f"{path} must be a finite number {rule}; got {v!r}")
201      if (v <= 0) if strict else (v < 0):
202          _fail(name, f"{path} " + form.format(rule=rule, v=v))
203  
204  
205  def _check_geometry(g, name):
206      """E-L06 (with E-L05 on its keys): outline, its octant symmetry, node width and control cell.
207  
208      Args:
209          g: the ``geometry`` section.
210          name: the file's base name, used as the message context.
211  
212      Returns:
213          None.
214  
215      Raises:
216          ToyBWRInputError: at the first geometry rule broken; a bad ``quarter_row_lengths`` order keeps
217              the v0 wording (4.1).
218      """
219      if "quarter_row_lengths" in g:
220          rows = g["quarter_row_lengths"]
221          if not isinstance(rows, list) or not all(_is_int(r) for r in rows):
222              _fail(name, f"geometry.quarter_row_lengths must be a list of integers; got {rows!r}")
223          if not rows or min(rows) < 1 or any(a < b for a, b in zip(rows, rows[1:])):
224              # v0 wording kept (4.1)
225              _fail(name, "quarter_row_lengths must be positive and non-increasing")
226          n = max(len(rows), rows[0])
227          mask = np.zeros((n, n), bool)
228          for i, r in enumerate(rows):
229              mask[i, :r] = True
230          if not np.array_equal(mask, mask.T):
231              _fail(name, "geometry.quarter_row_lengths must give an outline symmetric about the diagonal "
232                          "(octant symmetry)")
233      else:
234          qg, rad = g["quarter_grid"], g["core_radius_nodes"]
235          if not _is_int(qg) or qg < 1:
236              _fail(name, f"geometry.quarter_grid must be an integer >= 1; got {qg!r}")
237          _positive(name, "geometry.core_radius_nodes", rad)
238          # the legacy circular outline is symmetric about the diagonal by construction
239      _positive(name, "geometry.node_width_cm", g["node_width_cm"])
240      cc = g["control_cell"]
241      if not _is_int(cc) or cc < 1:
242          _fail(name, f"geometry.control_cell must be an integer >= 1; got {cc!r}")
243  
244  
245  def _check_diffusion(diff, name):
246      """E-L07: ``D_cm`` > 0, ``sigma_a_per_cm`` > 0 and 0 <= ``albedo`` <= 1 for hot and cold.
247  
248      Args:
249          diff: the ``diffusion`` section.
250          name: the file's base name, used as the message context.
251  
252      Returns:
253          None.
254  
255      Raises:
256          ToyBWRInputError: naming the first value that is not a finite number or is out of range.
257      """
258      for state in ("hot", "cold"):
259          p = diff[state]
260          _positive(name, f"diffusion.{state}.D_cm", p["D_cm"])
261          _positive(name, f"diffusion.{state}.sigma_a_per_cm", p["sigma_a_per_cm"])
262          a = p["albedo"]
263          if not _is_number(a) or not 0 <= a <= 1:
264              _fail(name, f"diffusion.{state}.albedo must be in [0, 1]; got {a!r}")
265  
266  
267  def _check_fuel_types(ft, name):
268      """E-L08: at least one type; the v0 rules with their wording; ``b`` and ``cost_Musd`` >= 0;
269      ``label`` a string when present.
270  
271      Args:
272          ft: the ``fuel_types`` section, {type name: record}.
273          name: the file's base name, used as the message context.
274  
275      Returns:
276          None.
277  
278      Raises:
279          ToyBWRInputError: at the first rule broken; the two v0 rules keep their v0 wording, without
280              a file context (4.1).
281      """
282      if not ft:
283          _fail(name, "fuel_types must define at least one fuel type; got none")
284      types = sorted(ft)
285      for k in FUEL_KEYS:
286          if not all(_is_number(ft[t][k]) for t in types):
287              raise ToyBWRInputError(f"fuel-type field {k!r} must be finite numbers")   # v0 wording (4.1)
288      if any(ft[t]["k0"] <= 0 or ft[t]["k_peak"] <= 0 or ft[t]["E_bo"] < 0 for t in types):
289          raise ToyBWRInputError("fuel types need k0 > 0, k_peak > 0 and E_bo >= 0")    # v0 wording (4.1)
290      for t in types:
291          for k in ("b", "cost_Musd"):
292              _positive(name, f"fuel_types.{t}.{k}", ft[t][k], strict=False,
293                        form="must be a finite number {rule}; got {v!r}")
294          if "label" in ft[t] and not isinstance(ft[t]["label"], str):
295              _fail(name, f"fuel_types.{t}.label must be a string; got {ft[t]['label']!r}")
296  
297  
298  #: Descriptor keys of a fuel type (SPEC-COMP-MC01-FUELLIB 3.2), checked by E-L16.
299  DESCRIPTOR_KEYS = ("enrichment_wt_pct", "gd2o3_wt_pct", "n_gd_rods")
300  
301  
302  def _j(v):
303      """A value for a message as the data file writes it: ``null``, ``true`` and ``false`` for None
304      and the bools, ``repr`` (numpy scalars as plain numbers) otherwise."""
305      if v is None or isinstance(v, (bool, np.bool_)):
306          return {None: "null", True: "true", False: "false"}[None if v is None else bool(v)]
307      return _r(v)
308  
309  
310  def _check_descriptors(ft, name):
311      """E-L16 and E-L17: the descriptor keys of a described fuel type agree with each other and with
312      its curve (SPEC-COMP-MC01-FUELLIB 3.8).
313  
314      A fuel type is described when it has at least one of ``DESCRIPTOR_KEYS`` or a ``library`` key. A
315      2.0.0 data file has no described type, so every file 2.0.0 accepted is still accepted (B-9.11).
316      Assumes E-L08 has passed, so the curve keys are finite numbers.
317  
318      Args:
319          ft: the ``fuel_types`` section, {type name: record}.
320          name: the file's base name, used as the message context.
321  
322      Returns:
323          None.
324  
325      Raises:
326          ToyBWRInputError: at the first rule broken, types taken in sorted order and rules in the order
327              E-L16 (a) to (h), then E-L17.
328      """
329      for t in sorted(ft):
330          rec = ft[t]
331          if "library" not in rec and not any(k in rec for k in DESCRIPTOR_KEYS):
332              continue                                   # not described: the 2.0.0 rules only
333          p = f"fuel_types.{t}"
334          for k in DESCRIPTOR_KEYS:                                                       # (a)
335              if k not in rec:
336                  _fail(name, f"missing key '{p}.{k}'")
337          if "library" in rec and not isinstance(rec["library"], (bool, np.bool_)):        # (b)
338              _fail(name, f"{p}.library must be true or false; got {_j(rec['library'])}")
339          e, g, n = rec["enrichment_wt_pct"], rec["gd2o3_wt_pct"], rec["n_gd_rods"]
340          if not _is_number(e) or not 0 < e <= 20:                                          # (c)
341              _fail(name, f"{p}.enrichment_wt_pct must be a number in (0, 20]; got {_j(e)}")
342          if not _is_int(n) or n < 0:                                                       # (d)
343              _fail(name, f"{p}.n_gd_rods must be an integer >= 0; got {_j(n)}")
344          if (g is None and n == 0) or (g is not None and (not _is_number(g) or not 0 <= g <= 20)):   # (e)
345              _fail(name, f"{p}.gd2o3_wt_pct must be a number in [0, 20] (null only for a type with Gd rods); "
346                          f"got {_j(g)}")
347          if n == 0 and g != 0:                                                             # (f)
348              _fail(name, f"{p} has n_gd_rods 0 but gd2o3_wt_pct {_j(g)}; a type without Gd rods has "
349                          f"gd2o3_wt_pct 0")
350          if n > 0 and g == 0:
351              _fail(name, f"{p} has n_gd_rods {n} but gd2o3_wt_pct 0; a type with Gd rods has gd2o3_wt_pct "
352                          f"> 0 (or null when not stated)")
353          if n == 0 and rec["E_bo"] > 0:                                                    # (g)
354              _fail(name, f"{p} has no Gd rods but E_bo {_j(rec['E_bo'])}; a type without Gd has E_bo 0")
355          if n > 0 and rec["E_bo"] == 0:
356              _fail(name, f"{p} has {n} Gd rods but E_bo 0; a type with Gd has E_bo > 0 (a two-mode curve)")
357          if rec["cost_Musd"] <= 0:                                                         # (h)
358              _fail(name, f"{p}.cost_Musd must be > 0; got {_j(rec['cost_Musd'])}")
359          if rec["E_bo"] == 0 and rec["k_peak"] != rec["k0"]:                               # E-L17
360              # exact equality: CALC-017 writes the same number to both keys; anything else makes
361              # kinf_two_mode jump at E = 0 (SPEC-TECH-001 8.4)
362              _fail(name, f"{p} has E_bo 0, so k_peak must equal k0 (a single-mode curve); got k0 "
363                          f"{_j(rec['k0'])}, k_peak {_j(rec['k_peak'])}")
364  
365  
366  def _check_cycle(c, name):
367      """E-L09: every cycle value > 0, ``n_steps`` an integer >= 1.
368  
369      Args:
370          c: the ``cycle`` section.
371          name: the file's base name, used as the message context.
372  
373      Returns:
374          None.
375  
376      Raises:
377          ToyBWRInputError: naming the first value that breaks its rule.
378      """
379      for k in ("assembly_power_MWt", "assembly_mass_tHM", "dE_step_GWd_t"):
380          _positive(name, f"cycle.{k}", c[k])
381      if not _is_int(c["n_steps"]) or c["n_steps"] < 1:
382          _fail(name, f"cycle.n_steps must be an integer >= 1; got {c['n_steps']!r}")
383      for k in ("k_target", "target_EFPD", "linear_slope_dk_per_GWd_t"):
384          _positive(name, f"cycle.{k}", c[k])
385  
386  
387  def _check_limits(lim, name):
388      """E-L10: every value finite (v0 wording); the power limit and SDM_min > 0 (divisors); the cold
389      blade worth >= 0.
390  
391      Args:
392          lim: the ``limits`` section.
393          name: the file's base name, used as the message context.
394  
395      Returns:
396          None.
397  
398      Raises:
399          ToyBWRInputError: a value that is not a finite number (v0 wording, 4.1), or a bound broken.
400      """
401      for k, v in lim.items():
402          if not _is_number(v):
403              raise ToyBWRInputError(f"limit {k!r} must be a finite number, got {v!r}")   # v0 wording (4.1)
404      _positive(name, "limits.bundle_power_limit_MWt", lim["bundle_power_limit_MWt"])
405      _positive(name, "limits.SDM_min", lim["SDM_min"])
406      _positive(name, "limits.rod_worth_dk_inf", lim["rod_worth_dk_inf"], strict=False)
407  
408  
409  def _check_control(c, name):
410      """E-L11: the v0 control rules with their wording, then ``ceiling_width`` > 0 in ceiling mode.
411  
412      Args:
413          c: the ``control`` section.
414          name: the file's base name, used as the message context.
415  
416      Returns:
417          None.
418  
419      Raises:
420          ToyBWRInputError: at the first rule broken; the v0 rules keep their v0 wording, without a
421              file context (4.1).
422      """
423      if c.get("mode") not in ("sequence", "ceiling"):
424          raise ToyBWRInputError("control mode must be 'sequence' or 'ceiling'")
425      if c.get("rank_by", "haling") not in ("haling", "kinf", "power"):
426          raise ToyBWRInputError("control rank_by must be 'haling', 'kinf' or 'power'")
427      for k in ("k_crit", "rod_worth_hot_dk_inf", "search_tol_dk", "x_guess", "ceiling_width"):
428          if not _is_number(c[k]) or c[k] < 0:
429              raise ToyBWRInputError(f"control field {k!r} must be a finite number >= 0")
430      if not _is_int(c["max_iter"]) or c["max_iter"] < 1 or not all(isinstance(c[k], bool) for k in ("enabled", "pc")):
431          raise ToyBWRInputError("control needs an integer max_iter >= 1 and booleans enabled and pc")
432      if c["mode"] == "ceiling" and c["ceiling_width"] <= 0:
433          _fail(name, f"control.ceiling_width must be > 0 in ceiling mode; got {c['ceiling_width']!r}")
434  
435  
436  def _check_inventory(inv, ft, name):
437      """E-L12: a non-empty list of objects; a defined type, a non-empty batch name, an exposure in
438      0-70 GWd/t (v0 wording) and an id equal to the entry's index. From 2.1.0 the type must not be a
439      library type (SPEC-COMP-MC01-FUELLIB 3.8).
440  
441      Args:
442          inv: the ``inventory`` section (a list).
443          ft: the ``fuel_types`` section, for the defined type names.
444          name: the file's base name, used as the message context.
445  
446      Returns:
447          None.
448  
449      Raises:
450          ToyBWRInputError: naming the first entry that breaks a rule, by its index.
451      """
452      if not inv:
453          _fail(name, "inventory must be a non-empty list; got 0 entries")
454      defined = ", ".join(sorted(ft))
455      for i, e in enumerate(inv):
456          if not isinstance(e, dict):
457              _fail(name, f"inventory[{i}] must be an object; got {type(e).__name__}")
458          t = e["type"]
459          if not isinstance(t, str) or t not in ft:
460              _fail(name, f"inventory[{i}].type {t!r} is not a defined fuel type (defined: {defined})")
461          if ft[t].get("library") is True:
462              # the library is a menu for fresh fuel; the file's own inventory is the default problem,
463              # whose types are the non-library ones (SPEC-COMP-MC01-FUELLIB 3.8)
464              _fail(name, f"inventory[{i}].type {t!r} is a library type; the data file's inventory uses "
465                          f"non-library types only")
466          b = e["batch"]
467          if not isinstance(b, str) or not b:
468              _fail(name, f"inventory[{i}].batch must be a non-empty string; got {b!r}")
469          x = e["exposure"]
470          if not _is_number(x):
471              _fail(name, f"inventory[{i}].exposure must be a finite number; got {x!r}")
472          if x < 0 or x > 70:
473              raise ToyBWRInputError("candidate exposures must lie in 0-70 GWd/t")      # v0 wording (4.1)
474          if not _is_int(e["id"]) or e["id"] != i:
475              _fail(name, f"inventory[{i}].id must equal its index {i}; got {e['id']!r}")
476  
477  
478  def check_data(d, name):
479      """Check a loaded data file against E-L03 to E-L12 (SPEC-TECH-001 4.2), in that order, with
480      E-L16 and E-L17 right after E-L08 (SPEC-COMP-MC01-FUELLIB 3.8).
481  
482      E-L05 (numbers are int or float, not bool, finite, integers where 3.5 says int) is applied by each
483      of E-L06 to E-L12 to its own keys, as the first step of that rule (SPEC-COMP-M4.3-CHECKS 3).
484  
485      Args:
486          d: the parsed JSON of the file. It is not changed.
487          name: the file's base name, used as the message context.
488  
489      Returns:
490          None.
491  
492      Raises:
493          ToyBWRInputError: at the first rule the file breaks.
494      """
495      _check_sections(d, name)
496      _check_keys(d, name)
497      _check_geometry(d["geometry"], name)
498      _check_diffusion(d["diffusion"], name)
499      _check_fuel_types(d["fuel_types"], name)
500      _check_descriptors(d["fuel_types"], name)
501      _check_cycle(d["cycle"], name)
502      _check_limits(d["limits"], name)
503      _check_control(d["control"], name)
504      _check_inventory(d["inventory"], d["fuel_types"], name)
505  
506  
507  def check_fresh_types(fresh_types, d, name):
508      """E-L18: check the ``fresh_types`` argument of ``ToyBWR`` (SPEC-COMP-MC01-FUELLIB 3.3).
509  
510      Runs after ``check_data``, so ``d`` is a valid data file.
511  
512      Args:
513          fresh_types: None, ``"all"``, or a list or tuple of fuel-type names (str).
514          d: the checked data file (its ``fuel_types`` and ``inventory`` are read).
515          name: the file's base name; the context is ``ToyBWR(fresh_types) [<name>]``.
516  
517      Returns:
518          None for None (the default problem); otherwise the selected names, expanded ("all" gives
519          every fuel type of the file) and sorted.
520  
521      Raises:
522          ToyBWRInputError: a wrong kind, a str other than "all", a non-str element, an empty list, a
523              name given twice, an unknown name, or a file whose inventory has no fresh entry (3.3 table).
524      """
525      if fresh_types is None:
526          return None
527      ctx = f"ToyBWR(fresh_types) [{name}]"
528      ft = d["fuel_types"]
529      kinds = "fresh_types must be None, 'all' or a list of fuel-type names"
530      if isinstance(fresh_types, str):
531          if fresh_types != "all":
532              _fail(ctx, f"{kinds}; got {fresh_types!r} (put one name in a list: [{fresh_types!r}])")
533          sel = sorted(ft)
534      elif isinstance(fresh_types, (list, tuple)):
535          if not fresh_types:
536              _fail(ctx, f"fresh_types must name at least one fuel type; got {list(fresh_types)!r}")
537          seen = set()
538          for i, t in enumerate(fresh_types):
539              if not isinstance(t, str):
540                  _fail(ctx, f"fresh_types[{i}] must be a fuel-type name (str); got {_r(t)}")
541              if t not in ft:
542                  _fail(ctx, f"fresh_types[{i}] {t!r} is not a fuel type of this data file "
543                             f"(defined: {', '.join(sorted(ft))})")
544              if t in seen:
545                  _fail(ctx, f"fresh_types names {t!r} twice")
546              seen.add(t)
547          sel = sorted(str(t) for t in fresh_types)
548      else:
549          _fail(ctx, f"{kinds}; got {_r(fresh_types)}")
550      if not any(e["batch"] == "fresh" for e in d["inventory"]):
551          _fail(ctx, "fresh_types needs at least one fresh entry in the inventory to set the number of fresh "
552                     "candidates per type; this data file has none")
553      return sel
554  
555  
556  # ----------------------------------------------------------------------------
557  # Evaluation-time rules (SPEC-TECH-001 4.3)
558  # ----------------------------------------------------------------------------
559  
560  def _numeric(a, ctx, what):
561      """Return ``a`` as an array; raise unless its dtype is an int or float type (bool is refused).
562  
563      Args:
564          a: the argument as given (array-like).
565          ctx: the message context.
566          what: the argument's name in the message.
567  
568      Returns:
569          ``np.asarray(a)`` (no copy when ``a`` already is an array).
570  
571      Raises:
572          ToyBWRInputError: ``<ctx>: <what> must be numbers; got dtype <dtype>``.
573      """
574      a = np.asarray(a)
575      if a.dtype.kind not in "iuf":
576          _fail(ctx, f"{what} must be numbers; got dtype {a.dtype}")
577      return a
578  
579  
580  def _batch(a, width, ctx, what):
581      """Return ``a`` as a (P, width) batch; a 1D array of length ``width`` is a batch of one (F-0022 A).
582  
583      P is the number of loadings (rows) in the batch.
584  
585      Args:
586          a: an array.
587          width: the required length of each row (n_cand or n_pos).
588          ctx: the message context.
589          what: the argument's name in the message.
590  
591      Returns:
592          ``a`` itself when it is 2D, else a (1, width) view of it.
593  
594      Raises:
595          ToyBWRInputError: for any other shape, and for P = 0 ("at least one loading is needed").
596      """
597      if a.ndim == 1 and a.shape[0] == width:
598          return a[None, :]
599      if a.ndim != 2 or a.shape[1] != width:
600          _fail(ctx, f"{what} must have shape (P, {width}) or ({width},); got {_shape(a)}")
601      if a.shape[0] == 0:
602          _fail(ctx, f"at least one loading is needed; got shape {_shape(a)}")
603      return a
604  
605  
606  def _first(mask):
607      """The index tuple of the first True of a bool array (row-major order)."""
608      return np.unravel_index(int(np.argmax(mask)), mask.shape)
609  
610  
611  def as_keys(keys, n_cand, ctx):
612      """E-E01, E-E02: check the keys given to ``decode``.
613  
614      Args:
615          keys: (P, n_cand) or (n_cand,) numbers; values outside [0, 1] are allowed (E-E02, B-9.11).
616          n_cand: the number of candidates.
617          ctx: the message context, e.g. ``ToyBWR.decode(keys) [bwr_toy_data.json]``.
618  
619      Returns:
620          A float (P, n_cand) array (no copy when the input already is one).
621  
622      Raises:
623          ToyBWRInputError: non-numeric, wrong shape, P = 0, or a value that is not finite.
624      """
625      a = _numeric(keys, ctx, "keys")
626      if a.ndim != 1 and not (a.ndim == 2 and a.shape[1] == n_cand):
627          _fail(ctx, f"keys must have shape (P, {n_cand}); got {_shape(a)}")
628      a = _batch(a, n_cand, ctx, "keys")
629      a = np.asarray(a, float)
630      fin = np.isfinite(a)
631      if not fin.all():
632          i, j = _first(~fin)
633          _fail(ctx, f"keys must be finite; got {_r(a[i, j])} at loading {i}, candidate {j}")
634      return a
635  
636  
637  def as_pattern(pattern, n_pos, n_cand, ctx):
638      """E-E03: check the loading pattern given to ``encode``.
639  
640      Args:
641          pattern: (n_pos,) integer candidate ids.
642          n_pos, n_cand: core positions and candidates.
643          ctx: the message context.
644  
645      Returns:
646          The pattern as an integer (n_pos,) array.
647  
648      Raises:
649          ToyBWRInputError: not integer, wrong shape, an id outside 0..n_cand-1, or an id twice.
650      """
651      p = np.asarray(pattern)
652      if p.dtype.kind not in "iu":
653          _fail(ctx, f"pattern must be integer candidate ids; got dtype {p.dtype}")
654      if p.shape != (n_pos,):
655          _fail(ctx, f"pattern must have shape ({n_pos},); got {_shape(p)}")
656      bad = (p < 0) | (p >= n_cand)
657      if bad.any():
658          k = int(np.argmax(bad))
659          _fail(ctx, f"candidate ids must be 0..{n_cand - 1}; got {int(p[k])} at position {k}")
660      s = np.sort(p)
661      dup = s[1:] == s[:-1]
662      if dup.any():
663          _fail(ctx, f"candidate {int(s[1:][dup][0])} appears twice")
664      return p
665  
666  
667  def _ids_list(pos):
668      """'7 and 22', or '7, 22 and 30' for the positions of a repeated candidate."""
669      pos = [str(int(x)) for x in pos]
670      return pos[0] if len(pos) == 1 else ", ".join(pos[:-1]) + " and " + pos[-1]
671  
672  
673  def as_patterns(pat, n_pos, n_cand, ctx):
674      """E-E04: check the loading patterns given to ``evaluate_patterns``.
675  
676      Args:
677          pat: (P, n_pos) or (n_pos,) integer candidate ids.
678          n_pos, n_cand: core positions and candidates.
679          ctx: the message context.
680  
681      Returns:
682          An integer (P, n_pos) array (no copy when the input already is one).
683  
684      Raises:
685          ToyBWRInputError: not integer, wrong shape, P = 0, an id outside 0..n_cand-1, or a candidate
686              loaded twice in one loading (one row-wise sort finds it).
687      """
688      p = np.asarray(pat)
689      if p.dtype.kind not in "iu":
690          _fail(ctx, f"pat must be integer candidate ids; got dtype {p.dtype}")
691      p = _batch(p, n_pos, ctx, "pat")
692      bad = (p < 0) | (p >= n_cand)
693      if bad.any():
694          i, j = _first(bad)
695          _fail(ctx, f"candidate ids must be 0..{n_cand - 1}; got {int(p[i, j])} at loading {i}, position {j}")
696      s = np.sort(p, axis=1)
697      dup = s[:, 1:] == s[:, :-1]
698      if dup.any():
699          i = int(np.argmax(dup.any(axis=1)))
700          c = int(s[i, 1:][dup[i]][0])
701          _fail(ctx, f"loading {i} loads candidate {c} at positions {_ids_list(np.flatnonzero(p[i] == c))}")
702      return p
703  
704  
705  def as_loading(t, E0, fresh, cost, n_fresh, *, n_pos, types, kinf_hot, kinf_cold, ctx, fresh_types=None):
706      """E-E05 to E-E07, and E-E12: check the loadings given to ``evaluate_loading``.
707  
708      A batch of one (F-0022 A): ``t`` and ``E0`` both of shape (n_pos,), ``fresh`` (n_pos,), and
709      ``cost`` and ``n_fresh`` scalars or shape (1,). The rule is all or nothing per call: a 1D
710      ``fresh`` with a 2D ``t`` is a shape error.
711  
712      Args:
713          t: fuel-type indexes, integer (or float with whole values), (P, n_pos) or (n_pos,).
714          E0: BOC exposures in GWd/t, the shape of ``t``.
715          fresh: None or a bool-like array of the shape of ``t``.
716          cost, n_fresh: None or finite values of shape (P,).
717          n_pos: core positions.
718          types: the fuel-type names, in index order.
719          kinf_hot, kinf_cold: the model's k-inf functions ``(t, E) -> k``, for the E-E06 rule.
720          ctx: a function ``arg -> context string`` (the context names the argument).
721          fresh_types: keyword only; None, or the fresh types of a problem built with a selection.
722              When given with ``fresh``, every position marked fresh must hold one of them (E-E12,
723              SPEC-COMP-MC01-FUELLIB 3.4). None runs no such check, as before 2.1.0.
724  
725      Returns:
726          ``(t, E0, fresh, cost, n_fresh)`` in batch form: t int (P, n_pos), E0 float (P, n_pos),
727          fresh bool (P, n_pos) or None, cost and n_fresh (P,) arrays or None.
728  
729      Raises:
730          ToyBWRInputError: at the first rule broken, naming the argument, the loading and position.
731      """
732      n_types = len(types)
733      # E-E05: fuel types
734      ta = np.asarray(t)
735      if ta.dtype.kind == "f":
736          whole = np.isfinite(ta) & (ta == np.floor(ta))
737          if whole.all():
738              ta = ta.astype(np.int64)            # whole values are accepted (note 4, E-E05)
739          else:
740              # Batch form first, so the message can name loading and position (4.1 "got <value>");
741              # an array of another shape stops here with the shape message instead.
742              tb = _batch(ta, n_pos, ctx("t"), "t")
743              i, j = _first(~whole.reshape(tb.shape))
744              _fail(ctx("t"), f"fuel-type indexes must be whole numbers; got {_r(tb[i, j])} at loading {i}, "
745                              f"position {j}")
746      elif ta.dtype.kind not in "iu":
747          _fail(ctx("t"), f"fuel-type indexes must be integers; got dtype {ta.dtype}")
748      one = ta.ndim == 1
749      ta = _batch(ta, n_pos, ctx("t"), "t")
750      P = ta.shape[0]
751      bad = (ta < 0) | (ta >= n_types)
752      if bad.any():
753          i, j = _first(bad)
754          _fail(ctx("t"), f"fuel-type index must be 0..{n_types - 1} ({', '.join(types)}); got {int(ta[i, j])} "
755                          f"at loading {i}, position {j}")
756      # E-E06: exposures
757      Ea = _numeric(E0, ctx("E0"), "E0")
758      want = (n_pos,) if one else (P, n_pos)
759      if Ea.shape != want:
760          _fail(ctx("E0"), f"E0 must have shape {want} (the shape of t); got {_shape(Ea)}")
761      Ea = np.asarray(Ea, float).reshape(P, n_pos)
762      fin = np.isfinite(Ea)
763      if not fin.all():
764          i, j = _first(~fin)
765          _fail(ctx("E0"), f"exposures must be finite; got {_r(Ea[i, j])} at loading {i}, position {j}")
766      neg = Ea < 0
767      if neg.any():
768          i, j = _first(neg)
769          _fail(ctx("E0"), f"exposures must be >= 0 GWd/t; got {Ea[i, j]:g} at loading {i}, position {j}")
770      nonpos = (kinf_hot(ta, Ea) <= 0) | (kinf_cold(ta, Ea) <= 0)
771      if nonpos.any():
772          i, j = _first(nonpos)
773          v = Ea[i, j]
774          hint = "; exposures are in GWd/t (was MWd/t passed?)" if v > 1000 else ""
775          _fail(ctx("E0"), f"exposure {v:g} GWd/t at loading {i}, position {j} gives non-positive k-inf for type "
776                           f"{types[ta[i, j]]}{hint}")
777      # E-E07: fresh mask, cost and fresh count
778      fr = None
779      if fresh is not None:
780          fa = np.asarray(fresh)
781          if fa.shape != want:
782              _fail(ctx("fresh"), f"fresh must have shape {want}; got {_shape(fa)}")
783          if fa.dtype.kind != "b":
784              if fa.dtype.kind not in "iuf" or not np.all((fa == 0) | (fa == 1)):
785                  _fail(ctx("fresh"), f"fresh must be bool (or 0 and 1); got dtype {fa.dtype}")
786          fr = np.asarray(fa, bool).reshape(P, n_pos)
787          if fresh_types is not None:
788              # E-E12: a fresh position must hold a fresh type of this problem
789              allowed = np.array([n in fresh_types for n in types])
790              badf = fr & ~allowed[ta]
791              if badf.any():
792                  i, j = _first(badf)
793                  _fail(ctx("fresh"), f"loading {i}, position {j} is marked fresh with type {types[ta[i, j]]}, which is "
794                                      f"not a fresh type of this problem (fresh types: {', '.join(fresh_types)})")
795      out = []
796      for name, v in (("cost", cost), ("n_fresh", n_fresh)):
797          if v is None:
798              out.append(None)
799              continue
800          va = np.asarray(v)
801          if not (va.shape == (P,) or (one and va.shape == ())):
802              _fail(ctx(name), f"{name} must have shape ({P},); got {_shape(va)}")
803          if va.dtype.kind not in "iuf" or not np.all(np.isfinite(va)):
804              _fail(ctx(name), f"{name} must be finite numbers; got {_r(va.tolist())}")
805          out.append(va.reshape(P))
806      return ta, Ea, fr, out[0], out[1]
807  
808  
809  def _check_params(params, ctx):
810      """E-E10 on a parameter dict: ``D``, ``sigma_a``, ``h`` > 0, 0 <= ``albedo`` <= 1, ``symmetry``.
811  
812      Args:
813          params: the dict given to ``build_operator`` or ``solve_core``; ``symmetry`` is optional
814              (default "quarter").
815          ctx: the message context, for example ``build_operator(params)``.
816  
817      Returns:
818          None.
819  
820      Raises:
821          ToyBWRInputError: ``params`` is not a dict, a key is missing, or a value breaks its rule.
822      """
823      if not isinstance(params, dict):
824          _fail(ctx, f"params must be a dict; got {type(params).__name__}")
825      for k in ("D", "sigma_a", "h"):
826          if k not in params:
827              _fail(ctx, f"params must have the key {_r(k)}")
828          if not _is_number(params[k]) or params[k] <= 0:
829              _fail(ctx, f"{k} must be a finite number > 0; got {_r(params[k])}")
830      if "albedo" not in params:
831          _fail(ctx, "params must have the key 'albedo'")
832      a = params["albedo"]
833      if not _is_number(a) or not 0 <= a <= 1:
834          _fail(ctx, f"albedo must be in [0, 1]; got {_r(a)}")
835      sym = params.get("symmetry", "quarter")
836      if sym not in ("quarter", "none"):
837          _fail(ctx, f"symmetry must be 'quarter' or 'none'; got {_r(sym)}")
838  
839  
840  def check_operator(mask, params):
841      """E-E10: check the inputs of ``build_operator``.
842  
843      Args:
844          mask: 2D bool array with at least one True.
845          params: dict with ``D``, ``sigma_a``, ``h`` (> 0), ``albedo`` (0 to 1), optional ``symmetry``.
846  
847      Raises:
848          ToyBWRInputError: naming ``build_operator(mask)`` or ``build_operator(params)``.
849      """
850      m = np.asarray(mask)
851      if m.dtype.kind != "b" or m.ndim != 2:
852          _fail("build_operator(mask)", f"mask must be a 2D bool array; got dtype {m.dtype}, shape {_shape(m)}")
853      if not m.any():
854          _fail("build_operator(mask)", "mask must hold at least one fuel node (True); got none")
855      _check_params(params, "build_operator(params)")
856  
857  
858  def check_solve_core(kinf_map, params, tol):
859      """E-E08: check the inputs of ``solve_core``.
860  
861      Args:
862          kinf_map: (nx, ny) or (P, nx, ny) nodal k-inf, NaN where there is no fuel.
863          params: as for ``build_operator`` (E-E10).
864          tol: the stop tolerance, > 0.
865  
866      Returns:
867          The maps as a float array of the given shape.
868  
869      Raises:
870          ToyBWRInputError: wrong dimensions, no fuel, an infinity, k-inf <= 0, NaN layouts that differ
871              between maps, bad params, or tol <= 0.
872      """
873      K = _numeric(kinf_map, "solve_core(kinf_map)", "kinf_map")
874      if K.ndim not in (2, 3):
875          _fail("solve_core(kinf_map)", f"kinf_map must be 2D (nx, ny) or 3D (P, nx, ny); got shape {_shape(K)}")
876      K = np.asarray(K, float)
877      K3 = K[None] if K.ndim == 2 else K
878      if K3.shape[0] == 0:
879          _fail("solve_core(kinf_map)", f"at least one map is needed; got shape {_shape(K)}")
880      if np.isinf(K3).any():
881          p, i, j = _first(np.isinf(K3))
882          _fail("solve_core(kinf_map)", f"k-inf must not be infinite; got {_r(K3[p, i, j])} in map {p} at ({i}, {j})")
883      fuel = ~np.isnan(K3[0])
884      if not fuel.any():
885          _fail("solve_core(kinf_map)", "kinf_map must hold at least one fuel node (a finite value); got none")
886      for p in range(1, K3.shape[0]):
887          diff = np.isnan(K3[p]) != ~fuel
888          if diff.any():
889              i, j = _first(diff)
890              if fuel[i, j]:
891                  _fail("solve_core(kinf_map)", f"map {p} has NaN at fuel position ({i}, {j}) of map 0")
892              _fail("solve_core(kinf_map)", f"map {p} has a value at ({i}, {j}), where map 0 has no fuel")
893      low = fuel[None] & (K3 <= 0)
894      if low.any():
895          p, i, j = _first(low)
896          _fail("solve_core(kinf_map)", f"fuel k-inf must be > 0; got {_r(K3[p, i, j])} in map {p} at ({i}, {j})")
897      _check_params(params, "solve_core(params)")
898      if not _is_number(tol) or tol <= 0:
899          _fail("solve_core(tol)", f"tol must be a finite number > 0; got {_r(tol)}")
900      return K
901  
902  
903  def check_power_iteration(Ainv, kinf, phi0, tol, max_iter, beta):
904      """E-E09: check the inputs of ``power_iteration``.
905  
906      Args:
907          Ainv: square 2D numeric array (n, n).
908          kinf: (P, n) or (n,) k-inf, finite and > 0.
909          phi0: None, or (P, n) with positive row sums (P = 1 for a 1D ``kinf``).
910          tol: > 0.  max_iter: an integer >= 1.  beta: None or 0 <= beta < 1.
911  
912      Raises:
913          ToyBWRInputError: naming ``power_iteration(<argument>)``.
914      """
915      A = _numeric(Ainv, "power_iteration(Ainv)", "Ainv")
916      if A.ndim != 2 or A.shape[0] != A.shape[1] or A.shape[0] == 0:
917          _fail("power_iteration(Ainv)", f"Ainv must be a square 2D array; got shape {_shape(A)}")
918      n = A.shape[0]
919      k = _numeric(kinf, "power_iteration(kinf)", "kinf")
920      if k.ndim not in (1, 2):
921          _fail("power_iteration(kinf)", f"kinf must have shape (P, {n}) or ({n},); got {_shape(k)}")
922      if k.shape[-1] != n:
923          _fail("power_iteration(kinf)", f"last dimension must be {n} to match Ainv; got {k.shape[-1]}")
924      k2 = k.reshape(-1, n)
925      if k2.shape[0] == 0:
926          _fail("power_iteration(kinf)", f"at least one row is needed; got shape {_shape(k)}")
927      if not np.all(np.isfinite(k2)) or not np.all(k2 > 0):
928          i, j = _first(~(np.isfinite(k2) & (k2 > 0)))
929          _fail("power_iteration(kinf)", f"kinf must be finite and > 0; got {_r(k2[i, j])} at row {i}, node {j}")
930      if phi0 is not None:
931          p = _numeric(phi0, "power_iteration(phi0)", "phi0")
932          if p.shape != k2.shape:
933              _fail("power_iteration(phi0)", f"phi0 must have shape {k2.shape}; got {_shape(p)}")
934          s = p.sum(axis=1)
935          if not np.all(np.isfinite(p)) or not np.all(s > 0):
936              _fail("power_iteration(phi0)", "phi0 must be finite with a positive sum in every row")
937      if not _is_number(tol) or tol <= 0:
938          _fail("power_iteration(tol)", f"tol must be a finite number > 0; got {_r(tol)}")
939      if not _is_int(max_iter) or max_iter < 1:
940          _fail("power_iteration(max_iter)", f"max_iter must be an integer >= 1; got {_r(max_iter)}")
941      if beta is not None and (not _is_number(beta) or not 0 <= beta < 1):
942          _fail("power_iteration(beta)", f"beta must be None or in [0, 1); got {_r(beta)}")
````
