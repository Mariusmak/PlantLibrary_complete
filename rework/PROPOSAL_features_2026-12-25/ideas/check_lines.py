"""Check the lines of QUEUE_LINES.md with the driver's own parser. Reads only; starts nothing.

    python -B check_lines.py G:/Programmierung/PlantLibrary
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
sys.path.insert(0, str(ROOT / "scripts" / "orchestrator"))
import suites  # noqa: E402  the driver's module; importing it starts nothing

HERE = Path(__file__).parent
SUITES = {"Workspace": "SY2", "SharedContracts": "SC2", "Server": "SV2", "AndroidApp": "AN2", "Dashboard": "WD2", "PyApp": "PY2"}
PACKAGE = "implementation/System_V2_Implementation"

text = (HERE / "QUEUE_LINES.md").read_text(encoding="utf-8")
blocks: dict[str, list[str]] = {}
suite = ""
for raw in text.splitlines():
    if raw.startswith("## "):
        suite = raw[3:].strip()
    elif raw.strip().startswith("| todo |") and suite in SUITES:
        blocks.setdefault(suite, []).append(raw.strip())

mine: dict[str, suites.Line] = {}
known: dict[str, str] = {}  # every id that stands in a queue today -> its state
problems: list[str] = []
for name, prefix in SUITES.items():
    repo = ROOT / f"PlantLibrary_{name}"
    today = suites.packages(repo)
    old = suites.queue(name, repo)
    known.update({line.id: line.state for line in old})
    rows = blocks.get(name, [])
    for row in rows:
        if row.count("|") != 9:
            problems.append(f"{name}: {row.count('|')} pipes, not nine: {row[:60]}")
    then = {**today, prefix: PACKAGE}
    new = suites.parse_queue(name, "\n".join(rows), then)  # raises QueueError on a bad line
    # the old queue and the new lines together: an id must not stand twice
    suites.parse_queue(name, (repo / suites.QUEUE).read_text(encoding="utf-8") + "\n" + "\n".join(rows), then)
    for line in new:
        if line.kind != "plan" or line.prefix != prefix or int(re.sub(r"\D", "", line.id.split("-P")[1])) < 31:
            problems.append(f"{line.id}: not a plan line of {prefix} from 31 on")
        if int(line.id.split("-P")[1]) >= suites.OWN_IDS:
            problems.append(f"{line.id}: the driver's own ids begin at {suites.OWN_IDS}")
        mine[line.id] = line
    print(f"{name}: {len(new)} lines parse; prefix {prefix} in gate.toml today: {'yes' if prefix in today else 'no, comes with the package'}")

runbook = (ROOT / "rework" / "PROMPTS_master-runbook_2026-12-24.md").read_text(encoding="utf-8")
planned = set(re.findall(r"\| todo \| ([A-Z0-9]+-[BPRO]?\d+[a-z]?(?:\.\d+)?) \|", runbook))
print()
for line in mine.values():
    where = []
    for ident in line.requires:
        key = ident.rstrip("*")
        if key in mine:
            where.append(f"{ident} (this file)")
        elif key in known:
            where.append(f"{ident} (queue: {known[key]})")
        elif key in planned:
            where.append(f"{ident} (runbook, not queued yet)")
        else:
            where.append(f"{ident} (UNKNOWN)")
            problems.append(f"{line.id}: requires {ident}, which no queue, no runbook line and no line here has")
    print(f"{line.id:8} {line.model} {line.effort:5} note {len(line.note):4} chars  requires: {', '.join(where) or '-'}")

# no line waits for itself through the others
def reach(start: str, seen: frozenset[str] = frozenset()) -> bool:
    for ident in mine[start].requires:
        key = ident.rstrip("*")
        if key in seen or (key in mine and reach(key, seen | {start})):
            return True
    return False

for ident in mine:
    if reach(ident, frozenset({ident})):
        problems.append(f"{ident}: its requires lead back to itself")
for line in mine.values():
    for word in ("FEATURES.md",):
        if "PL-ideas/" + word not in line.note:
            problems.append(f"{line.id}: the note does not name {word} by its path")

print()
print(f"{len(mine)} lines, {len(problems)} problems")
for problem in problems:
    print("  " + problem)
sys.exit(1 if problems else 0)
