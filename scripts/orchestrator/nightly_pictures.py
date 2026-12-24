"""The nightly's pictures: every page of each client, drawn by the suite's own capture command and looked
at by the agent ``gui-reviewer``. ``nightly.py`` calls ``render`` once, after the gates.

A suite takes part once it has a capture command: the table ``[capture]`` of its ``scripts/gate.toml`` ::

    [capture]
    command = ["{python}", "scripts/capture/capture.py"]   # {python} and {root} as in the gate's steps
    locks = ["EMULATOR"]                                   # what it needs of the four locks; default none.
                                                           # STACK: the one the gates' real steps brought up
    timeout = 3600                                         # seconds; this is the default

or, without that table, a script ``capture`` in its ``package.json`` (the Dashboard's ``npm run capture``).
The command is started in the suite's folder with ``--row NIGHTLY --out <folder>``. It leaves sheets and
manifest there and the full pictures in the evidence store, in the form ``evidence.py`` describes, and
exits 0, 1 (a machine saw a fault; the pictures are there all the same) or 2 (nothing could be drawn).
It draws generated or fixture data: it never opens the operator's library, account or photos.

- A suite whose gate did not run, for a changed tree or a moved commit, is not drawn. Neither is a commit
  whose pictures were looked at on an earlier night: they would be the same.
- What the manifest lists as a machine's findings is a red of the step ``capture`` and is compared with
  the night before like any other red.
- The agent gets the set in parts of at most ``PART`` pictures, a page's together, one session after the
  other; with each the page contracts and the known findings: those of earlier nights that were still
  seen the last time, and those of the parts before.
- Its new findings stand in the night's folder as ``findings/<suite>.md``, each file the ``Findings:`` block of a
  batch's report (``run-batch`` §6), for whoever puts those lines on the suite's page. The nightly itself commits
  nothing.

Kept in ``.tmp/orchestrator/nightly/``: ``pictures.json`` (per suite the commit last looked at, its known
findings) and in the night's folder ``pictures/<suite>/`` (the command's output, the set, the agent's report).
"""

from __future__ import annotations

import contextlib
import json
import re
import shutil
import subprocess
import sys
import tomllib
import uuid
from collections.abc import Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import evidence
import machine_lock
import suites
from drive import (
    MACHINE_WAIT_S,
    MIN_VERSION,
    DriveError,
    changed_paths,
    child_environment,
    claude_version,
    end_tree,
    find_claude,
    parse_result,
    write_settings,
)

try:
    import findings as forms  # the form's own module, from step SUP-4 on
except ImportError:
    import drive as forms

STEP = "capture"
ROW = "NIGHTLY"
AGENT = "gui-reviewer"
CAPTURE_S = 3600.0
REVIEW_S = 3600.0
REVIEW_TURNS = 150
PART = 40  # pictures a session: each is opened in full, and a client has about two hundred
PLATFORMS = {"PyApp": "desktop", "Dashboard": "web", "AndroidApp": "android"}  # whose page contracts it draws
PROMPT = """\
Look at one capture set of the nightly.

Suite: {suite}
Key of your finding ids: {key}
The set, sheets and manifest: {folder}
The full pictures: {store}
The page contracts: {contracts}

Number your findings from {first}. Judge these pictures of the set, and no other; each gets its line:
{pictures}

Findings already known. One you see gets no new id: name the known one in the picture's line.
{known}
"""


def settings(repo: Path) -> dict[str, Any]:
    """The suite's capture command, ready to start, with its locks; empty when it has none."""
    path = repo / "scripts" / "gate.toml"
    gate = tomllib.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    found = dict(gate.get("capture", {}))
    if found:
        words: list[str] = []
        for word in found["command"]:
            words += gate.get("python", [sys.executable]) if word == "{python}" else [word.replace("{root}", str(repo))]
        return found | {"command": words}
    package = repo / "package.json"
    if package.is_file() and "capture" in json.loads(package.read_text(encoding="utf-8")).get("scripts", {}):
        return {"command": [shutil.which("npm") or "npm.cmd", "run", "--silent", "capture", "--"]}
    return {}


def run_command(command: Sequence[str], cwd: Path, env: Mapping[str, str], log: Path, seconds: float) -> int | None:
    """The exit code; None when it was ended at its limit, with everything it had started."""
    with log.open("wb") as out:
        process = subprocess.Popen(
            command, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT
        )
        try:
            return process.wait(seconds)
        except subprocess.TimeoutExpired:
            end_tree(process.pid)
            process.wait(60)
            return None


def last_said(log: Path) -> str:
    said = log.read_text(encoding="utf-8", errors="replace").strip().splitlines()
    return said[-1].strip()[:200] if said else "no output"


def draw(driver: Any, run: Any, capture: Mapping[str, Any], folder: Path, values: Mapping[str, str]) -> Path | None:
    """One suite's pictures; the folder of its set. Its reds and its gaps go into ``run``."""
    repo = driver.cfg.repo(run.suite)
    folder.mkdir(parents=True)
    log, out = folder / "capture.txt", folder / "set"
    env = child_environment()
    if evidence.VARIABLE not in env:
        driver.log(
            f"nightly: no evidence store ({evidence.FOLDER} or {evidence.VARIABLE}); the pictures stay in scratch"
        )
    if "STACK" in capture.get("locks", []):  # else the test user's password stays away from it
        env |= values
    heavy = "EMULATOR" in capture.get("locks", [])
    who = f"PlantLibrary nightly: pictures {run.suite}"
    machine = (
        machine_lock.held(machine_lock.HEAVY, who, MACHINE_WAIT_S, driver.log) if heavy else contextlib.nullcontext()
    )
    driver.log(f"nightly: {run.suite} draws its pages")
    with machine:
        seconds = float(capture.get("timeout", CAPTURE_S))
        code = run_command([*capture["command"], "--row", ROW, "--out", str(out)], repo, env, log, seconds)
    if changed := changed_paths(repo):
        run.skipped[STEP] = f"it changed the suite's tree, first {changed[0]}: a capture writes under .tmp/ only"
        return None
    found = sorted(out.rglob("manifest.json"))
    if code not in (0, 1) or len(found) != 1:
        ended = "it ran past its limit" if code is None else f"it exited {code} with {len(found)} manifest(s)"
        run.skipped[STEP] = f"{ended}: {last_said(log)}"
        return None
    entries = json.loads(found[0].read_text(encoding="utf-8")).get("files", [])
    seen = {entry["file"]: "; ".join(map(str, entry["findings"])) for entry in entries if entry.get("findings")}
    if code and not seen:
        seen = {"": last_said(log)}
    run.judged.add(STEP)
    run.reds.update({f"{run.suite} {STEP} {name}".strip(): why[:300] for name, why in seen.items()})
    return found[0].parent


def parts_of(manifest: Mapping[str, Any]) -> list[list[str]]:
    """The set's pictures in parts of at most ``PART``, a page's in one part where it fits."""
    pages: dict[str, list[str]] = {}
    for entry in manifest.get("files", []):
        if Path(entry["file"]).suffix.lower() in evidence.PICTURES:
            pages.setdefault(str(entry.get("page")), []).append(entry["file"])
    parts: list[list[str]] = [[]]
    for page in pages.values():
        for piece in (page[n : n + PART] for n in range(0, len(page), PART)):
            if parts[-1] and len(parts[-1]) + len(piece) > PART:
                parts.append([])
            parts[-1] += piece
    return parts


def look(driver: Any, suite: str, key: str, folder: Path, known: Sequence[str]) -> dict[str, Any]:
    """The whole set looked at, part after part. A part that fails ends it: what was not looked at is
    ``silent``. Raises ``DriveError`` when already the first one fails."""
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    whole: dict[str, Any] = {"new": [], "cited": set(), "silent": [], "pictures": 0, "wrong": [], "usd": 0.0}
    parts = parts_of(manifest)
    for number, names in enumerate(parts):
        try:
            said = ask(driver, suite, key, folder, manifest.get("store"), names, [*known, *whole["new"]], number)
        except DriveError as error:
            if not number:
                raise
            driver.log(f"nightly: pictures of {suite}, part {number + 1} of {len(parts)}: {error}")
            whole["silent"] += [name for part in parts[number:] for name in part]
            break
        for name in ("new", "silent", "pictures", "wrong", "usd"):
            whole[name] += said[name]
        whole["cited"] |= said["cited"]
    return whole


def ask(
    driver: Any,
    suite: str,
    key: str,
    folder: Path,
    store: str | None,
    names: Sequence[str],
    known: Sequence[str],
    part: int,
) -> dict[str, Any]:
    """The agent's report about one part; raises ``DriveError`` when there is none to use."""
    cfg = driver.cfg
    command = cfg.claude_command or find_claude()
    version = claude_version(command)
    if version is None or version < MIN_VERSION:
        raise DriveError(f"{command[0]} is version {version}, too old for the model")
    store = store or folder.as_posix()
    contracts = cfg.repo(suite) / "design" / "contracts" / "pages" / PLATFORMS.get(suite, "")
    prompt = PROMPT.format(
        suite=suite,
        key=key,
        folder=folder.as_posix(),
        store=store,
        contracts=contracts.as_posix(),
        first=f"{part * 100 + 1:02}",
        pictures="\n".join(names),
        known="\n".join(known) or "none",
    )
    arguments = [
        *["-p", "--session-id", str(uuid.uuid4()), "-n", f"{ROW}-{suite}"],
        *["--agent", AGENT, "--tools", "Read,Glob,Grep"],
        *["--model", suites.MODELS["opus"], "--effort", "high"],
        *["--permission-mode", "auto", "--max-turns", str(REVIEW_TURNS), "--output-format", "json"],
        *["--add-dir", store, "--settings", str(cfg.scratch / "settings.driver.json")],
        *["--strict-mcp-config", "--mcp-config", str(cfg.scratch / "mcp-empty.json")],
    ]
    try:
        done = subprocess.run(
            [*command, *arguments],
            cwd=cfg.root,  # the agent's home
            env=child_environment(),
            input=prompt.encode("utf-8"),
            capture_output=True,
            timeout=REVIEW_S,
        )
    except subprocess.TimeoutExpired:
        raise DriveError(f"the reviewer ran past {REVIEW_S / 60:.0f} min") from None
    result = parse_result(done.stdout.decode("utf-8", errors="replace"))
    report = str(result.get("result") or "")
    (folder.parent / f"review-{part + 1}.json").write_text(json.dumps(result, indent=1), encoding="utf-8")
    (folder.parent / f"review-{part + 1}.md").write_text(report + "\n", encoding="utf-8")
    if done.returncode or result.get("is_error") or result.get("subtype") != "success":
        said = report or done.stderr.decode("utf-8", errors="replace") or "no result"
        raise DriveError(f"the reviewer ended as {result.get('subtype')}, exit {done.returncode}: {said.strip()[:200]}")
    return read_report(report, key, names) | {"usd": float(result.get("total_cost_usd") or 0)}


def read_report(report: str, key: str, names: Sequence[str]) -> dict[str, Any]:
    """``new``, the lines of its findings; ``cited``, every id a picture's line names; ``silent``, the
    pictures without a line; ``wrong``, findings that have not the form."""
    rows = [row.strip().strip("`") for row in report.splitlines()]
    pictures = {row.split(" | ")[0]: row for row in rows if " | " in row and not row.startswith("F-")}
    new = [row for row in rows if forms.FINDING.fullmatch(row) and row.startswith(f"F-{key}-")]
    silent = [name for name in names if name not in pictures]
    return {
        "new": new,
        "cited": set(re.findall(r"F-[A-Z0-9]+-B[0-9.]+-\d{2,}", " ".join(pictures.values()))),
        "silent": silent,
        "pictures": len(names) - len(silent),
        "wrong": forms.bad_findings(report, key),
    }


def render(driver: Any, nights: Sequence[Any], home: Path, night: Path, values: Mapping[str, str], stack: str) -> str:
    """Draw and look; one line for the night's summary, empty when no suite has a capture command."""
    page = home / "pictures.json"
    memory: dict[str, Any] = json.loads(page.read_text(encoding="utf-8")) if page.is_file() else {}
    parts: dict[str, str] = {}
    sets: dict[str, Path] = {}
    for run in nights:
        try:
            capture = settings(driver.cfg.repo(run.suite))
            if not capture or run.why:
                continue
            if memory.get(run.suite, {}).get("commit") == run.pin:
                parts[run.suite] = "as on an earlier night"
                continue
            if stack and "STACK" in capture.get("locks", []):
                run.skipped[STEP] = stack
                continue
            if folder := draw(driver, run, capture, night / "pictures" / run.suite, values):
                sets[run.suite] = folder
        except (DriveError, OSError, ValueError, KeyError, TypeError) as error:
            run.skipped[STEP] = f"{type(error).__name__}: {error}"[:200]
    if sets:
        write_settings(driver.cfg)
        (driver.cfg.scratch / "mcp-empty.json").write_text('{"mcpServers": {}}\n', encoding="utf-8")
    # one key for the night; a second night of the same day gets a number behind it, as a repeated batch does
    date, again = night.name[:10], len([p for p in home.glob(f"{night.name[:10]}_*") if p.name < night.name])
    key = f"NIGHT-B{date.replace('-', '')}{f'.{again + 1}' if again else ''}"
    pins = {run.suite: run.pin for run in nights}
    with ThreadPoolExecutor(max_workers=3) as pool:
        asked = {
            suite: pool.submit(look, driver, suite, key, folder, memory.get(suite, {}).get("findings", []))
            for suite, folder in sets.items()
        }
    found = night / "findings"
    for suite, answer in asked.items():
        try:
            said = answer.result()
        except (DriveError, OSError, ValueError, KeyError, TypeError) as error:
            driver.log(f"nightly: the pictures of {suite} were drawn, not looked at: {error}")
            parts[suite] = "drawn, NOT looked at"
            continue
        gaps = [f"{len(said['silent'])} without a verdict"] if said["silent"] else []
        gaps += [f"{len(said['wrong'])} finding(s) without the form"] if said["wrong"] else []
        parts[suite] = ", ".join([f"{said['pictures']} looked at", f"{len(said['new'])} new finding(s)", *gaps])
        driver.log(f"nightly: pictures of {suite}: {parts[suite]}, {said['usd']:.2f} USD")
        if said["new"]:
            found.mkdir(exist_ok=True)
            (found / f"{suite}.md").write_text("\n".join(["Findings:", *said["new"], ""]), encoding="utf-8")
        # one that no picture showed any more is gone; a set with a gap says nothing about it, and is
        # looked at again the next night
        before = memory.get(suite, {}).get("findings", [])
        old = [row for row in before if gaps or row.split(" | ")[0] in said["cited"]]
        memory[suite] = {"commit": "" if gaps else pins[suite], "findings": [*old, *said["new"]]}
    if sets:
        page.write_text(json.dumps(memory, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    where = f"; the findings: {night.name}/findings/" if found.is_dir() else ""
    return f"Pictures: {'; '.join(f'{suite} {said}' for suite, said in parts.items())}{where}" if parts else ""
