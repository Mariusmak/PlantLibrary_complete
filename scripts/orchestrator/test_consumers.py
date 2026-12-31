"""The contract checks before a push (``consumers.py``), on the rig of ``test_drive.py`` with a fourth suite,
SharedContracts, and a PyApp that reads a field of its contract. The clones and the gate in them are real.

    python -m unittest discover -s scripts/orchestrator        from the superproject
"""

from __future__ import annotations

import os
import sys
import tomllib
import unittest
from pathlib import Path
from unittest import mock

import test_drive
from test_drive import PACKAGE, finished, git, line, text

import clean_checkout
import consumers
import machine_lock
import nightly

READS = """
import json, sys
from pathlib import Path
contract = Path("../PlantLibrary_SharedContracts/generated/client.json")
wants = Path("wants.txt").read_text().split()
missing = [name for name in wants if name not in json.loads(contract.read_text())]
for name in missing:
    print(f"a.Client > reads {name} FAILED")
sys.exit(bool(missing))
"""
CHECKS = """
suite = "PyApp"
python = [{python!r}]
[[step]]
name = "client"
command = ["{{python}}", "-B", "reads.py"]
"""
OWN = '''
suite = "PyApp"
[records]
PY1 = "x"
[[step]]
name = "whole"
command = ["no-such-program"]
[[real]]
name = "live"
command = ["no-such-program"]
[capture]
command = ["{python}", "ä\\b.py"]
timeout = 3.5
[capture.env]
ON = true
'''
LOOKS = '''
from pathlib import Path
right = Path("scripts/gate.toml").read_bytes() == Path("as_committed.toml").read_bytes()
print("" if right else "a.Settings > reads its own FAILED")
raise SystemExit(not right)
'''
CLIENT = "generated/client.json"


class Consumers(test_drive.DriverCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.enterClassContext(mock.patch.dict(test_drive.SUITES, {"SharedContracts": "SC1"}))
        super().setUpClass()

    def setUp(self) -> None:
        super().setUp()
        checks = self.base / "consumers"
        checks.mkdir()
        (checks / "PyApp.toml").write_text(text(CHECKS, python=sys.executable), "utf-8")
        (checks / "Dashboard.toml").write_text("a suite that the rig has not", "utf-8")
        self.enterContext(mock.patch.object(consumers, "CHECKS", checks))
        self.write("SharedContracts", {CLIENT: '{"name": 1, "care": 2}\n'})
        self.write("PyApp", {"reads.py": text(READS), "wants.txt": "name\n"})
        self.queue(SharedContracts=[line("SC1-B01")])

    def write(self, suite: str, files: dict[str, str]) -> None:
        for name, body in files.items():
            (self.repo(suite) / name).parent.mkdir(parents=True, exist_ok=True)
            (self.repo(suite) / name).write_bytes(body.encode("utf-8"))
        self.commit(suite, "the rig's")

    def step_with(self, client: str, *more: dict, **files: str) -> tuple[int, str]:
        self.acts("SC1-B01", finished("SC-V1-R-01", write={CLIENT: client, **files}), *more)
        return self.drive("run")

    def test_the_try_waits_for_the_machine(self) -> None:
        self.queue(Workspace=[line("SY1-B01")])
        self.acts("SC1-B01", finished("SC-V1-R-01", write={CLIENT: '{"name": 1, "care": 3}\n'}))
        self.acts("SY1-B01", finished("SY-V1-R-01", until="go"))
        with machine_lock.held(machine_lock.HEAVY, "PhotoViewer: gate", 0, print) as mine:
            self.assertTrue(mine)
            thread, results = self.beside("run")
            self.wait_until(lambda: "consumers SC1-B01: waits for the machine's lock 'heavy': PhotoViewer: gate" in self.scratch("log.md"))
            (self.plan / "go").write_text("")
            self.wait_until(lambda: "SY1-B01 done" in self.scratch("log.md"))  # it keeps no other gate waiting
            self.assertNotIn("the consumers took", self.scratch("log.md"))
        thread.join(60)
        self.assertEqual(results[0][0], 0, results)
        self.assertIn("the consumers took", self.scratch("log.md"))
        self.assertIsNone(machine_lock.holder(machine_lock.HEAVY))

    def test_a_contract_that_breaks_a_consumer_is_not_pushed(self) -> None:
        before = git(self.repo("SharedContracts"), "rev-parse", "origin/main")
        code, out = self.step_with('{"title": 1, "care": 2}\n', {})
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"SC1-B01 FAILED, SharedContracts stands: g: .*PyApp: client a\.Client > reads name")
        remote = self.base / "remotes" / "SharedContracts.git"
        self.assertEqual(git(remote, "rev-parse", "main"), before, "the broken contract was pushed")
        recorded = git(self.root, "ls-tree", "HEAD", "PlantLibrary_SharedContracts").split()[2]
        self.assertEqual(recorded, before, "master records the broken contract")
        self.assertEqual(self.statuses("SharedContracts"), {"SC1-B01": "todo"})
        _, second = self.calls("SC1-B01")
        self.assertIn("reads name FAILED", second["prompt"])
        self.assertIn("[breaks <Suite>]", second["prompt"])
        self.assertEqual(list((self.root / clean_checkout.FOLDER).glob("*")), [], "the clones are gone")
        self.assertEqual(git(self.repo("PyApp"), "status", "--porcelain"), "", "the suite itself was touched")

    def test_a_test_of_the_suite_finds_the_settings_it_committed_and_none_of_its_steps_runs(self) -> None:
        """The AndroidApp's tests read ``[capture]``, the Dashboard's ``[[real]]``: red in every try until 2026-12-31."""
        self.write("PyApp", {"scripts/gate.toml": OWN, "as_committed.toml": OWN, "reads.py": LOOKS})
        code, out = self.step_with('{"name": 1, "care": 3}\n')
        self.assertEqual(code, 0, out)
        self.assertNotIn("was red before this step as well", out)
        [said] = (self.root / test_drive.drive.SCRATCH / "runs").glob("*.consumers.PyApp.after.txt")
        self.assertRegex(said.read_text("utf-8"), r"\APASS client +[\d.]+ s\s+GATE GREEN  PyApp,")

    def with_the_server(self) -> None:
        """A second suite that reads the contract, and finds what it wants."""
        body = text(CHECKS, python=sys.executable).replace('"PyApp"', '"Server"')
        (consumers.CHECKS / "Server.toml").write_text(body, "utf-8")
        self.write("Server", {"reads.py": text(READS), "wants.txt": "care\n"})

    def test_a_trial_after_a_red_runs_the_red_suite_and_not_the_green_one(self) -> None:
        self.with_the_server()
        code, out = self.step_with('{"title": 1, "care": 2}\n', {})  # the session changes nothing
        self.assertEqual(code, 1, out)
        runs = self.root / test_drive.drive.SCRATCH / "runs"
        ran = {name: sorted(p.name for p in runs.glob(f"*.consumers.{name}.after.txt")) for name in ("PyApp", "Server")}
        self.assertEqual({name: len(files) for name, files in ran.items()}, {"PyApp": 2, "Server": 1})
        last = max(runs.glob("*.consumers.txt")).read_text("utf-8")
        self.assertIn(f"GREEN in {ran['Server'][0]}, with the same contracts, commit and checks: not run again", last)
        self.assertIn("reads name FAILED", last)
        self.assertIn(f"SC1-B01: Server is not run again: green in {ran['Server'][0]}", self.scratch("log.md"))

    def test_a_green_counts_for_the_same_contracts_commit_and_checks_only(self) -> None:
        self.with_the_server()
        store, tries = self.base / "greens.json", iter(range(99))
        contracts = {"old": git(self.repo("SharedContracts"), "rev-parse", "HEAD")}
        for name, body in (("same", '{"name": 1, "care": 3}\n'), ("other", '{"name": 2, "care": 3}\n'), ("bad", '{"name": 1}\n')):
            self.write("SharedContracts", {CLIENT: body})
            contracts[name] = git(self.repo("SharedContracts"), "rev-parse", "HEAD")

        def ran(new: str) -> list[str]:
            commits = {name: git(self.repo(name), "rev-parse", "HEAD") for name in ("PyApp", "Server")}
            out = self.base / f"try{next(tries)}"
            consumers.check(
                self.root, contracts[new], contracts["old"], commits, os.environ, out, nightly.red_tests, consumers.Greens(store)
            )
            return sorted(p.name.split(".")[1] for p in self.base.glob(f"{out.name}.*.after.txt"))

        both = ["PyApp", "Server"]
        self.assertEqual(ran("same"), both)
        self.assertEqual(ran("same"), [])
        self.assertEqual(ran("other"), both, "other contracts")
        self.write("Server", {"more.txt": "x"})
        self.assertEqual(ran("other"), ["Server"], "another commit of the suite")
        checks = consumers.CHECKS / "PyApp.toml"
        checks.write_text(checks.read_text("utf-8") + "timeout = 60\n", "utf-8")
        self.assertEqual(ran("other"), ["PyApp"], "other checks")
        (self.root / "scripts/gate/gate.py").open("a", encoding="utf-8").write("# newer\n")
        self.commit("", "another gate")
        self.assertEqual(ran("other"), both, "another gate")
        self.assertEqual(ran("bad"), both)
        self.assertEqual(ran("bad"), ["Server"], "a red is no proof")
        self.assertEqual(ran("other"), both, "and it took the older green with it")
        store.write_text("[1", "utf-8")
        self.assertEqual(ran("other"), both, "a file that cannot be read proves nothing")

    def test_the_session_repairs_it_and_it_is_pushed(self) -> None:
        code, out = self.step_with(
            '{"title": 1}\n', {"write": {CLIENT: '{"name": 1, "title": 1}\n'}, "commit": "the old name stays"}
        )
        self.assertEqual(code, 0, out)
        self.assert_published("SharedContracts")

    def test_the_consumer_is_the_recorded_commit_not_its_working_tree(self) -> None:
        (self.repo("PyApp") / "wants.txt").write_text("not yet there\n", "utf-8")
        code, out = self.step_with('{"name": 1}\n')
        self.assertEqual(code, 0, out)
        self.assertIn("are tried with PyApp before the push", out)
        self.assert_published("SharedContracts")

    def test_what_was_red_before_the_step_does_not_hold_it(self) -> None:
        self.write("PyApp", {"wants.txt": "name lost\n"})
        code, out = self.step_with('{"name": 1}\n')
        self.assertEqual(code, 0, out)
        self.assertIn("PyApp was red before this step as well: client a.Client > reads lost", out)
        self.assert_published("SharedContracts")

    def test_a_break_that_is_meant_needs_its_decision(self) -> None:
        said = {f"{PACKAGE}/decisions/2026-12/SC-DEC-1.md": "The name goes. [breaks PyApp]\n"}
        code, out = self.step_with('{"title": 1}\n', **said)
        self.assertEqual(code, 0, out)
        self.assertIn("PyApp breaks with these contracts, as SC-DEC-1.md says", out)
        self.assertIn("PyApp breaks with these contracts", self.scratch("review.jsonl"))
        self.assert_published("SharedContracts")

    def test_a_step_that_changes_no_contract_tries_nobody(self) -> None:
        self.acts("SC1-B01", finished("SC-V1-R-01", write={"design/x.css": "a", "README.md": "b"}))
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        self.assertNotIn("are tried with", out)

    def test_a_check_that_cannot_run_holds_the_push(self) -> None:
        self.write("PyApp", {"package-lock.json": "{}"})
        with mock.patch.object(clean_checkout.shutil, "which", return_value=None):
            code, out = self.step_with('{"name": 1}\n')
        self.assertEqual(code, 1, out)
        self.assertIn("could not be tried with their consumers, nothing is pushed: no npm on PATH", out)
        self.assertFalse(self.pushed("SharedContracts"))


class Paths(unittest.TestCase):
    def test_what_a_consumer_reads(self) -> None:
        for path in ("generated/python/a.py", "sync-contracts/plan_elements.json", "openapi/x.yaml", "design-tokens/a.json"):
            self.assertTrue(consumers.read_by_others(["README.md", path]), path)
        self.assertFalse(consumers.read_by_others(["README.md", "design/CONFIGURATION.md", "generated/A.md", "tests/a.py"]))

    def test_only_a_checkout_of_its_own_is_removed(self) -> None:
        with self.assertRaises(clean_checkout.CannotCheckOut):
            clean_checkout.remove(Path(__file__).parent)

    def test_each_consumer_has_settings_the_gate_can_read(self) -> None:
        sys.path.insert(0, str(test_drive.SUPER / "scripts" / "gate"))
        import gate

        self.assertEqual(consumers.names(), ["AndroidApp", "Dashboard", "PyApp"])
        for name in consumers.names():
            with self.subTest(name):
                self.assertTrue(gate.load_settings(consumers.CHECKS.parent, f"consumers/{name}.toml")["step"])


class TheChecks(unittest.TestCase):
    def test_the_android_app_is_tried_with_its_capture_tests_too(self) -> None:
        text = (consumers.CHECKS / "AndroidApp.toml").read_text("utf-8")
        steps = {step["name"]: step["command"] for step in tomllib.loads(text)["step"]}
        self.assertEqual(list(steps), ["unit-tests", "capture-tests"])
        self.assertEqual(steps["capture-tests"][-1], "scripts/capture/test_capture.py")


if __name__ == "__main__":
    unittest.main()
