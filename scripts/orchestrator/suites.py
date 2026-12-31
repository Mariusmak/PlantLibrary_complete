"""What the driver reads of a suite, without git and without a model: its queue, its packages, a
batch's rows with their status, and whether a batch file has the form a script can read.

``implementation/QUEUE.md`` is a Markdown page; its table lines are the queue, eight cells each::

    | status | id | kind | model | effort | locks | requires | note |

The page's head explains the cells to whoever adds a line. A batch is read in both forms: the old
three files (``BATCH_PLAN.md`` for its rows, ``TASK_CHECKLIST.md`` for their status) and the one
file ``batches/<KEY>.md``.
"""

from __future__ import annotations

import re
import tomllib
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass
from pathlib import Path

QUEUE = "implementation/QUEUE.md"
KINDS = {"batch": "B", "plan": "P", "repin": "R", "operator": "O", "task": ""}
SESSIONS = ("batch", "plan", "task")  # the kinds that start a session
MODELS = {
    "opus": "claude-opus-5-6",
    "sonnet": "claude-sonnet-5-6",
    "fable": "claude-fable-5-2",
}
EFFORTS = ("high", "xhigh", "max")  # superproject CLAUDE.md, session rule 1: high or above
LOCKS = ("STACK", "EMULATOR", "DESKTOP", "SCREEN")  # one holder each
SHARED = "STACK-R"  # the stack beside others: for a step whose specs have a garden of their own
ALONE = "ALONE"  # a task's: no other lane has a step while it runs
SUPER = "Super"  # the superproject's lane
TASKS = "SUP"  # its ids: SUP-6
OWN_IDS = 51  # the driver's own plan and operator lines count from here; people's ids stay below
STATES = ("todo", "done", "skip")
ROW_STATES = ("todo", "done", "blocked", "gated", "deferred", "needs-reverify")
CELLS = ("status", "id", "kind", "model", "effort", "locks", "requires", "note")
HEAD_LINES = ("Goal", "Requires", "Model", "Locks", "Real tier", "Notes")
ROW_LINES = ("Files", "Task", "Done when", "Validation")

ID = re.compile(r"^([A-Z][A-Z0-9]*)-([BPRO]?)(\d+[a-z]?)(\.\d+)?$")
ROW_ID = re.compile(r"`([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+)`")
ROW_HEAD = re.compile(r"^## Row ([A-Z][A-Z0-9-]+) \[([^\]]+)\]\s*$")


class QueueError(Exception):
    """A file is not in the form the driver needs."""


@dataclass(frozen=True)
class Line:
    suite: str
    number: int
    status: str
    id: str
    kind: str
    model: str
    effort: str
    locks: tuple[str, ...]
    requires: tuple[str, ...]
    note: str

    @property
    def state(self) -> str:
        return self.status.split()[0]

    @property
    def key(self) -> str:
        """The id without a repeat's number: ``PY1-B14.2`` runs the batch ``PY1-B14`` again."""
        return re.sub(r"\.\d+$", "", self.id)

    @property
    def prefix(self) -> str:
        return self.id.rsplit("-", 1)[0]

    @property
    def repeat(self) -> bool:
        return self.id != self.key


def replaced_by(note: str) -> list[str]:
    """The keys that the note of a skipped line names as those in its place: ``replaced by PY2-B31, PY2-B32``.
    The words are rule 3's of the open program's runbook, which has a plan act write them."""
    key = r"[A-Z][A-Z0-9]*-[BPRO]?\d+[a-z]?(?:\.\d+)?\b"
    found = re.search(rf"\breplaced by ({key}(?:(?:,| and|, and) {key})*)", note.replace("`", ""))
    return re.findall(key, found[1]) if found else []


# ------------------------------------------------------------------------------- the queue


def split_cells(raw: str) -> list[str]:
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", raw.strip())[1:-1]]


def _names(cell: str) -> tuple[str, ...]:
    return tuple(n for n in re.split(r"[,\s]+", cell.replace("`", "")) if n and n != "-")


def parse_queue(suite: str, text: str, prefixes: Mapping[str, str]) -> list[Line]:
    lines: list[Line] = []
    for number, raw in enumerate(text.splitlines(), 1):
        if not raw.lstrip().startswith("|"):
            continue
        cells = split_cells(raw)
        if [c.lower() for c in cells] == list(CELLS) or all(re.fullmatch(r":?-+:?", c) for c in cells):
            continue
        lines.append(_line(suite, number, cells, prefixes))
    seen: set[str] = set()
    for line in lines:
        if line.id in seen:
            raise QueueError(f"line {line.number}: the id {line.id} stands twice; a repeat gets .2")
        seen.add(line.id)
    return lines


def _line(suite: str, number: int, cells: list[str], prefixes: Mapping[str, str]) -> Line:
    def bad(what: str) -> QueueError:
        return QueueError(f"line {number}: {what}")

    if len(cells) != len(CELLS):
        raise bad(f"{len(cells)} cells, not the eight {' / '.join(CELLS)}")
    status, ident, kind, model, effort, locks_cell, requires_cell, note = cells
    ident = ident.strip("`")
    words = status.split()
    if not words or words[0] not in STATES or (words[0] == "done") != (len(words) == 2):
        raise bad(f"the status is {status!r}, not todo, done <sha> or skip")
    found = ID.match(ident)
    if kind not in KINDS:
        raise bad(f"unknown kind {kind!r}; the kinds are {', '.join(KINDS)}")
    if not found or found[2] != KINDS[kind]:
        raise bad(f"the id of a {kind} line has the form <prefix>-{KINDS[kind]}<nn>, not {ident!r}")
    if suite == SUPER:
        if kind not in ("task", "operator") or found[1] != TASKS:
            raise bad(f"{ident}: the superproject's queue has tasks and operator lines, {TASKS}-<n> and {TASKS}-O<nn>")
    elif kind == "task":
        raise bad(f"{ident}: a task stands in the superproject's queue only")
    elif found[1] not in prefixes:
        raise bad(f"{ident}: scripts/gate.toml [records] has no package for the prefix {found[1]}")
    if kind in SESSIONS:
        if model not in MODELS or effort not in EFFORTS:
            raise bad(f"{ident}: model {model!r}, effort {effort!r}; {'/'.join(MODELS)} at high or above")
    elif model != "-" or effort != "-":
        raise bad(f"{ident}: a {kind} line starts no session, its model and effort are -")
    locks = _names(locks_cell)
    known = (*LOCKS, SHARED, *([ALONE] if kind == "task" else []))
    unknown = [name for name in locks if name not in known]
    if unknown:
        raise bad(f"{ident}: unknown lock {unknown[0]!r}; the locks are {', '.join(known)}")
    if SHARED in locks and "STACK" in locks:
        raise bad(f"{ident}: STACK is the whole stack, {SHARED} a share of it: name one of them")
    if kind != "batch" and not note:
        raise bad(f"{ident}: a {kind} line says in its note what is to be done")
    return Line(suite, number, status, ident, kind, model, effort, locks, _names(requires_cell), note)


def held_by(name: str, held: Mapping[str, str]) -> str:
    """Who keeps a line from the lock ``name``: ``STACK`` waits for every share of the stack, a share
    only for a whole one. Empty when nobody does."""
    if name == "STACK":
        return held.get("STACK") or held.get(SHARED, "")
    return held.get("STACK" if name == SHARED else name, "")


def uses_stack(locks: Iterable[str]) -> bool:
    return any(name in ("STACK", SHARED) for name in locks)


def next_id(lines: Iterable[Line], prefix: str, letter: str) -> str:
    """A free id for a line that the driver writes itself."""
    found = (ID.match(line.id) for line in lines if line.prefix == prefix)
    taken = [int(re.sub(r"\D", "", m[3])) for m in found if m and m[2] == letter]
    return f"{prefix}-{letter}{max([OWN_IDS - 1, *taken]) + 1:02d}"


def insert_lines(path: Path, rows: Iterable[str], after: str = "") -> None:
    """Put new lines behind the line ``after``; without one before the first open line, or behind the
    last line there is. Every other byte of the file stays."""
    with path.open(encoding="utf-8", newline="") as f:
        text = f.read()
    end = "\r\n" if "\r\n" in text else "\n"
    old = text.splitlines(keepends=True)
    at, first_open = 0, None
    for i, raw in enumerate(old):
        cells = split_cells(raw) if raw.lstrip().startswith("|") else []
        if len(cells) == len(CELLS):
            at = i + 1 if not after or cells[1].strip("`") == after else at
            if first_open is None and cells[0] == "todo":
                first_open = i
    if not after and first_open is not None:
        at = first_open
    if not at:
        raise QueueError(f"{path.name} has no {f'line {after}' if after else 'table'}")
    if not old[at - 1].endswith(("\n", "\r")):
        old[at - 1] += end
    old[at:at] = [row + end for row in rows]
    with path.open("w", encoding="utf-8", newline="") as f:
        f.write("".join(old))


def set_status(path: Path, ident: str, status: str) -> None:
    """Replace the first cell of one line; every other byte of the file stays."""
    with path.open(encoding="utf-8", newline="") as f:
        rows = f.read().splitlines(keepends=True)
    for i, raw in enumerate(rows):
        if raw.lstrip().startswith("|"):
            cells = split_cells(raw)
            if len(cells) == len(CELLS) and cells[1].strip("`") == ident:
                rows[i] = re.sub(r"^(\s*\|)[^|]*\|", lambda m: f"{m[1]} {status} |", raw, count=1)
                break
    else:
        raise QueueError(f"{path.name} has no line {ident}")
    with path.open("w", encoding="utf-8", newline="") as f:
        f.write("".join(rows))


# ---------------------------------------------------------------------------- the packages


def packages(root: Path) -> dict[str, str]:
    """A batch key's prefix -> its package folder, as ``scripts/gate.toml`` names them."""
    path = root / "scripts" / "gate.toml"
    if not path.is_file():
        raise QueueError("no scripts/gate.toml")
    records = tomllib.loads(path.read_text(encoding="utf-8")).get("records", {})
    return {prefix: str(Path(folder).parent.as_posix()) for prefix, folder in records.items()}


def queue(suite: str, root: Path) -> list[Line]:
    path = root / QUEUE
    if not path.is_file():
        raise QueueError(f"no {QUEUE}")
    return parse_queue(suite, path.read_text(encoding="utf-8"), {} if suite == SUPER else packages(root))


# ------------------------------------------------------------------ a task and its prompt block

TASK_NOTE = re.compile(r'^`?([^\s"`]+\.md)`?\s+"([^"]+)"\s*(?:;\s*(.*))?$')


def task_note(note: str) -> tuple[str, str, str]:
    """``(the PROMPTS file, the heading, the remark)`` of a note ``<path>.md "<heading>"; <remark>``."""
    found = TASK_NOTE.match(note)
    if not found:
        raise QueueError('the note of a task names its prompt as <path>.md "<heading>", then "; " and a remark')
    return found[1], found[2], found[3] or ""


def prompt_block(root: Path, note: str) -> str:
    """The first fenced block under the heading that the note names: the whole prompt of the task. The
    heading may be cut before its dash: ``SUP-6`` means ``SUP-6 — what no gate sees``."""
    name, wanted, _ = task_note(note)
    path = root / name
    if not path.is_file():
        raise QueueError(f"{name} is not there")
    fence, here, found = "", False, 0
    body: list[str] | None = None
    block: list[str] = []
    for row in path.read_text(encoding="utf-8").splitlines():
        if fence:
            if row.startswith(fence) and not row.strip(fence[0] + " "):
                fence, body = "", None
            elif body is not None:
                body.append(row)
        elif mark := re.match(r"^(`{3,}|~{3,})", row):
            fence = mark[1]
            if here:
                here, body = False, block
        elif head := re.match(r"^#+ (.*?)\s*$", row):
            here = head[1] == wanted or head[1].startswith(f"{wanted} — ")
            found += here
    if found != 1 or not block:
        what = f"{found} headings" if found != 1 else "no fenced block under the heading"
        raise QueueError(f"{name} has {what} {wanted!r}")
    return "\n".join(block).strip()


def ledger_status(path: Path, ident: str) -> str:
    """What the ledger of a PROMPTS file says of a step: the last cell of its row ``| `<id>` | ... |``."""
    status = ""
    for raw in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        if raw.startswith(f"| `{ident}` |"):
            status = split_cells(raw)[-1]
    return status


def _sections(text: str) -> Iterator[tuple[str, str]]:
    """Each ``## `` heading outside a code fence with its section's text, the heading included."""
    fence = ""
    head: str | None = None
    body: list[str] = []
    for row in text.splitlines():
        mark = re.match(r"^(`{3,}|~{3,})", row)
        if mark and not fence:
            fence = mark[1]
        elif fence and row.startswith(fence) and not row.strip(fence[0] + " "):
            fence = ""
        elif not fence and row.startswith("## "):
            if head is not None:
                yield head, "\n".join(body)
            head, body = row, []
        body.append(row)
    if head is not None:
        yield head, "\n".join(body)


def checklist(package: Path) -> dict[str, str]:
    """Row -> status over a package's old checklist."""
    path = package / "TASK_CHECKLIST.md"
    rows: dict[str, str] = {}
    if path.is_file():
        for raw in path.read_text(encoding="utf-8").splitlines():
            found = re.match(r"^\|\s*`?([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+)`?\s*\|\s*([^|]*?)\s*\|", raw)
            if found:
                rows[found[1]] = found[2]
    return rows


def batch_file_rows(path: Path) -> dict[str, str]:
    heads = (ROW_HEAD.match(head) for head, _ in _sections(path.read_text(encoding="utf-8")))
    return {found[1]: found[2] for found in heads if found}


def package_rows(package: Path) -> dict[str, str]:
    """Row -> status over a whole package, both forms."""
    rows = checklist(package)
    for path in sorted((package / "batches").glob("*.md")):
        rows.update(batch_file_rows(path))
    return rows


def batch_rows(root: Path, key: str) -> dict[str, str]:
    """The rows of one batch with their status. Raises when the package does not have the batch."""
    folder = packages(root).get(key.rsplit("-B", 1)[0])
    if folder is None:
        raise QueueError(f"no package for the batch key {key}")
    package = root / folder
    new = package / "batches" / f"{key}.md"
    if new.is_file():
        rows = batch_file_rows(new)
        if not rows:
            raise QueueError(f"{folder}/batches/{key}.md has no '## Row <ID> [<status>]' heading")
        return rows
    plan = package / "BATCH_PLAN.md"
    text = plan.read_text(encoding="utf-8") if plan.is_file() else ""
    for head, body in _sections(text):
        if re.match(rf"^## Batch {re.escape(key)}(?=\s|$)", head):
            found = re.search(r"^\*\*Primary rows:\*\*(.*(?:\n(?!\s*\n|\*\*).*)*)", body, re.M)
            ids = ROW_ID.findall(found[1]) if found else []
            if not ids:
                raise QueueError(f"{folder}/BATCH_PLAN.md: batch {key} names no primary rows")
            status = checklist(package)
            return {ident: status.get(ident, "missing") for ident in dict.fromkeys(ids)}
    raise QueueError(f"{folder} has no batch {key}")


def batch_requires(root: Path, key: str) -> set[str]:
    """The rows and batches that a batch's own text wants done first: the ``requirements`` cells of its open
    rows, or the ``**Requires:**`` line of its file. Ids that a text names in passing are among them."""
    package = root / packages(root)[key.rsplit("-B", 1)[0]]
    new = package / "batches" / f"{key}.md"
    if new.is_file():
        text = " ".join(re.findall(r"^\*\*Requires:\*\*(.*)$", new.read_text(encoding="utf-8"), re.M))
    else:
        rows = {row for row, status in batch_rows(root, key).items() if first_word(status) != "done"}
        path, column, wanted = package / "TASK_CHECKLIST.md", -1, []
        for raw in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
            cells = split_cells(raw) if raw.startswith("|") else []
            if cells and cells[0] == "ID":
                column = cells.index("requirements") if "requirements" in cells else -1
            elif column >= 0 and len(cells) > column and cells[0].strip("`") in rows:
                wanted.append(cells[column])
        text = " ".join(wanted)
    return set(ROW_ID.findall(text))


def first_word(status: str) -> str:
    return re.split(r"[\s(:—–]", status.strip(), maxsplit=1)[0].strip("`*") or "missing"


# ---------------------------------------------------------------------- the batch-file form


def batch_file_problems(path: Path) -> list[str]:
    """What keeps a script from reading ``batches/<KEY>.md`` (``plan-batch``, section 4)."""
    text = path.read_text(encoding="utf-8")
    first = text.splitlines()[0] if text.strip() else ""
    problems = []
    if not re.match(rf"^# Batch {re.escape(path.stem)} — \S", first):
        problems.append(f"the first line is not '# Batch {path.stem} — <title>'")
    sections = list(_sections(text))
    head = text[: text.find("\n## ")] if sections else text
    fields = {
        name: found[1].strip()
        for name in HEAD_LINES
        if (found := re.search(rf"^\*\*{name}:\*\*(.*)$", head, re.M))
    }
    problems += [f"the head has no **{name}:** line" for name in HEAD_LINES if not fields.get(name)]
    if fields.get("Model") and fields["Model"].strip("`") not in MODELS:
        problems.append(f"**Model:** is one word of {', '.join(MODELS)}")
    locks = _names(fields.get("Locks", ""))
    if locks and locks != ("none",) and any(name not in (*LOCKS, SHARED) for name in locks):
        problems.append(f"**Locks:** is none, or of {' '.join((*LOCKS, SHARED))}")
    rows: list[str] = []
    for title, body in sections:
        if not title.startswith("## Row"):
            continue
        found = ROW_HEAD.match(title)
        if not found or first_word(found[2]) not in ROW_STATES:
            problems.append(f"not of the form '## Row <ID> [<status>]': {title}")
            continue
        rows.append(found[1])
        problems += [
            f"row {found[1]} has no **{name}:** line"
            for name in ROW_LINES
            if not re.search(rf"^\*\*{name}:\*\*", body, re.M)
        ]
        if not re.search(r"^\*\*Validation:\*\*.*\n\s*```\w*\n\s*\S[\s\S]*?^```", body, re.M):
            problems.append(f"row {found[1]} has no command block under **Validation:**")
    if not rows:
        problems.append("no '## Row <ID> [<status>]' section")
    problems += [f"row {ident} stands twice" for ident in dict.fromkeys(rows) if rows.count(ident) > 1]
    if not any(title.strip() == "## Outcome" for title, _ in sections):
        problems.append("no '## Outcome' section")
    return problems
