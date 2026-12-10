"""C-5 at M5: check the programmer's manual's source-listing appendices against the code (TEST-PLAN-001 v5,
Section 8 C-5; procedure P-9).  Read only.

Usage:
    python3 tests/gatool/check_listings.py <checkout> [--manual PATH] [--docs PATH ...] [--module PATH ...]

<checkout> is the worktree at the docs commit: the listings are compared with the code of that same checkout.

What it checks (AC-7, B-4.11: one appendix per module, with line numbers, cross-referenced by appendix and
line range):
  1. The modules: every ``gatool/*.py``, the three ``ssga`` modules the tool changed (T§3.9 and T§3.10:
     ``ssga/reference_ga.py``, ``ssga/cpga.py``, ``ssga/specpga.py``), any ``--module`` given, and any other
     ``.py`` path that an appendix heading of the manual names.
  2. Appendices.  An appendix is a Markdown heading (any level) whose text starts with "Appendix <id>"
     (<id> a letter group or a number) and names one module path ending in ``.py`` (in backquotes or plain).
     Its listing is the first fenced code block after the heading.  Every module must have exactly one
     appendix, and no two appendices may name the same id.
  3. Listings.  Each listing line is "<number><separator><source line>", the numbers running 1, 2, 3, ... with
     no gap; the separator (spaces, "|" or ":" with spaces) is taken from the first non-empty source line and
     must be the same on every line, so the text after it is compared exactly; the listing has exactly as many
     lines as the file at <checkout>.  Trailing spaces are ignored.
  4. Cross-references.  In the manual and every ``--docs`` file, each "Appendix <id>, line(s) <a> to/-/–
     <b>" (or "line <a>") must name an appendix that exists and a range 1 <= a <= b <= the listing's length.
     Where the nearest backquoted name before the reference on the same line is a Python name (for example
     ``run_seed`` or ``CPGenome.report``), its last part must appear in the listing's lines a to b.

Prints one line per check and a summary, and exits 0 when there are no failures, 1 otherwise, 2 on a usage
error.  A failure is a docs-gap finding to the Technical Writer (P-9).
Assumes the appendices are Markdown with fenced listings, as AC-7 describes them; the default manual is
``docs/general/programmers-manual.md`` of <checkout> (test plan C-4), and the default ``--docs`` set is every
``docs/general/*.md`` file whose name contains "appendix" or "listing".  Raises OSError on an unreadable file.
"""
import argparse
import glob
import os
import re
import sys

CHANGED_SSGA = ("ssga/reference_ga.py", "ssga/cpga.py", "ssga/specpga.py")     # T§3.9, T§3.10
HEAD = re.compile(r"^#{1,6}\s+Appendix\s+([A-Z]{1,3}|\d+)\b(.*)$")
PATH = re.compile(r"`?((?:[\w.-]+/)*[\w.-]+\.py)`?")
FENCE = re.compile(r"^\s*(```|~~~)")
NUMBERED = re.compile(r"^\s*(\d+)(.*)$")
XREF = re.compile(r"Appendix\s+([A-Z]{1,3}|\d+)\s*,?\s*(?:\(|)\s*lines?\s+(\d+)(?:\s*(?:-|–|—|to)\s*(\d+))?")
NAME = re.compile(r"`([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*)(?:\(\))?`")


def appendices(lines, src_name):
    """Appendices of one Markdown file.

    Args:
        lines: the file's lines.
        src_name: the file's name, for messages.
    Returns:
        list of dicts: id, module (path or None), where (file:line), listing (list of lines or None).
    """
    out = []
    for i, ln in enumerate(lines):
        m = HEAD.match(ln)
        if not m:
            continue
        paths = PATH.findall(m.group(2))
        listing, j = None, i + 1
        while j < len(lines) and not HEAD.match(lines[j]):
            if FENCE.match(lines[j]):
                k = j + 1
                while k < len(lines) and not FENCE.match(lines[k]):
                    k += 1
                listing = lines[j + 1:k]
                break
            j += 1
        out.append(dict(id=m.group(1), module=paths[0] if len(paths) == 1 else None, paths=paths,
                        where=f"{src_name}:{i + 1}", listing=listing))
    return out


def check_listing(listing, source):
    """Compare one numbered listing with the module's source lines.

    Returns:
        list of failure texts (empty when the listing equals the file line for line, numbered from 1).
    """
    fails = []
    if len(listing) != len(source):
        fails.append(f"{len(listing)} listing lines for {len(source)} file lines")
    sep = None
    for n, (ln, src) in enumerate(zip(listing, source), 1):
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
        if sep is not None and (rest.rstrip() != (sep + src).rstrip()):
            fails.append(f"line {n}: text differs: {rest[:60]!r} against {src[:60]!r}")
            break
        if sep is None and rest.strip():                   # an empty source line before the separator is known
            fails.append(f"line {n}: text where the file's line is empty: {rest[:60]!r}")
            break
    return fails


def check_xrefs(lines, src_name, by_id):
    """Every cross-reference of one file.  Returns (number checked, list of failure texts)."""
    n, fails = 0, []
    for i, ln in enumerate(lines, 1):
        for m in XREF.finditer(ln):
            n += 1
            aid, a = m.group(1), int(m.group(2))
            b = int(m.group(3)) if m.group(3) else a
            where = f"{src_name}:{i}: Appendix {aid}, lines {a} to {b}"
            ap = by_id.get(aid)
            if ap is None or ap["listing"] is None:
                fails.append(f"{where}: no such appendix with a listing")
                continue
            size = len(ap["listing"])
            if not 1 <= a <= b <= size:
                fails.append(f"{where}: outside the listing (1 to {size})")
                continue
            names = NAME.findall(ln[:m.start()])
            if names and not names[-1].endswith(".py"):
                sym = names[-1].split(".")[-1]
                body = "\n".join(ap["listing"][a - 1:b])
                if not re.search(rf"\b{re.escape(sym)}\b", body):
                    fails.append(f"{where}: `{names[-1]}` is not in that range")
    return n, fails


def main(argv=None):
    """Parse the arguments and run every check.  Returns the exit code."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("checkout", help="worktree at the docs commit (code and docs)")
    ap.add_argument("--manual", help="the programmer's manual (default docs/general/programmers-manual.md)")
    ap.add_argument("--docs", nargs="*", help="more Markdown files that hold appendices or cross-references")
    ap.add_argument("--module", nargs="*", default=[], help="more module paths that must have an appendix")
    a = ap.parse_args(argv)
    root = os.path.abspath(a.checkout)
    manual = a.manual or os.path.join(root, "docs", "general", "programmers-manual.md")
    docs = a.docs if a.docs is not None else sorted(
        p for p in glob.glob(os.path.join(root, "docs", "general", "*.md"))
        if re.search(r"appendix|listing", os.path.basename(p), re.I) and os.path.abspath(p) != os.path.abspath(manual))
    if not os.path.exists(manual):
        print(f"error: no manual at {manual}", file=sys.stderr)
        return 2
    files = [manual] + [d for d in docs if os.path.abspath(d) != os.path.abspath(manual)]
    texts = {f: open(f).read().splitlines() for f in files}
    aps = [x for f in files for x in appendices(texts[f], os.path.relpath(f, root))]
    fails = []
    by_id = {}
    for x in aps:
        if x["id"] in by_id:
            fails.append(f"Appendix {x['id']} at {x['where']} and at {by_id[x['id']]['where']}: the same id twice")
        by_id.setdefault(x["id"], x)
        if x["module"] is None:
            fails.append(f"Appendix {x['id']} at {x['where']}: names {len(x['paths'])} module paths, not one")
    modules = sorted({os.path.relpath(p, root) for p in glob.glob(os.path.join(root, "gatool", "*.py"))}
                     | set(CHANGED_SSGA) | set(a.module) | {x["module"] for x in aps if x["module"]})
    print(f"checkout: {root}\nmanual: {manual}\nother files: {docs}\nmodules: {len(modules)}; appendices: {len(aps)}")
    for mod in modules:
        mine = [x for x in aps if x["module"] == mod]
        if len(mine) != 1:
            fails.append(f"{mod}: {len(mine)} appendices (" + ", ".join(x["where"] for x in mine) + ")")
            print(f"  {mod:28s} FAIL ({len(mine)} appendices)")
            continue
        x = mine[0]
        if not os.path.exists(os.path.join(root, mod)):
            fails.append(f"{mod} (Appendix {x['id']}): no such file in the checkout")
            continue
        if x["listing"] is None:
            fails.append(f"{mod} (Appendix {x['id']}): no fenced listing")
            continue
        with open(os.path.join(root, mod)) as f:
            source = f.read().splitlines()
        lf = check_listing(x["listing"], source)
        fails += [f"{mod} (Appendix {x['id']}): {t}" for t in lf]
        print(f"  {mod:28s} Appendix {x['id']:3s} {len(x['listing']):5d} lines  {'OK' if not lf else 'FAIL'}")
    n_x = 0
    for f in files:
        n, fx = check_xrefs(texts[f], os.path.relpath(f, root), by_id)
        n_x += n
        fails += fx
    print(f"cross-references checked: {n_x}")
    for t in fails:
        print("FAIL", t)
    print(f"failures: {len(fails)}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
