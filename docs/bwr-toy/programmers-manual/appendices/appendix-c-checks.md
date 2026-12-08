# Appendix C. `toybwr/checks.py`

- Version 2.1.0, commit `ea9583a` (`ea9583a50cfde9bcc8f824fd238ab7b048c60f79`).
- SHA-256 of the whole file `toybwr/checks.py` at the commit: `60e5211fee3b789bcb572ee30093bfa36e998de6836bc8625500006a3ce51076`.
- Lines 1 to 949 of 949.

This listing is exact for version 2.1.0 (commit `ea9583a`).  It is generated from that commit by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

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
327              E-L16 (a) to (e), (f1) and (f2), (g1) to (g3) (no Gd and E_bo > 0; Gd and E_bo 0; Gd,
328              E_bo > 0 and k_peak <= k0), (h), then E-L17.
329      """
330      for t in sorted(ft):
331          rec = ft[t]
332          if "library" not in rec and not any(k in rec for k in DESCRIPTOR_KEYS):
333              continue                                   # not described: the 2.0.0 rules only
334          p = f"fuel_types.{t}"
335          for k in DESCRIPTOR_KEYS:                                                       # (a)
336              if k not in rec:
337                  _fail(name, f"missing key '{p}.{k}'")
338          if "library" in rec and not isinstance(rec["library"], (bool, np.bool_)):        # (b)
339              _fail(name, f"{p}.library must be true or false; got {_j(rec['library'])}")
340          e, g, n = rec["enrichment_wt_pct"], rec["gd2o3_wt_pct"], rec["n_gd_rods"]
341          if not _is_number(e) or not 0 < e <= 20:                                          # (c)
342              _fail(name, f"{p}.enrichment_wt_pct must be a number in (0, 20]; got {_j(e)}")
343          if not _is_int(n) or n < 0:                                                       # (d)
344              _fail(name, f"{p}.n_gd_rods must be an integer >= 0; got {_j(n)}")
345          if (g is None and n == 0) or (g is not None and (not _is_number(g) or not 0 <= g <= 20)):   # (e)
346              _fail(name, f"{p}.gd2o3_wt_pct must be a number in [0, 20] (null only for a type with Gd rods); "
347                          f"got {_j(g)}")
348          if n == 0 and g != 0:                                                             # (f)
349              _fail(name, f"{p} has n_gd_rods 0 but gd2o3_wt_pct {_j(g)}; a type without Gd rods has "
350                          f"gd2o3_wt_pct 0")
351          if n > 0 and g == 0:
352              _fail(name, f"{p} has n_gd_rods {n} but gd2o3_wt_pct 0; a type with Gd rods has gd2o3_wt_pct "
353                          f"> 0 (or null when not stated)")
354          if n == 0 and rec["E_bo"] > 0:                                                    # (g)
355              _fail(name, f"{p} has no Gd rods but E_bo {_j(rec['E_bo'])}; a type without Gd has E_bo 0")
356          if n > 0 and rec["E_bo"] == 0:
357              _fail(name, f"{p} has {n} Gd rods but E_bo 0; a type with Gd has E_bo > 0 (a two-mode curve)")
358          if n > 0 and rec["E_bo"] > 0 and rec["k_peak"] <= rec["k0"]:
359              # (g3): a type with Gd has a burnable-absorber rise (B-13.8 item 2; SPEC-COMP-MC01-FUELLIB 3.8)
360              _fail(name, f"{p} has {n} Gd rods but k_peak {_j(rec['k_peak'])} is not above k0 "
361                          f"{_j(rec['k0'])}; a type with Gd has a burnable-absorber rise (k_peak > k0)")
362          if rec["cost_Musd"] <= 0:                                                         # (h)
363              _fail(name, f"{p}.cost_Musd must be > 0; got {_j(rec['cost_Musd'])}")
364          if rec["E_bo"] == 0 and rec["k_peak"] != rec["k0"]:                               # E-L17
365              # exact equality: CALC-017 writes the same number to both keys; anything else makes
366              # kinf_two_mode jump at E = 0 (SPEC-TECH-001 8.4)
367              _fail(name, f"{p} has E_bo 0, so k_peak must equal k0 (a single-mode curve); got k0 "
368                          f"{_j(rec['k0'])}, k_peak {_j(rec['k_peak'])}")
369  
370  
371  def _check_cycle(c, name):
372      """E-L09: every cycle value > 0, ``n_steps`` an integer >= 1.
373  
374      Args:
375          c: the ``cycle`` section.
376          name: the file's base name, used as the message context.
377  
378      Returns:
379          None.
380  
381      Raises:
382          ToyBWRInputError: naming the first value that breaks its rule.
383      """
384      for k in ("assembly_power_MWt", "assembly_mass_tHM", "dE_step_GWd_t"):
385          _positive(name, f"cycle.{k}", c[k])
386      if not _is_int(c["n_steps"]) or c["n_steps"] < 1:
387          _fail(name, f"cycle.n_steps must be an integer >= 1; got {c['n_steps']!r}")
388      for k in ("k_target", "target_EFPD", "linear_slope_dk_per_GWd_t"):
389          _positive(name, f"cycle.{k}", c[k])
390  
391  
392  def _check_limits(lim, name):
393      """E-L10: every value finite (v0 wording); the power limit and SDM_min > 0 (divisors); the cold
394      blade worth >= 0.
395  
396      Args:
397          lim: the ``limits`` section.
398          name: the file's base name, used as the message context.
399  
400      Returns:
401          None.
402  
403      Raises:
404          ToyBWRInputError: a value that is not a finite number (v0 wording, 4.1), or a bound broken.
405      """
406      for k, v in lim.items():
407          if not _is_number(v):
408              raise ToyBWRInputError(f"limit {k!r} must be a finite number, got {v!r}")   # v0 wording (4.1)
409      _positive(name, "limits.bundle_power_limit_MWt", lim["bundle_power_limit_MWt"])
410      _positive(name, "limits.SDM_min", lim["SDM_min"])
411      _positive(name, "limits.rod_worth_dk_inf", lim["rod_worth_dk_inf"], strict=False)
412  
413  
414  def _check_control(c, name):
415      """E-L11: the v0 control rules with their wording, then ``ceiling_width`` > 0 in ceiling mode.
416  
417      Args:
418          c: the ``control`` section.
419          name: the file's base name, used as the message context.
420  
421      Returns:
422          None.
423  
424      Raises:
425          ToyBWRInputError: at the first rule broken; the v0 rules keep their v0 wording, without a
426              file context (4.1).
427      """
428      if c.get("mode") not in ("sequence", "ceiling"):
429          raise ToyBWRInputError("control mode must be 'sequence' or 'ceiling'")
430      if c.get("rank_by", "haling") not in ("haling", "kinf", "power"):
431          raise ToyBWRInputError("control rank_by must be 'haling', 'kinf' or 'power'")
432      for k in ("k_crit", "rod_worth_hot_dk_inf", "search_tol_dk", "x_guess", "ceiling_width"):
433          if not _is_number(c[k]) or c[k] < 0:
434              raise ToyBWRInputError(f"control field {k!r} must be a finite number >= 0")
435      if not _is_int(c["max_iter"]) or c["max_iter"] < 1 or not all(isinstance(c[k], bool) for k in ("enabled", "pc")):
436          raise ToyBWRInputError("control needs an integer max_iter >= 1 and booleans enabled and pc")
437      if c["mode"] == "ceiling" and c["ceiling_width"] <= 0:
438          _fail(name, f"control.ceiling_width must be > 0 in ceiling mode; got {c['ceiling_width']!r}")
439  
440  
441  def _check_inventory(inv, ft, name):
442      """E-L12: a non-empty list of objects; a defined type, a non-empty batch name, an exposure in
443      0-70 GWd/t (v0 wording) and an id equal to the entry's index. From 2.1.0 the type must not be a
444      library type (SPEC-COMP-MC01-FUELLIB 3.8).
445  
446      Args:
447          inv: the ``inventory`` section (a list).
448          ft: the ``fuel_types`` section, for the defined type names.
449          name: the file's base name, used as the message context.
450  
451      Returns:
452          None.
453  
454      Raises:
455          ToyBWRInputError: naming the first entry that breaks a rule, by its index.
456      """
457      if not inv:
458          _fail(name, "inventory must be a non-empty list; got 0 entries")
459      # E-L12 lists only the types the inventory may use (non-library), not every defined one
460      # (SPEC-COMP-MC01-FUELLIB 3.8, v1.2, F-0431)
461      allowed = ", ".join(sorted(t for t in ft if ft[t].get("library") is not True))
462      for i, e in enumerate(inv):
463          if not isinstance(e, dict):
464              _fail(name, f"inventory[{i}] must be an object; got {type(e).__name__}")
465          t = e["type"]
466          if not isinstance(t, str) or t not in ft:
467              _fail(name, f"inventory[{i}].type {t!r} is not a defined fuel type (the inventory may use: {allowed})")
468          if ft[t].get("library") is True:
469              # the library is a menu for fresh fuel; the file's own inventory is the default problem,
470              # whose types are the non-library ones (SPEC-COMP-MC01-FUELLIB 3.8)
471              _fail(name, f"inventory[{i}].type {t!r} is a library type; the data file's inventory uses "
472                          f"non-library types only")
473          b = e["batch"]
474          if not isinstance(b, str) or not b:
475              _fail(name, f"inventory[{i}].batch must be a non-empty string; got {b!r}")
476          x = e["exposure"]
477          if not _is_number(x):
478              _fail(name, f"inventory[{i}].exposure must be a finite number; got {x!r}")
479          if x < 0 or x > 70:
480              raise ToyBWRInputError("candidate exposures must lie in 0-70 GWd/t")      # v0 wording (4.1)
481          if not _is_int(e["id"]) or e["id"] != i:
482              _fail(name, f"inventory[{i}].id must equal its index {i}; got {e['id']!r}")
483  
484  
485  def check_data(d, name):
486      """Check a loaded data file against E-L03 to E-L12 (SPEC-TECH-001 4.2), in that order, with
487      E-L16 and E-L17 right after E-L08 (SPEC-COMP-MC01-FUELLIB 3.8).
488  
489      E-L05 (numbers are int or float, not bool, finite, integers where 3.5 says int) is applied by each
490      of E-L06 to E-L12 to its own keys, as the first step of that rule (SPEC-COMP-M4.3-CHECKS 3).
491  
492      Args:
493          d: the parsed JSON of the file. It is not changed.
494          name: the file's base name, used as the message context.
495  
496      Returns:
497          None.
498  
499      Raises:
500          ToyBWRInputError: at the first rule the file breaks.
501      """
502      _check_sections(d, name)
503      _check_keys(d, name)
504      _check_geometry(d["geometry"], name)
505      _check_diffusion(d["diffusion"], name)
506      _check_fuel_types(d["fuel_types"], name)
507      _check_descriptors(d["fuel_types"], name)
508      _check_cycle(d["cycle"], name)
509      _check_limits(d["limits"], name)
510      _check_control(d["control"], name)
511      _check_inventory(d["inventory"], d["fuel_types"], name)
512  
513  
514  def check_fresh_types(fresh_types, d, name):
515      """E-L18: check the ``fresh_types`` argument of ``ToyBWR`` (SPEC-COMP-MC01-FUELLIB 3.3).
516  
517      Runs after ``check_data``, so ``d`` is a valid data file.
518  
519      Args:
520          fresh_types: None, ``"all"``, or a list or tuple of fuel-type names (str).
521          d: the checked data file (its ``fuel_types`` and ``inventory`` are read).
522          name: the file's base name; the context is ``ToyBWR(fresh_types) [<name>]``.
523  
524      Returns:
525          None for None (the default problem); otherwise the selected names, expanded ("all" gives
526          every fuel type of the file) and sorted.
527  
528      Raises:
529          ToyBWRInputError: a wrong kind, a str other than "all", a non-str element, an empty list, a
530              name given twice, an unknown name, or a file whose inventory has no fresh entry (3.3 table).
531      """
532      if fresh_types is None:
533          return None
534      ctx = f"ToyBWR(fresh_types) [{name}]"
535      ft = d["fuel_types"]
536      kinds = "fresh_types must be None, 'all' or a list of fuel-type names"
537      if isinstance(fresh_types, str):
538          if fresh_types != "all":
539              _fail(ctx, f"{kinds}; got {fresh_types!r} (put one name in a list: [{fresh_types!r}])")
540          sel = sorted(ft)
541      elif isinstance(fresh_types, (list, tuple)):
542          if not fresh_types:
543              _fail(ctx, f"fresh_types must name at least one fuel type; got {list(fresh_types)!r}")
544          seen = set()
545          for i, t in enumerate(fresh_types):
546              if not isinstance(t, str):
547                  _fail(ctx, f"fresh_types[{i}] must be a fuel-type name (str); got {_r(t)}")
548              if t not in ft:
549                  _fail(ctx, f"fresh_types[{i}] {t!r} is not a fuel type of this data file "
550                             f"(defined: {', '.join(sorted(ft))})")
551              if t in seen:
552                  _fail(ctx, f"fresh_types names {t!r} twice")
553              seen.add(t)
554          sel = sorted(str(t) for t in fresh_types)
555      else:
556          _fail(ctx, f"{kinds}; got {_r(fresh_types)}")
557      if not any(e["batch"] == "fresh" for e in d["inventory"]):
558          _fail(ctx, "fresh_types needs at least one fresh entry in the inventory to set the number of fresh "
559                     "candidates per type; this data file has none")
560      return sel
561  
562  
563  # ----------------------------------------------------------------------------
564  # Evaluation-time rules (SPEC-TECH-001 4.3)
565  # ----------------------------------------------------------------------------
566  
567  def _numeric(a, ctx, what):
568      """Return ``a`` as an array; raise unless its dtype is an int or float type (bool is refused).
569  
570      Args:
571          a: the argument as given (array-like).
572          ctx: the message context.
573          what: the argument's name in the message.
574  
575      Returns:
576          ``np.asarray(a)`` (no copy when ``a`` already is an array).
577  
578      Raises:
579          ToyBWRInputError: ``<ctx>: <what> must be numbers; got dtype <dtype>``.
580      """
581      a = np.asarray(a)
582      if a.dtype.kind not in "iuf":
583          _fail(ctx, f"{what} must be numbers; got dtype {a.dtype}")
584      return a
585  
586  
587  def _batch(a, width, ctx, what):
588      """Return ``a`` as a (P, width) batch; a 1D array of length ``width`` is a batch of one (F-0022 A).
589  
590      P is the number of loadings (rows) in the batch.
591  
592      Args:
593          a: an array.
594          width: the required length of each row (n_cand or n_pos).
595          ctx: the message context.
596          what: the argument's name in the message.
597  
598      Returns:
599          ``a`` itself when it is 2D, else a (1, width) view of it.
600  
601      Raises:
602          ToyBWRInputError: for any other shape, and for P = 0 ("at least one loading is needed").
603      """
604      if a.ndim == 1 and a.shape[0] == width:
605          return a[None, :]
606      if a.ndim != 2 or a.shape[1] != width:
607          _fail(ctx, f"{what} must have shape (P, {width}) or ({width},); got {_shape(a)}")
608      if a.shape[0] == 0:
609          _fail(ctx, f"at least one loading is needed; got shape {_shape(a)}")
610      return a
611  
612  
613  def _first(mask):
614      """The index tuple of the first True of a bool array (row-major order)."""
615      return np.unravel_index(int(np.argmax(mask)), mask.shape)
616  
617  
618  def as_keys(keys, n_cand, ctx):
619      """E-E01, E-E02: check the keys given to ``decode``.
620  
621      Args:
622          keys: (P, n_cand) or (n_cand,) numbers; values outside [0, 1] are allowed (E-E02, B-9.11).
623          n_cand: the number of candidates.
624          ctx: the message context, e.g. ``ToyBWR.decode(keys) [bwr_toy_data.json]``.
625  
626      Returns:
627          A float (P, n_cand) array (no copy when the input already is one).
628  
629      Raises:
630          ToyBWRInputError: non-numeric, wrong shape, P = 0, or a value that is not finite.
631      """
632      a = _numeric(keys, ctx, "keys")
633      if a.ndim != 1 and not (a.ndim == 2 and a.shape[1] == n_cand):
634          _fail(ctx, f"keys must have shape (P, {n_cand}); got {_shape(a)}")
635      a = _batch(a, n_cand, ctx, "keys")
636      a = np.asarray(a, float)
637      fin = np.isfinite(a)
638      if not fin.all():
639          i, j = _first(~fin)
640          _fail(ctx, f"keys must be finite; got {_r(a[i, j])} at loading {i}, candidate {j}")
641      return a
642  
643  
644  def as_pattern(pattern, n_pos, n_cand, ctx):
645      """E-E03: check the loading pattern given to ``encode``.
646  
647      Args:
648          pattern: (n_pos,) integer candidate ids.
649          n_pos, n_cand: core positions and candidates.
650          ctx: the message context.
651  
652      Returns:
653          The pattern as an integer (n_pos,) array.
654  
655      Raises:
656          ToyBWRInputError: not integer, wrong shape, an id outside 0..n_cand-1, or an id twice.
657      """
658      p = np.asarray(pattern)
659      if p.dtype.kind not in "iu":
660          _fail(ctx, f"pattern must be integer candidate ids; got dtype {p.dtype}")
661      if p.shape != (n_pos,):
662          _fail(ctx, f"pattern must have shape ({n_pos},); got {_shape(p)}")
663      bad = (p < 0) | (p >= n_cand)
664      if bad.any():
665          k = int(np.argmax(bad))
666          _fail(ctx, f"candidate ids must be 0..{n_cand - 1}; got {int(p[k])} at position {k}")
667      s = np.sort(p)
668      dup = s[1:] == s[:-1]
669      if dup.any():
670          _fail(ctx, f"candidate {int(s[1:][dup][0])} appears twice")
671      return p
672  
673  
674  def _ids_list(pos):
675      """'7 and 22', or '7, 22 and 30' for the positions of a repeated candidate."""
676      pos = [str(int(x)) for x in pos]
677      return pos[0] if len(pos) == 1 else ", ".join(pos[:-1]) + " and " + pos[-1]
678  
679  
680  def as_patterns(pat, n_pos, n_cand, ctx):
681      """E-E04: check the loading patterns given to ``evaluate_patterns``.
682  
683      Args:
684          pat: (P, n_pos) or (n_pos,) integer candidate ids.
685          n_pos, n_cand: core positions and candidates.
686          ctx: the message context.
687  
688      Returns:
689          An integer (P, n_pos) array (no copy when the input already is one).
690  
691      Raises:
692          ToyBWRInputError: not integer, wrong shape, P = 0, an id outside 0..n_cand-1, or a candidate
693              loaded twice in one loading (one row-wise sort finds it).
694      """
695      p = np.asarray(pat)
696      if p.dtype.kind not in "iu":
697          _fail(ctx, f"pat must be integer candidate ids; got dtype {p.dtype}")
698      p = _batch(p, n_pos, ctx, "pat")
699      bad = (p < 0) | (p >= n_cand)
700      if bad.any():
701          i, j = _first(bad)
702          _fail(ctx, f"candidate ids must be 0..{n_cand - 1}; got {int(p[i, j])} at loading {i}, position {j}")
703      s = np.sort(p, axis=1)
704      dup = s[:, 1:] == s[:, :-1]
705      if dup.any():
706          i = int(np.argmax(dup.any(axis=1)))
707          c = int(s[i, 1:][dup[i]][0])
708          _fail(ctx, f"loading {i} loads candidate {c} at positions {_ids_list(np.flatnonzero(p[i] == c))}")
709      return p
710  
711  
712  def as_loading(t, E0, fresh, cost, n_fresh, *, n_pos, types, kinf_hot, kinf_cold, ctx, fresh_types=None):
713      """E-E05 to E-E07, and E-E12: check the loadings given to ``evaluate_loading``.
714  
715      A batch of one (F-0022 A): ``t`` and ``E0`` both of shape (n_pos,), ``fresh`` (n_pos,), and
716      ``cost`` and ``n_fresh`` scalars or shape (1,). The rule is all or nothing per call: a 1D
717      ``fresh`` with a 2D ``t`` is a shape error.
718  
719      Args:
720          t: fuel-type indexes, integer (or float with whole values), (P, n_pos) or (n_pos,).
721          E0: BOC exposures in GWd/t, the shape of ``t``.
722          fresh: None or a bool-like array of the shape of ``t``.
723          cost, n_fresh: None or finite values of shape (P,).
724          n_pos: core positions.
725          types: the fuel-type names, in index order.
726          kinf_hot, kinf_cold: the model's k-inf functions ``(t, E) -> k``, for the E-E06 rule.
727          ctx: a function ``arg -> context string`` (the context names the argument).
728          fresh_types: keyword only; None, or the fresh types of a problem built with a selection.
729              When given with ``fresh``, every position marked fresh must hold one of them (E-E12,
730              SPEC-COMP-MC01-FUELLIB 3.4). None runs no such check, as before 2.1.0.
731  
732      Returns:
733          ``(t, E0, fresh, cost, n_fresh)`` in batch form: t int (P, n_pos), E0 float (P, n_pos),
734          fresh bool (P, n_pos) or None, cost and n_fresh (P,) arrays or None.
735  
736      Raises:
737          ToyBWRInputError: at the first rule broken, naming the argument, the loading and position.
738      """
739      n_types = len(types)
740      # E-E05: fuel types
741      ta = np.asarray(t)
742      if ta.dtype.kind == "f":
743          whole = np.isfinite(ta) & (ta == np.floor(ta))
744          if whole.all():
745              ta = ta.astype(np.int64)            # whole values are accepted (note 4, E-E05)
746          else:
747              # Batch form first, so the message can name loading and position (4.1 "got <value>");
748              # an array of another shape stops here with the shape message instead.
749              tb = _batch(ta, n_pos, ctx("t"), "t")
750              i, j = _first(~whole.reshape(tb.shape))
751              _fail(ctx("t"), f"fuel-type indexes must be whole numbers; got {_r(tb[i, j])} at loading {i}, "
752                              f"position {j}")
753      elif ta.dtype.kind not in "iu":
754          _fail(ctx("t"), f"fuel-type indexes must be integers; got dtype {ta.dtype}")
755      one = ta.ndim == 1
756      ta = _batch(ta, n_pos, ctx("t"), "t")
757      P = ta.shape[0]
758      bad = (ta < 0) | (ta >= n_types)
759      if bad.any():
760          i, j = _first(bad)
761          _fail(ctx("t"), f"fuel-type index must be 0..{n_types - 1} ({', '.join(types)}); got {int(ta[i, j])} "
762                          f"at loading {i}, position {j}")
763      # E-E06: exposures
764      Ea = _numeric(E0, ctx("E0"), "E0")
765      want = (n_pos,) if one else (P, n_pos)
766      if Ea.shape != want:
767          _fail(ctx("E0"), f"E0 must have shape {want} (the shape of t); got {_shape(Ea)}")
768      Ea = np.asarray(Ea, float).reshape(P, n_pos)
769      fin = np.isfinite(Ea)
770      if not fin.all():
771          i, j = _first(~fin)
772          _fail(ctx("E0"), f"exposures must be finite; got {_r(Ea[i, j])} at loading {i}, position {j}")
773      neg = Ea < 0
774      if neg.any():
775          i, j = _first(neg)
776          _fail(ctx("E0"), f"exposures must be >= 0 GWd/t; got {Ea[i, j]:g} at loading {i}, position {j}")
777      nonpos = (kinf_hot(ta, Ea) <= 0) | (kinf_cold(ta, Ea) <= 0)
778      if nonpos.any():
779          i, j = _first(nonpos)
780          v = Ea[i, j]
781          hint = "; exposures are in GWd/t (was MWd/t passed?)" if v > 1000 else ""
782          _fail(ctx("E0"), f"exposure {v:g} GWd/t at loading {i}, position {j} gives non-positive k-inf for type "
783                           f"{types[ta[i, j]]}{hint}")
784      # E-E07: fresh mask, cost and fresh count
785      fr = None
786      if fresh is not None:
787          fa = np.asarray(fresh)
788          if fa.shape != want:
789              _fail(ctx("fresh"), f"fresh must have shape {want}; got {_shape(fa)}")
790          if fa.dtype.kind != "b":
791              if fa.dtype.kind not in "iuf" or not np.all((fa == 0) | (fa == 1)):
792                  _fail(ctx("fresh"), f"fresh must be bool (or 0 and 1); got dtype {fa.dtype}")
793          fr = np.asarray(fa, bool).reshape(P, n_pos)
794          if fresh_types is not None:
795              # E-E12: a fresh position must hold a fresh type of this problem
796              allowed = np.array([n in fresh_types for n in types])
797              badf = fr & ~allowed[ta]
798              if badf.any():
799                  i, j = _first(badf)
800                  _fail(ctx("fresh"), f"loading {i}, position {j} is marked fresh with type {types[ta[i, j]]}, which is "
801                                      f"not a fresh type of this problem (fresh types: {', '.join(fresh_types)})")
802      out = []
803      for name, v in (("cost", cost), ("n_fresh", n_fresh)):
804          if v is None:
805              out.append(None)
806              continue
807          va = np.asarray(v)
808          if not (va.shape == (P,) or (one and va.shape == ())):
809              _fail(ctx(name), f"{name} must have shape ({P},); got {_shape(va)}")
810          if va.dtype.kind not in "iuf" or not np.all(np.isfinite(va)):
811              _fail(ctx(name), f"{name} must be finite numbers; got {_r(va.tolist())}")
812          out.append(va.reshape(P))
813      return ta, Ea, fr, out[0], out[1]
814  
815  
816  def _check_params(params, ctx):
817      """E-E10 on a parameter dict: ``D``, ``sigma_a``, ``h`` > 0, 0 <= ``albedo`` <= 1, ``symmetry``.
818  
819      Args:
820          params: the dict given to ``build_operator`` or ``solve_core``; ``symmetry`` is optional
821              (default "quarter").
822          ctx: the message context, for example ``build_operator(params)``.
823  
824      Returns:
825          None.
826  
827      Raises:
828          ToyBWRInputError: ``params`` is not a dict, a key is missing, or a value breaks its rule.
829      """
830      if not isinstance(params, dict):
831          _fail(ctx, f"params must be a dict; got {type(params).__name__}")
832      for k in ("D", "sigma_a", "h"):
833          if k not in params:
834              _fail(ctx, f"params must have the key {_r(k)}")
835          if not _is_number(params[k]) or params[k] <= 0:
836              _fail(ctx, f"{k} must be a finite number > 0; got {_r(params[k])}")
837      if "albedo" not in params:
838          _fail(ctx, "params must have the key 'albedo'")
839      a = params["albedo"]
840      if not _is_number(a) or not 0 <= a <= 1:
841          _fail(ctx, f"albedo must be in [0, 1]; got {_r(a)}")
842      sym = params.get("symmetry", "quarter")
843      if sym not in ("quarter", "none"):
844          _fail(ctx, f"symmetry must be 'quarter' or 'none'; got {_r(sym)}")
845  
846  
847  def check_operator(mask, params):
848      """E-E10: check the inputs of ``build_operator``.
849  
850      Args:
851          mask: 2D bool array with at least one True.
852          params: dict with ``D``, ``sigma_a``, ``h`` (> 0), ``albedo`` (0 to 1), optional ``symmetry``.
853  
854      Raises:
855          ToyBWRInputError: naming ``build_operator(mask)`` or ``build_operator(params)``.
856      """
857      m = np.asarray(mask)
858      if m.dtype.kind != "b" or m.ndim != 2:
859          _fail("build_operator(mask)", f"mask must be a 2D bool array; got dtype {m.dtype}, shape {_shape(m)}")
860      if not m.any():
861          _fail("build_operator(mask)", "mask must hold at least one fuel node (True); got none")
862      _check_params(params, "build_operator(params)")
863  
864  
865  def check_solve_core(kinf_map, params, tol):
866      """E-E08: check the inputs of ``solve_core``.
867  
868      Args:
869          kinf_map: (nx, ny) or (P, nx, ny) nodal k-inf, NaN where there is no fuel.
870          params: as for ``build_operator`` (E-E10).
871          tol: the stop tolerance, > 0.
872  
873      Returns:
874          The maps as a float array of the given shape.
875  
876      Raises:
877          ToyBWRInputError: wrong dimensions, no fuel, an infinity, k-inf <= 0, NaN layouts that differ
878              between maps, bad params, or tol <= 0.
879      """
880      K = _numeric(kinf_map, "solve_core(kinf_map)", "kinf_map")
881      if K.ndim not in (2, 3):
882          _fail("solve_core(kinf_map)", f"kinf_map must be 2D (nx, ny) or 3D (P, nx, ny); got shape {_shape(K)}")
883      K = np.asarray(K, float)
884      K3 = K[None] if K.ndim == 2 else K
885      if K3.shape[0] == 0:
886          _fail("solve_core(kinf_map)", f"at least one map is needed; got shape {_shape(K)}")
887      if np.isinf(K3).any():
888          p, i, j = _first(np.isinf(K3))
889          _fail("solve_core(kinf_map)", f"k-inf must not be infinite; got {_r(K3[p, i, j])} in map {p} at ({i}, {j})")
890      fuel = ~np.isnan(K3[0])
891      if not fuel.any():
892          _fail("solve_core(kinf_map)", "kinf_map must hold at least one fuel node (a finite value); got none")
893      for p in range(1, K3.shape[0]):
894          diff = np.isnan(K3[p]) != ~fuel
895          if diff.any():
896              i, j = _first(diff)
897              if fuel[i, j]:
898                  _fail("solve_core(kinf_map)", f"map {p} has NaN at fuel position ({i}, {j}) of map 0")
899              _fail("solve_core(kinf_map)", f"map {p} has a value at ({i}, {j}), where map 0 has no fuel")
900      low = fuel[None] & (K3 <= 0)
901      if low.any():
902          p, i, j = _first(low)
903          _fail("solve_core(kinf_map)", f"fuel k-inf must be > 0; got {_r(K3[p, i, j])} in map {p} at ({i}, {j})")
904      _check_params(params, "solve_core(params)")
905      if not _is_number(tol) or tol <= 0:
906          _fail("solve_core(tol)", f"tol must be a finite number > 0; got {_r(tol)}")
907      return K
908  
909  
910  def check_power_iteration(Ainv, kinf, phi0, tol, max_iter, beta):
911      """E-E09: check the inputs of ``power_iteration``.
912  
913      Args:
914          Ainv: square 2D numeric array (n, n).
915          kinf: (P, n) or (n,) k-inf, finite and > 0.
916          phi0: None, or (P, n) with positive row sums (P = 1 for a 1D ``kinf``).
917          tol: > 0.  max_iter: an integer >= 1.  beta: None or 0 <= beta < 1.
918  
919      Raises:
920          ToyBWRInputError: naming ``power_iteration(<argument>)``.
921      """
922      A = _numeric(Ainv, "power_iteration(Ainv)", "Ainv")
923      if A.ndim != 2 or A.shape[0] != A.shape[1] or A.shape[0] == 0:
924          _fail("power_iteration(Ainv)", f"Ainv must be a square 2D array; got shape {_shape(A)}")
925      n = A.shape[0]
926      k = _numeric(kinf, "power_iteration(kinf)", "kinf")
927      if k.ndim not in (1, 2):
928          _fail("power_iteration(kinf)", f"kinf must have shape (P, {n}) or ({n},); got {_shape(k)}")
929      if k.shape[-1] != n:
930          _fail("power_iteration(kinf)", f"last dimension must be {n} to match Ainv; got {k.shape[-1]}")
931      k2 = k.reshape(-1, n)
932      if k2.shape[0] == 0:
933          _fail("power_iteration(kinf)", f"at least one row is needed; got shape {_shape(k)}")
934      if not np.all(np.isfinite(k2)) or not np.all(k2 > 0):
935          i, j = _first(~(np.isfinite(k2) & (k2 > 0)))
936          _fail("power_iteration(kinf)", f"kinf must be finite and > 0; got {_r(k2[i, j])} at row {i}, node {j}")
937      if phi0 is not None:
938          p = _numeric(phi0, "power_iteration(phi0)", "phi0")
939          if p.shape != k2.shape:
940              _fail("power_iteration(phi0)", f"phi0 must have shape {k2.shape}; got {_shape(p)}")
941          s = p.sum(axis=1)
942          if not np.all(np.isfinite(p)) or not np.all(s > 0):
943              _fail("power_iteration(phi0)", "phi0 must be finite with a positive sum in every row")
944      if not _is_number(tol) or tol <= 0:
945          _fail("power_iteration(tol)", f"tol must be a finite number > 0; got {_r(tol)}")
946      if not _is_int(max_iter) or max_iter < 1:
947          _fail("power_iteration(max_iter)", f"max_iter must be an integer >= 1; got {_r(max_iter)}")
948      if beta is not None and (not _is_number(beta) or not 0 <= beta < 1):
949          _fail("power_iteration(beta)", f"beta must be None or in [0, 1); got {_r(beta)}")
````
