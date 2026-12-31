"""The two checks of ``scripts/harness`` over the batch packages, on a small checkout: a package in the form
since 2026-12-22 (``batches/``, no ``BATCH_PLAN.md``) is seen, and a fault in it is red (F-SUP-12-31).

    python -m unittest discover -s scripts/layout        from the superproject
"""

from __future__ import annotations

import contextlib
import io
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "harness"))
import check_batch_packages
import check_package_newlines

SUITE = "PlantLibrary_Workspace"
OLD, NEW = "implementation/System_V1_Implementation", "implementation/System_V2_Implementation"
BATCH = """# Batch SY2-B01 — A title

**Goal:** g
**Requires:** none
**Model:** opus
**Locks:** none
**Real tier:** none
**Notes:** none

## Row SY-V2-A-01 [todo]

**Files:** `a`
**Task:** t
**Done when:** d
**Validation:**

```text
python -m x
```

## Outcome
"""


class PackageChecks(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        (self.root / ".gitmodules").write_text(f'[submodule "w"]\n\tpath = {SUITE}\n', "utf-8")
        self.put(f"{OLD}/BATCH_PLAN.md", "# plan\n")
        self.put(f"{OLD}/TASK_CHECKLIST.md", "# rows\n")
        self.put(f"{NEW}/STATE.md", "# state\n")
        for repo in (self.root, self.root / SUITE):
            subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
        live = frozenset({(SUITE, OLD), (SUITE, NEW)})
        self.enterContext(mock.patch.object(check_package_newlines, "LIVE_PACKAGES", live))
        self.enterContext(mock.patch.object(check_package_newlines, "repository_root", lambda: self.root))
        self.enterContext(mock.patch.object(check_batch_packages, "LIVE_PACKAGES", tuple(f"{s}/{p}" for s, p in live)))
        self.enterContext(mock.patch.object(check_batch_packages, "ROOT", self.root))
        # the Conductor's parser is another project's: here it finds every old package in order
        parser = types.SimpleNamespace(__file__=__file__, parse_package=lambda _: types.SimpleNamespace(batches=[], rows=[]))
        self.enterContext(mock.patch.object(check_batch_packages, "load_parser", lambda _: parser))

    def put(self, name: str, text: str) -> None:
        path = self.root / SUITE / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode())

    def check(self, module: types.ModuleType) -> tuple[int, str]:
        subprocess.run(["git", "add", "-A"], cwd=self.root / SUITE, check=True, capture_output=True)
        out = io.StringIO()
        with contextlib.redirect_stdout(out), mock.patch.object(sys, "argv", ["check"]):
            return module.main(), out.getvalue()

    def test_a_package_without_a_batch_plan_is_counted_and_missed_when_it_is_gone(self) -> None:
        for module in (check_package_newlines, check_batch_packages):
            code, out = self.check(module)
            self.assertEqual((0, True), (code, "2 counted packages" in out), out)
        (self.root / SUITE / NEW / "STATE.md").unlink()
        for module in (check_package_newlines, check_batch_packages):
            code, out = self.check(module)
            self.assertEqual((1, True), (code, f"{NEW}" in out), out)

    def test_a_batch_file_of_two_line_endings_is_red(self) -> None:
        for package in (OLD, NEW):
            self.put(f"{package}/batches/SY2-B01.md", BATCH)
            self.assertEqual(0, self.check(check_package_newlines)[0], package)
            self.put(f"{package}/batches/SY2-B01.md", BATCH.replace("**Goal:** g\n", "**Goal:** g\r\n"))
            code, out = self.check(check_package_newlines)
            self.assertEqual((1, True), (code, f"mixed: {package}/batches/SY2-B01.md:3" in out), out)
            self.put(f"{package}/batches/SY2-B01.md", BATCH)

    def test_a_batch_file_that_the_driver_cannot_read_is_red(self) -> None:
        for package in (OLD, NEW):
            self.put(f"{package}/batches/SY2-B01.md", BATCH)
            code, out = self.check(check_batch_packages)
            self.assertEqual((0, True), (code, "1 batch files" in out), out)
            self.put(f"{package}/batches/SY2-B01.md", BATCH.replace("[todo]", "[soon]"))
            code, out = self.check(check_batch_packages)
            self.assertEqual((1, True), (code, "SY2-B01.md: not of the form '## Row <ID> [<status>]'" in out), out)
            (self.root / SUITE / package / "batches/SY2-B01.md").unlink()


if __name__ == "__main__":
    unittest.main()
