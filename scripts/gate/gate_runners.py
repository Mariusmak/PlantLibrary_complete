"""What the gate knows of the test runners a command step may start: Vitest, Playwright, Gradle.

Two things, for a step whose command starts one of them (``runner_of``):

- ``failed``: the red tests its output names, so that the gate can run them once more ``alone``.
  Empty when the output names none, or says that something else than a test went wrong too.
- ``quick``: the command for the part of the tests that belongs to a change; empty when none does.

``ran_no_test`` reads the summary of any of them, or of a script around them, in a step's output.

Every other command is no test step: it is never run again, and a quick gate runs it whole.
"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from collections.abc import Mapping, Sequence
from pathlib import Path, PurePosixPath

ANSI = re.compile(r"\x1b\[[0-9;]*m")
# test -> what ``alone`` needs to run it: a file, a file and line, or a task and a class
Failed = Mapping[str, tuple[str, ...]]


class Vitest:
    RED = re.compile(r"^\s*FAIL\s+(?:\|[^|]+\|\s+)?(\S+\.(?:test|spec)\.[cm]?[jt]sx?)(?:\s+>\s+(.+))?")
    MORE = re.compile(r"Unhandled (?:Errors?|Rejections?)")  # red without a red test
    SOURCES = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".css", ".json"}

    @staticmethod
    def options(command: Sequence[str]) -> tuple[list[str], list[str]]:
        """The command up to ``run``, and the options after it; its file filters are dropped."""
        at = command.index("run")
        return [*command[:at]], [a for a in command[at + 1 :] if a.startswith("-")]

    def failed(self, lines: Sequence[str], root: Path) -> Failed:
        if any(self.MORE.search(line) for line in lines):
            return {}
        reds = [m for m in map(self.RED.match, lines) if m]
        return {f"{m[1]} > {m[2].strip()}" if m[2] else m[1]: (m[1],) for m in reds}

    def alone(self, command: Sequence[str], failed: Failed) -> list[str]:
        head, options = self.options(command)
        options = [o for o in options if not re.match(r"--(min|max)Workers", o)]
        files = sorted({where[0] for where in failed.values()})
        return [*head, "run", *files, *options, "--minWorkers=1", "--maxWorkers=1"]

    def quick(self, command: Sequence[str], changed: Sequence[str], named: Sequence[str], root: Path) -> list[str]:
        head, options = self.options(command)
        own = [p for p in changed if not p.startswith(("e2e/", "implementation/")) and (root / p).is_file()]
        files = [p for p in dict.fromkeys([*own, *named]) if PurePosixPath(p).suffix in self.SOURCES]
        files = [p for p in files if not p.startswith("e2e/")]
        return [*head, "related", *files, "--run", "--passWithNoTests", *options] if files else []


class Playwright:
    RED = re.compile(r"^\s*\d+\) \[[^\]]+\] › (.+?):(\d+):\d+ › (.+?)[\s─]*$")

    def failed(self, lines: Sequence[str], root: Path) -> Failed:
        found = {}
        for m in filter(None, map(self.RED.match, lines)):
            place = f"{m[1].replace('\\', '/')}:{m[2]}"
            found[f"{place} {m[3]}"] = (place,)
        return found

    @staticmethod
    def only(command: Sequence[str], places: Sequence[str], *more: str) -> list[str]:
        at = command.index("test")
        return [*command[: at + 1], *places, *command[at + 1 :], *more]

    def alone(self, command: Sequence[str], failed: Failed) -> list[str]:
        return self.only(command, sorted({where[0] for where in failed.values()}), "--workers=1")

    def quick(self, command: Sequence[str], changed: Sequence[str], named: Sequence[str], root: Path) -> list[str]:
        specs = {p for p in [*changed, *named] if re.search(r"\.(?:spec|test)\.[cm]?[jt]sx?$", p)}
        specs = {p for p in specs if p.startswith("e2e/") and (root / p).is_file()}
        # a spec of another project (live, a walkthrough) is no test of this step
        return self.only(command, sorted(specs), "--pass-with-no-tests") if specs else []


class Gradle:
    TASK = re.compile(r"^> Task (:\S+) FAILED")

    @staticmethod
    def split(command: Sequence[str]) -> tuple[int, str, list[str], list[str]]:
        """Where the task stands, the task, its own options and the build's."""
        at = next(i for i, a in enumerate(command[1:], 1) if not a.startswith("-"))
        rest = [*command[1:at], *command[at + 1 :]]
        return at, command[at].rsplit(":", 1)[-1], [a for a in rest if a == "--rerun"], [a for a in rest if a != "--rerun"]

    def failed(self, lines: Sequence[str], root: Path) -> Failed:
        found = {}
        for task in {m[1] for m in map(self.TASK.match, lines) if m}:
            module, _, name = task.rpartition(":")
            reds = []
            for report in (root / module.strip(":").replace(":", "/") / "build/test-results" / name).glob("TEST-*.xml"):
                for case in ET.parse(report).getroot().iter("testcase"):
                    if case.find("failure") is not None or case.find("error") is not None:
                        reds.append((case.get("classname", ""), case.get("name", "")))
            if not reds:  # a compiler, a crash of the test process
                return {}
            found |= {f"{module} {owner}.{test}": (task, owner) for owner, test in reds}
        return found

    def alone(self, command: Sequence[str], failed: Failed) -> list[str]:
        _, _, own, build = self.split(command)
        tasks: dict[str, set[str]] = {}
        for task, owner in failed.values():
            tasks.setdefault(task, set()).add(owner)
        parts = [[task, *own, *(a for o in sorted(owners) for a in ("--tests", o))] for task, owners in tasks.items()]
        return [command[0], *(a for part in parts for a in part), *build]

    def quick(self, command: Sequence[str], changed: Sequence[str], named: Sequence[str], root: Path) -> list[str]:
        _, task, own, build = self.split(command)
        modules = set()
        for path in [*changed, *named]:
            if re.fullmatch(r"(gradle/.+|gradle\.properties|[^/]+\.gradle(\.kts)?)", path):
                return [*command]  # the build itself: every module
            homes = [p.as_posix() for p in PurePosixPath(path).parents if (root / p / "build.gradle.kts").is_file()]
            modules.update(home.replace("/", ":") for home in homes[:1] if home != ".")
        parts = [[f":{module}:{task}", *own] for module in sorted(modules)]
        return [command[0], *(a for part in parts for a in part), *build] if parts else []


def runner_of(command: Sequence[str]) -> Vitest | Playwright | Gradle | None:
    names = [part.replace("\\", "/") for part in command]
    if any(n.endswith("/vitest.mjs") for n in names) and "run" in names:
        return Vitest()
    if any(n.endswith("@playwright/test/cli.js") for n in names) and "test" in names:
        return Playwright()
    if PurePosixPath(names[0]).name.startswith("gradlew") and any(re.fullmatch(r"(?:.*:)?test\w*UnitTest", n) for n in names):
        return Gradle()
    return None


# the summaries of Vitest, Playwright and pytest; the connected tests of the Android plugin
SUMMARY = re.compile(
    r"^[\s=]*(?:Tests\s+)?(?:no tests\b|\d+ (?:passed|failed|flaky|skipped|todo|deselected|xfailed|did not run)\b)", re.I
)
NONE_FOUND = re.compile(r"^\W*(?:Error: )?No (?:test files|tests) found\b", re.I)
RAN = re.compile(r"(\d+) (?:passed|failed|flaky|xfailed)\b")
CONNECTED = re.compile(r"^Finished (\d+) tests on ")


def ran_no_test(lines: Sequence[str]) -> bool:
    """The output has a summary, and no test ran by any it has. False where it has none: that says nothing."""
    said, ran = False, 0
    for line in (ANSI.sub("", raw) for raw in lines):
        if SUMMARY.match(line) or NONE_FOUND.match(line):
            said = True
            ran += sum(map(int, RAN.findall(line)))
        elif found := CONNECTED.match(line):
            said = True
            ran += int(found[1])
    return said and not ran


# ------------------------------------------------------------------------ a change's own tests


def touching(changed: Sequence[str], files: Mapping[str, str]) -> tuple[list[str], list[str]]:
    """Of the pytest files (path -> text) those that touch the change: first the changed ones and
    those named after a changed module, then those that name it (an import, a patched name)."""
    first, then = set(), set()
    stems, patterns = set(), []
    for path in changed:
        if path in files:
            first.add(path)
            continue
        pure = PurePosixPath(path)
        parts = pure.with_suffix("").parts
        if pure.suffix != ".py":
            if not path.startswith("implementation/") and pure.suffix != ".md" and len(pure.stem) > 3:
                patterns.append(rf"(?<![\w-]){re.escape(pure.name)}\b")
            continue
        if parts[0] == "src" and len(parts) > 1:
            parts = parts[1:]
        if parts[-1] == "conftest":
            continue  # it stands behind every test below it: the complete gate's
        package = parts[-1] == "__init__"
        parts = parts[:-1] if package else parts
        if not parts:
            continue
        name = re.escape(".".join(parts))
        if package:  # what the package itself hands out, not its modules
            patterns.append(rf"(?m)^\s*(?:from {name} import\b|import {name}\s*(?:$|#|,|as\b))")
            continue
        stems.add(parts[-1])
        patterns.append(rf"(?<![\w.]){name}(?!\w)")
        if len(parts) > 1:
            above, last = re.escape(".".join(parts[:-1])), re.escape(parts[-1])
            patterns.append(rf"from {above} import (?:\([^)]*\b{last}\b|[^\n(]*\b{last}\b)")
    first |= {f for f in files if any(re.fullmatch(rf"test_{re.escape(s)}(_\w+)?", PurePosixPath(f).stem) for s in stems)}
    if patterns:
        looks = re.compile("|".join(f"(?:{p})" for p in patterns if not p.startswith("(?m)")) or r"(?!)")
        whole = [re.compile(p) for p in patterns if p.startswith("(?m)")]
        then = {f for f, text in files.items() if looks.search(text) or any(w.search(text) for w in whole)}
    return sorted(first), sorted(then - first)


def named_files(root: Path, package: Path, key: str) -> list[str] | None:
    """The files of the suite that the batch's rows name; ``None`` when the package has no such batch."""
    new = package / "batches" / f"{key}.md"
    if new.is_file():
        text = new.read_text(encoding="utf-8")
    else:
        text = _old_batch(package, key)
        if text is None:
            return None
    found = {p.replace("\\", "/") for p in re.findall(r"[\w.@-]+(?:[/\\][\w.@\[\]-]+)+\.\w+", text)}
    return sorted(p for p in found if ".." not in PurePosixPath(p).parts and (root / p).is_file())


def _old_batch(package: Path, key: str) -> str | None:
    def read(name: str) -> str:
        path = package / name
        return path.read_text(encoding="utf-8") if path.is_file() else ""

    batch = re.search(rf"(?ms)^## Batch {re.escape(key)}(?=\s).*?(?=^## |\Z)", read("BATCH_PLAN.md"))
    if not batch:
        return None
    rows = re.search(r"(?m)^\*\*Primary rows:\*\*(.*(?:\n(?!\s*\n|\*\*).*)*)", batch[0])
    ids = set(re.findall(r"[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+", rows[1])) if rows else set()
    lines = [r for r in read("TASK_CHECKLIST.md").splitlines() if r.startswith("|") and r.split("|")[1].strip(" `") in ids]
    parts = re.split(r"(?m)^(?=#{2,4} )", read("TASK_CONTEXT.md"))
    anchors = [p for p in parts if ids & set(re.findall(r"[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+", p.split("\n", 1)[0]))]
    return "\n".join([batch[0], *lines, *anchors])
