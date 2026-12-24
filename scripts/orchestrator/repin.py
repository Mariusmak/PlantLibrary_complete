"""The version-only re-pin: a client takes a new design version without a session.

``apply`` syncs the client's ``design/`` copy to the design version at SharedContracts' ``HEAD``,
re-emits the generated files with the Kit the pin names, and moves the pin and the client-local
``CONFIGURATION.md``. It refuses, before it writes anything, when the version step changes more
than a version for this client: a core file, a component, a pattern, an asset, the Gallery, a
stack mapping, or a page contract of the client's own platform. Such a step is a batch.

It runs no gate and commits nothing; ``drive.py`` does both. The Kit is read, never written: its
ref is exported into the driver's scratch.
"""

from __future__ import annotations

import datetime as dt
import io
import json
import re
import shutil
import subprocess
import tarfile
from dataclasses import dataclass
from pathlib import Path

PIN = "design/conformance/CONSUMED_DESIGN.md"
CONFIGURATION = "design/CONFIGURATION.md"
PLATFORM = {"qt-qss": "desktop", "compose": "android", "web-css": "web", "web-ts": "web"}
SOURCE_ROWS = ("Configuration source", "Canonical source", "Canonical Configuration")
KIT_PARTS = ("anchoring-kit", "gallery", "tools", "template")  # what the emitters import from


class RepinError(Exception):
    """The re-pin is not possible as a version-only step, or a file is not as expected."""


@dataclass(frozen=True)
class Plan:
    old_sha: str
    new_sha: str
    old_version: str
    new_version: str
    kit: Path
    kit_ref: str
    stacks: tuple[str, ...]
    write: tuple[str, ...]  # blobs copied from SharedContracts
    remove: tuple[str, ...]


def _git(repo: Path, *args: str) -> bytes:
    done = subprocess.run(
        ["git", "--no-optional-locks", "-c", "core.autocrlf=false", *args],
        cwd=repo,
        capture_output=True,
        stdin=subprocess.DEVNULL,
        check=False,
    )
    if done.returncode:
        raise RepinError(f"git {args[0]} in {repo.name}: {done.stderr.decode(errors='replace').strip()}")
    return done.stdout


def field(text: str, name: str) -> str:
    found = re.search(rf"^\|\s*{re.escape(name)}\s*\|(.*)\|\s*$", text, re.M)
    if not found:
        raise RepinError(f"no row '{name}'")
    return found[1].strip()


def _set_field(text: str, name: str, value: str) -> str:
    row = re.compile(rf"^(\|\s*{re.escape(name)}\s*\|).*\|[ \t]*(?=\r?$)", re.M)
    return row.sub(lambda m: f"{m[1]} {value} |", text, count=1)


def _version(cell: str) -> str:
    found = re.search(r"`(\d+\.\d+\.\d+)`", cell)
    if not found:
        raise RepinError(f"no design version in {cell[:60]!r}")
    return found[1]


def design_version(pin: str) -> str:
    """The version that a client's pin file names."""
    return _version(field(pin, "Design version"))


def _read(path: Path) -> str:
    with path.open(encoding="utf-8", newline="") as f:
        return f.read()


def _write(path: Path, text: str) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        f.write(text)


def plan(suite: Path, contracts: Path, version: str) -> Plan:
    pin = _read(suite / PIN)
    source = next((name for name in SOURCE_ROWS if re.search(rf"^\|\s*{name}\s*\|", pin, re.M)), None)
    if source is None:
        raise RepinError(f"{PIN} names no source row ({', '.join(SOURCE_ROWS)})")
    found = re.search(r"`([0-9a-f]{7,40})`", field(pin, source))
    if not found:
        raise RepinError(f"{PIN}, {source}: no commit")
    old_sha, old_version = found[1], design_version(pin)
    new_sha = _git(contracts, "log", "-1", "--format=%h", "--abbrev=7", "--", "design").decode().strip()
    canonical = _git(contracts, "cat-file", "blob", f"{new_sha}:{CONFIGURATION}").decode("utf-8")
    new_version = _version(field(canonical, "Design version"))
    if new_version != version:
        raise RepinError(f"SharedContracts has design {new_version}, the queue line asks for {version}")
    if new_version == old_version:
        raise RepinError(f"the pin is at {old_version} already")
    stacks = tuple(sorted(p.name for p in (suite / "design/stacks").iterdir() if p.is_dir()))
    own = {PLATFORM[stack] for stack in stacks if stack in PLATFORM}
    if not own:
        raise RepinError(f"no platform known for the stacks {', '.join(stacks) or 'none'}")

    write, remove, more = [], [], []
    delta = _git(contracts, "diff", "--name-status", "--no-renames", old_sha, new_sha, "--", "design")
    for row in delta.decode("utf-8").splitlines():
        status, path = row.split("\t", 1)
        part = path.removeprefix("design/")
        if part == "CONFIGURATION.md" or part.startswith("conformance/"):
            continue  # each client's own
        stack = re.match(r"stacks/([^/]+)/", part)
        page = re.match(r"contracts/pages/([^/]+)/", part)
        if stack and stack[1] not in stacks:
            continue
        if page and page[1] not in own:
            if not (suite / "design/contracts/pages" / page[1]).is_dir():
                continue  # this client does not carry that platform's pages
        elif part != "DESIGN_VERSION.md" and not part.startswith("decisions/"):
            more.append(path)
            continue
        (remove if status == "D" else write).append(path)
    if more:
        raise RepinError(
            f"design {old_version} to {new_version} is not version-only for this client: it changes "
            f"{', '.join(more[:4])}{' ...' if len(more) > 4 else ''}; plan a batch"
        )
    kit = (suite / field(pin, "Kit path").strip("`")).resolve()
    kit_ref = field(pin, "Kit ref").strip("`")
    return Plan(
        old_sha, new_sha, old_version, new_version, kit, kit_ref, stacks, tuple(write), tuple(remove)
    )


def export_kit(p: Plan, into: Path) -> Path:
    """The Kit at the pin's ref, exported once as the repository's own bytes."""
    target = into / re.sub(r"[^\w.-]", "_", p.kit_ref)
    if not (target / "anchoring-kit" / "emitters").is_dir():
        if not p.kit.is_dir():
            raise RepinError(f"no Kit at {p.kit}")
        archive = _git(p.kit, "archive", "--format=tar", p.kit_ref, *KIT_PARTS)
        _packages(p.kit, target, json.loads(_git(p.kit, "show", f"{p.kit_ref}:package.json")))
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(target, filter="data")
    return target


def _packages(kit: Path, target: Path, manifest: dict[str, dict[str, str]]) -> None:
    """The npm packages the exported tools import, copied from the Kit checkout's own install."""
    wanted = dict(manifest.get("dependencies", {}))
    seen: set[str] = set()
    while wanted:
        name, version = wanted.popitem()
        source = kit / "node_modules" / name
        if name in seen:
            continue
        seen.add(name)
        if not (source / "package.json").is_file():
            raise RepinError(f"the Kit's node_modules has no {name}: npm install there")
        found = json.loads((source / "package.json").read_text(encoding="utf-8"))
        if version[:1].isdigit() and found["version"] != version:
            raise RepinError(f"the Kit's node_modules has {name} {found['version']}, not {version}")
        shutil.copytree(source, target / "node_modules" / name, dirs_exist_ok=True)
        wanted.update(found.get("dependencies", {}))


def advance(text: str, p: Plan, ident: str, today: str) -> tuple[str, int]:
    """Put the new commit before the old one wherever the text says "at ``<old>`` (<version> ...;"."""
    head = re.compile(rf"(`?){p.old_sha}\1 \(([^;()]*?{re.escape(p.old_version)}[^;(]*)(;|\))")

    def new(found: re.Match[str]) -> str:
        tick, said, end = found.groups()
        now = re.sub(r"\d{4}-\d\d-\d\d", today, said.replace(p.old_version, p.new_version))
        before = f"before it {tick}{p.old_sha}{tick}, {tick}{p.old_version}{tick}"
        return f"{tick}{p.new_sha}{tick} ({now}; {ident}, version only, by the driver; {before}{end}"

    return head.subn(new, text)


def move_pin(text: str, p: Plan, ident: str, today: str) -> str:
    source = next(name for name in SOURCE_ROWS if re.search(rf"^\|\s*{name}\s*\|", text, re.M))
    value, moved = advance(field(text, source), p, ident, today)
    if not moved:
        value = (
            f"`PlantLibrary_SharedContracts/design/` at commit `{p.new_sha}` (`{p.new_version}`; "
            f"{ident}, version only, by the driver); before it: {field(text, source)}"
        )
    text = _set_field(text, source, value)
    text = _set_field(text, "Design version", f"`{p.new_version}`")
    last = field(text, "Last upgrade task").split("; before it ")[0]
    task = f"`{ident}` (design {p.old_version} → {p.new_version}, version only, by the driver, Kit unchanged)"
    text = _set_field(text, "Last upgrade task", f"{task}; before it {last}")
    return _set_field(text, "Pinned on", f"`{today}`")


def move_configuration(text: str, canonical: str, p: Plan, ident: str, today: str) -> str:
    """The rows that follow the canonical file, and this client's own words on what it is synced to."""
    text = _set_field(text, "Design version", field(canonical, "Design version"))
    text = _set_field(text, "`decisions/`", field(canonical, "`decisions/`"))
    text = text.replace(f"This client pins `{p.old_version}`", f"This client pins `{p.new_version}`")
    return advance(text, p, ident, today)[0]


def apply(suite: Path, contracts: Path, version: str, ident: str, scratch: Path) -> Plan:
    p = plan(suite, contracts, version)
    kit = export_kit(p, scratch / "kit")
    today = dt.date.today().isoformat()
    pin = move_pin(_read(suite / PIN), p, ident, today)
    canonical = _git(contracts, "cat-file", "blob", f"{p.new_sha}:{CONFIGURATION}").decode("utf-8")
    configuration = move_configuration(_read(suite / CONFIGURATION), canonical, p, ident, today)
    for path in p.write:
        target = suite / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(_git(contracts, "cat-file", "blob", f"{p.new_sha}:{path}"))
    for path in p.remove:
        (suite / path).unlink(missing_ok=True)
    _write(suite / PIN, pin)
    _write(suite / CONFIGURATION, configuration)
    emitters = kit / "anchoring-kit" / "emitters"
    commands = [["emit-stack.mjs", "--config", "design", "--stacks", ",".join(p.stacks)]]
    if (suite / "DESIGN.md").is_file():
        commands.append(["emit-impeccable.mjs", "--config", "design"])
    for name, *args in commands:
        done = subprocess.run(
            ["node", str(emitters / name), *args],
            cwd=suite,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            stdin=subprocess.DEVNULL,
            check=False,
        )
        if done.returncode:
            said = [row for row in (done.stderr + done.stdout).splitlines() if row.strip()]
            why = next((row for row in said if "rror" in row), said[-1] if said else "no output")
            raise RepinError(f"{name} exited {done.returncode}: {why.strip()[:300]}")
    return p
