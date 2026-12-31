"""The nightly's lines on what no gate sees (``nightly_watch.py``), on the rig of ``test_drive.py``: real
clones, the real gate in them, real processes. The tools of the suites (Gradle, Playwright, mypy) are not
here: what stands for one is a script that the watch starts as it would start the tool.

    python -m unittest discover -s scripts/orchestrator        from the superproject
"""

from __future__ import annotations

import http.server
import json
import re
import sys
import threading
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

BASE_PROVIDER = """
class PlantDataProvider:
    requires_api_key = False
    supports_taxon_search = True
    supports_images = supports_care_profile = False
"""
PROVIDERS = """
from types import SimpleNamespace
from app import constants
from app.providers.base_provider import PlantDataProvider
from app.services import request_identity

class Good(PlantDataProvider):
    provider_code, name = "good", "Lavandula angustifolia"
    def search_taxa(self, plant):
        assert request_identity.build_user_agent() == "plant-source-check/1.0"
        if hasattr(constants, "DOWN"):
            raise OSError("no network")
        return [SimpleNamespace(canonical_name=self.name, scientific_name=None)]

class Other(PlantDataProvider):
    provider_code = "other"
    def search_taxa(self, plant):
        return [SimpleNamespace(canonical_name=None, scientific_name="Rosa")]

class Moved(PlantDataProvider):
    provider_code = "moved"
    def search_taxa(self, plant):
        raise ValueError("HTTP 403")

class Keyed(PlantDataProvider):
    provider_code, requires_api_key = "keyed", True

class Usda(PlantDataProvider):
    provider_code = "usda_plants"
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

    def test_a_source_that_gives_the_app_no_usable_answer_is_named(self) -> None:
        """The real questions over a small app with the PyApp's names: what they judge is what its providers return."""
        heard: list[str] = []

        class Usda(http.server.BaseHTTPRequestHandler):
            def do_GET(self) -> None:
                heard.append(self.headers["User-Agent"])
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"Symbol,Scientific Name\nX,Y\n" if self.path == "/table" else b"<html>moved</html>\n")

            def log_message(self, *_: object) -> None:
                pass

        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Usda)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.put("PyApp", "app/providers/base_provider.py", text(BASE_PROVIDER))
        self.put("PyApp", "app/providers/provider_registry.py", text(PROVIDERS))
        self.put("PyApp", "app/services/request_identity.py", "def build_user_agent(**_): return 'the address of the user'\n")
        settings = {"python": [sys.executable]}

        def night(page: str, more: str = "") -> str:
            url = f"http://127.0.0.1:{server.server_port}/{page}"
            self.put("PyApp", "app/constants.py", f"USDA_PLANTS_CHARACTERISTICS_URL = {url!r}\n{more}")
            self.commit("PyApp", page + more)
            (self.folder / "sources.txt").unlink(missing_ok=True)
            with (
                mock.patch.object(clean_checkout, "run_gate", return_value=0),
                mock.patch.object(nightly_watch, "gate_settings", return_value=settings),
                mock.patch.object(nightly_watch, "ASK", [*nightly_watch.ASK, "0"]),
            ):
                return self.look("clean", "sources")[1]

        self.known.write_text('[sources]\n"moved search" = 1\n"other search" = 1\n', "utf-8")
        line = night("table")
        self.assertIn("without a usable answer: 2, baseline 2 (not asked, they want a key: keyed)", line)
        notes = json.loads((self.folder / "watch.json").read_text("utf-8"))["sources"]["notes"]
        self.assertEqual(["moved search: ValueError: HTTP 403", "other search: 1 answers, none names Lavandula angustifolia"], notes)
        self.assertIn("WORSE: usda_plants table 1 (0)", night("page"))
        self.assertEqual({"plant-source-check/1.0"}, set(heard))
        self.assertIn("NOT looked at: no source answered: no network?", night("page", "DOWN = True\n"))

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
