#!/usr/bin/env python3
"""Generate the source-listing appendices A to K of the gatool programmer's manual, and check its line references.

What it does:
    For each appendix of the manual's appendix table, the script runs ``git show <commit>:<path> | cat -n``
    in the repository, exactly as the manual says, and writes the numbered listing to one Markdown file in
    this folder (``PM-A.md`` to ``PM-K.md``).  Each file states its commit (full hash) and its module.  No
    listing is typed by hand.  Appendix J holds excerpts of ``ssga/``: one excerpt per row of the manual's
    Section 5 table, cut from the same ``cat -n`` output, so every line keeps its number in the whole module.
    The excerpt ranges are found by parsing the module at the commit (``ast``), not typed.

    With ``--check``, the script also checks the manual's cross-references against the code at the commit:
    every function table of Sections 3 and 5 (each row's range must equal the span of the names it lists,
    from the first name's first line, decorators included, to the last name's last line), and every
    appendix, line, and ``file.py:N`` reference in the text, which it prints with the first and last line it
    points at, for a reader to confirm.  The table check is automatic; the text check is a printed review list.

Usage (from anywhere inside the repository):
    python3 make_listings.py                 # write PM-A.md to PM-K.md
    python3 make_listings.py --check         # write them, then check the manual's references
    python3 make_listings.py --commit 73bf5bc --manual ../general/programmers-manual.md --check

Parameters (command-line options):
    --commit: the commit to list (default 73bf5bc, the M4.5 commit).
    --repo: the repository root (default: ``git rev-parse --show-toplevel`` from this folder).
    --manual: the programmer's manual to check (default ``../general/programmers-manual.md``).
    --check: also check the manual's references.

Returns:
    Exit code 0 when the listings are written and (with ``--check``) every table range matches; 1 when a
    table range does not match; 2 when git cannot show a file.

Raises:
    subprocess.CalledProcessError: git or cat fails (reported as exit code 2).

Assumptions:
    git and cat are on the path; the commit exists in the repository; the manual's function tables keep their
    form (a module heading ``### 3.n `path` ``, rows ``| `name`, `name` | a–b | ... |``; Section 5 has a module
    column).  Python 3.8 or later (``ast`` end line numbers).
"""
import argparse
import ast
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# The manual's appendix table: letter -> (title, [paths]).  Appendix J is built from SSGA_EXCERPTS instead.
APPENDICES = {
    "A": ("`gatool/__init__.py` and `gatool/__main__.py`", ["gatool/__init__.py", "gatool/__main__.py"]),
    "B": ("`gatool/cli.py`", ["gatool/cli.py"]),
    "C": ("`gatool/settings.py`", ["gatool/settings.py"]),
    "D": ("`gatool/fuel.py`", ["gatool/fuel.py"]),
    "E": ("`gatool/fom.py`", ["gatool/fom.py"]),
    "F": ("`gatool/genomes.py`", ["gatool/genomes.py"]),
    "G": ("`gatool/loop.py`", ["gatool/loop.py"]),
    "H": ("`gatool/runner.py`", ["gatool/runner.py"]),
    "I": ("`gatool/compare.py`", ["gatool/compare.py"]),
    "J": ("`ssga/` changes: `reference_ga.py`, `cpga.py`, `specpga.py` (excerpts)", []),
    "K": ("`benchmarks/gatool_matrix.py`", ["benchmarks/gatool_matrix.py"]),
}

# Appendix J: the rows of the manual's Section 5 table, as (module, first name, last name).  The line range of
# each excerpt is computed from the module at the commit.
SSGA_EXCERPTS = [
    ("ssga/reference_ga.py", "Layout", "Layout"),
    ("ssga/reference_ga.py", "fixed_batch_map", "fixed_batch_map"),
    ("ssga/reference_ga.py", "mutate", "mutate"),
    ("ssga/cpga.py", "CLayout", "CLayout"),
    ("ssga/cpga.py", "_scaled", "snap_design"),
    ("ssga/cpga.py", "Genome", "Genome"),
    ("ssga/cpga.py", "fresh_draw", "random_genome"),
    ("ssga/cpga.py", "decode", "express"),
    ("ssga/cpga.py", "mutable_parts", "mutate_never_silent"),
    ("ssga/cpga.py", "evaluate_population", "Evaluator"),
    ("ssga/specpga.py", "check_schedule", "debut_genome"),
]

# Appendix letter of each module, for the text-reference check.
LETTER_OF = {p: k for k, (_, ps) in APPENDICES.items() for p in ps}
DASH = "–"


def git_show(repo, commit, path):
    """Return the text of ``path`` at ``commit``.

    Args:
        repo: repository root.
        commit: commit id.
        path: path relative to the root.

    Returns:
        The file's text.

    Raises:
        subprocess.CalledProcessError: git cannot show the file.
    """
    return subprocess.run(["git", "-C", repo, "show", f"{commit}:{path}"], capture_output=True, text=True,
                          check=True).stdout


def numbered(repo, commit, path):
    """Return ``git show <commit>:<path> | cat -n`` as one string, the listing command the manual names.

    Args:
        repo: repository root.
        commit: commit id.
        path: path relative to the root.

    Returns:
        The numbered listing (``cat -n`` form: the number right-aligned in 6 columns, a tab, the line).

    Raises:
        subprocess.CalledProcessError: git or cat fails.
    """
    show = subprocess.Popen(["git", "-C", repo, "show", f"{commit}:{path}"], stdout=subprocess.PIPE)
    out = subprocess.run(["cat", "-n"], stdin=show.stdout, capture_output=True, text=True, check=True).stdout
    show.stdout.close()
    if show.wait() != 0:
        raise subprocess.CalledProcessError(show.returncode, ["git", "show", f"{commit}:{path}"])
    return out


def spans(source):
    """Map each top-level name of a module to its (first, last) line.

    Args:
        source: the module's text.

    Returns:
        dict name -> (first line, last line), 1-based.  A function or class starts at its first decorator;
        a constant is an assignment at module level.  Methods are listed as ``Class.method``.
    """
    out = {}

    def walk(nodes, prefix):
        for n in nodes:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                first = min([d.lineno for d in n.decorator_list] + [n.lineno])
                out[prefix + n.name] = (first, n.end_lineno)
                if isinstance(n, ast.ClassDef):
                    walk(n.body, prefix + n.name + ".")
            elif not prefix and isinstance(n, (ast.Assign, ast.AnnAssign)):
                targets = n.targets if isinstance(n, ast.Assign) else [n.target]
                for t in targets:
                    if isinstance(t, ast.Name):
                        out[t.id] = (n.lineno, n.end_lineno)

    walk(ast.parse(source).body, "")
    return out


def fence(text):
    """Return a Markdown code fence longer than any run of backticks in ``text``."""
    longest = max((len(m) for m in re.findall(r"`+", text)), default=0)
    return "`" * max(3, longest + 1)


def header(letter, title, commit_full, paths, note):
    """Return the front matter and opening text of one appendix file."""
    return (f"---\nid: DOCS-GEN-002-APP-{letter}\ntype: docs\nauthor_role: technical-writer\nmilestone: M5.4\n"
            f"version: 1\nstatus: draft\nowner: team\ninputs: [gatool at {commit_full[:7]} (the M4.5 commit), "
            f"docs/appendices/make_listings.py]\nvisible_to: [team-lead, technical-writer, liaison, engineer, "
            f"qa-reviewer, test-engineer, release-manager]\n---\n"
            f"# Appendix {letter}: {title}\n\n"
            f"Source listing of the gatool programmer's manual (`docs/general/programmers-manual.md`).\n\n"
            f"- **Commit:** {commit_full[:7]} (`{commit_full}`), the M4.5 commit.\n"
            f"- **Module:** {', '.join(f'`{p}`' for p in paths)}.\n"
            f"- **Generated by** `docs/appendices/make_listings.py` with `git show {commit_full[:7]}:<path> | cat -n`; "
            f"not typed by hand.  Run the script again to regenerate this file.\n"
            f"{note}\n")


def write_listings(repo, commit):
    """Write PM-A.md to PM-K.md in this folder.

    Args:
        repo: repository root.
        commit: commit id.

    Returns:
        dict path -> number of lines, for every listed module (Appendix J's modules included).

    Raises:
        subprocess.CalledProcessError: git or cat fails.
    """
    full = subprocess.run(["git", "-C", repo, "rev-parse", commit], capture_output=True, text=True,
                          check=True).stdout.strip()
    counts = {}
    for letter, (title, paths) in APPENDICES.items():
        if letter == "J":
            continue
        parts = []
        for p in paths:
            body = numbered(repo, commit, p)
            counts[p] = body.count("\n")
            f = fence(body)
            parts.append(f"## `{p}` ({counts[p]} lines)\n\n{f}text\n{body}{f}\n")
        note = "- **Line numbers** are those of the module at this commit; the manual's line ranges refer to them.\n"
        with open(os.path.join(HERE, f"PM-{letter}.md"), "w") as fh:
            fh.write(header(letter, title, full, paths, note) + "\n" + "\n".join(parts))

    # Appendix J: excerpts of ssga/, cut from the full numbered listing so that line numbers are the module's.
    parts, mods = [], []
    for path, first, last in SSGA_EXCERPTS:
        src = git_show(repo, commit, path)
        sp = spans(src)
        a, b = sp[first][0], sp[last][1]
        lines = numbered(repo, commit, path).splitlines(keepends=True)
        counts[path] = len(lines)
        if path not in mods:
            mods.append(path)
        body = "".join(lines[a - 1:b])
        names = f"`{first}`" if first == last else f"`{first}` to `{last}`"
        f = fence(body)
        parts.append(f"## `{path}`: {names}, lines {a}{DASH}{b}\n\n{f}text\n{body}{f}\n")
    note = ("- **Excerpts:** one per row of the manual's Section 5 table, each with its lines' numbers in the whole "
            "module (" + "; ".join(f"`{m}` {counts[m]} lines" for m in mods) + ").  The ranges are found by "
            "parsing each module at this commit.  `ssga/` is unchanged between 3bee2b0 (M4.3b) and this commit.  "
            "The complete modules are in the repository at this commit.\n")
    with open(os.path.join(HERE, "PM-J.md"), "w") as fh:
        fh.write(header("J", APPENDICES["J"][0], full, mods, note) + "\n" + "\n".join(parts))
    return counts


def parse_range(cell):
    """Return (first, last) from a table cell such as ``21–34`` or ``26``, else None."""
    m = re.fullmatch(r"\s*(\d+)(?:\s*[" + DASH + r"-]\s*(\d+))?\s*", cell)
    if not m:
        return None
    a = int(m.group(1))
    return a, int(m.group(2) or a)


def check_manual(repo, commit, manual):
    """Check the manual's line references against the code at ``commit``.

    Args:
        repo: repository root.
        commit: commit id.
        manual: path of the programmer's manual.

    Returns:
        The number of table rows whose range does not equal the span of the names they list.

    Prints one line per table row (OK or MISMATCH) and one review line per text reference.
    """
    text = open(manual).read()
    cache = {}

    def show(src, i):
        return src[i - 1].strip()[:90] if 0 < i <= len(src) else "<past the end>"

    def mod(path):
        if path not in cache:
            src = git_show(repo, commit, path)
            cache[path] = (spans(src), src.splitlines())
        return cache[path]

    bad, current = 0, None
    print("== Function tables (automatic)")
    for line in text.splitlines():
        h = re.match(r"###\s+\d+\.\d+\s+`([^`]+\.py)`", line)
        if h:
            current = h.group(1)
            continue
        if line.startswith("## "):
            current = None
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
        if len(cells) < 3:
            continue
        if cells[0].startswith("`") and cells[0].endswith(".py`") and len(cells) >= 4:   # Section 5 table
            path, names_cell, rng_cell = "ssga/" + cells[0].strip("`"), cells[1], cells[2]
        elif current:
            path, names_cell, rng_cell = current, cells[0], cells[1]
        else:
            continue
        rng = parse_range(rng_cell)
        names = re.findall(r"`([A-Za-z_][A-Za-z0-9_.]*)`", names_cell)
        if rng is None or not names:
            continue
        sp = mod(path)[0]
        found = [sp[n] for n in names if n in sp]
        missing = [n for n in names if n not in sp]
        want = (min(a for a, _ in found), max(b for _, b in found)) if found else None
        ok = not missing and want == rng
        bad += not ok
        print(f"  {'OK      ' if ok else 'MISMATCH'} {path}: {', '.join(names)} manual {rng[0]}{DASH}{rng[1]}"
              + ("" if ok else f"; code {want}; not found {missing}"))

    print("== Text references (review: first and last line shown)")
    letter_path = {k: ps[0] for k, (_, ps) in APPENDICES.items() if ps}
    short = {"settings.py": "gatool/settings.py", "fom.py": "gatool/fom.py", "loop.py": "gatool/loop.py",
             "runner.py": "gatool/runner.py"}
    seen = set()
    for m in re.finditer(r"Appendix ([A-K]), lines? (\d+)(?:" + DASH + r"(\d+))?|`(\w+\.py):(\d+)`", text):
        path = letter_path.get(m.group(1)) if m.group(1) else short.get(m.group(4))
        a = int(m.group(2) or m.group(5))
        b = int(m.group(3) or a)
        seen.add(m.start())
        src = mod(path)[1]
        print(f"  {m.group(0)!r} -> {path} {a}{DASH}{b}\n      {a}: {show(src, a)}\n      {b}: {show(src, b)}")
    print("== Other line references (module from context; review by hand)")
    for m in re.finditer(r"\blines? (\d+)(?:" + DASH + r"(\d+))?", text):
        if not any(s <= m.start() < s + 40 for s in seen):
            print(f"  ...{text[max(0, m.start() - 70):m.end()]!r}".replace("\\n", " "))
    for m in re.finditer(r"`(tests/gatool/[\w/]+\.(?:py|toml)):(\d+)`", text):
        src = git_show(repo, commit, m.group(1)).splitlines()
        i = int(m.group(2))
        print(f"  {m.group(0)!r}\n      {i}: {src[i - 1].strip()[:90]}")
    return bad


def main(argv=None):
    """Command-line entry point; returns the exit code (see the module docstring)."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--commit", default="73bf5bc")
    ap.add_argument("--repo", default=None)
    ap.add_argument("--manual", default=os.path.join(HERE, "..", "general", "programmers-manual.md"))
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    repo = a.repo or subprocess.run(["git", "-C", HERE, "rev-parse", "--show-toplevel"], capture_output=True,
                                    text=True, check=True).stdout.strip()
    try:
        counts = write_listings(repo, a.commit)
        for p, n in counts.items():
            print(f"{p}: {n} lines")
        if a.check:
            bad = check_manual(repo, a.commit, a.manual)
            print(f"== {bad} table row(s) do not match")
            return 1 if bad else 0
    except subprocess.CalledProcessError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
