"""Build bwr-toy-manual.pdf from bwr-toy-manual.md.  Run from anywhere:
    python docs/bwr-toy/manual/build_pdf.py
Needs pandoc, and Node.js with Playwright and KaTeX (npm install katex).  Set KATEX_DIR to
KaTeX's dist folder if Node cannot resolve it.  Pandoc turns the Markdown into HTML, KaTeX typesets
the equations, and Chromium prints the HTML to PDF.  Two spaces after a full stop in the
source are kept in the PDF as a no-break space plus a space.

Which browser prints the PDF:
    PDF_CHROME_EXECUTABLE   path of a Chrome or Chromium executable; used if set.
    PDF_CHROME_CHANNEL      a Playwright browser channel, for example "chrome" (an installed Google
                            Chrome); used if set and PDF_CHROME_EXECUTABLE is not.
    Neither set: Playwright's own Chromium (install it with `npx playwright install chromium`); if
    that is not installed, the build falls back to the channel "chrome" and says so.

The programmer's manual reuses build() through docs/bwr-toy/programmers-manual/build_pdf.py.

Errors: subprocess.CalledProcessError if pandoc, Node or the browser fails.
Assumptions: the table layout of the PDF comes from manual.css (long tables break between rows, and
the header row repeats on each page) and from weight_columns (column widths of dense tables)."""
import os
import re
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "bwr-toy-manual.md")
CSS = os.path.join(HERE, "manual.css")
OUT = os.path.join(HERE, "bwr-toy-manual.pdf")


def keep_two_spaces(md):
    """Replace the two spaces after a sentence end with a no-break space plus a space (prose lines only)."""
    out, fence = [], False
    for line in md.split("\n"):
        if line.startswith("```"):
            fence = not fence
        if not fence and not line.startswith("|"):
            line = re.sub(r"([.?!)])  (?=\S)", "\\1\u00a0 ", line)
        out.append(line)
    return "\n".join(out)


DENSE_CELL = 150      # a table gets text-weighted column widths if any cell holds more characters than this
WIDTH_POWER = 0.6     # widths grow as (mean characters per cell) ** WIDTH_POWER: long-text columns get more room


def _cell_texts(row_html):
    """Return the plain text of each cell (th or td) of one table row of pandoc's HTML."""
    cells = re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", row_html, flags=re.S)
    return [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", c)).strip() for c in cells]


def weight_columns(html):
    """Give each dense table of pandoc's HTML column widths weighted by how much text each column holds.

    Without widths, Chromium's automatic table layout gives a long-text column (for example "Reasoning"
    in the provenance tables of section 5) about as much room as a one-word column, so its rows grow
    very tall and leave half-empty pages.  For every table that has a cell longer than DENSE_CELL
    characters, this adds a <colgroup> whose widths are proportional to the mean characters per cell
    of each column, raised to WIDTH_POWER.  The browser still widens a column to fit its longest word.

    Parameters:
        html: the HTML that pandoc wrote (with --columns set so that it gave no widths itself).
    Returns:
        The HTML with a <colgroup> in each dense table; other tables are unchanged.
    Assumptions: pandoc writes one <tr> per row and no nested tables; a table that already has a
    <colgroup> is left as it is.
    """
    def one(m):
        """Add the colgroup to one <table> element, if it is dense and has none."""
        t = m.group(0)
        if "<colgroup" in t:
            return t
        rows = [_cell_texts(r) for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, flags=re.S)]
        n = max((len(r) for r in rows), default=0)
        if n < 2 or not any(len(c) > DENSE_CELL for r in rows for c in r):
            return t
        body = [r for r in rows[1:] if len(r) == n] or rows
        mean = [sum(len(r[j]) for r in body) / len(body) for j in range(n)]
        w = [max(m_, 1.0) ** WIDTH_POWER for m_ in mean]
        cols = "".join(f'<col style="width: {100 * x / sum(w):.1f}%" />' for x in w)
        at = min(i for i in (t.find("<thead"), t.find("<tbody")) if i >= 0)
        return t[:at] + "<colgroup>" + cols + "</colgroup>\n" + t[at:]
    return re.sub(r"<table\b.*?</table>", one, html, flags=re.S)


def katex_dir():
    """Return KaTeX's dist folder: $KATEX_DIR, or where Node resolves the katex package."""
    if os.environ.get("KATEX_DIR"):
        return os.environ["KATEX_DIR"]
    pkg = subprocess.run(["node", "-p", "require.resolve('katex/package.json')"], capture_output=True,
                         text=True, check=True, cwd=HERE).stdout.strip()
    return os.path.join(os.path.dirname(pkg), "dist")


FOOTER_TITLE = "Toy BWR Core-Loading Model"


def build(md, out, workdir=HERE, css=("manual.css",), footer_title=FOOTER_TITLE, html_filter=None, keep_html=False):
    """Print Markdown text to a PDF.  The programmer's manual reuses this through its own build_pdf.py.

    Parameters:
        md: the Markdown text (two spaces after a full stop are kept, see keep_two_spaces).
        out: path of the PDF to write.
        workdir: the folder that relative links in md (figures) and in css resolve against; the temporary
            Markdown and the HTML (named after out) are written there.
        css: stylesheet links, relative to workdir.
        footer_title: the text before the page number in the footer.
        html_filter: None, or a function that takes pandoc's HTML (after weight_columns) and returns it changed.
        keep_html: True leaves the HTML next to the PDF (for checks); False removes it.
    """
    md = keep_two_spaces(md)
    with tempfile.NamedTemporaryFile("w", suffix=".md", dir=workdir, delete=False, encoding="utf-8") as t:
        t.write(md)
        tmp = t.name
    html = os.path.join(workdir, os.path.splitext(os.path.basename(out))[0] + ".html")
    try:
        # --columns: a pipe table with a source line longer than this gets fixed column widths from its
        # dash counts (equal widths for "|---|---|"), which squeezes long-text columns; set it above any
        # line length so that no table gets fixed widths and the browser sizes columns by their content.
        args = ["pandoc", tmp, "-s", "--katex=file://" + katex_dir().rstrip("/") + "/",
                "--columns=100000", "--toc", "--toc-depth=2"]
        for c in css:
            args += ["--css", c]
        subprocess.run(args + ["-o", html], check=True, cwd=workdir)
    finally:
        os.remove(tmp)
    with open(html, encoding="utf-8") as f:
        page = weight_columns(f.read())
    if html_filter is not None:
        page = html_filter(page)
    with open(html, "w", encoding="utf-8") as f:
        f.write(page)
    foot = ('<div style="font-size:8px;width:100%;text-align:center;color:#666;font-family:sans-serif">'
            + footer_title + ' &middot; <span class="pageNumber"></span> of <span class="totalPages"></span></div>')
    js = """
const { chromium } = require('playwright');
(async () => {
  const [html, out, foot] = process.argv.slice(1);
  // Browser choice: see the module docstring (PDF_CHROME_EXECUTABLE, PDF_CHROME_CHANNEL)
  const exe = process.env.PDF_CHROME_EXECUTABLE, channel = process.env.PDF_CHROME_CHANNEL;
  let b;
  if (exe) {
    b = await chromium.launch({ executablePath: exe });
  } else if (channel) {
    b = await chromium.launch({ channel });
  } else {
    try {
      b = await chromium.launch();
    } catch (e) {
      // Playwright's own Chromium is not installed: use an installed Google Chrome instead
      console.error('Playwright Chromium not available; using the installed Google Chrome (channel "chrome")');
      b = await chromium.launch({ channel: 'chrome' });
    }
  }
  const p = await b.newPage();
  await p.goto('file://' + html, { waitUntil: 'networkidle' });
  await p.waitForFunction(() => document.querySelectorAll('.math').length === document.querySelectorAll('.math .katex').length);
  await p.pdf({ path: out, format: 'Letter', printBackground: true, displayHeaderFooter: true,
                headerTemplate: '<div></div>', footerTemplate: foot,
                margin: { top: '0.8in', bottom: '0.8in', left: '0.9in', right: '0.9in' } });
  await b.close();
})();
"""
    # Playwright for Node (require('playwright') resolves globally in the build environment)
    subprocess.run(["node", "-e", js, html, out, foot], check=True)
    if not keep_html:
        os.remove(html)
    print("wrote", out)


def main():
    """Build bwr-toy-manual.pdf from bwr-toy-manual.md."""
    with open(SRC, encoding="utf-8") as f:
        build(f.read(), OUT)


if __name__ == "__main__":
    main()
