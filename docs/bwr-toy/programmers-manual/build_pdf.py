"""Build bwr-toy-programmers-manual.pdf from the programmer's manual and its source appendices.  Run from anywhere:
    python3 docs/bwr-toy/programmers-manual/build_pdf.py
Needs what the user manual's build needs (pandoc, Node.js with Playwright and KaTeX; KATEX_DIR and the browser
variables work the same way): this script imports ``build`` from ``docs/bwr-toy/manual/build_pdf.py`` and
uses the user manual's stylesheet, so the two PDFs share one build.

The source is ``bwr-toy-programmers-manual.md`` followed by ``appendices/appendix-<letter>-*.md`` in letter
order (written by ``make_listings.py``; run it first if the tag's listings are not there).

Links: a link to an appendix file becomes a link to that appendix in the PDF (see source()); the build stops if
any link to a .md file is left.  Table 3 (the equation and method map) is set smaller than the other tables.

The listings: each code block of class ``listing`` is set in DejaVu Sans Mono at LISTING_PT, with its line
numbers right-aligned and dimmed.  A source line longer than LISTING_COLS characters (with its number) is
wrapped by this script, not by the browser: the rest goes on the next printed line, which carries the mark
CONT in place of a line number.  No character is dropped, and the browser never wraps or clips a listing line
(LISTING_COLS is set below the width of the text block at LISTING_PT).

Errors: subprocess.CalledProcessError if pandoc, Node or the browser fails; SystemExit if an appendix is missing.
"""
import glob
import html as htmlmod
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "bwr-toy-programmers-manual.md")
APPX = os.path.join(HERE, "appendices")
OUT = os.path.join(HERE, "bwr-toy-programmers-manual.pdf")
MANUAL_BUILD = os.path.join(HERE, "..", "manual", "build_pdf.py")

LISTING_PT = 7.2     # font size of the listings
LISTING_COLS = 104   # printed characters per listing line, number included: the text block holds about 108
CONT = "↪"      # continuation mark, in the number column of a wrapped line's later parts

CSS = """<style>
pre.listing { font-size: %.1fpt; line-height: 1.3; white-space: pre; overflow: visible; page-break-inside: auto;
              padding: 4pt 6pt; }
pre.listing code { font-size: inherit; }
pre.listing .ln { color: #777; }
pre.listing .cont { color: #c0392b; }
table.map-table { font-size: 7.5pt; }
table.map-table code { font-size: 7pt; }
</style>
""" % LISTING_PT


def load_manual_build():
    """Import the user manual's build_pdf.py as a module."""
    spec = importlib.util.spec_from_file_location("manual_build_pdf", MANUAL_BUILD)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def wrap_line(line, cols=LISTING_COLS):
    """Return the printed parts of one listing line "<number>  <source>" as (number column, text) pairs.

    The first part keeps the number; later parts get CONT, right-aligned in the number column.  A part ends at
    the last space within the line's width if that keeps at least 60% of the width, else at the width.
    Joining the texts gives the source line back exactly."""
    m = re.match(r"^( *\d+)(  )?(.*)$", line)
    num, gap, src = m.group(1), m.group(2) or "", m.group(3)
    w = len(num)
    room = cols - w - 2
    parts = []
    while True:
        if len(src) <= room:
            parts.append(src)
            break
        cut = src.rfind(" ", 0, room) + 1
        if cut < 0.6 * room:
            cut = room
        parts.append(src[:cut])
        src = src[cut:]
    out = [(num + gap, parts[0])]
    out += [(" " * (w - 1) + CONT + "  ", p) for p in parts[1:]]
    assert "".join(p for _, p in out) == m.group(3)
    return out


SMALL_TABLE = "Table 3."   # the equation and method map: set smaller (class map-table), no other table changes


def small_table(page, label):
    """Add class map-table to the one table whose caption starts with label; stop if there is not exactly one."""
    hits = []

    def one(m):
        """Mark one table if its caption carries the label."""
        t = m.group(0)
        cap = re.search(r"<caption>(.*?)</caption>", t, flags=re.S)
        if cap and re.sub(r"<[^>]+>", "", cap.group(1)).strip().startswith(label):
            hits.append(1)
            return re.sub(r"^<table\b", '<table class="map-table"', t) if 'class="' not in t[:t.index(">")] else \
                re.sub(r'^(<table\b[^>]*class=")', r"\1map-table ", t)
        return t
    page = re.sub(r"<table\b.*?</table>", one, page, flags=re.S)
    if len(hits) != 1:
        raise SystemExit("build_pdf: expected one table captioned %r, found %d" % (label, len(hits)))
    return page


def listing_html(page):
    """Rewrite each listing block of pandoc's HTML with dimmed numbers and the wrapping of wrap_line."""
    def one(m):
        """Rewrite one <pre class="listing"> block."""
        lines = htmlmod.unescape(m.group(2)).split("\n")
        rows = []
        for line in lines:
            for numcol, text in wrap_line(line):
                cls = "cont" if CONT in numcol else "ln"
                rows.append('<span class="%s">%s</span>%s' % (cls, htmlmod.escape(numcol), htmlmod.escape(text)))
        return m.group(1) + "\n".join(rows) + "</code></pre>"
    page, n = re.subn(r'(<pre class="listing"><code>)(.*?)</code></pre>', one, page, flags=re.S)
    if n == 0:
        raise SystemExit("build_pdf: no listing block found in the HTML")
    page = small_table(page, SMALL_TABLE)
    dead = sorted(set(re.findall(r'href="([^"#]*\.md(?:#[^"]*)?)"', page)))
    if dead:
        raise SystemExit("build_pdf: links to Markdown files left in the HTML: " + ", ".join(dead))
    return page.replace("</head>", CSS + "</head>", 1)


def source():
    """Return the Markdown of the manual followed by the appendices in letter order.

    Links to an appendix file ("appendices/appendix-<letter>-<name>.md") become links to that appendix's heading in
    the PDF ("#listing-<letter>"), and each appendix heading gets that id; the files on disk are not changed."""
    files = sorted(glob.glob(os.path.join(APPX, "appendix-?-*.md")))
    if [os.path.basename(f)[9] for f in files] != list("abcdefg"):
        raise SystemExit("build_pdf: expected appendices a to g in %s; run make_listings.py" % APPX)
    parts = []
    for f in [SRC] + files:
        with open(f, encoding="utf-8") as fh:
            text = fh.read().rstrip("\n") + "\n"
        if f != SRC:
            letter = os.path.basename(f)[9]
            head, rest = text.split("\n", 1)
            if not head.startswith("# Appendix "):
                raise SystemExit("build_pdf: %s does not start with its heading" % f)
            text = head + " {#listing-%s}\n" % letter + rest
        parts.append(text)
    md = "\n".join(parts)
    return re.sub(r"\]\((?:\./)?appendices/appendix-([a-g])-[^)#\s]*\.md\)", r"](#listing-\1)", md)


def main(argv=None):
    """Build the PDF; --keep-html leaves the HTML next to it for checks."""
    argv = sys.argv[1:] if argv is None else argv
    mb = load_manual_build()
    mb.build(source(), OUT, workdir=HERE, css=("../manual/manual.css",),
             footer_title="Toy BWR Core-Loading Model: Programmer's Manual", html_filter=listing_html,
             keep_html="--keep-html" in argv)


if __name__ == "__main__":
    main()
