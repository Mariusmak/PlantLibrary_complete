"""The layout scripts' own tests: both run as processes over a small package in a temporary git repository.

    python -m unittest discover -s scripts/layout        from the superproject

The checker is proven the hard way: each planted defect must turn `equal` into `not equal`.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = """\
# Small — STATE

*The only state file.*

## Current phase

| Field | Value |
|---|---|
| Phase | running |

## Recorded decisions

Local ids.

| ID | Date | Decision | Authority | Affects |
|---|---|---|---|---|
| `DMD-01` | 2026-10-13 | The first, with `a \\| b` and `c | d` | the operator | all |
| `DMD-02` | 2026-11-02 | A row without its last cells |
| `DMD-10` | 2026-11-03 | The third, a | b | `c | d` | all |

## Gate notes

Kept between the two.

## Continuation log (newest first)

(append here)

- **2026-11-03 — third.** Text
  that goes on.

- **2026-11-02 — second.** Text.
- **2026-10-13 — first.** Text.
  ## not a heading
"""


class LayoutCase(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(folder.cleanup)
        self.package = Path(folder.name).resolve() / "Small"
        self.package.mkdir()
        self.git("init", "-q")
        self.git("config", "core.autocrlf", "true")
        self.package.joinpath("TASK_CONTEXT.md").write_bytes(b"See `DMD-01` and `DMD-99`.\r\n")
        self.commit(OLD)

    def git(self, *args: str) -> None:
        who = ["-c", "user.name=test", "-c", "user.email=test@example.invalid"]
        subprocess.run(["git", "-C", str(self.package), *who, *args], check=True, capture_output=True)

    def commit(self, text: str, ending: str = "\r\n") -> None:
        self.package.joinpath("STATE.md").write_bytes(text.replace("\n", ending).encode("utf-8"))
        self.git("add", ".")
        self.git("commit", "-q", "-m", "state")

    def run_script(self, script: str, *args: str) -> tuple[int, str]:
        done = subprocess.run([sys.executable, "-B", str(HERE / script), *args], check=False, capture_output=True)
        return done.returncode, (done.stdout + done.stderr).decode("utf-8", errors="replace")

    def move(self, *args: str) -> tuple[int, str]:
        return self.run_script("migrate_state.py", "move", str(self.package), "--date", "2026-12-22", *args)

    def check(self, *args: str) -> tuple[int, str]:
        return self.run_script("check_migration.py", str(self.package), "--v1", "HEAD", *args)

    def test_the_dry_run_writes_nothing(self) -> None:
        code, said = self.move()
        self.assertEqual(code, 0, said)
        self.assertIn("DMD-02 (line 18): 3 cells under 5 headings", said)
        self.assertEqual(sorted(p.name for p in self.package.iterdir()), [".git", "STATE.md", "TASK_CONTEXT.md"])

    def test_a_move_is_equal_and_every_planted_defect_is_not(self) -> None:
        code, said = self.move("--write")
        self.assertEqual(code, 0, said)
        code, said = self.check()
        self.assertEqual(code, 0, said)
        self.assertIn("1 ['DMD-99']", said)
        first = self.package / "decisions/2026-10/DMD-01.md"
        self.assertIn(b"**Decision:** The first, with `a \\| b` and `c | d`\r\n", first.read_bytes())
        third = (first.parents[1] / "2026-11/DMD-10.md").read_text("utf-8")
        self.assertIn("**Decision:** The third, a | b\n\n**Authority:** `c | d`\n\n**Affects:** all\n", third)

        november = self.package / "journal/STATE_2026-11.md"
        head = self.package / "journal/2026-12-22_layout-v1-state-head.md"
        plants = {
            "a line lost": (november, b"  that goes on.\r\n", b""),
            "a line changed": (head, b"Kept between", b"Kept  between"),
            "a line added": (head, b"Kept between", b"New.\r\nKept between"),
            "an entry lost": (november, b"- **2026-11-02 \xe2\x80\x94 second.** Text.\r\n", b""),
            "an entry's month": (november, b"- **2026-11-02", b"- **2026-10-02"),
            "a cell changed": (first, b"the operator", b"the session"),
            "a cell lost": (first, b"**Affects:** all\r\n", b""),
            "a date changed": (first, b"**Date:** 2026-10-13", b"**Date:** 2026-10-14"),
            "a line ending": (first, b"\r\n", b"\n"),
        }
        for name, (path, old, new) in plants.items():
            with self.subTest(name):
                data = path.read_bytes()
                self.assertIn(old, data)
                path.write_bytes(data.replace(old, new))
                code, said = self.check()
                self.assertEqual(code, 1, said)
                path.write_bytes(data)
        with self.subTest("the order"):
            data = november.read_bytes()
            lead, moved = data.split(b"---\r\n", 1)
            entries = moved.split(b"\r\n\r\n", 1)
            november.write_bytes(lead + b"---\r\n" + entries[1] + b"\r\n" + entries[0] + b"\r\n")
            self.assertEqual(self.check()[0], 1)
            november.write_bytes(data)
        with self.subTest("a decision file lost"):
            data = first.read_bytes()
            first.unlink()
            self.assertEqual(self.check()[0], 1)
            first.write_bytes(data)
        self.assertEqual(self.check()[0], 0)

    def test_the_page_is_held_to_its_form(self) -> None:
        self.move("--write")
        self.assertEqual(self.check("--page")[0], 1)
        page = self.package / "STATE.md"
        written = page.read_bytes().replace(b"<not written yet>", b"2026-12-22")
        page.write_bytes(written)
        self.assertEqual(self.check("--page")[0], 0)
        page.write_bytes(written + b"- line\r\n" * 200)
        self.assertEqual(self.check("--page")[0], 1)

    def test_a_table_without_dates_and_a_log_in_the_other_order(self) -> None:
        text = OLD.replace("| ID | Date |", "| Id |").replace("|---|---|---|---|---|", "|---|---|---|---|")
        for date in ("2026-10-13", "2026-11-02", "2026-11-03"):
            text = text.replace(f"` | {date} |", "` |")
        text = text.replace("The third", "The third (2026-11-03)")
        text = (
            text.replace("(newest first)", "")
            .replace("log \n", "log\n")
            .replace("2026-11-03 — third", "2026-10-01 — third")
        )
        self.commit(text, ending="\n")
        settings = ["--log", "## Continuation log"]
        undated = [*settings, "--date-column", "none", "--log-order", "mixed"]
        self.assertEqual(self.move("--write", *undated)[0], 2)
        self.assertEqual(self.move("--write", *undated[:-1], "newest-first", "--undated", "2026-10-14")[0], 2)
        code, said = self.move("--write", *undated, "--undated", "2026-10-14")
        self.assertEqual(code, 0, said)
        self.assertTrue((self.package / "decisions/2026-10/DMD-01.md").exists())
        self.assertTrue((self.package / "decisions/2026-11/DMD-10.md").exists())
        code, said = self.check(*settings, "--date-column", "none")
        self.assertEqual(code, 0, said)
        self.assertIn("line ending: LF", said)

    def test_a_package_without_decisions_and_the_refusals(self) -> None:
        self.assertEqual(self.move("--log", "## No such log")[0], 2)
        self.commit(OLD.replace("DMD-02", "XX-02"))
        self.assertEqual(self.move("--write")[0], 2)
        self.assertFalse((self.package / "journal").exists())
        self.assertEqual(self.move("--write", "--decisions", "none")[0], 0)
        self.assertEqual(self.check("--decisions", "none")[0], 0)
        self.git("commit", "-q", "-a", "-m", "page")
        self.assertEqual(self.move("--write", "--decisions", "none")[0], 2)

    def test_the_view_is_made_anew(self) -> None:
        self.move("--write")
        view = self.package / "views/DECISIONS.md"
        before = view.read_text("utf-8").splitlines()[1:]
        self.assertEqual([line.split(" · ")[0] for line in before], ["- DMD-01", "- DMD-02", "- DMD-10"])
        new = self.package / "decisions/2026-12/DMD-11.md"
        new.parent.mkdir()
        new.write_bytes("# DMD-11 — A new one\r\n\r\n**Date:** 2026-12-23\r\n".encode())
        code, said = self.run_script("migrate_state.py", "views", str(self.package))
        self.assertEqual(code, 0, said)
        after = view.read_text("utf-8").splitlines()[1:]
        self.assertEqual(after, [*before, "- DMD-11 · 2026-12-23 · A new one · decisions/2026-12/DMD-11.md"])


if __name__ == "__main__":
    unittest.main()
