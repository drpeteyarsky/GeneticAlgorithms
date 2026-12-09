"""Check the citations of the programmer's manual against its source appendices and their symbol table.

Run from anywhere:
    python3 docs/bwr-toy/programmers-manual/check_citations.py [MANUAL.md]

Citation forms (PROGMAN v2.1 sections 6.1 and 6.3), each with an en dash:
    "`symbol` (Appendix X, lines a–b)"        or "`symbol` (Appendix X, line a)"
    "`symbol:step` (Appendix X, lines c–d)"   a step of a function or method

The script reads ``appendices/symbol-table.md`` and the listings ``appendices/appendix-*.md`` that
``make_listings.py`` writes from its pinned commit (``COMMIT``), then:
    1. checks every step row of the table: its anchor text occurs exactly once in the enclosing symbol's range of
       the listing, on the row's anchor line; c <= anchor <= d; and c–d lies inside the symbol's range.  Each
       result-key row must name a step row and carry that step's range.
    2. checks every citation in the manual (the body and every table).  A citation fails if:
       - its form is wrong ("lines" with one number, "line" with a range, a hyphen instead of the en dash, text
         that looks like a citation but does not parse, or a cell of a table column headed "Appendix, lines"
         that holds anything but citations);
       - the appendix letter does not exist, a > b, or a or b lies outside that appendix's lines;
       - the symbol is not in the table for that appendix, or is a result key (a key cites its step);
       - the range does not contain the symbol's anchor line;
       - the range is not the symbol's range in the table (for a step, the step's range) or a sub-range of it.
         This holds for every kind of symbol (function, method, class, constant and step), so a citation
         that a line shift has moved off its symbol's ends fails even when it still holds the anchor line.
    3. reports a bare line reference ("lines c–d" or "line c" outside a citation; "lines 1 to 327" in prose is
       not one) in the manual as a failure (fenced code blocks and the titles of the appendices themselves are exempt).
    4. lists the names of the index of public names (Section 20) that no passing citation names.  In a table
       of result keys (first header cell "Key"), each key must have its step cited in its own row.

Exit status: 0 if nothing fails and every Section 20 name is cited; 1 if anything fails; 2 if nothing fails but
some Section 20 name is uncited.  The script reads no git data: run ``make_listings.py --check`` to confirm that
the listings and the symbol table are those of the pinned commit.
"""
import glob
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_listings as ml  # noqa: E402  (the appendix table and the symbol spellings)

MANUAL = os.path.join(HERE, "bwr-toy-programmers-manual.md")

CITE = re.compile(r"`([^`\n]+)`\s*\(Appendix\s+([A-Z]),\s*(lines?)\s+(\d+)(?:\s*([–\-—])\s*(\d+))?\)")
LOOSE = re.compile(r"\(Appendix\s+[A-Z],\s*line")
BARE = re.compile(r"\blines\s+\d+\s*[–\-—]\s*\d+|\bline\s+\d+\b")
TITLE = re.compile(r"Appendix ([A-G])\. `toybwr/[^`]+`, lines (\d+)–(\d+)")
COLUMNS = ["name", "kind", "parent", "file", "appendix", "anchor", "range", "text", "note", "citation"]


def split_row(line):
    """Return the cells of one Markdown table row, splitting on pipes that are not escaped."""
    cells = re.split(r"(?<!\\)\|", line.strip())[1:-1]
    return [c.strip().replace("\\|", "|") for c in cells]


def unquote(cell):
    """Return the text of a cell that is one code span, else the cell."""
    m = re.fullmatch(r"`([^`]*)`", cell)
    return m.group(1) if m else cell


def read_table(path):
    """Return the rows of the symbol table as dicts (see COLUMNS), with the spellings each name accepts."""
    rows = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if not line.startswith("| `"):
                continue
            c = dict(zip(COLUMNS, split_row(line)))
            a, b = c["range"].split("–")
            f = unquote(c["file"])[len("toybwr/"):]
            r = dict(symbol=unquote(c["name"]), kind=c["kind"], parent=unquote(c["parent"]), file=f,
                     appendix=c["appendix"], anchor=int(c["anchor"]), start=int(a), end=int(b),
                     text=unquote(c["text"]))
            r["names"] = ({r["symbol"], "toybwr." + r["symbol"]} if r["kind"] == "step"
                          else ml.aliases(f, r["symbol"], r["kind"]))
            rows.append(r)
    if not rows:
        raise SystemExit("check_citations: no rows in %s; run make_listings.py" % path)
    return rows


def read_listings():
    """Return {file: {line number: source text}} from the appendix files (prefix of PROGMAN v2 5.4 removed)."""
    total = {}
    for _, f, _, b, _, _ in ml.APPENDICES:
        total[f] = max(total.get(f, 0), b)
    out = {}
    for p in sorted(glob.glob(os.path.join(ml.OUT_DIR, "appendix-?-*.md"))):
        with open(p, encoding="utf-8") as fh:
            text = fh.read()
        f = re.search(r"^# Appendix [A-Z]\. `toybwr/([^`]+)`", text, flags=re.M).group(1)
        w = len(str(total[f]))
        body = text.split("````{.listing}\n", 1)[1].split("\n````\n", 1)[0].split("\n")
        d = out.setdefault(f, {})
        for line in body:
            d[int(line[:w])] = line[w + 2:]
    return out


def check_table(table, listing):
    """Return the failures of the step rows and result-key rows of the table."""
    fails = []
    by = {r["symbol"]: r for r in table if r["kind"] != "result key"}
    for r in table:
        if r["kind"] == "step":
            p = by.get(r["parent"])
            what = "table: step `%s`" % r["symbol"]
            if p is None or p["kind"] == "step":
                fails.append(what + ": its symbol `%s` is not a row" % r["parent"])
                continue
            src = listing.get(r["file"], {})
            hits = [n for n in range(p["start"], p["end"] + 1) if src.get(n, "").strip() == r["text"]]
            if len(hits) != 1:
                fails.append(what + ": the anchor text occurs %d times in lines %d–%d of `%s`"
                             % (len(hits), p["start"], p["end"], r["parent"]))
                continue
            if hits[0] != r["anchor"]:
                fails.append(what + ": the anchor text is on line %d, the table says %d" % (hits[0], r["anchor"]))
            if not r["start"] <= hits[0] <= r["end"]:
                fails.append(what + ": lines %d–%d do not hold the anchor (line %d)" % (r["start"], r["end"], hits[0]))
            if not p["start"] <= r["start"] <= r["end"] <= p["end"]:
                fails.append(what + ": lines %d–%d are not inside `%s` (lines %d–%d)"
                             % (r["start"], r["end"], r["parent"], p["start"], p["end"]))
        elif r["kind"] == "result key":
            s = by.get(r["parent"])
            if s is None or s["kind"] != "step" or (s["start"], s["end"], s["anchor"]) != (r["start"], r["end"], r["anchor"]):
                fails.append("table: result key `%s` does not carry the range of a step row (`%s`)"
                             % (r["symbol"], r["parent"]))
    return fails


def line_of(text, pos):
    """Return the 1-based line number of character position pos."""
    return text.count("\n", 0, pos) + 1


def fenced_spans(text):
    """Return the (start, end) character spans of the fenced code blocks of text."""
    spans, start, pos = [], None, 0
    for line in text.split("\n"):
        if line.startswith("```"):
            if start is None:
                start = pos
            else:
                spans.append((start, pos + len(line)))
                start = None
        pos += len(line) + 1
    return spans


def section20(text):
    """Return [(name, header, line number, row text)] for the backticked names in the first column of Section 20."""
    m = re.search(r"^# 20\..*$", text, flags=re.M)
    if not m:
        return []
    end = re.search(r"^# ", text[m.end():], flags=re.M)
    body = text[m.end(): m.end() + end.start()] if end else text[m.end():]
    base = line_of(text, m.end())
    out, header = [], None
    for i, line in enumerate(body.split("\n")):
        if not line.startswith("|"):
            header = None
            continue
        cells = split_row(line)
        if header is None:
            header = cells[0].lower()
            continue
        if set(cells[0]) <= set("-: "):
            continue
        for name in re.findall(r"`([^`]+)`", cells[0]):
            out.append((name, header, base + i, line))
    return out


def check(manual, table):
    """Return (failures, key-citation failures, uncited, number of citations) for the manual."""
    with open(manual, encoding="utf-8") as fh:
        text = fh.read()
    span = {letter: (a, b) for letter, _, a, b, _, _ in ml.APPENDICES}
    fails, keyfails, cited, n = [], [], set(), 0
    for m in CITE.finditer(text):
        n += 1
        sym, letter, word, a, dash, b = m.groups()
        a = int(a)
        b = int(b) if b else a
        where = "line %d: %s" % (line_of(text, m.start()), m.group(0))
        bad = len(fails)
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
        keys = [r for r in cands if r["kind"] == "result key"]
        cands = [r for r in cands if r["kind"] != "result key"]
        if keys and not cands:
            k = keys[0]
            keyfails.append(where + ": a result key is not cited itself; cite its step: %s"
                            % ml.citation(dict(k, symbol=k["parent"])))
            continue
        if not cands:
            other = sorted({"%s (Appendix %s)" % (r["symbol"], r["appendix"]) for r in table
                            if r["kind"] != "result key" and (sym in r["names"]
                                                             or sym.split(".")[-1] == r["symbol"].split(".")[-1])})
            fails.append(where + ": `%s` is not in the symbol table for Appendix %s%s"
                         % (sym, letter, "; the table has " + ", ".join(other) if other else ""))
            continue
        hit = [r for r in cands if a <= r["anchor"] <= b]
        if not hit:
            fails.append(where + ": the range does not contain the anchor line of `%s` (%s)"
                         % (sym, ", ".join("line %d" % r["anchor"] for r in cands)))
            continue
        for r in hit:
            # Every kind, not only steps: a range that holds the anchor but runs past the symbol's ends
            # (a whole-method citation left behind by a line shift) must fail too.
            if not r["start"] <= a <= b <= r["end"]:
                fails.append(where + ": a citation of %s `%s` must be its lines %d–%d or a sub-range of them"
                             % ("step" if r["kind"] == "step" else "the symbol", r["symbol"], r["start"], r["end"]))
        if len(fails) == bad:
            cited.update((r["symbol"], r["kind"]) for r in hit)
    good = [(m.start(), m.end()) for m in CITE.finditer(text)]
    for m in LOOSE.finditer(text):
        if not any(s <= m.start() < e for s, e in good):
            fails.append("line %d: '%s…' looks like a citation but is not in the form "
                         "`symbol` (Appendix X, lines a–b)" % (line_of(text, m.start()), text[m.start():m.start() + 40]))
    # bare line references: every line number must sit in a checkable citation
    exempt = good + fenced_spans(text)
    exempt += [(m.start(), m.end()) for m in TITLE.finditer(text)
               if (m.group(1), int(m.group(2)), int(m.group(3))) in {(L, a, b) for L, _, a, b, _, _ in ml.APPENDICES}]
    for m in BARE.finditer(text):
        if not any(s <= m.start() < e for s, e in exempt):
            fails.append("line %d: '%s' is a line reference outside a citation; write it as "
                         "`symbol:step` (Appendix X, lines c–d)" % (line_of(text, m.start()), m.group(0)))
    # an "Appendix, lines" table column holds only full citations
    col = None
    for i, line in enumerate(text.split("\n")):
        if not line.startswith("|"):
            col = None
            continue
        cells = split_row(line)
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
    for name, header, line, row in section20(text):
        first = header.split()[0] if header else ""
        if first == "key":
            want = [r for r in table if r["kind"] == "result key" and r["symbol"] == name]
            if not want:
                fails.append("line %d: Section 20 names the key `%s`, which is not in the symbol table" % (line, name))
                continue
            step = want[0]["parent"]
            row_cites = {cm.group(1) for cm in CITE.finditer(row)}
            if not (row_cites & {step, "toybwr." + step}) or (step, "step") not in cited:
                uncited.append("line %d: `%s` (its row must cite %s)"
                               % (line, name, ml.citation(dict(want[0], symbol=step))))
            continue
        if first in ("method", "attribute"):
            want = [r for r in table if r["kind"] == first and r["symbol"] in ("ToyBWR." + name, name)]
        else:
            want = [r for r in table if name in r["names"] and r["kind"] in ("class", "function", "constant")
                    and r["appendix"] != "F"] or [r for r in table if name in r["names"] and r["kind"] != "result key"]
        if not want:
            fails.append("line %d: Section 20 names `%s`, which is not in the symbol table" % (line, name))
        elif not any((r["symbol"], r["kind"]) in cited for r in want):
            uncited.append("line %d: `%s` (%s)" % (line, name, ", ".join(ml.citation(r) for r in want)))
    return fails, keyfails, uncited, n


def main(argv=None):
    """Check the manual named in argv (default: the programmer's manual); return the exit status."""
    argv = sys.argv[1:] if argv is None else argv
    manual = argv[0] if argv else MANUAL
    table = read_table(ml.TABLE)
    tfails = check_table(table, read_listings())
    fails, keyfails, uncited, n = check(manual, table)
    for f in tfails + fails:
        print("FAIL " + f)
    for f in keyfails:
        print("FAIL (result key) " + f)
    for u in uncited:
        print("UNCITED " + u)
    nstep = sum(r["kind"] == "step" for r in table)
    print("check_citations: %d step rows, %d table failures; %d citations, %d failures (%d of them result-key "
          "citations), %d uncited Section 20 names"
          % (nstep, len(tfails), n, len(fails) + len(keyfails), len(keyfails), len(uncited)))
    return 1 if (tfails or fails or keyfails) else (2 if uncited else 0)


if __name__ == "__main__":
    sys.exit(main())
