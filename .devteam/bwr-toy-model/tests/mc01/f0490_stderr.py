"""Compare two standard-error captures under the F-0490 wording (TEST-PLAN-MC01 v1.2, MC-R4b and MC-5).

SPEC-COMP-MC01-FUELLIB v1.3 3.5 and SPEC-TECH-001 v7.22 4.4 and 9.7: argparse's own usage
text and program name are outside the "every output byte" promise. So this script:

- drops the usage block (a line starting ``usage:`` and the indented lines that continue it);
- removes the ``<prog>: `` prefix from argparse's ``<prog>: error: ...`` line;
- replaces any model identifier ``bwr-toy-...`` with ``<ID>`` only if ``--id`` is given
  (MC-R4b compares 2.0.0 with 2.1.0, where the identifier may differ);
- requires every remaining line (``model:`` line, ``error:`` lines, argparse error text) to be equal.

Usage: ``python -I f0490_stderr.py [--id] <a.err> <b.err>``.
Prints ``EQUAL`` or ``DIFF`` with both normalised texts; exit 0 when equal, 1 otherwise.
Assumes UTF-8 text files.
"""
import re
import sys


def normalise(path, mask_id):
    """Return the stderr lines of ``path`` that the F-0490 wording keeps, normalised.

    Parameters: path (str) a stderr capture; mask_id (bool) mask model identifiers.
    Returns: list of str. Raises: OSError if the file cannot be read.
    """
    out, in_usage = [], False
    for line in open(path, encoding="utf-8").read().splitlines():
        if line.startswith("usage:"):
            in_usage = True
            continue
        if in_usage and line.startswith(" "):
            continue  # continuation of the usage block
        in_usage = False
        line = re.sub(r"^\S.*?: (error: argument )", r"\1", line)  # argparse "<prog>: error: argument ..."
        if mask_id:
            line = re.sub(r"bwr-toy-\S+", "<ID>", line)
        out.append(line)
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    mask = args[0] == "--id"
    a, b = args[-2], args[-1]
    na, nb = normalise(a, mask), normalise(b, mask)
    print("EQUAL" if na == nb else "DIFF", "|", " / ".join(na), "||", " / ".join(nb))
    sys.exit(0 if na == nb else 1)
