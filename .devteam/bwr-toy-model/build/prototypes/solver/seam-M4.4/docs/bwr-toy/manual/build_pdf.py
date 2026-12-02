"""Build bwr-toy-manual.pdf from bwr-toy-manual.md.  Run from anywhere:
    python docs/bwr-toy/manual/build_pdf.py
Needs pandoc, and Node.js with Playwright (Chromium) and KaTeX (npm install katex).  Set KATEX_DIR to
KaTeX's dist folder if Node cannot resolve it.  Pandoc turns the Markdown into HTML, KaTeX typesets
the equations, and Chromium prints the HTML to PDF.  Two spaces after a full stop in the
source are kept in the PDF as a no-break space plus a space."""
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


def katex_dir():
    """Return KaTeX's dist folder: $KATEX_DIR, or where Node resolves the katex package."""
    if os.environ.get("KATEX_DIR"):
        return os.environ["KATEX_DIR"]
    pkg = subprocess.run(["node", "-p", "require.resolve('katex/package.json')"], capture_output=True,
                         text=True, check=True, cwd=HERE).stdout.strip()
    return os.path.join(os.path.dirname(pkg), "dist")


def main():
    """Write the HTML next to the source, then print it to PDF with Chromium."""
    with open(SRC, encoding="utf-8") as f:
        md = keep_two_spaces(f.read())
    with tempfile.NamedTemporaryFile("w", suffix=".md", dir=HERE, delete=False, encoding="utf-8") as t:
        t.write(md)
        tmp = t.name
    html = os.path.join(HERE, "bwr-toy-manual.html")
    try:
        subprocess.run(["pandoc", tmp, "-s", "--katex=file://" + katex_dir().rstrip("/") + "/",
                        "--toc", "--toc-depth=2", "--css", "manual.css", "-o", html], check=True, cwd=HERE)
    finally:
        os.remove(tmp)
    foot = ('<div style="font-size:8px;width:100%;text-align:center;color:#666;font-family:sans-serif">'
            'Toy BWR Core-Loading Model &middot; <span class="pageNumber"></span> of <span class="totalPages"></span></div>')
    js = """
const { chromium } = require('playwright');
(async () => {
  const [html, out, foot] = process.argv.slice(1);
  const b = await chromium.launch();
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
    subprocess.run(["node", "-e", js, html, OUT, foot], check=True)
    os.remove(html)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
