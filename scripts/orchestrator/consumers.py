"""A contract commit and the suites that read it (master audit HA-08).

The PyApp, the Dashboard and the AndroidApp read ``PlantLibrary_SharedContracts`` beside them, not a
version of it. Its own gate cannot see that a client no longer builds. So before the driver pushes a
step that changed the bundle, ``check`` puts each consumer, at the commit the superproject records, into a
clean checkout beside the new contracts and runs what of it touches them: ``consumers/<Suite>.toml``, in
the form of a gate's settings, given to the clone's gate with ``--settings``. None of the suite's own steps
runs, and nothing in the clone is changed: a test of the suite finds the ``scripts/gate.toml`` it committed.

A red is tried once more with the contracts as they were before the step: what was red there too is
not the step's, and is said, not held against it.

A trial after a red repeats no green (2026-12-31). ``Greens`` keeps each suite's last green with the new
contracts: their commit, the suite's, and the checks (the bytes of its file and the gate's code). While all
three are the same, the suite is proven and does not run; the output names the run. A red takes the suite's
green away, so that it runs again whatever the commits are. The contracts as they were before are always run:
a red that comes from the machine shows only there.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import os
import re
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
    proven: dict[str, str] = field(default_factory=dict)  # suite -> the output of the run that its green is from


def read_by_others(paths: Sequence[str]) -> bool:
    return any(not any(PurePosixPath(path).full_match(pattern) for pattern in NOT_READ) for path in paths)


def names() -> list[str]:
    return sorted(path.stem for path in CHECKS.glob("*.toml"))


def checks(name: str, gate: str) -> str:
    """What says that a suite's checks are the same: its file here, and the code of the ``gate`` that runs it."""
    return hashlib.sha256((CHECKS / f"{name}.toml").read_bytes() + gate.encode()).hexdigest()


class Greens:
    """The last green of each suite, in one file; one that cannot be read holds none."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self.of: dict[str, dict[str, str]] = {}
        with contextlib.suppress(OSError, ValueError, TypeError):
            found = json.loads(path.read_text(encoding="utf-8"))
            self.of = {name: green for name, green in dict(found).items() if isinstance(green, dict)}

    def run(self, name: str, key: Mapping[str, str]) -> str:
        """The output of the run in which ``name`` was green for this ``key``; "" when there is none."""
        green = self.of.get(name, {})
        return green.get("run", "") if {**key, "run": green.get("run")} == green else ""

    def note(self, name: str, key: Mapping[str, str], run: str) -> None:
        """``name`` was green in ``run``, or, with no ``run``, red."""
        self.of.pop(name, None)
        if run:
            self.of[name] = {**key, "run": run}
        fresh = self.path.with_suffix(".new")
        fresh.write_text(json.dumps(self.of, indent=2) + "\n", encoding="utf-8")
        os.replace(fresh, self.path)


def check(
    root: Path,
    new: str,
    old: str,
    commits: Mapping[str, str],
    env: Mapping[str, str],
    out: Path,
    red_tests: Callable[[Mapping[str, Any], Path], Mapping[str, str]],
    greens: Greens,
) -> Outcome:
    """Try the contracts at ``new`` with each consumer of ``commits`` (suite -> commit); ``old`` is the
    commit before the step. ``out``: the stem of the files that are written."""
    folders = {name: f"PlantLibrary_{name}" for name in (*commits, CONTRACTS)}
    gate = clean_checkout.commit_of(root, "HEAD:scripts/gate")
    keys = {name: {"contracts": new, "suite": sha, "checks": checks(name, gate)} for name, sha in commits.items()}
    proven = {name: run for name, key in keys.items() if (run := greens.run(name, key))}
    texts = {
        name: f"{name} at {commits[name][:7]}, contracts after the step:\n"
        f"GREEN in {run}, with the same contracts, commit and checks: not run again\n"
        for name, run in proven.items()
    }
    if proven.keys() == commits.keys():
        return Outcome("\n".join(texts[name] for name in sorted(texts)), proven=proven)
    place = clean_checkout.checkout(root, "contracts", {folders[n]: sha for n, sha in {**commits, CONTRACTS: new}.items()})
    outcome = Outcome(proven=proven)

    def one(name: str, when: str) -> tuple[str, set[str]]:
        repo = place / folders[name]
        clean_checkout.prepare(repo, Path(f"{out}.{name}.install.txt"))
        said = Path(f"{out}.{name}.{when}.txt")
        needs = {**env, **clean_checkout.environment(root / folders[name])}
        code = clean_checkout.run_gate(repo, needs, said, CHECKS / f"{name}.toml")
        text = f"{name} at {commits[name][:7]}, contracts {when} the step:\n{said.read_text('utf-8', 'replace').strip()}\n"
        if code not in (0, 1):
            raise clean_checkout.CannotCheckOut(f"the check of {name} exited {code}: {text.splitlines()[-1][:300]}")
        if when == "after":
            greens.note(name, keys[name], said.name if code == 0 else "")
        if code == 0:
            return text, set()
        steps = json.loads((repo / ".tmp" / "gate" / "record.json").read_text(encoding="utf-8"))["steps"]
        reds = {f"{s['name']} {test}".strip() for s in steps if s["state"] == "red" for test in red_tests(s, repo)}
        return text, reds or {"the gate"}

    def each(suites: Sequence[str], when: str) -> dict[str, tuple[str, set[str]]]:
        # one after the other: Gradle, vitest and pytest at once took the rest of 32 GB (2026-12-25)
        return {name: one(name, when) for name in suites}

    try:
        found = each(sorted(commits.keys() - proven.keys()), "after")
        texts |= {name: text for name, (text, _) in found.items()}
        outcome.text = "\n".join(texts[name] for name in sorted(texts))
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
