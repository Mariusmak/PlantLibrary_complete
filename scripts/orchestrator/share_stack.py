"""The suites' part of step SUP-4: which open queue lines may hold ``STACK-R`` in place of ``STACK``, and the
head of each queue, which says what a line may say. For the orchestrator, at a border.

    python scripts/orchestrator/share_stack.py <Suite>            what it would change, and why each line stays
    python scripts/orchestrator/share_stack.py <Suite> --write    change implementation/QUEUE.md and commit it

One suite a call. It keeps the file's line endings, commits by path and never pushes: the push of the
suite and the gitlink are the caller's. It refuses a suite whose lane has a step at work, whose tree has
changes or which is not on ``main``. A second call changes nothing.

``READ`` is what the specs of each line say, read on 2026-12-24. A line gets ``STACK-R`` only when everything
it runs on the stack happens in a garden that it makes for itself; a line that is not in the list was
not read, and keeps ``STACK``.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import drive
import suites

SEEDED = "its specs work in the seeded garden 'Test Backyard Garden'"
LIVE = "it runs the step `live`, whose specs write into the seeded garden"
SERVER = "a Server step changes, restarts or migrates what the stack runs"
UNSAID = "its text names no garden of its own: in doubt the whole stack"
READ: dict[str, tuple[bool, str]] = {
    # PyApp: tests/stack: test_sync_push_stack, test_sync_conflict_stack, test_first_sync_stack
    "PYDM1-B57": (False, UNSAID),
    "PYDM1-B58": (False, UNSAID),
    "PYDM1-B29": (False, UNSAID),
    "PY1-B00": (False, "it requires the seeded garden (`verify-stack` `seed`)"),
    "PY1-B01": (False, SEEDED),
    "PY1-B02": (False, SEEDED),
    "PY1-B10": (False, UNSAID),
    "PY1-B12": (False, "it writes into no garden, but it revokes the account's grants: in doubt the whole stack"),
    "SV1-B21": (False, SERVER),
    "SV1-B22": (False, SERVER),
    "SV1-B23": (False, SERVER),
    "SV1-B00": (False, SERVER),
    # AndroidApp: every *StackTest takes the first garden of the account
    "AN1-B25": (False, "its device tests take the account's first garden, the seeded one"),
    "AN1-B10": (False, "its device tests take the account's first garden, the seeded one"),
    # Dashboard: WD1-B24 makes the seeded garden the rule of the live specs
    **dict.fromkeys(("WD1-B24", "WD1-B25", "WD1-B26", "WD1-B27", "WGP1-B14", "WDM1-B51", "WDM1-B52"), (False, LIVE)),
    "WD1-B05.2": (False, "the design audit reads the live pages of the seeded garden"),
    "WDM1-B36": (False, LIVE),
    # Workspace: the smoke has gardens of its own, 'Smoke web' and 'Smoke desktop'
    **dict.fromkeys(("SY1-B10", "SY1-B11", "SY1-B12", "SY1-B04"), (False, "the smoke restarts `api` and `worker` first")),
}
HEAD = {
    "locks": """\
- **locks**: `STACK`, `EMULATOR`, `DESKTOP`, `SCREEN`, one holder each on this machine, held from start to end. `STACK-R` in
  place of `STACK` is a share of the stack: any number at once, and `STACK` waits for all of them. Only for a batch whose
  specs make a garden of their own and which restarts, migrates and seeds nothing; in doubt `STACK`.
""",
    "requires": """\
- **requires**: ids of any suite. A line's id is met when the line is `done`; a batch without a line when all its rows are;
  a row when it is `done`; `<plan id>*` when that plan act and every line it wrote are. A line of the operator holds up a
  repeat (`.2`), never the first run of a batch: that one does the rest and leaves the row open.
""",
}


def new_text(text: str, suite: str, prefixes: dict[str, str]) -> tuple[str, list[str]]:
    """The queue with the shares and the head of today, and what was said on the way."""
    said = []
    for line in suites.parse_queue(suite, text, prefixes):
        if line.state != "todo" or "STACK" not in line.locks:
            continue
        shared, why = READ.get(line.id, (False, "not read"))
        said.append(f"{line.id:<12}{'STACK -> STACK-R' if shared else 'STACK stays'}: {why}")
        if shared:
            rows = text.splitlines(keepends=True)
            raw = rows[line.number - 1]
            parts = re.split(r"(?<!\\)\|", raw)
            parts[6] = re.sub(r"\bSTACK\b", suites.SHARED, parts[6])
            rows[line.number - 1] = "|".join(parts)
            text = "".join(rows)
    for name, bullet in HEAD.items():
        found = re.search(rf"^- \*\*{name}\*\*:.*\n(?:  .*\n)*", text, re.M)
        if not found:
            said.append(f"the head has no line - **{name}**: it stays as it is")
        elif found[0] != bullet:
            text = text.replace(found[0], bullet)
            said.append(f"the head's {name} line gets the grammar of SUP-4")
    return text, said


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("suite")
    parser.add_argument("--write", action="store_true", help="change the queue and commit it; else only say what would change")
    parser.add_argument("--root", type=Path, default=drive.ROOT, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    cfg = drive.Config(args.root.resolve())
    if args.suite not in cfg.suites():
        print(f"STOP  no suite {args.suite}; the suites are {', '.join(cfg.suites())}")
        return 1
    repo = cfg.repo(args.suite)
    path = repo / suites.QUEUE
    raw = path.read_bytes().decode("utf-8")
    old = raw.replace("\r\n", "\n")
    prefixes = suites.packages(repo)
    text, said = new_text(old, args.suite, prefixes)
    before, after = (suites.parse_queue(args.suite, each, prefixes) for each in (old, text))
    assert [(x.id, x.status, x.requires, x.note) for x in before] == [(x.id, x.status, x.requires, x.note) for x in after]
    print("\n".join(said) or "nothing on the stack")
    if text == old:
        print(f"{args.suite}: nothing to change")
        return 0
    if not args.write:
        print(f"{args.suite}: a dry run; --write changes {suites.QUEUE} and commits it")
        return 0
    step = drive.read_state(cfg)["lanes"].get(args.suite, {}).get("step")
    stop = f"its lane is at work: {step['id']} {step['phase']}" if step and step["phase"] in ("running", "ready") else ""
    if drive.branch(repo) != drive.MAIN:
        stop = f"the branch is {drive.branch(repo)}, not {drive.MAIN}"
    elif changed := drive.changed_paths(repo):
        stop = f"{len(changed)} changed path(s) in its tree, first {changed[0]}"
    if stop:
        print(f"STOP  {args.suite}: {stop}")
        return 1
    path.write_bytes((text.replace("\n", "\r\n") if "\r\n" in raw else text).encode("utf-8"))
    subject = f"{drive.SUBJECT}the queue's head and its shares of the stack (SUP-4)"
    drive.git(repo, "commit", "-q", "-m", subject, "--", suites.QUEUE)
    print(f"{args.suite}: committed {drive.head(repo, short=True)}, not pushed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
