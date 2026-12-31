"""The driver's lanes beside each other: shares of the stack, whose turn it is at the locks, the lines
of a plan act, and the superproject's own lane. On the rig of ``test_drive.py``: scratch repositories,
the real gate, a stand-in for ``claude``. No model, no network.

    python -m unittest discover -s scripts/orchestrator        from the superproject
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import time
import unittest
from pathlib import Path
from typing import Any
from unittest import mock

import test_drive as rig
from test_drive import PACKAGE, QUEUE, finished, git, line, text

import drive
import machine_lock
import nightly
import share_stack
import suites

STEPS = "rework/PROMPTS_steps_2026-12-24.md"
RUNBOOK = """
# The steps

### SUP-6 — what no gate sees

Opus. This is no block.

```
Do step six.
## not a heading
```

### SUP-8 — the flip

```
Do step eight.
```

| Step | What | Status |
|---|---|---|
| `SUP-5` | the agent | built 2026-12-24 on a branch |
| `SUP-6` | what no gate sees | todo |
"""


class LanesCase(rig.DriverCase):
    def superproject(self, *lines: str) -> None:
        """Its own lane: a queue, a gate, a file of prompt blocks."""
        files = {
            QUEUE: "# Queue\n\n" + rig.HEAD + "\n".join(lines) + "\n",
            STEPS: text(RUNBOOK),
            "check.py": text(rig.CHECK),
            "scripts/gate.toml": 'beside = ["PlantLibrary_*", "implementation/*.md"]\n'
            + text(rig.GATE, suite="superproject", prefix="NO", python=sys.executable),
        }
        for name, body in files.items():
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            (self.root / name).write_bytes(body.encode("utf-8"))
        self.commit("", "a lane of its own")

    def task(self, number: int, locks: str = "-", requires: str = "-", more: str = "") -> str:
        return line(f"SUP-{number}", "task", locks, requires, f'{STEPS} "SUP-{number}"{more}')

    def lane_of_super(self) -> dict[str, str]:
        return {x.id: x.status for x in suites.queue(suites.SUPER, self.root)}

    def ran_together(self, *idents: str) -> bool:
        calls = [self.calls(ident)[0] for ident in idents]
        return max(c["began"] for c in calls) < min(c["ended"] for c in calls)


class Shares(LanesCase):
    def test_two_shares_run_together_and_the_whole_stack_waits_for_both(self) -> None:
        self.queue(
            PyApp=[line("PY1-B01", locks="STACK-R")],
            Server=[line("SV1-B01", locks="STACK")],
            Workspace=[line("SY1-B01", locks="STACK-R, DESKTOP")],
        )
        # the lane whose step ended longest ago comes first: the Server's is the last in line
        state = {"lanes": {"Server": {"step": None, "last": "2026-12-24 10:00:00"}}}
        path = self.root / drive.SCRATCH / "state.json"
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps(state), "utf-8")
        self.acts("PY1-B01", finished("PY-V1-R-01", until="one"))
        self.acts("SY1-B01", finished("SY-V1-R-01", until="two"))
        self.acts("SV1-B01", finished("SV-V1-R-01"))
        thread, results = self.beside("run")
        self.wait_until(lambda: self.calls("PY1-B01") and self.calls("SY1-B01"))
        self.assertEqual(self.locks(), ["DESKTOP", "STACK-R.PY1-B01", "STACK-R.SY1-B01"])
        self.assertIn("SV1-B01 waits for its locks: STACK is held by PY1-B01, SY1-B01", self.scratch("log.md"))
        (self.plan / "one").touch()
        self.wait_until(lambda: self.statuses("PyApp")["PY1-B01"].startswith("done"))
        self.wait_until(lambda: "STACK is held by SY1-B01" in self.scratch("log.md"))
        self.assertEqual(self.calls("SV1-B01"), [], "one share is still out")
        (self.plan / "two").touch()
        thread.join(90)
        self.assertEqual(results[0][0], 0, results[0][1])
        self.assertTrue(self.ran_together("PY1-B01", "SY1-B01"))
        whole = self.calls("SV1-B01")[0]
        self.assertGreater(whole["began"], self.calls("SY1-B01")[0]["ended"])
        self.assertEqual((whole["locks"], self.locks()), (["STACK"], []))
        self.assertIn("SV1-B01 has its locks after 0 min: STACK", self.scratch("log.md"))

    def test_a_share_waits_for_the_whole_stack(self) -> None:
        self.queue(PyApp=[line("PY1-B01", locks="STACK-R")], Server=[line("SV1-B01", locks="STACK")])
        self.acts("SV1-B01", {}, {})
        self.drive("run", "--lanes", "Server")
        self.assertIn("waits    PY1-B01: STACK-R is held by SV1-B01", self.drive("dry-run")[1])
        self.assertEqual(self.drive("run", "--lanes", "PyApp")[0], 1)
        self.assertEqual(self.calls("PY1-B01"), [])

    def test_a_share_needs_the_stack_as_the_whole_does(self) -> None:
        self.queue(PyApp=[line("PY1-B01", locks="STACK-R")])
        self.acts("PY1-B01", finished("PY-V1-R-01"))
        (self.base / "stack.down").touch()
        self.assertEqual(self.drive("run")[0], 0)
        self.assertIn("up -d", (self.base / "docker.calls").read_text("utf-8"))


class Turns(LanesCase):
    """A line that needs two locks at once does not starve beside lanes that need one (HA-24)."""

    def two_locks(self) -> None:
        self.queue(
            PyApp=[line("PY1-B01", locks="EMULATOR, DESKTOP")],
            Server=[line("SV1-B01", locks="EMULATOR"), line("SV1-B02", locks="EMULATOR")],
            Workspace=[line("SY1-B01", locks="DESKTOP"), line("SY1-B02", locks="DESKTOP")],
        )
        state = {"lanes": {"PyApp": {"step": None, "last": "2026-12-24 10:00:00"}}}
        path = self.root / drive.SCRATCH / "state.json"
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps(state), "utf-8")
        self.acts("PY1-B01", finished("PY-V1-R-01"))
        self.acts("SV1-B01", finished("SV-V1-R-01", until="one"))
        self.acts("SV1-B02", finished("SV-V1-R-02"))
        self.acts("SY1-B01", finished("SY-V1-R-01", until="two"))
        self.acts("SY1-B02", finished("SY-V1-R-02", until="three"))

    def order(self, kept: bool) -> list[str]:
        """The order in which the lines ran. The emulator is free first, the desktop later: is the emulator
        ``kept`` for the line that wants both, or does the next one of the Server take it?"""
        thread, results = self.beside("run")
        self.wait_until(lambda: self.calls("SV1-B01") and self.calls("SY1-B01"))
        self.wait_until(lambda: "PY1-B01 waits for its locks: EMULATOR is held by SV1-B01" in self.scratch("log.md"))
        (self.plan / "one").touch()
        if kept:
            self.wait_until(lambda: self.statuses("Server")["SV1-B01"].startswith("done") and not self.step("Server"))
            time.sleep(2)  # ten polls with an idle lane and a free emulator
        else:
            self.wait_until(lambda: self.calls("SV1-B02"))
        self.assertEqual([len(self.calls(ident)) for ident in ("SV1-B02", "PY1-B01")], [0 if kept else 1, 0])
        for name in ("two", "three"):
            (self.plan / name).touch()
        thread.join(90)
        self.assertEqual(results[0][0], 0, results[0][1])
        return [call["id"] for call in self.calls()]

    def test_the_longest_waiting_line_gets_the_next_turn(self) -> None:
        self.two_locks()
        with mock.patch.object(drive, "RESERVE_S", 0.0):
            ran = self.order(kept=True)
        self.assertEqual(ran.index("PY1-B01"), 2, ran)

    def test_before_its_time_a_waiting_line_holds_nobody(self) -> None:
        self.two_locks()
        self.order(kept=False)


class PlanStar(LanesCase):
    def test_a_line_waits_for_every_line_that_a_plan_act_wrote(self) -> None:
        self.queue(
            PyApp=[line("PY1-P01", "plan", note="the order"), line("PY1-B01"), line("PY1-B03")],
            Server=[line("SV1-B01", requires="PY1-P01*")],
        )
        new = line("PY1-B02") + "\n" + line("PY1-O01", "operator", note="look") + "\n"
        old = line("PY1-B01") + "\n"
        self.acts("PY1-P01", {"replace": {QUEUE: [old, new + old]}, "commit": "planned"})
        for n in (1, 2, 3):
            self.acts(f"PY1-B0{n}", finished(f"PY-V1-R-0{n}"))
        self.acts("SV1-B01", finished("SV-V1-R-01"))
        self.assertIn("waits    SV1-B01: PY1-P01 is todo", self.drive("dry-run")[1])
        self.drive("run", "--only", "PY1-P01")
        said = git(self.repo("PyApp"), "log", "--format=%b", "-1", "--grep=PY1-P01 done")
        self.assertEqual(said, "Added: PY1-B02, PY1-O01")
        dry = self.drive("dry-run")[1]
        self.assertIn("waits    SV1-B01: PY1-B02 is todo, a line of PY1-P01", dry)
        self.assertNotIn("never", dry)
        self.drive("run")
        ran = [call["id"] for call in self.calls()]
        self.assertLess(ran.index("PY1-B02"), ran.index("SV1-B01"))
        self.assertEqual(self.statuses("PyApp")["PY1-O01"], "todo", "an act of the operator holds no batch")

    def test_a_held_line_that_a_plan_act_sets_back_is_a_line_it_wrote(self) -> None:
        held = line("PY1-B03").replace("| todo |", "| skip |", 1)
        self.queue(
            PyApp=[line("PY1-P01", "plan", note="read the held line again"), held],
            Server=[line("SV1-B01", requires="PY1-P01*")],
        )
        self.acts("PY1-P01", {"replace": {QUEUE: [held, line("PY1-B03")]}, "commit": "planned"})
        self.acts("PY1-B03", finished("PY-V1-R-03"))
        self.acts("SV1-B01", finished("SV-V1-R-01"))
        self.drive("run", "--only", "PY1-P01")
        said = git(self.repo("PyApp"), "log", "--format=%b", "-1", "--grep=PY1-P01 done")
        self.assertEqual(said, "Added: PY1-B03")
        self.assertIn("waits    SV1-B01: PY1-B03 is todo, a line of PY1-P01", self.drive("dry-run")[1])
        self.drive("run")
        ran = [call["id"] for call in self.calls()]
        self.assertLess(ran.index("PY1-B03"), ran.index("SV1-B01"))

    def test_a_held_line_that_is_replaced_is_met_by_the_lines_in_its_place(self) -> None:
        held = line("PY1-B03").replace("| todo |", "| skip |", 1)
        gone = line("PY1-B03", note="held; replaced by `PY1-B01` and `PY1-B04`").replace("| todo |", "| skip |", 1)
        self.queue(
            PyApp=[line("PY1-P01", "plan", note="hold one"), line("PY1-B01"), line("PY1-B03"), line("PY1-B04")],
            Server=[line("SV1-B01", requires="PY1-P01*"), line("SV1-B02", requires="PY1-B03")],
        )
        start = {"replace": {QUEUE: [line("PY1-B03"), held]}, "commit": "held"}
        self.acts("PY1-P01", start)
        with mock.patch.dict(drive.ADDED, {(self.repo("PyApp"), "PY1-P01"): ("PY1-B03",)}):
            self.drive("run", "--only", "PY1-P01")
            self.assertIn("never    SV1-B01: PY1-B03 is skipped", self.drive("dry-run")[1])
            queue = self.repo("PyApp") / QUEUE
            queue.write_bytes(queue.read_bytes().replace(held.encode(), gone.encode()))
            self.commit("PyApp", "replaced")
            dry = self.drive("dry-run")[1]
            self.assertNotIn("never", dry)
            self.assertIn("waits    SV1-B01: PY1-B01 is todo, in place of PY1-B03, a line of PY1-P01", dry)
            for ident in ("PY1-B01", "PY1-B04", "SV1-B01", "SV1-B02"):
                self.acts(ident, finished(f"{ident[:2]}-V1-R-{ident[-2:]}"))
            self.drive("run")
        ran = [call["id"] for call in self.calls()]
        for ident in ("SV1-B01", "SV1-B02"):
            self.assertLess(max(ran.index("PY1-B01"), ran.index("PY1-B04")), ran.index(ident), ran)

    def test_what_a_skipped_line_names_in_its_place(self) -> None:
        for note, keys in {
            "held; replaced by PY2-B31, `PY2-B32` and PY2-B33. As it was: after PY2-B04": ["PY2-B31", "PY2-B32", "PY2-B33"],
            "the plan act sets it back to `todo` or replaces it": [],
            "replaced by another page": [],
        }.items():
            self.assertEqual(suites.replaced_by(note), keys)
        skip = line("PY1-B01", note="replaced by PY1-B02").replace("todo", "skip", 1)
        back = line("PY1-B02", note="replaced by PY1-B01").replace("todo", "skip", 1)
        self.queue(PyApp=[skip, back, line("PY1-B03", requires="PY1-B01")])
        self.assertIn("never    PY1-B03", self.drive("dry-run")[1], "in a circle nothing stands for anything")

    def test_a_plan_act_without_a_record_is_said_and_never_met(self) -> None:
        by_hand = line("PY1-P01", "plan", note="x").replace("| todo", "| done 1234567")
        self.queue(PyApp=[by_hand, line("PY1-B01")], Server=[line("SV1-B01", requires="PY1-P01*, PY1-B01*")])
        dry = self.drive("dry-run")[1]
        self.assertIn("no commit of the driver says which lines PY1-P01 wrote: name them in place of PY1-P01*", dry)
        self.assertIn("never    SV1-B01", dry)


class Superproject(LanesCase):
    def test_a_dry_run_shows_its_lane_with_the_others(self) -> None:
        self.superproject(self.task(6, more="; mind the nightly"), self.task(8, "ALONE", "SUP-5, SUP-6"))
        out = self.drive("dry-run")[1]
        self.assertEqual([row for row in out.splitlines() if row in [*rig.SUITES, "Super"]], [*rig.SUITES, "Super"])
        self.assertIn("Super\n  starts   SUP-6  task, opus/high, locks none\n           Do step six.", out)
        one = self.drive("dry-run", "SUP-6")[1]
        self.assertIn("Do step six.\n## not a heading\n", one)
        self.assertIn("Note from the queue: mind the nightly", one)
        self.assertNotIn("Do step eight", one)
        self.assertIn("SUP-5 is built in the ledger of PROMPTS_steps", self.drive("dry-run", "SUP-8")[1])
        self.assertIn("Every open line can start in its turn.", out, "a step of the ledger ends outside the queues")
        path = self.root / STEPS
        path.write_text(path.read_text("utf-8").replace("| built 2026", "| done 2026"), "utf-8")
        self.assertNotIn("SUP-5", self.drive("dry-run", "SUP-8")[1].split("in ")[0], "and is met when its row says done")

    def test_a_task_without_its_prompt_block_does_not_start(self) -> None:
        self.superproject(line("SUP-7", "task", note=f'{STEPS} "SUP-7"'))
        self.assertIn(f"waits    SUP-7: {STEPS} has 0 headings 'SUP-7'", self.drive("dry-run")[1])

    def test_a_task_runs_beside_a_batch_and_its_commits_go_out_after_its_gate(self) -> None:
        self.queue(PyApp=[line("PY1-B01")])
        self.superproject(self.task(6))
        self.acts("PY1-B01", finished("PY-V1-R-01"))
        self.acts("SUP-6", {"until": "go", "write": {"scripts/orchestrator/x.py": "x = 1\n"}, "commit": "six"})
        thread, results = self.beside("run")
        self.wait_until(lambda: self.statuses("PyApp")["PY1-B01"].startswith("done"))
        self.wait_until(lambda: "PyApp" in git(self.root, "log", "-1", "--format=%s"))
        (self.plan / "go").touch()
        thread.join(90)
        self.assertEqual(results[0][0], 0, results[0][1])
        self.assertRegex(self.lane_of_super()["SUP-6"], "^done ")
        self.assertTrue(self.pushed(""), "the task's commit is the driver's to push once its gate was green")
        self.assertEqual(self.calls("SUP-6")[0]["cwd"], "work")
        self.assertEqual(self.scratch("gates.tsv").count("\tsuperproject\t") + self.scratch("gates.tsv").count("\tSuper\t"), 1)
        self.assertIn("SUP-6 has changed the driver or the gate", (self.root / "NOW.md").read_text("utf-8"))

    def test_a_red_gate_of_a_task_goes_back_to_its_session_and_nothing_is_pushed(self) -> None:
        self.superproject(self.task(6))
        self.acts("SUP-6", {"write": {".tmp/red": "", "a.txt": "a"}, "commit": "six"}, {})
        self.assertEqual(self.drive("run")[0], 1)
        self.assertIn("The complete gate, which the driver ran at your commit", self.calls("SUP-6")[1]["prompt"])
        self.assertEqual(self.step("Super")["phase"], "failed")
        self.assertFalse(self.pushed(""))

    def test_a_task_that_runs_alone_waits_for_every_step_and_none_starts_beside_it(self) -> None:
        self.queue(
            PyApp=[line("PY1-B01"), line("PY1-B02")],
            Server=[line("SV1-B01"), line("SV1-B02")],
            Workspace=[line("SY1-B01")],
        )
        self.superproject(self.task(8, "ALONE"))
        self.acts("PY1-B01", finished("PY-V1-R-01", until="one"))
        for ident, row in (("PY1-B02", "PY-V1-R-02"), ("SV1-B01", "SV-V1-R-01"), ("SV1-B02", "SV-V1-R-02")):
            self.acts(ident, finished(row))
        self.acts("SY1-B01", finished("SY-V1-R-01"))
        moved = "PlantLibrary_Server"
        note = f"{moved}/moved.txt"
        self.acts("SUP-8", {"until": "two", "write": {"flip.txt": "x", note: "y"}, "commit_in": [moved], "commit": "flip"})
        state = {"lanes": {"Super": {"step": None, "last": "2026-12-24 10:00:00"}}}
        path = self.root / drive.SCRATCH / "state.json"
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps(state), "utf-8")
        thread, results = self.beside("run", "--only", "PY1-B01,PY1-B02,SUP-8,SV1-B02")
        self.wait_until(lambda: self.calls("PY1-B01") and self.calls("SV1-B02"))
        self.wait_until(lambda: "SUP-8 waits for its locks: it runs alone, and" in self.scratch("log.md"))
        (self.plan / "one").touch()
        self.wait_until(lambda: self.calls("SUP-8"))
        self.assertEqual(self.locks(), ["ALONE"])
        time.sleep(1.0)  # some polls
        self.assertEqual(self.calls("PY1-B02"), [], "the lanes empty for it, and stay so")
        (self.plan / "two").touch()
        thread.join(120)
        self.assertEqual(results[0][0], 1, results[0][1])  # what --only left out is still open
        task, after = self.calls("SUP-8")[0], self.calls("PY1-B02")[0]
        self.assertGreater(after["began"], task["ended"])
        self.assertRegex(self.lane_of_super()["SUP-8"], "^done ")
        self.assert_published("Server")
        self.assertIn("moved.txt", git(self.base / "remotes" / "Server.git", "ls-tree", "--name-only", "main"))

    def test_what_a_task_that_runs_alone_leaves_in_a_suite_is_its_failure(self) -> None:
        self.superproject(self.task(8, "ALONE"))
        self.queue(PyApp=[line("PY1-B01")])
        self.acts("SUP-8", {"write": {"flip.txt": "x", "PlantLibrary_Server/left.txt": "y"}, "commit": "flip"}, {})
        self.drive("run", "--lanes", "Super")
        self.assertIn("c: Server: 1 path(s) are not committed: left.txt", self.step("Super")["check"])
        self.assertEqual(self.locks(), ["ALONE"], "half a flip: nothing starts beside it")
        self.assertIn("waits    PY1-B01: SUP-8 runs alone", self.drive("dry-run")[1])

    def test_an_operator_line_of_the_superproject_is_acknowledged(self) -> None:
        self.superproject(line("SUP-O01", "operator", note="look"))
        self.assertEqual(self.drive("ack", "SUP-O01")[0], 0)
        self.assertRegex(self.lane_of_super()["SUP-O01"], "^done ")
        self.assertTrue(self.pushed(""))


class Machine(LanesCase):
    def test_a_step_with_the_emulator_takes_the_machine_s_slot_for_it(self) -> None:
        self.queue(PyApp=[line("PY1-B01", locks="EMULATOR")])
        self.acts("PY1-B01", finished("PY-V1-R-01", until="go"))
        thread, results = self.beside("run")
        self.wait_until(lambda: self.calls("PY1-B01"))
        held = machine_lock.holder(machine_lock.EMULATOR) or {}
        self.assertEqual(held.get("holder"), "PlantLibrary driver: PY1-B01")
        (self.plan / "go").touch()
        thread.join(60)
        self.assertEqual(results[0][0], 0, results[0][1])
        self.assertIsNone(machine_lock.holder(machine_lock.EMULATOR))

    def test_it_does_not_start_into_another_project_s_heavy_run(self) -> None:
        self.queue(PyApp=[line("PY1-B01", locks="EMULATOR")])
        self.acts("PY1-B01", finished("PY-V1-R-01"))
        token = machine_lock.take(machine_lock.HEAVY, "PhotoViewer: gate")
        thread, results = self.beside("run")
        self.wait_until(lambda: "does not start beside PhotoViewer: gate" in self.scratch("log.md"))
        self.assertEqual(self.calls(), [])
        machine_lock.release(machine_lock.HEAVY, token)
        thread.join(60)
        self.assertEqual((results[0][0], len(self.calls())), (0, 1), results[0][1])


class OlderState(LanesCase):
    def test_the_state_file_of_the_driver_before_this_one_is_read(self) -> None:
        """As the driver of 2026-12-24 wrote it, a session at work whose process has ended with the driver."""
        self.queue(PyApp=[line("PY1-B01", locks="STACK, DESKTOP"), line("PY1-B02")])
        base = git(self.repo("PyApp"), "rev-parse", "HEAD")
        step: dict[str, Any] = {
            "id": "PY1-B01", "kind": "batch", "key": "PY1-B01", "model": "opus", "effort": "high",
            "locks": ["STACK", "DESKTOP"], "note": "", "phase": "running", "do": "start", "base": base,
            "session": "9c1f7d0e-0000-4000-8000-000000000001", "resumed": False, "cuts": 0,
            "rows": {"PY-V1-R-01": "todo"}, "run_before": None, "run": "PY1-B01_1224-150000-000",
            "pid": 4, "created": 1, "begun": time.time() - 60,
        }  # fmt: skip
        folder = self.root / drive.SCRATCH
        (folder / "locks").mkdir(parents=True)
        for name in ("STACK", "DESKTOP"):
            (folder / "locks" / name).write_text("drive PY1-B01\n")
        lanes = {"PyApp": {"step": step, "unpushed": None, "last": "2026-12-24 14:00:00"}, "Server": {"step": None}}
        (folder / "state.json").write_text(json.dumps({"lanes": lanes}), "utf-8")
        self.assertIn("running  PY1-B01", self.drive("status")[1])
        self.assertIn("PyApp: `PY1-B01`, batch", self.drive("now")[1])
        self.acts("PY1-B01", finished("PY-V1-R-01"))
        self.acts("PY1-B02", finished("PY-V1-R-02"))
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        self.assertIn("--resume", self.calls("PY1-B01")[0]["argv"])
        self.assertEqual(self.locks(), [])


class Order(LanesCase):
    def test_a_dry_run_warns_of_a_batch_that_wants_rows_of_a_later_line(self) -> None:
        package = self.repo("PyApp") / PACKAGE
        (package / "TASK_CHECKLIST.md").write_text(
            "| ID | status | skill | requirements |\n|---|---|---|---|\n"
            "| PY-V1-R-01 | todo | none | `PY-V1-R-03` done; `PY-V1-R-04` done |\n"
            "| PY-V1-R-02 | todo | none | `PY-V1-R-01` done |\n"
            "| PY-V1-R-03 | todo | none | none |\n| PY-V1-R-04 | done | none | none |\n",
            "utf-8",
        )
        self.queue(PyApp=[line(f"PY1-B0{n}") for n in (1, 2, 3, 4)])
        out = [row.strip() for row in self.drive("dry-run")[1].splitlines() if row.startswith("  order")]
        self.assertEqual(len(out), 1, out)
        self.assertIn("PyApp: PY1-B01 names PY-V1-R-03, and PY1-B03 stands after it in the queue", out[0])
        self.queue(PyApp=[line("PY1-B01", requires="PY1-B03"), line("PY1-B03")])
        self.assertNotIn("  order", self.drive("dry-run")[1])


class Grammar(unittest.TestCase):
    PREFIXES = {"PY1": PACKAGE}

    def parse(self, suite: str, *lines: str) -> list[suites.Line]:
        return suites.parse_queue(suite, rig.HEAD + "\n".join(lines) + "\n", self.PREFIXES if suite != "Super" else {})

    def test_what_each_queue_takes_and_refuses(self) -> None:
        self.assertEqual(self.parse("PyApp", line("PY1-B01", locks="STACK-R, DESKTOP"))[0].locks, ("STACK-R", "DESKTOP"))
        [task] = self.parse("Super", line("SUP-8", "task", "ALONE", "SUP-5, PY1-P11*", 'a.md "SUP-8"'))
        self.assertEqual((task.locks, task.requires, task.key), (("ALONE",), ("SUP-5", "PY1-P11*"), "SUP-8"))
        for suite, wrong, why in (
            ("PyApp", line("PY1-B01", locks="STACK, STACK-R"), "name one of them"),
            ("PyApp", line("PY1-B01", locks="ALONE"), "unknown lock 'ALONE'"),
            ("PyApp", line("SUP-6", "task", note="x"), "in the superproject's queue only"),
            ("Super", line("PY1-B01"), "the superproject's queue has tasks"),
            ("Super", line("SUP-6", "task"), "says in its note what is to be done"),
        ):
            with self.assertRaisesRegex(suites.QueueError, why):
                self.parse(suite, wrong)

    def test_new_lines_go_behind_the_named_one_and_keep_the_line_endings(self) -> None:
        import tempfile

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "QUEUE.md"
            body = "# Q\n\n" + rig.HEAD + "| done 1234567 | PY1-B01 | batch | opus | high | - | - | |\n" + line("PY1-B02") + "\n\nThe end.\n"
            path.write_bytes(body.replace("\n", "\r\n").encode())
            suites.insert_lines(path, [line("PY1-B03")])
            suites.insert_lines(path, [line("PY1-B04")], after="PY1-B02")
            data = path.read_bytes()
            self.assertEqual(data.count(b"\n"), data.count(b"\r\n"))
            ids = [x.id for x in self.parse("PyApp", *data.decode().splitlines()[4:])]
            self.assertEqual(ids, ["PY1-B01", "PY1-B03", "PY1-B02", "PY1-B04"])
            with self.assertRaises(suites.QueueError):
                suites.insert_lines(path, ["x"], after="PY1-B09")


class Border(LanesCase):
    """The script for the suites' queues, which this step does not write itself."""

    def share(self, *args: str) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = share_stack.main([*args, "--root", str(self.root)])
        return code, out.getvalue()

    def test_only_a_line_that_was_read_so_gets_a_share_and_the_file_keeps_its_bytes(self) -> None:
        path = self.repo("PyApp") / QUEUE
        head = "# Queue\n\n- **locks**: `STACK`, one holder.\n- **requires**: ids of any suite.\n  More.\n- **Who writes**: x.\n\n"
        lines = [line("PY1-B01", locks="STACK, DESKTOP", note="STACK in a note"), line("PY1-B02", locks="STACK")]
        path.write_bytes((head + rig.HEAD + "\n".join(lines) + "\n").replace("\n", "\r\n").encode("utf-8"))
        start = self.commit("PyApp", "the queue")
        with mock.patch.dict(share_stack.READ, {"PY1-B01": (True, "a garden of its own")}, clear=True):
            code, out = self.share("PyApp")
            self.assertEqual((code, git(self.repo("PyApp"), "rev-parse", "HEAD")), (0, start), "a dry run by default")
            self.assertIn("PY1-B02     STACK stays: not read", out)
            (self.repo("PyApp") / "left.txt").write_text("x")
            self.assertEqual(self.share("PyApp", "--write")[0], 1)
            (self.repo("PyApp") / "left.txt").unlink()
            self.assertEqual(self.share("PyApp", "--write")[0], 0)
            self.assertIn("nothing to change", self.share("PyApp", "--write")[1])
        got = suites.queue("PyApp", self.repo("PyApp"))
        self.assertEqual([x.locks for x in got], [("STACK-R", "DESKTOP"), ("STACK",)])
        self.assertEqual(got[0].note, "STACK in a note")
        data = path.read_bytes()
        self.assertEqual(data.count(b"\n"), data.count(b"\r\n"))
        self.assertIn(b"`<plan id>*` when that plan act", data)
        self.assertIn(b"\r\n- **Who writes**: x.\r\n", data)
        self.assertFalse(self.pushed("PyApp"), "the push is the caller's")

    def test_no_line_of_today_was_read_as_a_share(self) -> None:
        self.assertEqual([ident for ident, (shared, _) in share_stack.READ.items() if shared], [])


class NightInATask(LanesCase):
    def test_a_nightly_that_a_task_starts_does_not_wait_for_that_task(self) -> None:
        self.superproject(self.task(6))
        self.acts("SUP-6", {"until": "go"})
        thread, _ = self.beside("run")
        self.wait_until(lambda: self.calls("SUP-6"))
        cfg = drive.Config(self.root)
        with mock.patch.dict(os.environ):  # this test may itself run in a task of that name
            os.environ.pop(nightly.STEP, None)
            self.assertEqual(nightly.busy(cfg, {}), ["SUP-6 runs in Super"])
        with mock.patch.dict(os.environ, {nightly.STEP: "SUP-6"}):
            self.assertEqual(nightly.busy(cfg, {}), [])
        (self.plan / "go").touch()
        thread.join(60)


if __name__ == "__main__":
    unittest.main()
