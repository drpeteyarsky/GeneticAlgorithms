"""C-5: check the programmer's manual's source-listing appendices against the code (TEST-PLAN-001 v8,
Section 8 C-5; procedure P-9; F-0215, F-0236).  Read only.

Usage:
    python3 tests/gatool/check_listings.py <checkout> [--manual PATH] [--docs PATH ...] [--module PATH ...]

<checkout> is a worktree at the docs commit: the listings are compared with the code of that same checkout.
By default the manual is ``.devteam/gatool/docs/general/programmers-manual.md`` of <checkout>, and the other
files are ``.devteam/gatool/docs/appendices/PM-*.md`` and ``.devteam/gatool/docs/general/user-guide.md``
(where the docs live); ``--manual`` and ``--docs`` override them.

What it checks (AC-7, B-4.11: one source-listing appendix per module, with line numbers, cross-referenced by
appendix and line range; P-9 pass rule of test plan v7):
  1. The modules: every ``gatool/*.py``, the three ``ssga`` modules the tool changed (T§3.9 and T§3.10:
     ``ssga/reference_ga.py``, ``ssga/cpga.py``, ``ssga/specpga.py``), ``benchmarks/gatool_matrix.py``, any
     ``--module`` given, and any other ``.py`` path of the checkout that a heading of the manual or of an
     appendix names.
  2. Appendices and listings.  An appendix starts at a Markdown heading whose text starts with "Appendix
     <id>" (<id> a letter group or a number) and runs to the next heading of the same or a higher level.  It
     may hold several modules.  A *section* is the appendix heading or one of its sub-headings that names
     exactly one module path; its block is the first fenced code block after it, before the next heading.
     A block numbered from 1 is a *whole listing*; a block numbered from a later line is an *excerpt*, which
     is not a listing.  Every module must have exactly one whole listing, under a heading that names it.
     No two appendices may have the same id.
  3. Listing text.  Each block line is "<number><separator><source line>", the numbers running on with no
     gap; the separator (spaces, a tab, "|" or ":" with spaces) is taken from the first non-empty source line
     and must be the same on every line, so the text after it is compared exactly.  A whole listing has
     exactly as many lines as the file; an excerpt must equal the file over its lines.  Trailing spaces are
     ignored.
  4. Cross-references, in the manual and every other file, outside headings and fenced blocks:
     (a) "Appendix <id>, line(s) <a> to/-/– <b>" (or "line <a>");
     (b) a bare "line(s) <a>[–<b>]" whose module is clear from its context: the nearest backquoted name
         before it starts with a module's name (``runner._seed``), or an "Appendix <id>" reference comes
         earlier on the same line, or the nearest heading above it names a module or an appendix;
     (c) a row of a Markdown table whose line column heading is "Lines" (or "Line"), alone or with a note
         in brackets ("Lines (Appendix J)"; an appendix named in the note is the row's appendix), under a
         heading that names a module or an appendix, or with a "Module" column; its names are the
         backquoted names of its name column.  A column headed "Lines at <commit>" holds whole-listing line
         counts: each count in a row must equal the length of the whole listing of the module the row names
         in the same place ("32 and 6" for two modules);
     (d) a backquoted ``<path>.py:<n>`` (or ``<path>.py:<a>-<b>``), in prose or in a table cell (F-0236).
         When the path names one of the modules (``settings.py`` is ``gatool/settings.py``), the line
         resolves inside that module's listing as in the next paragraph; a ``path:N`` reference names a
         file and a line, not a symbol, so no symbol span is checked.  Otherwise the path is taken from the
         checkout's root: a file there with no listing (for example ``tests/gatool/test_validation.py``)
         resolves when the range lies within the file's length at the checkout, and the script prints the
         line(s) it read, for the record; a file absent at the checkout is a failure.
     A reference resolves when its range lies inside the module's whole listing (or, for a module that has
     only excerpts, inside one excerpt) and, where it names a function, class or module-level assignment of
     that module, inside that symbol's span (first line, decorators included, to last line; for a table row
     that names several, from the first one's start to the last one's end).  A named symbol that the module
     does not define is printed as a note for prose (the range is still checked) and is a failure for a table
     row.
  5. "Not checked", by file and line, so that nothing is skipped silently: a table whose line column has
     another heading starting with "Line", or a table with a column of line ranges ("12-30") whose heading
     does not start with "Lines"; a table row whose line cell is not a range, whose cell count differs from
     the header's, or whose line counts cannot be paired with the modules it names; a bare "line" reference
     with no clear module; a backquoted name with ``.py:`` and a digit that is not in the form of rule 4 (d)
     (for example ``settings.py:641,700``), or whose short path matches more than one module.

Prints one line per module, the excerpts, the number of cross-references read per document, the lines read
for rule 4 (d) references into files with no listing, the "not checked" list, the notes, the failures and a summary.  Exits 0 when there is no failure and nothing is "not
checked", 1 otherwise, 2 on a usage error.  A failure or a "not checked" entry is a docs-gap finding to the
Technical Writer (P-9).
Assumes the appendices are Markdown with fenced listings, as AC-7 describes them, and that the modules parse
with this Python's ``ast``.  Raises OSError on an unreadable file and SyntaxError on a module that does not
parse.
"""
import argparse
import ast
import glob
import os
import re
import sys

CHANGED_SSGA = ("ssga/reference_ga.py", "ssga/cpga.py", "ssga/specpga.py")     # T§3.9, T§3.10
FIXED_MODULES = CHANGED_SSGA + ("benchmarks/gatool_matrix.py",)                # T§3.11
DOCS = os.path.join(".devteam", "gatool", "docs")
HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
APPX = re.compile(r"^Appendix\s+([A-Z]{1,3}|\d+)\b")
APPX_ANY = re.compile(r"\bAppendix\s+([A-Z]{1,3}|\d+)\b")
PATH = re.compile(r"`?((?:[\w.-]+/)*[\w.-]+\.py)`?")
FENCE = re.compile(r"^\s*(```|~~~)")
NUMBERED = re.compile(r"^\s*(\d+)(.*)$")
RANGE = r"(\d+)(?:\s*(?:-|–|—|to)\s*(\d+))?"
XREF = re.compile(r"Appendix\s+([A-Z]{1,3}|\d+)\s*,?\s*\(?\s*lines?\s+" + RANGE)
BARE = re.compile(r"\blines?\s+" + RANGE)
NAME = re.compile(r"`([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*)(?:\(\))?`")
CELL_RANGE = re.compile(r"^\s*" + RANGE + r"\s*$")
LINE_HEAD = re.compile(r"^Lines?\b")                     # a table column about source lines
RANGE_HEAD = re.compile(r"^Lines?\s*(?:\((.*)\))?\s*$")   # "Lines" or "Lines (Appendix J)": ranges
COUNT_HEAD = re.compile(r"^Lines at\b")                  # "Lines at 73bf5bc": whole-listing line counts
RANGE_LIKE = re.compile(r"^\s*\d+\s*(?:-|–|—|to)\s*\d+\s*$")
PATH_REF = re.compile(r"`((?:[\w.-]+/)*[\w.-]+\.py):(\d+)(?:(?:-|–)(\d+))?`")   # rule 4 (d): `settings.py:641`
PATH_REF_LOOSE = re.compile(r"`[^`\s]*\.py:\d[^`]*`")      # anything that looks like rule 4 (d), to catch misses


def headings(lines):
    """Headings of one Markdown file outside fenced blocks.

    Args:
        lines: the file's lines.
    Returns:
        list of (index, level, text) tuples, index counted from 0.
    """
    out, fenced = [], False
    for i, ln in enumerate(lines):
        if FENCE.match(ln):
            fenced = not fenced
            continue
        m = HEADING.match(ln)
        if m and not fenced:
            out.append((i, len(m.group(1)), m.group(2)))
    return out


def first_number(block):
    """The number of a block's first line, or None when it is not numbered."""
    m = NUMBERED.match(block[0]) if block else None
    return int(m.group(1)) if m else None


def parse_appendices(lines, src_name):
    """Appendices and sections of one Markdown file.

    Args:
        lines: the file's lines.
        src_name: the file's name, for messages.
    Returns:
        (appendices, sections).  appendices: list of dicts id, where, paths (module paths its own heading
        names).  sections: list of dicts appendix (id or None), module, where, block (list of lines or
        None), first (number of the block's first line or None).
    """
    heads = headings(lines)
    apps, secs = [], []
    cur = None                                      # (id, level) of the appendix that holds the heading
    for n, (i, level, text) in enumerate(heads):
        m = APPX.match(text)
        if m:
            cur = (m.group(1), level)
            apps.append(dict(id=m.group(1), where=f"{src_name}:{i + 1}", paths=PATH.findall(text)))
        elif cur is not None and level <= cur[1]:
            cur = None
        paths = PATH.findall(text)
        if cur is None or len(paths) != 1:
            continue
        end = heads[n + 1][0] if n + 1 < len(heads) else len(lines)
        block = None
        for j in range(i + 1, end):
            if FENCE.match(lines[j]):
                k = j + 1
                while k < end and not FENCE.match(lines[k]):
                    k += 1
                block = lines[j + 1:k]
                break
        if block is not None:
            secs.append(dict(appendix=cur[0], module=paths[0], where=f"{src_name}:{i + 1}", block=block,
                             first=first_number(block)))
    return apps, secs


def check_block(block, source, first):
    """Compare one numbered block with the module's source lines from line ``first`` on.

    Args:
        block: the block's lines.
        source: the module's lines.
        first: the line number the block must start with (1 for a whole listing).
    Returns:
        list of failure texts (empty when every block line equals its file line, numbered from ``first``).
    """
    fails = []
    want = source[first - 1:first - 1 + len(block)]
    if len(want) != len(block):
        fails.append(f"block runs past the file's {len(source)} lines")
    sep = None
    for n, (ln, src) in enumerate(zip(block, want), first):
        m = NUMBERED.match(ln)
        if not m or int(m.group(1)) != n:
            fails.append(f"line {n}: not numbered {n}: {ln[:60]!r}")
            break
        rest = m.group(2)
        if sep is None and src.strip():
            if not rest.endswith(src) or not re.fullmatch(r"\s*[|:]?\s*", rest[:len(rest) - len(src)]):
                fails.append(f"line {n}: text differs: {rest[:60]!r} against {src[:60]!r}")
                break
            sep = rest[:len(rest) - len(src)]
        if sep is not None and rest.rstrip() != (sep + src).rstrip():
            fails.append(f"line {n}: text differs: {rest[:60]!r} against {src[:60]!r}")
            break
        if sep is None and rest.strip():                   # an empty source line before the separator is known
            fails.append(f"line {n}: text where the file's line is empty: {rest[:60]!r}")
            break
    return fails


def spans(source_text):
    """Spans of a module's functions, classes, methods and module-level assignments.

    Args:
        source_text: the module's source.
    Returns:
        dict name -> (first line, last line), decorators included; methods under "Class.method" and, where
        no top-level name has it, under the bare method name.
    Raises:
        SyntaxError: the module does not parse.
    """
    out, methods = {}, {}

    def span(node):
        return (min([d.lineno for d in getattr(node, "decorator_list", [])] + [node.lineno]), node.end_lineno)

    for node in ast.parse(source_text).body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            out[node.name] = span(node)
            if isinstance(node, ast.ClassDef):
                for sub in node.body:
                    if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        out[f"{node.name}.{sub.name}"] = span(sub)
                        methods.setdefault(sub.name, span(sub))
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for t in targets:
                for nm in ([t] if isinstance(t, ast.Name) else getattr(t, "elts", [])):
                    if isinstance(nm, ast.Name):
                        out.setdefault(nm.id, (node.lineno, node.end_lineno))
    for k, v in methods.items():
        out.setdefault(k, v)
    return out


class Docs:
    """The modules, their sections and symbol spans, and the rules that resolve a cross-reference."""

    def __init__(self, root, modules, secs):
        """Args: root: the checkout; modules: module paths; secs: every section of every file."""
        self.root, self.modules, self.secs = root, modules, secs
        self.stems = {}
        for mod in modules:
            # A package name (``gatool.run``) names its re-exported API, not ``__init__.py``'s lines: no stem.
            stem = os.path.splitext(os.path.basename(mod))[0]
            if not stem.startswith("__"):
                self.stems.setdefault(stem, mod)
        self._spans = {}

    def by_name(self, name):
        """Module path for a module name, a file name or a path ending in .py, or None."""
        if name.endswith(".py"):
            hits = [m for m in self.modules if m == name or m.endswith("/" + name)]
            return hits[0] if len(hits) == 1 else None
        return self.stems.get(name)

    def spans_of(self, mod):
        """Symbol spans of a module (cached); {} when the file is missing."""
        if mod not in self._spans:
            p = os.path.join(self.root, mod)
            self._spans[mod] = spans(open(p).read()) if os.path.exists(p) else {}
        return self._spans[mod]

    def symbol(self, mod, name):
        """Span of a backquoted name in a module, or None.  ``runner._seed`` and ``_seed`` both work."""
        parts = name.split(".")
        if self.by_name(parts[0]) == mod and len(parts) > 1:
            parts = parts[1:]
        sp = self.spans_of(mod)
        return sp.get(".".join(parts)) or sp.get(parts[-1])

    def targets(self, mod, appendix=None):
        """Blocks a reference into ``mod`` may land in: its whole listing(s), else its excerpts.

        Returns:
            (kind, list of (first, last) line ranges), kind "listing" or "excerpt" ([] when there is none).
        """
        mine = [s for s in self.secs if s["module"] == mod and s["first"] is not None
                and (appendix is None or s["appendix"] == appendix)]
        whole = [s for s in mine if s["first"] == 1]
        use = whole or mine
        return ("listing" if whole else "excerpt"), [(s["first"], s["first"] + len(s["block"]) - 1) for s in use]

    def resolve(self, where, mod, appendix, a, b, names, strict):
        """Check one reference.

        Args:
            where: text for messages.
            mod: module path.
            appendix: appendix id the reference names, or None.
            a, b: the line range.
            names: backquoted names the reference names (the nearest first for prose).
            strict: True for a table row (every name must be a symbol of the module).
        Returns:
            (failures, notes): lists of texts.
        """
        kind, ranges = self.targets(mod, appendix)
        if not ranges:
            return [f"{where}: no listing of {mod}" + (f" in Appendix {appendix}" if appendix else "")], []
        if not any(lo <= a <= b <= hi for lo, hi in ranges):
            shown = ", ".join(f"{lo} to {hi}" for lo, hi in ranges)
            return [f"{where}: lines {a} to {b} lie outside the {kind} of {mod} ({shown})"], []
        if not names:
            return [], []
        found = [(n, self.symbol(mod, n)) for n in names]
        if strict:
            missing = [n for n, s in found if s is None]
            if missing:
                return [f"{where}: {', '.join(missing)} not defined in {mod}"], []
            lo, hi = min(s[0] for _, s in found), max(s[1] for _, s in found)
        else:
            n, s = found[0]
            if s is None:
                return [], [f"{where}: `{n}` is not a function, class or assignment of {mod}; range checked only"]
            lo, hi = s
        if not lo <= a <= b <= hi:
            return [f"{where}: lines {a} to {b} lie outside {', '.join(names)} (lines {lo} to {hi} of {mod})"], []
        return [], []


def module_of_heading(text, docs, app_modules):
    """Module a heading names: a module path, or an appendix that holds one module.

    Args:
        text: the heading's text.
        docs: the Docs object.
        app_modules: appendix id -> list of module paths with a block in it.
    Returns:
        (module path, appendix id or None), or (None, None) when the heading names neither.
    """
    for p in PATH.findall(text):
        mod = docs.by_name(p)
        if mod:
            return mod, None
    m = APPX_ANY.search(text)
    if m and len(app_modules.get(m.group(1), ())) == 1:
        return app_modules[m.group(1)][0], m.group(1)
    return None, None


def table_kind(header, body):
    """Decide how a Markdown table's line column is read (rule 4 (c) of the module docstring).

    Args:
        header: the header row's cells.
        body: the body rows' cells (separator row left out).
    Returns:
        (kind, column, appendix, reason).  kind is "range" (a "Lines" heading, alone or with a note in
        brackets, from which an appendix id is taken), "count" (a "Lines at <commit>" heading: whole-listing
        line counts), "unread" (a line-range-like column the script cannot read; reason says why) or None (no
        line column).  column is the line column's index or None; appendix the id or None.
    """
    for c, h in enumerate(header):
        if not LINE_HEAD.match(h):
            continue
        m = RANGE_HEAD.match(h)
        if m:
            ap = APPX_ANY.search(m.group(1) or "")
            return "range", c, (ap.group(1) if ap else None), ""
        if COUNT_HEAD.match(h):
            return "count", c, None, ""
        return "unread", c, None, f"line column heading {h!r} is neither 'Lines', 'Lines (...)' nor 'Lines at ...'"
    for c, h in enumerate(header):
        if any(c < len(r) and RANGE_LIKE.match(r[c]) for r in body):
            return "unread", c, None, f"column {h!r} holds line ranges but its heading does not start with 'Lines'"
    return None, None, None, ""


def check_refs(lines, src_name, docs, app_modules):
    """Every cross-reference of one file (rules 4 (a) to (c) of the module docstring).

    Args:
        lines: the file's lines.
        src_name: the file's name, for messages.
        docs: the Docs object.
        app_modules: appendix id -> list of module paths with a block in it.
    Returns:
        (number read, failures, notes, not checked, counts read, lines read): the number of
        cross-references read (prose, table rows and ``path:N`` references), lists of texts, the number of
        line-count table rows checked, and the texts of the lines read for ``path:N`` references into
        files with no listing.
    """
    n, fails, notes, skipped, n_count, read = 0, [], [], [], 0, []
    head_mod, fenced, table = (None, None), False, None
    for i, ln in enumerate(lines, 1):
        where = f"{src_name}:{i}"
        if FENCE.match(ln):
            fenced = not fenced
            continue
        if fenced:
            continue
        h = HEADING.match(ln)
        if h:
            head_mod, table = module_of_heading(h.group(2), docs, app_modules), None
            continue
        if ln.lstrip().startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if table is None:
                # A header row: read the whole table body ahead to decide how its line column is read.
                body = []
                for nxt in lines[i:]:
                    if not nxt.lstrip().startswith("|"):
                        break
                    row = [c.strip() for c in nxt.strip().strip("|").split("|")]
                    if not set("".join(row)) <= set("-: "):
                        body.append(row)
                kind, col, aid0, why = table_kind(cells, body)
                if kind == "unread":
                    skipped.append(f"{where}: table not read: {why}")
                table = dict(kind=kind, col=col, aid=aid0, cells=cells) if kind in ("range", "count") else False
                continue
            if table and not set("".join(cells)) <= set("-: "):
                if len(cells) != len(table["cells"]):
                    skipped.append(f"{where}: table row has {len(cells)} cells, the header {len(table['cells'])}")
                elif table["kind"] == "count":
                    n_count += count_row(where, cells, table, docs, fails, skipped)
                else:
                    hdr = table["cells"]
                    rng = CELL_RANGE.match(cells[table["col"]])
                    if not rng:
                        skipped.append(f"{where}: table row: {cells[table['col']]!r} is not a line range")
                    else:
                        a = int(rng.group(1))
                        b = int(rng.group(2)) if rng.group(2) else a
                        mod, aid = head_mod
                        if "Module" in hdr:
                            mod, aid = docs.by_name(cells[hdr.index("Module")].strip("`")), None
                        aid = table["aid"] or aid
                        col = 1 if "Module" in hdr and hdr.index("Module") == 0 else 0
                        names = NAME.findall(cells[col])
                        n += 1
                        if mod is None:
                            fails.append(f"{where}: table row lines {a} to {b}: no module or appendix above it")
                        else:
                            f, t = docs.resolve(f"{where}: table row {', '.join(names)}", mod, aid, a, b, names,
                                                True)
                            fails += f
                            notes += t
        else:
            table = None
        k, fx, sk, rd = path_refs(ln, where, docs)
        n += k
        fails += fx
        skipped += sk
        read += rd
        explicit = [(m.start(), m.end(), m.group(1), m.group(2), m.group(3)) for m in XREF.finditer(ln)]
        events = list(explicit)
        for m in BARE.finditer(ln):
            if not any(x[0] <= m.start() < x[1] for x in explicit):
                events.append((m.start(), m.end(), None, m.group(1), m.group(2)))
        events.sort(key=lambda x: x[0])
        prev = 0
        for s, e, aid, ga, gb in events:
            a = int(ga)
            b = int(gb) if gb else a
            names = [x for x in NAME.findall(ln[prev:s])][::-1]
            prev = e
            text = f"{where}: " + (f"Appendix {aid}, " if aid else "") + f"lines {a} to {b}"
            mod = None
            if aid is not None:
                mods = app_modules.get(aid, [])
                if not mods:
                    fails.append(f"{text}: no such appendix with a block")
                    n += 1
                    continue
                pick = [m for m in mods if names and docs.symbol(m, names[0])]
                mod = mods[0] if len(mods) == 1 else (pick[0] if len(pick) == 1 else None)
                if mod is None:
                    fails.append(f"{text}: Appendix {aid} holds {len(mods)} modules; the reference names none")
                    n += 1
                    continue
            else:
                prefix = docs.by_name(names[0].split(".")[0]) if names and "." in names[0] else None
                earlier = [x for x in explicit if x[1] <= s]
                if prefix:
                    mod = prefix
                elif earlier and len(app_modules.get(earlier[-1][2], [])) == 1:
                    mod, aid = app_modules[earlier[-1][2]][0], earlier[-1][2]
                elif head_mod[0]:
                    mod, aid = head_mod
                else:
                    skipped.append(f"{text}: no module or appendix named or implied")
                    continue
            n += 1
            f, t = docs.resolve(text, mod, aid, a, b, names[:1], False)
            fails += f
            notes += t
    return n, fails, notes, skipped, n_count, read


def path_refs(ln, where, docs):
    """Read the backquoted ``<path>.py:<n>`` references of one line (rule 4 (d) of the module docstring).

    Args:
        ln: the line's text (outside headings and fenced blocks).
        where: "<file>:<line>" of the line, for messages.
        docs: the Docs object.
    Returns:
        (number read, failures, not checked, lines read): the number of references checked, lists of
        failure and "not checked" texts, and, for each reference into a file with no listing, a text that
        gives the line(s) read at the checkout.
    Assumes a path that is not a module's is relative to the checkout's root.  Raises OSError on an
    unreadable file in the checkout.
    """
    n, fails, skipped, read = 0, [], [], []
    strict = list(PATH_REF.finditer(ln))
    for m in PATH_REF_LOOSE.finditer(ln):
        if not any(s.start() == m.start() and s.end() == m.end() for s in strict):
            skipped.append(f"{where}: {m.group(0)}: not in the form `<path>.py:<n>`")
    for m in strict:
        path, a = m.group(1), int(m.group(2))
        b = int(m.group(3)) if m.group(3) else a
        text = f"{where}: `{path}:{a}" + (f"-{b}`" if b != a else "`")
        hits = [x for x in docs.modules if x == path or x.endswith("/" + path)]
        if len(hits) > 1:
            skipped.append(f"{text}: {path} matches {len(hits)} modules ({', '.join(hits)})")
            continue
        n += 1
        if not 1 <= a <= b:
            fails.append(f"{text}: not a line range")
        elif hits:
            # A listed module: the same range check as a bare reference with a known module, no symbol.
            fails += docs.resolve(text, hits[0], None, a, b, [], False)[0]
        else:
            p = os.path.join(docs.root, path)
            if not os.path.isfile(p):
                fails.append(f"{text}: no such file in the checkout")
                continue
            with open(p) as fh:
                src = fh.read().splitlines()
            if b > len(src):
                fails.append(f"{text}: past the end of {path} ({len(src)} lines)")
            else:
                read += [f"{text}: {path} line {j} ({len(src)} lines): {src[j - 1].strip()[:100]!r}"
                         for j in range(a, b + 1)]
    return n, fails, skipped, read


def count_row(where, cells, table, docs, fails, skipped):
    """Check one row of a "Lines at <commit>" table: each count equals its module's whole listing length.

    Args:
        where: text for messages.
        cells: the row's cells.
        table: the table dict of ``check_refs`` (kind "count").
        docs: the Docs object.
        fails, skipped: lists that this function appends failure and "not checked" texts to.
    Returns:
        1 when the row was checked (pass or fail), 0 when it was put on the "not checked" list.
    Assumes the counts are given in the order the row names the modules ("32 and 6" for two modules).
    """
    hdr = table["cells"]
    src = cells[hdr.index("Module")] if "Module" in hdr else " ".join(cells)
    mods = [docs.by_name(p) for p in PATH.findall(src)]
    counts = [int(x) for x in re.findall(r"\d+", cells[table["col"]])]
    if not mods or None in mods or len(mods) != len(counts):
        skipped.append(f"{where}: line-count row: cannot pair counts {cells[table['col']]!r} with modules {mods}")
        return 0
    for mod, c in zip(mods, counts):
        whole = [s for s in docs.secs if s["module"] == mod and s["first"] == 1]
        if len(whole) != 1 or len(whole[0]["block"]) != c:
            got = len(whole[0]["block"]) if len(whole) == 1 else f"{len(whole)} whole listings"
            fails.append(f"{where}: line count {c} for {mod}; the listing has {got}")
    return 1


def main(argv=None):
    """Parse the arguments and run every check.  Returns the exit code."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("checkout", help="worktree at the docs commit (code and docs)")
    ap.add_argument("--manual", help=f"the programmer's manual (default {DOCS}/general/programmers-manual.md)")
    ap.add_argument("--docs", nargs="*", help="more Markdown files that hold appendices or cross-references "
                    f"(default {DOCS}/appendices/PM-*.md and {DOCS}/general/user-guide.md)")
    ap.add_argument("--module", nargs="*", default=[], help="more module paths that must have a listing")
    a = ap.parse_args(argv)
    root = os.path.abspath(a.checkout)
    manual = a.manual or os.path.join(root, DOCS, "general", "programmers-manual.md")
    docs = a.docs if a.docs is not None else (sorted(glob.glob(os.path.join(root, DOCS, "appendices", "PM-*.md")))
                                              + [os.path.join(root, DOCS, "general", "user-guide.md")])
    if not os.path.exists(manual):
        print(f"error: no manual at {manual}", file=sys.stderr)
        return 2
    files = [manual] + [d for d in docs if os.path.abspath(d) != os.path.abspath(manual)]
    missing = [f for f in files if not os.path.exists(f)]
    if missing:
        print(f"error: no such file: {missing}", file=sys.stderr)
        return 2
    texts = {f: open(f).read().splitlines() for f in files}
    apps, secs, fails = [], [], []
    for f in files:
        x, s = parse_appendices(texts[f], os.path.relpath(f, root))
        apps += x
        secs += s
    seen = {}
    for x in apps:
        if x["id"] in seen:
            fails.append(f"Appendix {x['id']} at {x['where']} and at {seen[x['id']]}: the same id twice")
        seen.setdefault(x["id"], x["where"])
    named = {p for f in files for _, _, t in headings(texts[f]) for p in PATH.findall(t)
             if os.path.isfile(os.path.join(root, p))}
    modules = sorted({os.path.relpath(p, root) for p in glob.glob(os.path.join(root, "gatool", "*.py"))}
                     | set(FIXED_MODULES) | set(a.module) | named | {s["module"] for s in secs})
    print(f"checkout: {root}\nmanual: {manual}\nother files: {docs}\n"
          f"modules: {len(modules)}; appendices: {len(apps)}; sections with a block: {len(secs)}")
    for s in secs:
        if s["first"] is None:
            fails.append(f"{s['module']} ({s['where']}): block not numbered")
            continue
        if s["module"] not in modules or not os.path.isfile(os.path.join(root, s["module"])):
            fails.append(f"{s['module']} ({s['where']}): no such file in the checkout")
            continue
        with open(os.path.join(root, s["module"])) as fh:
            source = fh.read().splitlines()
        bad = check_block(s["block"], source, s["first"])
        if s["first"] == 1 and len(s["block"]) != len(source):
            bad.insert(0, f"{len(s['block'])} listing lines for {len(source)} file lines")
        fails += [f"{s['module']} ({s['where']}): {t}" for t in bad]
        if s["first"] != 1:
            last = s["first"] + len(s["block"]) - 1
            print(f"  excerpt {s['module']} lines {s['first']} to {last} (Appendix {s['appendix']}, {s['where']}): "
                  + ("equals the file" if not bad else "FAIL"))
    for mod in modules:
        whole = [s for s in secs if s["module"] == mod and s["first"] == 1]
        n_ex = sum(1 for s in secs if s["module"] == mod and s["first"] not in (None, 1))
        if len(whole) != 1:
            fails.append(f"{mod}: {len(whole)} whole listings (" + ", ".join(s["where"] for s in whole) + ")"
                         + (f"; {n_ex} excerpt(s), which are not listings" if n_ex else ""))
            print(f"  {mod:30s} FAIL ({len(whole)} whole listings, {n_ex} excerpt(s))")
            continue
        print(f"  {mod:30s} Appendix {whole[0]['appendix']:3s} {len(whole[0]['block']):5d} lines  "
              + ("FAIL" if any(f.startswith(f"{mod} (") for f in fails) else "OK"))
    app_modules = {}
    for s in secs:
        if s["module"] not in app_modules.setdefault(s["appendix"], []):
            app_modules[s["appendix"]].append(s["module"])
    d = Docs(root, modules, secs)
    n_x, n_c, notes, skipped, per_doc, read = 0, 0, [], [], [], []
    for f in files:
        n, fx, nt, sk, nc, rd = check_refs(texts[f], os.path.relpath(f, root), d, app_modules)
        n_x += n
        n_c += nc
        fails += fx
        notes += nt
        skipped += sk
        read += rd
        per_doc.append((os.path.relpath(f, root), n, nc))
    print("cross-references read, per document:")
    for name, n, nc in per_doc:
        print(f"  {name}: {n}" + (f" (and {nc} line-count rows)" if nc else ""))
    print(f"cross-references read: {n_x}; line-count rows checked: {n_c}; not checked: {len(skipped)}")
    for t in read:
        print("READ", t)          # rule 4 (d): a file with no listing, the line printed for the record
    for t in skipped:
        print("NOT CHECKED", t)
    for t in notes:
        print("NOTE", t)
    for t in fails:
        print("FAIL", t)
    print(f"failures: {len(fails)}; not checked: {len(skipped)}")
    return 0 if not fails and not skipped else 1


if __name__ == "__main__":
    sys.exit(main())
