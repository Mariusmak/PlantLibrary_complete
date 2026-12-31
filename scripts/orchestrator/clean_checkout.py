"""A throwaway checkout of the superproject and its suites, each at a commit that is named: what a fresh
clone would hold, and nothing that only this machine's working trees have.

``checkout`` makes ``.tmp/clean/<name>/s`` with the suites in their places, so that each finds its siblings
beside it, and beside ``s`` the kits that the suites' checks look for there. The clones share the objects of the repositories they come from and are of no use without
them; no repository here is written. ``prepare`` installs what a lock file names, ``environment`` says
where the Android SDK is, ``run_gate`` starts the clone's own gate. ``remove`` takes a checkout away; what a
program still holds open stays until the next one is made.

Used by ``consumers.py`` (a contract commit before its push) and ``nightly_watch.py`` (a clean build).
"""

from __future__ import annotations

import contextlib
import os
import re
import shutil
import stat
import subprocess
import sys
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any

FOLDER = ".tmp/clean"
SUPER = "s"  # short: a Gradle build goes deep
KITS = ("Design_Template_Kit", "Orchestrator_System")  # beside the superproject; read, never written
INSTALL_S = 900


class CannotCheckOut(Exception):
    """No verdict: a clone or an installation did not work."""


def _git(folder: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", *args], cwd=folder, capture_output=True, stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace"
    )
    if done.returncode:
        said = done.stderr.strip().splitlines()
        raise CannotCheckOut(f"git {args[0]} in {folder.name}: {said[-1] if said else done.returncode}")
    return done.stdout.strip()


def commit_of(repo: Path, name: str) -> str:
    """The object behind ``name``: a commit, or as ``HEAD:<folder>`` a folder as it is committed."""
    return _git(repo, "rev-parse", "--verify", name)


def _clone(source: Path, target: Path, commit: str) -> None:
    """``source`` at ``commit``, on the branch that is checked out there."""
    _git(source, "--no-optional-locks", "clone", "-q", "--shared", "--no-checkout", str(source), str(target))
    _git(target, "update-ref", "HEAD", commit)
    _git(target, "read-tree", "-m", "-u", "HEAD")


def move(repo: Path, commit: str) -> None:
    """A clone goes to another commit; what git ignores there stays."""
    _git(repo, "read-tree", "-m", "-u", "HEAD", commit)
    _git(repo, "update-ref", "HEAD", commit)


def checkout(root: Path, name: str, commits: Mapping[str, str], kits: bool = False) -> Path:
    """The superproject at its ``HEAD`` and the suites of ``commits``: folder name -> commit. Returns the
    superproject's folder. ``kits``: with the kits that this machine has, at their ``HEAD``."""
    home = root / FOLDER
    home.mkdir(parents=True, exist_ok=True)
    for old in home.glob(f"{name}*"):
        remove(old / SUPER)
    place = next(p for n in range(100) if not (p := home / (f"{name}{n}" if n else name)).exists()) / SUPER
    place.parent.mkdir()
    for kit in KITS if kits else ():
        if (source := root.parent / kit / ".git").exists():
            _clone(source.parent, place.parent / kit, _git(source.parent, "rev-parse", "HEAD"))
    _clone(root, place, _git(root, "rev-parse", "HEAD"))
    for folder, commit in commits.items():
        _clone(root / folder, place / folder, commit)
    return place


def remove(place: Path) -> bool:
    """Take one checkout away, by the folder that ``checkout`` returned. False: something of it is still held open."""
    if place.name != SUPER or [p.name for p in place.parents[1:3]] != ["clean", ".tmp"]:
        raise CannotCheckOut(f"{place} is no checkout of this module")
    place = place.parent

    def writable(act: Callable[[str], Any], path: str, _: BaseException) -> None:
        with contextlib.suppress(OSError):  # git's objects are read-only
            os.chmod(path, stat.S_IWRITE)
            act(path)

    # the long form: a Gradle build goes deeper than 260 characters
    shutil.rmtree(f"\\\\?\\{place.resolve()}" if os.name == "nt" else place, onexc=writable)
    return not place.exists()


def prepare(repo: Path, log: Path) -> None:
    """Install what the suite's lock file names; nothing where there is none, or where it was done."""
    if not (repo / "package-lock.json").is_file() or (repo / "node_modules").is_dir():
        return
    npm = shutil.which("npm")
    if npm is None:
        raise CannotCheckOut("no npm on PATH")
    command = [npm, "ci", "--prefer-offline", "--no-audit", "--no-fund"]
    with log.open("ab") as out:
        try:
            done = subprocess.run(
                command, cwd=repo, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, timeout=INSTALL_S
            )
        except subprocess.TimeoutExpired as error:
            raise CannotCheckOut(f"npm ci in {repo.name}: no end after {INSTALL_S} s") from error
    if done.returncode:
        raise CannotCheckOut(f"npm ci in {repo.name} exited {done.returncode} (see {log.name})")


def environment(source: Path) -> dict[str, str]:
    """What a build needs of this machine and no clone has. The daemon of Gradle would hold the clone open."""
    found = {"GRADLE_OPTS": "-Dorg.gradle.daemon=false"}
    local = source / "local.properties"
    if local.is_file() and (sdk := re.search(r"^sdk\.dir\s*=\s*(.+?)\s*$", local.read_text(encoding="utf-8"), re.M)):
        found["ANDROID_HOME"] = re.sub(r"\\(.)", r"\1", sdk[1])
    return found


def run_gate(repo: Path, env: Mapping[str, str], out: Path, settings: Path | None = None) -> int:
    """The clone's own gate, whole, by the superproject's script beside it; with ``settings`` the steps of that
    file instead. Its record is where a gate's always is."""
    other = [] if settings is None else ["--settings", str(settings)]
    with out.open("wb") as stream:  # a file, not a pipe: what a build leaves running would hold a pipe open
        done = subprocess.run(
            [sys.executable, "-B", str(repo.parent / "scripts" / "gate" / "gate.py"), "--full", *other],
            cwd=repo,
            env=dict(env),
            stdin=subprocess.DEVNULL,
            stdout=stream,
            stderr=subprocess.STDOUT,
        )
    return done.returncode
