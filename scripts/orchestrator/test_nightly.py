"""The nightly's own tests, on the rig of ``test_drive.py``: scratch repositories, the real gate, a
local HTTP server in place of the stack and a stand-in for ``docker``. No model, no container.

    python -m unittest discover -s scripts/orchestrator        from the superproject
"""

from __future__ import annotations

import contextlib
import http.server
import json
import os
import subprocess
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

import test_drive
from test_drive import SUITES, finished, git, line, text

import drive
import nightly
import nightly_watch

CHECK = """
import os, sys
from pathlib import Path
names = Path(".tmp/red").read_text().split() if Path(".tmp/red").is_file() else []
held = sorted(p.name for p in Path("../.tmp/orchestrator/locks").glob("*"))
with open("../.tmp/seen.txt", "a") as f:
    print(Path.cwd().name, *sys.argv[1:], *held, os.environ.get("PLANTLIBRARY_STACK_PASSWORD") == "Pw-123", file=f)
for name in names:
    print(f"a.B > {name} FAILED")
sys.exit(bool(names))
"""
REAL = """
[[real]]
name = "stack"
locks = ["STACK"]
needs_env = ["PLANTLIBRARY_STACK_PASSWORD"]
command = ["{python}", "-B", "check.py", "real"]
"""
DOCKER = """
import os, sys
from pathlib import Path
with open(os.environ["DOCKER_CALLS"], "a") as f:
    print(*[a for a in sys.argv[1:] if not a.startswith(("deploy/", "-f"))], file=f)
sys.exit(Path(os.environ["DOCKER_CALLS"] + ".down").is_file())
"""


class Stack(http.server.BaseHTTPRequestHandler):
    """The stack's few answers the nightly asks for."""

    gardens = [{"garden": {"name": nightly.GARDEN}}]

    def do_GET(self) -> None:
        self.reply(self.gardens if self.path.endswith("/gardens") else {})

    def do_POST(self) -> None:
        asked = self.rfile.read(int(self.headers["Content-Length"])).decode()
        self.reply({"access_token": "t"} if "password=Pw-123" in asked else {})

    def reply(self, data: object) -> None:
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def log_message(self, *_: object) -> None:
        pass


class NightlyCase(test_drive.DriverCase):
    def setUp(self) -> None:
        super().setUp()
        for suite in SUITES:
            (self.repo(suite) / "check.py").write_text(text(CHECK), "utf-8")
        gate = self.repo("PyApp") / "scripts/gate.toml"
        gate.write_text(gate.read_text("utf-8") + REAL, "utf-8")
        doc = self.repo("Server") / nightly.USER_DOC
        doc.parent.mkdir(parents=True)
        doc.write_text("- **Test user**: username `grower`, password `Pw-123`\n", "utf-8")
        for suite in SUITES:
            self.commit(suite, "the nightly's rig")
        self.owners = self.base / "owners.txt"
        self.docker = self.base / "docker.py"
        self.docker.write_text(text(DOCKER), "utf-8")
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Stack)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        url = f"http://127.0.0.1:{server.server_port}"
        env = {"STACK_BASE_URL": url, "STACK_ISSUER": f"{url}/realm", "DOCKER_CALLS": str(self.base / "docker.txt")}
        self.enterContext(mock.patch.dict(os.environ, env))
        self.enterContext(mock.patch.object(nightly.nightly, "__defaults__", (self.owners,)))
        # they have tests of their own (test_nightly_watch.py); here they would only cost time
        self.enterContext(mock.patch.object(nightly_watch, "WATCHES", ()))

    def night(self, *args: str) -> tuple[int, list[str]]:
        docker = json.dumps([sys.executable, "-B", str(self.docker)])
        code, _ = self.drive("nightly", "--docker", docker, *args)
        return code, self.scratch("nightly/summary.md").splitlines()

    def red(self, suite: str, *names: str) -> None:
        path = self.repo(suite) / ".tmp" / "red"
        path.parent.mkdir(exist_ok=True)
        path.write_text(" ".join(names), "utf-8")

    def kept(self, name: str) -> dict:
        return json.loads(self.scratch(f"nightly/{name}.json"))


class Nights(NightlyCase):
    def test_the_first_night_is_the_baseline_and_the_next_says_what_changed(self) -> None:
        self.red("Server", "one", "two")
        self.owners.write_text("# head\nServer check a.B > one | a cause | SV-V1-R-01\n", "utf-8")
        before = [git(self.root, "rev-parse", "HEAD"), git(self.root, "status", "--porcelain")]
        code, said = self.night()
        self.assertEqual(code, 0, said)
        self.assertEqual(set(self.kept("baseline")), {"Server check a.B > one", "Server check a.B > two"})
        self.assertIn("2 red at a first look", said[0])
        self.assertTrue(any("one  [SV-V1-R-01]" in row for row in said), said)
        self.assertTrue(any("two  [NO OWNER]" in row for row in said), said)
        self.assertEqual(before, [git(self.root, "rev-parse", "HEAD"), git(self.root, "status", "--porcelain")])
        self.assertEqual(self.locks(), [])
        self.assertEqual(self.calls(), [])  # no session

        self.red("Server", "two", "three")
        code, said = self.night()
        self.assertEqual(code, 1, said)
        self.assertRegex(said[0], r"1 newly red, 1 newly green, 1 still red, 0 not run")
        self.assertIn("  Server check a.B > three  [NO OWNER]", said)
        self.assertEqual(set(self.kept("last")["reds"]), {"Server check a.B > two", "Server check a.B > three"})
        self.assertEqual(len(self.kept("baseline")), 2)

    def test_every_gate_runs_in_turn_under_all_four_locks_with_the_stack_up(self) -> None:
        code, said = self.night()
        self.assertEqual(code, 0, said)
        seen = (self.root / ".tmp/seen.txt").read_text("utf-8").splitlines()
        self.assertEqual(len(seen), 4)
        self.assertTrue(all("DESKTOP EMULATOR SCREEN STACK" in row for row in seen), seen)
        self.assertIn("PlantLibrary_PyApp real DESKTOP EMULATOR SCREEN STACK True", seen)
        calls = (self.base / "docker.txt").read_text("utf-8").splitlines()
        self.assertEqual([row.split()[1] for row in calls], ["up", "restart", "exec"])
        self.assertIn("--no-recreate --no-build --pull never", calls[0])
        for path in (self.root / drive.SCRATCH).rglob("*"):
            if path.is_file():
                self.assertNotIn("Pw-123", path.read_text("utf-8", errors="replace"), path.name)

    def test_a_scheduler_of_the_servers_checkout_is_started_anew_too(self) -> None:
        def restarted() -> str:
            (self.base / "docker.txt").unlink(missing_ok=True)
            log = self.base / "stack.txt"
            values = nightly.stack_environment(self.repo("Server"))
            self.assertEqual("", nightly.start_containers(self.repo("Server"), values, [sys.executable, "-B", str(self.docker)], log))
            [row] = [r for r in (self.base / "docker.txt").read_text("utf-8").splitlines() if " restart " in r]
            return row.split(" restart ")[1]

        file = self.repo("Server") / "deploy/docker-compose.dev.yml"
        file.parent.mkdir(exist_ok=True)
        file.write_text("services:\n  api:\n    image: a\n  worker:\n    image: a\n# no scheduler: yet\n", "utf-8")
        self.assertEqual("api worker", restarted())
        file.write_text(file.read_text("utf-8") + "  scheduler:\n    image: a\n", "utf-8")
        self.assertEqual("api worker scheduler", restarted())

    def test_no_step_is_light_at_night(self) -> None:
        gate = self.repo("Server") / "scripts/gate.toml"
        gate.write_text(gate.read_text("utf-8") + 'skip_if_only = ["implementation/**", "scripts/**"]\n', "utf-8")
        self.commit("Server", "only such files, and not pushed", push=False)
        self.night("--suites", "Server")
        self.assertIn("PlantLibrary_Server", (self.root / ".tmp/seen.txt").read_text("utf-8"))

    def test_a_stack_that_is_down_costs_its_steps_only(self) -> None:
        down = self.base / "docker.txt.down"
        down.write_text("")
        code, said = self.night()
        self.assertEqual(code, 2)
        self.assertTrue(any("PyApp stack (docker compose up exited 1" in row for row in said), said)
        down.unlink()
        self.red("PyApp", "one")
        code, said = self.night()  # `check` was green last night, `stack` has its first verdict
        self.assertEqual(code, 1)
        self.assertRegex(said[0], r"1 newly red.*1 red at a first look")
        self.assertEqual(list(self.kept("baseline")), ["PyApp stack a.B > one"])

    def test_an_unseeded_stack_is_said(self) -> None:
        with mock.patch.object(Stack, "gardens", []):
            code, said = self.night()
        self.assertEqual(code, 2)
        self.assertTrue(any("the stack is not seeded" in row for row in said), said)

    def test_a_suite_with_changes_is_not_run_and_keeps_its_reds(self) -> None:
        self.red("Server", "one")
        self.night()
        (self.repo("Server") / "x.py").write_text("x = 1\n")
        code, said = self.night()
        self.assertEqual(code, 2)
        self.assertTrue(any("Server (1 changed path(s) in its tree, first x.py)" in row for row in said), said)
        self.assertTrue(any("one" in row and "not looked at tonight" in row for row in said), said)
        self.assertIn("Server check a.B > one", self.kept("last")["reds"])


class BesideTheDriver(NightlyCase):
    def lock(self, name: str, body: str) -> Path:
        path = self.root / drive.SCRATCH / "locks" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, "utf-8")
        return path

    def test_a_held_lock_skips_the_night_and_is_left_alone(self) -> None:
        path = self.lock("DESKTOP", "mine")
        code, said = self.night("--wait", "0")
        self.assertEqual(code, 2)
        self.assertEqual(len(said), 1)
        self.assertRegex(said[0], r"SKIPPED after 0 h: DESKTOP is held by mine")
        self.assertEqual((self.locks(), path.read_text()), (["DESKTOP"], "mine"))
        self.assertFalse((self.root / ".tmp/seen.txt").exists(), "a gate ran")

    def test_a_second_nightly_and_an_unknown_suite_are_refused(self) -> None:
        other = drive.DriverLock(drive.Config(self.root), "nightly.lock")
        self.assertTrue(other.acquire())
        self.assertIn("no step starts before it ends", self.drive("dry-run")[1])
        self.assertEqual(self.night(), (2, []))
        self.assertTrue(other.path.is_file(), "the other one's lock is gone")
        other.release()
        self.assertEqual(self.night("--suites", "Garden"), (2, []))

    def test_the_locks_of_a_nightly_that_died_are_freed(self) -> None:
        self.lock("STACK", nightly.HOLDS)
        self.queue(PyApp=[line("PY1-B01", locks="STACK")])
        self.acts("PY1-B01", finished("PY-V1-R-01"))
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)

    def test_it_waits_for_the_running_step_and_the_driver_waits_for_it(self) -> None:
        self.queue(PyApp=[line("PY1-B01"), line("PY1-B02")])  # neither takes a lock
        self.acts("PY1-B01", finished("PY-V1-R-01", until="go"))
        self.acts("PY1-B02", finished("PY-V1-R-02"))
        done: dict[str, object] = {}
        driver = threading.Thread(target=lambda: done.update(driver=drive.main(self.arguments("run"))))
        docker = json.dumps([sys.executable, "-B", str(self.docker)])
        night = threading.Thread(
            target=lambda: done.update(night=drive.main(self.arguments("nightly", "--docker", docker)))
        )
        with contextlib.redirect_stdout(None):
            driver.start()
            self.until(self.calls)
            night.start()
            self.until(lambda: "the nightly waits: PY1-B01 runs in PyApp" in self.scratch("log.md"))
            self.assertEqual(self.locks(), [])
            (self.plan / "go").write_text("")
            night.join(90)
            driver.join(90)
        self.assertEqual(done, {"driver": 0, "night": 0}, self.scratch("log.md"))
        log = self.scratch("log.md")
        order = ["PY1-B01 done", "nightly: PyApp at", "nightly: Workspace green", "PY1-B02 started"]
        self.assertEqual(sorted(order, key=log.index), order, log)

    def until(self, holds: object, seconds: float = 60) -> None:
        end = time.monotonic() + seconds
        while not holds():  # type: ignore[operator]
            self.assertLess(time.monotonic(), end, self.scratch("log.md"))
            time.sleep(0.05)


class Reading(unittest.TestCase):
    def test_another_gate_is_seen_in_the_process_list(self) -> None:
        def said(*rows: str, code: int = 0) -> str:
            done = subprocess.CompletedProcess([], code, "\n".join(rows), "")
            with mock.patch.object(nightly.machine_lock, "holder", return_value=None), mock.patch.object(
                nightly.subprocess, "run", return_value=done
            ):
                return nightly.other_gate()

        self.assertIn("another gate runs", said("C:\\p\\python.exe scripts/gate.py --slow"))
        self.assertIn("another gate runs", said("python.exe G:\\x\\scripts\\gate.py"))
        self.assertEqual(said("python.exe scripts/orchestrator/drive.py run", "python.exe -m pytest -p gate_pytest", ""), "")
        self.assertIn("cannot be read", said(code=1))
        with mock.patch.object(nightly.machine_lock, "holder", return_value={"holder": "PhotoViewer"}):
            self.assertEqual(nightly.other_gate(), "the machine is taken by PhotoViewer")

    def test_the_red_tests_of_each_runner(self) -> None:
        rows = {
            "  2) [live] › e2e\\live\\walk.spec.ts:40:1 › a page ────────": "[live] › e2e/live/walk.spec.ts › a page",
            " FAIL  tests/live/plan.test.ts > a plan > is read": "tests/live/plan.test.ts > a plan > is read",
            "com.plants.XTest > opens[test_noGUI(AVD) - 16] \x1b[31mFAILED \x1b[0m": "com.plants.XTest > opens",
            "XTest > adds a plant FAILED": "XTest > adds a plant",
        }
        path = Path(__file__).with_name("no such folder")
        for row, name in rows.items():
            with mock.patch.object(Path, "is_file", return_value=True), mock.patch.object(
                Path, "read_text", return_value=f"$ run\n{row}\n> Task :app:x FAILED\n"
            ):
                self.assertEqual(list(nightly.red_tests({"log": "x.log"}, path)), [name])
        self.assertEqual(nightly.red_tests({"red": {"t.py::a": "why"}, "log": ""}, path), {"t.py::a": "why"})
        self.assertEqual(nightly.red_tests({"details": ["exit 3"], "log": ""}, path), {"": "exit 3"})

    def test_a_bad_night_still_fits_fifteen_lines(self) -> None:
        many = [f"PyApp pytest t.py::{n}" for n in range(40)]
        runs = [nightly.SuiteRun(name, "a" * 40, why="no gate") for name in SUITES]
        for full in (("new",), ("base", "still"), ("base", "new", "green", "still", "unseen")):
            groups = {name: many if name in full else [] for name in ("base", "new", "green", "still", "unseen")}
            said = nightly.summarize(runs, groups, {}, "tonight")
            self.assertLessEqual(len(said), nightly.MAX_LINES)
            self.assertIn("40", " ".join(said[1:]))


if __name__ == "__main__":
    unittest.main()
