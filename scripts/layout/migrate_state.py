r"""Move a batch package's STATE.md into the page layout: decisions/, journal/, views/, a page.

Continuation runbook P-3a; the target is section 4 of
docs/archive/2026-12_phase-c-and-process/2026-12-14_PROPOSAL_process-and-layout-reconciliation.md. Python stdlib only.

    python -B scripts/layout/migrate_state.py move <package folder> [settings]            the report, no write
    python -B scripts/layout/migrate_state.py move <package folder> [settings] --write    the move
    python -B scripts/layout/migrate_state.py views <package folder>                      views/DECISIONS.md anew

`move` reads STATE.md as it stands at HEAD (it refuses a modified one) and writes
    decisions/<yyyy-mm>/<id>.md               one per row of the decision table, every cell verbatim under its label
    journal/STATE_<yyyy-mm>.md                the log's entries, unchanged, in the source's order
    journal/<date>_layout-v1-state-head.md    everything else, unchanged, in the source's order
    views/DECISIONS.md                        generated, one line per decision
    STATE.md                                  the empty page; a session then writes it from the head file
Text is moved as bytes and keeps the source's line ending. An existing target file is never overwritten.

Settings, where the packages differ (the defaults fit PyApp Design_Migration_V1):
    --decisions HEADING    the decision section's heading line, or `none` for a package without one
    --date-column NAME     the table's date column, or `none`: then the first date in the row is taken
    --undated DATE         the date of a row that has none; without it such a row is refused
    --id-pattern REGEX     a decision id, without its backticks
    --log HEADING          the log section's heading line
    --entry-pattern REGEX  the first line of a log entry; group 1 is its date
    --log-order ORDER      newest-first, oldest-first or mixed; refused when the dates say otherwise

The settings beyond the defaults, measured 2026-12-22 (every one was run dry, none refused):
    Design_Migration_V1  AndroidApp  --id-pattern "[A-Za-z][\w.-]*"
                         Dashboard   --id-pattern "DM-DEC-\d+"
    Garden_Planner_V1    PyApp, Dashboard
        --decisions "## Decisions" --date-column none --undated 2026-10-14 --id-pattern "GP-DEC-\d+"
        --log "## Continuation updates" --log-order oldest-first
    System_V1_Implementation    --decisions none --log "## Continuation updates" and
        --log-order oldest-first in SharedContracts and Dashboard, mixed in the other four

After the page is written run check_migration.py --page, then the static census
(scripts/harness/check_batch_packages.py) and compare its line for the package with the one from before:
the Conductor's parser reads STATE.md, and a `blocked` row counts as recorded only while one line of the
page holds its full id, a date and the word "blocked".

Exit 0 done, 2 refused (nothing was written).
"""

from __future__ import annotations

import argparse
import datetime
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True

DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
PAGE_SECTIONS = ("Status", "Running", "Holds", "Open blockers", "Open questions", "Pointers")
TITLE_LENGTH = 120


class Refused(Exception):
    pass


def git(folder: Path, *args: str) -> bytes:
    command = ["git", "--no-optional-locks", "-C", str(folder), *args]
    done = subprocess.run(command, check=False, capture_output=True)
    if done.returncode != 0:
        raise Refused(f"git {' '.join(args)}: {done.stderr.decode(errors='replace').strip()}")
    return done.stdout


def split_sections(lines: list[str]) -> list[tuple[str, int, int]]:
    """(heading line, first line, line after the last) of every `## ` section outside a code fence."""
    starts, fenced = [], False
    for number, line in enumerate(lines):
        if line.startswith("```"):
            fenced = not fenced
        elif line.startswith("## ") and not fenced:
            starts.append(number)
    ends = starts[1:] + [len(lines)]
    return [(lines[start].rstrip(), start, end) for start, end in zip(starts, ends)]


def find_section(sections: list[tuple[str, int, int]], heading: str) -> tuple[int, int]:
    found = [(start, end) for text, start, end in sections if text == heading]
    if len(found) != 1:
        raise Refused(f"{len(found)} sections are headed {heading!r}; the file has: {[s[0] for s in sections]}")
    return found[0]


def cells_of(row: str, width: int = 0, wide: int = 0) -> tuple[list[str], int]:
    """The cells of a table row, and how many pipes were taken as text.

    With more cells than `width`, first the pipes inside code spans are text; what is still over
    is a pipe in the prose of the longest column, `wide`, and is joined back into that cell.
    """
    row = row.strip()
    masked = re.sub(r"`[^`]*`", lambda m: m[0].replace("|", "\0"), row)
    cuts = [m.start() for m in re.finditer(r"(?<!\\)\|", row)]
    outside = [at for at in cuts if masked[at] == "|"]
    ends = 1 if row.endswith("|") else 0
    pipes = len(cuts)
    if width and len(cuts) - ends > width and len(outside) - ends >= width:
        cuts = outside
    surplus = len(cuts) - ends - width if width else 0
    if surplus > 0:
        del cuts[wide + 1 : wide + 1 + surplus]
    stops = cuts[1:] if ends else [*cuts[1:], len(row)]
    return [row[a + 1 : b].strip() for a, b in zip(cuts, stops)], pipes - len(cuts)


def short(text: str) -> str:
    """One line of at most TITLE_LENGTH characters, cut at a word, with no half-open markup."""
    text = " ".join(text.split())
    if len(text) <= TITLE_LENGTH:
        return text
    text = text[: TITLE_LENGTH - 2].rsplit(" ", 1)[0]
    for mark in ("`", "**"):
        if text.count(mark) % 2:
            text = text[: text.rindex(mark)].rstrip()
    return text.rstrip(" ,;:(—-") + " …"


def natural(text: str) -> list[object]:
    return [(0, int(part), "") if part.isdigit() else (1, 0, part) for part in re.split(r"(\d+)", text) if part]


def decision_files(lines, start, end, options, sha):
    """The files of the decision table, the line numbers they take, and notes for the report."""
    rows = [n for n in range(start + 1, end) if lines[n].startswith("|")]
    if len(rows) < 3:
        raise Refused("the decision section holds no table with rows")
    header, _ = cells_of(lines[rows[0]])
    if rows[1] != rows[0] + 1 or not re.fullmatch(r"[|:\-\s]+", lines[rows[1]]):
        raise Refused(f"line {rows[1] + 1} is not the table's separator")
    if options.date_column != "none" and options.date_column not in header:
        raise Refused(f"the table has no column {options.date_column!r}: {header}")
    date_at = header.index(options.date_column) if options.date_column != "none" else None
    wide = next(at for at in range(1, len(header)) if at != date_at)
    files, taken, notes, seen = {}, [], [], {}
    for number in rows[2:]:
        cells, joined = cells_of(lines[number], len(header), wide)
        name = cells[0].strip("`")
        if not re.fullmatch(options.id_pattern, name) or not re.fullmatch(r"[\w.-]+", name):
            raise Refused(f"line {number + 1}: {cells[0]!r} is no decision id")
        if name.lower() in seen:
            raise Refused(f"line {number + 1}: {name} is a second time a file name (line {seen[name.lower()]})")
        seen[name.lower()] = number + 1
        if joined:
            notes.append(
                f"{name} (line {number + 1}): {joined} unescaped pipes in a cell taken as text; look at its file"
            )
        if len(cells) != len(header):
            notes.append(f"{name} (line {number + 1}): {len(cells)} cells under {len(header)} headings")
        if date_at is not None:
            date = shown = cells[date_at]
            if not DATE.fullmatch(date):
                raise Refused(f"line {number + 1}: {date!r} in the date column")
        elif match := DATE.search(lines[number]):
            date = shown = match[0]
        elif options.undated:
            date, shown = options.undated, f"{options.undated} (the source row holds no date)"
            notes.append(f"{name} (line {number + 1}): no date in the row, {date} taken")
        else:
            raise Refused(f"line {number + 1}: {name} has no date; give --undated")
        body = [(header[at], cell) for at, cell in enumerate(cells) if at not in (0, date_at)]
        text = [
            f"# {name} — {short(body[0][1])}",
            "",
            f"**Date:** {shown}",
            "**Kind:** legacy",
            "**Status:** not classified",
            f"**By:** layout v1 STATE.md, migrated {options.date}",
            f"**Source:** STATE.md @ {sha}, line {number + 1}; paths in the text start at the package folder",
        ]
        for label, cell in body:
            text += ["", f"**{label}:** {cell}".rstrip()]
        files[f"decisions/{date[:7]}/{name}.md"] = text
        taken.append(number)
    return files, taken, notes


def log_files(lines, start, end, options, sha, package):
    """The month files of the log, the line numbers they take, and the number of entries of each month."""
    entry = re.compile(options.entry_pattern)
    starts = [n for n in range(start + 1, end) if entry.match(lines[n])]
    if not starts:
        raise Refused(f"no log entry under {options.log!r}")
    dates = [entry.match(lines[n])[1] for n in starts]
    order = "mixed"
    if dates == sorted(dates):
        order = "oldest-first"
    elif dates == sorted(dates, reverse=True):
        order = "newest-first"
    if len(set(dates)) > 1 and options.log_order != order:
        raise Refused(f"the log's dates are {order}, not {options.log_order}")
    months: dict[str, list[str]] = {}
    counts: dict[str, int] = {}
    for date, first, after in zip(dates, starts, [*starts[1:], end]):
        months.setdefault(date[:7], []).extend(lines[first:after])
        counts[date[:7]] = counts.get(date[:7], 0) + 1
    said = {"newest-first": "newest first", "oldest-first": "oldest first", "mixed": "in no strict date order"}
    files = {}
    for month, moved in months.items():
        files[f"journal/STATE_{month}.md"] = [
            f"# {package} — STATE journal {month}",
            f"*{said[options.log_order].capitalize()}, as in the source: `{options.log}` of STATE.md @ {sha}, moved",
            f"unchanged on {options.date}. History: never edited. Paths in the text start at the package folder.*",
            "",
            "---",
            *moved,
        ]
    return files, list(range(starts[0], end)), counts


def view(folder: Path, records: dict[str, list[str]], commit: str) -> list[str]:
    """views/DECISIONS.md over the given decision files."""
    now = datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%d %H:%M UTC")
    listed = []
    for path, text in records.items():
        head = re.fullmatch(r"# (\S+) — (.*)", text[0].rstrip())
        dated = next((DATE.search(line) for line in text if line.startswith("**Date:**")), None)
        if not head or not dated:
            raise Refused(f"{folder / path}: no `# <id> — <title>` line or no `**Date:**` line")
        listed.append((dated[0], natural(head[1]), f"- {head[1]} · {dated[0]} · {short(head[2])} · {path}"))
    first = f"<!-- generated by scripts/layout/migrate_state.py views from {commit} at {now}; never an input -->"
    return [first, *(line for *_, line in sorted(listed, key=lambda item: item[:2]))]


def encode(text: list[str], ending: str) -> bytes:
    body = "".join(line if line.endswith("\n") else line + ending for line in text)
    return body.encode("utf-8")


def ending_of(raw: bytes, path: Path) -> str:
    pairs, feeds = raw.count(b"\r\n"), raw.count(b"\n")
    if pairs not in (0, feeds):
        raise Refused(f"{path} mixes CRLF and LF")
    return "\r\n" if pairs else "\n"


def move(options: argparse.Namespace) -> None:
    folder: Path = options.package.resolve()
    state = folder / "STATE.md"
    raw = state.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise Refused("STATE.md starts with a byte-order mark")
    if not raw.endswith(b"\n"):
        raise Refused("STATE.md does not end with a line ending")
    ending = ending_of(raw, state)
    sha = git(folder, "rev-parse", "--short=7", "HEAD").decode().strip()
    if git(folder, "show", "HEAD:./STATE.md").replace(b"\r\n", b"\n") != raw.replace(b"\r\n", b"\n"):
        raise Refused("STATE.md differs from HEAD; commit or finish that work first")

    lines = [part + "\n" for part in raw.decode("utf-8").split("\n")[:-1]]
    sections = split_sections(lines)
    files: dict[str, list[str]] = {}
    taken: set[int] = set()
    notes: list[str] = []
    if options.decisions != "none":
        start, end = find_section(sections, options.decisions)
        files, numbers, notes = decision_files(lines, start, end, options, sha)
        taken.update(numbers)
    decisions = dict(files)
    start, end = find_section(sections, options.log)
    logs, numbers, counts = log_files(lines, start, end, options, sha, folder.name)
    files |= logs
    taken.update(numbers)

    rest = [line for number, line in enumerate(lines) if number not in taken]
    files[f"journal/{options.date}_layout-v1-state-head.md"] = [
        f"# {options.date} — {folder.name}: STATE.md before the page layout, without its decisions and its log",
        "",
        f"*STATE.md @ {sha}, moved unchanged on {options.date}. The rows of its decision table are the files under",
        "`decisions/`, the entries of its log are `journal/STATE_<yyyy-mm>.md`. History: never edited; where things",
        "stand now is the page `STATE.md`. Paths in the text start at the package folder.*",
        "",
        "---",
        *rest,
    ]
    if decisions:
        files["views/DECISIONS.md"] = view(folder, decisions, sha)
    there = [path for path in files if (folder / path).exists()]
    if there:
        raise Refused(f"already there: {there[:5]}")
    page = [f"# State — {folder.name}", "", "**As of:** <not written yet>"]
    for name in PAGE_SECTIONS:
        page += ["", f"## {name}"]

    print(f"{state}\n  at {sha}: {len(raw)} bytes, {len(lines)} lines, {'CRLF' if ending != chr(10) else 'LF'}")
    print(f"  decisions: {len(decisions)} files" + "".join(f"\n    note: {note}" for note in notes))
    print(f"  log entries: {sum(counts.values())}, {options.log_order}: {dict(sorted(counts.items()))}")
    print(f"  head: {len(rest)} lines, sections: {[text for text, *_ in sections]}")
    for path in [path for path in files if path not in decisions]:
        print(f"  {len(encode(files[path], ending)):>8} bytes  {path}")
    if not options.write:
        print("dry run: nothing written")
        return
    for path, text in files.items():
        (folder / path).parent.mkdir(parents=True, exist_ok=True)
        (folder / path).write_bytes(encode(text, ending))
    state.write_bytes(encode(page, ending))
    print(f"written: {len(files)} files and the empty page")


def views(options: argparse.Namespace) -> None:
    folder: Path = options.package.resolve()
    records = {
        path.relative_to(folder).as_posix(): path.read_text(encoding="utf-8").splitlines()
        for path in sorted(folder.glob("decisions/*/*.md"))
    }
    if not records:
        raise Refused(f"no decision file under {folder}")
    state = folder / "STATE.md"
    commit = git(folder, "rev-parse", "--short=7", "HEAD").decode().strip()
    target = folder / "views" / "DECISIONS.md"
    text = encode(view(folder, records, commit), ending_of(state.read_bytes(), state))
    target.parent.mkdir(exist_ok=True)
    target.write_bytes(text)
    print(f"written: {target}, {len(records)} decisions")


def main() -> int:
    parser = argparse.ArgumentParser(description="STATE.md to the page layout; the head of the file says how.")
    commands = parser.add_subparsers(dest="command", required=True)
    mover = commands.add_parser("move")
    mover.add_argument("package", type=Path)
    mover.add_argument("--decisions", default="## Recorded decisions")
    mover.add_argument("--date-column", default="Date")
    mover.add_argument("--undated")
    mover.add_argument("--id-pattern", default=r"DMD-\d+")
    mover.add_argument("--log", default="## Continuation log (newest first)")
    mover.add_argument("--entry-pattern", default=r"- (?:\*\*)?(\d{4}-\d{2}-\d{2})")
    mover.add_argument("--log-order", default="newest-first", choices=("newest-first", "oldest-first", "mixed"))
    mover.add_argument("--date", default=datetime.date.today().isoformat(), help="the migration's date")
    mover.add_argument("--write", action="store_true")
    mover.set_defaults(run=move)
    viewer = commands.add_parser("views")
    viewer.add_argument("package", type=Path)
    viewer.set_defaults(run=views)
    options = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        options.run(options)
    except (Refused, OSError, UnicodeDecodeError) as problem:
        print(f"layout: refused: {problem}")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
