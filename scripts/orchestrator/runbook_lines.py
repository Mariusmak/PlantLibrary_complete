"""The queue lines of the open program's runbook, read with the driver's own parser and view.

    python scripts/orchestrator/runbook_lines.py check          every line: its form, its id, what it requires, and
                                                                 whether some order of steps can start it
    python scripts/orchestrator/runbook_lines.py emit ID [ID…]  a line as it goes into its queue
    python scripts/orchestrator/runbook_lines.py placed         which lines stand in a queue, and which differ there

It reads and never writes: the runbook, the seven queues, the sources of the carried lines. Exit 0 pass, 1
findings, 2 could not run; one verdict line at the end. `--runbook PATH` names another runbook, `--root PATH`
another checkout.

What it takes from the runbook (docs/plans/2026-12-30_PROMPTS_master-runbook.md):

- a **new line**: every row `| todo | <id> | <kind> | … |` of eight cells, wherever it stands; the wave is read from
  the entry above it, ``- **`<id>`** (wave <n>``;
- a **carried line**: a table row ``| `<id>` | runbook · order · ideas · admin | stays · read again | <read against>
  | <requires> | <sentence keys> |``. Its text is the row `| todo | <id> |` of its source; the requires cell of the
  runbook replaces the source's when it is not empty, and the sentences of its keys are added to the note in their
  order, with `{line}` filled from "read against";
- a **sentence**: a table row ``| `S-<KEY>` | <text> |``. The sentence `S-OPEN` closes every carried line that does
  not say "delegation of 2026-12-24" yet;
- a **changed text**: a table row ``| `<id>` | strike | <text> | put | <text> |``: the text of the source's note
  that is replaced before anything is added.

The check appends every line that no queue has yet to its suite's queue in memory, takes the lines that stand as
`skip` with the note "held 2026-12-30" as open (their plan acts set them back), and asks the driver's view for the
lines that no order of steps could start. Then it asks once more with the held lines as they stand, which is what
`drive.py dry-run` sees: a line of the runbook that only then can never start requires a held line itself, and is a
finding too, for that line may be replaced and never come back. It requires `<plan id>*` of the act that takes the
held line up instead.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import drive  # noqa: E402
import suites  # noqa: E402

RUNBOOK = "docs/plans/2026-12-30_PROMPTS_master-runbook.md"
SOURCES = {
    "runbook": "docs/plans/2026-12-24_PROMPTS_master-runbook.md",
    "order": "docs/plans/2026-12-25_PROPOSAL_features/order/QUEUE_LINES.md",
    "ideas": "docs/plans/2026-12-25_PROPOSAL_features/ideas/QUEUE_LINES.md",
    "admin": "docs/plans/2026-12-25_PROPOSAL_features/admin/QUEUE_LINES.md",
}
NOTE_MOST = 1500  # a new line's note; a carried line keeps the length it has
HELD = "held 2026-12-30"
NEW = re.compile(r"^\s*(\| todo \| (\S+) \| (?:plan|task|batch|operator|repin) \|.*\|)\s*$")
WAVE = re.compile(r"^- \*\*`([A-Z0-9]+-[A-Z]?\d+)`\*\* \(wave (\d)")
CARRIED = re.compile(
    r"^\| `([A-Z0-9]+-P\d+)` \| (runbook|order|ideas|admin) \| (stays|read again) \| ([^|]*) \| ([^|]*) \| ([^|]*) \|\s*$"
)
SENTENCE = re.compile(r"^\| `(S-[A-Z0-9]+)` \| (.*) \|\s*$")
STRIKE = re.compile(r"^\| `([A-Z0-9]+-P\d+)` \| strike \| (.*) \| put \| (.*) \|\s*$")
CLOSING, DELEGATED = "S-OPEN", "delegation of 2026-12-24"


class Problem(Exception):
    """The check could not run."""


def cells_of(row: str) -> list[str]:
    return suites.split_cells(row)


def row_of(cells: list[str]) -> str:
    return "| " + " | ".join(cells) + " |"


def names(cell: str) -> list[str]:
    return [x.strip().strip("`") for x in cell.split(",") if x.strip() not in ("", "-")]


class Program:
    """The runbook's lines: new ones as written, carried ones put together from their sources."""

    def __init__(self, root: Path, runbook: Path) -> None:
        self.root = root
        self.name = runbook.relative_to(root).as_posix() if runbook.is_relative_to(root) else str(runbook)
        self.found: list[str] = []
        if not runbook.is_file():
            raise Problem(f"no runbook at {runbook}")
        text = runbook.read_text(encoding="utf-8")
        self.new: dict[str, list[str]] = {}
        self.wave: dict[str, int] = {}
        self.carried: dict[str, dict[str, str]] = {}
        self.sentences: dict[str, str] = {}
        self.strikes: dict[str, tuple[str, str]] = {}
        for raw in text.splitlines():
            if hit := WAVE.match(raw):
                self.wave[hit[1]] = int(hit[2])
            if hit := NEW.match(raw):
                cells = cells_of(hit[1])
                if len(cells) != len(suites.CELLS):
                    self.found.append(f"{hit[2]}: {len(cells)} cells, not {len(suites.CELLS)} (a | in the note?)")
                elif hit[2] in self.new:
                    self.found.append(f"{hit[2]}: twice in the runbook")
                else:
                    self.new[hit[2]] = cells
            if hit := CARRIED.match(raw):
                if hit[1] in self.carried:
                    self.found.append(f"{hit[1]}: carried twice")
                self.carried[hit[1]] = {
                    "from": hit[2],
                    "verdict": hit[3],
                    "against": hit[4].strip(),
                    "requires": hit[5].strip().replace("`", ""),
                    "key": hit[6].strip().strip("`"),
                }
            if hit := SENTENCE.match(raw):
                self.sentences[hit[1]] = hit[2].strip()
            if hit := STRIKE.match(raw):
                self.strikes[hit[1]] = (hit[2].strip(), hit[3].strip())
        self.source: dict[str, dict[str, list[str]]] = {}
        for name, path in SOURCES.items():
            rows: dict[str, list[str]] = {}
            file = root / path
            for raw in file.read_text(encoding="utf-8").splitlines() if file.is_file() else []:
                if hit := NEW.match(raw):
                    rows.setdefault(hit[2], cells_of(hit[1]))
            self.source[name] = rows

    def line(self, ident: str) -> list[str]:
        """The eight cells of a line as it goes into its queue."""
        if ident in self.new:
            return list(self.new[ident])
        if ident not in self.carried:
            raise Problem(f"the runbook has no line {ident}")
        how = self.carried[ident]
        cells = self.source[how["from"]].get(ident)
        if cells is None or len(cells) != len(suites.CELLS):
            raise Problem(f"{ident}: no row of eight cells in {SOURCES[how['from']]}")
        cells = list(cells)
        if how["requires"] not in ("", "-"):
            cells[6] = how["requires"]
        if ident in self.strikes:
            strike, put = self.strikes[ident]
            if cells[7].count(strike) == 1:
                cells[7] = cells[7].replace(strike, put)
            elif put not in cells[7]:
                raise Problem(f"{ident}: the text to strike is not in the note of its source")
        against = how["against"].replace("`", "").replace("*", "")
        for key in names(how["key"]):
            sentence = self.sentences.get(key)
            if sentence is None:
                raise Problem(f"{ident}: the runbook has no sentence {key}")
            cells[7] = cells[7].rstrip() + " " + sentence.replace("{line}", against)
        if CLOSING in self.sentences and DELEGATED not in cells[7]:
            cells[7] = cells[7].rstrip() + " " + self.sentences[CLOSING]
        return cells

    def ids(self) -> list[str]:
        return [*self.new, *self.carried]


def suite_of(ident: str, owner: dict[str, str]) -> str | None:
    found = suites.ID.match(ident)
    if not found:
        return None
    return suites.SUPER if found[1] == suites.TASKS else owner.get(found[1])


def view_with(program: Program, cfg: drive.Config) -> tuple[drive.View, drive.View, dict[str, str], set[str]]:
    """The driver's view over the real queues, with the lines that no queue has yet appended in memory: the
    held lines taken as open, and once more as they stand."""
    owner: dict[str, str] = {}
    for suite in cfg.suites():
        owner.update(dict.fromkeys(suites.packages(cfg.repo(suite)), suite))
    real = suites.queue
    placed = {x.id for lane in cfg.lanes() for x in real(lane, cfg.repo(lane))}
    extra: dict[str, list[str]] = {}
    for ident in program.ids():
        if ident in placed:
            continue
        suite = suite_of(ident, owner)
        if suite is None:
            program.found.append(f"{ident}: no suite has the prefix of this id")
            continue
        try:
            extra.setdefault(suite, []).append(row_of(program.line(ident)))
        except Problem as error:
            program.found.append(str(error))

    held_too = True

    def queue(suite: str, root: Path) -> list[suites.Line]:
        text = (root / suites.QUEUE).read_text(encoding="utf-8")
        if held_too:
            text = re.sub(rf"^\| skip (\| \S+ \| batch \|.*\| {HELD})", r"| todo \1", text, flags=re.M)
        text += "\n" + "\n".join(extra.get(suite, [])) + "\n"
        return suites.parse_queue(suite, text, {} if suite == suites.SUPER else suites.packages(root))

    suites.queue = queue
    try:
        view = drive.View(cfg, {"lanes": {}})
        held_too = False
        as_is = drive.View(cfg, {"lanes": {}})
    finally:
        suites.queue = real
    return view, as_is, owner, placed


def check(program: Program, cfg: drive.Config) -> int:
    view, as_is, owner, placed = view_with(program, cfg)
    for suite, error in view.errors.items():
        program.found.append(f"{suite}: {error}")
    both = set(program.new) & set(program.carried)
    program.found += [f"{x}: a new line and a carried line" for x in sorted(both)]
    known = {x.id for lines in view.queues.values() for x in lines}
    for ident in program.ids():
        try:
            cells = program.line(ident)
        except Problem as error:
            if str(error) not in program.found:
                program.found.append(str(error))
            continue
        if "|" in cells[7]:
            program.found.append(f"{ident}: a | in the note")
        if ident in program.new and len(cells[7]) > NOTE_MOST:
            program.found.append(f"{ident}: a note of {len(cells[7])} characters, more than {NOTE_MOST}")
        if ident in program.new and ident not in program.wave and suite_of(ident, owner) != suites.SUPER:
            program.found.append(f"{ident}: no entry with its wave above the line")
        for need in names(cells[6]):
            bare = need.rstrip("*")
            if bare in program.new and ident in program.new:
                if program.wave.get(bare, 0) > program.wave.get(ident, 9):
                    program.found.append(f"{ident} (wave {program.wave[ident]}) requires {bare} of a later wave")
            if bare in known:
                continue
            why = view.unmet(need)
            if why.startswith("no ") or "takes a *" in why:
                program.found.append(f"{ident} requires {need}: {why}")
    dead = view.dead_ends() if not view.errors else {}
    mine = set(program.ids())
    for ident, why in dead.items():
        if ident in mine:
            program.found.append(f"{ident} can never start: {why}")
    waits = as_is.dead_ends() if not as_is.errors else {}
    for ident, why in waits.items():
        if ident in mine and ident not in dead:
            program.found.append(
                f"{ident} can start only when a held line is set back, and dry-run says never: {why}; "
                "it requires the <plan id>* that takes the held line up instead"
            )
    for row in program.found:
        print(row)
    others = sorted(set(dead) - mine)
    print(
        f"{len(program.new)} new lines, {len(program.carried)} carried lines; {len(mine & placed)} stand in a queue; "
        f"open lines of today that no order of steps can start: {', '.join(others) or 'none'}"
    )
    word = "fail" if program.found else "pass"
    print(f"runbook_lines: {word} — {len(program.found)} finding(s) over {len(mine)} lines of {program.name}")
    return 1 if program.found else 0


def placed(program: Program, cfg: drive.Config) -> int:
    lines = {x.id: x for lane in cfg.lanes() for x in suites.queue(lane, cfg.repo(lane))}
    waits = []
    for ident in program.ids():
        if ident not in lines:
            waits.append(ident)
            continue
        there, here = lines[ident], program.line(ident)
        differs = []
        if set(there.requires) != set(names(here[6])):
            differs.append("requires")
        if " ".join(there.note.split()) != " ".join(here[7].split()):
            differs.append("note")
        print(f"{ident}: {there.status}{'; differs in its ' + ' and '.join(differs) if differs else ''}")
    print(f"not in a queue yet ({len(waits)}): {', '.join(waits) or 'none'}")
    print(f"runbook_lines: pass — {len(program.ids()) - len(waits)} of {len(program.ids())} lines stand in a queue")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("check", "emit", "placed"))
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--root", type=Path, default=HERE.parent.parent)
    parser.add_argument("--runbook", type=Path)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        program = Program(root, (root / args.runbook).resolve() if args.runbook else root / RUNBOOK)
        cfg = drive.Config(root)
        if args.command == "emit":
            for ident in args.ids:
                print(row_of(program.line(ident)))
            return 0
        return check(program, cfg) if args.command == "check" else placed(program, cfg)
    except (Problem, suites.QueueError, OSError) as error:
        print(f"runbook_lines: error — could not run: {error}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
