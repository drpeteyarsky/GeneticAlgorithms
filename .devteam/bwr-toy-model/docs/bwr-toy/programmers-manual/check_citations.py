"""Check the citations of the programmer's manual against its source appendices.

Run from anywhere:
    python3 docs/bwr-toy/programmers-manual/check_citations.py [MANUAL.md]

A citation has the form "`symbol` (Appendix X, lines a–b)", with an en dash, or "`symbol` (Appendix X, line a)".
The script reads every citation in the manual (the body and every table), and the symbol table
``appendices/symbol-table.md`` that ``make_listings.py`` writes from the tag.  A citation fails if:
    - its form is wrong ("lines" with one number, "line" with a range, a hyphen instead of the en dash, or
      text that looks like a citation but does not parse; a cell of a table column headed "Appendix, lines"
      that holds anything but citations);
    - the appendix letter does not exist;
    - a > b, or a or b lies outside that appendix's lines;
    - the symbol is not in the symbol table for that appendix (the table gives the spellings each symbol accepts);
    - the range does not contain the symbol's anchor line.
It also lists every name of the index of public names (Section 20) that no passing citation names.

Exit status: 0 if no citation fails and every Section 20 name is cited; 1 if any citation fails; 2 if
none fails but some Section 20 name is uncited.  The script reads no git data: run ``make_listings.py --check``
to confirm that the listings and the symbol table are those of the tag.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_listings as ml  # noqa: E402  (the appendix table and the symbol spellings)

MANUAL = os.path.join(HERE, "bwr-toy-programmers-manual.md")

CITE = re.compile(r"`([^`\n]+)`\s*\(Appendix\s+([A-Z]),\s*(lines?)\s+(\d+)(?:\s*([–\-—])\s*(\d+))?\)")
LOOSE = re.compile(r"\(Appendix\s+[A-Z],\s*line")
ROW = re.compile(r"^\| `([^`]+)` \| ([^|]+?) \| `toybwr/([^`]+)` \| ([A-Z]) \| (\d+) \| (\d+)–(\d+) \|")

# Section 20 tables: the first header cell says what kind of name the rows hold
HEADER_KINDS = {"name": None, "method": {"method"}, "attribute": {"attribute"}, "key": {"result key"}}


def read_table(path):
    """Return the symbol rows of the symbol table: dicts with symbol, kind, file, appendix, anchor, start, end."""
    rows = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            m = ROW.match(line)
            if m:
                s, kind, f, letter, anchor, a, b = m.groups()
                rows.append(dict(symbol=s, kind=kind.strip(), file=f, appendix=letter, anchor=int(anchor),
                                 start=int(a), end=int(b), names=ml.aliases(f, s, kind.strip())))
    if not rows:
        raise SystemExit("check_citations: no rows in %s; run make_listings.py" % path)
    return rows


def line_of(text, pos):
    """Return the 1-based line number of character position pos."""
    return text.count("\n", 0, pos) + 1


def section20(text):
    """Return [(name, header kind, line)] for every backticked name in the first column of Section 20's tables."""
    m = re.search(r"^# 20\..*$", text, flags=re.M)
    if not m:
        return []
    end = re.search(r"^# ", text[m.end():], flags=re.M)
    body = text[m.end(): m.end() + end.start()] if end else text[m.end():]
    base = line_of(text, m.end())
    out, header = [], None
    lines = body.split("\n")
    for i, line in enumerate(lines):
        if not line.startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            header = cells[0].lower()
            continue
        if set(cells[0]) <= set("-: "):
            continue
        for name in re.findall(r"`([^`]+)`", cells[0]):
            out.append((name, header, base + i))
    return out


def check(manual, table):
    """Return (failures, uncited, n_citations) for the manual's text and the symbol rows."""
    with open(manual, encoding="utf-8") as fh:
        text = fh.read()
    span = {letter: (a, b) for letter, _, a, b, _, _ in ml.APPENDICES}
    fails, cited, n = [], set(), 0
    for m in CITE.finditer(text):
        n += 1
        sym, letter, word, a, dash, b = m.groups()
        a = int(a)
        b = int(b) if b else a
        where = "line %d: %s" % (line_of(text, m.start()), m.group(0))
        if dash and word == "line":
            fails.append(where + ": a range is written 'lines a–b'")
        if not dash and word == "lines":
            fails.append(where + ": a single line is written 'line a'")
        if dash and dash != "–":
            fails.append(where + ": use the en dash (–) between a and b")
        if letter not in span:
            fails.append(where + ": there is no Appendix %s (the listings are A to %s)" % (letter, ml.APPENDICES[-1][0]))
            continue
        lo, hi = span[letter]
        if a > b:
            fails.append(where + ": a > b")
        if not (lo <= a <= hi and lo <= b <= hi):
            fails.append(where + ": Appendix %s holds lines %d–%d" % (letter, lo, hi))
        cands = [r for r in table if r["appendix"] == letter and sym in r["names"]]
        if not cands:
            other = sorted({"%s (Appendix %s)" % (r["symbol"], r["appendix"]) for r in table
                            if sym in r["names"] or sym.split(".")[-1] == r["symbol"].split(".")[-1]})
            fails.append(where + ": `%s` is not in the symbol table for Appendix %s%s"
                         % (sym, letter, "; the table has " + ", ".join(other) if other else ""))
            continue
        hit = [r for r in cands if a <= r["anchor"] <= b]
        if not hit:
            fails.append(where + ": the range does not contain the anchor line of `%s` (%s)"
                         % (sym, ", ".join("line %d" % r["anchor"] for r in cands)))
            continue
        cited.update((r["symbol"], r["kind"]) for r in hit)
    # text that looks like a citation but did not parse
    good = [(m.start(), m.end()) for m in CITE.finditer(text)]
    for m in LOOSE.finditer(text):
        if not any(s <= m.start() < e for s, e in good):
            fails.append("line %d: '%s…' looks like a citation but is not in the form "
                         "`symbol` (Appendix X, lines a–b)" % (line_of(text, m.start()), text[m.start():m.start() + 40]))
    # an "Appendix, lines" table column holds only full citations
    col, lines = None, text.split("\n")
    for i, line in enumerate(lines):
        if not line.startswith("|"):
            col = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if col is None:
            col = next((j for j, c in enumerate(cells) if c.lower().startswith("appendix, line")), -1)
            continue
        if col < 0 or set("".join(cells)) <= set("-: ") or col >= len(cells):
            continue
        rest = CITE.sub("", cells[col]).strip(" ;,—–-")
        if not CITE.search(cells[col]) or re.search(r"\d", rest):
            fails.append("line %d: the 'Appendix, lines' cell '%s' must hold only citations in the form "
                         "`symbol` (Appendix X, lines a–b)" % (i + 1, cells[col][:60]))
    uncited = []
    for name, header, line in section20(text):
        kinds = HEADER_KINDS.get(header.split()[0] if header else "", None)
        if header and header.split()[0] in ("method", "attribute"):
            want = [r for r in table if r["kind"] in kinds and r["symbol"] in ("ToyBWR." + name, name)]
        elif kinds:
            want = [r for r in table if r["kind"] in kinds and name in r["names"]]
        else:
            want = [r for r in table if name in r["names"] and r["kind"] in ("class", "function", "constant")
                    and r["appendix"] != "F"] or [r for r in table if name in r["names"]]
        if not want:
            fails.append("line %d: Section 20 names `%s`, which is not in the symbol table" % (line, name))
        elif not any((r["symbol"], r["kind"]) in cited for r in want):
            uncited.append("line %d: `%s` (%s)" % (line, name, ", ".join(citation_hint(r) for r in want)))
    return fails, uncited, n


def citation_hint(r):
    """Return the citation of a symbol row, to paste."""
    return ml.citation(r)


def main(argv=None):
    """Check the manual named in argv (default: the programmer's manual); return the exit status."""
    argv = sys.argv[1:] if argv is None else argv
    manual = argv[0] if argv else MANUAL
    table = read_table(ml.TABLE)
    fails, uncited, n = check(manual, table)
    for f in fails:
        print("FAIL " + f)
    for u in uncited:
        print("UNCITED " + u)
    print("check_citations: %d citations, %d failures, %d uncited Section 20 names" % (n, len(fails), len(uncited)))
    return 1 if fails else (2 if uncited else 0)


if __name__ == "__main__":
    sys.exit(main())
