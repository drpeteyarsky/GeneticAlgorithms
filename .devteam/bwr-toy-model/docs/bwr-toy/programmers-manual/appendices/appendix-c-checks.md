# Appendix C. `toybwr/checks.py`

- Tag `2.0.0`, commit `dbafa59` (`dbafa5964614b95a5d227829987c99d0d2407fb8`).
- SHA-256 of the whole file `toybwr/checks.py` at the tag: `3277555d40d2f4c0b7fd28cc83df219d501efbdddf38e43dfb6dbe4674bad4fc`.
- Lines 1 to 804 of 804.

This listing is exact for version 2.0.0.  It is generated from the tag by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

````{.listing}
  1  """Input checks of the toy BWR model (SPEC-TECH-001 4; SPEC-COMP-M4.3-CHECKS 3 to 6).
  2  
  3  Every rule of SPEC-TECH-001 section 4 that runs in Python lives here, so the model code calls one
  4  function per entry point and keeps its own arithmetic unchanged.
  5  
  6  * ``ToyBWRInputError``: the one exception class for bad inputs. It is a ``ValueError``, so every
  7    caller that catches ``ValueError`` today still catches it (SPEC-TECH-001 3.9, OI-4).
  8  * Load-time rules (4.2): ``json_error`` (E-L02) and ``check_data`` (E-L03 to E-L12). E-L13 to E-L15
  9    need derived values and stay in ``ToyBWR._validate``.
 10  * Evaluation-time rules (4.3): ``as_keys`` (E-E01, E-E02), ``as_pattern`` (E-E03), ``as_patterns``
 11    (E-E04), ``as_loading`` (E-E05 to E-E07), ``check_solve_core`` (E-E08), ``check_power_iteration``
 12    (E-E09) and ``check_operator`` (E-E10). Each returns the input in the form the model computes with,
 13    or raises ``ToyBWRInputError``.
 14  
 15  Message pattern (4.1): ``<context>: <what> must be <rule>; got <value or shape>``. A data-file context
 16  is the file's base name; a method context names the method, the argument and the data file, for
 17  example ``ToyBWR.decode(keys) [bwr_toy_data.json]``. Messages that existed before 1.0.0 keep their
 18  wording (4.1).
 19  
 20  A one-dimensional loading is a batch of one (F-0022 option A; SPEC-COMP-M4.3-CHECKS 5): the
 21  ``as_*`` functions of the evaluation entry points return it with a leading axis of length 1.
 22  
 23  Assumptions: the functions do not change their arguments. They are cheap element-wise passes (plus
 24  one row-wise sort for E-E04); CALC-004 measures their cost (SPEC-TECH-001 4.6, 11.2).
 25  """
 26  import math
 27  import numbers
 28  
 29  import numpy as np
 30  
 31  
 32  class ToyBWRInputError(ValueError):
 33      """A bad input to the toy BWR model: a data file, an argument of a public function or a
 34      command-line value (SPEC-TECH-001 4.1).
 35  
 36      It is a subclass of ``ValueError``. The message follows the pattern
 37      ``<context>: <what> must be <rule>; got <value>``, or keeps the wording of a check that existed
 38      before 1.0.0.
 39      """
 40  
 41  
 42  # ----------------------------------------------------------------------------
 43  # Small helpers
 44  # ----------------------------------------------------------------------------
 45  
 46  def _is_number(v):
 47      """Return True when ``v`` is an int or float (Python or numpy), not a bool, and finite (E-L05)."""
 48      return (isinstance(v, (numbers.Integral, numbers.Real)) and not isinstance(v, (bool, np.bool_))
 49              and math.isfinite(v))
 50  
 51  
 52  def _is_int(v):
 53      """Return True when ``v`` is an integer (Python or numpy), not a bool (E-L05 "integer")."""
 54      return isinstance(v, numbers.Integral) and not isinstance(v, (bool, np.bool_))
 55  
 56  
 57  def _fail(ctx, text):
 58      """Raise ``ToyBWRInputError`` with ``"<ctx>: <text>"``."""
 59      raise ToyBWRInputError(f"{ctx}: {text}")
 60  
 61  
 62  def _r(v):
 63      """``repr`` of a value for a message, with numpy scalars shown as plain Python numbers."""
 64      return repr(v.item() if isinstance(v, np.generic) else v)
 65  
 66  
 67  def _shape(a):
 68      """The shape of ``a`` as Python prints it, for messages."""
 69      return str(tuple(np.shape(a)))
 70  
 71  
 72  # ----------------------------------------------------------------------------
 73  # Load-time rules (SPEC-TECH-001 4.2)
 74  # ----------------------------------------------------------------------------
 75  
 76  #: Sections of the data file (E-L03): name -> required Python type.
 77  SECTIONS = (("geometry", dict), ("diffusion", dict), ("fuel_types", dict), ("cycle", dict),
 78              ("limits", dict), ("control", dict), ("inventory", list))
 79  #: Required keys of each fuel type (E-L04; ``label`` is optional).
 80  FUEL_KEYS = ("k0", "E_bo", "k_peak", "b", "cold_swing0", "cold_swing_slope", "cost_Musd")
 81  #: Required keys of ``cycle`` (E-L04).
 82  CYCLE_KEYS = ("assembly_power_MWt", "assembly_mass_tHM", "dE_step_GWd_t", "n_steps", "k_target",
 83                "target_EFPD", "linear_slope_dk_per_GWd_t")
 84  #: Required keys of ``limits`` (E-L04).
 85  LIMIT_KEYS = ("bundle_power_limit_MWt", "SDM_min", "rod_worth_dk_inf")
 86  #: Required keys of ``control`` (E-L04; ``rank_by`` is optional, default "haling").
 87  CONTROL_KEYS = ("enabled", "mode", "ceiling_width", "k_crit", "rod_worth_hot_dk_inf", "search_tol_dk",
 88                  "max_iter", "x_guess", "pc")
 89  #: Required keys of each inventory entry (E-L04).
 90  INVENTORY_KEYS = ("id", "type", "batch", "exposure")
 91  #: Required keys of ``diffusion.hot`` and ``diffusion.cold`` (E-L04).
 92  DIFFUSION_KEYS = ("D_cm", "sigma_a_per_cm", "albedo")
 93  
 94  
 95  def json_error(name, err):
 96      """E-L02: the ``ToyBWRInputError`` for a data file that is not valid JSON.
 97  
 98      Args:
 99          name: the data file's base name.
100          err: the ``json.JSONDecodeError`` raised by the parser.
101  
102      Returns:
103          The exception to raise, with the 4.2 message
104          ``<name>: not valid JSON at line <l> column <c> (<parser message>)``.
105      """
106      return ToyBWRInputError(f"{name}: not valid JSON at line {err.lineno} column {err.colno} ({err.msg})")
107  
108  
109  def _check_sections(d, name):
110      """E-L03: the top level is an object holding every section, each of the right type.
111  
112      Args:
113          d: the parsed JSON of the data file.
114          name: the file's base name, used as the message context.
115  
116      Returns:
117          None.
118  
119      Raises:
120          ToyBWRInputError: the top level is not an object, a section of ``SECTIONS`` is missing, or a
121              section is not of its type (object or list).
122      """
123      if not isinstance(d, dict):
124          _fail(name, f"the top level must be an object; got {type(d).__name__}")
125      for sec, kind in SECTIONS:
126          if sec not in d:
127              _fail(name, f"missing section {sec!r}")
128          if not isinstance(d[sec], kind):
129              what = "an object" if kind is dict else "a list"
130              _fail(name, f"section {sec!r} must be {what}; got {type(d[sec]).__name__}")
131  
132  
133  def _check_keys(d, name):
134      """E-L04: every key of SPEC-TECH-001 3.5 is present, except the optional and legacy ones.
135  
136      Assumes ``_check_sections`` has passed, so every section exists with its type.
137  
138      Args:
139          d: the parsed JSON of the data file.
140          name: the file's base name, used as the message context.
141  
142      Returns:
143          None.
144  
145      Raises:
146          ToyBWRInputError: naming the first missing key by its full path (for example
147              ``'cycle.n_steps'``), or a ``diffusion.<state>`` or ``fuel_types.<t>`` that is not an
148              object.
149      """
150      def need(sec, keys, prefix):
151          """Raise ``ToyBWRInputError`` for the first of ``keys`` missing from ``sec`` (path ``prefix + key``)."""
152          for k in keys:
153              if k not in sec:
154                  _fail(name, f"missing key '{prefix}{k}'")
155  
156      g = d["geometry"]
157      if "quarter_row_lengths" not in g and not ("quarter_grid" in g and "core_radius_nodes" in g):
158          _fail(name, "missing key 'geometry.quarter_row_lengths' (or the legacy pair geometry.quarter_grid and "
159                      "geometry.core_radius_nodes)")
160      need(g, ("node_width_cm", "control_cell"), "geometry.")
161      for state in ("hot", "cold"):
162          if state not in d["diffusion"]:
163              _fail(name, f"missing key 'diffusion.{state}'")
164          p = d["diffusion"][state]
165          if not isinstance(p, dict):
166              _fail(name, f"diffusion.{state} must be an object; got {type(p).__name__}")
167          need(p, DIFFUSION_KEYS, f"diffusion.{state}.")
168      for t, rec in d["fuel_types"].items():
169          if not isinstance(rec, dict):
170              _fail(name, f"fuel_types.{t} must be an object; got {type(rec).__name__}")
171          need(rec, FUEL_KEYS, f"fuel_types.{t}.")
172      need(d["cycle"], CYCLE_KEYS, "cycle.")
173      need(d["limits"], LIMIT_KEYS, "limits.")
174      need(d["control"], CONTROL_KEYS, "control.")
175      for i, e in enumerate(d["inventory"]):
176          if isinstance(e, dict):              # a non-object entry is E-L12's fault
177              need(e, INVENTORY_KEYS, f"inventory[{i}].")
178  
179  
180  def _positive(name, path, v, strict=True, form="must be {rule}; got {v!r}"):
181      """E-L05 then a lower bound: ``v`` is a finite number, > 0 (``strict``) or >= 0.
182  
183      Args:
184          name: the file's base name, used as the message context.
185          path: the key path of ``v`` in the file, for example ``diffusion.hot.D_cm``.
186          v: the value to check.
187          strict: True for > 0, False for >= 0.
188          form: the text after ``path`` when the bound fails; ``{rule}`` and ``{v!r}`` are filled in.
189  
190      Returns:
191          None.
192  
193      Raises:
194          ToyBWRInputError: ``v`` is not a finite number (E-L05), or it breaks the bound.
195      """
196      rule = "> 0" if strict else ">= 0"
197      if not _is_number(v):
198          _fail(name, f"{path} must be a finite number {rule}; got {v!r}")
199      if (v <= 0) if strict else (v < 0):
200          _fail(name, f"{path} " + form.format(rule=rule, v=v))
201  
202  
203  def _check_geometry(g, name):
204      """E-L06 (with E-L05 on its keys): outline, its octant symmetry, node width and control cell.
205  
206      Args:
207          g: the ``geometry`` section.
208          name: the file's base name, used as the message context.
209  
210      Returns:
211          None.
212  
213      Raises:
214          ToyBWRInputError: at the first geometry rule broken; a bad ``quarter_row_lengths`` order keeps
215              the v0 wording (4.1).
216      """
217      if "quarter_row_lengths" in g:
218          rows = g["quarter_row_lengths"]
219          if not isinstance(rows, list) or not all(_is_int(r) for r in rows):
220              _fail(name, f"geometry.quarter_row_lengths must be a list of integers; got {rows!r}")
221          if not rows or min(rows) < 1 or any(a < b for a, b in zip(rows, rows[1:])):
222              # v0 wording kept (4.1)
223              _fail(name, "quarter_row_lengths must be positive and non-increasing")
224          n = max(len(rows), rows[0])
225          mask = np.zeros((n, n), bool)
226          for i, r in enumerate(rows):
227              mask[i, :r] = True
228          if not np.array_equal(mask, mask.T):
229              _fail(name, "geometry.quarter_row_lengths must give an outline symmetric about the diagonal "
230                          "(octant symmetry)")
231      else:
232          qg, rad = g["quarter_grid"], g["core_radius_nodes"]
233          if not _is_int(qg) or qg < 1:
234              _fail(name, f"geometry.quarter_grid must be an integer >= 1; got {qg!r}")
235          _positive(name, "geometry.core_radius_nodes", rad)
236          # the legacy circular outline is symmetric about the diagonal by construction
237      _positive(name, "geometry.node_width_cm", g["node_width_cm"])
238      cc = g["control_cell"]
239      if not _is_int(cc) or cc < 1:
240          _fail(name, f"geometry.control_cell must be an integer >= 1; got {cc!r}")
241  
242  
243  def _check_diffusion(diff, name):
244      """E-L07: ``D_cm`` > 0, ``sigma_a_per_cm`` > 0 and 0 <= ``albedo`` <= 1 for hot and cold.
245  
246      Args:
247          diff: the ``diffusion`` section.
248          name: the file's base name, used as the message context.
249  
250      Returns:
251          None.
252  
253      Raises:
254          ToyBWRInputError: naming the first value that is not a finite number or is out of range.
255      """
256      for state in ("hot", "cold"):
257          p = diff[state]
258          _positive(name, f"diffusion.{state}.D_cm", p["D_cm"])
259          _positive(name, f"diffusion.{state}.sigma_a_per_cm", p["sigma_a_per_cm"])
260          a = p["albedo"]
261          if not _is_number(a) or not 0 <= a <= 1:
262              _fail(name, f"diffusion.{state}.albedo must be in [0, 1]; got {a!r}")
263  
264  
265  def _check_fuel_types(ft, name):
266      """E-L08: at least one type; the v0 rules with their wording; ``b`` and ``cost_Musd`` >= 0;
267      ``label`` a string when present.
268  
269      Args:
270          ft: the ``fuel_types`` section, {type name: record}.
271          name: the file's base name, used as the message context.
272  
273      Returns:
274          None.
275  
276      Raises:
277          ToyBWRInputError: at the first rule broken; the two v0 rules keep their v0 wording, without
278              a file context (4.1).
279      """
280      if not ft:
281          _fail(name, "fuel_types must define at least one fuel type; got none")
282      types = sorted(ft)
283      for k in FUEL_KEYS:
284          if not all(_is_number(ft[t][k]) for t in types):
285              raise ToyBWRInputError(f"fuel-type field {k!r} must be finite numbers")   # v0 wording (4.1)
286      if any(ft[t]["k0"] <= 0 or ft[t]["k_peak"] <= 0 or ft[t]["E_bo"] < 0 for t in types):
287          raise ToyBWRInputError("fuel types need k0 > 0, k_peak > 0 and E_bo >= 0")    # v0 wording (4.1)
288      for t in types:
289          for k in ("b", "cost_Musd"):
290              _positive(name, f"fuel_types.{t}.{k}", ft[t][k], strict=False,
291                        form="must be a finite number {rule}; got {v!r}")
292          if "label" in ft[t] and not isinstance(ft[t]["label"], str):
293              _fail(name, f"fuel_types.{t}.label must be a string; got {ft[t]['label']!r}")
294  
295  
296  def _check_cycle(c, name):
297      """E-L09: every cycle value > 0, ``n_steps`` an integer >= 1.
298  
299      Args:
300          c: the ``cycle`` section.
301          name: the file's base name, used as the message context.
302  
303      Returns:
304          None.
305  
306      Raises:
307          ToyBWRInputError: naming the first value that breaks its rule.
308      """
309      for k in ("assembly_power_MWt", "assembly_mass_tHM", "dE_step_GWd_t"):
310          _positive(name, f"cycle.{k}", c[k])
311      if not _is_int(c["n_steps"]) or c["n_steps"] < 1:
312          _fail(name, f"cycle.n_steps must be an integer >= 1; got {c['n_steps']!r}")
313      for k in ("k_target", "target_EFPD", "linear_slope_dk_per_GWd_t"):
314          _positive(name, f"cycle.{k}", c[k])
315  
316  
317  def _check_limits(lim, name):
318      """E-L10: every value finite (v0 wording); the power limit and SDM_min > 0 (divisors); the cold
319      blade worth >= 0.
320  
321      Args:
322          lim: the ``limits`` section.
323          name: the file's base name, used as the message context.
324  
325      Returns:
326          None.
327  
328      Raises:
329          ToyBWRInputError: a value that is not a finite number (v0 wording, 4.1), or a bound broken.
330      """
331      for k, v in lim.items():
332          if not _is_number(v):
333              raise ToyBWRInputError(f"limit {k!r} must be a finite number, got {v!r}")   # v0 wording (4.1)
334      _positive(name, "limits.bundle_power_limit_MWt", lim["bundle_power_limit_MWt"])
335      _positive(name, "limits.SDM_min", lim["SDM_min"])
336      _positive(name, "limits.rod_worth_dk_inf", lim["rod_worth_dk_inf"], strict=False)
337  
338  
339  def _check_control(c, name):
340      """E-L11: the v0 control rules with their wording, then ``ceiling_width`` > 0 in ceiling mode.
341  
342      Args:
343          c: the ``control`` section.
344          name: the file's base name, used as the message context.
345  
346      Returns:
347          None.
348  
349      Raises:
350          ToyBWRInputError: at the first rule broken; the v0 rules keep their v0 wording, without a
351              file context (4.1).
352      """
353      if c.get("mode") not in ("sequence", "ceiling"):
354          raise ToyBWRInputError("control mode must be 'sequence' or 'ceiling'")
355      if c.get("rank_by", "haling") not in ("haling", "kinf", "power"):
356          raise ToyBWRInputError("control rank_by must be 'haling', 'kinf' or 'power'")
357      for k in ("k_crit", "rod_worth_hot_dk_inf", "search_tol_dk", "x_guess", "ceiling_width"):
358          if not _is_number(c[k]) or c[k] < 0:
359              raise ToyBWRInputError(f"control field {k!r} must be a finite number >= 0")
360      if not _is_int(c["max_iter"]) or c["max_iter"] < 1 or not all(isinstance(c[k], bool) for k in ("enabled", "pc")):
361          raise ToyBWRInputError("control needs an integer max_iter >= 1 and booleans enabled and pc")
362      if c["mode"] == "ceiling" and c["ceiling_width"] <= 0:
363          _fail(name, f"control.ceiling_width must be > 0 in ceiling mode; got {c['ceiling_width']!r}")
364  
365  
366  def _check_inventory(inv, ft, name):
367      """E-L12: a non-empty list of objects; a defined type, a non-empty batch name, an exposure in
368      0-70 GWd/t (v0 wording) and an id equal to the entry's index.
369  
370      Args:
371          inv: the ``inventory`` section (a list).
372          ft: the ``fuel_types`` section, for the defined type names.
373          name: the file's base name, used as the message context.
374  
375      Returns:
376          None.
377  
378      Raises:
379          ToyBWRInputError: naming the first entry that breaks a rule, by its index.
380      """
381      if not inv:
382          _fail(name, "inventory must be a non-empty list; got 0 entries")
383      defined = ", ".join(sorted(ft))
384      for i, e in enumerate(inv):
385          if not isinstance(e, dict):
386              _fail(name, f"inventory[{i}] must be an object; got {type(e).__name__}")
387          t = e["type"]
388          if not isinstance(t, str) or t not in ft:
389              _fail(name, f"inventory[{i}].type {t!r} is not a defined fuel type (defined: {defined})")
390          b = e["batch"]
391          if not isinstance(b, str) or not b:
392              _fail(name, f"inventory[{i}].batch must be a non-empty string; got {b!r}")
393          x = e["exposure"]
394          if not _is_number(x):
395              _fail(name, f"inventory[{i}].exposure must be a finite number; got {x!r}")
396          if x < 0 or x > 70:
397              raise ToyBWRInputError("candidate exposures must lie in 0-70 GWd/t")      # v0 wording (4.1)
398          if not _is_int(e["id"]) or e["id"] != i:
399              _fail(name, f"inventory[{i}].id must equal its index {i}; got {e['id']!r}")
400  
401  
402  def check_data(d, name):
403      """Check a loaded data file against E-L03 to E-L12 (SPEC-TECH-001 4.2), in that order.
404  
405      E-L05 (numbers are int or float, not bool, finite, integers where 3.5 says int) is applied by each
406      of E-L06 to E-L12 to its own keys, as the first step of that rule (SPEC-COMP-M4.3-CHECKS 3).
407  
408      Args:
409          d: the parsed JSON of the file. It is not changed.
410          name: the file's base name, used as the message context.
411  
412      Returns:
413          None.
414  
415      Raises:
416          ToyBWRInputError: at the first rule the file breaks.
417      """
418      _check_sections(d, name)
419      _check_keys(d, name)
420      _check_geometry(d["geometry"], name)
421      _check_diffusion(d["diffusion"], name)
422      _check_fuel_types(d["fuel_types"], name)
423      _check_cycle(d["cycle"], name)
424      _check_limits(d["limits"], name)
425      _check_control(d["control"], name)
426      _check_inventory(d["inventory"], d["fuel_types"], name)
427  
428  
429  # ----------------------------------------------------------------------------
430  # Evaluation-time rules (SPEC-TECH-001 4.3)
431  # ----------------------------------------------------------------------------
432  
433  def _numeric(a, ctx, what):
434      """Return ``a`` as an array; raise unless its dtype is an int or float type (bool is refused).
435  
436      Args:
437          a: the argument as given (array-like).
438          ctx: the message context.
439          what: the argument's name in the message.
440  
441      Returns:
442          ``np.asarray(a)`` (no copy when ``a`` already is an array).
443  
444      Raises:
445          ToyBWRInputError: ``<ctx>: <what> must be numbers; got dtype <dtype>``.
446      """
447      a = np.asarray(a)
448      if a.dtype.kind not in "iuf":
449          _fail(ctx, f"{what} must be numbers; got dtype {a.dtype}")
450      return a
451  
452  
453  def _batch(a, width, ctx, what):
454      """Return ``a`` as a (P, width) batch; a 1D array of length ``width`` is a batch of one (F-0022 A).
455  
456      P is the number of loadings (rows) in the batch.
457  
458      Args:
459          a: an array.
460          width: the required length of each row (n_cand or n_pos).
461          ctx: the message context.
462          what: the argument's name in the message.
463  
464      Returns:
465          ``a`` itself when it is 2D, else a (1, width) view of it.
466  
467      Raises:
468          ToyBWRInputError: for any other shape, and for P = 0 ("at least one loading is needed").
469      """
470      if a.ndim == 1 and a.shape[0] == width:
471          return a[None, :]
472      if a.ndim != 2 or a.shape[1] != width:
473          _fail(ctx, f"{what} must have shape (P, {width}) or ({width},); got {_shape(a)}")
474      if a.shape[0] == 0:
475          _fail(ctx, f"at least one loading is needed; got shape {_shape(a)}")
476      return a
477  
478  
479  def _first(mask):
480      """The index tuple of the first True of a bool array (row-major order)."""
481      return np.unravel_index(int(np.argmax(mask)), mask.shape)
482  
483  
484  def as_keys(keys, n_cand, ctx):
485      """E-E01, E-E02: check the keys given to ``decode``.
486  
487      Args:
488          keys: (P, n_cand) or (n_cand,) numbers; values outside [0, 1] are allowed (E-E02, B-9.11).
489          n_cand: the number of candidates.
490          ctx: the message context, e.g. ``ToyBWR.decode(keys) [bwr_toy_data.json]``.
491  
492      Returns:
493          A float (P, n_cand) array (no copy when the input already is one).
494  
495      Raises:
496          ToyBWRInputError: non-numeric, wrong shape, P = 0, or a value that is not finite.
497      """
498      a = _numeric(keys, ctx, "keys")
499      if a.ndim != 1 and not (a.ndim == 2 and a.shape[1] == n_cand):
500          _fail(ctx, f"keys must have shape (P, {n_cand}); got {_shape(a)}")
501      a = _batch(a, n_cand, ctx, "keys")
502      a = np.asarray(a, float)
503      fin = np.isfinite(a)
504      if not fin.all():
505          i, j = _first(~fin)
506          _fail(ctx, f"keys must be finite; got {_r(a[i, j])} at loading {i}, candidate {j}")
507      return a
508  
509  
510  def as_pattern(pattern, n_pos, n_cand, ctx):
511      """E-E03: check the loading pattern given to ``encode``.
512  
513      Args:
514          pattern: (n_pos,) integer candidate ids.
515          n_pos, n_cand: core positions and candidates.
516          ctx: the message context.
517  
518      Returns:
519          The pattern as an integer (n_pos,) array.
520  
521      Raises:
522          ToyBWRInputError: not integer, wrong shape, an id outside 0..n_cand-1, or an id twice.
523      """
524      p = np.asarray(pattern)
525      if p.dtype.kind not in "iu":
526          _fail(ctx, f"pattern must be integer candidate ids; got dtype {p.dtype}")
527      if p.shape != (n_pos,):
528          _fail(ctx, f"pattern must have shape ({n_pos},); got {_shape(p)}")
529      bad = (p < 0) | (p >= n_cand)
530      if bad.any():
531          k = int(np.argmax(bad))
532          _fail(ctx, f"candidate ids must be 0..{n_cand - 1}; got {int(p[k])} at position {k}")
533      s = np.sort(p)
534      dup = s[1:] == s[:-1]
535      if dup.any():
536          _fail(ctx, f"candidate {int(s[1:][dup][0])} appears twice")
537      return p
538  
539  
540  def _ids_list(pos):
541      """'7 and 22', or '7, 22 and 30' for the positions of a repeated candidate."""
542      pos = [str(int(x)) for x in pos]
543      return pos[0] if len(pos) == 1 else ", ".join(pos[:-1]) + " and " + pos[-1]
544  
545  
546  def as_patterns(pat, n_pos, n_cand, ctx):
547      """E-E04: check the loading patterns given to ``evaluate_patterns``.
548  
549      Args:
550          pat: (P, n_pos) or (n_pos,) integer candidate ids.
551          n_pos, n_cand: core positions and candidates.
552          ctx: the message context.
553  
554      Returns:
555          An integer (P, n_pos) array (no copy when the input already is one).
556  
557      Raises:
558          ToyBWRInputError: not integer, wrong shape, P = 0, an id outside 0..n_cand-1, or a candidate
559              loaded twice in one loading (one row-wise sort finds it).
560      """
561      p = np.asarray(pat)
562      if p.dtype.kind not in "iu":
563          _fail(ctx, f"pat must be integer candidate ids; got dtype {p.dtype}")
564      p = _batch(p, n_pos, ctx, "pat")
565      bad = (p < 0) | (p >= n_cand)
566      if bad.any():
567          i, j = _first(bad)
568          _fail(ctx, f"candidate ids must be 0..{n_cand - 1}; got {int(p[i, j])} at loading {i}, position {j}")
569      s = np.sort(p, axis=1)
570      dup = s[:, 1:] == s[:, :-1]
571      if dup.any():
572          i = int(np.argmax(dup.any(axis=1)))
573          c = int(s[i, 1:][dup[i]][0])
574          _fail(ctx, f"loading {i} loads candidate {c} at positions {_ids_list(np.flatnonzero(p[i] == c))}")
575      return p
576  
577  
578  def as_loading(t, E0, fresh, cost, n_fresh, *, n_pos, types, kinf_hot, kinf_cold, ctx):
579      """E-E05 to E-E07: check the loadings given to ``evaluate_loading``.
580  
581      A batch of one (F-0022 A): ``t`` and ``E0`` both of shape (n_pos,), ``fresh`` (n_pos,), and
582      ``cost`` and ``n_fresh`` scalars or shape (1,). The rule is all or nothing per call: a 1D
583      ``fresh`` with a 2D ``t`` is a shape error.
584  
585      Args:
586          t: fuel-type indexes, integer (or float with whole values), (P, n_pos) or (n_pos,).
587          E0: BOC exposures in GWd/t, the shape of ``t``.
588          fresh: None or a bool-like array of the shape of ``t``.
589          cost, n_fresh: None or finite values of shape (P,).
590          n_pos: core positions.
591          types: the fuel-type names, in index order.
592          kinf_hot, kinf_cold: the model's k-inf functions ``(t, E) -> k``, for the E-E06 rule.
593          ctx: a function ``arg -> context string`` (the context names the argument).
594  
595      Returns:
596          ``(t, E0, fresh, cost, n_fresh)`` in batch form: t int (P, n_pos), E0 float (P, n_pos),
597          fresh bool (P, n_pos) or None, cost and n_fresh (P,) arrays or None.
598  
599      Raises:
600          ToyBWRInputError: at the first rule broken, naming the argument, the loading and position.
601      """
602      n_types = len(types)
603      # E-E05: fuel types
604      ta = np.asarray(t)
605      if ta.dtype.kind == "f":
606          whole = np.isfinite(ta) & (ta == np.floor(ta))
607          if whole.all():
608              ta = ta.astype(np.int64)            # whole values are accepted (note 4, E-E05)
609          else:
610              # Batch form first, so the message can name loading and position (4.1 "got <value>");
611              # an array of another shape stops here with the shape message instead.
612              tb = _batch(ta, n_pos, ctx("t"), "t")
613              i, j = _first(~whole.reshape(tb.shape))
614              _fail(ctx("t"), f"fuel-type indexes must be whole numbers; got {_r(tb[i, j])} at loading {i}, "
615                              f"position {j}")
616      elif ta.dtype.kind not in "iu":
617          _fail(ctx("t"), f"fuel-type indexes must be integers; got dtype {ta.dtype}")
618      one = ta.ndim == 1
619      ta = _batch(ta, n_pos, ctx("t"), "t")
620      P = ta.shape[0]
621      bad = (ta < 0) | (ta >= n_types)
622      if bad.any():
623          i, j = _first(bad)
624          _fail(ctx("t"), f"fuel-type index must be 0..{n_types - 1} ({', '.join(types)}); got {int(ta[i, j])} "
625                          f"at loading {i}, position {j}")
626      # E-E06: exposures
627      Ea = _numeric(E0, ctx("E0"), "E0")
628      want = (n_pos,) if one else (P, n_pos)
629      if Ea.shape != want:
630          _fail(ctx("E0"), f"E0 must have shape {want} (the shape of t); got {_shape(Ea)}")
631      Ea = np.asarray(Ea, float).reshape(P, n_pos)
632      fin = np.isfinite(Ea)
633      if not fin.all():
634          i, j = _first(~fin)
635          _fail(ctx("E0"), f"exposures must be finite; got {_r(Ea[i, j])} at loading {i}, position {j}")
636      neg = Ea < 0
637      if neg.any():
638          i, j = _first(neg)
639          _fail(ctx("E0"), f"exposures must be >= 0 GWd/t; got {Ea[i, j]:g} at loading {i}, position {j}")
640      nonpos = (kinf_hot(ta, Ea) <= 0) | (kinf_cold(ta, Ea) <= 0)
641      if nonpos.any():
642          i, j = _first(nonpos)
643          v = Ea[i, j]
644          hint = "; exposures are in GWd/t (was MWd/t passed?)" if v > 1000 else ""
645          _fail(ctx("E0"), f"exposure {v:g} GWd/t at loading {i}, position {j} gives non-positive k-inf for type "
646                           f"{types[ta[i, j]]}{hint}")
647      # E-E07: fresh mask, cost and fresh count
648      fr = None
649      if fresh is not None:
650          fa = np.asarray(fresh)
651          if fa.shape != want:
652              _fail(ctx("fresh"), f"fresh must have shape {want}; got {_shape(fa)}")
653          if fa.dtype.kind != "b":
654              if fa.dtype.kind not in "iuf" or not np.all((fa == 0) | (fa == 1)):
655                  _fail(ctx("fresh"), f"fresh must be bool (or 0 and 1); got dtype {fa.dtype}")
656          fr = np.asarray(fa, bool).reshape(P, n_pos)
657      out = []
658      for name, v in (("cost", cost), ("n_fresh", n_fresh)):
659          if v is None:
660              out.append(None)
661              continue
662          va = np.asarray(v)
663          if not (va.shape == (P,) or (one and va.shape == ())):
664              _fail(ctx(name), f"{name} must have shape ({P},); got {_shape(va)}")
665          if va.dtype.kind not in "iuf" or not np.all(np.isfinite(va)):
666              _fail(ctx(name), f"{name} must be finite numbers; got {_r(va.tolist())}")
667          out.append(va.reshape(P))
668      return ta, Ea, fr, out[0], out[1]
669  
670  
671  def _check_params(params, ctx):
672      """E-E10 on a parameter dict: ``D``, ``sigma_a``, ``h`` > 0, 0 <= ``albedo`` <= 1, ``symmetry``.
673  
674      Args:
675          params: the dict given to ``build_operator`` or ``solve_core``; ``symmetry`` is optional
676              (default "quarter").
677          ctx: the message context, for example ``build_operator(params)``.
678  
679      Returns:
680          None.
681  
682      Raises:
683          ToyBWRInputError: ``params`` is not a dict, a key is missing, or a value breaks its rule.
684      """
685      if not isinstance(params, dict):
686          _fail(ctx, f"params must be a dict; got {type(params).__name__}")
687      for k in ("D", "sigma_a", "h"):
688          if k not in params:
689              _fail(ctx, f"params must have the key {_r(k)}")
690          if not _is_number(params[k]) or params[k] <= 0:
691              _fail(ctx, f"{k} must be a finite number > 0; got {_r(params[k])}")
692      if "albedo" not in params:
693          _fail(ctx, "params must have the key 'albedo'")
694      a = params["albedo"]
695      if not _is_number(a) or not 0 <= a <= 1:
696          _fail(ctx, f"albedo must be in [0, 1]; got {_r(a)}")
697      sym = params.get("symmetry", "quarter")
698      if sym not in ("quarter", "none"):
699          _fail(ctx, f"symmetry must be 'quarter' or 'none'; got {_r(sym)}")
700  
701  
702  def check_operator(mask, params):
703      """E-E10: check the inputs of ``build_operator``.
704  
705      Args:
706          mask: 2D bool array with at least one True.
707          params: dict with ``D``, ``sigma_a``, ``h`` (> 0), ``albedo`` (0 to 1), optional ``symmetry``.
708  
709      Raises:
710          ToyBWRInputError: naming ``build_operator(mask)`` or ``build_operator(params)``.
711      """
712      m = np.asarray(mask)
713      if m.dtype.kind != "b" or m.ndim != 2:
714          _fail("build_operator(mask)", f"mask must be a 2D bool array; got dtype {m.dtype}, shape {_shape(m)}")
715      if not m.any():
716          _fail("build_operator(mask)", "mask must hold at least one fuel node (True); got none")
717      _check_params(params, "build_operator(params)")
718  
719  
720  def check_solve_core(kinf_map, params, tol):
721      """E-E08: check the inputs of ``solve_core``.
722  
723      Args:
724          kinf_map: (nx, ny) or (P, nx, ny) nodal k-inf, NaN where there is no fuel.
725          params: as for ``build_operator`` (E-E10).
726          tol: the stop tolerance, > 0.
727  
728      Returns:
729          The maps as a float array of the given shape.
730  
731      Raises:
732          ToyBWRInputError: wrong dimensions, no fuel, an infinity, k-inf <= 0, NaN layouts that differ
733              between maps, bad params, or tol <= 0.
734      """
735      K = _numeric(kinf_map, "solve_core(kinf_map)", "kinf_map")
736      if K.ndim not in (2, 3):
737          _fail("solve_core(kinf_map)", f"kinf_map must be 2D (nx, ny) or 3D (P, nx, ny); got shape {_shape(K)}")
738      K = np.asarray(K, float)
739      K3 = K[None] if K.ndim == 2 else K
740      if K3.shape[0] == 0:
741          _fail("solve_core(kinf_map)", f"at least one map is needed; got shape {_shape(K)}")
742      if np.isinf(K3).any():
743          p, i, j = _first(np.isinf(K3))
744          _fail("solve_core(kinf_map)", f"k-inf must not be infinite; got {_r(K3[p, i, j])} in map {p} at ({i}, {j})")
745      fuel = ~np.isnan(K3[0])
746      if not fuel.any():
747          _fail("solve_core(kinf_map)", "kinf_map must hold at least one fuel node (a finite value); got none")
748      for p in range(1, K3.shape[0]):
749          diff = np.isnan(K3[p]) != ~fuel
750          if diff.any():
751              i, j = _first(diff)
752              if fuel[i, j]:
753                  _fail("solve_core(kinf_map)", f"map {p} has NaN at fuel position ({i}, {j}) of map 0")
754              _fail("solve_core(kinf_map)", f"map {p} has a value at ({i}, {j}), where map 0 has no fuel")
755      low = fuel[None] & (K3 <= 0)
756      if low.any():
757          p, i, j = _first(low)
758          _fail("solve_core(kinf_map)", f"fuel k-inf must be > 0; got {_r(K3[p, i, j])} in map {p} at ({i}, {j})")
759      _check_params(params, "solve_core(params)")
760      if not _is_number(tol) or tol <= 0:
761          _fail("solve_core(tol)", f"tol must be a finite number > 0; got {_r(tol)}")
762      return K
763  
764  
765  def check_power_iteration(Ainv, kinf, phi0, tol, max_iter, beta):
766      """E-E09: check the inputs of ``power_iteration``.
767  
768      Args:
769          Ainv: square 2D numeric array (n, n).
770          kinf: (P, n) or (n,) k-inf, finite and > 0.
771          phi0: None, or (P, n) with positive row sums (P = 1 for a 1D ``kinf``).
772          tol: > 0.  max_iter: an integer >= 1.  beta: None or 0 <= beta < 1.
773  
774      Raises:
775          ToyBWRInputError: naming ``power_iteration(<argument>)``.
776      """
777      A = _numeric(Ainv, "power_iteration(Ainv)", "Ainv")
778      if A.ndim != 2 or A.shape[0] != A.shape[1] or A.shape[0] == 0:
779          _fail("power_iteration(Ainv)", f"Ainv must be a square 2D array; got shape {_shape(A)}")
780      n = A.shape[0]
781      k = _numeric(kinf, "power_iteration(kinf)", "kinf")
782      if k.ndim not in (1, 2):
783          _fail("power_iteration(kinf)", f"kinf must have shape (P, {n}) or ({n},); got {_shape(k)}")
784      if k.shape[-1] != n:
785          _fail("power_iteration(kinf)", f"last dimension must be {n} to match Ainv; got {k.shape[-1]}")
786      k2 = k.reshape(-1, n)
787      if k2.shape[0] == 0:
788          _fail("power_iteration(kinf)", f"at least one row is needed; got shape {_shape(k)}")
789      if not np.all(np.isfinite(k2)) or not np.all(k2 > 0):
790          i, j = _first(~(np.isfinite(k2) & (k2 > 0)))
791          _fail("power_iteration(kinf)", f"kinf must be finite and > 0; got {_r(k2[i, j])} at row {i}, node {j}")
792      if phi0 is not None:
793          p = _numeric(phi0, "power_iteration(phi0)", "phi0")
794          if p.shape != k2.shape:
795              _fail("power_iteration(phi0)", f"phi0 must have shape {k2.shape}; got {_shape(p)}")
796          s = p.sum(axis=1)
797          if not np.all(np.isfinite(p)) or not np.all(s > 0):
798              _fail("power_iteration(phi0)", "phi0 must be finite with a positive sum in every row")
799      if not _is_number(tol) or tol <= 0:
800          _fail("power_iteration(tol)", f"tol must be a finite number > 0; got {_r(tol)}")
801      if not _is_int(max_iter) or max_iter < 1:
802          _fail("power_iteration(max_iter)", f"max_iter must be an integer >= 1; got {_r(max_iter)}")
803      if beta is not None and (not _is_number(beta) or not 0 <= beta < 1):
804          _fail("power_iteration(beta)", f"beta must be None or in [0, 1); got {_r(beta)}")
````
