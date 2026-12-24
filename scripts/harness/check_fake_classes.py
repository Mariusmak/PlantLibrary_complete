"""List the test classes that stand in for something, and fail on a new one.

A static guard (master audit, ``areas/05_code.md`` section 3, point 4): the rule "never fake the layer
under test" had no check, and stand-ins hid faults that no test could then show. A stand-in is a class,
object or interface in a suite's test code named ``Fake<Name>`` or ``Stub<Name>``, with or without
leading underscores, in Python, Kotlin or TypeScript. The name is all the guard reads: it does not know
whether the stand-in is wrong, only that somebody has to have looked.

Two lists beside this file decide. ``fake_classes_allowed.txt`` names the process boundaries, which a
test may replace: ``<pattern> | <boundary>``, the pattern matched against the whole id.
``fake_classes_baseline.txt`` holds the ids that were there when the guard was written, one a line:
``<suite folder>/<path>::<class>``. A stand-in on neither list is a finding. One that is gone from the
code is printed, so that its line can go; it fails nothing, for its suite cannot edit this folder.

Scope. The tracked files of every submodule folder named in ``.gitmodules`` that is present, read from
the working tree. Read-only: nothing is written, nothing is fixed. Stdlib only.
Exit 0 no new stand-in, 1 at least one, 2 could not run.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from collections import Counter
from fnmatch import fnmatchcase
from pathlib import Path, PurePosixPath

sys.dont_write_bytecode = True

VERDICT = "fake-classes"
HERE = Path(__file__).resolve().parent
ALLOWED = HERE / "fake_classes_allowed.txt"
BASELINE = HERE / "fake_classes_baseline.txt"
CODE = {".py", ".kt", ".ts", ".tsx"}
CLASS = re.compile(r"^[ \t]*(?:[a-z]+[ \t]+)*(?:class|object|interface)[ \t]+(\w+)", re.M)
STAND_IN = re.compile(r"_*(?:Fake|Stub)([A-Z]\w*)")
TEST_FOLDERS = {"tests", "test", "e2e", "androidTest", "testFixtures"}
NOT_CODE = {"archive", "references", "implementation", "docs"}


class CouldNotRun(Exception):
    """A list or a repository cannot be read: exit 2."""


def suites(root: Path) -> list[str]:
    text = (root / ".gitmodules").read_text(encoding="utf-8")
    names = re.findall(r"^\s*path\s*=\s*(.+?)\s*$", text, re.M)
    return sorted(name for name in names if (root / name / ".git").exists())


def tracked(folder: Path) -> list[str]:
    done = subprocess.run(["git", "--no-optional-locks", "ls-files", "-z"], cwd=folder, capture_output=True)
    if done.returncode:
        raise CouldNotRun(f"git ls-files in {folder.name}: {done.stderr.decode('utf-8', 'replace').strip()}")
    return [path for path in done.stdout.decode("utf-8").split("\0") if path]


def is_test(path: PurePosixPath) -> bool:
    name = path.name
    named = name.startswith("test_") or name == "conftest.py" or ".test." in name or ".spec." in name
    return named or bool(TEST_FOLDERS & set(path.parts[:-1]))


def scan(root: Path) -> tuple[dict[str, str], set[str]]:
    """``(id of each stand-in -> the name it stands for, "<suite> <class>" of the product)``."""
    found: dict[str, str] = {}
    product: set[str] = set()
    for suite in suites(root):
        for name in tracked(root / suite):
            path = PurePosixPath(name)
            file = root / suite / name
            if path.suffix not in CODE or NOT_CODE & set(path.parts) or not file.is_file():
                continue
            classes = CLASS.findall(file.read_text(encoding="utf-8", errors="replace"))
            if not is_test(path):
                product.update(f"{suite} {each}" for each in classes)
                continue
            for each in classes:
                if match := STAND_IN.fullmatch(each):
                    found[f"{suite}/{name}::{each}"] = match[1]
    return found, product


def read(path: Path) -> list[str]:
    if not path.is_file():
        raise CouldNotRun(f"{path.name} does not exist")
    rows = [row.strip() for row in path.read_text(encoding="utf-8").splitlines()]
    return [row for row in rows if row and not row.startswith("#")]


def patterns(path: Path) -> list[str]:
    rows = [row.split(" | ") for row in read(path)]
    if wrong := [row for row in rows if len(row) != 2 or not all(part.strip() for part in row)]:
        raise CouldNotRun(f"{path.name}: not '<pattern> | <boundary>': {' | '.join(wrong[0])}")
    return [row[0].strip() for row in rows]


def check(root: Path, allowed: Path, baseline: Path) -> tuple[int, list[str]]:
    found, product = scan(root)
    boundaries, known = patterns(allowed), set(read(baseline))
    inner = {ident for ident in found if not any(fnmatchcase(ident, pattern) for pattern in boundaries)}
    same = {ident for ident in inner if f"{ident.split('/')[0]} {found[ident]}" in product}
    new, gone = sorted(inner - known), sorted(known - inner)
    lines = [f"  NEW {ident}{', named after a class of the product' if ident in same else ''}" for ident in new]
    lines += [f"  gone, take its line out of {baseline.name}: {ident}" for ident in gone]
    each = Counter(ident.split("/")[0].removeprefix("PlantLibrary_") for ident in inner)
    count = f"{len(new)} new stand-in(s); {len(inner)} in all"
    count += f" ({', '.join(f'{name} {n}' for name, n in sorted(each.items()))})" if each else ""
    count += f", {len(same)} named after a class of the product; {len(found) - len(inner)} at a process boundary"
    return int(bool(new)), [*lines, f"{VERDICT}: {'fail' if new else 'pass'} — {count}"]


def self_test() -> None:
    """Plant one case per rule in a temporary copy and prove what each is reported as."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as name:
        root = Path(name)
        (root / ".gitmodules").write_text("\tpath = Suite\n", encoding="utf-8")
        files = {
            "app/images.py": "class ImageService:\n    pass\n\nclass StubSearch:\n    pass\n",
            "tests/test_a.py": "def test():\n    class _FakeImageService:\n        pass\n\nclass FakeResponse:\n    pass\n",
            "core/src/test/java/B.kt": "private class FakeClockwork : Clockwork\n",
            "tests/c.test.ts": "export class StubStore {}\n// class FakeComment\n",
            "tests/test_d.py": "class Faker:\n    pass\n",
        }
        for path, text in files.items():
            (root / "Suite" / path).parent.mkdir(parents=True, exist_ok=True)
            (root / "Suite" / path).write_text(text, encoding="utf-8")
        for command in (["init", "-q"], ["add", "-A"]):
            subprocess.run(["git", *command], cwd=root / "Suite", check=True, capture_output=True)
        allowed, baseline = root / "allowed.txt", root / "baseline.txt"
        allowed.write_text("*::*FakeResponse | third-party HTTP\n", encoding="utf-8")
        baseline.write_text("Suite/tests/c.test.ts::StubStore\nSuite/tests/old.py::FakeOld\n", encoding="utf-8")
        code, lines = check(root, allowed, baseline)
        wanted = [
            "  NEW Suite/core/src/test/java/B.kt::FakeClockwork",
            "  NEW Suite/tests/test_a.py::_FakeImageService, named after a class of the product",
            "  gone, take its line out of baseline.txt: Suite/tests/old.py::FakeOld",
        ]
        if code != 1 or lines[:-1] != wanted:
            raise CouldNotRun(f"the self-test found {lines}")
        baseline.write_text("".join(f"{line.split()[1].rstrip(',')}\n" for line in wanted[:2]), encoding="utf-8")
        with baseline.open("a", encoding="utf-8") as stream:
            stream.write("Suite/tests/c.test.ts::StubStore\n")
        if (again := check(root, allowed, baseline))[0]:
            raise CouldNotRun(f"the self-test, all of it listed, found {again[1]}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--self-test", action="store_true", help="plant one case per rule first")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        if args.self_test:
            self_test()
            print(f"{VERDICT}: self-test passed")
        code, lines = check(HERE.parents[1], ALLOWED, BASELINE)
    except (CouldNotRun, OSError, subprocess.CalledProcessError) as error:
        print(f"{VERDICT}: error — could not run: {error}")
        return 2
    print("\n".join(lines))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
