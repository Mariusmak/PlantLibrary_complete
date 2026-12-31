"""The machine's lock, with real processes as its holders.

    python -m unittest discover -s scripts/orchestrator        from the superproject
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import machine_lock

HOLD = """
import sys, time
sys.path.insert(0, sys.argv[1])
import machine_lock
with machine_lock.held("heavy", "the other project", 0, print):
    print("has it", flush=True)
    time.sleep(120)
"""
COUNT = """
import sys, time
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import machine_lock
inside = Path(sys.argv[2])
for _ in range(8):
    with machine_lock.held("heavy", "one of many", 60, lambda text: None, poll_s=0.01) as mine:
        assert mine
        with inside.open("x"):
            time.sleep(0.01)
        inside.unlink()
"""


class MachineLock(unittest.TestCase):
    def setUp(self) -> None:
        self.folder = Path(self.enterContext(tempfile.TemporaryDirectory(ignore_cleanup_errors=True)))
        self.enterContext(mock.patch.dict(os.environ, {machine_lock.VARIABLE: str(self.folder / "locks")}))
        self.said: list[str] = []

    def other(self) -> subprocess.Popen[str]:
        process = subprocess.Popen(
            [getattr(sys, "_base_executable", sys.executable), "-B", "-c", HOLD, str(HERE)], stdout=subprocess.PIPE, text=True
        )
        self.addCleanup(process.communicate)
        self.addCleanup(process.kill)
        self.assertEqual(process.stdout.readline().strip(), "has it")
        return process

    def held(self, wait_s: float) -> object:
        return machine_lock.held("heavy", "me", wait_s, self.said.append, poll_s=0.05)

    def test_the_file_says_who_holds_it_and_goes_with_the_block(self) -> None:
        with self.held(0) as mine:
            data = json.loads((self.folder / "locks/heavy.lock").read_text("utf-8"))
            self.assertTrue(mine)
            self.assertEqual((data["pid"], data["holder"]), (os.getpid(), "me"))
            self.assertEqual(data["created"], machine_lock.process_started(os.getpid()))
            self.assertEqual(set(data), {"pid", "created", "token", "holder", "since"})
        self.assertIsNone(machine_lock.holder("heavy"))
        self.assertEqual([p.name for p in (self.folder / "locks").iterdir()], ["heavy.guard"])
        self.assertEqual(self.said, [])

    def test_the_wait_is_bounded_and_logged_and_a_dead_holder_is_taken_over(self) -> None:
        process = self.other()
        began = time.monotonic()
        with self.held(0.5) as mine:
            self.assertFalse(mine)
        self.assertLess(time.monotonic() - began, 5)
        self.assertIn("waits for the machine's lock 'heavy': the other project", self.said[0])
        self.assertIn("goes on without", self.said[1])
        self.assertEqual(machine_lock.holder("heavy")["holder"], "the other project")  # type: ignore[index]
        threading.Timer(0.5, process.kill).start()
        with self.held(30) as mine:
            self.assertTrue(mine)
            self.assertEqual(machine_lock.holder("heavy")["holder"], "me")  # type: ignore[index]

    def test_a_pid_that_was_given_again_and_a_broken_file_hold_nothing(self) -> None:
        path = self.folder / "locks/heavy.lock"
        path.parent.mkdir()
        for body in (json.dumps({"pid": os.getpid(), "created": 1, "token": "x"}), "", "[]", '{"pid": "x"}'):
            path.write_text(body, "utf-8")
            with self.held(0) as mine:
                self.assertTrue(mine, body)

    def wait_until(self, holds: object) -> None:
        end = time.monotonic() + 30
        while not holds():  # type: ignore[operator]
            self.assertLess(time.monotonic(), end, "waited too long")
            time.sleep(0.01)

    def waiter(self, name: str = "earlier", asked: int = 1, **more: object) -> Path:
        data = {"pid": os.getpid(), "created": machine_lock.process_started(os.getpid()), "token": name, "holder": name}
        path = self.folder / f"locks/heavy.{name}.wait"
        path.parent.mkdir(exist_ok=True)
        path.write_text(json.dumps({**data, "since": "?", "asked": asked, **more}), "utf-8")
        return path

    def test_who_waits_longest_goes_next_however_often_the_others_look(self) -> None:
        order: list[str] = []

        def wait(who: str, poll_s: float) -> threading.Thread:
            def run() -> None:
                with machine_lock.held("heavy", who, 60, self.said.append, poll_s=poll_s) as mine:
                    order.append(f"{who} {mine}")

            thread = threading.Thread(target=run)
            thread.start()
            self.wait_until(lambda: who in [w["holder"] for w in machine_lock.waiting("heavy")])
            return thread

        with self.held(0) as mine:
            self.assertTrue(mine)
            threads = [wait("first", 1.0), wait("second", 0.4), wait("third", 0.01)]
        for thread in threads:
            thread.join(60)
        self.assertEqual(order, ["first True", "second True", "third True"])
        self.assertEqual([p.name for p in (self.folder / "locks").iterdir()], ["heavy.guard"], "no waiter's file stays")

    def test_a_free_lock_is_left_to_a_waiter_and_a_dead_or_silent_one_holds_nobody_up(self) -> None:
        self.waiter()
        with self.held(0.2) as mine:
            self.assertFalse(mine)
        self.assertIn("waits for the machine's lock 'heavy': earlier, who waits longer", self.said[0])
        self.waiter(asked=time.time_ns() + 10**12)
        with self.held(5) as mine:
            self.assertTrue(mine, "one that came later")
        dead = self.waiter(created=1)
        with self.held(0) as mine:
            self.assertTrue(mine)
        self.assertFalse(dead.exists(), "cleared as a dead holder is")
        silent = self.waiter()
        os.utime(silent, (time.time() - 300,) * 2)
        with self.held(0) as mine:
            self.assertTrue(mine)
        self.assertTrue(silent.exists(), "its process lives: it may look again")
        silent.write_text("{", "utf-8")
        with self.held(0) as mine:
            self.assertTrue(mine)

    def test_somebody_elses_lock_is_not_released(self) -> None:
        with self.held(0):
            path = self.folder / "locks/heavy.lock"
            path.write_text(json.dumps({**json.loads(path.read_text("utf-8")), "token": "theirs"}), "utf-8")
        self.assertTrue(path.is_file())

    def test_many_processes_never_hold_it_together(self) -> None:
        python = getattr(sys, "_base_executable", sys.executable)
        many = [
            subprocess.Popen([python, "-B", "-c", COUNT, str(HERE), str(self.folder / "inside")], stderr=subprocess.PIPE, text=True)
            for _ in range(5)
        ]
        self.assertEqual([p.communicate(timeout=60)[1] for p in many], [""] * 5)

    def test_a_folder_that_cannot_be_made_stops_no_gate(self) -> None:
        (self.folder / "file").write_text("x")
        with mock.patch.dict(os.environ, {machine_lock.VARIABLE: str(self.folder / "file/locks")}), self.held(0) as mine:
            self.assertFalse(mine)
        self.assertIn("goes on without", self.said[0])


if __name__ == "__main__":
    unittest.main()
