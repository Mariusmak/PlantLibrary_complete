"""The gate: a suite's whole machine-checkable proof as one command with a binary verdict.

Started from a suite's folder; reads that suite's ``scripts/gate.toml``::

    python ../scripts/gate/gate.py                  the machine tier: what every batch runs
    python ../scripts/gate/gate.py --record <KEY>   as above, and writes the batch's record
    python ../scripts/gate/gate.py --real <name>... --locks <LOCK>...
                                                    the machine tier and the named real-tier
                                                    steps; --locks says which resource locks
                                                    the caller holds. Either may be given again:
                                                    a second one adds to the first
    python ../scripts/gate/gate.py --processes <n>  another process count, to measure one
    python ../scripts/gate/gate.py --base <sha>     the commit the work began at; what differs from
                                                    it, or from origin/main, decides what is light
    python ../scripts/gate/gate.py --full           no step is light, and no test file shares a process
    python ../scripts/gate/gate.py --quick [<KEY>]  a session's gate before its commit: every check
                                                    that is no test, and the tests of the change
    python ../scripts/gate/gate.py --slot           the caller gives the run its turn (the driver)
    python ../scripts/gate/gate.py --settings <file>  the steps of this file, not the suite's own, whose file stays
                                                    as it is for the tests that read it (consumers.py)

Every step runs even after a red one. At most 25 lines are printed; full logs, scratch and the
record ``record.json`` lie under the suite's ``.tmp/gate/``. Exit code 0: green. 1: red. 2: could
not run (settings, interpreter, a missing lock or variable, a second gate in the same suite, a
tree that changed under the run); a red step wins over one that could not run.

Settings (TOML)
---------------
``suite``      the name printed. ``python``: the interpreter's command, resolved once and put in
               for ``{python}``. ``cores = "performance"`` pins the gate and all it starts to the
               performance cores of a hybrid processor.
``beside``     path patterns that somebody else commits or writes while the gate runs: in the
               superproject the gitlinks, its queue and the pages of the driver. They are no change of
               the work, and one of them that moves is no tree that changed under the run.
``[records]``  the part of a batch key before ``-B`` -> the folder of ``<KEY>_gate.json``.
``[[step]]``   a machine-tier step; ``[[real]]`` a real-tier step, which may name ``locks`` and
               ``needs_env`` (variables that must be set, so that a leg cannot pass by skipping).
               ``STACK-R`` is a share of the stack: who holds ``STACK`` holds that too, not the reverse.
               ``heavy = false`` on a real-tier step: measured, it needs little of the machine, so the
               lock ``heavy`` (below) is given back before it. Its own ``locks`` stay as they are.
               ``brings`` on a real-tier step: a list of others that run whenever it is asked for. So a
               spec that measures time stands in a step of its own, keeps the lock, and is left out by
               nobody who asks for the rest.

A step has a ``name`` and either a ``command`` or ``kind = "pytest"``. Both take ``env``,
``unset_env`` and ``timeout`` (seconds, for the command or for one pytest process). ``{python}``,
``{root}`` and ``{scratch}`` are filled in; ``{scratch}`` is a folder of the step's own, for
pytest of the process's own.

A command step is green on exit 0. With ``finding`` (a regular expression whose first group names
one finding per output line) and ``known`` (a list file) it is green when the findings are exactly
the listed ones: a new one is red, and so is a listed one that is gone, until its line goes.

A pytest step runs each test file of ``paths`` (less ``ignore``) in a pytest process of its own,
``processes`` at a time, the longest first. So no test sees what another file left behind, and
the verdict does not depend on the process count or the order. ``test_timeout`` is the limit of
one test, ``[step.timeouts]`` names tests with their own. ``alone`` names files that measure
time: they run after the others, one at a time. ``quarantine`` is the list of known reds; ``args``
are added to pytest's. A red is run once more alone when ``processes`` is above 1: its whole file,
so that only the load differs. Green alone passes, and the first run's log is kept under
``.tmp/gate/green_alone/``; the third time within 14 days the line says that the test belongs on
the list.

``[step.together]`` lets files of a machine-tier pytest step share a process, in the complete gate only::

    [step.together]
    not_importing = ["app.gui.main_window"]   a file that loads one of these keeps a process of its own
    files = 6                                 at most so many to a process
    apart = "tests/own_process.txt"           a list file: files that keep one too, each with the reason

The gate forms the groups itself, from the sources (``gate_groups.py``). The ``alone`` files, those with a
listed test and those the work changed stay by themselves too. A group counts only when all of it is green
and its process ended well. Else nothing of it counts, and each of its files runs in a process of its own,
as if there were no groups: the red may come from what another file left behind, and then it says nothing of
either. The step's line counts such groups, and ``apart`` in the record names their files and reds; a test
that is green in its own process then has a line and stands in ``red_in_group_green_alone``, and its file
belongs on the list. What a group cannot show is a file that is green only because of its neighbours. So a
quick gate and ``--full``, which the nightly runs, group nothing.

``skip_if_only`` is a list of path patterns (``*`` stops at a ``/``, ``**`` does not). When every
path the work changed matches one, the step is light: a pytest step runs the files of its ``light``
list only, any other step is left out, and its line says ``light (package files only)``. What the
work changed is all that differs from ``--base`` and from the last commit shared with
``origin/main``, in commits, in the tree and untracked. Nothing changed, or no such commit to
compare with: every step runs whole. A real-tier step is never light.

The machine's lock ``heavy`` (``scripts/orchestrator/machine_lock.py``) is taken by a gate whose caller
names itself in ``PLANTLIBRARY_GATE_TURN``, after the gate knows what it will run (``takes_turn``): one whose
steps with ``skip_if_only`` are all light, and that has no real-tier step, takes none and waits for none.
A real-tier step with ``heavy = false`` counts as if it were not there; such steps run last, whatever the
order they were asked for in, and the lock is given back before the first of them.
The checks without ``skip_if_only`` run in every gate and decide nothing here.
With ``--slot`` the gate then says ``SLOT heavy`` or ``SLOT light`` on a line of its own, heavy when it asked
for that lock, and starts when it can read a line on its standard input. So the driver counts a gate from
the moment it can run, not from when it began to wait for the machine. No line and the end of the input:
who started it is gone, and it does not run.

A red of Vitest, Playwright or Gradle (``gate_runners.py`` knows their output) is run once more
alone too, the red files, tests or classes only. Such a test is reported as ``red in the crowd,
green alone``; ``red_in_crowd_green_alone`` in the record counts them, by step and in all.

``--quick`` leaves no check out that is no test. Of a pytest step it runs the changed test files,
those named after a changed module and those that import or name one (``QUICK_FILES`` at most, its
line says so), the test files the rows of the batch ``<KEY>`` name, and the light list when a file
of ``skip_if_only`` changed. Vitest runs what is related to the changed files, Playwright the
changed or named specs, Gradle the unit tests of the changed modules. It proves the change, not
the suite: the complete gate runs after it, at the commit, by the driver. The key of a plan act
(``SC2-P72``) or of a task (``SUP-13``) has no rows: its quick gate is the one without a key.

A real-tier step was asked for by name. With ``--quick`` a pytest one still runs only its files of the
change and of the rows, but all of its files when there are none; one with a command runs whole. In any
gate a real-tier step that ran no test (none selected, all skipped) is ``not run``, exit 2, never green:
of a pytest step the gate knows it, of a command where its output says it (``gate_runners.ran_no_test``).
Before each the gate looks at the memory that Windows can still give. Below ``FREE_GB`` it waits, 15 minutes
at most, then starts all the same; the step's line says so, and ``free_gb`` in the record what there was.
``PLANTLIBRARY_GATE_FREE_GB`` names another number, 0 for no look.

A list file has one line per entry, ``<id> | <group: the cause> | <owner row>``; ``#`` and blank
lines are skipped. The quarantine needs all three fields. It is strict: a listed test that
passes, is skipped or no longer exists is red until its line goes. A listed test proves nothing.
"""

from __future__ import annotations

import argparse
import contextlib
import ctypes
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import tomllib
from collections.abc import Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

import gate_groups
import gate_runners

HERE = Path(__file__).resolve().parent
SETTINGS = "scripts/gate.toml"
MAX_LINES = 25
MAX_DETAIL = 15
MAX_RERUNS = 10  # more reds than this are no load effect
LOAD_DAYS = 14
UPSTREAM = "origin/main"
LIGHT = "light (package files only)"
LOAD_LIMIT = 3
TURN = "PLANTLIBRARY_GATE_TURN"  # set by the driver for its gates and its sessions (drive.py, GATE_TURN)
SLOT = "SLOT "  # with --slot: "heavy" or "light" follows, and the caller answers with a line
TURN_WAIT_S = 45 * 60.0  # as long as the driver waits; then the gate goes on without the lock
FREE = "PLANTLIBRARY_GATE_FREE_GB"
FREE_GB = 6.0  # the step household took 4.9 GB beside other lanes (SV2-B30)
FREE_WAIT_S = 15 * 60.0
FREE_POLL_S = 15.0
NO_ROWS = re.compile(r"([A-Z][A-Z0-9]*)-P\d+[a-z]?(\.\d+)?|SUP-\d+(\.\d+)?")  # a plan act, a task: suites.ID
TOGETHER = 6  # test files to a process, where a suite lets them share one
QUICK_FILES = 40  # of the pytest files that touch a change; what a session waits for
GREEN, RED, NOT_RUN = "green", "red", "not run"
EXIT = {GREEN: 0, RED: 1, NOT_RUN: 2}
BAD = ("failed", "error", "ended")
_RANK = {"passed": 0, "skipped": 1, "xfailed": 2, "failed": 3, "error": 4, "ended": 5}


class CouldNotRun(Exception):
    """The gate, or one step of it, has no verdict."""


# ------------------------------------------------------------------------ the machine


def performance_mask() -> int:
    """The logical processors of the highest efficiency class; 0 when all are alike."""
    if os.name != "nt":
        return 0
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    size = ctypes.c_ulong(0)
    kernel.GetLogicalProcessorInformationEx(0, None, ctypes.byref(size))
    buffer = ctypes.create_string_buffer(size.value)
    if not kernel.GetLogicalProcessorInformationEx(0, buffer, ctypes.byref(size)):
        return 0
    classes: dict[int, int] = {}
    offset = 0
    while offset < size.value:
        length = int.from_bytes(buffer.raw[offset + 4 : offset + 8], "little")
        core_class = buffer.raw[offset + 9]
        mask = int.from_bytes(buffer.raw[offset + 32 : offset + 40], "little")
        classes[core_class] = classes.get(core_class, 0) | mask
        offset += length
    return classes[max(classes)] if len(classes) > 1 else 0


class _Memory(ctypes.Structure):
    """MEMORYSTATUSEX."""

    _fields_ = [
        ("length", ctypes.c_uint32),
        ("load", ctypes.c_uint32),
        *[(n, ctypes.c_uint64) for n in ("total", "free", "limit", "left", "virtual", "unused", "extended")],
    ]


def free_gb() -> float:
    """What Windows can give at once: the smaller of the free memory and what is left of it with the page
    file as large as it is now. While it enlarges that file, it refuses memory."""
    if os.name != "nt":
        return float("inf")
    memory = _Memory(length=ctypes.sizeof(_Memory))
    if not ctypes.WinDLL("kernel32").GlobalMemoryStatusEx(ctypes.byref(memory)):
        return float("inf")
    return min(memory.free, memory.left) / 2**30


def wait_for_memory(name: str) -> tuple[float, str]:
    """Before a real-tier step: ``(what is free, what the step's line says of it)``."""
    wanted = float(os.environ.get(FREE) or FREE_GB)
    started = time.monotonic()
    free, said = free_gb(), False
    while free < wanted and time.monotonic() - started < FREE_WAIT_S:
        if not said:
            print(f"{name}: waits for memory: {free:.1f} GB free, {wanted:g} wanted", flush=True)
            said = True
        time.sleep(FREE_POLL_S)
        free = free_gb()
    return free, f"started with {free:.1f} GB free, {wanted:g} wanted" if free < wanted else ""


def pin(mask: int) -> None:
    """Pin this process; everything it starts inherits the mask."""
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.GetCurrentProcess.restype = ctypes.c_void_p
    kernel.SetProcessAffinityMask.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
    if not kernel.SetProcessAffinityMask(kernel.GetCurrentProcess(), mask):
        raise CouldNotRun(f"cannot pin to the performance cores (error {ctypes.get_last_error()})")


class _ExtendedLimits(ctypes.Structure):
    """JOBOBJECT_EXTENDED_LIMIT_INFORMATION; only ``flags`` is set."""

    _fields_ = [
        ("times", ctypes.c_int64 * 2),
        ("flags", ctypes.c_uint32),
        ("sizes", ctypes.c_size_t * 2),
        ("active", ctypes.c_uint32),
        ("affinity", ctypes.c_size_t),
        ("classes", ctypes.c_uint32 * 2),
        ("io", ctypes.c_uint64 * 6),
        ("memory", ctypes.c_size_t * 4),
    ]


class Job:
    """A process and all it starts, ended together: at the limit, or with the gate itself."""

    def __init__(self, process: subprocess.Popen, die_with_gate: bool) -> None:
        self.process = process
        self.handle = None
        if os.name != "nt":
            return
        self.kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        self.kernel.CreateJobObjectW.restype = ctypes.c_void_p
        self.kernel.AssignProcessToJobObject.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
        self.kernel.TerminateJobObject.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
        self.kernel.CloseHandle.argtypes = [ctypes.c_void_p]
        self.kernel.SetInformationJobObject.argtypes = [
            ctypes.c_void_p,
            ctypes.c_int,
            ctypes.c_void_p,
            ctypes.c_uint32,
        ]
        self.handle = self.kernel.CreateJobObjectW(None, None)
        if die_with_gate:
            limits = _ExtendedLimits(flags=0x2000)  # KILL_ON_JOB_CLOSE
            self.kernel.SetInformationJobObject(
                self.handle, 9, ctypes.byref(limits), ctypes.sizeof(limits)
            )
        self.kernel.AssignProcessToJobObject(self.handle, int(process._handle))

    def kill(self) -> None:
        if self.handle:
            self.kernel.TerminateJobObject(self.handle, 1)
        else:
            self.process.kill()
        self.process.wait()

    def close(self) -> None:
        if self.handle:
            self.kernel.CloseHandle(self.handle)
            self.handle = None


def run_logged(
    command: Sequence[str],
    log: Path,
    root: Path,
    env: Mapping[str, str],
    limit: float,
    die_with_gate: bool,
) -> int | None:
    """Exit code, output in ``log``; ``None`` when the limit ended it."""
    with log.open("ab") as stream:
        stream.write(f"$ {subprocess.list2cmdline(command)}\n".encode())
        stream.flush()
        try:
            process = subprocess.Popen(
                command,
                cwd=root,
                env=dict(env),
                stdin=subprocess.DEVNULL,
                stdout=stream,
                stderr=subprocess.STDOUT,
            )
        except OSError as error:
            raise CouldNotRun(f"{command[0]}: {error.strerror or error}") from error
        job = Job(process, die_with_gate)
        try:
            return process.wait(timeout=limit)
        except subprocess.TimeoutExpired:
            job.kill()
            return None
        finally:
            job.close()


def lock_suite(folder: Path) -> object:
    """One gate per suite; the system releases the lock when this process ends."""
    folder.mkdir(parents=True, exist_ok=True)
    stream = (folder / "running.lock").open("a+b")
    try:
        if os.name == "nt":
            import msvcrt

            stream.seek(0)
            msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError as error:
        stream.close()
        raise CouldNotRun("another gate is running in this suite") from error
    return stream


def git(root: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "--no-optional-locks", *args],
        cwd=root,
        capture_output=True,
        check=False,
    )
    return done.stdout.decode("utf-8", "replace") if done.returncode == 0 else ""


def git_paths(root: Path, *args: str) -> list[str]:
    """The entries of a ``-z`` listing. A git that fails must not read as "nothing changed"."""
    done = subprocess.run(["git", "--no-optional-locks", *args], cwd=root, capture_output=True)
    if done.returncode:
        raise CouldNotRun(f"git {args[0]}: {done.stderr.decode('utf-8', 'replace').strip()[:200]}")
    return [entry for entry in done.stdout.decode("utf-8", "replace").split("\0") if entry]


def matches(path: str, patterns: Sequence[str]) -> bool:
    return any(PurePosixPath(path).full_match(pattern) for pattern in patterns)


def changed_since(root: Path, base: str | None, beside: Sequence[str] = ()) -> list[str]:
    """What the work changed: against ``base`` and against ``UPSTREAM``, so that neither a commit
    that was pushed nor one before ``base`` is missed. Empty when there is nothing to compare."""
    if base and not git(root, "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}"):
        raise CouldNotRun(f"--base {base} is no commit here")
    shared = git(root, "merge-base", "HEAD", UPSTREAM).strip()
    bases = [commit for commit in (base, shared) if commit]
    if not bases:
        return []
    paths: set[str] = set()
    for commit in bases:
        paths.update(git_paths(root, "diff", "--name-only", "--no-renames", "-z", commit, "HEAD"))
    # In the tree: a file that differs in its line endings only is no change.
    diff = ("diff", "--no-renames", "-z")
    for entry in git_paths(root, *diff, "--ignore-cr-at-eol", "--numstat", "HEAD"):
        added, removed, path = entry.split("\t", 2)
        if (added, removed) != ("0", "0"):
            paths.add(path)
    paths.update(git_paths(root, *diff, "--name-only", "--diff-filter=ADT", "HEAD"))
    paths.update(git_paths(root, "ls-files", "-z", "-o", "--exclude-standard"))
    return sorted(path for path in paths if not matches(path, beside))


def is_light(step: Mapping, changed: Sequence[str]) -> bool:
    return bool(changed) and all(matches(path, step.get("skip_if_only", [])) for path in changed)


def takes_turn(steps: Sequence[Mapping], changed: Sequence[str]) -> bool:
    """Whether this gate runs something heavy. Only a step that could be light says that it is; so does
    a test step or a real-tier step without ``skip_if_only``, which never is. No such step: yes. A real-tier
    step with ``heavy = false`` says nothing."""

    def weighs(step: Mapping) -> bool:
        tests = step.get("kind") == "pytest" or gate_runners.runner_of(step.get("command", [""]))
        return bool("skip_if_only" in step or step.get("real") or tests)

    weighed = [step for step in steps if step.get("heavy", True) and weighs(step)]
    return not weighed or not all(is_light(step, changed) for step in weighed)


def tree_state(root: Path, beside: Sequence[str] = ()) -> str:
    """Head, status and content of the working tree: a run must not change it. With ``beside`` not the
    head itself but the files it holds, without those."""
    head = git(root, "rev-parse", "HEAD")
    if beside:
        entries = git(root, "ls-tree", "-r", "-z", "HEAD").split("\0")
        head = "\0".join(entry for entry in entries if not matches(entry.partition("\t")[2] or "-", beside))
    rest = ["--", ".", *(f":(exclude,glob){pattern}" for pattern in beside)]
    parts = [head, git(root, "status", "--porcelain", "-uall", *rest), git(root, "diff", "HEAD", *rest)]
    return hashlib.sha256("\0".join(parts).encode()).hexdigest()


# ------------------------------------------------------------------------ lists


def read_list(path: Path, need_owner: bool) -> dict[str, str]:
    """``id -> "<group>: <owner row>"`` of a quarantine or known-findings file."""
    if not path.is_file():
        raise CouldNotRun(f"{path.name} does not exist")
    entries: dict[str, str] = {}
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = [part.strip() for part in line.split(" | ")]
        if (need_owner and len(parts) != 3) or not all(parts):
            raise CouldNotRun(f"{path.name}:{number}: not '<id> | <group> | <owner row>'")
        if parts[0] in entries:
            raise CouldNotRun(f"{path.name}:{number}: listed twice")
        entries[parts[0]] = ": ".join(parts[1:])
    return entries


# ------------------------------------------------------------------------ steps


@dataclass
class Result:
    name: str
    state: str = NOT_RUN
    seconds: float = 0.0
    note: str = ""
    details: list[str] = field(default_factory=list)
    log: str = ""
    data: dict = field(default_factory=dict)


@dataclass
class Context:
    root: Path
    folder: Path
    python: str
    processes: int | None
    changed: Sequence[str] = ()
    quick: bool = False
    full: bool = False
    named: Sequence[str] = ()  # the files the rows of a quick gate's batch name

    def fill(self, value: str, scratch: Path) -> str:
        for token, text in (
            ("{python}", self.python),
            ("{root}", str(self.root)),
            ("{scratch}", str(scratch)),
        ):
            value = value.replace(token, text)
        return value

    def environment(self, step: Mapping, scratch: Path) -> dict[str, str]:
        env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
        env.update({k: self.fill(v, scratch) for k, v in step.get("env", {}).items()})
        for name in step.get("unset_env", []):
            env.pop(name, None)
        return env

    def relative(self, path: Path) -> str:
        return path.relative_to(self.root).as_posix()


def log_load(context: Context, node: str, why: str, log: Path) -> str:
    """Log one red that was green alone; the line about it, with how often within ``LOAD_DAYS``.

    Its log is kept, since the next run clears the others.
    """
    path = context.folder / "green_alone.jsonl"
    now = dt.datetime.now(dt.UTC)
    with path.open("a", encoding="utf-8") as stream:
        kept = context.folder / "green_alone" / f"{now:%Y%m%dT%H%M%S}-{log.name}"
        kept.parent.mkdir(exist_ok=True)
        shutil.copyfile(log, kept)
        entry = {"at": now.isoformat(), "node": node, "why": why, "log": kept.name}
        stream.write(json.dumps(entry) + "\n")
    since = (now - dt.timedelta(days=LOAD_DAYS)).isoformat()
    entries = map(json.loads, path.read_text(encoding="utf-8").splitlines())
    times = sum(e["node"] == node and e["at"] >= since for e in entries)
    note = f"red in the crowd, green alone, {times} in {LOAD_DAYS} days"
    if times >= LOAD_LIMIT:
        note += ": put it on the list with an owner row"
    return f"{note}: {node}" + (f" - {why}" if why else "")


def run_reds_alone(result: Result, step: Mapping, context: Context, command: list[str], log: Path) -> None:
    """The red tests a known runner named, once more and nothing beside them: green alone passes."""
    runner = gate_runners.runner_of(command)
    if runner is None:
        return
    lines = gate_runners.ANSI.sub("", log.read_text(encoding="utf-8", errors="replace")).splitlines()
    failed = runner.failed(lines, context.root)
    result.data["red"] = dict.fromkeys(failed, "")
    if not failed or len(failed) > MAX_RERUNS:
        return
    second = log.with_name(f"{result.name}-alone.log")
    second.unlink(missing_ok=True)
    scratch = context.folder / "s" / result.name
    env = context.environment(step, scratch)
    code = run_logged(runner.alone(command, failed), second, context.root, env, step.get("timeout", 1800), False)
    if code:
        result.details.insert(0, f"{len(failed)} red alone too: {', '.join(sorted(failed))}")
        return
    if code is None:
        result.details.insert(0, "the red tests, run again alone, met the step's limit")
        return
    result.state = GREEN
    result.details = [log_load(context, node, "", log) for node in sorted(failed)]
    result.data |= {"red": {}, "green_alone": dict.fromkeys(failed, ""), "red_in_crowd_green_alone": len(failed)}


def command_step(step: Mapping, context: Context) -> Result:
    result = Result(step["name"])
    log = context.folder / f"{result.name}.log"
    log.unlink(missing_ok=True)
    result.log = context.relative(log)
    scratch = context.folder / "s" / result.name
    scratch.mkdir(parents=True, exist_ok=True)
    known = read_list(context.root / step["known"], need_owner=False) if "known" in step else None
    command = [context.fill(part, scratch) for part in step["command"]]
    whole = command
    # a real-tier step runs whole: what is related to the change need not be among its own files
    if context.quick and not step.get("real") and (runner := gate_runners.runner_of(command)):
        command = runner.quick(command, context.changed, context.named, context.root)
        result.data["quick"] = True
        result.note = "quick: the tests of the change" if command else "quick: no test touches the change"
        if not command:
            result.state = GREEN
            return result
    code = run_logged(
        command,
        log,
        context.root,
        context.environment(step, scratch),
        step.get("timeout", 1800),
        die_with_gate=False,
    )
    lines = log.read_text(encoding="utf-8", errors="replace").splitlines()[1:]
    tail = [line.strip() for line in lines if line.strip()][-MAX_DETAIL:]
    if code is None:
        result.state = RED
        result.details = [f"ended at the limit of {step.get('timeout', 1800)} s", *tail]
        return result
    if known is None:
        result.state = GREEN if code == 0 else RED
        result.details = [] if code == 0 else tail
        if code:
            run_reds_alone(result, step, context, whole, log)
        return result
    pattern = re.compile(step["finding"])
    found = {m[1].strip().replace("\\", "/") for m in map(pattern.search, lines) if m}
    new, gone = sorted(found - known.keys()), sorted(known.keys() - found)
    result.details = [f"new: {item}" for item in new]
    result.details += [f"gone, remove its line: {item}" for item in gone]
    if code != 0 and not found:
        result.details += [f"exit {code} without a finding", *tail]
    result.state = RED if result.details else GREEN
    result.note = f"{len(known)} known"
    result.data = {"known": len(known), "new": new, "gone": gone}
    return result


@dataclass
class FileRun:
    """What one test file's process, or processes, reported; or a group's, before it is told apart."""

    file: str
    seconds: float = 0.0
    nodes: dict[str, str] = field(default_factory=dict)
    messages: dict[str, str] = field(default_factory=dict)
    collected: set[str] = field(default_factory=set)
    times: dict[str, float] = field(default_factory=dict)  # file -> the seconds of its tests

    def add(self, node: str, outcome: str, message: str = "") -> None:
        if node not in self.nodes or _RANK[outcome] > _RANK[self.nodes[node]]:
            self.nodes[node] = outcome
            if message:
                self.messages[node] = message

    def reds(self) -> list[str]:
        return [node for node, outcome in self.nodes.items() if outcome in BAD]


@dataclass
class Ended:
    """How one pytest process ended."""

    code: int | None  # None: the limit ended it
    finished: bool = False  # pytest came to its end
    running: str | None = None  # the test that ended it


class PytestStep:
    def __init__(self, step: Mapping, context: Context) -> None:
        self.step = step
        self.context = context
        self.name = step["name"]
        self.logs = context.folder / self.name
        self.scratch = context.folder / "s" / self.name
        self.processes = context.processes or step.get("processes", 1)
        self.limit = step.get("timeout", 900)
        self.light = is_light(step, context.changed)
        self.quick = context.quick and not self.light
        self.quick_note = ""
        self.listed: dict[str, str] = {}
        if "quarantine" in step:
            path = context.root / step["quarantine"]
            self.listed = read_list(path, need_owner=True)
        shutil.rmtree(self.logs, ignore_errors=True)
        self.logs.mkdir(parents=True, exist_ok=True)
        self.scratch.mkdir(parents=True, exist_ok=True)
        self.listed_file = self._write("listed.json", self.listed)
        self.timeouts_file = self._write("timeouts.json", step.get("timeouts", {}))
        self.durations_file = context.folder / f"{self.name}_durations.json"

    def _write(self, name: str, data: object) -> Path:
        path = self.logs / name
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def of_the_change(self, found: set[str]) -> set[str]:
        """What a quick gate runs of ``found``: the tests that touch the change and those the rows name."""
        context = self.context
        texts = {f: (context.root / f).read_text(encoding="utf-8", errors="replace") for f in found}
        first, then = gate_runners.touching(context.changed, texts)
        room = max(0, QUICK_FILES - len(first))  # the changed ones and the module's own all run
        chosen = {*first, *then[:room]}
        chosen |= found & set(context.named)
        patterns = self.step.get("skip_if_only", [])
        if any(PurePosixPath(p).full_match(pattern) for p in context.changed for pattern in patterns):
            chosen |= found & set(self.step.get("light", []))
        self.quick_note = "quick"
        if len(then) > room:
            self.quick_note += f": {len(first) + room} of {len(first) + len(then)} files that touch the change"
        return chosen

    def files(self) -> list[str]:
        root = self.context.root
        ignored = {(root / name).resolve() for name in self.step.get("ignore", [])}
        found: set[str] = set()
        for name in self.step["light"] if self.light else self.step["paths"]:
            path = root / name
            if not path.exists():
                raise CouldNotRun(f"{self.name}: {name} does not exist")
            for file in [path] if path.is_file() else path.rglob("test_*.py"):
                if not ignored & {file.resolve(), *file.resolve().parents}:
                    found.add(self.context.relative(file))
        if self.quick:
            chosen = self.of_the_change(found)
            if self.step.get("real") and not chosen:
                self.quick, self.quick_note = False, "whole: no test of it touches the change"
            else:
                found = chosen
        durations = self._durations()
        size = {file: (root / file).stat().st_size for file in found}
        # Longest first; a file with no record goes before all, the largest first.
        return sorted(found, key=lambda f: (-durations.get(f, 1e9), -size[f], f))

    def _durations(self) -> dict[str, float]:
        try:
            return json.loads(self.durations_file.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}

    def groups(self, files: Sequence[str]) -> list[list[str]]:
        """The files of ``files`` that share a process; what is in no group has one of its own."""
        together = self.step.get("together")
        if together is None or self.light or self.quick or self.context.full:
            return []
        root = self.context.root
        imports = gate_groups.Imports(root, self.step["paths"])
        modules = {name: imports.module(name) for name in together["not_importing"]}
        if missing := [name for name, path in modules.items() if path is None]:
            raise CouldNotRun(f"{self.name}: not_importing names {', '.join(missing)}, which is not here")
        apart = read_list(root / together["apart"], need_owner=False) if "apart" in together else {}
        if gone := [file for file in apart if not (root / file).is_file()]:
            raise CouldNotRun(f"{self.name}: {together['apart']} names {', '.join(gone)}, which does not exist")
        own = {*apart, *self.step.get("alone", []), *self.context.changed}
        own |= {node.split("::")[0] for node in self.listed}
        free = set(files) - own
        free -= imports.loading(free, set(modules.values()))
        return gate_groups.in_groups(free, together.get("files", TOGETHER))

    def run_group(self, files: Sequence[str], slug: str) -> tuple[list[FileRun], dict[str, str]]:
        """The files in one process: ``(a run for each, {})`` when all is well, else ``([], node -> why)``."""
        whole = FileRun(slug)
        ended = self._process(files, slug, 1, whole, set())
        red = {node: whole.messages.get(node, "") for node in whole.reds()}
        if not red and not (ended.finished and ended.code in (0, 5)):
            how = "ended at the file's limit" if ended.code is None else f"exit {ended.code}"
            if ended.running:
                red = {ended.running: self._why(self.logs / f"{slug}.log", how)}
            else:  # no test to name
                red = {f"{slug}::<pytest>": f"{how}: {', '.join(files)}"}
        if red:
            return [], red
        shutil.rmtree(self.scratch / f"{slug}-1", ignore_errors=True)
        runs = {file: FileRun(file, whole.times.get(file, 0.0)) for file in files}
        for node, outcome in whole.nodes.items():
            runs[node.split("::")[0]].nodes[node] = outcome
        return list(runs.values()), {}

    def _process(self, files: Sequence[str], slug: str, attempt: int, run: FileRun, ran: set[str]) -> Ended:
        """One pytest process over ``files`` without the tests of ``ran``; what it reports goes into both."""
        scratch = self.scratch / f"{slug}-{attempt}"
        shutil.rmtree(scratch, ignore_errors=True)
        (scratch / "app-data").mkdir(parents=True, exist_ok=True)
        events = self.logs / f"{slug}-{attempt}.events"
        env = self.context.environment(self.step, scratch)
        env["PYTHONPATH"] = os.pathsep.join([str(HERE), *filter(None, [env.get("PYTHONPATH")])])
        env["GATE_EVENTS"] = str(events)
        env["GATE_LISTED"] = str(self.listed_file)
        env["GATE_TIMEOUTS"] = str(self.timeouts_file)
        env["GATE_TEST_TIMEOUT"] = str(self.step.get("test_timeout", 60))
        env["GATE_SKIP"] = str(self._write(f"{slug}-{attempt}.skip", sorted(ran)))
        command = [self.context.python, "-m", "pytest", *files, "-q", "-rfE"]
        command += ["-p", "gate_pytest", "-p", "no:cacheprovider"]
        command += [f"--basetemp={scratch / 'bt'}"]
        command += [self.context.fill(a, scratch) for a in self.step.get("args", [])]
        ended = Ended(run_logged(command, self.logs / f"{slug}.log", self.context.root, env, self.limit, True))
        began = 0.0
        for event in self._events(events):
            kind = event["event"]
            if kind == "collected":
                run.collected.update(event["nodes"])
            elif kind == "collect-error":
                run.add(event["node"] or files[0], "error", event["message"])
            elif kind == "start":
                ended.running, began = event["node"], event["at"]
                ran.add(event["node"])
            elif kind == "end":
                ended.running = None
                file = event["node"].split("::")[0]
                run.times[file] = run.times.get(file, 0.0) + event["at"] - began
            elif kind == "report":
                run.add(event["node"], event["outcome"], event["message"])
            elif kind == "finish":
                ended.finished = True
        return ended

    def run_file(self, file: str, slug: str) -> FileRun:
        """The file in one process; again without what ran when a test ended the process."""
        run = FileRun(file)
        started = time.monotonic()
        ran: set[str] = set()
        for attempt in range(1, 100):
            before = len(ran)
            ended = self._process([file], slug, attempt, run, ran)
            code, running = ended.code, ended.running
            if ended.finished and (code in (0, 1, 5) or (code == 2 and run.reds())):
                if code == 1 and not run.reds():
                    run.add(f"{file}::<pytest>", "error", "exit 1 without a red test")
                shutil.rmtree(self.scratch / f"{slug}-{attempt}", ignore_errors=True)
                break
            how = "ended at the file's limit" if code is None else f"exit {code}"
            if running is None or code is None:
                run.add(running or f"{file}::<pytest>", "ended", how)
                break
            run.add(running, "ended", self._why(self.logs / f"{slug}.log", how))
            if len(ran) == before or not run.collected - ran:
                break
        run.seconds = time.monotonic() - started
        return run

    @staticmethod
    def _events(path: Path) -> list[dict]:
        if not path.is_file():
            return []
        events = []
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                events.append(json.loads(line))
            except ValueError:  # the line the process was ended on
                break
        return events

    @staticmethod
    def _why(log: Path, how: str) -> str:
        text = log.read_text(encoding="utf-8", errors="replace").rsplit("\n$ ", 1)[-1]
        found = re.search(r"Timeout \((\d+:\d+:\d+)", text)
        return f"over its time limit {found[1]}" if found else f"ended pytest, {how}"

    def judge(self, runs: Sequence[FileRun]) -> tuple[dict[str, str], dict[str, int]]:
        """``(red node -> why, counts)`` with the quarantine applied."""
        red: dict[str, str] = {}
        counts = dict.fromkeys(("passed", "skipped", "quarantined"), 0)
        seen: set[str] = set()
        for run in runs:
            for node, outcome in run.nodes.items():
                why = run.messages.get(node, "")
                if node in self.listed:
                    seen.add(node)
                    if outcome in ("xfailed", "ended"):
                        counts["quarantined"] += 1
                    elif outcome == "skipped":
                        red[node] = "listed, but skipped"
                    else:
                        red[node] = "listed, but passes: remove its line"
                elif outcome in BAD:
                    red[node] = why or outcome
                elif outcome == "xfailed":  # the test's own mark
                    counts["xfailed"] = counts.get("xfailed", 0) + 1
                else:
                    counts[outcome] += 1
        for node in self.listed.keys() - seen:
            red[node] = "listed, but not among the tests run: remove its line"
        return red, counts

    def run(self) -> Result:
        result = Result(self.name, log=self.context.relative(self.logs))
        files = self.files()
        alone = set(self.step.get("alone", []))
        if self.quick and not files:
            result.state = GREEN
            result.note = "quick: no test touches the change"
            result.data = {"quick": True, "files": 0, "ran": []}
            return result
        if self.light or self.quick:  # the others are not looked at, listed or not
            alone &= set(files)
            self.listed = {n: why for n, why in self.listed.items() if n.split("::")[0] in files}
        if alone - set(files):
            raise CouldNotRun(f"{self.name}: alone names {', '.join(alone - set(files))}")
        files.sort(key=lambda file: file in alone)
        slugs = {file: f"{index:03d}" for index, file in enumerate(files)}
        groups = self.groups([file for file in files if file not in alone])
        grouped = {file for group in groups for file in group}
        told_apart: list[tuple[Sequence[str], dict[str, str]]] = []  # a group, what was red in it -> why

        def run_unit(unit: Sequence[str]) -> list[FileRun]:
            if len(unit) > 1:
                done, reds = self.run_group(unit, f"group-{groups.index(unit):02d}")
                if done:
                    return done
                told_apart.append((unit, reds))
            return [self.run_file(file, slugs[file]) for file in unit]

        last = self._durations()
        units = [[file] for file in files if file not in alone and file not in grouped] + groups
        if groups:  # longest first, as files() has them; a file with no record goes before all
            units.sort(key=lambda unit: -sum(last.get(file, 1e9) for file in unit))
        with ThreadPoolExecutor(max_workers=self.processes) as pool:
            runs = [run for done in pool.map(run_unit, units) for run in done]
        first = {node for run in runs for node in run.reds()}
        runs += [self.run_file(file, slugs[file]) for file in files if file in alone]
        red, counts = self.judge(runs)
        load: dict[str, str] = {}
        by_file = {run.file: run for run in runs}
        again = sorted({n.split("::")[0] for n in red} & by_file.keys())
        if self.processes > 1 and again and len(red) <= MAX_RERUNS:
            for index, file in enumerate(again):
                by_file[file] = self.run_file(file, f"alone-{index:02d}")
            still, counts = self.judge(list(by_file.values()))
            load = {node: why for node, why in red.items() if node not in still}
            red = still
        durations = {run.file: round(run.seconds, 2) for run in runs}
        if self.light or self.quick:  # the next whole run still wants its longest files first
            durations = {**self._durations(), **durations}
        self.durations_file.write_text(json.dumps(durations, indent=0), encoding="utf-8")
        if self.processes > 1 and len(red) > MAX_RERUNS and not load:
            result.details.append(f"more than {MAX_RERUNS} reds: none was run again alone")
        result.state = RED if red else GREEN
        parts = [f"{n} {word}" for word, n in counts.items()]
        parts += [f"{len(red)} red"] if red else []
        result.note = f"{', '.join(parts)}; {len(files)} files, {self.processes} processes"
        if groups:
            result.note += f", {len(grouped)} files in {len(groups)} groups"
            if told_apart:
                result.note += f", {len(told_apart)} of them run again file by file"
        if self.light:
            result.note = f"{LIGHT}: {result.note}"
        if self.quick_note:
            result.note = f"{self.quick_note}; {result.note}"
        for node in sorted(red):
            log = slugs.get(node.split("::")[0], "")
            result.details.append(f"{node} - {red[node]}" + (f" [{log}.log]" if log else ""))
        apart = {node: why for _, reds in told_apart for node, why in reds.items()}
        tainted = {node: why for node, why in apart.items() if node not in first}
        for node in sorted(tainted):
            line = f"red in a group, green in its own process: {node} - {tainted[node]}"
            if "<pytest>" not in node:
                line = f"{line[:140]}: its file belongs on the list of [step.together]"
            result.details.append(line)
        for node in sorted(load):
            log = self.logs / f"{slugs[node.split('::')[0]]}.log"
            result.details.append(log_load(self.context, node, load[node], log))
        result.data = {
            **counts,
            "files": len(files),
            "processes": self.processes,
            "red": red,
            "green_alone": load,
            "red_in_crowd_green_alone": len(load),
            **({"groups": len(groups), "files_in_groups": len(grouped)} if groups else {}),
            **({"apart": [{"files": list(unit), "red": reds} for unit, reds in told_apart]} if told_apart else {}),
            **({"red_in_group_green_alone": tainted} if told_apart else {}),
            **({"light": True} if self.light else {}),
            **({"quick": True, "ran": sorted(files)} if self.quick or self.context.quick else {}),
        }
        return result


def ran_nothing(step: Mapping, result: Result, context: Context) -> bool:
    if step.get("kind") == "pytest":
        return not any(result.data.get(word) for word in ("passed", "xfailed", "quarantined"))
    log = context.root / result.log
    return gate_runners.ran_no_test(log.read_text(encoding="utf-8", errors="replace").splitlines())


def real_step(step: Mapping, context: Context) -> Result:
    """A step of the real tier: a look at the memory before it, and no green without a test."""
    free, short = wait_for_memory(step["name"])
    result = PytestStep(step, context).run() if step.get("kind") == "pytest" else command_step(step, context)
    if free != float("inf"):
        result.data["free_gb"] = round(free, 1)
    result.note = "; ".join(filter(None, [short, result.note]))
    if result.state == GREEN and ran_nothing(step, result, context):
        result.state = NOT_RUN
        result.details.insert(0, "it ran no test: nothing is proven")
    return result


def run_step(step: Mapping, context: Context) -> Result:
    started = time.monotonic()
    try:
        if is_light(step, context.changed) and not step.get("light"):
            result = Result(step["name"], GREEN, note=f"{LIGHT}: left out", data={"light": True})
        elif step.get("real"):
            result = real_step(step, context)
        elif step.get("kind") == "pytest":
            result = PytestStep(step, context).run()
        else:
            result = command_step(step, context)
    except CouldNotRun as error:
        result = Result(step["name"], details=[str(error)])
    result.seconds = time.monotonic() - started
    return result


# ------------------------------------------------------------------------ the gate


def load_settings(root: Path, name: str = SETTINGS) -> dict:
    path = root / name
    if not path.is_file():
        raise CouldNotRun(f"no {name} here: start the gate from a suite's folder")
    try:
        settings = tomllib.loads(path.read_text(encoding="utf-8"))
        for step in [*settings["step"], *settings.get("real", [])]:
            missing = {"name"} - step.keys()
            missing |= {"paths" if step.get("kind") == "pytest" else "command"} - step.keys()
            missing |= {"finding"} - step.keys() if "known" in step else set()
            if missing:
                raise CouldNotRun(f"{name}: a step without {', '.join(sorted(missing))}")
            if "heavy" in step and (step["heavy"] is not False or step in settings["step"]):
                raise CouldNotRun(f"{name}: heavy = false belongs to a real-tier step, and is its only value")
            if "brings" in step and step in settings["step"]:
                raise CouldNotRun(f"{name}: brings belongs to a real-tier step")
            if "light" in step and (step.get("kind") != "pytest" or "skip_if_only" not in step):
                raise CouldNotRun(f"{name}: light belongs to a pytest step with skip_if_only")
            if "together" in step:
                wrong = step.get("kind") != "pytest" or step not in settings["step"]
                keys = step["together"].keys() - {"not_importing", "files", "apart"}
                if wrong or keys or not step["together"].get("not_importing"):
                    raise CouldNotRun(f"{name}: together belongs to a machine-tier pytest step and has not_importing")
            command = step.get("command", [])
            after = command[command.index("--paths") + 1 :] if "--paths" in command else ["-"]
            if not after or (len(after) > 1 and not after[1].startswith("-")):
                # the Kit's design audit reads the first and is green over it alone (F-PY1-B45-01)
                raise CouldNotRun(f"{name}: --paths takes one value, with commas between the files")
        if any("skip_if_only" in step for step in settings.get("real", [])):
            raise CouldNotRun(f"{name}: a real-tier step is never light")
    except (tomllib.TOMLDecodeError, KeyError) as error:
        raise CouldNotRun(f"{name}: {error}") from error
    return settings


def resolve_python(command: Sequence[str]) -> str:
    """The interpreter behind ``command`` itself, not a launcher's process in front of it."""
    try:
        done = subprocess.run(
            [*command, "-c", "import sys; print(sys.executable)"],
            capture_output=True,
            text=True,
            check=True,
        )
    except (OSError, subprocess.CalledProcessError) as error:
        raise CouldNotRun(f"the interpreter {' '.join(command)}: {error}") from error
    return done.stdout.strip()


def real_steps(settings: Mapping, names: Sequence[str], held: Sequence[str]) -> list[dict]:
    """The steps asked for and those that they bring, each once; the ones that are not heavy last."""
    known = {step["name"]: step for step in settings.get("real", [])}
    held = [*held, *(["STACK-R"] if "STACK" in held else [])]
    chosen = []
    wanted = list(dict.fromkeys(names))
    for name in wanted:  # it grows
        wanted += [other for other in known.get(name, {}).get("brings", []) if other not in wanted]
    for name in wanted:
        if name not in known:
            raise CouldNotRun(f"no real-tier step {name}; there are: {', '.join(known)}")
        step = known[name]
        locks = [lock for lock in step.get("locks", []) if lock not in held]
        unset = [v for v in step.get("needs_env", []) if not os.environ.get(v)]
        if locks:
            raise CouldNotRun(f"{name} needs the lock {', '.join(locks)}")
        if unset:
            raise CouldNotRun(f"{name} needs {', '.join(unset)} in the environment")
        chosen.append({**step, "real": True})
    return sorted(chosen, key=lambda step: not step.get("heavy", True))


def record_path(root: Path, settings: Mapping, key: str) -> Path:
    prefix = key.split("-B")[0]
    folder = settings.get("records", {}).get(prefix)
    if folder is None:
        raise CouldNotRun(f"[records] in {SETTINGS} has no folder for {key}")
    return root / folder / f"{key}_gate.json"


def report(results: Sequence[Result], last: str) -> list[str]:
    """At most ``MAX_LINES``: a line per step, what is wrong under it, the verdict."""
    spare = MAX_LINES - len(results) - 1
    lines = []
    for result in results:
        word = {GREEN: "PASS", RED: "FAIL", NOT_RUN: "----"}[result.state]
        lines.append(f"{word} {result.name:<14}{result.seconds:7.1f} s  {result.note}".rstrip())
        if not result.details or spare < 1:
            continue
        room = min(MAX_DETAIL, spare - 1)
        lines += [f"    {detail[:200]}" for detail in result.details[:room]]
        hidden = len(result.details) - room
        tail = f" ({hidden} more in the record)" if hidden > 0 else ""
        lines.append(f"    log: {result.log or '-'}{tail}")
        spare -= min(room, len(result.details)) + 1
    return [*lines, last]


def rows_files(root: Path, settings: Mapping, key: str) -> list[str]:
    """The files the rows of batch ``key`` name; none for what has no rows."""
    if (plain := NO_ROWS.fullmatch(key)) and (not plain[1] or plain[1] in settings.get("records", {})):
        return []
    package = record_path(root, settings, key).parent.parent
    found = gate_runners.named_files(root, package, key)
    if found is None:
        raise CouldNotRun(f"{package.relative_to(root).as_posix()} has no batch {key}")
    return found


def gate(root: Path, args: argparse.Namespace) -> int:
    settings = load_settings(root, args.settings)
    quick = args.quick is not None
    if quick and args.full:
        raise CouldNotRun("--quick and --full exclude each other")
    named = rows_files(root, settings, args.quick) if args.quick else []
    steps = [*settings["step"], *real_steps(settings, args.real, args.locks)]
    batch_record = record_path(root, settings, args.record) if args.record else None
    folder = root / ".tmp" / "gate"
    lock = lock_suite(folder)
    turn = contextlib.ExitStack()
    try:
        shutil.rmtree(folder / "s", ignore_errors=True)
        cores = "all"
        if settings.get("cores") == "performance" and (mask := performance_mask()):
            pin(mask)
            cores = f"{mask.bit_count()} performance-core"
        python = resolve_python(settings.get("python", [sys.executable]))
        asks = quick or (not args.full and any("skip_if_only" in step for step in steps))
        base = args.base or ("HEAD" if quick else None)
        beside = settings.get("beside", [])
        changed_paths = changed_since(root, base, beside) if asks else []
        heavy = takes_turn(steps, changed_paths) and bool(os.environ.get(TURN))
        if heavy:
            turn.enter_context(machine_turn())
        if args.slot:
            wait_for_slot(heavy)
        if heavy or args.slot:
            changed_paths = changed_since(root, base, beside) if asks else []  # it may have waited long
        context = Context(root, folder, python, args.processes, changed_paths, quick, args.full, named)
        started = time.monotonic()
        at = dt.datetime.now(dt.UTC).isoformat(timespec="seconds")
        head = git(root, "rev-parse", "HEAD").strip()
        changed = len(git(root, "status", "--porcelain", "-uall").splitlines())
        before = tree_state(root, beside)
        results = []
        for step in steps:
            if not step.get("heavy", True):
                turn.close()  # only such steps follow; a second close does nothing
            results.append(run_step(step, context))
        if tree_state(root, beside) != before:
            results.append(Result("tree", details=["the tree changed while the gate ran"]))
        states = {result.state for result in results}
        verdict = next(state for state in (RED, NOT_RUN, GREEN) if state in states)
        seconds = time.monotonic() - started
        data = {
            "suite": settings["suite"],
            "key": args.record,
            "verdict": verdict,
            "exit": EXIT[verdict],
            "at": at,
            "head": head,
            "changed_paths": changed,
            "tier": " + ".join(["quick" if quick else "machine", *(s["name"] for s in steps if s.get("real"))]),
            "red_in_crowd_green_alone": sum(r.data.get("red_in_crowd_green_alone", 0) for r in results),
            "cores": cores,
            "python": python,
            "seconds": round(seconds, 1),
            "steps": [
                {
                    "name": r.name,
                    "state": r.state,
                    "seconds": round(r.seconds, 1),
                    "note": r.note,
                    "details": r.details,
                    "log": r.log,
                    **r.data,
                }
                for r in results
            ],
        }
        text = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
        written = [folder / "record.json", *([batch_record] if batch_record else [])]
        for path in written:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        last = f"GATE {verdict.upper()}  {settings['suite']}, {data['tier']} tier, "
        last += (
            f"{seconds:.1f} s, {cores} threads, record {written[-1].relative_to(root).as_posix()}"
        )
        print("\n".join(report(results, last)))
        return EXIT[verdict]
    finally:
        turn.close()
        lock.close()


def wait_for_slot(heavy: bool) -> None:
    """Say what this gate is and wait until the caller lets it run."""
    print(f"{SLOT}{'heavy' if heavy else 'light'}", flush=True)
    if not sys.stdin.readline():
        raise CouldNotRun("who started it with --slot is gone")


def machine_turn() -> contextlib.AbstractContextManager[object]:
    """The machine's lock ``heavy``, for a gate whose caller names itself in the variable: the driver, for
    its own gates and for those that its sessions run."""
    who = os.environ[TURN]
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "orchestrator"))
    import machine_lock

    return machine_lock.held(machine_lock.HEAVY, who, TURN_WAIT_S, lambda text: print(text, flush=True))


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--record", metavar="KEY", help="write the batch's record")
    parser.add_argument("--real", nargs="+", action="extend", default=[], metavar="NAME")
    parser.add_argument("--locks", nargs="+", action="extend", default=[], metavar="LOCK")
    parser.add_argument("--processes", type=int, metavar="N", help="to measure a count")
    parser.add_argument("--base", metavar="SHA", help="the commit the work began at")
    parser.add_argument("--full", action="store_true", help="no step is light, no test file shares a process")
    parser.add_argument("--quick", nargs="?", const="", metavar="KEY", help="of the tests only the change's")
    parser.add_argument("--settings", default=SETTINGS, metavar="FILE", help="other steps than the suite's own")
    parser.add_argument("--slot", action="store_true", help="say heavy or light, and wait for a line on stdin")
    args = parser.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        return gate(Path.cwd(), args)
    except CouldNotRun as error:
        print(f"GATE NOT RUN  {error}")
        return EXIT[NOT_RUN]


if __name__ == "__main__":
    sys.exit(main())
