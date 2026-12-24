"""Check the lines of QUEUE_LINES.md with the driver's own parser and view. Reads only; starts nothing.

    python -B check_lines.py G:/Programmierung/PlantLibrary [another file of lines, to see the check refuse it]

It imports scripts/orchestrator/suites.py and drive.py (no bytecode written, git without optional locks),
parses every line, and builds the driver's View over the six real queues with these lines, the runbook's
lines that are not queued yet, the ideas' lines and the admin plan's lines added in memory.
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["GIT_OPTIONAL_LOCKS"] = "0"
ROOT = Path(sys.argv[1])
sys.path.insert(0, str(ROOT / "scripts" / "orchestrator"))
import suites  # noqa: E402  the driver's modules; importing them starts nothing
import drive  # noqa: E402

HERE = Path(__file__).parent
DESIGN = "G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md"
RUNBOOK = ROOT / "rework" / "PROMPTS_master-runbook_2026-12-24.md"
SUITES = ("Workspace", "SharedContracts", "Server", "Dashboard", "PyApp", "AndroidApp")
# prefix -> (suite, package, the runbook line that adds it to scripts/gate.toml [records])
FUTURE = {
    "PY2": ("PyApp", "System_V2_Implementation", "PY1-P12"),
    "PYGP2": ("PyApp", "Garden_Planner_V2", "PYGP1-P02"),
    "SV2": ("Server", "System_V2_Implementation", "SV1-P05"),
    "SVGP2": ("Server", "Garden_Planner_V2", "SVGP1-P01"),
    "SCGP2": ("SharedContracts", "Garden_Planner_V2", "SCGP1-P01"),
    "WD2": ("Dashboard", "System_V2_Implementation", "WD1-P04"),
    "WGP2": ("Dashboard", "Garden_Planner_V2", "WGP1-P04"),
    "AN2": ("AndroidApp", "System_V2_Implementation", "AN1-P05"),
}
TODAY = ("SY2-P20", "SC2-P21", "SC2-P20", "PY1-P20")  # the lines this file says can be queued today
RUNBOOK_TODAY = ("SV1-P05", "AN1-P05", "WD1-P04", "PY1-P12")
FALLS_AWAY = ("WD2-P02",)
BATCHES = re.compile(r"(?i)\b(no|one|two|three|four)( or (two|three|four))? batch(es)?\b")
ROW = re.compile(r"^\s*(\| todo \| `?([A-Z][A-Z0-9]*-[BPRO]?\d+[a-z]?(?:\.\d+)?)`? \|.*\|)\s*$")

problems: list[str] = []
real_packages, real_queue = suites.packages, suites.queue


def repo(suite: str) -> Path:
    return ROOT / f"PlantLibrary_{suite}"


def then(root: Path) -> dict[str, str]:
    """The prefixes of a suite once the runbook's package lines have run."""
    table = dict(real_packages(root))
    for prefix, (owner, package, _by) in FUTURE.items():
        if root == repo(owner):
            table.setdefault(prefix, f"implementation/{package}")
    return table


today = {suite: real_packages(repo(suite)) for suite in SUITES}
later = {suite: then(repo(suite)) for suite in SUITES}
owner = {prefix: suite for suite in SUITES for prefix in later[suite]}
queued = {suite: real_queue(suite, repo(suite)) for suite in SUITES}
in_queue = {line.id: line for lines in queued.values() for line in lines}


def rows_of(path: Path) -> dict[str, str]:
    """Every `| todo | <id> | ...` line of a file, by id; the last one wins."""
    found: dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        if m := ROW.match(raw):
            found[m[2]] = m[1]
    return found


def parsed(row: str, prefixes: dict[str, str] | None = None) -> suites.Line:
    ident = row.split("|")[2].strip().strip("`")
    suite = owner[ident.rsplit("-", 1)[0]]
    return suites.parse_queue(suite, row, prefixes or later[suite])[0]  # raises QueueError on a bad line


# ---------------------------------------------------------------- 1. this file's lines, one by one
text = Path(sys.argv[2] if len(sys.argv) > 2 else HERE / "QUEUE_LINES.md").read_text(encoding="utf-8")
design = (HERE / "DESIGN.md").read_text(encoding="utf-8")
headings = sorted((h[3:].strip() for h in design.splitlines() if h.startswith("## ")), key=len, reverse=True)
mine: dict[str, suites.Line] = {}
mine_rows: dict[str, str] = {}
bullets: dict[str, str] = {}
section, bullet = "", ""
for raw in text.splitlines():
    if raw.startswith("## "):
        section = raw[3:].strip()
    elif raw.startswith("- **`"):
        bullet = raw
    elif (m := ROW.match(raw)) and section in SUITES:
        row, ident = m[1], m[2]
        if row.count("|") != 9:
            problems.append(f"{ident}: {row.count('|')} pipes, not nine")
        if ident in mine:
            problems.append(f"{ident}: stands twice in this file")
        try:
            line = parsed(row)
        except (suites.QueueError, KeyError) as error:
            problems.append(f"{ident}: the driver's parser refuses it: {error}")
            continue
        if line.suite != section:
            problems.append(f"{ident}: stands under {section}, its prefix belongs to {line.suite}")
        mine[ident], mine_rows[ident], bullets[ident] = line, row, bullet

runbook_rows = rows_of(RUNBOOK)
ideas_rows = rows_of(HERE.parent / "PL-ideas" / "QUEUE_LINES.md")
admin_rows = rows_of(HERE.parent / "PL-admin" / "QUEUE_LINES.md")
others = {**runbook_rows, **ideas_rows, **admin_rows}
known = set(in_queue) | set(others) | set(mine)

for ident, line in mine.items():
    number = re.fullmatch(r"P(\d+)", ident.rsplit("-", 1)[1])
    if line.kind != "plan" or not number or not 20 <= int(number[1]) <= 30:
        problems.append(f"{ident}: not a plan line numbered 20 to 30")
    if number and int(number[1]) >= suites.OWN_IDS:
        problems.append(f"{ident}: the driver's own ids begin at {suites.OWN_IDS}")
    for name, taken in (("a queue", in_queue), ("the runbook", runbook_rows), ("PL-ideas", ideas_rows), ("PL-admin", admin_rows)):
        if ident in taken:
            problems.append(f"{ident}: the id is taken in {name}")
    if line.locks:
        problems.append(f"{ident}: a plan line holds no lock")
    if line.model not in ("opus", "fable") or (line.model == "fable") != (ident == "SCGP2-P20"):
        problems.append(f"{ident}: model {line.model}")
    for need in line.requires:
        if need.rstrip("*") not in known:
            problems.append(f"{ident}: requires {need}, which no queue, no runbook line and no plan has")
        if need.endswith("*") and not re.search(r"-P\d+\*$", need):
            problems.append(f"{ident}: {need}: only a plan id takes a *")
    note = line.note
    package = Path(later[line.suite][line.prefix]).name
    if package not in note:
        problems.append(f"{ident}: the note does not name its package {package}")
    if DESIGN not in note:
        problems.append(f"{ident}: the note does not name DESIGN.md by its path")
    if not any(h in note for h in headings):
        problems.append(f"{ident}: the note names no heading of DESIGN.md")
    for m in re.finditer(r"Point \d", note):
        if not any(note.startswith(h, m.start()) for h in headings):
            problems.append(f"{ident}: '{note[m.start():m.start() + 40]}' is no heading of DESIGN.md")
    if not BATCHES.search(note):
        problems.append(f"{ident}: the note does not say how many batches (four at most)")
    if "plans no batch" not in note and not re.search(r"(Their lines|Its line) stands? directly behind this line", note):
        problems.append(f"{ident}: the note does not say where the lines of its batches stand")
    place = bullets.get(ident, "")
    if f"`{ident}`" not in place or "Place:" not in place:
        problems.append(f"{ident}: no bullet with its place in the queue")
    if ident not in TODAY and "Queue when:" not in place:
        problems.append(f"{ident}: no 'Queue when'")
    for named in re.findall(r"`([A-Z][A-Z0-9]*-[BPRO]?\d+[a-z]?(?:\.\d+)?)`", place):
        if named not in known:
            problems.append(f"{ident}: its place names {named}, which nothing has")

# each suite's lines together with its real queue: an id must not stand twice
for suite in SUITES:
    add = "\n".join(row for ident, row in mine_rows.items() if mine[ident].suite == suite)
    try:
        suites.parse_queue(suite, (repo(suite) / suites.QUEUE).read_text(encoding="utf-8") + "\n" + add, later[suite])
    except suites.QueueError as error:
        problems.append(f"{suite}: its queue with these lines: {error}")
    count = sum(1 for line in mine.values() if line.suite == suite)
    new = sorted({line.prefix for line in mine.values() if line.suite == suite} - set(today[suite]))
    print(f"{suite:16} {count:2} lines parse" + (f"; prefix not in gate.toml yet: {', '.join(new)}" if new else ""))

# ---------------------------------------------------------------- 2. what can be queued today
for ident in TODAY:
    line = mine.get(ident)
    if line is None:
        problems.append(f"{ident}: named for today, not in this file")
        continue
    try:
        parsed(mine_rows[ident], today[line.suite])  # with the prefixes gate.toml has now
    except suites.QueueError as error:
        problems.append(f"{ident}: not for today: {error}")
    for need in line.requires:
        if need.rstrip("*") not in in_queue and need.rstrip("*") not in TODAY:
            problems.append(f"{ident}: not for today: {need} stands in no queue")
for ident in RUNBOOK_TODAY:
    if ident in in_queue:
        print(f"{ident}: stands in its queue already ({in_queue[ident].state})")
        continue
    line = parsed(runbook_rows[ident], today[owner[ident.rsplit('-', 1)[0]]])
    for need in line.requires:
        if need.rstrip("*") not in in_queue:
            problems.append(f"the runbook's {ident}: not for today: {need} stands in no queue")
said = re.search(r"\*\*Can be queued today\*\*[^\n]*\n[^\n]*", text)
for ident in (*TODAY, *RUNBOOK_TODAY):
    if not said or f"`{ident}`" not in said[0]:
        problems.append(f"{ident}: not in the sentence 'Can be queued today'")
for ident in mine:
    line = mine[ident]
    ready = line.prefix in today[line.suite] and all(n.rstrip("*") in in_queue or n.rstrip("*") in TODAY for n in line.requires)
    if ready and ident not in TODAY:
        problems.append(f"{ident}: could be queued today and is not named so")

# ---------------------------------------------------------------- 3. the runbook lines that change
changes = re.findall(r"^change: (\S+)\nstrike: (.*)\nput: (.*)$", text, re.M)
for ident, strike, put in changes:
    row = (in_queue[ident].note if ident in in_queue else None) or runbook_rows.get(ident, "")
    source = "its queue" if ident in in_queue else "the runbook"
    if not row:
        problems.append(f"change {ident}: no such line in a queue or in the runbook")
    elif strike not in row:
        problems.append(f"change {ident}: the text to strike does not stand in the line of {source}")
    if "|" in put:
        problems.append(f"change {ident}: a | in the new text")
    if ident in runbook_rows and ident not in in_queue and strike in runbook_rows[ident]:
        runbook_rows[ident] = runbook_rows[ident].replace(strike, put)
        parsed(runbook_rows[ident])
print(f"\n{len(changes)} changed lines: every text to strike stands in its line today")

# ---------------------------------------------------------------- 4. the driver's view over everything
extra: dict[str, list[str]] = {suite: [] for suite in SUITES}
merged = {**runbook_rows, **ideas_rows, **admin_rows, **mine_rows}
for ident, row in merged.items():
    prefix = ident.rsplit("-", 1)[0]
    if ident in in_queue or ident in FALLS_AWAY or prefix not in owner:
        continue  # queued already; struck; or a line of the superproject's lane
    extra[owner[prefix]].append(row)


def queue(suite: str, root: Path) -> list[suites.Line]:
    if suite == suites.SUPER:
        return real_queue(suite, root)
    body = (root / suites.QUEUE).read_text(encoding="utf-8") + "\n" + "\n".join(extra[suite]) + "\n"
    return suites.parse_queue(suite, body, then(root))


suites.packages, suites.queue = then, queue  # in this process only
view = drive.View(drive.Config(root=ROOT), {"lanes": {}})
if view.errors:
    problems += [f"the view: {suite}: {why}" for suite, why in view.errors.items()]
dead = view.dead_ends()
todo = [line for lines in view.queues.values() for line in lines if line.state == "todo"]
print(f"the driver's view: {len(todo)} open lines ({len(in_queue)} lines in the queues today, "
      f"{sum(map(len, extra.values()))} added in memory), {len(dead)} dead ends")
for ident, why in dead.items():
    whose = "this file" if ident in mine else "another plan" if ident in others else "a queue today"
    print(f"  dead end ({whose}): {ident}: {why}")
    if ident in mine or any(gone in why for gone in FALLS_AWAY):
        problems.append(f"{ident}: no order of steps can start it: {why}")

# every line's prompt, as the driver would send it
for ident, line in mine.items():
    live = view.find(ident)
    prompt = drive.prompt_for(view.cfg, live)
    package = later[line.suite][line.prefix]
    if not prompt.startswith(f"/plan-batch {package} {line.note[:40]}"):
        problems.append(f"{ident}: the prompt does not begin with /plan-batch {package} and the note")

print()
for ident, line in mine.items():
    print(f"{ident:10} {line.model:5} {line.effort:5} note {len(line.note):4}  requires {', '.join(line.requires) or '-'}")
print(f"\n{len(mine)} lines, {len(problems)} problems")
for problem in problems:
    print("  " + problem)
sys.exit(1 if problems else 0)
