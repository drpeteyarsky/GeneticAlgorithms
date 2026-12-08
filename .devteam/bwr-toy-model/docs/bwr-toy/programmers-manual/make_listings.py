"""Write the source appendices (listings) of the programmer's manual, and its symbol table, from the tag 2.0.0.

Run from anywhere:
    python3 docs/bwr-toy/programmers-manual/make_listings.py [--repo PATH] [--check]

What it does:
    1. Checks that the tag ``2.0.0`` exists in the repository and points at the commit dbafa59 (TAG, COMMIT);
       it stops otherwise.
    2. Reads each module of ``toybwr`` with ``git show 2.0.0:toybwr/<file>``, never from the working tree,
       and checks its SHA-256 against FILE_SHA256.
    3. Derives the split of ``model.py`` with ``ast`` (the rule below) and stops if it differs from APPENDICES.
    4. Writes one Markdown file per appendix to ``appendices/appendix-<letter>-<name>.md``: a header (the path,
       the tag and commit, the full SHA-256, the range and the total line count, the exactness sentence) and
       the listing in one code block fenced with four backticks, each line written as f"{n:>{w}}  {line}",
       where n is the real line number and w the digit count of the file's last line number.
    5. Writes ``appendices/symbol-table.md``: every class, function, method, module-level constant, ``ToyBWR``
       attribute and result key, with its kind, appendix, anchor line and full range, and the citation to paste.

The output depends only on the tag, so a second run is byte-identical to the first.  With --check nothing
is written: the script compares what it would write with the files on disk and exits 1 if any differ.

The split rule: Appendix B starts at the first line of the comment block right before ``class ToyBWR``, with
at most one blank line between the block and the class; Appendix A ends on the line before.

Errors: exits with a message (SystemExit) if the tag is missing or elsewhere, a file's hash or the split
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

TAG = "2.0.0"
COMMIT = "dbafa5964614b95a5d227829987c99d0d2407fb8"

# SHA-256 of each module at the tag (git show 2.0.0:toybwr/<file>)
FILE_SHA256 = {
    "model.py": "70d0b28cf546132fa367368c10370dee286cea1e5ca94ee53c33ee0a66dd0f4e",
    "checks.py": "3277555d40d2f4c0b7fd28cc83df219d501efbdddf38e43dfb6dbe4674bad4fc",
    "version.py": "e97019f15a62d4aaef75d7f33a92fc05a1403c200b08aff73ace72327db288d4",
    "cli.py": "e5c30b043d6fb294ebc72d20300942a6104fcc0c15be756e65c42251392ee36d",
    "__init__.py": "a0e59fa481f8b86a50aace530b0635979520512220007cd591d5c4324a5c2c90",
    "__main__.py": "7be559b8d49076f66297526f8b53672a5d5e1e489fb9cccb1f360c35b1a5921f",
}

# (letter, file, first line, last line, file-name part, what the part holds: only for a split file)
APPENDICES = [
    ("A", "model.py", 1, 327, "model-functions",
     "The module text, the data paths, the physics functions and the solver seam."),
    ("B", "model.py", 328, 974, "model-toybwr", "The class `ToyBWR`, from the banner comment before it to the end of the file."),
    ("C", "checks.py", 1, 804, "checks", None),
    ("D", "version.py", 1, 67, "version", None),
    ("E", "cli.py", 1, 90, "cli", None),
    ("F", "__init__.py", 1, 30, "init", None),
    ("G", "__main__.py", 1, 6, "main", None),
]

EXACT = ("This listing is exact for version 2.0.0.  It is generated from the tag by `make_listings.py` and is "
         "regenerated for any later version; do not edit it by hand.")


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
        die("this folder is not in a git repository; pass --repo with a clone that has the tag " + TAG)
    return p.stdout.strip()


def read_tag(repo):
    """Check the tag, then return {file: bytes} of every module at the tag, each checked against FILE_SHA256."""
    p = subprocess.run(["git", "-C", repo, "rev-parse", "--verify", "-q", "refs/tags/%s^{commit}" % TAG],
                       capture_output=True, text=True)
    if p.returncode or not p.stdout.strip():
        die("the tag %s is missing in %s" % (TAG, repo))
    if p.stdout.strip() != COMMIT:
        die("the tag %s points at %s, not at %s" % (TAG, p.stdout.strip(), COMMIT))
    src = {}
    for f, want in FILE_SHA256.items():
        b = git(repo, "show", "%s:toybwr/%s" % (TAG, f))
        got = hashlib.sha256(b).hexdigest()
        if got != want:
            die("toybwr/%s at %s has SHA-256 %s, expected %s" % (f, TAG, got, want))
        if not b.endswith(b"\n") or b"\t" in b or b"\r" in b or b"````" in b:
            die("toybwr/%s: the listing format assumes a final newline, no tab, no CR and no four-backtick run" % f)
        b.decode("ascii")  # every line is ASCII at the tag; a UnicodeDecodeError stops the run
        src[f] = b
    return src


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
    out += ["- Tag `%s`, commit `%s` (`%s`)." % (TAG, COMMIT[:7], COMMIT),
            "- SHA-256 of the whole file `toybwr/%s` at the tag: `%s`." % (f, FILE_SHA256[f]),
            "- Lines %d to %d of %d." % (a, b, n),
            "",
            EXACT,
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
                         start=start, end=end, note=note))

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

    # result keys: the keyword lines of the dict(...) that _cycle and _finish_diagnostics return
    for meth in cls.body:
        if isinstance(meth, ast.FunctionDef) and meth.name in ("_cycle", "_finish_diagnostics"):
            for s in ast.walk(meth):
                if (isinstance(s, ast.Return) and isinstance(s.value, ast.Call)
                        and isinstance(s.value.func, ast.Name) and s.value.func.id == "dict"):
                    for kw in s.value.keywords:
                        add("model.py", kw.arg, "result key", kw.lineno, s.lineno, s.end_lineno,
                            "returned by `ToyBWR.%s`" % meth.name)

    order = {L: i for i, (L, *_rest) in enumerate(APPENDICES)}
    rows.sort(key=lambda r: (order[r["appendix"]], r["anchor"], r["start"], r["symbol"]))
    return rows


def citation(r):
    """Return the citation of a symbol row in the form of PROGMAN v2 section 6."""
    if r["start"] == r["end"]:
        return "`%s` (Appendix %s, line %d)" % (r["symbol"], r["appendix"], r["start"])
    return "`%s` (Appendix %s, lines %d–%d)" % (r["symbol"], r["appendix"], r["start"], r["end"])


def render_table(rows):
    """Return the Markdown text of the symbol table."""
    out = ["# Symbol table of the source appendices",
           "",
           "Generated by `make_listings.py` from the tag `%s` (`%s`); do not edit by hand.  `check_citations.py` "
           "reads the anchors from this table.  The anchor is the line a citation's range must contain: the `def` "
           "or `class` line, the top-level assignment, the first line in `ToyBWR` that assigns `self.<name>`, or "
           "the line that puts a key into the result dictionary.  The range is the whole definition (from the "
           "first decorator, if any, to the last line); a narrower range that still contains the anchor is "
           "allowed.  Copy the citation from the last column." % (TAG, COMMIT[:7]),
           "",
           "| Symbol | Kind | File | Appendix | Anchor | Range | Note | Citation |",
           "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append("| `%s` | %s | `toybwr/%s` | %s | %d | %d–%d | %s | %s |"
                   % (r["symbol"], r["kind"], r["file"], r["appendix"], r["anchor"], r["start"], r["end"],
                      r["note"], citation(r)))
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
    ap.add_argument("--repo", help="a clone with the tag %s (default: the repository of this script)" % TAG)
    ap.add_argument("--check", action="store_true", help="write nothing; exit 1 if a file on disk differs")
    args = ap.parse_args(argv)
    repo = args.repo or default_repo()
    src = read_tag(repo)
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
            print("differs from the tag: " + os.path.relpath(p, HERE))
        print("make_listings --check: %d files, %d differ" % (len(outs), len(bad)))
        return 1 if bad else 0
    os.makedirs(OUT_DIR, exist_ok=True)
    for p, text in sorted(outs.items()):
        with open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        print("wrote " + os.path.relpath(p, HERE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
