"""Compare a package's old STATE.md, read from git, with the files migrate_state.py made of it.

Shares no code with the script, so that a fault there cannot hide here. Python stdlib only, read-only.

    python -B scripts/layout/check_migration.py <package folder> --v1 <commit> [settings] [--page]

`equal` needs all of these; lines are compared whole, only their line ending is left out:
    (a) every non-blank line of the old file is in the head file or a month file as often as before, and
        every decision row can be put together again from its decision file, cell by cell
    (b) the ids of the decision table are the names of the decision files
    (c) the log's entries are in the file of their month, the same number
    (d) every decision id cited in BATCH_PLAN, TASK_CHECKLIST, TASK_CONTEXT and SCOPE has a file, or is listed
    (e) nothing was added: the moved part of a journal file holds old lines only, in the old order
    (f) the files hold one line ending, all the same, and no byte-order mark
The moved part of a journal file starts after its first `---` line. `--page` also holds STATE.md to the page:
the six sections in order, 200 lines at most.

Settings, as in migrate_state.py: --decisions, --date-column, --log, --entry-pattern; and
    --cited REGEX    what counts as a cited decision id in (d)

Exit 0 equal, 1 not equal, 2 could not run.
"""

import argparse
import collections
import pathlib
import re
import subprocess
import sys

sys.dont_write_bytecode = True

SECTIONS = ["## Status", "## Running", "## Holds", "## Open blockers", "## Open questions", "## Pointers"]


def read(path):
    """The lines of a file and the line endings it holds."""
    data = path.read_bytes()
    endings = {"CRLF"} if b"\r\n" in data else set()
    if data.replace(b"\r\n", b"").count(b"\n"):
        endings.add("LF")
    if data.startswith(b"\xef\xbb\xbf"):
        endings.add("BOM")
    return data.decode("utf-8").replace("\r\n", "\n").split("\n"), endings


def section(lines, heading):
    """(index, line) of every line under the heading, up to the next `## ` heading outside a fence."""
    inside, fence, out = False, False, []
    for index, line in enumerate(lines):
        if line[:3] == "```":
            fence = not fence
        if line[:3] == "## " and not fence:
            if inside:
                break
            inside = line.rstrip() == heading
            continue
        if inside:
            out.append((index, line))
    return out


def joined(row):
    """A table row with the blanks around its pipes and at its ends taken away."""
    return re.sub(r"[ \t]*\|[ \t]*", "|", row.strip()).strip("|")


def rebuilt(lines, names, date_column):
    """The table row a decision file came from; its id cell may or may not have had backticks."""
    head = re.match(r"# (\S+) — ", lines[0])
    fields, dated = [], None
    for line in lines[1:]:
        match = re.match(r"\*\*([^*]+):\*\* ?(.*)$", line)
        if match and match[1] == "Date" and dated is None:
            dated = match[2]
        elif match and match[1] in names:
            fields.append(match[2])
    cells = {names[0]: head[1] if head else "?"}
    if date_column != "none":
        cells[date_column] = dated or "?"
    ordered = [cells[name] for name in names if name in cells]
    return joined("|".join(ordered + fields))


def main():
    parser = argparse.ArgumentParser(description="The head of the file says what is compared.")
    parser.add_argument("package", type=pathlib.Path)
    parser.add_argument("--v1", required=True, help="the last commit that holds the old STATE.md")
    parser.add_argument("--decisions", default="## Recorded decisions")
    parser.add_argument("--date-column", default="Date")
    parser.add_argument("--log", default="## Continuation log (newest first)")
    parser.add_argument("--entry-pattern", default=r"- (?:\*\*)?(\d{4}-\d{2}-\d{2})")
    parser.add_argument("--cited", default=r"\b(?:DMD|DM-DEC|GP-DEC|D-\d{4}-\d{2}-\d{2})-\d+\b")
    parser.add_argument("--page", action="store_true")
    options = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    folder = options.package

    command = ["git", "--no-optional-locks", "-C", str(folder), "show", f"{options.v1}:./STATE.md"]
    shown = subprocess.run(command, check=False, capture_output=True)
    if shown.returncode:
        print("layout: could not run:", shown.stderr.decode(errors="replace").strip())
        return 2
    old = shown.stdout.decode("utf-8").replace("\r\n", "\n").split("\n")
    heads = sorted(folder.glob("journal/*_layout-v1-state-head.md"))
    months = {path.stem[len("STATE_") :]: path for path in sorted(folder.glob("journal/STATE_*.md"))}
    records = {path.stem: path for path in sorted(folder.glob("decisions/*/*.md"))}
    if len(heads) != 1 or not months:
        print(f"layout: could not run: {len(heads)} head files, {len(months)} month files in {folder / 'journal'}")
        return 2

    faults = []
    endings = collections.defaultdict(list)
    moved = {}
    for path in [*heads, *months.values()]:
        lines, found = read(path)
        endings[" and ".join(sorted(found))].append(path.name)
        if "---" not in lines:
            faults.append(f"(e) {path.name}: no `---` line before the moved part")
            continue
        moved[path] = lines[lines.index("---") + 1 :]

    # The old file: its decision rows apart from all the rest.
    names, rows = [], {}
    if options.decisions != "none":
        table = [(index, line) for index, line in section(old, options.decisions) if line[:1] == "|"]
        if len(table) < 3:
            print(f"layout: could not run: no table under {options.decisions!r} at {options.v1}")
            return 2
        names = joined(table[0][1]).split("|")
        rows = dict(table[2:])
    rest = [line for index, line in enumerate(old) if index not in rows and line.strip()]

    # (a) and (e)
    now = collections.Counter(line for lines in moved.values() for line in lines if line.strip())
    was = collections.Counter(rest)
    faults += [f"(a) {was[line]}x before, {now[line]}x now: {line[:100]}" for line in was if now[line] < was[line]]
    faults += [f"(e) {was[line]}x before, {now[line]}x now: {line[:100]}" for line in now if now[line] > was[line]]
    for path, lines in moved.items():
        at = iter(rest)
        lost = next((line for line in lines if line.strip() and not any(line == other for other in at)), None)
        if lost is not None:
            faults.append(f"(e) {path.name}: out of the old order from: {lost[:100]}")

    # (a) for the rows, and (b)
    ids = [joined(row).split("|")[0].strip("`") for row in rows.values()]
    for name, row in zip(ids, rows.values()):
        if name in records:
            lines, found = read(records[name])
            endings[" and ".join(sorted(found))].append(records[name].name)
            before, after = joined(row), rebuilt(lines, names, options.date_column)
            if before.replace(f"`{name}`", name, 1) != after:
                at = next((i for i, (x, y) in enumerate(zip(before[2:], after)) if x != y), 0)
                faults.append(f"(a) {name}: the row and its file differ, near: {after[max(0, at - 30) : at + 60]}")
            dated = next((line for line in lines if line.startswith("**Date:** ")), "")[10:17]
            if dated != records[name].parent.name:
                faults.append(f"(b) {name}: dated {dated}, filed under {records[name].parent.name}")
    if sorted(ids) != sorted(records):
        faults.append(f"(b) no file: {sorted(set(ids) - set(records))}; no row: {sorted(set(records) - set(ids))}")

    # (c)
    entry = re.compile(options.entry_pattern)
    before = collections.Counter(m[1][:7] for _, line in section(old, options.log) if (m := entry.match(line)))
    after = collections.Counter()
    for month, path in months.items():
        dates = [m[1][:7] for line in moved.get(path, []) if (m := entry.match(line))]
        after[month] = len(dates)
        if set(dates) - {month}:
            faults.append(f"(c) {path.name} holds entries of {sorted(set(dates) - {month})}")
    if before != after:
        faults.append(f"(c) entries before {dict(before)}, now {dict(after)}")

    # (d), a list and no fault
    cited = collections.Counter()
    for name in ("BATCH_PLAN.md", "TASK_CHECKLIST.md", "TASK_CONTEXT.md", "SCOPE.md"):
        if (folder / name).exists():
            cited.update(re.findall(options.cited, (folder / name).read_text(encoding="utf-8")))
    absent = sorted(set(cited) - set(records))

    # (f)
    page, found = read(folder / "STATE.md")
    endings[" and ".join(sorted(found))].append("STATE.md")
    if len(endings) != 1 or "BOM" in "".join(endings):
        faults.append(f"(f) line endings: { {kind: files[:3] for kind, files in endings.items()} }")

    if options.page:
        length = len(page) - (page[-1] == "")
        if [line.rstrip() for line in page if line.startswith("## ")] != SECTIONS:
            faults.append("page: STATE.md does not hold the six sections in their order")
        if length > 200 or "<not written yet>" in "\n".join(page):
            faults.append(f"page: STATE.md has {length} lines, or is not written yet")
        print(f"page: {length} lines")

    print(f"old lines, non-blank: {len(rest) + len(rows)}; moved to the journal: {sum(now.values())}")
    print(f"decision rows: {len(rows)}; decision files: {len(records)}")
    print(f"log entries: {sum(before.values())} before, {sum(after.values())} now: {dict(sorted(after.items()))}")
    print(f"line ending: {', '.join(endings)}")
    print(f"decision ids cited: {len(cited)}; without a file here: {len(absent)} {absent}")
    for fault in faults[:40]:
        print("FAULT", fault)
    print(f"layout: {'not equal, ' + str(len(faults)) + ' faults' if faults else 'equal'}: {folder.as_posix()}")
    return 1 if faults else 0


if __name__ == "__main__":
    raise SystemExit(main())
