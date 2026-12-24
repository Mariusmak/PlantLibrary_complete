"""``NOW.md`` at the top of the superproject: where everything stands, in one page for the operator.

What runs, and which session has gone silent; what waits for the operator, with the command; what was decided
in their name since ``drive.py reviewed``; what the last night found red. The driver writes it after every
step and whenever something on it changes; ``drive.py now`` and ``dry-run`` write it as well. It is not
tracked: a page that changes every few minutes is no commit.

The things to review are kept in ``.tmp/orchestrator/review.jsonl``, one JSON object a line, only added to;
``reviewed`` writes the moment up to which they were read into the file ``reviewed`` beside it.
"""

from __future__ import annotations

import contextlib
import datetime as dt
import json
import os
import re
import time
import uuid
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import findings
import nightly
import suites

NAME = "NOW.md"
REVIEW, REVIEWED = "review.jsonl", "reviewed"
SILENT_S = 30 * 60.0
SHOWN = 40  # lines of a list; the rest is counted
STAMP = "Written by the driver"


def cut(text: str, length: int = 260) -> str:
    text = " ".join(text.split())
    return text if len(text) <= length else f"{text[: length - 4].rstrip()} ..."


def clock(at: float) -> str:
    when = dt.datetime.fromtimestamp(at)
    return f"{when:%H:%M}" if when.date() == dt.date.today() else f"{when:%Y-%m-%d %H:%M}"


# --------------------------------------------------------------------------------- the review list


def note(scratch: Path, ident: str, text: str, file: str = "", kind: str = "decided") -> None:
    """One thing for the operator to read when they like; the same one twice is one."""
    entry = {"id": ident, "kind": kind, "text": cut(text, 400), "file": file}
    if any({name: old.get(name) for name in entry} == entry for old in to_review(scratch)):
        return
    entry["at"] = f"{dt.datetime.now():%Y-%m-%d %H:%M:%S.%f}"
    scratch.mkdir(parents=True, exist_ok=True)
    with (scratch / REVIEW).open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def reviewed(scratch: Path) -> None:
    """All that is on the list now has been read."""
    scratch.mkdir(parents=True, exist_ok=True)
    (scratch / REVIEWED).write_text(f"{dt.datetime.now():%Y-%m-%d %H:%M:%S.%f}\n", encoding="utf-8")


def reviewed_at(scratch: Path) -> str:
    path = scratch / REVIEWED
    return path.read_text(encoding="utf-8").strip() if path.is_file() else ""


def to_review(scratch: Path) -> list[dict[str, str]]:
    path, since = scratch / REVIEW, reviewed_at(scratch)
    found = []
    for row in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        with contextlib.suppress(ValueError):  # a line cut off with the machine
            entry = json.loads(row)
            if entry.get("at", "") > since:
                found.append(entry)
    return found


# ------------------------------------------------------------------------------------ the sessions


def last_sign(step: Mapping[str, Any]) -> float:
    """When the step's session last wrote something: its transcript and what lies under its id in Claude
    Code's own folder. Without one, when it began."""
    home = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "projects"
    times = [float(step.get("begun") or 0)]
    for path in home.glob(f"*/{step.get('session', '-')}*"):
        for file in [path, *(path.rglob("*") if path.is_dir() else ())]:
            with contextlib.suppress(OSError):
                times.append(file.stat().st_mtime)
    return max(times)


def silent(step: Mapping[str, Any]) -> float:
    """Since when a session at work has been silent, when that is long; else 0."""
    if step["phase"] != "running" or not step.get("pid") or step.get("gate_since"):
        return 0.0
    at = last_sign(step)
    return at if time.time() - at > SILENT_S else 0.0


# ---------------------------------------------------------------------------------------- the page


def render(cfg: Any, view: Any, state: Mapping[str, Any], held: Mapping[str, str], runs: str) -> str:
    """The page. ``runs``: what the driver does, in words."""
    lanes = state["lanes"]
    work: list[str] = []
    asks: list[str] = []
    idle: list[str] = []
    for suite in view.names:
        step = view.step(suite)
        broken = suite in view.errors
        if broken:
            asks.append(f"{suite}: its queue cannot be read, the lane stands: {cut(view.errors[suite])}")
        if step and step["phase"] in ("running", "ready"):
            work.append(running(suite, step))
        elif step and step["phase"] == "waiting":
            kept = f" ({step['kept']})" if step.get("kept") else ""
            asks.append(
                f"{suite} stands: `{step['id']}` asks: {cut(step.get('question', '?'))}{kept}. "
                f"All of it: `{cfg.scratch.relative_to(cfg.root).as_posix()}/questions/{step['id']}.md`. "
                f'Then `answer {step["id"]} "<text>"`'
            )
        elif step:
            asks.append(
                f"{suite} stands: `{step['id']}` failed: {cut(step.get('check', ''))}. "
                f'Then `answer {step["id"]} "<what to do>"`, or `ack {step["id"]}` to start it anew'
            )
        elif not broken:
            line, passed = view.pick(suite, held)
            if problem := lanes.get(suite, {}).get("problem"):
                asks.append(f"{suite} starts nothing: {cut(problem)}")
            elif line or passed:
                early = [(x, why) for x, why in passed if x.kind != "operator"]
                why = f"`{early[0][0].id}` waits: {cut(early[0][1], 160)}" if early else ""
                idle.append(f"{suite}: " + (f"`{line.id}` is next" if line else why or "only lines of yours are left"))
            else:
                idle.append(f"{suite}: its queue is done")
    if state.get("restart"):
        asks.append(f"{state['restart']}: `pause`, wait for the running steps, then `run` again, so that it is in force")
    waiting = [f"`{ident}` since {clock(entry['since'])}" for ident, entry in state.get("waits", {}).items()]
    parts = [
        "# Now — PlantLibrary\n",
        f"{STAMP} on {dt.datetime.now():%Y-%m-%d %H:%M}, after every step and when something here changes; not tracked, "
        "never edited by hand.\nA command below is `python scripts/orchestrator/drive.py <command>`, from this folder.\n",
        f"{runs}\n",
        section("Runs", work, "No step runs."),
        section("Waits for you", asks, "Nothing: no lane stands because of you."),
        section("Yours, when you like: no batch waits for it", yours(view), "Nothing."),
        section(reviews(cfg.scratch), decided(cfg.scratch), "Nothing."),
        section("Last night", last_night(cfg), "No nightly has run yet."),
        section("Idle lanes", idle, "None.") if idle else "",
        f"Waiting for locks: {', '.join(waiting)}.\n" if waiting else "",
        f"Findings without a row (`<suite>/{findings.PAGE}`): {unowned(cfg, view, state)}.\n",
    ]
    return "\n".join(part for part in parts if part)


def section(title: str, rows: list[str], empty: str) -> str:
    shown = [f"- {row}" for row in rows[:SHOWN]]
    if len(rows) > SHOWN:
        shown.append(f"- ... and {len(rows) - SHOWN} more")
    return f"## {title}\n\n" + ("\n".join(shown) if shown else empty) + "\n"


def running(suite: str, step: Mapping[str, Any]) -> str:
    text = f"{suite}: `{step['id']}`, {step['kind']}"
    text += f", since {clock(step['begun'])}" if step.get("begun") else ""
    text += f", locks {', '.join(step['locks'])}" if step.get("locks") else ""
    if step["phase"] == "ready":
        text += ": goes on when its locks are free"
    if step.get("gate_since"):
        text += f"; the driver's gate runs since {clock(step['gate_since'])}"
    if since := silent(step):
        text += f". **Silent since {clock(since)}**: its session has written nothing for {SILENT_S / 60:.0f} minutes and more"
    return text


def yours(view: Any) -> list[str]:
    """The operator lines that can be done now, with what each unlocks; the others are counted."""
    rows, later = [], 0
    for lines in view.queues.values():
        for line in lines:
            if line.kind != "operator" or line.state != "todo":
                continue
            if any(view.unmet(ident) for ident in line.requires):
                later += 1
                continue
            opens = []
            for x in view.unlocked_by(line):
                more = sum(1 for ident in x.requires if ident != line.id and view.unmet(ident))
                opens.append(f"`{x.id}`" + (f", which waits for {more} more" if more else ""))
            text = f"unlocks {', '.join(opens)}" if opens else "nothing waits for it"
            rows.append(f"`{line.id}`: {cut(line.note, 400)} ({text}). Then `ack {line.id}`")
    if later:
        rows.append(f"later: {later} more, whose turn has not come")
    return rows


def reviews(scratch: Path) -> str:
    since = reviewed_at(scratch)
    return f"Decided in your name, and said to you, since {since[:16] or 'the beginning'}: `reviewed` empties this list"


def decided(scratch: Path) -> list[str]:
    return [
        f"{entry['at'][5:16]} `{entry['id']}`{' says you are needed' if entry['kind'] == 'needs' else ''}: {entry['text']}"
        + (f" (`{entry['file']}`)" if entry["file"] else "")
        for entry in reversed(to_review(scratch))
    ]


def last_night(cfg: Any) -> list[str]:
    path = cfg.scratch / nightly.FOLDER / "summary.md"
    return [cut(row, 300) for row in path.read_text(encoding="utf-8").splitlines() if row.strip()] if path.is_file() else []


def unowned(cfg: Any, view: Any, state: Mapping[str, Any]) -> str:
    counts = []
    for suite in view.names:
        found = findings.listed(cfg.repo(suite))
        high = sum(level in ("P0", "P1") for level in found.values())
        on_way = len([ident for ident in state.get("findings", {}).get(suite, {}) if ident not in found])
        if found or on_way:
            text = f"{suite} {len(found) + on_way}" + (f" ({high} of P0 or P1)" if high else "")
            planned = suite == suites.SUPER and findings.due(found.values())
            counts.append(text + (": enough for a task, which nobody queues by itself" if planned else ""))
    strays = {name: lines for name, lines in state.get("findings", {}).items() if name not in view.names and lines}
    counts += [f"{name} {len(lines)}, which has no lane" for name, lines in strays.items()]
    return "; ".join(counts) or "none"


def same(old: str, new: str) -> bool:
    """The page but for the moment it was written."""
    drop = re.compile(rf"^{STAMP} on [\d :-]+", re.M)
    return drop.sub("", old) == drop.sub("", new)


def write(root: Path, text: str) -> bool:
    """Replace the page when it says something new. A reader never sees half of one."""
    path = root / NAME
    with contextlib.suppress(OSError):
        if path.is_file() and same(path.read_text(encoding="utf-8"), text):
            return False
    fresh = root / f".tmp/orchestrator/now.{uuid.uuid4().hex}.new"
    fresh.parent.mkdir(parents=True, exist_ok=True)
    fresh.write_text(text, encoding="utf-8")
    for _ in range(100):
        with contextlib.suppress(PermissionError):
            os.replace(fresh, path)
            return True
        time.sleep(0.02)
    fresh.unlink(missing_ok=True)
    return False
