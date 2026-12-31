"""The driver: runs the queues of the six suites and of the superproject, one lane each, one headless
Claude Code session per step, and checks each step without a model.

    python scripts/orchestrator/drive.py dry-run [ID]      what each lane would start, and why the next waits
    python scripts/orchestrator/drive.py run [--max-steps N] [--lanes A,B] [--only ID,ID] [--answer-recommended] [--no-nightly]
    python scripts/orchestrator/drive.py status
    python scripts/orchestrator/drive.py pause             running steps finish, none starts; `run` goes on
    python scripts/orchestrator/drive.py answer ID "TEXT"  the answer to a step's question
    python scripts/orchestrator/drive.py ack ID            an operator line is done; a failed step may start again
    python scripts/orchestrator/drive.py close ID --at SHA a step finished by hand: checked, marked, pushed
    python scripts/orchestrator/drive.py nightly           every suite's gate with its real tier (nightly.py)
    python scripts/orchestrator/drive.py now               NOW.md, written anew and printed (now.py)
    python scripts/orchestrator/drive.py reviewed          what was decided in your name is read: NOW.md begins anew

A lane takes the first open line of its ``implementation/QUEUE.md`` whose ``requires`` are done and
whose locks are free. After the session: it ended as a success; it asked nothing; the tree is clean
and HEAD moved; the batch's rows are done, or held by a decision of this step; the report's findings
have their form; the complete gate, which only the driver runs, exits 0; a step of SharedContracts
breaks no suite that reads the contracts (consumers.py). Then the line is marked and
the batch's gate record written, the suite's ``main`` pushed, the gitlink committed on ``master`` and
``master`` pushed, in that order. A failed check resumes the same session once, a red gate up to
twice, with the gate's output. What only an operator can do holds no batch: a row that lacks their
sign-off stays open, and the driver writes the line for it.

Standard library only. It never resets, stashes, cleans, force-pushes or deletes a branch, and it
touches no volume and no image. Everything it keeps is under ``.tmp/orchestrator/``.
Specified by section 6 of docs/archive/2026-12_phase-c-and-process/2026-12-14_PROPOSAL_process-and-layout-reconciliation.md.
"""

from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import json
import os
import re
import shutil
import string
import subprocess
import sys
import threading
import time
import traceback
import uuid
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.modules.setdefault("drive", sys.modules[__name__])  # nightly.py imports this module, also as a script
import clean_checkout
import consumers
import findings
import machine_lock
import repin
import suites
from evidence import announce
from machine_lock import process_started
from suites import ALONE, SHARED, SUPER, Line, QueueError

ROOT = Path(__file__).resolve().parents[2]
TEMPLATES = Path(__file__).resolve().parent / "templates"
GUARD = Path(__file__).resolve().parent / "hooks" / "guard_delete.py"
SCRATCH = ".tmp/orchestrator"
QUESTION = f"{SCRATCH}/question.md"  # in the suite: where a session leaves its question
QUESTIONS_PAGE = "docs/plans/2026-12-22_REGISTER_open-questions.md"
REMOTE, MAIN, MASTER = "origin", "main", "master"
SUBJECT = "drive: "  # every commit of the driver begins so
CONTRACTS = "PlantLibrary_SharedContracts"

MIN_VERSION = (2, 1, 357)  # the Claude Code in which the guard's hook was seen to refuse (2026-12-24)
MAX_TURNS = 500  # of 307 sessions of the old orchestrator the longest had 487
TIMEOUT_S = 3 * 3600.0  # the longest took 103 minutes
LIMIT_WAIT_S = 30 * 60.0
LIMIT_TRIES = 48
POLL_S = 20.0
NET_S = 120.0  # one fetch or push
FETCH_S = 5 * 60.0  # a lane is fetched at most this often
ERROR_POLLS = 10  # the same error at so many polls in a row no longer keeps the driver up
STACK_RETRY_S = 5 * 60.0
STACK_TRIES = 3  # so often the driver stays up for a stack that does not start
READY_S = 10.0
NIGHTLY_H = 26.0  # `run` starts a nightly when the last whole one is older
HEAVY_SUITE = "PyApp"  # its gate is the long one
# Their gates take the machine's lock when they run something heavy, the driver's and a session's own: each gets
# GATE_TURN, and gate.py decides (takes_turn). The try of the contracts with their consumers always takes it. In
# the night to 2026-12-25 each met PhotoViewer's gate and the 32 GB ran out.
MACHINE_SUITES = (HEAVY_SUITE, "Dashboard", "AndroidApp")
GATE_TURN = "PLANTLIBRARY_GATE_TURN"  # read by scripts/gate/gate.py: who asks for the lock
GATE_SLOT = "SLOT "  # what gate.py --slot says before it runs, "heavy" or "light" behind it
GATE_RESUMES = 2  # how often a red complete gate goes back to the session that made the commit
MACHINE_WAIT_S = 45 * 60.0  # PhotoViewer's gate takes 8 to 17 minutes
RESERVE_S = 60 * 60.0  # a line that waited so long for its locks gets the next turn at each
AUTO_ANSWERS = 3  # so many questions of one step the driver answers itself
TASK_TIMES = 2  # a task of the superproject may run so many times as long as a batch
# The stack runs from the Server's working tree: a Server step that did not end done keeps it. A task
# that runs alone may have left every repository half changed: nothing starts before it has ended.
KEEPS = {"Server": "STACK", SUPER: ALONE}
OURS = ("scripts/orchestrator/", "scripts/gate/")  # a task that changes these: the driver starts anew
LIMIT_TEXT = re.compile(
    r"usage limit|session limit|weekly limit|rate limit|limit reached|hit your \w+ limit", re.I
)
COSTS = (
    "at suite id run model exit subtype num_turns input_tokens output_tokens cache_read_input_tokens "
    "cache_creation_input_tokens total_cost_usd seconds session_id"
).split()


class DriveError(Exception):
    """A stop: a repository, a file or the machine is not as the driver needs it."""


class GitError(DriveError):
    """A git command failed: perhaps for a moment only."""


class NoStack(DriveError):
    """The step was not started: the stack it needs does not answer."""


def now() -> str:
    return dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def patient(act: Callable[[], Any]) -> Any:
    """Windows refuses to read a file that is being replaced, and to replace one that is being read:
    another process of the driver (``status``, ``nightly``) is at it for a moment."""
    for _ in range(100):
        with contextlib.suppress(PermissionError):
            return act()
        time.sleep(0.02)
    return act()


def read_state(cfg: Config) -> dict[str, Any]:
    path = cfg.scratch / "state.json"
    if not path.is_file():
        return {"lanes": {}}
    state: dict[str, Any] = json.loads(patient(lambda: path.read_text(encoding="utf-8")))
    return state


# --------------------------------------------------------------------------------------- git


def git_net(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    """A fetch or a push: it opens no sign-in window, and it ends."""
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}
    pipes: dict[str, Any] = {"stdin": subprocess.DEVNULL, "stdout": subprocess.PIPE, "stderr": subprocess.PIPE}
    process = subprocess.Popen(
        ["git", *args], cwd=repo, env=env, text=True, encoding="utf-8", errors="replace", **pipes
    )
    try:
        out, err = process.communicate(timeout=NET_S)
    except subprocess.TimeoutExpired:
        end_tree(process.pid)  # git alone would leave its helper, and the helper the pipe
        with contextlib.suppress(subprocess.TimeoutExpired):
            process.communicate(timeout=10)
        return subprocess.CompletedProcess(process.args, 124, "", f"no end after {NET_S:g} s")
    return subprocess.CompletedProcess(process.args, process.returncode, out, err)


def end_tree(pid: int) -> None:
    subprocess.run(["taskkill", "/F", "/T", "/PID", str(pid)], capture_output=True)


def git_run(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    if args[0] in ("fetch", "push"):
        return git_net(repo, *args)
    return subprocess.run(
        ["git", *args],
        cwd=repo,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        stdin=subprocess.DEVNULL,
        check=False,
    )


def last_line(done: subprocess.CompletedProcess[str]) -> str:
    said = (done.stderr or done.stdout).strip().splitlines()
    return said[-1] if said else f"exit {done.returncode}"


def git(repo: Path, *args: str) -> str:
    done = git_run(repo, *args)
    for _ in range(40):  # a session at work in the superproject commits there too, for a moment
        if not done.returncode or "index.lock" not in done.stderr:
            break
        time.sleep(0.25)
        done = git_run(repo, *args)
    if done.returncode:
        raise GitError(f"git {' '.join(args[:2])} in {repo.name}: {last_line(done)}")
    return done.stdout.strip("\n")


def head(repo: Path, short: bool = False) -> str:
    return git(repo, "rev-parse", *(["--short=7"] if short else []), "HEAD")


def branch(repo: Path) -> str:
    return git(repo, "rev-parse", "--abbrev-ref", "HEAD")


def changed_paths(repo: Path) -> list[str]:
    """What differs from HEAD, untracked files included. A file that differs in its line endings
    only is no change: a checkout with ``core.autocrlf`` shows LF-pinned files so. A submodule is none
    either: what happens in a suite is its own lane's."""
    diff = git(repo, "diff", "--ignore-submodules=all", "--ignore-cr-at-eol", "--no-renames", "--numstat", "-z", "HEAD")
    entries = [entry.split("\t", 2) for entry in diff.split("\0") if entry]
    paths = [e[2] for e in entries if len(e) == 3 and e[:2] != ["0", "0"]]
    # an empty file that is new or gone counts 0 and 0 as well
    paths += tree_paths(repo, "ADT")
    paths += [p for p in git(repo, "ls-files", "-z", "-o", "--exclude-standard").split("\0") if p]
    return sorted(set(paths))


def tree_paths(repo: Path, status: str, against: str = "HEAD") -> list[str]:
    found = git(
        repo, "diff", "--ignore-submodules=all", "--no-renames", "--name-only", f"--diff-filter={status}", "-z", against
    )
    return [path for path in found.split("\0") if path]


def commits(repo: Path, *span: str) -> list[tuple[str, str]]:
    rows = git(repo, "log", "--format=%h%x09%s", "--abbrev=7", *span).splitlines()
    return [(sha, subject) for sha, subject in (row.split("\t", 1) for row in rows if row)]


def foreign(found: Iterable[tuple[str, str]]) -> list[tuple[str, str]]:
    return [(sha, subject) for sha, subject in found if not subject.startswith(SUBJECT)]


# ---------------------------------------------------------------------------------- processes


def find_claude() -> list[str]:
    """The newest ``claude`` on this machine: the editor extension's own, or the one on PATH."""
    best: tuple[tuple[int, ...], str] | None = None
    for exe in Path.home().glob(
        ".vscode/extensions/anthropic.claude-code-*-win32-x64/resources/native-binary/claude.exe"
    ):
        found = re.search(r"claude-code-(\d+)\.(\d+)\.(\d+)-", str(exe))
        if found:
            best = max(best or ((0,), ""), (tuple(map(int, found.groups())), str(exe)))
    path = shutil.which("claude")
    if path and Path(path).suffix.lower() in (".cmd", ".bat"):
        exe = Path(path).parent / "node_modules/@anthropic-ai/claude-code/bin/claude.exe"
        path = str(exe) if exe.is_file() else path
    if path and (version := claude_version([path])):
        best = max(best or ((0,), ""), (version, path))
    if best is None:
        raise DriveError("no claude executable: neither the editor extension nor PATH has one")
    return [best[1]]


def claude_version(command: Sequence[str]) -> tuple[int, ...] | None:
    try:
        done = subprocess.run(
            [*command, "--version"], capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    found = re.search(r"(\d+)\.(\d+)\.(\d+)", done.stdout)
    return tuple(map(int, found.groups())) if found else None


def child_environment() -> dict[str, str]:
    """Without the variables of a Claude session the driver itself was started from, and with the
    evidence store's: every session, gate and nightly gets its environment here."""
    env = dict(os.environ)
    announce(env)
    if "CLAUDECODE" in env:
        for name in list(env):
            session = name.startswith(("CLAUDE_CODE_", "CLAUDE_AGENT_SDK")) and "GIT_BASH" not in name
            if session or name in ("CLAUDECODE", "CLAUDE_PID", "CLAUDE_EFFORT", "AI_AGENT"):
                del env[name]
    return env


# ------------------------------------------------------------------------------------- config


@dataclass
class Config:
    root: Path = ROOT
    claude_command: list[str] | None = None
    timeout_s: float = TIMEOUT_S
    limit_wait_s: float = LIMIT_WAIT_S
    poll_s: float = POLL_S
    docker: list[str] = field(default_factory=lambda: ["docker"])

    @property
    def scratch(self) -> Path:
        return self.root / SCRATCH

    def repo(self, lane: str) -> Path:
        return self.root if lane == SUPER else self.root / f"PlantLibrary_{lane}"

    def lanes(self) -> list[str]:
        """The suites, and the superproject once it has a queue of its own."""
        return [*self.suites(), *([SUPER] if (self.root / suites.QUEUE).is_file() else [])]

    def suites(self) -> list[str]:
        listed = git(self.root, "config", "-f", ".gitmodules", "--get-regexp", r"\.path$")
        names = [row.split(None, 1)[1].removeprefix("PlantLibrary_") for row in listed.splitlines()]
        return [name for name in names if (self.repo(name) / ".git").exists()]


@dataclass
class Run:
    name: str
    result: dict[str, Any]
    exit_code: int | None  # None: the session outlived the driver that started it
    seconds: float
    timed_out: bool = False
    stderr: str = ""

    @property
    def ok(self) -> bool:
        said = self.result.get("subtype") == "success" and self.result.get("is_error") is not True
        return said and not self.timed_out and self.exit_code in (0, None)

    @property
    def limited(self) -> bool:
        return not self.ok and bool(LIMIT_TEXT.search(json.dumps(self.result) + self.stderr))


@dataclass
class Verdict:
    problem: str = ""
    gate: str = ""  # the output file of the complete gate that was not green
    consumers: bool = False  # not the step's own gate but that of a suite that reads its contracts
    question: str = ""
    held: list[str] = field(default_factory=list)


class DriverLock:
    """One driver at a time. The file of a driver that died is taken over."""

    def __init__(self, cfg: Config, name: str = "drive.lock") -> None:
        self.path = cfg.scratch / name

    def holder(self) -> dict[str, int] | None:
        try:
            held = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
        return held if process_started(held.get("pid", 0)) == held.get("created") else None

    def acquire(self) -> bool:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if self.path.is_file() and self.holder() is None:
            self.path.unlink(missing_ok=True)
        try:
            with self.path.open("x", encoding="utf-8") as f:
                json.dump({"pid": os.getpid(), "created": process_started(os.getpid()), "since": now()}, f)
        except FileExistsError:
            return False
        return True

    def release(self) -> None:
        self.path.unlink(missing_ok=True)


# ----------------------------------------------------------------------- what a lane would do


def trunk(lane: str) -> str:
    """The branch of a lane's repository."""
    return MASTER if lane == SUPER else MAIN


ADDED: dict[tuple[Path, str], tuple[str, ...]] = {}  # what a plan act's closing commit says never changes


def added_by(repo: Path, ident: str) -> tuple[str, ...] | None:
    """The lines that a plan act wrote into its queue, from the body of the commit that closed it.
    None: no such record."""
    if (repo, ident) not in ADDED:
        body = git(repo, "log", "-1", "--format=%b", f"--grep=^{SUBJECT}{re.escape(ident)} done at ")
        found = re.search(r"^Added: (.*)$", body, re.M)
        if not found:
            return None
        ADDED[repo, ident] = tuple(x for x in re.split(r"[,\s]+", found[1]) if x and x != "none")
    return ADDED[repo, ident]


class View:
    """The queues, the packages and the state at one moment: which line a lane can take, and why
    the others wait. It writes nothing; ``run`` and ``dry-run`` decide with the same words."""

    def __init__(self, cfg: Config, state: dict[str, Any]) -> None:
        self.cfg = cfg
        self.lanes: dict[str, Any] = state["lanes"]
        self.names = cfg.lanes()
        self.queues: dict[str, list[Line]] = {}
        self.errors: dict[str, str] = {}
        self.owner: dict[str, str] = {}  # a batch key's prefix -> its suite
        self._rows: dict[str, str] | None = None
        seen: dict[str, str] = {}
        for suite in self.names:
            try:
                if suite != SUPER:
                    self.owner.update(dict.fromkeys(suites.packages(cfg.repo(suite)), suite))
                self.queues[suite] = suites.queue(suite, cfg.repo(suite))
                for line in self.queues[suite]:
                    if line.id in seen:
                        raise QueueError(f"the id {line.id} stands in the queue of {seen[line.id]} too")
                    seen[line.id] = suite
            except (QueueError, OSError, ValueError) as error:
                self.errors[suite] = f"{suites.QUEUE}: {error}"
                self.queues[suite] = []

    def find(self, ident: str) -> Line:
        for lines in self.queues.values():
            for line in lines:
                if line.id == ident:
                    return line
        broken = "".join(f"; {suite}: {why}" for suite, why in self.errors.items())
        raise DriveError(f"no queue has the line {ident}{broken}")

    def step(self, suite: str) -> dict[str, Any] | None:
        return self.lanes.get(suite, {}).get("step")

    def rows(self) -> dict[str, str]:
        if self._rows is None:
            self._rows = {}
            for suite in self.owner.values():
                with contextlib.suppress(QueueError):
                    for folder in suites.packages(self.cfg.repo(suite)).values():
                        self._rows.update(suites.package_rows(self.cfg.repo(suite) / folder))
        return self._rows

    def heirs(self, ident: str) -> list[str]:
        """The ids that stand for this one: itself, or, where its line is skipped and the note says "replaced
        by <keys>", those of the keys, and so on. Where that leads into a circle, nothing stands for it."""
        skipped = {x.id: suites.replaced_by(x.note) for queue in self.queues.values() for x in queue if x.state == "skip"}

        def last(each: str, past: tuple[str, ...]) -> list[str]:
            if each in past:
                raise RecursionError
            return [x for key in skipped[each] for x in last(key, (*past, each))] if skipped.get(each) else [each]

        try:
            return list(dict.fromkeys(last(ident, ())))
        except RecursionError:
            return [ident]

    def named(self, ident: str) -> list[Line]:
        """The line with this id; a batch that stands in a queue as a repeat only is its repeats."""
        lines = [line for queue in self.queues.values() for line in queue]
        return [x for x in lines if x.id == ident] or [x for x in lines if x.key == ident]

    def dead_ends(self) -> dict[str, str]:
        """The open lines that no order of steps can start, with why: their requires wait for each
        other, for a skipped line, or for nothing that a queue or a package has. A step is taken to
        end well, and to close each row of its batch."""
        todo = [line for queue in self.queues.values() for line in queue if line.state == "todo"]
        batch: dict[str, set[str]] = {}
        for line in todo:
            with contextlib.suppress(QueueError):
                if line.kind == "batch":
                    batch[line.id] = set(suites.batch_rows(self.cfg.repo(line.suite), line.key))
        ended: set[str] = set()
        rows: set[str] = set()

        def can(ident: str, free: bool) -> bool:
            if (heirs := self.heirs(ident)) != [ident]:
                return all(can(each, free) for each in heirs)
            why = self.unmet(ident, free)
            if not why or ident in rows or " in the ledger of " in why:  # that one ends outside the queues
                return True
            lines = self.named(ident.rstrip("*"))
            if ident.endswith("*") and lines and lines[0].state == "done":
                return all(can(x, free) for x in added_by(self.cfg.repo(lines[0].suite), lines[0].id) or [""])
            return bool(lines) and all(line.state == "done" or line.id in ended for line in lines)

        def stuck(line: Line) -> list[str]:
            free = self.goes_ahead(line)
            return [self.unmet(ident, free) for ident in line.requires if not can(ident, free)]

        while True:
            new = [x for x in todo if x.id not in ended and not stuck(x)]
            if not new:
                break
            ended.update(line.id for line in new)
            rows.update(row for line in new for row in batch.get(line.id, ()))
        return {line.id: "; ".join(stuck(line)) for line in todo if line.id not in ended}

    @staticmethod
    def goes_ahead(line: Line) -> bool:
        """The first run of a batch does not wait for an act of the operator: it does the rest and leaves the
        row open. Its repeat is there for that row, and waits."""
        return line.kind == "batch" and not line.repeat

    def open_acts(self, line: Line) -> list[Line]:
        """The operator lines that a line requires and that are not done."""
        found = [x for ident in line.requires for x in self.named(ident)]
        return [x for x in found if x.kind == "operator" and x.state != "done"]

    def unlocked_by(self, operator: Line) -> list[Line]:
        """The open lines that wait for this act of the operator."""
        todo = [x for queue in self.queues.values() for x in queue if x.state == "todo" and not self.goes_ahead(x)]
        return [x for x in todo if operator.id in x.requires]

    def unmet_plan(self, ident: str, free: bool) -> str:
        """``<plan id>*``: the plan act is done, and every line that it wrote."""
        plan = ident.rstrip("*")
        if why := self.unmet(plan):
            return why
        lines = self.named(plan)
        if not lines or lines[0].kind != "plan":
            return f"{ident}: only the id of a plan line takes a *"
        added = added_by(self.cfg.repo(lines[0].suite), plan)
        if added is None:
            return f"no commit of the driver says which lines {plan} wrote: name them in place of {ident}"
        for each in added:
            if why := self.unmet(each, free):
                return f"{why}, a line of {plan}"
        return ""

    def ledger(self, ident: str) -> str:
        """A step of the superproject that no queue has: what its PROMPTS file says of it."""
        files = {suites.TASK_NOTE.match(x.note) for x in self.queues.get(SUPER, []) if x.kind == "task"}
        for name in sorted({found[1] for found in files if found}):
            if status := suites.ledger_status(self.cfg.root / name, ident):
                word = suites.first_word(status)
                return "" if word == "done" else f"{ident} is {word} in the ledger of {Path(name).name}"
        return f"no queue has the line {ident}, and no ledger the step"

    def unmet(self, ident: str, free: bool = False) -> str:
        """Why a required id is not done yet; empty when it is. ``free``: an operator's line holds nobody."""
        if ident.endswith("*"):
            return self.unmet_plan(ident, free)
        if (heirs := self.heirs(ident)) != [ident]:
            why = next(filter(None, (self.unmet(each, free) for each in heirs)), "")
            return f"{why}, in place of {ident}" if why else ""
        lines = self.named(ident)
        if free and lines and all(line.kind == "operator" for line in lines):
            return ""
        for line in lines:
            if line.state != "done":
                step = self.step(line.suite)
                at = step["phase"] if step and step["id"] == line.id else line.state
                return f"{line.id} is {'skipped' if at == 'skip' else at}"
        if lines:
            return ""
        found = suites.ID.match(ident)
        if found and not found[2]:
            if found[1] == suites.TASKS:
                return self.ledger(ident)
            found = None  # a row's id of two parts
        if found and found[2] != "B":
            return f"no queue has the line {ident}"
        if found:
            suite = self.owner.get(found[1])
            if suite is None:
                return f"no suite has the batch {ident}"
            try:
                rows = suites.batch_rows(self.cfg.repo(suite), ident)
            except QueueError as error:
                return str(error)
        else:
            rows = {ident: self.rows().get(ident, "in no package")}
        for row, status in rows.items():
            if suites.first_word(status) != "done":
                return f"{row} is {suites.first_word(status) if status != 'in no package' else status}"
            for lane in self.lanes.values():
                if lane.get("step") and row in lane["step"].get("rows", {}):
                    return f"{row} is done, its batch {lane['step']['id']} is not closed"
        return ""

    def waits(self, line: Line, held: Mapping[str, str]) -> str:
        """Why this line cannot start now; empty when it can."""
        return self.needs(line) or self.busy(line, held)

    def busy(self, line: Line, held: Mapping[str, str]) -> str:
        """What a line that is ready waits for: its locks, a task that runs alone, or, for such a one, the others."""
        if ALONE in line.locks:
            for suite in self.names:
                if suite != line.suite and (step := self.step(suite)):
                    return f"it runs alone, and {suite} stands at {step['id']} ({step['phase']})"
        elif ALONE in held:
            return f"{held[ALONE]} runs alone"
        return "; ".join(f"{name} is held by {by}" for name in line.locks if (by := suites.held_by(name, held)))

    def needs(self, line: Line) -> str:
        """What a line needs besides its locks; empty when it is ready."""
        free = self.goes_ahead(line)
        unmet = [why for ident in line.requires if (why := self.unmet(ident, free))]
        if unmet:
            return "; ".join(unmet)
        if line.kind == "operator":
            return f"it is yours: {line.note}  [then: drive.py ack {line.id}]"
        if line.kind == "batch":
            try:
                rows = suites.batch_rows(self.cfg.repo(line.suite), line.key)
            except QueueError as error:
                return str(error)
            words = {row: suites.first_word(status) for row, status in rows.items()}
            if all(word == "done" for word in words.values()):
                return f"all its rows are done already  [then: drive.py close {line.id} --at <sha>]"
            if all(word in ("done", "gated", "deferred") for word in words.values()):
                left = ", ".join(f"{row} {word}" for row, word in words.items() if word != "done")
                return f"none of its rows can run ({left}): a plan act comes first"
        if line.kind == "task":
            try:
                suites.prompt_block(self.cfg.root, line.note)
            except QueueError as error:
                return str(error)
        return ""

    def out_of_order(self, suite: str) -> list[str]:
        """The open batches whose text wants a row or a batch of a line that stands later in the same queue."""
        repo = self.cfg.repo(suite)
        todo = [x for x in self.queues[suite] if x.state == "todo" and x.kind == "batch"]
        rows: dict[str, dict[str, str]] = {}
        for line in todo:
            with contextlib.suppress(QueueError):
                rows[line.id] = suites.batch_rows(repo, line.key)
        found = []
        for n, line in enumerate(todo):
            wanted = suites.batch_requires(repo, line.key) - set(line.requires) - {line.key} if line.id in rows else set()
            for later in todo[n + 1 :]:
                if later.key == line.key or later.id in line.requires:
                    continue
                left = {row for row, status in rows.get(later.id, {}).items() if suites.first_word(status) != "done"}
                if names := sorted(wanted & (left | {later.id})):
                    found.append(f"{line.id} names {', '.join(names)}, and {later.id} stands after it in the queue")
        return found

    def pick(
        self, suite: str, held: Mapping[str, str], only: Sequence[str] = ()
    ) -> tuple[Line | None, list[tuple[Line, str]]]:
        """The line the lane takes, and the open lines before it with why each waits."""
        passed: list[tuple[Line, str]] = []
        for line in self.queues[suite]:
            if line.state != "todo" or (only and line.id not in only):
                continue
            why = self.waits(line, held)
            if not why:
                return line, passed
            passed.append((line, why))
        return None, passed

    def order(self) -> list[str]:
        """The lanes, the one whose last step ended longest ago first: no lane keeps a lock."""
        return sorted(self.names, key=lambda suite: self.lanes.get(suite, {}).get("last", ""))


def template(name: str, **values: str) -> str:
    text = (TEMPLATES / f"{name}.txt").read_text(encoding="utf-8")
    return string.Template(text).substitute(values).strip()


def prompt_for(cfg: Config, line: Line, acts: Iterable[Line] = ()) -> str:
    """The whole prompt of a line; ``acts``: what it requires of the operator and does not wait for."""
    locks = ", ".join(line.locks) or "none"
    if line.kind == "task":
        remark = suites.task_note(line.note)[2]
        parts = [suites.prompt_block(cfg.root, line.note), template("task", locks=locks, id=line.id)]
        parts += [f"Note from the queue: {remark}"] if remark else []
        return "\n\n".join(parts) + "\n"
    package = suites.packages(cfg.repo(line.suite))[line.prefix]
    parts = [
        template(line.kind, package=package, key=line.key, note=line.note),
        template("unattended", suite=line.suite, locks=locks, id=line.id),
    ]
    if line.kind == "batch" and line.note:
        parts.append(f"Note from the queue (adds no scope): {line.note}")
    if named := "\n".join(f"- {x.id}{', skipped' if x.state == 'skip' else ''}: {x.note}" for x in acts):
        parts.append(template("open_acts", acts=named))
    return "\n\n".join(parts) + "\n"


def session_arguments(cfg: Config, line_id: str, model: str, effort: str, session: str, resume: bool) -> list[str]:
    return [
        "-p",
        *(["--resume", session] if resume else ["--session-id", session]),
        *["-n", line_id],
        *["--model", suites.MODELS[model], "--effort", effort],
        *["--permission-mode", "auto", "--max-turns", str(MAX_TURNS), "--output-format", "json"],
        # the skills and agents have one home, the superproject (audit SK-09): its .claude/ is loaded beside the suite's
        *["--add-dir", str(cfg.root)],  # for a session that starts there it changes nothing
        # a suite has no settings of its own: the deny list, the guard and the timeouts are the driver's
        *["--settings", str(cfg.scratch / "settings.driver.json")],
        *["--strict-mcp-config", "--mcp-config", str(cfg.scratch / "mcp-empty.json")],
    ]


def write_settings(cfg: Config) -> None:
    """The settings of every session, with this machine's paths, and proof that their guard works:
    a hook that cannot start would let everything through."""
    text = (TEMPLATES / "settings.driver.json").read_text(encoding="utf-8")
    python = Path(getattr(sys, "_base_executable", sys.executable))  # a virtual environment's is slower
    paths = {"python": python, "guard": GUARD, "root": cfg.root}
    text = string.Template(text).substitute({name: path.as_posix() for name, path in paths.items()})
    hook = json.loads(text)["hooks"]["PreToolUse"][0]["hooks"][0]
    for command, want in (('rm -rf "$NOT_SET/"', 2), ("git status", 0)):
        call = {"tool_name": "Bash", "tool_input": {"command": command}, "cwd": str(cfg.root)}
        done = subprocess.run(
            [hook["command"], *hook["args"]], input=json.dumps(call), capture_output=True, text=True, timeout=60
        )
        if done.returncode != want:
            raise DriveError(f"the guard of the sessions does not work: exit {done.returncode} for {command}")
    path = cfg.scratch / "settings.driver.json"
    if not path.is_file() or path.read_text(encoding="utf-8") != text:
        fresh = path.with_name(f"settings.{uuid.uuid4().hex}.new")
        fresh.write_text(text, encoding="utf-8")
        patient(lambda: os.replace(fresh, path))


# --------------------------------------------------------------------- the operator's standing word

KEPT = "sign-off|data|money|publish|volume"
# What such a question sounds like when its session forgot the mark. Too wide costs a wait, no more.
SOUNDS = {
    "sign-off": r"\bsign\w*[- ]?offs?\b|\baccept\w*|\bapprov\w*",
    "data": r"\bdata\b|\bdelet\w*|\beras\w*|\boverwrit\w*|\brestor\w*|\bbackups?\b|\bpersonal\b",
    "money": r"\bmoney\b|\bpay(s|ing|ments?)?\b|\bpric\w*|\bbuy\w*|\bpurchas\w*|\bsubscri\w*|\blicen[cs]\w*|\b(usd|eur)\b|[€$] ?\d",
    "publish": r"\bpublish\w*|\breleas\w*|\bupload\w*|\bpush\w*|\bdeploy\w*",
    "volume": r"\bvolumes?\b|\bdocker\b",
    "security": r"\bpasswords?\b|\bcredentials?\b|\bsecrets?\b|\bsecurity\b",
}
RECOMMENDED = (
    "(a), the recommended option, taken by the driver under the operator's standing instruction of 2026-12-24; "
    "record it as a decision for review: {option}"
)


def asked(question: str) -> tuple[str, str]:
    """A question's first line and its options."""
    rows = [" ".join(row.lstrip("# ").split()) for row in question.splitlines() if row.strip()]
    return rows[0] if rows else "", next((row for row in rows if row.lower().startswith("options:")), "")


def marks(question: str) -> set[str]:
    return {mark.lower() for mark in re.findall(rf"\[({KEPT})\]", "\n".join(asked(question)), re.I)}


def recommended(question: str) -> tuple[str, str]:
    """``(the option to take, "")``, or ``("", why the question stays the operator's)``."""
    first_line, options = asked(question)
    whole = f"{first_line}\n{options}"
    if found := marks(question):
        return "", f"it is marked [{sorted(found)[0]}]"
    for kind, sound in SOUNDS.items():
        if heard := re.search(sound, whole, re.I):
            return "", f"{heard[0]!r} in it sounds like a {kind} question"
    first = re.match(r"options:\s*\(a\)\s*(.*?)[\s;,.–—-]*(?=\(b\)|$)", options, re.I)
    if not first or not re.search(r"^recommended\b|\(recommended\)", first[1], re.I):
        return "", "its first option is not marked as recommended"
    if re.search(r"\b(operator|you|your)\b", first[1], re.I):
        return "", "its recommended option is an act of yours"
    return first[1], ""


# ------------------------------------------------------------------------------------- driver


class Driver:
    def __init__(self, cfg: Config) -> None:
        self.cfg = cfg
        self.mutex = threading.RLock()  # the state, the log and the locks
        # the driver's own gate runs: one that takes the machine's lock and one that does not, side by side. A gate
        # and the try of contracts come here with the machine's lock in hand, so nobody waits for it in a slot
        self.gates = {True: threading.Lock(), False: threading.Lock()}
        self.master = threading.RLock()  # the superproject's index and remote
        self.containers = threading.Lock()  # two shares of the stack do not start it twice
        self.wake = threading.Event()
        self.threads: dict[str, threading.Thread] = {}
        self.said: dict[str, str] = {}
        self.wanted: dict[str, list[str]] = {}  # a step at work that waits to have its locks again
        self.kept: dict[str, tuple[str, str]] = {}  # lock -> the lane and the line that have its next turn
        self.errors: dict[str, tuple[str, int]] = {}  # lane -> its error, at how many polls in a row
        self.retry = False  # something of this poll is worth another one, though nothing runs
        self.fetched: dict[str, tuple[float, str]] = {}  # lane -> when, and what went wrong
        self.no_stack: tuple[float, int, str] | None = None  # when, the tries, why
        self.answers = False  # --answer-recommended
        self.nights = False  # `run` may start the nightly itself
        self.night_tried = self.night_held = 0.0
        self.state: dict[str, Any] = read_state(cfg)

    # ---- the scratch

    def lane(self, suite: str) -> dict[str, Any]:
        return self.state["lanes"].setdefault(suite, {"step": None})

    def snapshot(self) -> dict[str, Any]:
        """The state at one moment, while the lanes' threads go on changing it."""
        copy: dict[str, Any] = json.loads(json.dumps(self.state))
        return copy

    def view(self) -> View:
        return View(self.cfg, self.snapshot())

    def save(self) -> None:
        with self.mutex:
            path = self.cfg.scratch / "state.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            fresh = path.with_suffix(".new")
            fresh.write_text(json.dumps(self.snapshot(), indent=2) + "\n", encoding="utf-8")
            patient(lambda: os.replace(fresh, path))

    def log(self, text: str) -> None:
        with self.mutex:
            self.cfg.scratch.mkdir(parents=True, exist_ok=True)
            with (self.cfg.scratch / "log.md").open("a", encoding="utf-8") as f:
                f.write(f"- {now()} {text}\n")
            print(f"{now()[11:]} {text}", flush=True)

    def once(self, topic: str, text: str) -> None:
        """Say a standing condition when it begins or changes, not at every poll."""
        if self.said.get(topic) != text:
            self.said[topic] = text
            if text:
                self.log(text)

    def table(self, name: str, columns: Sequence[str], values: Sequence[object]) -> None:
        with self.mutex:
            path = self.cfg.scratch / name
            new = not path.is_file()
            with path.open("a", encoding="utf-8") as f:
                if new:
                    f.write("\t".join(columns) + "\n")
                f.write("\t".join(str(v) for v in values) + "\n")

    # ---- the locks

    def lock_files(self) -> list[tuple[str, Path, str]]:
        """Each lock file: its lock, its path, who holds it. One file a lock; of ``STACK-R`` one a holder,
        ``STACK-R.<ID>``. A file the driver did not write holds its lock just the same."""
        found = []
        with self.mutex:  # Windows deletes no file that another thread is reading
            for path in sorted((self.cfg.scratch / "locks").glob("*")):
                name = path.name.split(".", 1)[0]
                if name in (*suites.LOCKS, SHARED, ALONE):
                    with contextlib.suppress(OSError):
                        text = path.read_text(encoding="utf-8", errors="replace").strip()
                        who = text.removeprefix("drive ") or f"the file {SCRATCH}/locks/{path.name}"
                        found.append((name, path, who))
        return found

    def held(self, but: str = "") -> dict[str, str]:
        """Lock -> who holds it, but for one line's own."""
        found: dict[str, str] = {}
        for name, _, who in self.lock_files():
            if who != but:
                found[name] = f"{found[name]}, {who}" if name in found else who
        return found

    def take(self, ident: str, names: Sequence[str]) -> bool:
        with self.mutex:
            others = self.held(but=ident)
            if any(suites.held_by(name, others) for name in names):
                return False
            mine = {name for name, _, who in self.lock_files() if who == ident}
            if "SCREEN" in names and "SCREEN" not in mine:
                self.log(f"SCREEN  {ident} takes the real screen now: keep off mouse and keyboard")
            for name in names:
                if name not in mine:
                    path = self.cfg.scratch / "locks" / (f"{name}.{ident}" if name == SHARED else name)
                    path.parent.mkdir(parents=True, exist_ok=True)
                    with path.open("x", encoding="utf-8") as f:
                        f.write(f"drive {ident}\n")
            return True

    def release(self, ident: str, keep: str = "") -> None:
        with self.mutex:
            for name, path, _ in self.lock_files():
                if name != keep and path.read_text(encoding="utf-8", errors="replace") == f"drive {ident}\n":
                    patient(path.unlink)  # `status` may be reading it
                    if name == "SCREEN":
                        self.log(f"SCREEN  {ident} has ended: the screen is yours again")

    def spoken_for(self, but: str = "") -> dict[str, str]:
        """The locks a new step cannot have: held ones, those a step at work waits to have again, and
        the stack while it does not answer. ``but``: one step, whose own locks do not count."""
        wanted = [(ident, names) for ident, names in self.wanted.items() if ident != but]
        found = {name: f"{ident}, which goes on first" for ident, names in wanted for name in names}
        if why := self.stack_away():
            found["STACK"] = why
        return found | self.held(but)

    def line_up(self, view: View, lanes: Sequence[str], only: Sequence[str]) -> None:
        """Whose turn it is at the locks. A line at the head of an idle lane that lacks nothing but locks
        stands in line from the moment the driver sees it, over a restart too; ``log.md`` says so. After
        ``RESERVE_S`` its locks are kept for it, the longest waiting first: a line that needs two at once
        would else never meet both free. A task that runs alone is kept free for at once, while no other
        lane stands at something that only the operator ends."""
        waits = self.state.setdefault("waits", {})
        todo = {x.id for queue in view.queues.values() for x in queue if x.state == "todo"}
        at_work = {step["id"] for suite in view.names if (step := view.step(suite))}
        for ident in [ident for ident in waits if ident not in todo - at_work]:
            del waits[ident]
        self.kept = {}
        held = self.spoken_for()
        found: list[tuple[float, Line]] = []
        for suite in view.names:
            if suite in self.threads or view.step(suite) or (lanes and suite not in lanes):
                continue
            line, passed = view.pick(suite, held, only)
            ready = next((x for x, _ in passed if not view.needs(x)), None)
            if line is None and ready is not None:
                entry = waits.setdefault(ready.id, {"since": time.time()})
                self.once(f"locks {ready.id}", f"{ready.id} waits for its locks: {view.busy(ready, held)}")
                found.append((entry["since"], ready))
        for since, line in sorted(found, key=lambda each: each[0]):
            if ALONE in line.locks:
                others = [step for suite in view.names if suite != line.suite and (step := view.step(suite))]
                due = all(step["phase"] in ("running", "ready") for step in others)
            else:
                due = time.time() - since >= RESERVE_S
            if due and not self.lane_problems(line.suite):
                for name in line.locks:
                    self.kept.setdefault(name, (line.suite, line.id))

    def not_for(self, suite: str) -> dict[str, str]:
        """The locks that no new step of this lane can have, and who has them or has their next turn."""
        kept = {name: f"{ident}, whose turn it is" for name, (lane, ident) in self.kept.items() if lane != suite}
        return kept | self.spoken_for()

    def stack_away(self) -> str:
        """Why no step tries the stack at this moment."""
        if self.no_stack and time.monotonic() - self.no_stack[0] < STACK_RETRY_S:
            return f"nobody: the stack does not answer ({self.no_stack[2]})"
        return ""

    def lock_again(self, suite: str) -> None:
        """No session runs without its step's locks. They were given back for the gate."""
        step = self.lane(suite)["step"]
        try:
            while not self.take(step["id"], step["locks"]):
                if step["id"] not in self.wanted:
                    self.log(f"{step['id']} waits to have its locks again: {', '.join(step['locks'])}")
                    self.wanted[step["id"]] = step["locks"]
                time.sleep(self.cfg.poll_s)
        finally:
            self.wanted.pop(step["id"], None)

    # ---- run

    def run(self, max_steps: int | None, lanes: Sequence[str], only: Sequence[str]) -> int:
        (self.cfg.scratch / "pause").unlink(missing_ok=True)
        unknown = [name for name in lanes if name not in self.cfg.lanes()]
        if unknown:
            raise DriveError(f"no lane {unknown[0]}; the lanes are {', '.join(self.cfg.lanes())}")
        self.state.pop("restart", None)
        self.recover()
        self.nights = self.nights and max_steps is None and not lanes and not only
        started = 0
        while True:
            self.threads = {suite: t for suite, t in self.threads.items() if t.is_alive()}
            self.retry = False
            paused = (self.cfg.scratch / "pause").is_file()
            night = ""
            try:
                self.take_inbox()
                if paused:
                    self.once("pause", "paused: the running steps finish, none starts")
                else:
                    if self.nights and not self.threads:
                        self.start_nightly()
                    night = nightly.runs(self.cfg)
                    left = None if max_steps is None else max_steps - started
                    started += self.dispatch(left, lanes, only)
                self.errors.pop("the driver", None)
            except Exception as error:  # what no lane of its own has, e.g. the superproject's git
                self.trouble("the driver", error)
            if self.no_stack and not paused and (max_steps is None or started < max_steps):
                at, tries, _ = self.no_stack
                self.retry |= tries < STACK_TRIES and time.monotonic() - at < 1.5 * STACK_RETRY_S
            self.page()
            if not self.threads and not self.retry and (paused or not (night or nightly.runs(self.cfg))):
                break
            self.wake.wait(self.cfg.poll_s)
            self.wake.clear()
        with self.master:
            try:
                self.push_master()
            except DriveError as error:
                self.log(f"master is not pushed: {error}")
        return self.standing()

    def trouble(self, where: str, error: Exception) -> None:
        """An error on the main loop stops nothing but its own lane: said once, tried at each poll."""
        text = f"{type(error).__name__}: {error}"
        old, polls = self.errors.get(where, ("", 0))
        polls = polls + 1 if text == old else 1
        self.errors[where] = (text, polls)
        if polls == 1:
            self.log(f"{where}: {text}; tried again at each poll")
        elif polls == ERROR_POLLS:
            self.log(f"{where}: the same error at {polls} polls: the driver no longer stays up for it: {text}")
        self.retry |= polls < ERROR_POLLS

    def start_nightly(self) -> None:
        """No lane is busy: when the last whole night is too long ago, start one beside this driver.
        It holds the lanes itself, as one that the operator starts."""
        last = self.cfg.scratch / nightly.FOLDER / "last.json"
        age = NIGHTLY_H * 3600
        if nightly.runs(self.cfg) or (last.is_file() and time.time() - last.stat().st_mtime < age):
            return
        now_s = time.monotonic()
        if self.night_tried and now_s - self.night_tried < age:
            return
        why = "; ".join(f"{name} is held by {by}" for name, by in self.held().items())
        if not why and (other := nightly.other_gate()):
            why = other
            self.night_held = self.night_held or now_s
            self.retry = now_s - self.night_held < 3600  # it ends within the hour, or it is not waited for
        self.once("night due", f"a nightly is due and does not start: {why}" if why else "")
        if why:
            return
        self.night_tried, self.night_held = now_s, 0.0
        self.log("a nightly is due and no lane is busy: it starts now (switch it off: run --no-nightly)")
        folder = self.cfg.scratch / nightly.FOLDER
        folder.mkdir(parents=True, exist_ok=True)
        command = [sys.executable, "-B", str(Path(__file__).resolve()), "--root", str(self.cfg.root)]
        command += ["nightly", "--wait", "0", "--docker", json.dumps(self.cfg.docker)]
        with (folder / "started_by_run.txt").open("wb") as out:
            process = subprocess.Popen(
                command,
                cwd=self.cfg.root,
                env=child_environment(),
                stdin=subprocess.DEVNULL,
                stdout=out,
                stderr=subprocess.STDOUT,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)
                | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
            )
        end = time.monotonic() + 60
        while process.poll() is None and not nightly.runs(self.cfg) and time.monotonic() < end:
            time.sleep(0.1)

    def recover(self) -> None:
        """Take up what a driver that stopped had running; free the locks no step holds."""
        nightly.free_dead_locks(self.cfg)
        active = {lane["step"]["id"] for lane in self.state["lanes"].values() if lane.get("step")}
        for _, path, holder in self.lock_files():
            if path.read_text(encoding="utf-8", errors="replace") == f"drive {holder}\n" and holder not in active:
                patient(path.unlink)
        for suite, lane in self.state["lanes"].items():
            step = lane.get("step")
            if step and step["phase"] == "running":
                # a step whose session was not launched yet (its stack was starting) begins as it would have
                waits = "run_before" in step and step["run_before"] == step.get("run")
                if step["do"] in ("start", "resume") and not waits:
                    step["do"] = "adopt"
                self.log(f"{step['id']} was running when the driver stopped; taken up again")
                self.begin(suite)

    def dispatch(self, left: int | None, lanes: Sequence[str], only: Sequence[str]) -> int:
        """Start what can start. Returns how many steps were started."""
        started = 0
        since = nightly.runs(self.cfg)
        self.once("nightly", f"the nightly wants to run or runs, since {since}: no step starts" if since else "")
        if since:
            return 0
        nightly.free_dead_locks(self.cfg)
        view = self.view()
        self.line_up(view, lanes, only)
        for suite in view.order():
            if suite in self.threads or (lanes and suite not in lanes) or left == started:
                continue
            try:
                started += self.start(suite, view, only)
                self.errors.pop(suite, None)
            except Exception as error:  # this lane's alone: the others go on
                self.trouble(suite, error)
        return started

    def start(self, suite: str, view: View, only: Sequence[str]) -> int:
        """One lane at one poll. Returns 1 when its step was started."""
        self.once(f"queue {suite}", f"{suite}: {view.errors[suite]}" if suite in view.errors else "")
        lane = self.lane(suite)
        step = lane["step"]
        if step and step["phase"] == "waiting" and not self.sign_off_asked(suite, view) and self.answers:
            self.answer_recommended(suite, view)
        if step and step["phase"] == "ready":
            names = step["locks"] if step["do"] in ("resume", "adopt") else []
            if suites.uses_stack(names) and self.stack_away():
                return 0  # a Server step holds the lock itself, and waits all the same
            others = self.spoken_for(but=step["id"])
            if any(suites.held_by(name, others) for name in names) or not self.take(step["id"], names):
                self.once(suite, f"{step['id']} waits for its locks: {', '.join(step['locks'])}")
                return 0
        elif step:
            return 0  # waiting or failed: the lane stands
        else:
            line, _ = view.pick(suite, self.not_for(suite), only)
            if line is None and not self.state.get("findings", {}).get(suite):
                self.problem(suite, [])
                return 0
            problems = self.lane_problems(suite)
            self.problem(suite, problems)
            if problems or nightly.runs(self.cfg):
                return 0
            if self.deliver(suite):
                self.retry = True  # its queue may have a line more: the next poll reads it anew
                return 0
            others = [name for name in self.state["lanes"] if name != suite and self.lane(name)["step"]]
            if line is None or (ALONE in line.locks and others) or not self.take(line.id, line.locks):
                return 0
            try:
                lane["step"] = self.new_step(line)
            except Exception:
                self.release(line.id)
                raise
            if waited := self.state.get("waits", {}).pop(line.id, None):
                minutes = (time.time() - waited["since"]) / 60
                self.log(f"{line.id} has its locks after {minutes:.0f} min: {', '.join(line.locks)}")
        self.begin(suite)
        return 1

    def problem(self, suite: str, problems: Sequence[str]) -> None:
        """What keeps a lane from starting: said once, and kept for ``NOW.md``."""
        self.once(suite, f"{suite} starts nothing: {'; '.join(problems)}" if problems else "")
        if problems:
            self.lane(suite)["problem"] = "; ".join(problems)
        else:
            self.lane(suite).pop("problem", None)

    def answer_recommended(self, suite: str, view: View) -> None:
        """The operator's standing word: a question that is not theirs alone gets its first option."""
        step = self.lane(suite)["step"]
        if step.get("kept"):
            return
        question = self.question(step["id"])
        option, kept = recommended(question)
        if step.get("auto", 0) >= AUTO_ANSWERS:
            kept = f"the driver has answered {AUTO_ANSWERS} questions of this step already"
        if kept:
            step["kept"] = kept
            self.save()
            self.log(f"{step['id']}: its question stays yours: {kept}")
            return
        step["auto"] = step.get("auto", 0) + 1
        item = {"text": RECOMMENDED.format(option=option)}
        self.on_answer(view.find(step["id"]), item, f"answered by the driver as recommended: {option[:200]}")
        self.review(step["id"], f"{asked(question)[0]} Answered: {option}", f"{SCRATCH}/questions/{step['id']}.md")
        self.save()

    def question(self, ident: str) -> str:
        path = self.cfg.scratch / "questions" / f"{ident}.md"
        return path.read_text(encoding="utf-8") if path.is_file() else ""

    def sign_off_asked(self, suite: str, view: View) -> bool:
        """A batch does not wait for a sign-off: the session that asked for one, before the driver knew
        that, leaves the row open and ends the step."""
        step = self.lane(suite)["step"]
        if step["kind"] != "batch" or step.get("sign_off") or marks(self.question(step["id"])) != {"sign-off"}:
            return False
        step["sign_off"] = True
        said = "its question is a sign-off, which holds no batch"
        self.on_answer(view.find(step["id"]), {}, said, say=template("sign_off"))
        self.save()
        return True

    def review(self, ident: str, text: str, file: str = "", kind: str = "decided") -> None:
        """Put a thing on the list of ``NOW.md`` that the operator reads when they like."""
        with self.mutex:
            now_page.note(self.cfg.scratch, ident, text, file, kind)

    def new_step(self, line: Line) -> dict[str, Any]:
        repo = self.cfg.repo(line.suite)
        step: dict[str, Any] = {
            "id": line.id,
            "kind": line.kind,
            "key": line.key,
            "model": line.model,
            "effort": line.effort,
            "locks": list(line.locks),
            "note": line.note,
            "phase": "ready",
            "do": "start" if line.kind in suites.SESSIONS else line.kind,
            "base": head(repo),
            "session": str(uuid.uuid4()),
            "resumed": False,
            "cuts": 0,
            "findings": True,  # its session has the run-batch that writes a `Findings:` block
        }
        if line.kind == "batch":
            step["rows"] = suites.batch_rows(repo, line.key)
        if line.kind == "plan":
            step["dead"] = sorted(self.view().dead_ends())
        if findings.is_plan(line):
            step["page"] = list(findings.listed(repo))
        if ALONE in line.locks:
            step["heads"] = {suite: head(self.cfg.repo(suite)) for suite in self.cfg.suites()}
        return step

    def begin(self, suite: str) -> None:
        step = self.lane(suite)["step"]
        step.pop("gate_since", None)  # of a driver that stopped in the middle of a gate
        step.update(phase="running", run_before=step.get("run"))
        self.save()
        thread = threading.Thread(target=self.work, args=(suite,), name=suite, daemon=True)
        self.threads[suite] = thread
        thread.start()

    def lane_problems(self, suite: str, offline: bool = False) -> list[str]:
        """What keeps a new step from starting in this repository."""
        repo = self.cfg.repo(suite)
        main = trunk(suite)
        problems: list[str] = []
        if branch(repo) != main:
            problems.append(f"the branch is {branch(repo)}, not {main}")
        changed = changed_paths(repo)
        if changed:
            problems.append(f"{len(changed)} changed path(s) in the tree, first {changed[0]}")
        if (repo / QUESTION).is_file():
            problems.append(f"{QUESTION} is there from another session: read it, remove it")
        if not offline:
            at, wrong = self.fetched.get(suite, (0.0, ""))
            if not at or time.monotonic() - at > FETCH_S:
                fetched = git_run(repo, "fetch", "--quiet", "--no-recurse-submodules", REMOTE, main)
                wrong = last_line(fetched) if fetched.returncode else ""
                self.fetched[suite] = (time.monotonic(), wrong)
            if wrong:
                return [*problems, f"git fetch failed: {wrong}"]
        behind = commits(repo, f"HEAD..{REMOTE}/{main}")
        if behind:
            problems.append(f"{main} is {len(behind)} commit(s) behind {REMOTE}")
        if suite == SUPER:
            others = foreign(self.unpassed())
            return problems + ([f"{len(others)} commit(s) of {main} are not on {REMOTE}: push them first"] if others else [])
        ahead = commits(repo, f"{REMOTE}/{MAIN}..HEAD")
        if ahead and self.lane(suite).get("unpushed") != head(repo):
            problems.append(f"{len(ahead)} commit(s) of {MAIN} are not on {REMOTE}: push them first")
        elif ahead and not offline and not self.publish(suite, "the last step"):
            problems.append("the push of the last step still fails")
        return problems

    def standing(self) -> int:
        """Nothing runs any more: say where each lane stands. 0 when every queue is empty."""
        view = self.view()
        open_lanes = 0
        for suite in view.names:
            step = self.lane(suite)["step"]
            line, passed = view.pick(suite, self.held())
            if step:
                open_question = f"its question is open{': ' + step['kept'] if step.get('kept') else ''}"
                text = f"{step['id']} {step['phase']}: {step.get('check') or open_question}"
            elif suite in view.errors:
                text = view.errors[suite]
            elif line is not None:
                text = f"{line.id} is next"
            elif passed:
                text = f"{passed[0][0].id} waits: {passed[0][1]}"
            else:
                continue
            open_lanes += 1
            print(f"  {suite:<16}{text}")
        print("The driver stops: " + ("see the lanes above." if open_lanes else "every queue is empty."))
        return 1 if open_lanes else 0

    # ---- one step

    def work(self, suite: str) -> None:
        """A lane's thread: one step from its start to its end."""
        lane = self.lane(suite)
        step = lane["step"]
        try:
            if step["do"] == "publish":
                self.finish(suite)
            elif step["do"] == "close":
                self.close(suite)
            elif step["do"] == "repin":
                self.repin(suite)
            else:
                self.session(suite)
        except NoStack as error:
            tries = self.no_stack[1] + 1 if self.no_stack else 1
            self.no_stack = (time.monotonic(), tries, str(error))
            again = f"tried again in {STACK_RETRY_S / 60:.0f} min"
            self.log(f"{step['id']} is not started, the stack does not answer: {error}; {again}")
            if step["do"] == "start":
                lane["step"] = None
            else:
                step["phase"] = "ready"
        except Exception as error:  # the lane stops where it is and says why; the others go on
            if not isinstance(error, (DriveError, QueueError, repin.RepinError)):
                trace = self.cfg.scratch / "runs" / f"{step['id']}.error.txt"
                trace.parent.mkdir(parents=True, exist_ok=True)
                trace.write_text(traceback.format_exc(), encoding="utf-8")
            self.fail(suite, f"{type(error).__name__}: {error}")
        finally:
            self.release(step["id"], keep=KEEPS.get(suite, "") if lane["step"] else "")
            lane["last"] = now()
            self.save()
            self.wake.set()

    def need_stack(self, suite: str) -> None:
        """The stack answers, or its containers are started now. Raises when neither helps."""
        with self.containers:
            self.stack_up(suite)

    def stack_up(self, suite: str) -> None:
        step = self.lane(suite)["step"]
        server = self.cfg.repo("Server")
        values = nightly.stack_environment(server)
        if not nightly.answers(f"{values['PLANTLIBRARY_STACK_SERVER_URL']}/api/v1/health/ready", READY_S):
            self.log(f"{step['id']} needs the stack and it does not answer: its containers are started")
            changed = changed_paths(server)
            if changed and suite != "Server":  # it would run, and migrate to, half of somebody's work
                raise NoStack(f"the Server's tree has {len(changed)} changed path(s), first {changed[0]}")
            log = self.cfg.scratch / "runs" / f"{step['id']}.stack.txt"
            log.parent.mkdir(parents=True, exist_ok=True)
            if why := nightly.start_containers(server, values, self.cfg.docker, log, migrate=not changed):
                raise NoStack(why)
            self.log(f"{step['id']}: the stack is up")
        self.no_stack = None

    def session(self, suite: str) -> None:
        """A step with a session, from its start to its end."""
        step = self.lane(suite)["step"]
        who = f"PlantLibrary driver: {step['id']}"
        emulator = "EMULATOR" in step["locks"]
        if emulator:  # it does not start into another project's heavy run; that one ends within the hour
            machine_lock.wait_for(machine_lock.HEAVY, who, MACHINE_WAIT_S, self.log, but="PlantLibrary")
        slot = machine_lock.held(machine_lock.EMULATOR, who, MACHINE_WAIT_S, self.log)
        with slot if emulator else contextlib.nullcontext():
            self.run_session(suite)

    def run_session(self, suite: str) -> None:
        step = self.lane(suite)["step"]
        if suites.uses_stack(step["locks"]) and step["do"] in ("start", "resume"):
            self.need_stack(suite)
        if step["do"] == "start":
            view = self.view()
            line = view.find(step["id"])
            acts = view.open_acts(line)
            also = f"; it does not wait for {', '.join(x.id for x in acts)}" if acts else ""
            self.log(f"{step['id']} started: {step['kind']} on {step['model']}/{step['effort']}, {suite}{also}")
            run = self.launch(suite, prompt_for(self.cfg, line, acts), resume=False)
        elif step["do"] == "resume":
            self.log(f"{step['id']} goes on with your answer")
            run = self.launch(suite, step["say"], resume=True)
        else:
            run = self.wait_for(suite, None)
        while True:
            self.record_cost(suite, run)
            run = self.wait_out_limit(suite, run)
            if not run.result and not run.timed_out and run.exit_code is None:
                if suites.uses_stack(step["locks"]):
                    self.need_stack(suite)  # what ended the session, a restart say, may have ended the stack
                step["cuts"] += 1
                if step["cuts"] > 2:
                    return self.fail(suite, "the session was cut off three times")
                self.log(f"{step['id']} was cut off; the session goes on")
                run = self.launch(suite, template("cut"), resume=True)
                continue
            verdict = self.verify(suite, run)
            if verdict.question:
                if step["kind"] != "batch" or step.get("sign_off") or marks(verdict.question) != {"sign-off"}:
                    return self.park(suite, verdict.question)
                step["sign_off"] = True
                self.keep_question(suite, verdict.question)
                self.log(f"{step['id']} asks for a sign-off, which holds no batch: its row stays open, the step ends")
                self.save()
                run = self.launch(suite, template("sign_off"), resume=True)
                continue
            if not verdict.problem:
                step["held"] = verdict.held
                return self.finish(suite)
            if verdict.gate:
                # The complete gate is the driver's alone, so its red is news to the session. It gets another
                # one back only when it has committed something against the last.
                at = head(self.cfg.repo(suite))
                reds = step.get("gate_reds", 0)
                if reds >= GATE_RESUMES or at == step.get("red_at"):
                    return self.fail(suite, verdict.problem)
                step.update(gate_reds=reds + 1, red_at=at)
                output = Path(verdict.gate)
                said = output.read_text(encoding="utf-8", errors="replace").strip()
                values = {"commit": at[:7], "output": said, "path": output.as_posix()}
                task = step["kind"] == "task"
                say = template("gate_task", **values) if task else template("gate", key=step["key"], **values)
                if verdict.consumers:
                    say = template("consumers", **values)
            else:
                if step["resumed"]:
                    return self.fail(suite, verdict.problem)
                step["resumed"] = True
                say = template("resume", problem=verdict.problem)
            self.log(f"{step['id']} check {verdict.problem}; the session is resumed")
            self.lock_again(suite)
            self.save()
            run = self.launch(suite, say, resume=True)

    def launch(self, suite: str, prompt: str, resume: bool) -> Run:
        """Start a ``claude`` process that outlives this driver, and wait for it."""
        step = self.lane(suite)["step"]
        self.lock_again(suite)
        command = self.cfg.claude_command or find_claude()
        version = claude_version(command)
        if version is None or version < MIN_VERSION:
            need = ".".join(map(str, MIN_VERSION))
            raise DriveError(f"{command[0]} is version {version}; the models need {need} or newer")
        runs = self.cfg.scratch / "runs"
        runs.mkdir(parents=True, exist_ok=True)
        write_settings(self.cfg)
        (self.cfg.scratch / "mcp-empty.json").write_text('{"mcpServers": {}}\n', encoding="utf-8")
        name = f"{step['id']}_{dt.datetime.now():%m%d-%H%M%S-%f}"[:-3]
        (runs / f"{name}.prompt.txt").write_bytes(prompt.encode("utf-8"))
        arguments = session_arguments(
            self.cfg, step["id"], step["model"], step["effort"], step["session"], resume
        )
        turn = {GATE_TURN: f"PlantLibrary session: gate {suite} {step['id']}"} if suite in MACHINE_SUITES else {}
        with (
            (runs / f"{name}.prompt.txt").open("rb") as stdin,
            (runs / f"{name}.json").open("wb") as stdout,
            (runs / f"{name}.stderr.txt").open("wb") as stderr,
        ):
            process = subprocess.Popen(
                [*command, *arguments],
                cwd=self.cfg.repo(suite),
                env={**child_environment(), nightly.STEP: step["id"], **turn},
                stdin=stdin,
                stdout=stdout,
                stderr=stderr,
                # a console of its own: neither Ctrl+C nor a closed window ends the session
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)
                | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
            )
        with self.mutex:
            step.update(run=name, pid=process.pid, created=process_started(process.pid), begun=time.time())
            self.save()
        return self.wait_for(suite, process)

    def wait_for(self, suite: str, process: subprocess.Popen[bytes] | None) -> Run:
        """Wait for the step's session: a child of this driver, or one a former driver started."""
        step = self.lane(suite)["step"]
        begun = step.get("begun", time.time())
        most = self.cfg.timeout_s * (TASK_TIMES if step["kind"] == "task" else 1)
        timed_out = False
        code: int | None = None
        while True:
            if process is not None:
                with contextlib.suppress(subprocess.TimeoutExpired):
                    code = process.wait(min(5.0, most))
                    break
            elif not step.get("created") or process_started(step["pid"]) != step["created"]:
                break
            else:
                time.sleep(min(2.0, self.cfg.poll_s))
            if time.time() - begun > most:
                timed_out = True
                end_tree(step["pid"])
                if process is not None:
                    process.wait(60)
                break
        name = step.get("run", "")
        runs = self.cfg.scratch / "runs"
        out, err = (
            (runs / f"{name}{end}").read_text(encoding="utf-8", errors="replace")
            if name and (runs / f"{name}{end}").is_file()
            else ""
            for end in (".json", ".stderr.txt")
        )
        return Run(name, parse_result(out), code, time.time() - begun, timed_out, err)

    def wait_out_limit(self, suite: str, run: Run) -> Run:
        step = self.lane(suite)["step"]
        tries = 0
        while run.limited and tries < LIMIT_TRIES:
            tries += 1
            minutes = self.cfg.limit_wait_s / 60
            self.log(f"{step['id']} met a usage limit; try {tries} in {minutes:.0f} min")
            with (self.cfg.scratch / "limits.log").open("a", encoding="utf-8") as f:
                f.write(f"{now()}\t{run.name}\t{json.dumps(run.result)[:600]}\t{run.stderr[:300]!r}\n")
            time.sleep(self.cfg.limit_wait_s)
            run = self.launch(suite, template("limit"), resume=True)
            self.record_cost(suite, run)
        return run

    def record_cost(self, suite: str, run: Run) -> None:
        """One line per run. A resumed session reports its cost so far, the first run included."""
        step = self.lane(suite)["step"]
        usage = run.result.get("usage")
        usage = usage if isinstance(usage, dict) else {}
        known = {
            **{name: usage.get(name, "") for name in COSTS[8:12]},
            **{name: run.result.get(name, "") for name in ("subtype", "num_turns", "total_cost_usd")},
            **{"at": now(), "suite": suite, "id": step["id"], "run": run.name, "model": step["model"]},
            **{"exit": run.exit_code, "seconds": f"{run.seconds:.0f}", "session_id": step["session"]},
        }
        self.table("costs.tsv", COSTS, [known[name] for name in COSTS])

    # ---- the checks

    def verify(self, suite: str, run: Run) -> Verdict:
        step = self.lane(suite)["step"]
        if run.timed_out:
            return Verdict(f"a: the session ran past {run.seconds / 3600:.1f} hours")
        if not run.ok:
            said = str(run.result.get("result") or run.stderr or "no result").strip()[:200]
            return Verdict(f"a: the session ended as {run.result.get('subtype')}, exit {run.exit_code}: {said}")
        report = str(run.result.get("result") or "")
        if step.get("findings"):
            # a session that goes on ends with a report again, not always a whole one: the later line counts
            step["found"] = step.get("found", {}) | findings.of_report(report, step["id"])
        for name, field_name in (("review", "For review"), ("needs", "Needs you")):
            if text := findings.field(report, field_name):
                step[name] = text
        question = self.cfg.repo(suite) / QUESTION
        if question.is_file():
            return Verdict(question=question.read_text(encoding="utf-8", errors="replace").strip() or "?")
        if step["kind"] in ("batch", "task") and step.get("findings"):
            if wrong := findings.bad_findings(report, step["key"]):
                text = f"f: {len(wrong)} line(s) of the report's `Findings:` block have not the form of run-batch §6: "
                return Verdict(f"{text}{' // '.join(wrong[:3])[:600]}. End the report with the whole block again")
        elif step.get("findings"):  # plan-batch names no form for a plan act's report: said, and not held against it
            for row in findings.bad_findings(report, step["key"]):
                self.log(f"{step['id']}: a finding of its report is on no page, it has not the form of run-batch §6: {row}")
        return self.verify_work(suite)

    def verify_work(self, suite: str) -> Verdict:
        """The checks that read the repository: c the tree, d the rows and files, e the gate."""
        step = self.lane(suite)["step"]
        repo = self.cfg.repo(suite)
        if why := self.loose_ends(suite):
            return Verdict(f"c: {why}")
        for name in self.moved(suite):
            if why := self.loose_ends(name):
                return Verdict(f"c: {name}: {why}")
        if not foreign(commits(repo, f"{step['base']}..HEAD")):
            return Verdict("c: HEAD did not move: the step made no commit")
        problems, held = self.verify_files(suite)
        if problems:
            return Verdict(f"d: {'; '.join(problems[:6])}")
        # the session has ended and its tree is in order: the gate needs none of the locks
        self.release(step["id"], keep=KEEPS.get(suite, ""))
        step["gate_since"] = time.time()  # from here on a silent session is none
        self.save()
        try:
            for name in [*self.moved(suite), suite]:
                base = step["base"] if name == suite else step["heads"][name]
                code, last, output = self.gate(name, step["id"], base)
                if code:
                    where = f", {name}" if name != suite else ""
                    return Verdict(f"e: python ../scripts/gate/gate.py exited {code}{where}: {last}", gate=str(output))
            step["gate_record"] = str(output.with_name(output.name.replace(".gate.txt", ".record.json")))
            shutil.copyfile(repo / ".tmp" / "gate" / "record.json", step["gate_record"])
            if consumers.CONTRACTS in (suite, *self.moved(suite)) and (broken := self.try_consumers(suite)):
                return broken
        finally:
            del step["gate_since"]
        return Verdict(held=held)

    def try_consumers(self, suite: str) -> Verdict | None:
        """Contracts are not pushed before each suite that reads them has been tried with them
        (``consumers.py``). Nothing where the step changed no file that another suite reads."""
        step = self.lane(suite)["step"]
        contracts = self.cfg.repo(consumers.CONTRACTS)
        old = git(contracts, "rev-parse", step["base"] if suite == consumers.CONTRACTS else step["heads"][consumers.CONTRACTS])
        new = head(contracts)
        changed = git(contracts, "diff", "--name-only", "--no-renames", "-z", old, new).split("\0")
        changed = [path for path in changed if path]
        if not consumers.read_by_others(changed):
            return None
        # a task that ran alone may have changed the consumer with its contracts; else what master records
        recorded = {row.split("\t")[1]: row.split()[2] for row in git(self.cfg.root, "ls-tree", "HEAD").splitlines()}
        ours = self.moved(suite)
        present = [name for name in consumers.names() if name in self.cfg.suites()]
        commits = {n: head(self.cfg.repo(n)) if n in ours else recorded[self.cfg.repo(n).name] for n in present}
        if not commits:
            return None
        self.log(f"{step['id']}: the contracts {new[:7]} are tried with {', '.join(commits)} before the push")
        stem = self.cfg.scratch / "runs" / f"{step['id']}_{dt.datetime.now():%m%d-%H%M%S}.consumers"
        stem.parent.mkdir(parents=True, exist_ok=True)
        who = f"PlantLibrary driver: consumers {step['id']}"
        with machine_lock.held(machine_lock.HEAVY, who, MACHINE_WAIT_S, self.log), self.gates[True]:
            started = time.monotonic()
            try:
                greens = consumers.Greens(self.cfg.scratch / "consumers.json")
                env = child_environment()
                found = consumers.check(self.cfg.root, new, old, commits, env, stem, nightly.red_tests, greens)
            except clean_checkout.CannotCheckOut as error:
                raise DriveError(f"g: the contracts could not be tried with their consumers, nothing is pushed: {error}") from error
        output = Path(f"{stem}.txt")
        output.write_text(found.text, encoding="utf-8")
        for name, run in found.proven.items():
            self.log(f"{step['id']}: {name} is not run again: green in {run} with the same contracts, commit and checks")
        for name, reds in found.before.items():
            self.log(f"{step['id']}: {name} was red before this step as well: {', '.join(reds[:5])}")
        meant = consumers.accepted(contracts, changed)
        for name in sorted(found.reds.keys() & meant.keys()):
            text = f"{name} breaks with these contracts, as {Path(meant[name]).name} says: {', '.join(found.reds[name][:3])}"
            self.log(f"{step['id']}: {text}")
            self.review(step["id"], text, meant[name])
        broken = {name: reds for name, reds in found.reds.items() if name not in meant}
        said = "; ".join(f"{name}: {', '.join(reds[:5])}" for name, reds in broken.items())
        self.log(f"{step['id']}: the consumers took {time.monotonic() - started:.0f} s{', red' if broken else ''}")
        if not broken:
            return None
        return Verdict(f"g: these contracts break a suite that reads them: {said[:600]}", gate=str(output), consumers=True)

    def loose_ends(self, suite: str) -> str:
        """What a step has left in a repository that is not on its branch, or not committed."""
        repo = self.cfg.repo(suite)
        if branch(repo) != trunk(suite):
            return f"the branch is {branch(repo)}, not {trunk(suite)}"
        with self.master if suite == SUPER else contextlib.nullcontext():  # not while the driver writes a page there
            changed = changed_paths(repo)
        if not changed:
            return ""
        gone = tree_paths(repo, "D")
        text = f"{len(changed)} path(s) are not committed: {', '.join(changed[:5])}"
        if gone:
            text += f"; {len(gone)} of them are deleted: {', '.join(gone[:5])}. One that was not meant to go comes "
            text += "back with `git checkout-index -- <path>`, which overwrites nothing"
        return text

    def moved(self, suite: str) -> list[str]:
        """The suites that a task which runs alone has committed in, or left changes in: its to answer for."""
        heads: dict[str, str] = (self.lane(suite)["step"] or {}).get("heads", {})
        return [name for name, sha in heads.items() if head(self.cfg.repo(name)) != sha or changed_paths(self.cfg.repo(name))]

    def verify_files(self, suite: str) -> tuple[list[str], list[str]]:
        """The batch's rows, the batch files the step touched, and the queue. Returns the problems,
        and the rows that stay open for a reason that is written down."""
        step = self.lane(suite)["step"]
        repo = self.cfg.repo(suite)
        problems: list[str] = []
        held: list[str] = []
        step["signs"] = {}
        touched = git(repo, "diff", "--name-status", "--no-renames", f"{step['base']}..HEAD", "--", "implementation")
        files = {path: status for status, path in (row.split("\t", 1) for row in touched.splitlines())}
        removed = git(repo, "diff", "--name-only", "--find-renames", "--diff-filter=D", "-z", f"{step['base']}..HEAD")
        product = [path for path in removed.split("\0") if path and not path.startswith("implementation/")]
        if product:
            self.log(f"{step['id']} deleted {len(product)} tracked file(s) in its commits: {', '.join(product[:5])}")
        if step["kind"] == "batch":
            decisions = [
                path
                for path in files
                if "/decisions/" in path and (repo / path).is_file() and path.endswith(".md")
            ]
            try:
                rows = suites.batch_rows(repo, step["key"])
            except QueueError as error:
                rows = {}
                problems.append(str(error))
            for row, status in rows.items():
                word = suites.first_word(status)
                before = suites.first_word(step.get("rows", {}).get(row, "todo"))
                if word == "done":
                    continue
                by = [p for p in decisions if row in (repo / p).read_text(encoding="utf-8")]
                if word in ("gated", "deferred") and word == before:
                    held.append(f"{row} {word} as before")
                elif by:
                    held.append(f"{row} {word} ({Path(by[0]).stem})")
                    if signs := [p for p in by if "[sign-off]" in (repo / p).read_text(encoding="utf-8")]:
                        step["signs"][row] = signs[0]
                else:
                    problems.append(f"{row} is {word} and no decision file of this step names it")
        try:
            queued = {line.key for line in suites.queue(suite, repo)}
        except QueueError as error:
            return [*problems, f"{suites.QUEUE}: {error}"], held
        for path, status in files.items():
            if re.fullmatch(r"implementation/[^/]+/batches/[^/]+\.md", path) and status != "D":
                file = repo / path
                problems += [f"{file.name}: {why}" for why in suites.batch_file_problems(file)[:3]]
                if status == "A" and file.stem not in queued:
                    problems.append(f"{file.name} is new and {suites.QUEUE} has no line for it")
        if left := [ident for ident in findings.listed(repo) if ident in step.get("page", [])]:
            problems.append(f"{findings.PAGE} still has {', '.join(left)}: each gets a row, or is closed with its reason")
        step["for_review"] = [
            path
            for path, status in files.items()
            if status == "A" and "/decisions/" in path and "for review" in (repo / path).read_text(encoding="utf-8").lower()
        ]
        if step["kind"] == "plan":
            view = self.view()
            for ident, why in view.dead_ends().items():
                if ident not in step.get("dead", []) and view.find(ident).suite == suite:
                    problems.append(f"{suites.QUEUE}: {ident} can never start: {why}")
        return problems, held

    def gate(self, suite: str, name: str, base: str) -> tuple[int, str, Path]:
        """The suite's machine tier, run by the driver itself; what differs from ``base`` may make a
        step light. A gate that runs something heavy waits for the machine; it says so in lines that begin with
        its name, and they go into the log as they come. It asks for its slot when it can run (``--slot``), and its
        seconds count from there. Its output stays, each run's in the file that is returned, and a red one's record."""
        who = f"PlantLibrary driver: gate {suite} {name}"
        turn = {GATE_TURN: who} if suite in MACHINE_SUITES else {}
        record = self.cfg.repo(suite) / ".tmp" / "gate" / "record.json"
        rows: list[str] = []
        before = record.stat().st_mtime_ns if record.is_file() else 0
        started = time.monotonic()
        with contextlib.ExitStack() as slot, subprocess.Popen(
            [sys.executable, "-B", str(self.cfg.root / "scripts" / "gate" / "gate.py"), "--base", base, "--slot"],
            cwd=self.cfg.repo(suite),
            env={**child_environment(), **turn},
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            stdin=subprocess.PIPE,
        ) as done:
            assert done.stdin and done.stdout
            for row in done.stdout:
                if row.startswith(GATE_SLOT):
                    slot.enter_context(self.gates[row.split()[1] == "heavy"])
                    started = time.monotonic()
                    with contextlib.suppress(OSError):  # it has ended: its exit code says how
                        done.stdin.write("go\n")
                        done.stdin.flush()
                    continue
                rows.append(row)
                if row.startswith(f"{who}: "):
                    self.log(row.strip())
        seconds = f"{time.monotonic() - started:.0f}"
        out = "".join(rows)
        path = self.cfg.scratch / "runs" / f"{name}_{dt.datetime.now():%m%d-%H%M%S-%f}"[:-3]
        path.parent.mkdir(parents=True, exist_ok=True)
        output = Path(f"{path}.gate.txt")
        output.write_text(out, encoding="utf-8")
        self.table(
            "gates.tsv", ("at", "suite", "id", "exit", "seconds"), (now(), suite, name, done.returncode, seconds)
        )
        said = [row.strip() for row in out.splitlines() if row.strip()]
        red = [row for row in said if row.startswith(("FAIL", "----", "GATE"))]
        last = " / ".join((red or said)[:4])[:600] or "no output"
        if done.returncode and record.is_file() and record.stat().st_mtime_ns != before:
            shutil.copyfile(record, f"{path}.gate.json")
            tests = red_tests(json.loads(record.read_text(encoding="utf-8")))
            more = f" and {len(tests) - 5} more" if len(tests) > 5 else ""
            last += f"; red: {', '.join(tests[:5])}{more}" if tests else ""
        return done.returncode, last, output

    # ---- how a step ends

    def finish(self, suite: str) -> None:
        """Every check held: mark the line, push the suite, move the gitlink, push master."""
        lane = self.lane(suite)
        step = lane["step"]
        repo = self.cfg.repo(suite)
        step["do"] = "publish"  # a driver that stops from here on goes on from here
        self.save()
        line = self.view().find(step["id"])
        for name in self.moved(suite):  # a task that ran alone: first the suites it changed, then master
            self.publish(name, step["id"])
        with self.master if suite == SUPER else contextlib.nullcontext():
            if line.state != "done" or suites.QUEUE in changed_paths(repo):
                self.mark(suite, line)
            if suite == SUPER:
                lane["passed"] = head(repo)  # its commits have had their gate: master may go out with them
        self.hand_over(suite)
        self.publish(suite, step["id"])
        lane["step"] = None
        self.save()

    def mark(self, suite: str, line: Line) -> None:
        """The driver's commit at the end of a step: the line done, the batch's record, the lines that follow
        from it, and the findings that are this suite's own. The same again after a stop in the middle."""
        step = self.lane(suite)["step"]
        repo = self.cfg.repo(suite)
        sha = line.status.split()[1] if line.state == "done" else head(repo, short=True)
        body = ""
        if step["kind"] == "plan":
            body = f"Added: {', '.join(self.lines_since(suite, step['base'])) or 'none'}"
        if line.state != "done":
            suites.set_status(repo / suites.QUEUE, step["id"], f"done {sha}")
        paths = [suites.QUEUE, *self.write_record(suite)]
        self.collect(suite)
        new = self.after_sign_off(suite, line)
        found, planned = self.to_page(suite)
        if new + planned:
            suites.insert_lines(repo / suites.QUEUE, [*new, *planned], after=step["id"])
        paths += [findings.PAGE] if found else []
        git(repo, "add", "--", *paths)
        text = ["-m", f"{SUBJECT}{step['id']} done at {sha}", *(["-m", body] if body else [])]
        git(repo, "commit", "-q", *text, "--", *paths)
        self.delivered(suite)
        held = f"; left open: {', '.join(step['held'])}" if step.get("held") else ""
        self.log(f"{step['id']} done at {sha}{held}")
        for row in [*new, *planned]:
            self.log(f"{suite}: a line of the driver's in its queue: {' | '.join(suites.split_cells(row)[1:3])}")

    def lines_since(self, suite: str, base: str) -> list[str]:
        """The ids that the queue has now and had not at ``base``, and those that stood there as ``skip``
        and are open now: a plan act that takes a held line up again wrote it as well."""
        repo = self.cfg.repo(suite)
        before = {
            cells[1].strip("`"): cells[0].strip()
            for raw in git(repo, "show", f"{base}:{suites.QUEUE}").splitlines()
            if raw.lstrip().startswith("|") and len(cells := suites.split_cells(raw)) == len(suites.CELLS)
        }
        return [
            x.id
            for x in suites.queue(suite, repo)
            if (x.id not in before or (before[x.id] == "skip" and x.state == "todo")) and not findings.is_plan(x)
        ]

    def after_sign_off(self, suite: str, line: Line) -> list[str]:
        """A row that lacks only the operator's sign-off: the line for them, and the batch's next run, which
        waits for it. Nothing else does."""
        step = self.lane(suite)["step"]
        signs: dict[str, str] = step.get("signs") or {}
        lines = suites.queue(suite, self.cfg.repo(suite))
        runs = [int(x.id.rsplit(".", 1)[1]) for x in lines if x.key == line.key and x.repeat]
        if not signs or any(x.key == line.key and x.state == "todo" and x.id != line.id for x in lines):
            return []
        rows, files = ", ".join(signs), ", ".join(dict.fromkeys(signs.values()))
        asks = [ident for ident in line.requires if any(x.id == ident for x in self.view().open_acts(line))]
        new = []
        if not asks:
            asks = [suites.next_id(lines, line.prefix, "O")]
            note = f"your sign-off of {rows}: what to look at stands in {files}. What is not right goes into that file; then ack"
            new.append(f"| todo | {asks[0]} | operator | - | - | - | - | {note} |")
        repeat = f"{line.key}.{max([1, *runs]) + 1}"
        note = f"after your word on it: {rows} only; read {files} and close the row, or do what it says is not right"
        cells = ("todo", repeat, "batch", line.model, line.effort, ", ".join(line.locks) or "-", ", ".join(asks), note)
        return [*new, f"| {' | '.join(cells)} |"]

    # ---- the findings

    def collect(self, suite: str) -> None:
        """Take the findings of a step's report over into the state: from here on they are safe until each
        stands on the page of the suite that has to act."""
        step = self.lane(suite)["step"]
        with self.mutex:
            pending = self.state.setdefault("findings", {})
            for ident, line in step.pop("found", {}).items():
                pending.setdefault(findings.lane(line), {})[ident] = line
            self.save()

    def to_page(self, suite: str) -> tuple[bool, list[str]]:
        """Write a suite's findings onto its page, not committed; the plan line they need, not yet queued."""
        repo = self.cfg.repo(suite)
        pending = dict(self.state.get("findings", {}).get(suite, {}))
        found = findings.add(repo, "the superproject" if suite == SUPER else suite, pending) if pending else False
        found = found or findings.PAGE in changed_paths(repo)
        lines = suites.queue(suite, repo)
        if suite == SUPER or not findings.due(findings.listed(repo).values()):
            return found, []
        if any(findings.is_plan(x) and x.state == "todo" for x in lines):
            return found, []
        return found, [findings.plan_line(lines, next(iter(suites.packages(repo))))]

    def delivered(self, suite: str) -> None:
        with self.mutex:
            pending = self.state.get("findings", {}).get(suite, {})
            for ident in [ident for ident in pending if ident in findings.listed(self.cfg.repo(suite))]:
                del pending[ident]
            self.save()

    def deliver(self, suite: str) -> bool:
        """Findings of another suite's batch, in a commit of their own while this lane is idle."""
        if not self.state.get("findings", {}).get(suite):
            return False
        repo = self.cfg.repo(suite)
        with self.master if suite == SUPER else contextlib.nullcontext():
            idents = list(self.state["findings"][suite])
            found, planned = self.to_page(suite)
            paths = [findings.PAGE] if found else []
            if planned:
                suites.insert_lines(repo / suites.QUEUE, planned)
                paths.append(suites.QUEUE)
            if paths:
                git(repo, "add", "--", *paths)
                git(repo, "commit", "-q", "-m", f"{SUBJECT}findings {idents[0]}{' and more' if idents[1:] else ''}", "--", *paths)
            with self.mutex:
                del self.state["findings"][suite]
                self.save()
        self.log(f"{suite}: {len(idents)} finding(s) of other suites on its page{', and a plan line' if planned else ''}")
        self.publish(suite, "findings")
        return True

    def hand_over(self, suite: str) -> None:
        """What a step leaves for the operator to read, on the list of ``NOW.md``."""
        step = self.lane(suite)["step"]
        folder = "" if suite == SUPER else f"{self.cfg.repo(suite).name}/"
        for path in step.get("for_review", []):
            first = (self.cfg.repo(suite) / path).read_text(encoding="utf-8").strip().splitlines()[:1]
            self.review(step["id"], (first or [path])[0].lstrip("# "), folder + path)
        if step.get("review"):
            self.review(step["id"], step["review"])
        if step.get("needs"):
            self.review(step["id"], step["needs"], kind="needs")
        if suite == SUPER:
            span = f"{step['base']}..HEAD"
            if git(self.cfg.root, "diff", "--name-only", span, "--", *OURS):
                self.state["restart"] = f"{step['id']} has changed the driver or the gate"
                self.log(f"{self.state['restart']}: pause and run again, so that it is in force")

    def write_record(self, suite: str) -> list[str]:
        """A batch's evidence, ``validation/<KEY>_gate.json``: the record of the complete gate at its commit.
        One that the session committed itself, for a real-tier step or by an older text, is kept inside."""
        step = self.lane(suite)["step"]
        repo = self.cfg.repo(suite)
        source = Path(step.get("gate_record") or "")
        if step["kind"] != "batch" or not source.is_file():
            return []
        path = f"{suites.packages(repo)[step['key'].rsplit('-B', 1)[0]]}/validation/{step['key']}_gate.json"
        record = {**json.loads(source.read_text(encoding="utf-8")), "key": step["key"]}
        if git(repo, "diff", "--name-only", "--diff-filter=AM", f"{step['base']}..HEAD", "--", path).strip():
            with contextlib.suppress(ValueError):
                record["session_record"] = json.loads(git(repo, "show", f"HEAD:{path}"))
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        (repo / path).write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return [path]

    def fail(self, suite: str, why: str) -> None:
        step = self.lane(suite)["step"]
        step.update(phase="failed", check=why)
        self.save()
        self.log(f"{step['id']} FAILED, {suite} stands: {why}")

    def park(self, suite: str, question: str) -> None:
        """A question for the operator: the lane waits, the page of open questions gets its line."""
        step = self.lane(suite)["step"]
        self.keep_question(suite, question)
        step.pop("kept", None)
        step.update(phase="waiting", check="", question=question.splitlines()[0].lstrip("# ")[:200])
        self.save()
        step["question_id"] = self.open_question(suite, step["id"], question)
        self.save()
        self.log(f"{step['id']} WAITS for your answer ({SCRATCH}/questions/{step['id']}.md): {step['question']}")

    def keep_question(self, suite: str, question: str) -> None:
        """Take the question out of the suite and into the driver's scratch."""
        target = self.cfg.scratch / "questions" / f"{self.lane(suite)['step']['id']}.md"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(question + "\n", encoding="utf-8")
        (self.cfg.repo(suite) / QUESTION).unlink()

    def repin(self, suite: str) -> None:
        """The version-only re-pin: the script's sync, the suite's gate, one commit."""
        step = self.lane(suite)["step"]
        repo = self.cfg.repo(suite)
        self.log(f"{step['id']} started: re-pin to design {step['note'].split()[0]}, no session, {suite}")
        version = step["note"].split()[0]
        done = repin.apply(repo, self.cfg.root / CONTRACTS, version, step["id"], self.cfg.scratch)
        code, last, _ = self.gate(suite, step["id"], step["base"])
        if code:
            raise DriveError(f"the re-pin is in the tree, not committed: the gate exited {code}: {last}")
        paths = changed_paths(repo)
        git(repo, "add", "--", *paths)
        text = f"{step['id']}: re-pin to design {version} (SharedContracts {done.new_sha}), version only"
        git(repo, "commit", "-q", "-m", text, "--", *paths)
        self.finish(suite)

    def close(self, suite: str) -> None:
        """A step finished by hand: the same checks of the repository, then the same end."""
        step = self.lane(suite)["step"]
        self.log(f"{step['id']} is closed at {step['at']}: checking")
        verdict = self.verify_work(suite)
        if verdict.problem:
            return self.fail(suite, verdict.problem)
        step["held"] = verdict.held
        return self.finish(suite)

    # ---- the pushes

    def push(self, repo: Path, name: str) -> str:
        """A plain push, tried three times. Returns what went wrong, or nothing."""
        for wait in (0, 5, 20):
            time.sleep(min(wait, self.cfg.poll_s))
            done = git_run(repo, "push", REMOTE, name)
            if done.returncode == 0:
                return ""
        return last_line(done)

    def publish(self, suite: str, ident: str) -> bool:
        if suite == SUPER:
            with self.master:
                try:
                    self.push_master()
                except DriveError as error:
                    self.log(f"master is not pushed: {error}")
            return not self.said.get("master")
        lane = self.lane(suite)
        repo = self.cfg.repo(suite)
        problem = self.push(repo, MAIN)
        lane["unpushed"] = head(repo) if problem else None
        self.save()
        if problem:
            self.log(f"{suite}: the push failed, tried again before the next step: {problem}")
            return False
        with self.master:
            try:
                self.commit_gitlink(suite, ident)
                self.push_master()
            except DriveError as error:
                self.log(f"the superproject was left as it is: {error}")
        return True

    def commit_gitlink(self, suite: str, ident: str) -> None:
        repo = self.cfg.repo(suite)
        if branch(self.cfg.root) != MASTER:
            raise DriveError(f"its branch is {branch(self.cfg.root)}, not {MASTER}")
        if git(self.cfg.root, "ls-tree", "HEAD", repo.name).split()[2] != head(repo):
            text = f"{SUBJECT}{ident} - {suite} {head(repo, short=True)}"
            git(self.cfg.root, "commit", "-q", "-m", text, "--", repo.name)

    def unpassed(self) -> list[tuple[str, str]]:
        """The commits of ``master`` that are not on its remote, but for a task's that have had their gate."""
        passed = self.lane(SUPER).get("passed") if SUPER in self.state["lanes"] else ""
        return commits(self.cfg.root, f"{REMOTE}/{MASTER}..{MASTER}", *([f"^{passed}"] if passed else []))

    def push_master(self) -> None:
        """Push ``master`` when all it is ahead by is the driver's own and each gitlink is on its
        suite's remote. Otherwise it says what holds the push and leaves it."""
        root = self.cfg.root
        if branch(root) != MASTER:
            return self.once("master", f"master is not pushed: the branch is {branch(root)}")
        fetched = git_run(root, "fetch", "--quiet", "--no-recurse-submodules", REMOTE, MASTER)
        ahead = commits(root, f"{REMOTE}/{MASTER}..{MASTER}") if not fetched.returncode else []
        if fetched.returncode:
            return self.once("master", f"master is not pushed: git fetch failed: {last_line(fetched)}")
        if not ahead:
            return self.once("master", "")
        others = foreign(self.unpassed())
        if others:
            sha, subject = others[-1]
            text = f"master is not pushed: {len(others)} commit(s) are not the driver's, first {sha} {subject[:60]}"
            return self.once("master", text)
        for suite in self.cfg.suites():
            sha = git(root, "ls-tree", MASTER, self.cfg.repo(suite).name).split()[2]
            found = git_run(self.cfg.repo(suite), "branch", "-r", "--contains", sha)
            if found.returncode or not found.stdout.strip():
                return self.once("master", f"master is not pushed: {suite} {sha[:7]} is not on its remote")
        problem = self.push(root, MASTER)
        return self.once("master", f"master is not pushed: {problem}" if problem else "")

    # ---- the page of open questions

    def edit_questions(self, subject: str, edit: Any) -> str:
        """Change the page and commit it alone. Returns what ``edit`` returns, or nothing when the
        page is not there or somebody else is editing it: the question itself is in the scratch."""
        path = self.cfg.root / QUESTIONS_PAGE
        with self.master:
            if not path.is_file() or QUESTIONS_PAGE in changed_paths(self.cfg.root):
                self.log(f"{QUESTIONS_PAGE} was not changed: {subject}")
                return ""
            with path.open(encoding="utf-8", newline="") as f:
                old = f.read()
            text, found = edit(old.replace("\r\n", "\n"))
            with path.open("w", encoding="utf-8", newline="") as f:
                f.write(text.replace("\n", "\r\n") if "\r\n" in old else text)
            try:
                git(self.cfg.root, "commit", "-q", "-m", f"{SUBJECT}{subject}", "--", QUESTIONS_PAGE)
                self.push_master()
            except DriveError as error:
                self.log(f"{QUESTIONS_PAGE}: {error}")
        return str(found)

    def open_question(self, suite: str, ident: str, question: str) -> str:
        said = [" ".join(row.lstrip("# ").split()) for row in question.splitlines() if row.strip()]
        options = next((row[8:].strip() for row in said if row.lower().startswith("options:")), "")
        cells = [said[0], options or f"in the question's file, {ident}.md of the driver's scratch"]
        cells = [cell.replace("|", "/")[:400] for cell in cells]

        def edit(text: str) -> tuple[str, str]:
            found = re.search(r"next one is `Q-C2-(\d+)`", text)
            if not found:
                return text, ""
            number = int(found[1])
            text = text.replace(found[0], f"next one is `Q-C2-{number + 1}`")
            text = re.sub(r"^\| — \| none is open .*\n", "", text, flags=re.M)
            row = f"| `Q-C2-{number}` | {cells[0]} | {cells[1]} | {suite}, `{ident}` | {now()[:10]} |\n"
            table = re.search(r"^\|---.*\n(?:\|.*\n)*", text, re.M)
            at = table.end() if table else len(text)
            return text[:at] + row + text[at:], f"Q-C2-{number}"

        return self.edit_questions(f"{ident} asks", edit)

    def answered_question(self, question_id: str, ident: str) -> None:
        def edit(text: str) -> tuple[str, str]:
            text = re.sub(rf"^\| `{re.escape(question_id)}` \|.*\n", "", text, flags=re.M)
            if not re.search(r"^\| `Q-", text, re.M):
                text = re.sub(r"^(\|---.*\n)", r"\1| — | none is open | | | |\n", text, count=1, flags=re.M)
            return text, question_id

        self.edit_questions(f"{ident} is answered", edit)

    # ---- the operator's words

    def take_inbox(self) -> None:
        for path in sorted((self.cfg.scratch / "inbox").glob("*.json")):
            topic = f"inbox/{path.name}"
            try:
                done = self.take_message(path)
            except GitError as error:  # perhaps for a moment only: the message stays
                self.trouble(topic, error)
                done = self.errors[topic][1] >= ERROR_POLLS
                if done:
                    path.replace(path.with_suffix(".bad"))
            except Exception as error:
                self.log(f"{topic} cannot be read and is set aside as .bad: {type(error).__name__}: {error}")
                path.replace(path.with_suffix(".bad"))
                done = True
            if done:
                self.errors.pop(topic, None)
                self.save()

    def take_message(self, path: Path) -> bool:
        """Do what the operator said, and delete the message. False: not yet."""
        item = json.loads(patient(lambda: path.read_text(encoding="utf-8")))
        does = {"ack": self.on_ack, "answer": self.on_answer, "close": self.on_close}[item["verb"]]
        try:
            line = self.view().find(item["id"])
            if line.suite in self.threads or self.held().get(ALONE, line.id) != line.id:
                return False  # a session or a gate is at work there: at the lane's next idle moment
            does(line, item)
        except GitError:
            raise
        except (DriveError, QueueError) as error:
            self.log(f"{item['verb']} {item['id']} was not done: {error}")
        path.unlink(missing_ok=True)
        return True

    def on_ack(self, line: Line, item: dict[str, Any]) -> None:
        lane = self.lane(line.suite)
        step = lane["step"]
        if step and step["id"] == line.id and step["phase"] == "failed":
            lane["step"] = None
            self.release(line.id)
            self.log(f"{line.id}: its failure is acknowledged; it starts again as a new session")
            return
        if line.kind != "operator" or line.state != "todo":
            raise DriveError(f"{line.id} is a {line.kind} line, {line.status}")
        repo = self.cfg.repo(line.suite)
        with self.master if line.suite == SUPER else contextlib.nullcontext():
            if suites.QUEUE in changed_paths(repo):
                raise DriveError(f"{suites.QUEUE} has changes that are not committed")
            ahead = commits(repo, f"{REMOTE}/{trunk(line.suite)}..HEAD")
            ours = line.suite == SUPER or not ahead or lane.get("unpushed") == head(repo)
            suites.set_status(repo / suites.QUEUE, line.id, f"done {head(repo, short=True)}")
            git(repo, "commit", "-q", "-m", f"{SUBJECT}{line.id} acknowledged", "--", suites.QUEUE)
        self.log(f"{line.id} acknowledged")
        if ours:
            self.publish(line.suite, line.id)

    def on_answer(self, line: Line, item: dict[str, Any], said: str = "", say: str = "") -> None:
        step = self.lane(line.suite)["step"]
        if not step or step["id"] != line.id or step["phase"] not in ("waiting", "failed"):
            raise DriveError(f"{line.id} waits for no answer")
        if step["phase"] == "waiting" and step.get("question_id"):
            self.answered_question(step["question_id"], line.id)
        say = say or template("answer", answer=item["text"], id=step.get("question_id") or line.id)
        step.update(phase="ready", do="resume", resumed=False, gate_reds=0, red_at="", check="", say=say)
        said = said or "your answer is taken"
        self.log(f"{line.id}: {said}; the session goes on when the lane starts")

    def on_close(self, line: Line, item: dict[str, Any]) -> None:
        lane = self.lane(line.suite)
        repo = self.cfg.repo(line.suite)
        step = lane["step"]
        if step and step["id"] != line.id:
            raise DriveError(f"{line.suite} stands at {step['id']}: that one first")
        sha = git(repo, "rev-parse", "--verify", f"{item['at']}^{{commit}}")
        if git_run(repo, "merge-base", "--is-ancestor", sha, "HEAD").returncode:
            raise DriveError(f"{item['at']} is not on {trunk(line.suite)} of {line.suite}")
        extra = foreign(commits(repo, f"{sha}..HEAD"))
        if extra:
            raise DriveError(f"{len(extra)} commit(s) come after {item['at']}: name the last one")
        if step is None:
            if ALONE in line.locks and (why := self.view().busy(line, self.held())):
                raise DriveError(why)
            step = lane["step"] = {**self.new_step(line), "base": f"{sha}^"}
        elif step.get("question_id") and step["phase"] == "waiting":
            self.answered_question(step["question_id"], line.id)
        step.update(phase="ready", do="close", at=sha[:7], check="")

    # ---- the page

    def page(self, look: bool = False) -> str:
        """Write ``NOW.md``. A page that cannot be written stops no lane. ``look``: no driver is there to
        say what keeps a lane from starting, so look."""
        try:
            runs = DriverLock(self.cfg).holder()
            text = f"The driver runs since {runs['since']}" if runs else "The driver does not run"
            text += ", paused: the running steps finish, none starts." if (self.cfg.scratch / "pause").is_file() else "."
            if since := nightly.runs(self.cfg):
                text += f" A nightly runs or waits, since {since}: no step starts before it ends."
            state = self.snapshot()
            for suite in self.cfg.lanes() if look and not runs else []:
                state["lanes"].setdefault(suite, {"step": None})["problem"] = "; ".join(self.lane_problems(suite, True))
            page = now_page.render(self.cfg, View(self.cfg, state), state, self.not_for(""), text)
            now_page.write(self.cfg.root, page)
            self.once("the page", "")
            return page
        except Exception as error:
            self.once("the page", f"{now_page.NAME} was not written: {type(error).__name__}: {error}")
            return ""


def red_tests(record: dict[str, Any]) -> list[str]:
    """What a gate's record calls red: the tests, the findings, or the step when it names neither."""
    found: list[str] = []
    for step in record.get("steps", []):
        if step.get("state") == "red":
            found += [*step.get("red", {}), *step.get("new", []), *step.get("gone", [])] or [step["name"]]
    return found



def parse_result(text: str) -> dict[str, Any]:
    """The session's result object: the output as a whole, or its last JSON line."""
    for chunk in (text.strip(), *reversed(text.strip().splitlines())):
        with contextlib.suppress(ValueError):
            data = json.loads(chunk)
            if isinstance(data, list):
                data = next((d for d in reversed(data) if isinstance(d, dict)), None)
            if isinstance(data, dict):
                return data
    return {}


# -------------------------------------------------------------------------------------- verbs


def cmd_run(cfg: Config, args: argparse.Namespace) -> int:
    lock = DriverLock(cfg)
    if not lock.acquire():
        raise DriveError(f"another driver runs: {lock.path}")
    driver = Driver(cfg)
    driver.answers, driver.nights = args.answer_recommended, not args.no_nightly
    try:
        code = driver.run(args.max_steps, names(args.lanes), names(args.only))
        lock.release()
        driver.page()  # its last word: nothing runs
        return code
    except KeyboardInterrupt:
        alive = [suite for suite, thread in driver.threads.items() if thread.is_alive()]
        if alive:
            print(f"\nThe driver stops. The sessions of {', '.join(alive)} go on; `run` takes them up again.")
        return 1
    finally:
        lock.release()


def names(text: str | None) -> list[str]:
    return [name.strip() for name in (text or "").split(",") if name.strip()]


def cmd_message(cfg: Config, args: argparse.Namespace) -> int:
    """``ack``, ``answer``, ``close``: a running driver takes the message; else it is done here."""
    view = View(cfg, Driver(cfg).state)
    line = view.find(args.id)
    step = view.step(line.suite)
    mine = step is not None and step["id"] == line.id
    if args.verb == "answer" and not (mine and step["phase"] in ("waiting", "failed")):
        raise DriveError(f"{args.id} waits for no answer")
    if args.verb == "ack" and not (mine and step["phase"] == "failed"):
        if line.kind != "operator" or line.state != "todo":
            raise DriveError(f"ack takes an open operator line or a failed step; {args.id} is neither")
    if args.verb == "close" and line.state != "todo":
        raise DriveError(f"{args.id} is {line.status}")
    if args.verb == "close" and nightly.runs(cfg):
        raise DriveError("the nightly runs, and closing a step runs its gate: try again after it")
    inbox = cfg.scratch / "inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    item = {"verb": args.verb, "id": args.id, "text": getattr(args, "text", ""), "at": getattr(args, "at", "")}
    path = inbox / f"{time.time_ns()}.json"
    path.with_suffix(".new").write_text(json.dumps(item), encoding="utf-8")
    os.replace(path.with_suffix(".new"), path)
    lock = DriverLock(cfg)
    if not lock.acquire():
        print("The running driver takes it up at the lane's next idle moment.")
        return 0
    try:
        driver = Driver(cfg)
        driver.take_inbox()
        if args.verb == "answer":
            print("The next `drive.py run` goes on with it.")
        step = driver.lane(line.suite)["step"]
        if args.verb == "close" and step and step["phase"] == "ready":
            driver.begin(line.suite)
            driver.threads[line.suite].join()
            return 1 if driver.lane(line.suite)["step"] else 0
        return 0
    finally:
        lock.release()
        Driver(cfg).page()


def cmd_pause(cfg: Config, _: argparse.Namespace) -> int:
    cfg.scratch.mkdir(parents=True, exist_ok=True)
    (cfg.scratch / "pause").write_text(now() + "\n", encoding="utf-8")
    running = DriverLock(cfg).holder() is not None
    print("The running steps finish, none starts." if running else "No driver runs.")
    print("`drive.py run` goes on.")
    return 0


def cmd_now(cfg: Config, _: argparse.Namespace) -> int:
    page = Driver(cfg).page(look=True)
    print(page, end="")
    return 0 if page else 1


def cmd_reviewed(cfg: Config, _: argparse.Namespace) -> int:
    """What was decided in the operator's name is read. It prints what it takes off the page, so that a
    line that came in between the reading and this command is not lost."""
    for row in reversed(now_page.decided(cfg.scratch)):
        print(f"- {row}")
    now_page.reviewed(cfg.scratch)
    Driver(cfg).page()
    print(f"{now_page.NAME} lists from now on what comes after this.")
    return 0


def cmd_nightly(cfg: Config, args: argparse.Namespace) -> int:
    if args.task:
        print(nightly.task_command(cfg.root))
        return 0
    try:
        return nightly.nightly(Driver(cfg), args.wait, names(args.suites), cfg.docker)
    except (DriveError, QueueError) as error:
        print(f"STOP  {error}")
        return 2  # 1 says that something is newly red


def cmd_status(cfg: Config, _: argparse.Namespace) -> int:
    driver = Driver(cfg)
    view = View(cfg, driver.state)
    runs = DriverLock(cfg).holder()
    held = driver.held()
    print(f"Driver: {'runs since ' + str(runs['since']) if runs else 'does not run'}", end="")
    print(", paused" if (cfg.scratch / "pause").is_file() else "", end="")
    print("; locks: " + (", ".join(f"{name} ({by})" for name, by in held.items()) or "all free"))
    since, summary = nightly.runs(cfg), cfg.scratch / nightly.FOLDER / "summary.md"
    if since:
        print(f"The nightly runs or waits, since {since}")
    elif summary.is_file():
        print(f"{summary.read_text(encoding='utf-8').splitlines()[0]} ({SCRATCH}/{nightly.FOLDER}/summary.md)")
    for suite in view.names:
        lines = view.queues[suite]
        counts = {state: sum(line.state == state for line in lines) for state in suites.STATES}
        print(f"{suite}: " + ", ".join(f"{n} {state}" for state, n in counts.items() if n or state == "todo"))
        if suite in view.errors:
            print(f"  broken   {view.errors[suite]}")
        for line in [line for line in lines if line.state == "done"][-2:]:
            print(f"  done     {line.id:<12}{line.status.split()[1]}")
        step = view.step(suite)
        if step:
            print(f"  {step['phase']:<9}{step['id']:<12}{step['kind']} on {step['model']}")
            if step["phase"] == "failed":
                print(f"           {step['check']}")
                print(f'           [drive.py answer {step["id"]} "..." goes on in the session; ack starts it anew; close]')
            if step["phase"] == "waiting":
                path = cfg.scratch / "questions" / f"{step['id']}.md"
                for row in path.read_text(encoding="utf-8").splitlines()[:12] if path.is_file() else []:
                    print(f"           {row}")
                print(f'           [drive.py answer {step["id"]} "..."]')
        line, passed = view.pick(suite, held)
        for ident in [x.id for x in lines if x.id in driver.state.get("waits", {})]:
            print(f"  in line  {ident:<12}for its locks, since {now_page.clock(driver.state['waits'][ident]['since'])}")
        for early, why in passed:
            if early.kind == "operator" and why.startswith("it is yours"):
                print(f"  yours    {early.id:<12}{why}")
        if line:
            print(f"  next     {line.id:<12}{line.kind} on {line.model}/{line.effort}")
        elif passed and not step:
            print(f"  next     {passed[0][0].id:<12}waits: {passed[0][1]}")
    costs = cfg.scratch / "costs.tsv"
    if costs.is_file():
        rows = [dict(zip(COSTS, r.split("\t"), strict=False)) for r in costs.read_text("utf-8").splitlines()[1:]]
        sessions: dict[str, float] = {}
        for row in rows:
            spent = float(row["total_cost_usd"] or 0)
            sessions[row["session_id"]] = max(sessions.get(row["session_id"], 0.0), spent)
        print(f"Costs: {len(rows)} runs, {len(sessions)} sessions, {sum(sessions.values()):.2f} USD ({SCRATCH}/costs.tsv)")
    return 0


def shown(words: Iterable[str]) -> str:
    return " ".join(f'"{word}"' if " " in word or not word else word for word in words)


def describe(line: Line) -> Iterator[str]:
    session = f"{line.model}/{line.effort}" if line.model != "-" else "no session"
    yield f"{line.id}  {line.kind}, {session}, locks {', '.join(line.locks) or 'none'}"


def cmd_dry_run(cfg: Config, args: argparse.Namespace) -> int:
    """Start nothing: per lane the step it would start now, and why the next one waits."""
    driver = Driver(cfg)
    view = View(cfg, driver.state)
    if args.id:
        line = view.find(args.id)
        why = view.waits(line, driver.held())
        print(*describe(line))
        print(f"  {'waits: ' + why if why else 'could start now'}")
        if line.kind in suites.SESSIONS:
            session = session_arguments(cfg, line.id, line.model, line.effort, "<new session id>", False)
            print(f"  in {cfg.repo(line.suite)}\n  {shown([*(cfg.claude_command or find_claude()), *session])}")
            print("  with this prompt on stdin:\n" + "-" * 90)
            print(prompt_for(cfg, line, view.open_acts(line)), end="")
            print("-" * 90)
        return 0
    driver.page(look=True)
    held = driver.held()
    begun: list[str] = []
    if since := nightly.runs(cfg):
        print(f"The nightly runs or waits, since {since}: no step starts before it ends")
    for name, by in held.items():
        print(f"{name} is held by {by}")
    for suite in view.order():
        print(f"\n{suite}")
        step = view.step(suite)
        if suite in view.errors:
            print(f"  broken   {view.errors[suite]}")
            continue
        if step:
            print(f"  stands   {step['id']} {step['phase']}: {step.get('check') or step.get('question', '')}")
            continue
        line, passed = view.pick(suite, held)
        if line and ALONE in line.locks and begun:
            line, passed = None, [*passed, (line, f"it runs alone, and {begun[0]} starts before it")]
        for early, why in passed[:4]:
            print(f"  waits    {early.id}: {why}")
        if len(passed) > 4:
            print(f"  waits    ... and {len(passed) - 4} more")
        if line is None:
            print("  starts   nothing" + ("" if passed else ": no open line"))
            continue
        print("  starts  ", *describe(line))
        first = prompt_for(cfg, line).splitlines()[0] if line.kind != "repin" else f"design {line.note}"
        print(f"           {first[:150]}{' ...' if len(first) > 150 else ''}")
        for problem in driver.lane_problems(suite, offline=True):
            print(f"  not yet  {problem}")
        for act in view.open_acts(line):
            print(f"  yours    {act.id} is open: {line.id} does not wait for it, what needs it stays open")
        begun.append(line.id)
        held |= dict.fromkeys(line.locks, line.id)
        rest = [x for x in view.queues[suite] if x.state == "todo" and x.number > line.number]
        if rest:
            why = view.waits(rest[0], {k: v for k, v in held.items() if v != line.id})
            why = f"; then: {why}" if why and line.id not in why else (f"; {why}" if why else "")
            print(f"  next     {rest[0].id} waits: {line.id} comes first, one step at a time in a suite{why}")
            print(f"           {len(rest)} open line(s) after {line.id}")
    if order := [f"{suite}: {text}" for suite in view.names for text in view.out_of_order(suite)]:
        print("\nA batch whose text names what a later line does: does it need that first? Then a `requires`, or the other order.")
        print("\n".join(f"  order    {row}" for row in order))
    dead = {} if view.errors else view.dead_ends()
    print("\nEvery open line can start in its turn." if not dead and not view.errors else "")
    for ident, why in dead.items():
        print(f"  never    {ident}: {why}")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    parser.add_argument("--claude", type=json.loads, help=argparse.SUPPRESS)  # the tests' stand-in
    parser.add_argument("--timeout", type=float, default=TIMEOUT_S, help=argparse.SUPPRESS)
    parser.add_argument("--limit-wait", type=float, default=LIMIT_WAIT_S, help=argparse.SUPPRESS)
    parser.add_argument("--poll", type=float, default=POLL_S, help=argparse.SUPPRESS)
    verbs = parser.add_subparsers(dest="verb", required=True)
    run = verbs.add_parser("run", help="run the lanes until nothing can start")
    run.add_argument("--max-steps", type=int, metavar="N", help="start at most N steps")
    run.add_argument("--lanes", metavar="A,B", help=f"only these lanes, e.g. PyApp,Server; {SUPER} is the superproject's")
    run.add_argument("--only", metavar="ID,ID", help="only these queue lines; what they require still counts")
    dry = verbs.add_parser("dry-run", help="print what each lane would start; start nothing")
    dry.add_argument("id", nargs="?", help="one line: its command and its prompt")
    run.add_argument(
        "--answer-recommended",
        action="store_true",
        help="take a question's recommended first option at once; one of sign-off, data, money, publishing or a volume waits",
    )
    run.add_argument(
        "--no-nightly", action="store_true", help=f"start no nightly, however long ago the last one is ({NIGHTLY_H:g} h)"
    )
    run.add_argument("--docker", type=json.loads, help=argparse.SUPPRESS)  # the tests' stand-in
    verbs.add_parser("status", help="where each lane stands, what waits for you, the costs")
    verbs.add_parser("now", help=f"write {now_page.NAME} anew and print it: what runs, what waits for you, what was decided")
    verbs.add_parser("reviewed", help=f"what was decided in your name is read: {now_page.NAME} lists what comes after")
    verbs.add_parser("pause", help="the running steps finish, none starts")
    answer = verbs.add_parser("answer", help="answer a step's question; its session goes on")
    answer.add_argument("id")
    answer.add_argument("text")
    ack = verbs.add_parser("ack", help="an operator line is done; or a failed step may start again")
    ack.add_argument("id")
    close = verbs.add_parser("close", help="a step finished by hand: check it, mark it, push it")
    close.add_argument("id")
    close.add_argument("--at", required=True, metavar="SHA", help="the step's last commit")
    night = verbs.add_parser("nightly", help="every suite's gate with its real tier; what is newly red")
    night.add_argument("--wait", type=float, default=nightly.WAIT_H, metavar="HOURS", help="for the locks, then skip")
    night.add_argument("--suites", metavar="A,B", help="only these; the others keep what they said last")
    night.add_argument("--task", action="store_true", help="print the command that registers the scheduled task")
    night.add_argument("--docker", type=json.loads, help=argparse.SUPPRESS)  # the tests' stand-in
    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    cfg = Config(args.root.resolve(), args.claude, args.timeout, args.limit_wait, args.poll)
    cfg.docker = getattr(args, "docker", None) or cfg.docker
    does = {"run": cmd_run, "dry-run": cmd_dry_run, "status": cmd_status, "pause": cmd_pause, "nightly": cmd_nightly}
    does |= {"now": cmd_now, "reviewed": cmd_reviewed}
    try:
        return does.get(args.verb, cmd_message)(cfg, args)
    except (DriveError, QueueError) as error:
        print(f"STOP  {error}")
        return 1


import nightly  # noqa: E402  it takes its helpers from this module, so it comes last
import now as now_page  # noqa: E402  and so does this one, through nightly

if __name__ == "__main__":
    sys.exit(main())
