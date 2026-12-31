"""The nightly: every suite's gate with its real tier, one suite after the other, and what changed
since the night before. ``drive.py nightly`` starts it; no push, and no model but the one that looks
at the clients' pictures (``nightly_pictures.py``).

It says that it wants to run (``nightly.lock``; from then on the driver starts nothing), waits until no step
runs and all four locks are free, takes them, notes each suite's commit, brings the stack up from the
Server's tree, and runs ``gate.py`` with every real-tier step that can run. A suite whose tree has
changes, or whose commit moved, is not run; a step that could not run keeps what it said last. It
writes under ``.tmp/orchestrator/nightly/`` only::

    summary.md        the last night: 15 lines at most, then one for each thing that no gate sees
                      (nightly_watch.py), against its baseline
    baseline.json     what was red when its step had its first verdict
    last.json         the steps judged so far; each red known now, and since when: what the next
                      night compares with
    <date>_<time>/    one night: the summary, each gate's output and record, every red with its reason,
                      the log of each red step

``nightly_baseline.txt`` beside this script names the owner of each known red, in the form of the
gate's lists: ``<suite> <step> <test> | <group: the cause> | <owner row or queue line>``. The
nightly reads it and never writes it.
"""

from __future__ import annotations

import contextlib
import ctypes
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import machine_lock
import nightly_pictures
import nightly_watch
import suites
from drive import (
    HEAVY_SUITE,
    MACHINE_WAIT_S,
    DriveError,
    DriverLock,
    branch,
    changed_paths,
    child_environment,
    git,
    head,
    process_started,
    read_state,
)

FOLDER = "nightly"
STEP = "PLANTLIBRARY_STEP"  # the driver names its step to each session: a nightly that a task starts runs beside it
OWNERS = Path(__file__).resolve().parent / "nightly_baseline.txt"
HOLDS = "nightly\n"  # what its lock files say
MAX_LINES = 15
WAIT_H = 4.0  # the driver ends a session after three hours
TEST_USER = re.compile(r"\*\*Test user\*\*: username `([^`]+)`, password `([^`]+)`")
USER_DOC = "docs/guide/local_android_test_environment.md"
GARDEN = "Test Backyard Garden"
COMPOSE = ["compose", "-f", "deploy/docker-compose.dev.yml", "-f", "deploy/docker-compose.oidc.yml"]
# What a runner's log says of one red test: Playwright's closing list, Vitest, Gradle.
RED_LINES = (
    re.compile(r"^\s+\d+\) (\[\S+\] › .+?)(?: ─+)?\s*$"),
    re.compile(r"^\s*FAIL\s+(\S+\.[jt]sx?(?: \[.*?\])?(?: > .+?)?)\s*$"),
    re.compile(r"^([\w.$]+ > .+?)(?:\[[^\]]*\])? FAILED\s*$"),
)
COLOUR = re.compile(r"\x1b\[[0-9;]*m")  # Gradle's device runner writes its colours into a file too
TASK = """\
Register-ScheduledTask -TaskName 'PlantLibrary nightly' `
  -Action (New-ScheduledTaskAction -Execute '{python}' -Argument '-B scripts\\orchestrator\\drive.py nightly' -WorkingDirectory '{root}') `
  -Trigger (New-ScheduledTaskTrigger -Daily -At '02:30') `
  -Settings (New-ScheduledTaskSettingsSet -WakeToRun -StartWhenAvailable -MultipleInstances IgnoreNew -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 10))"""


@dataclass
class SuiteRun:
    suite: str
    pin: str
    state: str = "not run"
    why: str = ""  # why the suite was not run
    seconds: float = 0.0
    judged: set[str] = field(default_factory=set)  # the steps with a verdict
    skipped: dict[str, str] = field(default_factory=dict)  # step -> why it has none
    reds: dict[str, str] = field(default_factory=dict)  # "<suite> <step> <test>" -> its reason


# ------------------------------------------------------------------------- beside the driver


def lock(cfg: Any) -> DriverLock:
    return DriverLock(cfg, "nightly.lock")


def runs(cfg: Any) -> str:
    """Since when a nightly runs or waits; empty when none does."""
    held = lock(cfg).holder()
    return str(held["since"]) if held else ""


def free_dead_locks(cfg: Any) -> None:
    """The lock files of a nightly that was ended hang on nobody."""
    if not runs(cfg):
        release(cfg)


def release(cfg: Any) -> None:
    for name in suites.LOCKS:
        path = cfg.scratch / "locks" / name
        with contextlib.suppress(OSError):
            if path.read_text(encoding="utf-8", errors="replace") == HOLDS:
                path.unlink()


def busy(cfg: Any, held: Mapping[str, str]) -> list[str]:
    """What the nightly must not run beside: a held lock, and a step at work."""
    found = [f"{name} is held by {by}" for name, by in held.items()]
    lanes = read_state(cfg)["lanes"]
    driver = DriverLock(cfg).holder() is not None
    for suite, lane in lanes.items():
        step = lane.get("step")
        if step and step["phase"] == "running" and step["id"] != os.environ.get(STEP):
            alive = step.get("created") and process_started(step["pid"]) == step["created"]
            if driver or alive:  # a session outlives its driver
                found.append(f"{step['id']} runs in {suite}")
    return found


def other_gate() -> str:
    """What the automatic nightly must not run beside: a heavy run of another project on this
    machine. By the machine's lock, and by the process list for a project that does not take it."""
    if held := machine_lock.holder(machine_lock.HEAVY):
        return f"the machine is taken by {held.get('holder')}"
    query = "Get-CimInstance Win32_Process -Filter \"Name like 'python%'\" | ForEach-Object { $_.CommandLine }"
    try:
        done = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", query],
            capture_output=True,
            text=True,
            errors="replace",
            stdin=subprocess.DEVNULL,
            timeout=60,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        return f"the process list cannot be read: {type(error).__name__}"
    if done.returncode:
        return f"the process list cannot be read: exit {done.returncode}"
    running = [row.strip() for row in done.stdout.splitlines() if re.search(r"(?:^|[\\/\s\"'])gate\.py\b", row)]
    return f"another gate runs: {running[0][:160]}" if running else ""


# ---------------------------------------------------------------------------------- the stack


def stack_environment(server: Path) -> dict[str, str]:
    """The variables the suites' stack steps need, for the documented local test user. The password
    is read from the Server's document, as its own tests do; it is never printed or written."""
    base = os.environ.get("STACK_BASE_URL", "http://localhost:8000").rstrip("/")
    issuer = os.environ.get("STACK_ISSUER", "http://localhost:8080/realms/plantlibrary").rstrip("/")
    values = {"PLANTLIBRARY_STACK_SERVER_URL": base, "PLANTLIBRARY_STACK_OIDC_ISSUER": issuer}
    path = server / USER_DOC
    found = TEST_USER.search(path.read_text(encoding="utf-8")) if path.is_file() else None
    if found:
        values |= dict.fromkeys(("PLANTLIBRARY_STACK_USER", "PLAYWRIGHT_TEST_USER"), found[1])
        words = ("PLANTLIBRARY_STACK_PASSWORD", "PLANTLIBRARY_STACK_TEST_PASSWORD", "PLAYWRIGHT_TEST_PASSWORD")
        values |= dict.fromkeys(words, found[2])
    return {name: os.environ.get(name) or value for name, value in values.items()}


def fetch(url: str, data: Mapping[str, str] | None = None, token: str = "") -> Any:
    body = urllib.parse.urlencode(data).encode() if data else None
    request = urllib.request.Request(url, body, {"Authorization": f"Bearer {token}"} if token else {})
    with urllib.request.urlopen(request, timeout=10) as answer:
        return json.loads(answer.read() or b"null")


def answers(url: str, seconds: float) -> bool:
    end = time.monotonic() + seconds
    while True:
        with contextlib.suppress(OSError, ValueError):
            fetch(url)
            return True
        if time.monotonic() > end:
            return False
        time.sleep(1)


def code_services(server: Path) -> list[str]:
    """The services that run the Server's own code. The scheduler, which does not reload, is one from
    ``SV2-B09`` on: when the compose file of this checkout has it."""
    path = server / COMPOSE[2]
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    return ["api", "worker", *(["scheduler"] if re.search(r"^  scheduler:", text, re.M) else [])]


def start_containers(
    server: Path, values: Mapping[str, str], docker: Sequence[str], log: Path, migrate: bool = True
) -> str:
    """The stack's containers up, those of the Server's code (``code_services``) started anew so that they run the Server's
    tree, the database at its newest migration. No image is built or pulled, no container replaced,
    no volume touched. Returns why the stack cannot be used; empty when it can."""

    def compose(*args: str) -> str:
        with log.open("a", encoding="utf-8") as out:
            out.write(f"$ compose {' '.join(args)}\n")
            out.flush()
            try:
                done = subprocess.run(
                    [*docker, *COMPOSE, *args],
                    cwd=server,
                    stdin=subprocess.DEVNULL,
                    stdout=out,
                    stderr=subprocess.STDOUT,
                    timeout=600,
                )
            except (OSError, subprocess.TimeoutExpired) as error:
                return f"docker: {type(error).__name__}"
        return f"docker compose {args[0]} exited {done.returncode} (see {log.name})" if done.returncode else ""

    base, issuer = values["PLANTLIBRARY_STACK_SERVER_URL"], values["PLANTLIBRARY_STACK_OIDC_ISSUER"]
    up = ("up", "-d", "--no-recreate", "--no-build", "--pull", "never")
    if problem := compose(*up) or compose("restart", *code_services(server)):
        return problem
    if not answers(f"{base}/api/v1/health", 120):
        return "the API does not answer"
    if migrate and (problem := compose("exec", "-T", "api", "alembic", "upgrade", "head")):
        return problem
    if not answers(f"{base}/api/v1/health/ready", 90):
        return "the API is not ready"
    return "" if answers(issuer, 120) else "Keycloak does not answer"


def bring_up_stack(server: Path, values: Mapping[str, str], docker: Sequence[str], log: Path) -> str:
    """``verify-stack``'s ``up``: the containers, and a look that the test user and the seed are there.
    Nothing is seeded. Returns why the stack cannot be used; empty when it can."""
    if problem := start_containers(server, values, docker, log):
        return problem
    base, issuer = values["PLANTLIBRARY_STACK_SERVER_URL"], values["PLANTLIBRARY_STACK_OIDC_ISSUER"]
    try:
        grant = {
            "grant_type": "password",
            "client_id": "plantlibrary-android",
            "username": values.get("PLANTLIBRARY_STACK_USER", ""),
            "password": values.get("PLANTLIBRARY_STACK_PASSWORD", ""),
            "scope": "openid",
        }
        token = fetch(f"{issuer}/protocol/openid-connect/token", grant)["access_token"]
        gardens = [each["garden"]["name"] for each in fetch(f"{base}/api/v1/gardens", token=token)]
    except (OSError, ValueError, KeyError, TypeError) as error:
        return f"the test user cannot sign in: {type(error).__name__}"
    return "" if GARDEN in gardens else f"the stack is not seeded: no {GARDEN!r}"


# ----------------------------------------------------------------------------------- one gate


def real_steps(repo: Path, values: Mapping[str, str], stack: str) -> tuple[list[dict[str, Any]], dict[str, str]]:
    """The real-tier steps that can run, and why each other one cannot."""
    settings = tomllib.loads((repo / "scripts" / "gate.toml").read_text(encoding="utf-8"))
    chosen: list[dict[str, Any]] = []
    skipped: dict[str, str] = {}
    for step in settings.get("real", []):
        unset = [name for name in step.get("needs_env", []) if not (values.get(name) or os.environ.get(name))]
        if stack and suites.uses_stack(step.get("locks", [])):
            skipped[step["name"]] = stack
        elif unset:
            skipped[step["name"]] = f"{', '.join(unset)} not set"
        else:
            chosen.append(step)
    return chosen, skipped


def red_tests(step: Mapping[str, Any], repo: Path) -> dict[str, str]:
    """The red tests or findings of one red step of a gate's record; the step itself when its log
    names none."""
    if step.get("red"):
        return dict(step["red"])
    if step.get("new") or step.get("gone"):
        return dict.fromkeys(step["new"], "new finding") | dict.fromkeys(step["gone"], "listed, but gone")
    found: dict[str, str] = {}
    path = repo / step["log"] if step.get("log") else None
    if path is not None and path.is_file():
        for row in COLOUR.sub("", path.read_text(encoding="utf-8", errors="replace")).splitlines():
            for form in RED_LINES:
                if match := form.match(row):
                    # without its place in the file: a line above it does not make it another test
                    name = re.sub(r"(\.[jt]sx?):\d+:\d+", r"\1", match[1]).replace("\\", "/")
                    found[" ".join(name.split())] = "red"
    return found or {"": " / ".join(step.get("details", [])[:3])[:300] or "red"}


def run_suite(
    cfg: Any, run: SuiteRun, folder: Path, values: Mapping[str, str], stack: str, say: Callable[[str], None]
) -> None:
    """One gate at the pinned commit; fills in ``run``."""
    repo = cfg.repo(run.suite)
    if head(repo) != run.pin:
        run.why = f"its commit moved to {head(repo, short=True)} before its turn"
        return
    if changed := changed_paths(repo):
        run.why = f"{len(changed)} changed path(s) in its tree, first {changed[0]}"
        return
    steps, run.skipped = real_steps(repo, values, stack)
    names = [step["name"] for step in steps]
    screen = any("SCREEN" in step.get("locks", []) for step in steps)
    record = repo / ".tmp" / "gate" / "record.json"
    record.unlink(missing_ok=True)
    command = [sys.executable, "-B", str(cfg.root / "scripts" / "gate" / "gate.py"), "--full"]
    emulator = any("EMULATOR" in step.get("locks", []) for step in steps)
    heavy = run.suite == HEAVY_SUITE or emulator
    who = f"PlantLibrary nightly: gate {run.suite}"
    machine = machine_lock.held(machine_lock.HEAVY, who, MACHINE_WAIT_S, say) if heavy else contextlib.nullcontext()
    phone = machine_lock.held(machine_lock.EMULATOR, who, MACHINE_WAIT_S, say) if emulator else contextlib.nullcontext()
    command += ["--real", *names, "--locks", *suites.LOCKS] if names else []
    say(f"nightly: {run.suite} at {run.pin[:7]}, machine tier{''.join(f' + {name}' for name in names)}")
    with machine, phone:
        if screen:
            say("SCREEN  the nightly takes the real screen now: keep off mouse and keyboard")
        started = time.monotonic()
        try:
            # a file, not a pipe: a Gradle daemon that stays up would hold a pipe open
            with (folder / f"{run.suite}.txt").open("wb") as out:
                done = subprocess.run(
                    command,
                    cwd=repo,
                    env={**child_environment(), **values},
                    stdin=subprocess.DEVNULL,
                    stdout=out,
                    stderr=subprocess.STDOUT,
                )
        finally:
            if screen:
                say("SCREEN  the nightly has left the screen: it is yours again")
        run.seconds = time.monotonic() - started
    if not record.is_file():
        said = (folder / f"{run.suite}.txt").read_text(encoding="utf-8", errors="replace").strip().splitlines()
        run.why = f"the gate exited {done.returncode}: {said[-1][:200] if said else 'no output'}"
        return
    shutil.copyfile(record, folder / f"{run.suite}.json")
    data = json.loads(record.read_text(encoding="utf-8"))
    if data["head"] != run.pin or head(repo) != run.pin or changed_paths(repo):
        run.why = "its commit or its tree changed under the gate: no verdict"
        return
    run.state = data["verdict"]
    for step in data["steps"]:
        if step["state"] == "not run":
            run.skipped[step["name"]] = "; ".join(step["details"])[:200] or "could not run"
            continue
        run.judged.add(step["name"])
        if step["state"] == "red":
            if (log := repo / step["log"]).is_file():  # the suite's next gate writes over it
                shutil.copyfile(log, folder / f"{run.suite}_{step['name']}.log")
            for test, why in red_tests(step, repo).items():
                run.reds[f"{run.suite} {step['name']} {test}".strip()] = why


# ------------------------------------------------------------------------------- the comparison


def read_owners(path: Path) -> dict[str, str]:
    """Red -> its owner row or queue line."""
    owners: dict[str, str] = {}
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines() if path.is_file() else [], 1):
        if raw.strip() and not raw.startswith("#"):
            parts = [part.strip() for part in raw.split(" | ")]
            if len(parts) < 3 or not all(parts):
                raise DriveError(f"{path.name}:{number}: not '<suite> <step> <test> | <group> | <owner>'")
            owners[" | ".join(parts[:-2])] = parts[-1]  # a test's name may hold the sign itself
    return owners


def compare(
    nights: Sequence[SuiteRun], last: Mapping[str, Any], today: str
) -> tuple[dict[str, Any], dict[str, list[str]]]:
    """``(what the next night compares with, the groups)``. The groups: ``base``, red at its step's
    first verdict; ``new``, newly red; ``green``, newly green; ``still``, red as before; ``unseen``,
    red before and without a verdict tonight."""
    judged = {f"{run.suite} {step}" for run in nights for step in run.judged}
    red = {ident: why for run in nights for ident, why in run.reds.items()}
    before: Mapping[str, Mapping[str, str]] = last.get("reds", {})
    known: dict[str, dict[str, str]] = {}
    groups: dict[str, list[str]] = {name: [] for name in ("base", "new", "green", "still", "unseen")}
    for ident, why in red.items():
        first = step_of(ident) not in last.get("steps", [])
        groups["still" if ident in before else "base" if first else "new"].append(ident)
        known[ident] = {"since": before.get(ident, {}).get("since", today), "why": why}
    for ident, entry in before.items():
        if ident in red:
            continue
        if step_of(ident) in judged:
            groups["green"].append(ident)
        else:  # no verdict tonight: it stays what it was
            groups["unseen"].append(ident)
            known[ident] = dict(entry)
    now = {"steps": sorted(judged | set(last.get("steps", []))), "reds": known}
    return now, {name: sorted(found) for name, found in groups.items()}


def step_of(ident: str) -> str:
    """``<suite> <step>`` of a red."""
    return " ".join(ident.split(" ", 2)[:2])


def summarize(
    nights: Sequence[SuiteRun],
    groups: Mapping[str, list[str]],
    owners: Mapping[str, str],
    span: str,
    pictures: str = "",
) -> list[str]:
    """What the gates said, in at most ``MAX_LINES`` lines."""
    base, new, green, still, unseen = (groups[name] for name in ("base", "new", "green", "still", "unseen"))
    gaps = [f"{run.suite} ({run.why})" for run in nights if run.why]
    gaps += [f"{run.suite} {step} ({why})" for run in nights if not run.why for step, why in run.skipped.items()]
    counts = f"{len(new)} newly red, {len(green)} newly green, {len(still) + len(unseen)} still red"
    counts += f", {len(base)} red at a first look" if base else ""
    lines = [f"Nightly {span}: {counts}, {len(gaps)} not run"]
    lines.append("; ".join(f"{run.suite} {run.pin[:7]} {run.state} {run.seconds / 60:.0f} min" for run in nights))
    if gaps:
        lines.append(f"Not run: {'; '.join(gaps)}")
    if pictures:
        lines.append(pictures)
    sections = [
        ("Newly red", new),
        ("Newly green, take its line out of nightly_baseline.txt", green),
        ("Red at a step's first look, the baseline", base),
        ("Still red", still + unseen),
    ]
    spare = MAX_LINES - len(lines) - sum(1 for _, found in sections if found)
    for title, found in sections:
        if not found:
            continue
        unowned = sum(ident not in owners for ident in found)
        note = f", {unowned} without an owner" if unowned and found is not green else ""
        shown = found if len(found) <= spare else found[: max(spare - 1, 0)]
        rest = len(found) - len(shown)
        lines.append(f"{title}: {len(found)}{note}" + (", all in reds.json" if rest and not spare else ""))
        for ident in shown:
            owner = "" if found is green else f"  [{owners.get(ident, 'NO OWNER')}]"
            seen = "  (not looked at tonight)" if ident in unseen else ""
            lines.append(f"  {ident[:170]}{owner}{seen}")
        spare -= len(shown)
        if rest and spare > 0:
            lines.append(f"  ... and {rest} more, in reds.json of the night's folder")
            spare -= 1
    return [line[:400] for line in lines]


# ---------------------------------------------------------------------------------- the night


def keep_awake(on: bool) -> None:
    """The machine and its screen stay on while the nightly works."""
    if os.name == "nt":
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000003 if on else 0x80000000)


def write_json(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def nightly(
    driver: Any, wait_h: float, only: Sequence[str], docker: Sequence[str], owners_file: Path = OWNERS
) -> int:
    """0: all ran, nothing newly red. 1: something is newly red. 2: it was skipped, or a part did not run."""
    cfg = driver.cfg
    unknown = [name for name in only if name not in cfg.suites()]
    if unknown:
        raise DriveError(f"no suite {unknown[0]}; the suites are {', '.join(cfg.suites())}")
    owners = read_owners(owners_file)
    mine = lock(cfg)
    if not mine.acquire():
        raise DriveError(f"another nightly runs since {runs(cfg)}")
    keep_awake(True)
    try:
        release(cfg)
        home = cfg.scratch / FOLDER
        began = dt.datetime.now()
        if why := wait_for_quiet(driver, wait_h):
            text = f"Nightly {began:%Y-%m-%d %H:%M}: SKIPPED after {wait_h:g} h: {'; '.join(why)}"
            home.mkdir(parents=True, exist_ok=True)
            (home / "summary.md").write_text(text + "\n", encoding="utf-8")
            driver.log(text)
            return 2
        return one_night(driver, home, only or cfg.suites(), docker, owners)
    finally:
        release(cfg)
        mine.release()
        keep_awake(False)


def wait_for_quiet(driver: Any, wait_h: float) -> list[str]:
    """Take all four locks once nothing runs, or say after ``wait_h`` hours what still did."""
    cfg = driver.cfg
    end = time.monotonic() + wait_h * 3600
    quiet = 0  # looks in a row that found nothing at work
    while True:
        why = busy(cfg, driver.held(but=os.environ.get(STEP, "")))
        driver.once("nightly", f"the nightly waits: {'; '.join(why)}" if why else "")
        quiet = 0 if why else quiet + 1
        # twice: a step the driver was just starting when the nightly spoke up is seen by then
        if quiet > 1 and take_all(cfg):
            return []
        if why and time.monotonic() > end:
            return why
        time.sleep(min(cfg.poll_s, 5.0))


def take_all(cfg: Any) -> bool:
    folder = cfg.scratch / "locks"
    folder.mkdir(parents=True, exist_ok=True)
    for name in suites.LOCKS:
        try:
            with (folder / name).open("x", encoding="utf-8") as f:
                f.write(HOLDS)
        except FileExistsError:
            release(cfg)
            return False
    return True


def one_night(driver: Any, home: Path, names: Sequence[str], docker: Sequence[str], owners: Mapping[str, str]) -> int:
    cfg = driver.cfg
    began = dt.datetime.now()
    folder = home / f"{began:%Y-%m-%d_%H%M%S}"
    folder.mkdir(parents=True)
    nights = [SuiteRun(name, head(cfg.repo(name))) for name in names]
    recorded = {row.split("\t")[1]: row.split()[2] for row in git(cfg.root, "ls-tree", "HEAD").splitlines()}
    for run in nights:
        repo = cfg.repo(run.suite)
        if recorded.get(repo.name) != run.pin:
            driver.log(f"nightly: {run.suite} {run.pin[:7]} ({branch(repo)}) is not the superproject's gitlink")
    server = cfg.repo("Server")
    values = stack_environment(server)
    stack = ""
    steps = [step for name in names for step in real_steps(cfg.repo(name), values, "")[0]]
    if any(suites.uses_stack(step.get("locks", [])) for step in steps):
        changed = changed_paths(server)
        stack = f"the stack's source, the Server's tree, has {len(changed)} changed path(s)" if changed else ""
        stack = stack or bring_up_stack(server, values, docker, folder / "stack.txt")
        driver.log(f"nightly: the stack is {'not used: ' + stack if stack else 'up'}")
    for run in nights:
        try:
            run_suite(cfg, run, folder, values, stack, driver.log)
        except (DriveError, OSError, ValueError, KeyError) as error:
            run.state, run.why = "not run", f"{type(error).__name__}: {error}"
        driver.log(f"nightly: {run.suite} {run.state}{': ' + run.why if run.why else f', {len(run.reds)} red'}")
    pictures = nightly_pictures.render(driver, nights, home, folder, values, stack)
    last, baseline = (
        json.loads((home / name).read_text(encoding="utf-8")) if (home / name).is_file() else {}
        for name in ("last.json", "baseline.json")
    )
    known, groups = compare(nights, last, f"{began:%Y-%m-%d}")
    span = f"{began:%Y-%m-%d %H:%M} to {dt.datetime.now():%H:%M}"
    lines = summarize(nights, groups, owners, span, pictures)
    reds = known["reds"]
    write_json(folder / "reds.json", {"groups": groups, "reds": reds, "owners": {i: owners.get(i, "") for i in reds}})
    write_json(home / "baseline.json", baseline | {ident: reds[ident] for ident in groups["base"]})
    write_json(home / "last.json", known)
    write_summary(home, folder, lines)  # the gates' word stands, whatever becomes of the rest
    lines += nightly_watch.look(driver, nights, folder)
    print(write_summary(home, folder, lines), end="")
    if groups["new"]:
        return 1
    return 2 if any(run.why or run.skipped for run in nights) else 0


def write_summary(home: Path, folder: Path, lines: Sequence[str]) -> str:
    text = "\n".join(lines) + "\n"
    for place in (folder, home):
        (place / "summary.md").write_text(text, encoding="utf-8")
    return text


def task_command(root: Path) -> str:
    """What the operator pastes into PowerShell once. The base interpreter: a virtual environment may go."""
    return TASK.format(python=getattr(sys, "_base_executable", sys.executable), root=root)
