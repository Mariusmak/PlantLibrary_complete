"""Findings: the lines a report ends with, and the page of a repository where they wait for a row.

A report's ``Findings:`` block (``run-batch`` §6) holds one line per finding that no row owns::

    F-<batch, plan act or task>-<nn> | suite | P0-P3 | one sentence | place

``suite`` is the one that has to act. The driver puts the line on that suite's page, ``PAGE``; a line leaves
the page when a plan act gives it a row, or closes it with its reason. A page that holds ``MANY`` lines,
or one of P0 or P1, gets a plan act of its own, a queue line whose note begins with ``MARK``; that act has
to take every line that stood on the page when it began. Standard library only; no git, no driver.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping
from pathlib import Path

import suites

PAGE = "implementation/FINDINGS.md"
MANY = 5
MARK = "Findings:"
NOTE = (
    f"{MARK} every line of {PAGE} gets a row, in the package it belongs to, or is closed with its reason in this act's "
    "journal file; then it leaves the page. P0 and P1 first. The lines of the batches come right after this one"
)
HEAD = """\
# Findings — {name}

What batches found and no row owns yet. The driver writes a line here from the `Findings:` block of a report; the line
leaves when a plan act gives it a row, or closes it with a reason. {many} lines, or one of P0 or P1, and the driver queues
that plan act by itself (`scripts/orchestrator/README.md` of the superproject).

"""
FINDING = re.compile(
    r"F-(?P<batch>[A-Z0-9]+-[BP]?[0-9.]+)-(?P<number>\d{2,}) \| (?P<suite>[A-Za-z]+) \| P[0-3] \| [^|\s][^|]* \| \S.*"
)
LISTED = re.compile(r"^- (F-\S+) \| (\S+) \| (P[0-3]) \| ")
OWNERS = ("PyApp", "Server", "AndroidApp", "Dashboard", "SharedContracts", "Workspace", "superproject")
REPORT_FIELDS = tuple(
    f"{name}:"
    for name in "Batch Rows Changed Validation Gate Review Commit Notes Failure Next".split() + ["For review", "Needs you"]
)


# --------------------------------------------------------------------------------- the report


def block(report: str) -> list[str]:
    """The lines of a report's ``Findings:`` block. No block, or ``none``: no findings. The block ends at
    ``none``, at a code fence, at the report's next field, and at a blank line that no further ``F-``
    line follows; so the prose after a report is no finding."""
    rows = [row.strip() for row in report.splitlines()]
    starts = [n for n, row in enumerate(rows) if re.fullmatch(r"[#*\s]*Findings:[*\s]*(none\.?)?", row)]
    found: list[str] = []
    blank = False
    if not starts or "none" in rows[starts[-1]]:
        return []
    for row in rows[starts[-1] + 1 :]:
        if row.startswith("```"):
            if found:
                break
            continue
        row = re.sub(r"^[-*] +", "", row).strip("*`").strip()
        blank = blank or not row
        if not row:
            continue
        if row.lower() in ("none", "none.", "-") or row.startswith(REPORT_FIELDS):
            break
        if found and blank and not row.startswith("F-"):
            break
        found.append(row)
        blank = False
    return found


def right(row: str, key: str) -> re.Match[str] | None:
    """The line's parts when it has the form and is numbered for this batch, plan act or task."""
    found = FINDING.fullmatch(row)
    if found and found["batch"].split(".")[0] == key.split(".")[0] and found["suite"] in OWNERS:
        return found
    return None


def bad_findings(report: str, key: str) -> list[str]:
    """The lines of a report's ``Findings:`` block that have not the form."""
    return [row for row in block(report) if not right(row, key)]


def of_report(report: str, ident: str) -> dict[str, str]:
    """Id -> line of the good lines. The second run of a batch counts from 01 again, so its lines get the
    number of the run: ``F-PY1-B14.2-01``."""
    lines: dict[str, str] = {}
    for row in block(report):
        if found := right(row, ident):
            name = f"F-{ident}-{found['number']}"
            lines[name] = name + row[row.index(" | ") :]
    return lines


def lane(line: str) -> str:
    """The lane on whose page a line belongs."""
    suite = line.split(" | ")[1]
    return suites.SUPER if suite == "superproject" else suite


def field(report: str, name: str) -> str:
    """What a field of the report says, its lines joined; empty for ``none``."""
    said: list[str] = []
    for raw in report.splitlines():
        row = raw.strip().strip("*`").strip()
        if row.startswith(f"{name}:"):
            said = [row[len(name) + 1 :].strip("* ")]
        elif said and (not row or raw.startswith("```") or row.startswith((*REPORT_FIELDS, "Findings:"))):
            break
        elif said:
            said.append(re.sub(r"^[-*] +", "", row))
    text = " ".join(part for part in said if part)
    return "" if re.match(r"(none|nothing|-)\b[^a-z]*$|^-?$", text, re.I) else text


# ----------------------------------------------------------------------------------- the page


def listed(repo: Path) -> dict[str, str]:
    """Id -> priority of the lines on the page."""
    path = repo / PAGE
    rows = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return {found[1]: found[3] for found in map(LISTED.match, rows) if found}


def add(repo: Path, name: str, lines: Mapping[str, str]) -> bool:
    """Put the lines on the page that are not there; the page is made with the first. True: it changed."""
    path = repo / PAGE
    have = listed(repo)
    new = [line for ident, line in lines.items() if ident not in have]
    if not new:
        return False
    old = path.read_bytes().decode("utf-8") if path.is_file() else HEAD.format(name=name, many=MANY)
    end = "\r\n" if "\r\n" in old else "\n"
    old += "" if old.endswith("\n") else end
    path.write_bytes((old + "".join(f"- {line}{end}" for line in new)).encode("utf-8"))
    return True


def due(priorities: Iterable[str]) -> bool:
    found = list(priorities)
    return len(found) >= MANY or any(level in ("P0", "P1") for level in found)


def plan_line(lines: Iterable[suites.Line], prefix: str) -> str:
    """The queue line of the plan act that empties the page."""
    return f"| todo | {suites.next_id(lines, prefix, 'P')} | plan | opus | high | - | - | {NOTE} |"


def is_plan(line: suites.Line) -> bool:
    return line.kind == "plan" and line.note.startswith(MARK)
