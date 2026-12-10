"""Compute team health metrics from finding files.

I read every findings/F-*.md file in a dev-team workspace, parse its YAML
frontmatter, and print the metrics the Customer Liaison reports.

Usage:
    python health.py <workspace-path> [--since-milestone M4]
"""

import sys
from collections import Counter
from pathlib import Path


def read_frontmatter(path):
    """Return a Markdown file's flat YAML frontmatter as a dict.

    Args:
        path: Path to a Markdown file that starts with a --- block.

    Returns:
        dict of top-level keys to string values; [A, B] lists become lists.
        Files without frontmatter return {}.
    """
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    data = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" not in line or line.startswith((" ", "\t")):
            continue  # findings frontmatter is flat; skip anything nested
        key, value = line.split(":", 1)
        value = value.split("#", 1)[0].strip()  # drop trailing comments
        if value.startswith("[") and value.endswith("]"):
            value = [v.strip() for v in value[1:-1].split(",") if v.strip()]
        data[key.strip()] = value
    return data


def milestone_rank(milestone):
    """Turn a milestone id into a sortable float.

    M4 and M4.2 become 4.0 and 4.2. Maintenance milestones MX1-MX5 (A14)
    become 101.0-105.0, so they sort after every delivery milestone.
    Unreadable ids become 0.0.
    """
    text = str(milestone).strip().upper()
    offset = 0.0
    if text.startswith("MX"):
        text, offset = text[2:], 100.0  # maintenance comes after M7
    else:
        text = text.lstrip("M")
    try:
        return float(text) + offset
    except ValueError:
        return 0.0


def compute(workspace, since=None):
    """Compute health metrics for the findings in a workspace.

    Args:
        workspace: Path to .devteam/<project-slug>.
        since: Optional milestone id; only findings at or after it count.

    Returns:
        dict of metric name to value.
    """
    findings = [read_frontmatter(p)
                for p in sorted(Path(workspace, "findings").glob("F-*.md"))]
    if since:
        findings = [f for f in findings
                    if milestone_rank(f.get("milestone")) >= milestone_rank(since)]
    total = len(findings)
    status = Counter(f.get("status", "open") for f in findings)
    reopens = lambda f: int(f.get("reopen_count", 0) or 0)
    attempted = [f for f in findings
                 if f.get("status") in ("closed", "fixed-pending-confirmation")
                 or reopens(f) > 0]
    first_pass = sum(1 for f in attempted if reopens(f) == 0)
    early = sum(1 for f in findings if f.get("origin") != "field"
                and milestone_rank(f.get("milestone")) < 5)
    areas = Counter(r for f in findings for r in (f.get("related") or []))
    drift = sum(1 for f in findings if f.get("finding_type")
                in ("requirement-mismatch", "spec-gap-behaviour"))
    # Escapes: defects reported after release, against all defects found.
    defects = [f for f in findings if f.get("finding_type") == "defect"]
    escapes = [f for f in defects if f.get("origin") == "field"]
    return {
        "findings_total": total,
        "closed": status["closed"],
        "open": (total - status["closed"] - status["deferred"]
                 - status["escalated"] - status["queued"]),
        "queued": status["queued"],
        "escalated_to_customer": status["escalated"],
        "deferred": status["deferred"],
        "first_pass_fix_rate": f"{first_pass}/{len(attempted)}" if attempted else "n/a",
        "caught_before_beta": f"{early}/{total}" if total else "n/a",
        "hotspots_3plus": [a for a, n in areas.most_common() if n >= 3],
        "requirement_drift": drift,
        "by_type": dict(Counter(f.get("finding_type", "?") for f in findings)),
        "escape_rate": f"{len(escapes)}/{len(defects)}" if defects else "n/a",
        "escape_stages": dict(Counter(f.get("escape_stage", "?") for f in escapes)),
        "field_findings": sum(1 for f in findings if f.get("origin") == "field"),
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    since_arg = None
    if "--since-milestone" in sys.argv:
        since_arg = sys.argv[sys.argv.index("--since-milestone") + 1]
    for name, value in compute(sys.argv[1], since_arg).items():
        print(f"{name}: {value}")
