"""A contract commit and the suites that read it (master audit HA-08).

The PyApp, the Dashboard and the AndroidApp read ``PlantLibrary_SharedContracts`` beside them, not a
version of it. Its own gate cannot see that a client no longer builds. So before the driver pushes a
step that changed the bundle, ``check`` puts each consumer, at the commit the superproject records, into a
clean checkout beside the new contracts and runs what of it touches them: ``consumers/<Suite>.toml``, in
the form of a gate's settings. They stand in for the steps of the clone's ``scripts/gate.toml``; its tables
that are no step stay (``settings``), for a test of the suite may read them. The suite itself is not changed.

A red is tried once more with the contracts as they were before the step: what was red there too is
not the step's, and is said, not held against it.
"""

from __future__ import annotations

import json
import re
import tomllib
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Any

import clean_checkout

CONTRACTS = "SharedContracts"
CHECKS = Path(__file__).resolve().parent / "consumers"
# No consumer reads these beside it: a client has its own synced copy of design/.
NOT_READ = ("implementation/**", "hygiene/**", "design/**", "scripts/**", "tests/**", "**/*.md")
BREAKS = re.compile(r"\[breaks (\w+)\]")  # in a decision file of the step: this consumer follows in a batch


@dataclass
class Outcome:
    text: str = ""  # each gate's output
    reds: dict[str, list[str]] = field(default_factory=dict)  # suite -> what the step turned red
    before: dict[str, list[str]] = field(default_factory=dict)  # suite -> what was red without the step too


def read_by_others(paths: Sequence[str]) -> bool:
    return any(not any(PurePosixPath(path).full_match(pattern) for pattern in NOT_READ) for path in paths)


def names() -> list[str]:
    return sorted(path.stem for path in CHECKS.glob("*.toml"))


def in_toml(value: Any) -> str:
    """A value of a settings file on one line."""
    if isinstance(value, dict):
        return "{" + ", ".join(f"{json.dumps(key)} = {in_toml(one)}" for key, one in value.items()) + "}"
    if isinstance(value, list):
        return "[" + ", ".join(map(in_toml, value)) + "]"
    return json.dumps(value, ensure_ascii=False) if isinstance(value, str | bool) else str(value)


def settings(checks: Path, own: Path) -> str:
    """The checks, and before them each table of the suite's ``own`` settings that is no step, as ``[capture]``."""
    text = checks.read_text(encoding="utf-8")
    has = tomllib.loads(own.read_text(encoding="utf-8")) if own.is_file() else {}
    keeps = {name: table for name, table in has.items() if isinstance(table, dict) and name not in tomllib.loads(text)}
    return "".join(f"{json.dumps(name)} = {in_toml(table)}\n" for name, table in keeps.items()) + text


def check(
    root: Path,
    new: str,
    old: str,
    commits: Mapping[str, str],
    env: Mapping[str, str],
    out: Path,
    red_tests: Callable[[Mapping[str, Any], Path], Mapping[str, str]],
) -> Outcome:
    """Try the contracts at ``new`` with each consumer of ``commits`` (suite -> commit); ``old`` is the
    commit before the step. ``out``: the stem of the files that are written."""
    folders = {name: f"PlantLibrary_{name}" for name in (*commits, CONTRACTS)}
    place = clean_checkout.checkout(root, "contracts", {folders[n]: sha for n, sha in {**commits, CONTRACTS: new}.items()})
    outcome = Outcome()

    def one(name: str, when: str) -> tuple[str, set[str]]:
        repo = place / folders[name]
        own = repo / "scripts" / "gate.toml"
        own.write_text(settings(CHECKS / f"{name}.toml", own), encoding="utf-8")
        clean_checkout.prepare(repo, Path(f"{out}.{name}.install.txt"))
        said = Path(f"{out}.{name}.{when}.txt")
        code = clean_checkout.run_gate(repo, {**env, **clean_checkout.environment(root / folders[name])}, said)
        text = f"{name} at {commits[name][:7]}, contracts {when} the step:\n{said.read_text('utf-8', 'replace').strip()}\n"
        if code not in (0, 1):
            raise clean_checkout.CannotCheckOut(f"the check of {name} exited {code}: {text.splitlines()[-1][:300]}")
        if code == 0:
            return text, set()
        steps = json.loads((repo / ".tmp" / "gate" / "record.json").read_text(encoding="utf-8"))["steps"]
        reds = {f"{s['name']} {test}".strip() for s in steps if s["state"] == "red" for test in red_tests(s, repo)}
        return text, reds or {"the gate"}

    def each(suites: Sequence[str], when: str) -> dict[str, tuple[str, set[str]]]:
        # one after the other: Gradle, vitest and pytest at once took the rest of 32 GB (2026-12-25)
        return {name: one(name, when) for name in suites}

    try:
        found = each(sorted(commits), "after")
        outcome.text = "\n".join(text for text, _ in found.values())
        if red := {name: tests for name, (_, tests) in found.items() if tests}:
            clean_checkout.move(place / folders[CONTRACTS], old)
            was = each(sorted(red), "before")
            for name, tests in red.items():
                if new_reds := sorted(tests - was[name][1]):
                    outcome.reds[name] = new_reds
                if old_reds := sorted(tests & was[name][1]):
                    outcome.before[name] = old_reds
    finally:
        clean_checkout.remove(place)
    return outcome


def accepted(repo: Path, paths: Sequence[str]) -> dict[str, str]:
    """Consumer -> the decision file of the step that says it breaks and follows."""
    found: dict[str, str] = {}
    for path in paths:
        if "/decisions/" in path and path.endswith(".md") and (repo / path).is_file():
            found |= dict.fromkeys(BREAKS.findall((repo / path).read_text(encoding="utf-8")), path)
    return found
