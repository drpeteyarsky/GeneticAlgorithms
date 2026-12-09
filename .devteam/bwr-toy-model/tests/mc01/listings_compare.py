r"""MC-6d: compare the programmer's manual's line-numbered listings with the files of a checkout.

For each appendix A to G, reads the source path from the title line (`# Appendix X. \`path\``), the
stated SHA-256, and the stated line range ('Lines a to b of n') and the numbered lines inside the ````{.listing} fence; compares them line by line with
the file in the checkout, and the stated SHA-256 with the file's SHA-256. Also counts B-13.x ids in
the manual's main text (MC-6d's former second clause, kept for the record).

Usage: python -I listings_compare.py <manual folder> <checkout root>
Returns exit 0 when every listing matches its file and every stated SHA-256 is equal, else 1.
Assumes the appendix format written by make_listings.py (number, two spaces, source line).
"""
import hashlib
import pathlib
import re
import sys


def check(appendix, root):
    """Return (source path, line count, mismatches, sha_equal) for one appendix file."""
    text = appendix.read_text(encoding="utf-8")
    src = re.search(r"^# Appendix [A-Z]\. `([^`]+)`", text, re.M).group(1)
    sha = re.search(r"SHA-256 of the whole file `[^`]+` at the commit: `([0-9a-f]{64})`", text).group(1)
    body = text.split("````{.listing}\n", 1)[1].split("\n````", 1)[0].split("\n")
    raw = (root / src).read_bytes()
    lines = raw.decode("utf-8").split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    a, b, n = map(int, re.search(r"^- Lines (\d+) to (\d+) of (\d+)\.", text, re.M).groups())
    width = len(str(n))  # numbers are padded to the width of the file's line count
    bad = int(n != len(lines))  # the stated total must equal the file's line count
    for k, i in enumerate(range(a, b + 1)):
        want = f"{i:>{width}}  {lines[i - 1]}".rstrip()
        got = body[k].rstrip() if k < len(body) else None
        bad += got != want
    bad += max(0, len(body) - (b - a + 1))
    return f"{src} {a}-{b}", b - a + 1, bad, hashlib.sha256(raw).hexdigest() == sha


def main():
    """Run the compare and print one line per appendix."""
    man, root = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    ok = True
    for app in sorted((man / "appendices").glob("appendix-[a-g]-*.md")):
        src, n, bad, same = check(app, root)
        ok &= bad == 0 and same
        print(f"{app.name} {src} lines {n} mismatch {bad} sha {'equal' if same else 'DIFFERENT'}")
    main_text = (man / "bwr-toy-programmers-manual.md").read_text(encoding="utf-8")
    print("B-13.x ids in the main text:", len(re.findall(r"B-13\.[0-9]+", main_text)))
    print("RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
