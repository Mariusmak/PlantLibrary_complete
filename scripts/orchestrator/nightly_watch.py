"""What no gate sees (master audit HA-08, HA-16 to HA-19, HA-21, HA-23): the nightly counts it and says it, one
line each, behind the reds of the gates. ``nightly.py`` calls ``look`` once, after the gates.

==============  ==============================================================================================
``clean``       each suite's whole gate in a fresh clone of its commit, the siblings beside it: what is red
                there and not in the working tree hangs on a file that only this machine has
``release``     the AndroidApp's release build, in that clone, unsigned: the operator's keystore is not there
``axe``         axe-core on every route of the Dashboard's route map, light and dark, with its mock worker, in
                that clone (``axe/``): the elements that a rule finds wrong
``guards``      the superproject's own checks: the command steps of its ``scripts/gate.toml`` and the fake guard
``contracts``   the paths and schemas in which the Server's OpenAPI export and SharedContracts' copy differ
``design``      how many design versions each client's pin lies behind SharedContracts
``crowd``       tests that were red beside others and green alone, in this night's gates
``types``       mypy's errors in the PyApp's ``app/``, without the override that hides them all
``sources``     the sources of plant data that give the PyApp no answer it can use: its own providers ask each for
                one common plant (``sources/ask.py``), over the network, without a key and without an address
==============  ==============================================================================================

Each is a table of names with a number, and is compared with the table of the same key in
``nightly_watch.toml`` beside this script: more than there is ``WORSE``, less is ``better``. That file is kept
by hand, never written here; a night leaves its own numbers in the same form as ``watch.toml`` in its
folder, and all it saw as ``watch.json``, beside the logs. A line judges nothing: no gate, no exit code and
no lane depends on it.
"""

from __future__ import annotations

import contextlib
import json
import re
import shutil
import subprocess
import time
import tomllib
from collections.abc import Callable, Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import clean_checkout
import machine_lock
import repin
from drive import HEAVY_SUITE, MACHINE_WAIT_S, child_environment, git

HERE = Path(__file__).resolve().parent
BASELINE = HERE / "nightly_watch.toml"
AXE = HERE / "axe"
ASK = [str(HERE / "sources" / "ask.py")]
OPENAPI = "openapi/plantlibrary.openapi.yaml"
VERSIONS = "design/DESIGN_VERSION.md"
CLIENTS = ("AndroidApp", "Dashboard", "PyApp")
FAKES = ["{python}", "-B", "scripts/harness/check_fake_classes.py"]
LINE = 290  # NOW.md cuts at 300
SHOWN = 4
NAME = 60  # of one name in a line; whole in watch.json

Counts = dict[str, int]


class NotLooked(Exception):
    """This night says nothing of it; the text is why."""


@dataclass
class Night:
    """What the watches read. ``pins``: suite -> the commit the night began at, all suites of the superproject."""

    cfg: Any
    runs: Sequence[Any]
    folder: Path
    say: Callable[[str], None]
    pins: dict[str, str] = field(default_factory=dict)
    notes: dict[str, list[str]] = field(default_factory=dict)
    asides: dict[str, str] = field(default_factory=dict)  # what a line has to say beside its number
    place: Path | None = None  # the clean checkout

    def repo(self, suite: str) -> Path:
        if suite not in self.pins:
            raise NotLooked(f"no {suite}")
        path: Path = self.cfg.repo(suite)
        return path

    def clone(self, suite: str) -> Path:
        self.repo(suite)
        if self.place is None:
            raise NotLooked("there is no clean checkout")
        return self.place / f"PlantLibrary_{suite}"

    def show(self, suite: str, path: str) -> str:
        return git(self.repo(suite), "show", f"{self.pins[suite]}:{path}")

    def environment(self, suite: str) -> dict[str, str]:
        return {**child_environment(), **clean_checkout.environment(self.repo(suite))}

    def run(self, command: Sequence[str], cwd: Path, log: str, env: Mapping[str, str] | None = None, seconds: float = 1800) -> tuple[int, str]:
        """Exit code and output; the output stays in the night's folder."""
        path = self.folder / log
        with path.open("ab") as out:
            try:
                done = subprocess.run(
                    [*command],
                    cwd=cwd,
                    env=dict(env or child_environment()),
                    stdin=subprocess.DEVNULL,
                    stdout=out,
                    stderr=subprocess.STDOUT,
                    timeout=seconds,
                )
            except subprocess.TimeoutExpired as error:
                raise NotLooked(f"no end after {seconds:.0f} s (see {log})") from error
        return done.returncode, path.read_text(encoding="utf-8", errors="replace")


def gate_settings(repo: Path) -> dict[str, Any]:
    return tomllib.loads((repo / "scripts" / "gate.toml").read_text(encoding="utf-8"))


# ------------------------------------------------------------------------------- the watches


def clean(night: Night) -> Counts:
    """The PyApp beside all others, one after the other: as many gates at once as the driver runs."""
    from nightly import red_tests  # nightly imports this module

    folders = {night.cfg.repo(name).name: sha for name, sha in night.pins.items()}
    night.place = clean_checkout.checkout(night.cfg.root, "night", folders, kits=True)
    for kit in clean_checkout.KITS:
        clean_checkout.prepare(night.place.parent / kit, night.folder / f"clean_{kit}.install.txt")
    found: Counts = {}
    seen = {run.suite: run.reds for run in night.runs}
    judged = {run.suite for run in night.runs if run.state != "not run"}
    if unjudged := sorted(night.pins.keys() - judged):  # then a red here may be one of the commit, not of the clone
        night.asides["clean"] = f"no verdict from the working tree of {', '.join(unjudged)} to compare with"

    def one(suite: str) -> None:
        repo = night.clone(suite)
        try:
            clean_checkout.prepare(repo, night.folder / f"clean_{suite}.install.txt")
        except clean_checkout.CannotCheckOut as error:
            found[f"{suite} install"] = 1
            night.notes.setdefault("clean", []).append(str(error))
            return
        code = clean_checkout.run_gate(repo, night.environment(suite), night.folder / f"clean_{suite}.txt")
        record = repo / ".tmp" / "gate" / "record.json"
        if not record.is_file():
            found[f"{suite} gate"] = 1
            night.notes.setdefault("clean", []).append(f"{suite}: exit {code}, no record")
            return
        shutil.copyfile(record, night.folder / f"clean_{suite}.json")
        for step in json.loads(record.read_text(encoding="utf-8"))["steps"]:
            if step["state"] == "not run":
                found[f"{suite} {step['name']} (could not run)"] = 1
            elif step["state"] == "red":
                if (log := repo / step["log"]).is_file():
                    shutil.copyfile(log, night.folder / f"clean_{suite}_{step['name']}.log")
                gone = step.get("gone", [])
                if gone:  # a list that is judged elsewhere: how many of it are not seen here, not which
                    found[f"{suite} {step['name']}, listed but gone"] = len(gone)
                for test, why in red_tests(step, repo).items():
                    if test in gone:
                        continue
                    ident = f"{suite} {step['name']} {test}".strip()
                    if ident not in seen.get(suite, {}):  # red in the working tree too: the gate's own line
                        found[ident] = 1
                        night.notes.setdefault("clean", []).append(f"{ident}: {why}"[:500])

    def lane(suites: Sequence[str]) -> None:
        for suite in suites:
            one(suite)

    heavy = [name for name in night.pins if name == HEAVY_SUITE]
    who = "PlantLibrary nightly: the clean checkouts"
    with (
        machine_lock.held(machine_lock.HEAVY, who, MACHINE_WAIT_S, night.say) if heavy else contextlib.nullcontext(),
        ThreadPoolExecutor(max_workers=2) as pool,
    ):
        list(pool.map(lane, [heavy, [name for name in night.pins if name not in heavy]]))
    return found


def release(night: Night) -> Counts:
    repo = night.clone("AndroidApp")
    step = next((s for s in gate_settings(repo)["step"] if ":app:assembleDebug" in s.get("command", [])), None)
    if step is None:
        raise NotLooked("the AndroidApp's gate has no step that assembles the app")
    command = [part.replace("assembleDebug", "assembleRelease").replace("{root}", repo.as_posix()) for part in step["command"]]
    env = {**night.environment("AndroidApp"), **step.get("env", {})}
    code, said = night.run(command, repo, "release.txt", env, step.get("timeout", 1800))
    built = list((repo / "app" / "build" / "outputs" / "apk" / "release").glob("*.apk"))
    if code or not built:
        wrong = [row for row in said.splitlines() if row.startswith(("e: ", "* What went wrong", "Execution failed", "> Task"))]
        night.notes["release"] = [f"exit {code}, {len(built)} APK", *[row for row in wrong if "FAILED" in row or row[0] != ">"][:10]]
        return {"AndroidApp": 1}
    return {}


def axe(night: Night) -> Counts:
    repo = night.clone("Dashboard")
    clean_checkout.prepare(repo, night.folder / "clean_Dashboard.install.txt")
    shutil.copytree(AXE, repo / "axe-nightly", dirs_exist_ok=True)
    out = night.folder / "axe.jsonl"
    command = ["node", "node_modules/@playwright/test/cli.js", "test", "--config", "axe-nightly/axe.config.ts"]
    code, said = night.run(command, repo, "axe.txt", {**child_environment(), "AXE_OUT": str(out)}, 600)
    if code:
        rows = [row.strip() for row in said.splitlines() if row.strip()]
        raise NotLooked(f"not every page could be looked at: {rows[-1][:120] if rows else code} (see axe.txt)")
    pages = [json.loads(row) for row in out.read_text(encoding="utf-8").splitlines()]
    for page in pages:
        for rule in page["rules"]:
            text = f"{page['page']} {page['theme']} {rule['id']} ({rule['impact']}): {'; '.join(rule['targets'])}"
            night.notes.setdefault("axe", []).append(text)
    return {f"{p['page']} {p['theme']} {rule['id']}": rule["nodes"] for p in pages for rule in p["rules"]}


def guards(night: Night) -> Counts:
    root = night.cfg.root
    if not (root / "scripts" / "gate.toml").is_file():
        raise NotLooked("the superproject has no gate of its own")
    settings = gate_settings(root)
    steps = {step["name"]: step["command"] for step in settings["step"] if step.get("kind") != "pytest"}
    found: Counts = {}
    for name, command in {**steps, "fakes": FAKES}.items():
        filled = [p for part in command for p in (settings["python"] if part == "{python}" else [part.replace("{root}", root.as_posix())])]
        code, said = night.run(filled, root, f"guard_{name}.txt", seconds=300)
        if code:
            found[name] = 1
            night.notes.setdefault("guards", []).append(f"{name}: exit {code}: {said.strip().splitlines()[-1][:300] if said.strip() else ''}")
    return found


def blocks(text: str) -> dict[str, str]:
    """An exported OpenAPI file in parts: each path, each schema, each other top-level key. By its
    indentation, which the exporter's own writer makes; no YAML reader is needed for that."""
    found: dict[str, str] = {}
    top = part = ""
    for row in text.splitlines():
        if row.startswith("#") or not row.strip():
            continue
        if not row[0].isspace() and not row.startswith("-"):
            top = part = row.split(":")[0]
        elif top == "paths" and re.match(r"  \S", row):
            part = row.strip().rstrip(":").strip("'\"")
        elif top == "components" and (match := re.match(r"    (\S.*?):", row)):
            part = f"schema {match[1]}"
        found[part] = found.get(part, "") + row + "\n"
    return found


def contracts(night: Night) -> Counts:
    server, copy = blocks(night.show("Server", OPENAPI)), blocks(night.show("SharedContracts", OPENAPI))
    return {name: 1 for name in sorted(server.keys() | copy.keys()) if server.get(name) != copy.get(name)}


def design(night: Night) -> Counts:
    versions = re.findall(r"^### `(\d+\.\d+\.\d+)`", night.show("SharedContracts", VERSIONS), re.M)  # the newest first
    found: Counts = {}
    for client in CLIENTS:
        if client in night.pins:
            pin = repin.design_version(night.show(client, repin.PIN))
            if pin not in versions:
                raise NotLooked(f"{client} is pinned to design {pin}, which {VERSIONS} does not name")
            found[client] = versions.index(pin)
            night.notes.setdefault("design", []).append(f"{client} {pin}, SharedContracts {versions[0]}")
    if not found:
        raise NotLooked("no client")
    return found


def crowd(night: Night) -> Counts:
    judged = False
    for run in night.runs:
        path = night.folder / f"{run.suite}.json"
        if path.is_file():
            judged = True
            for step in json.loads(path.read_text(encoding="utf-8"))["steps"]:
                names = [f"{run.suite} {step['name']} {test}: {why}"[:500] for test, why in step.get("green_alone", {}).items()]
                night.notes.setdefault("crowd", []).extend(names)
    if not judged:
        raise NotLooked("no gate ran")
    return {"tests": len(night.notes.get("crowd", []))}


def types(night: Night) -> Counts:
    repo = night.clone("PyApp")
    settings = night.folder / "mypy.ini"
    settings.write_text("[mypy]\nignore_missing_imports = True\n", encoding="utf-8")
    command = [*gate_settings(repo)["python"], "-m", "mypy", "--config-file", str(settings), "--cache-dir", str(repo / ".tmp" / "mypy"), "app"]
    code, said = night.run(command, repo, "types.txt", seconds=900)
    count = re.search(r"^Found (\d+) errors? in (\d+) files?", said, re.M)
    if code not in (0, 1) or (code == 1 and not count):
        raise NotLooked(f"mypy exited {code} (see types.txt)")
    if count:
        night.notes["types"] = [count[0]]
    return {"errors": int(count[1]) if count else 0}


def sources(night: Night) -> Counts:
    repo = night.clone("PyApp")
    env = {**child_environment(), "PLANT_LIBRARY_APP_DATA": str(repo / ".tmp" / "sources")}  # no library, no key
    code, said = night.run([*gate_settings(repo)["python"], "-B", *ASK], repo, "sources.txt", env, 600)
    told = [json.loads(row) for row in said.splitlines() if row.startswith('{"ask"')]
    asked = [each for each in told if each["why"] is not None]
    if code or not asked:
        raise NotLooked(f"the questions exited {code} (see sources.txt)")
    silent = [each for each in asked if each["why"]]
    if len(silent) == len(asked):
        raise NotLooked("no source answered: no network?")
    night.notes["sources"] = [f"{each['ask']}: {each['why']}" for each in silent]
    if keyed := sorted(each["ask"] for each in told if each["why"] is None):
        night.asides["sources"] = f"not asked, they want a key: {', '.join(keyed)}"
    return {each["ask"]: 1 for each in silent}


# (key, title, what looks). The clean checkout comes first: four of the others work in it.
WATCHES: tuple[tuple[str, str, Callable[[Night], Counts]], ...] = (
    ("clean", "Red only in a clean checkout", clean),
    ("release", "AndroidApp release build, red", release),
    ("axe", "Dashboard accessibility (axe), elements", axe),
    ("guards", "Superproject guards, red", guards),
    ("contracts", "OpenAPI parts, Server against SharedContracts", contracts),
    ("design", "Design versions behind", design),
    ("crowd", "Red in the crowd, green alone", crowd),
    ("types", "PyApp type errors", types),
    ("sources", "Plant sources without a usable answer", sources),
)


# ------------------------------------------------------------------------------- the lines


def read_baseline(path: Path) -> dict[str, Counts]:
    return tomllib.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def short(name: str) -> str:
    return name if len(name) <= NAME else f"{name[: NAME // 2 - 2]}...{name[-NAME // 2 + 1 :]}"


def in_line(title: str, found: Counts, known: Counts | None, aside: str = "") -> str:
    """The number, its baseline, and what differs from it."""
    total = sum(found.values())
    aside = f" ({aside})" if aside else ""
    if known is None:
        return f"{title}: {total}, no baseline yet{aside}"
    names = sorted(found.keys() | known.keys())
    worse = [f"{short(n)} {found[n]} ({known.get(n, 0)})" for n in names if found.get(n, 0) > known.get(n, 0)]
    better = [f"{short(n)} {found.get(n, 0)} ({known[n]})" for n in names if found.get(n, 0) < known.get(n, 0)]
    text = f"{title}: {total}, baseline {sum(known.values())}{aside}"
    if not worse and not better and 1 < len(found) <= SHOWN:
        text += f" ({', '.join(f'{name} {found[name]}' for name in sorted(found))})"
    for shown in range(SHOWN, 0, -1):  # as many names as the line holds
        full = text
        for word, changed in (("WORSE", worse), ("better, lower the baseline", better)):
            if changed:
                more = f" and {len(changed) - shown} more" if len(changed) > shown else ""
                full += f"; {word}: {', '.join(changed[:shown])}{more}"
        if len(full) <= LINE:
            return full
    return f"{full[: LINE - 4]} ..."


def in_toml(found: Mapping[str, Counts]) -> str:
    rows = []
    for key, counts in found.items():
        rows += [f"[{key}]", *(f"{json.dumps(name, ensure_ascii=False)} = {n}" for name, n in sorted(counts.items())), ""]
    return "\n".join(rows)


def look(driver: Any, runs: Sequence[Any], folder: Path, baseline: Path | None = None) -> list[str]:
    """One line a watch. None of them stops another, or the night."""
    cfg = driver.cfg
    recorded = {row.split("\t")[1]: row.split()[2] for row in git(cfg.root, "ls-tree", "HEAD").splitlines()}
    night = Night(cfg, runs, folder, driver.log)
    night.pins = {name: recorded[cfg.repo(name).name] for name in cfg.suites()} | {run.suite: run.pin for run in runs}
    found: dict[str, Counts] = {}
    seconds: dict[str, float] = {}
    lines: dict[str, str] = {}

    def one(key: str, title: str, watch: Callable[[Night], Counts]) -> None:
        started = time.monotonic()
        try:
            found[key] = watch(night)
            lines[key] = in_line(title, found[key], known.get(key), night.asides.get(key, ""))
        except NotLooked as why:
            lines[key] = f"{title}: NOT looked at: {why}"[:LINE]
        except Exception as error:  # a watch that breaks costs its own line
            lines[key] = f"{title}: NOT looked at: {type(error).__name__}: {' '.join(str(error).split())}"[:LINE]
        seconds[key] = round(time.monotonic() - started, 1)
        driver.log(f"nightly: {lines[key]} [{seconds[key]:.0f} s]")

    try:
        known = read_baseline(baseline or BASELINE)
        first = [each for each in WATCHES if each[0] == "clean"]
        for each in first:
            one(*each)
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(lambda each: one(*each), [each for each in WATCHES if each not in first]))
    except (OSError, ValueError) as error:
        return [f"What no gate sees: NOT looked at: {BASELINE.name}: {error}"[:LINE]]
    finally:
        if night.place is not None and not clean_checkout.remove(night.place):
            driver.log(f"nightly: {night.place} is still held open; the next night takes it away")
    order = [key for key, _, _ in WATCHES]
    told = {key: {"line": lines[key], "seconds": seconds[key], "found": found.get(key), "notes": night.notes.get(key, [])} for key in order}
    (folder / "watch.json").write_text(json.dumps(told, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (folder / "watch.toml").write_text(in_toml({key: found[key] for key in order if key in found}), encoding="utf-8")
    return [lines[key] for key in order]
