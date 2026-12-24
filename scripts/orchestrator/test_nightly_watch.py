"""The nightly's lines on what no gate sees (``nightly_watch.py``), on the rig of ``test_drive.py``: real
clones, the real gate in them, real processes. The tools of the suites (Gradle, Playwright, mypy) are not
here: what stands for one is a script that the watch starts as it would start the tool.

    python -m unittest discover -s scripts/orchestrator        from the superproject
"""

from __future__ import annotations

import json
import re
import sys
import unittest
from unittest import mock

import test_drive
from test_drive import git, text

import clean_checkout
import drive
import nightly
import nightly_watch
from nightly_watch import in_line

NEEDS = """
import sys
from pathlib import Path
print("a.B > needs a local file FAILED" if not Path(".tmp/local").exists() else "fine")
sys.exit(not Path(".tmp/local").exists())
"""


class Look(test_drive.DriverCase):
    def setUp(self) -> None:
        super().setUp()
        self.driver = drive.Driver(drive.Config(root=self.root))
        self.folder = self.base / "night"
        self.folder.mkdir()
        self.known = self.base / "known.toml"
        self.known.write_text("", "utf-8")

    def look(self, *keys: str, runs: tuple = ()) -> list[str]:
        chosen = tuple(each for each in nightly_watch.WATCHES if each[0] in keys)
        with mock.patch.object(nightly_watch, "WATCHES", chosen), mock.patch("builtins.print"):
            return nightly_watch.look(self.driver, runs, self.folder, self.known)

    def put(self, suite: str, name: str, body: str) -> None:
        path = (self.repo(suite) if suite else self.root) / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, "utf-8")

    def run_of(self, suite: str) -> nightly.SuiteRun:
        return nightly.SuiteRun(suite, git(self.repo(suite), "rev-parse", "HEAD"), state="green")

    def test_a_file_that_git_ignores_is_missed_in_the_clean_checkout(self) -> None:
        self.put("Server", "check.py", text(NEEDS))
        self.commit("Server", "it needs a file that is not in git")
        self.put("Server", ".tmp/local", "")
        nights = tuple(self.run_of(suite) for suite in test_drive.SUITES)
        [line] = self.look("clean", runs=nights)
        self.assertEqual(line, "Red only in a clean checkout: 1, no baseline yet")
        kept = json.loads((self.folder / "watch.json").read_text("utf-8"))["clean"]
        self.assertEqual(kept["found"], {"Server check a.B > needs a local file": 1})
        self.assertEqual(list((self.root / clean_checkout.FOLDER).glob("*")), [])
        # the night's own numbers are the next baseline, as they stand
        self.known = self.folder / "watch.toml"
        self.assertEqual(self.look("clean", runs=nights), ["Red only in a clean checkout: 1, baseline 1"])
        # a tree that gave no verdict is said: the red may be the commit's own
        nights[1].state = "not run"
        [line] = self.look("clean", runs=nights)
        self.assertIn("baseline 1 (no verdict from the working tree of Server to compare with)", line)

    def test_what_is_red_in_the_tree_too_is_the_gates_own(self) -> None:
        self.put("Server", "check.py", text(NEEDS))
        self.commit("Server", "red everywhere")
        run = self.run_of("Server")
        run.reds = {"Server check a.B > needs a local file": "red"}
        self.assertIn("Red only in a clean checkout: 0, no baseline yet", self.look("clean", runs=(run,))[0])

    def test_the_contracts_copy_is_compared_part_by_part(self) -> None:
        base = "info:\n  version: 1\npaths:\n  /a:\n    get: {}\n  /b:\n    get: {}\ncomponents:\n  schemas:\n    A:\n      x: 1\n"
        night = nightly_watch.Night(self.driver.cfg, (), self.folder, print, pins={"Server": "", "SharedContracts": ""})
        told = {"Server": base, "SharedContracts": "# a head\n" + base.replace("/b:\n    get", "/b:\n    put").replace("x: 1", "x: 2")}
        with mock.patch.object(nightly_watch.Night, "show", lambda _, suite, path: told[suite]):
            self.assertEqual(nightly_watch.contracts(night), {"/b": 1, "schema A": 1})
            told["SharedContracts"] = base.replace("components:", "  /c:\n    get: {}\ncomponents:")
            self.assertEqual(nightly_watch.contracts(night), {"/c": 1})

    def test_the_design_versions_behind(self) -> None:
        night = nightly_watch.Night(self.driver.cfg, (), self.folder, print, pins={"PyApp": "", "Dashboard": "", "SharedContracts": ""})
        told = {
            "SharedContracts": "### `1.3.0` — now\n### `1.2.1` — then\n### `1.2.0` — first\n",
            "PyApp": "| Design version | `1.2.0` |\n",
            "Dashboard": "| Design version | `1.3.0` |\n",
        }
        with mock.patch.object(nightly_watch.Night, "show", lambda _, suite, path: told[suite]):
            self.assertEqual(nightly_watch.design(night), {"PyApp": 2, "Dashboard": 0})

    def test_the_superprojects_guards_are_run(self) -> None:
        steps = [("good", "raise SystemExit(0)"), ("bad", "print('one thing'); raise SystemExit(1)")]
        rows = [f'[[step]]\nname = "{name}"\ncommand = ["{{python}}", "-c", "{code}"]' for name, code in steps]
        tests = '[[step]]\nname = "tests"\nkind = "pytest"\npaths = ["x"]'
        self.put("", "scripts/gate.toml", "\n".join([f"suite = 'x'\npython = [{sys.executable!r}]", *rows, tests]))
        with mock.patch.object(nightly_watch, "FAKES", ["{python}", "-c", "raise SystemExit(1)"]):
            self.assertEqual(self.look("guards"), ["Superproject guards, red: 2, no baseline yet"])
        kept = json.loads((self.folder / "watch.json").read_text("utf-8"))["guards"]
        self.assertEqual(kept["found"], {"bad": 1, "fakes": 1})
        self.assertIn("bad: exit 1: one thing", kept["notes"])

    def test_the_crowd_is_counted_from_the_nights_records(self) -> None:
        record = {"steps": [{"name": "pytest", "green_alone": {"a::b": "slow", "a::c": ""}}, {"name": "lint"}]}
        (self.folder / "PyApp.json").write_text(json.dumps(record), "utf-8")
        self.known.write_text("[crowd]\ntests = 1\n", "utf-8")
        [line] = self.look("crowd", runs=(self.run_of("PyApp"),))
        self.assertEqual(line, "Red in the crowd, green alone: 2, baseline 1; WORSE: tests 2 (1)")

    def test_a_type_checker_that_breaks_is_no_zero(self) -> None:
        with mock.patch.object(clean_checkout, "run_gate", return_value=0):
            for body, says in (("Found 7 errors in 2 files (checked 9 source files)", "7, no"), ("INTERNAL ERROR", "NOT looked at: mypy exited 1")):
                tool = self.base / "tool.py"
                tool.write_text(f"print({body!r}); raise SystemExit(1)", "utf-8")
                settings = {"python": [sys.executable, str(tool)]}
                (self.folder / "types.txt").unlink(missing_ok=True)
                with mock.patch.object(nightly_watch, "gate_settings", return_value=settings):
                    self.assertIn(f"PyApp type errors: {says}", self.look("clean", "types")[1])

    def test_a_watch_that_breaks_costs_its_own_line_only(self) -> None:
        def broken(_: object) -> dict:
            raise KeyError("x")

        both = (("a", "First", broken), ("b", "Second", lambda _: {"n": 3}))
        with mock.patch.object(nightly_watch, "WATCHES", both), mock.patch("builtins.print"):
            lines = nightly_watch.look(self.driver, (), self.folder, self.known)
        self.assertEqual(lines, ["First: NOT looked at: KeyError: 'x'", "Second: 3, no baseline yet"])

    def test_the_suites_that_are_not_there_are_said(self) -> None:
        lines = self.look("release", "axe", "contracts", "design", "guards")
        said = [line.split("NOT looked at: ")[1] for line in lines]
        self.assertEqual(said[:3], ["no AndroidApp", "no Dashboard", "the superproject has no gate of its own"])
        self.assertEqual(said[4], "no SharedContracts")


class Lines(unittest.TestCase):
    def test_a_line_names_what_differs_from_its_baseline(self) -> None:
        self.assertEqual(in_line("T", {"a": 2, "b": 0}, {"a": 2}), "T: 2, baseline 2 (a 2, b 0)")
        self.assertEqual(in_line("T", {"a": 3}, {"a": 2, "b": 1}), "T: 3, baseline 3; WORSE: a 3 (2); better, lower the baseline: b 0 (1)")
        many = in_line("T", {f"a rather long name of a test {n:03}": 1 for n in range(90)}, {})
        self.assertTrue(len(many) <= nightly_watch.LINE and "and 86 more" in many, many)
        long = in_line("T", {f"a.spec.ts > {'x' * 400} {n}": 1 for n in range(9)}, {}, "said beside")
        self.assertTrue(len(long) <= nightly_watch.LINE and "(said beside)" in long and re.search(r"and [5-8] more$", long), long)

    def test_the_fake_guard_proves_itself(self) -> None:
        sys.path.insert(0, str(test_drive.SUPER / "scripts" / "harness"))
        import check_fake_classes

        check_fake_classes.self_test()  # raises on what it does not find

    def test_the_baseline_is_readable_and_names_every_watch(self) -> None:
        known = nightly_watch.read_baseline(nightly_watch.BASELINE)
        self.assertEqual(list(known), [key for key, _, _ in nightly_watch.WATCHES])
        self.assertTrue(all(isinstance(n, int) for counts in known.values() for n in counts.values()))


if __name__ == "__main__":
    unittest.main()
