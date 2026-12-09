"""Write the source appendices (listings) of the programmer's manual, and its symbol table, from commit 56387cb.

The commit is version 2.2.0 of ``toybwr``.

Run from anywhere:
    python3 docs/bwr-toy/programmers-manual/make_listings.py [--repo PATH] [--check]

What it does:
    1. Checks that the commit COMMIT (a full hash, version 2.2.0) exists in the repository; it stops otherwise.
       The script is pinned to a commit, not to a tag, so it needs no tag (Team Lead's decision, F-0430).
    2. Reads each module of ``toybwr`` with ``git show <COMMIT>:toybwr/<file>``, never from the working tree,
       and checks its SHA-256 against FILE_SHA256.
    3. Derives the split of ``model.py`` with ``ast`` (the rule below) and stops if it differs from APPENDICES.
    4. Writes one Markdown file per appendix to ``appendices/appendix-<letter>-<name>.md``: a header (the path,
       the version and commit, the full SHA-256, the range and the total line count, the exactness sentence and the
       note on the internal ids in source comments, NOTE) and
       the listing in one code block fenced with four backticks, each line written as f"{n:>{w}}  {line}",
       where n is the real line number and w the digit count of the file's last line number.
    5. Writes ``appendices/symbol-table.md``: every class, function, method, module-level constant, ``ToyBWR``
       attribute, step and result key, with its kind, appendix, anchor line and full range, and the citation to
       paste.  A step (PROGMAN v2.1 6.3) is named ``symbol:step``; STEPS gives its anchor and its first and last
       lines as text, never as numbers, and the generator finds the numbers at the commit (each text must match
       exactly one line in the symbol's range).  A result key carries the step that computes it (STEPS lists
       the keys of each step); the generator stops if a key of the result dictionary has no step.

The output depends only on the commit, so a second run is byte-identical to the first.  With --check nothing
is written: the script compares what it would write with the files on disk, and also compares each module
``toybwr/<file>`` at HEAD with the same file at COMMIT; it exits 1 if any differ.  So a later code change
cannot leave stale listings unnoticed: move COMMIT (and FILE_SHA256, APPENDICES) and regenerate.

The split rule: Appendix B starts at the first line of the comment block right before ``class ToyBWR``, with
at most one blank line between the block and the class; Appendix A ends on the line before.

Errors: exits with a message (SystemExit) if the commit is missing, a file's hash or the split
differs from the tables below, or git fails.
"""
import argparse
import ast
import hashlib
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "appendices")
TABLE = os.path.join(OUT_DIR, "symbol-table.md")

VERSION = "2.2.0"
COMMIT = "56387cb5943600fa8f157bd597e81aa8e42cc649"

# SHA-256 of each module at the commit (git show <COMMIT>:toybwr/<file>)
FILE_SHA256 = {
    "model.py": "69c9962d3b1d5dc656979004061371093b4a651d640f6939a8d2e09e80111423",
    "checks.py": "c6ae47924dabf8a608057d457695f407664f2aa6b093d3801d18508365d4aa2b",
    "version.py": "dc786d643dc66563031dd94f772c618e3d4f1183ac97500b8de3a7a414402447",
    "cli.py": "9a5effaaf071ee1412cca1f9019a295d4f9a68e8bedc28fb02744f7e11d67222",
    "__init__.py": "a0e59fa481f8b86a50aace530b0635979520512220007cd591d5c4324a5c2c90",
    "__main__.py": "7be559b8d49076f66297526f8b53672a5d5e1e489fb9cccb1f360c35b1a5921f",
}

# (letter, file, first line, last line, file-name part, what the part holds: only for a split file)
APPENDICES = [
    ("A", "model.py", 1, 332, "model-functions",
     "The module text, the data paths, the physics functions and the solver seam."),
    ("B", "model.py", 333, 1076, "model-toybwr", "The class `ToyBWR`, from the banner comment before it to the end of the file."),
    ("C", "checks.py", 1, 1112, "checks", None),
    ("D", "version.py", 1, 82, "version", None),
    ("E", "cli.py", 1, 104, "cli", None),
    ("F", "__init__.py", 1, 30, "init", None),
    ("G", "__main__.py", 1, 6, "main", None),
]

EXACT = ("This listing is exact for version 2.2.0 (commit `56387cb`).  It is generated from that commit by "
         "`make_listings.py` and is "
         "regenerated for any later version; do not edit it by hand.")
NOTE = ("Comments in the source cite the developers' internal design records by identifier; those records are not "
        "part of this document.")


def die(text):
    """Stop with a message on stderr and exit status 2."""
    sys.stderr.write("make_listings: " + text + "\n")
    raise SystemExit(2)


def git(repo, *args):
    """Run git in repo and return its stdout as bytes; stop if it fails."""
    p = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    if p.returncode:
        die("git %s failed: %s" % (" ".join(args), p.stderr.decode(errors="replace").strip()))
    return p.stdout


def default_repo():
    """Return the repository that holds this script (its git top level)."""
    p = subprocess.run(["git", "-C", HERE, "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    if p.returncode:
        die("this folder is not in a git repository; pass --repo with a clone that has the commit " + COMMIT)
    return p.stdout.strip()


def read_commit(repo):
    """Check the commit, then return {file: bytes} of every module at it, each checked against FILE_SHA256."""
    p = subprocess.run(["git", "-C", repo, "rev-parse", "--verify", "-q", "%s^{commit}" % COMMIT],
                       capture_output=True, text=True)
    if p.returncode or p.stdout.strip() != COMMIT:
        die("the commit %s is missing in %s" % (COMMIT, repo))
    src = {}
    for f, want in FILE_SHA256.items():
        b = git(repo, "show", "%s:toybwr/%s" % (COMMIT, f))
        got = hashlib.sha256(b).hexdigest()
        if got != want:
            die("toybwr/%s at %s has SHA-256 %s, expected %s" % (f, COMMIT[:7], got, want))
        if not b.endswith(b"\n") or b"\t" in b or b"\r" in b or b"````" in b:
            die("toybwr/%s: the listing format assumes a final newline, no tab, no CR and no four-backtick run" % f)
        b.decode("ascii")  # every line is ASCII at the commit; a UnicodeDecodeError stops the run
        src[f] = b
    return src


def stale_modules(repo, src):
    """Return the modules whose ``toybwr/<file>`` at HEAD differs from (or is missing beside) the one at COMMIT."""
    stale = []
    for f in FILE_SHA256:
        p = subprocess.run(["git", "-C", repo, "show", "HEAD:toybwr/%s" % f], capture_output=True)
        if p.returncode or p.stdout != src[f]:
            stale.append(f)
    return stale


def lines_of(b):
    """Return the lines of a file's bytes, as str, without their newlines."""
    return b.decode("ascii").split("\n")[:-1]


def derive_split(text):
    """Return (last line of A, first line of B) for model.py by the split rule (module docstring above)."""
    tree = ast.parse(text)
    body = tree.body
    k = [i for i, n in enumerate(body) if isinstance(n, ast.ClassDef) and n.name == "ToyBWR"]
    if len(k) != 1 or k[0] != len(body) - 1:
        die("model.py: expected one class ToyBWR, with nothing at module level after it")
    cls = body[k[0]]
    first = min([cls.lineno] + [d.lineno for d in cls.decorator_list])
    lines = text.split("\n")
    i = first - 1                       # 1-based line just above the class
    if i >= 1 and lines[i - 1].strip() == "":
        i -= 1                          # at most one blank line between the block and the class
    if i < 1 or not lines[i - 1].lstrip().startswith("#"):
        die("model.py: no comment block right before class ToyBWR")
    while i > 1 and lines[i - 2].lstrip().startswith("#"):
        i -= 1
    prev_end = body[k[0] - 1].end_lineno
    if i <= prev_end:
        die("model.py: the comment block before class ToyBWR overlaps the statement before it")
    return i - 1, i


def check_split(src):
    """Check APPENDICES: the derived model.py split, and that each file's parts cover it once, in order."""
    a_end, b_start = derive_split(src["model.py"].decode("ascii"))
    table = {(f, a, b) for _, f, a, b, _, _ in APPENDICES}
    if ("model.py", 1, a_end) not in table or ("model.py", b_start, len(lines_of(src["model.py"]))) not in table:
        die("model.py: the derived split A 1-%d, B %d-%d differs from APPENDICES"
            % (a_end, b_start, len(lines_of(src["model.py"]))))
    for f in FILE_SHA256:
        parts = sorted((a, b) for _, g, a, b, _, _ in APPENDICES if g == f)
        n = len(lines_of(src[f]))
        nxt = 1
        for a, b in parts:
            if a != nxt or b < a:
                die("toybwr/%s: the appendix ranges leave a gap or overlap at line %d" % (f, nxt))
            nxt = b + 1
        if nxt != n + 1:
            die("toybwr/%s: the appendix ranges end at line %d, the file at line %d" % (f, nxt - 1, n))


def render_appendix(src, letter, f, a, b, holds):
    """Return the Markdown text of one appendix."""
    lines = lines_of(src[f])
    n = len(lines)
    w = len(str(n))
    title = "# Appendix %s. `toybwr/%s`" % (letter, f)
    if holds:
        title += ", lines %d–%d" % (a, b)
    out = [title, ""]
    if holds:
        out += [holds, ""]
    out += ["- Version %s, commit `%s` (`%s`)." % (VERSION, COMMIT[:7], COMMIT),
            "- SHA-256 of the whole file `toybwr/%s` at the commit: `%s`." % (f, FILE_SHA256[f]),
            "- Lines %d to %d of %d." % (a, b, n),
            "",
            EXACT + "  " + NOTE,
            "",
            "````{.listing}"]
    for k in range(a, b + 1):
        out.append(f"{k:>{w}}  {lines[k - 1]}")
    out += ["````", ""]
    return "\n".join(out)


def appendix_path(letter, name):
    """Return the path of one appendix file."""
    return os.path.join(OUT_DIR, "appendix-%s-%s.md" % (letter.lower(), name))


def appendix_of(f, line):
    """Return the letter of the appendix that lists line `line` of file f."""
    for letter, g, a, b, _, _ in APPENDICES:
        if g == f and a <= line <= b:
            return letter
    die("toybwr/%s line %d is in no appendix" % (f, line))


# Step rows (PROGMAN v2.1 6.3).  Each step: (symbol, step, anchor, first line, last line, result keys).
# The three texts are prefixes of stripped source lines; each must match exactly one line in the symbol's
# range.  The table holds the anchor as the whole stripped line, and the range as the generator finds it.
STEPS = [
    ("ToyBWR.__init__", "loading-order", "self.order = np.lexsort(",
     "r = np.hypot(self.nodes[:, 0] + 0.5", "self.order = np.lexsort(", ()),
    ("ToyBWR.__init__", "cells", "_, self.cell = np.unique(", 'cs = g["control_cell"]', "self.n_cells = ", ()),
    ("ToyBWR.__init__", "bladed-cells", "self.cell_bladed = self._cell_assemblies == cs * cs",
     "cell_blk = np.array(", "self._node_bladed = ", ()),
    ("ToyBWR.__init__", "rod-groups", "self.cell_group = np.where(", "lookup = {tuple(b_)", "self.group_onehot = ", ()),
    ("ToyBWR.__init__", "importance", "self.importance = phi0[0] ** 2", "_, phi0 = _power_iteration(",
     "self.importance = phi0[0] ** 2", ()),
    ("ToyBWR._solve", "cap-count", "np.add.at(self._cap_count, r[at_cap], 1)",
     "if self._cap_count is not None and at_cap.any():", "np.add.at(self._cap_count", ("n_solve_unconverged",)),
    ("ToyBWR._finish_diagnostics", "search-converged", "sc = (keff <= kc + tol)", 'if ctl["enabled"]:',
     "sc = np.ones(keff.shape, bool)", ("search_converged",)),
    ("ToyBWR._finish_diagnostics", "version-stamp", "mv = self.version + ", "mv = self.version + ",
     "mv = self.version + ", ("model_version",)),
    ("ToyBWR.rod_fraction", "fraction", "f = np.clip((rank - 1.0 + x[:, None])", 'if self.ctl["mode"] == "sequence":',
     "return f[:, self.cell_group][:, self.cell] * self._node_bladed", ()),
    ("ToyBWR.haling_shape", "fixed-point", "p = (1.0 - damp) * p + damp * pn", "for _ in range(n_iter):",
     "p = (1.0 - damp) * p + damp * pn", ()),
    ("ToyBWR.critical_search", "group-keys", "key = gmean(pw / pw.mean(", 'how = ctl.get("rank_by", "haling")',
     "key = gmean(pw / pw.mean(", ()),
    ("ToyBWR.critical_search", "rank", "rank = key / key.max(axis=1, keepdims=True)", 'if ctl["mode"] == "sequence":',
     'xmax = 1.0 + ctl["ceiling_width"]', ()),
    ("ToyBWR.critical_search", "first-guess", "xa = np.clip(x0[act], 0.05 * xmax, xmax)",
     "xa = np.clip(x0[act], 0.05 * xmax, xmax)", "xa = np.clip(x0[act], 0.05 * xmax, xmax)", ()),
    ("ToyBWR.critical_search", "search-loop", 'kt, pt = self._solve("hot", kin[rows] - W * self.rod_fraction(',
     'for it in range(ctl["max_iter"]):', "xa[todo] = np.clip(np.where(have, x_sec, x_ext), 0.0, xmax)", ()),
    ("ToyBWR.critical_search", "bracket", "klo[todo] = np.where(~above & (st == -1)", "# bracket update",
     "side[todo] = np.where(above, 1, -1)", ()),
    ("ToyBWR.critical_search", "secant", "x_sec = xlo[todo] + ", "have = np.isfinite(khi[todo])",
     "xa[todo] = np.clip(np.where(have, x_sec, x_ext), 0.0, xmax)", ()),
    ("ToyBWR.state_solve", "rodded-shape", 'rpf = phi_r * (kin - self.ctl["rod_worth_hot_dk_inf"] * f)',
     'rpf = phi_r * (kin - self.ctl["rod_worth_hot_dk_inf"] * f)', "return k_aro, phi, x, k_rod, phi_r, rpf / ", ()),
    ("ToyBWR._cycle", "fresh-fuel", 'cost = np.where(fr, self.tp["cost_Musd"][t], 0.0)',
     "if cost is None or n_fresh is None:", "n_fresh = fr.sum(axis=1) if n_fresh is None else n_fresh",
     ("cost", "n_fresh")),
    ("ToyBWR._cycle", "counted-states", "n_lim_steps = min(", "n_lim_steps = min(", "n_lim_steps = min(", ("n_lim",)),
    ("ToyBWR._cycle", "haling-target", "p_hal = self.haling_shape(", "p_hal = self.haling_shape(",
     "p_hal = self.haling_shape(", ("p_haling",)),
    ("ToyBWR._cycle", "state-loop", "keff[:, s], phi, rod_x[:, s], keff_rod[:, s], phi_r, rpf = self.state_solve(",
     "for s in range(S + 1):", "E_states[:, s] = E", ("keff", "keff_rod", "rod_x", "rpf_states", "E_states")),
    ("ToyBWR._cycle", "boc-shape", "rpf_boc = phi * kin / ", "if s == 0:", "rpf_boc = phi * kin / ", ("rpf_boc",)),
    ("ToyBWR._cycle", "peak-power", "rpfm = np.maximum(rpfm, rpf.max(axis=1))", "if s < n_lim_steps:",
     "rpfm = np.maximum(rpfm, rpf.max(axis=1))", ("rpf_max", "pbpr")),
    ("ToyBWR._cycle", "depletion", "E = E + 0.5 * (rpf + rpf_end) * self.dE", "if s < S:", "E = E + rpf * self.dE", ()),
    ("ToyBWR._cycle", "cycle-length", "L = self._cycle_length(keff)", "L = self._cycle_length(keff)",
     "L = self._cycle_length(keff)", ()),
    ("ToyBWR._cycle", "extrapolated", "ext = keff[:, -1] >= self.k_target", "ext = keff[:, -1] >= self.k_target",
     "ext = keff[:, -1] >= self.k_target", ("L_extrapolated", "L_extrap_efpd")),
    ("ToyBWR._cycle", "cold-map", 'rodded = kc - lim["rod_worth_dk_inf"] * self._node_bladed',
     "kc = self.kinf_cold(t, E0)", 'rodded = kc - lim["rod_worth_dk_inf"]', ()),
    ("ToyBWR._cycle", "stuck-cell", "score[:, ~self.cell_bladed] = -np.inf", "score = (kc * self.importance)",
     "sdm = 1.0 - k_stuck - R", ("k_stuck", "R", "sdm")),
    ("ToyBWR._cycle", "violations", 'np.maximum(0.0, lim["SDM_min"] - sdm) / lim["SDM_min"],', "viol = np.stack([",
     "], axis=1)", ("violations", "cv")),
    ("ToyBWR._cycle", "efpd", "L_efpd = L * self.efpd_per_gwdt", "L_efpd = L * self.efpd_per_gwdt",
     "target = self.target_E * self.efpd_per_gwdt", ("L_efpd", "shortfall")),
    ("ToyBWR._exposure_at_target", "interpolation", "return E_states[:, j] + w * ", "S = E_states.shape[1] - 1",
     "return E_states[:, j] + w * ", ("E_target",)),
    ("ToyBWR._cycle_length", "interpolation", "L[r] = Ex[j] + self.dE * (k1 - self.k_target) / (k1 - k2)",
     'if case == "mid":', "L[r] = Ex[j] + self.dE * ", ()),
    ("ToyBWR._cycle_length", "extrapolation", "slope = np.minimum((keff[r, -1] - keff[r, -2]) / self.dE, -1e-4)",
     'elif case == "end":', "L[r] = Ex[jp] - (self.k_target - keff[r, jp]) / self.lin_slope", ()),
]

MODULE = {f: f[:-3] for f in FILE_SHA256}


def display_name(f, qual, public):
    """Return the name a citation uses: model.py names bare, ``ToyBWR.x``; other modules' names as
    ``module.name`` unless the name is in ``toybwr.__all__`` (then bare)."""
    if f == "model.py" or qual.split(".")[0] in public:
        return qual
    return MODULE[f] + "." + qual


def aliases(f, display, kind):
    """Return every spelling of a symbol that a citation may use (the checker resolves names with this)."""
    if kind == "result key":
        return {display, '"%s"' % display, 'result["%s"]' % display}
    mod = MODULE[f]
    qual = display[len(mod) + 1:] if display.startswith(mod + ".") else display
    return {display, qual, mod + "." + qual, "toybwr." + mod + "." + qual, "toybwr." + qual}


def _targets(t):
    """Yield the leaf targets of an assignment target (tuples and lists unpacked)."""
    if isinstance(t, (ast.Tuple, ast.List)):
        for e in t.elts:
            yield from _targets(e)
    elif isinstance(t, ast.Starred):
        yield from _targets(t.value)
    else:
        yield t


def _assign_targets(stmt):
    """Return the targets of an Assign, AnnAssign or AugAssign statement, else []."""
    if isinstance(stmt, ast.Assign):
        return [x for t in stmt.targets for x in _targets(t)]
    if isinstance(stmt, (ast.AnnAssign, ast.AugAssign)):
        return list(_targets(stmt.target))
    return []


def find_line(lines, a, b, prefix, what):
    """Return (line number, stripped text) of the one line in lines a..b whose stripped text starts with prefix."""
    hits = [k for k in range(a, b + 1) if lines[k - 1].strip().startswith(prefix)]
    if len(hits) != 1:
        die("%s: %d lines in %d-%d start with %r; need exactly one" % (what, len(hits), a, b, prefix))
    return hits[0], lines[hits[0] - 1].strip()


def last_line_of_statement(b, line):
    """Return the last line of the innermost statement that starts on `line` (for a statement over several lines)."""
    end = line
    for n in ast.walk(ast.parse(b.decode("ascii"))):
        if isinstance(n, ast.stmt) and n.lineno == line and not isinstance(
                n, (ast.FunctionDef, ast.ClassDef, ast.For, ast.If, ast.While, ast.With, ast.Try)):
            end = max(end, n.end_lineno)
    return end


def collect_symbols(src):
    """Return the symbol rows: dicts with symbol, kind, file, appendix, anchor, start, end, note."""
    public = set()
    init = ast.parse(src["__init__.py"].decode("ascii"))
    for n in init.body:
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "__all__" for t in n.targets):
            public = {e.value for e in n.value.elts}
    rows, seen = [], set()

    def add(f, qual, kind, anchor, start, end, note=""):
        """Add one row, unless the symbol is already there (the first definition wins)."""
        disp = qual if kind == "result key" else display_name(f, qual, public)
        if (f, disp, kind) in seen:
            return
        seen.add((f, disp, kind))
        rows.append(dict(symbol=disp, kind=kind, file=f, appendix=appendix_of(f, anchor), anchor=anchor,
                         start=start, end=end, note=note, text="", parent=""))

    def defs(f, node, prefix, kind_fn, kind_cls):
        """Add the functions and classes in node.body, and recurse into them."""
        for n in node.body:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                start = min([n.lineno] + [d.lineno for d in n.decorator_list])
                kind = kind_cls if isinstance(n, ast.ClassDef) else kind_fn
                add(f, prefix + n.name, kind, n.lineno, start, n.end_lineno)
                if isinstance(n, ast.ClassDef):
                    defs(f, n, prefix + n.name + ".", "method", "class")
                    for s in n.body:
                        for t in _assign_targets(s):
                            if isinstance(t, ast.Name):
                                add(f, prefix + n.name + "." + t.id, "class attribute", s.lineno, s.lineno, s.end_lineno)
                else:
                    defs(f, n, prefix + n.name + ".", "nested function", "nested class")

    for f, b in src.items():
        tree = ast.parse(b.decode("ascii"))
        defs(f, tree, "", "function", "class")
        for s in tree.body:
            for t in _assign_targets(s):
                if isinstance(t, ast.Name):
                    add(f, t.id, "constant", s.lineno, s.lineno, s.end_lineno)

    # ToyBWR attributes: the first line in the class that assigns self.<name>
    tree = ast.parse(src["model.py"].decode("ascii"))
    cls = [n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "ToyBWR"][0]
    first = {}
    for meth in cls.body:
        if not isinstance(meth, ast.FunctionDef):
            continue
        for s in ast.walk(meth):
            for t in _assign_targets(s):
                if isinstance(t, ast.Attribute) and isinstance(t.value, ast.Name) and t.value.id == "self":
                    if t.attr not in first or t.lineno < first[t.attr][0]:
                        first[t.attr] = (t.lineno, s.lineno, s.end_lineno, meth.name)
    for name, (line, s0, s1, meth) in sorted(first.items(), key=lambda kv: kv[1][0]):
        note = "" if meth == "__init__" else "first assigned in `ToyBWR.%s`" % meth
        add("model.py", "ToyBWR." + name, "attribute", line, s0, s1, note)

    # steps (PROGMAN v2.1 6.3)
    lines = {f: lines_of(b) for f, b in src.items()}
    by_sym = {r["symbol"]: r for r in rows}
    step_of_key = {}
    for sym, step, anchor, first, last, keys in STEPS:
        if sym not in by_sym:
            die("step %s:%s: the symbol %s is not a row" % (sym, step, sym))
        r = by_sym[sym]
        a_line, a_text = find_line(lines[r["file"]], r["start"], r["end"], anchor, "%s:%s anchor" % (sym, step))
        c, _ = find_line(lines[r["file"]], r["start"], r["end"], first, "%s:%s first line" % (sym, step))
        d, _ = find_line(lines[r["file"]], r["start"], r["end"], last, "%s:%s last line" % (sym, step))
        d = last_line_of_statement(src[r["file"]], d)
        if not (r["start"] <= c <= a_line <= d <= r["end"]):
            die("step %s:%s: lines %d-%d do not hold the anchor (line %d) inside %s" % (sym, step, c, d, a_line, sym))
        add_step = dict(symbol="%s:%s" % (sym, step), kind="step", file=r["file"], appendix=appendix_of(r["file"], a_line),
                        anchor=a_line, start=c, end=d, note="", text=a_text, parent=sym)
        rows.append(add_step)
        for k in keys:
            step_of_key[k] = add_step

    # result keys: each names the step that computes it; the row gives where the key enters the result
    for meth in cls.body:
        if isinstance(meth, ast.FunctionDef) and meth.name in ("_cycle", "_finish_diagnostics"):
            for s in ast.walk(meth):
                if (isinstance(s, ast.Return) and isinstance(s.value, ast.Call)
                        and isinstance(s.value.func, ast.Name) and s.value.func.id == "dict"):
                    for kw in s.value.keywords:
                        st = step_of_key.get(kw.arg)
                        if st is None:
                            die("result key %s has no step (add it to a step of STEPS)" % kw.arg)
                        rows.append(dict(symbol=kw.arg, kind="result key", file="model.py", appendix=st["appendix"],
                                         anchor=st["anchor"], start=st["start"], end=st["end"], text=st["text"],
                                         parent=st["symbol"],
                                         note="computed in `%s`; put into the result at line %d by `ToyBWR.%s`"
                                         % (st["symbol"], kw.lineno, meth.name)))
                        step_of_key.pop(kw.arg)
    if step_of_key:
        die("STEPS names result keys that no result dictionary has: " + ", ".join(sorted(step_of_key)))

    order = {L: i for i, (L, *_rest) in enumerate(APPENDICES)}
    rows.sort(key=lambda r: (order[r["appendix"]], r["anchor"], r["kind"] == "result key", r["start"], r["symbol"]))
    return rows


def citation(r):
    """Return the citation of a symbol row in the form of PROGMAN v2 section 6."""
    if r["start"] == r["end"]:
        return "`%s` (Appendix %s, line %d)" % (r["symbol"], r["appendix"], r["start"])
    return "`%s` (Appendix %s, lines %d–%d)" % (r["symbol"], r["appendix"], r["start"], r["end"])


def md_cell(text):
    """Return text as a code span for a table cell (pipes escaped)."""
    if "`" in text:
        die("a table text holds a backtick: %r" % text)
    return "`%s`" % text.replace("|", "\\|")


def render_table(rows):
    """Return the Markdown text of the symbol table."""
    out = ["# Symbol table of the source appendices",
           "",
           "Generated by `make_listings.py` from version %s, commit `%s`; do not edit by hand.  `check_citations.py` "
           "reads this table.  The anchor is the line a citation's range must contain: the `def` or `class` line, "
           "the top-level assignment, the first line in `ToyBWR` that assigns `self.<name>`, or, for a step, the "
           "source line given as text in the column \"Anchor text\".  The range is the whole definition (from the "
           "first decorator, if any, to the last line) or the whole step; a narrower range that still contains the "
           "anchor is allowed.  A result key is not cited itself: it cites the step named in the column \"Step "
           "or symbol\".  Copy the citation from the last column." % (VERSION, COMMIT[:7]),
           "",
           "| Name | Kind | Step or symbol | File | Appendix | Anchor | Range | Anchor text | Note | Citation |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        if r["kind"] == "result key":
            cite = citation(dict(r, symbol=r["parent"]))
        else:
            cite = citation(r)
        out.append("| `%s` | %s | %s | `toybwr/%s` | %s | %d | %d–%d | %s | %s | %s |"
                   % (r["symbol"], r["kind"], "`%s`" % r["parent"] if r["parent"] else "", r["file"], r["appendix"],
                      r["anchor"], r["start"], r["end"], md_cell(r["text"]) if r["text"] else "", r["note"], cite))
    out.append("")
    return "\n".join(out)


def outputs(src):
    """Return {path: text} of every file this script writes."""
    out = {}
    for letter, f, a, b, name, holds in APPENDICES:
        out[appendix_path(letter, name)] = render_appendix(src, letter, f, a, b, holds)
    out[TABLE] = render_table(collect_symbols(src))
    return out


def main(argv=None):
    """Write (or with --check, compare) the appendices and the symbol table; return the exit status."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repo", help="a clone with the commit %s (default: the repository of this script)" % COMMIT[:7])
    ap.add_argument("--check", action="store_true", help="write nothing; exit 1 if a file on disk, or a module at HEAD, differs")
    args = ap.parse_args(argv)
    repo = args.repo or default_repo()
    src = read_commit(repo)
    check_split(src)
    outs = outputs(src)
    if args.check:
        bad = []
        for p, text in sorted(outs.items()):
            try:
                with open(p, encoding="utf-8", newline="") as fh:
                    same = fh.read() == text
            except FileNotFoundError:
                same = False
            if not same:
                bad.append(p)
        for p in bad:
            print("differs from the commit: " + os.path.relpath(p, HERE))
        stale = stale_modules(repo, src)
        for f in stale:
            print("toybwr/%s at HEAD differs from %s: the listings are stale" % (f, COMMIT[:7]))
        print("make_listings --check: %d files, %d differ; %d modules at HEAD differ from %s"
              % (len(outs), len(bad), len(stale), COMMIT[:7]))
        return 1 if bad or stale else 0
    os.makedirs(OUT_DIR, exist_ok=True)
    for p, text in sorted(outs.items()):
        with open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        print("wrote " + os.path.relpath(p, HERE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
