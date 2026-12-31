"""What the driver writes for people: ``NOW.md``, the findings pages, the lines after a sign-off. On the
rig of ``test_drive.py``: scratch repositories, the real gate, a stand-in for ``claude``.

    python -m unittest discover -s scripts/orchestrator        from the superproject
"""

from __future__ import annotations

import os
import time
import unittest
from pathlib import Path
from typing import Any
from unittest import mock

import test_drive as rig
from test_drive import PACKAGE, QUEUE, finished, git, line
from test_lanes import LanesCase

import drive
import findings
import now
import suites

REPORT = "```text\nBatch: {key}\nFor review: {review}\nNeeds you: {needs}\nFindings:\n{lines}\n```\n"
DECISION = f"{PACKAGE}/decisions/2026-12/D-2026-12-24-90.md"


def report(key: str, *lines: str, review: str = "none", needs: str = "none") -> str:
    return REPORT.format(key=key, review=review, needs=needs, lines="\n".join(lines) or "none")


def finding(number: int, suite: str = "PyApp", level: str = "P2", batch: str = "PY1-B01") -> str:
    return f"F-{batch}-{number:02d} | {suite} | {level} | the list is not sorted | app/api.py:12"


class PagesCase(LanesCase):
    def page(self) -> str:
        return (self.root / now.NAME).read_text("utf-8")

    def section(self, title: str) -> str:
        """One section of the page as it stands."""
        return self.page().split(f"## {title}", 1)[1].split("\n## ", 1)[0]

    def findings(self, suite: str) -> list[str]:
        return list(findings.listed(self.repo(suite)))

    def line(self, suite: str, ident: str) -> suites.Line:
        return next(x for x in suites.queue(suite, self.repo(suite)) if x.id == ident)


class OperatorLines(PagesCase):
    def test_a_batch_does_not_wait_for_an_operator_line_and_its_row_comes_back_after_it(self) -> None:
        self.queue(
            PyApp=[
                line("PY1-O01", "operator", note="listen once with Narrator"),
                line("PY1-B01", locks="DESKTOP", requires="PY1-O01"),
                line("PY1-B02"),
            ]
        )
        self.acts("PY1-B01", {"write": {DECISION: "# One leg is open\n\nPY-V1-R-01 [sign-off]: PY1-O01\n"}, "commit": "the rest"})
        self.acts("PY1-B02", finished("PY-V1-R-02"))
        self.assertIn("yours    PY1-O01 is open: PY1-B01 does not wait for it", self.drive("dry-run")[1])
        self.drive("run")
        [call] = self.calls("PY1-B01")
        self.assertIn("- PY1-O01: listen once with Narrator", call["prompt"])
        self.assertIn("the step does not wait for it", call["prompt"])
        again = self.line("PyApp", "PY1-B01.2")
        self.assertEqual((again.requires, again.locks, again.state), (("PY1-O01",), ("DESKTOP",), "todo"))
        self.assertNotIn("PY1-O51", self.statuses("PyApp"), "the act has its line already")
        self.assertRegex(self.statuses("PyApp")["PY1-B02"], "^done ", "nothing waited")
        mine = self.section("Yours, when you like")
        self.assertIn("`PY1-O01`: listen once with Narrator (unlocks `PY1-B01.2`). Then `ack PY1-O01`", mine)
        self.acts("PY1-B01.2", finished("PY-V1-R-01"))
        self.drive("ack", "PY1-O01")
        self.assertEqual(self.drive("run")[0], 0)
        self.assertNotIn("does not wait", self.calls("PY1-B01.2")[0]["prompt"])

    def test_a_sign_off_question_ends_the_step_with_the_row_open_and_a_decision_file(self) -> None:
        self.queue(PyApp=[line("PY1-B01"), line("PY1-B02")])
        self.acts(
            "PY1-B01",
            {"question": "Do you accept the new look? [sign-off]\nOptions: (a) recommended: yes; (b) no\n"},
            {"write": {DECISION: "# The look\n\nPY-V1-R-01 waits for a sign-off: validation/look.png [sign-off]\n"}, "commit": "left"},
        )
        self.acts("PY1-B02", finished("PY-V1-R-02"))
        self.drive("run")
        first, second = self.calls("PY1-B01")
        self.assertIn("--resume", second["argv"])
        self.assertIn("so your question gets no answer. Leave the row that needs it open", second["prompt"])
        states = self.statuses("PyApp")
        self.assertRegex(states["PY1-B01"], "^done ")
        self.assertRegex(states["PY1-B02"], "^done ")
        ask, again = self.line("PyApp", "PY1-O51"), self.line("PyApp", "PY1-B01.2")
        self.assertIn(f"your sign-off of PY-V1-R-01: what to look at stands in {DECISION}", ask.note)
        self.assertEqual((again.requires, again.model), (("PY1-O51",), "opus"))
        self.assertEqual([x.id for x in suites.queue("PyApp", self.repo("PyApp"))], ["PY1-B01", "PY1-O51", "PY1-B01.2", "PY1-B02"])
        self.assert_published("PyApp")
        self.assertNotIn("PY1-B01 asks", git(self.root, "log", "--format=%s"), "no line on the page of open questions")

    def test_a_second_question_and_one_about_money_wait(self) -> None:
        ask = {"question": "Do you accept it? [sign-off]\nOptions: (a) recommended: yes; (b) no\n"}
        both = {"question": "Do you accept the price? [sign-off] [money]\nOptions: (a) recommended: yes; (b) no\n"}
        self.queue(PyApp=[line("PY1-B01")], Server=[line("SV1-B01")])
        self.acts("PY1-B01", ask, ask)
        self.acts("SV1-B01", both)
        self.drive("run", "--answer-recommended")
        self.assertEqual((self.step("PyApp") or {})["phase"], "waiting")
        self.assertEqual((len(self.calls("PY1-B01")), len(self.calls("SV1-B01"))), (2, 1))
        self.assertIn("`PY1-B01` asks: Do you accept it? [sign-off]", self.section("Waits for you"))

    def test_a_sign_off_question_that_waits_since_an_older_driver_is_taken_up(self) -> None:
        self.queue(PyApp=[line("PY1-B01")])
        self.acts("PY1-B01", {"question": "Is it good? [sign-off]\nOptions: (a) recommended: yes; (b) no\n"})
        with mock.patch.object(drive, "marks", return_value={"money"}):  # it asked the operator each time
            self.drive("run")
        self.assertEqual((self.step("PyApp") or {})["phase"], "waiting")
        self.acts("PY1-B01", {"write": {DECISION: "# Open\n\nPY-V1-R-01 [sign-off]\n"}, "commit": "left"})
        self.drive("run")
        self.assertRegex(self.statuses("PyApp")["PY1-B01"], "^done ")
        self.assertIn("none is open", (self.root / rig.PAGE).read_text("utf-8"))


class FindingsPages(PagesCase):
    def test_a_report_s_findings_stand_on_the_page_of_the_suite_that_has_to_act(self) -> None:
        self.queue(PyApp=[line("PY1-B01"), line("PY1-B01.2")])
        lines = [finding(1), finding(2, "Server"), finding(3, "superproject")]
        self.acts("PY1-B01", {"commit": "part", "write": {DECISION: "PY-V1-R-01 waits\n"}, "result": report("PY1-B01", *lines)})
        self.acts("PY1-B01.2", finished("PY-V1-R-01", result=report("PY1-B01.2", finding(1))))
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.findings("PyApp"), ["F-PY1-B01-01", "F-PY1-B01.2-01"], "a second run counts from 01 again")
        self.assertEqual(self.findings("Server"), ["F-PY1-B01-02"])
        self.assertEqual(git(self.repo("Server"), "log", "-1", "--format=%s"), "drive: findings F-PY1-B01-02")
        self.assert_published("Server")
        self.assertEqual(self.statuses("PyApp").keys(), {"PY1-B01", "PY1-B01.2"}, "two lines of P2 need no plan act")
        self.assertIn("PyApp 2; Server 1; Super 1, which has no lane", self.page())

    def test_the_findings_of_a_plan_act_reach_the_page_and_a_wrong_line_is_said(self) -> None:
        self.queue(PyApp=[line("PY1-P01", "plan", note="plan it")])
        wrong = "Server | P2 | no id | app/x.py"
        lines = [finding(1, batch="PY1-P01"), finding(2, "Server", batch="PY1-P01"), wrong]
        self.acts("PY1-P01", {"write": {"implementation/P/journal/a.md": "a\n"}, "commit": "planned", "result": report("PY1-P01", *lines)})
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        self.assertEqual((self.findings("PyApp"), self.findings("Server")), (["F-PY1-P01-01"], ["F-PY1-P01-02"]))
        self.assertIn(f"PY1-P01: a finding of its report is on no page, it has not the form of run-batch §6: {wrong}", self.scratch("log.md"))
        self.assertEqual(len(self.calls("PY1-P01")), 1, "the plan act is not held up")

    def test_the_superproject_s_page_is_its_own_lane_s(self) -> None:
        self.superproject(line("SUP-O01", "operator", note="look"))
        self.queue(PyApp=[line("PY1-B01")])
        self.acts("PY1-B01", finished("PY-V1-R-01", result=report("PY1-B01", finding(1, "superproject", "P1"))))
        self.drive("run")
        self.assertEqual(list(findings.listed(self.root)), ["F-PY1-B01-01"])
        self.assertTrue(self.pushed(""))
        self.assertIn("Super 1 (1 of P0 or P1): enough for a task, which nobody queues by itself", self.page())

    def test_five_lines_or_one_of_p1_get_a_plan_line_after_the_running_step(self) -> None:
        self.queue(PyApp=[line("PY1-B01"), line("PY1-B02"), line("PY1-B03")], Server=[line("SV1-B01")])
        first = [finding(n) for n in range(1, 5)]
        self.acts("PY1-B01", finished("PY-V1-R-01", result=report("PY1-B01", *first, finding(5, "Server", "P1"))))
        self.acts("PY1-B02", finished("PY-V1-R-02", result=report("PY1-B02", finding(1, batch="PY1-B02"))))
        self.acts("SV1-B01", finished("SV-V1-R-01", until="never"))
        self.drive("run", "--only", "PY1-B01")
        self.assertNotIn("PY1-P51", self.statuses("PyApp"), "four lines of P2")
        self.drive("run", "--only", "PY1-B02")
        self.assertEqual(list(self.statuses("PyApp")), ["PY1-B01", "PY1-B02", "PY1-P51", "PY1-B03"])
        self.assertEqual(list(self.statuses("Server")), ["SV1-P51", "SV1-B01"], "an idle lane: before its first open line")
        plan = self.line("PyApp", "PY1-P51")
        self.assertEqual((plan.kind, plan.model, plan.locks), ("plan", "opus", ()))

        # the act has to empty the page
        page = f"{self.repo('PyApp').name}/{findings.PAGE}"
        some = (self.root / page).read_text("utf-8").split("- F-")
        self.acts("PY1-P51", {"write": {findings.PAGE: some[0] + "- F-" + some[1]}, "commit": "four of five"}, {})
        self.drive("run", "--only", "PY1-P51")
        self.assertIn(f"/plan-batch {PACKAGE} Findings: every line of {findings.PAGE}", self.calls("PY1-P51")[0]["prompt"])
        self.assertIn(f"{findings.PAGE} still has F-PY1-B01-01", (self.step("PyApp") or {})["check"])

    def test_a_page_with_an_open_plan_line_gets_no_second_one(self) -> None:
        self.queue(PyApp=[line("PY1-B01"), line("PY1-B02")])
        for n in (1, 2):
            key = f"PY1-B0{n}"
            self.acts(key, finished(f"PY-V1-R-0{n}", result=report(key, finding(1, level="P0", batch=key))))
        self.drive("run", "--only", "PY1-B01,PY1-B02")
        self.assertEqual([ident for ident in self.statuses("PyApp") if "-P" in ident], ["PY1-P51"])

    def test_a_stop_in_the_middle_of_the_closing_commit_is_made_good(self) -> None:
        self.queue(PyApp=[line("PY1-B01")])
        left = {DECISION: "PY-V1-R-01 [sign-off]\n"}
        self.acts("PY1-B01", {"write": left, "commit": "left", "result": report("PY1-B01", finding(1, level="P1"))})
        real = drive.git

        def stopped(repo: Path, *args: str) -> str:
            if args[0] == "commit" and "done at" in args[3]:
                raise drive.GitError("the machine went down")
            return real(repo, *args)

        with mock.patch.object(drive, "git", stopped):
            self.drive("run")
        state = self.root / drive.SCRATCH / "state.json"
        state.write_text(state.read_text("utf-8").replace('"phase": "failed"', '"phase": "running"'), "utf-8")
        self.drive("run", "--only", "PY1-B01")
        self.assertEqual(list(self.statuses("PyApp")), ["PY1-B01", "PY1-O51", "PY1-B01.2", "PY1-P51"])
        self.assertEqual(self.findings("PyApp"), ["F-PY1-B01-01"])
        self.assert_published("PyApp")
        self.assertEqual(git(self.repo("PyApp"), "status", "--porcelain"), "")


class NowPage(PagesCase):
    def test_a_dry_step_writes_the_page(self) -> None:
        self.queue(
            PyApp=[line("PY1-O01", "operator", note="listen"), line("PY1-B01.2", requires="PY1-O01"), line("PY1-B02")],
            Server=[line("SV1-O01", "operator", requires="SV1-B01", note="look"), line("SV1-B01", requires="PY1-B02")],
        )
        path = self.repo("Workspace") / QUEUE
        whole = path.read_text("utf-8")
        path.write_text(whole + "| todo | SY1-B01 |\n", "utf-8")
        self.drive("dry-run")
        self.assertIn("Workspace: its queue cannot be read, the lane stands", self.section("Waits for you"))
        self.assertNotIn("Workspace", self.section("Idle lanes"))
        path.write_text(whole, "utf-8")
        (self.repo("Workspace") / "left.txt").write_text("somebody's")
        self.drive("dry-run")
        self.assertIn("The driver does not run.", self.page())
        self.assertIn("No step runs.", self.section("Runs"))
        self.assertIn("Workspace starts nothing: 1 changed path(s) in the tree, first left.txt", self.section("Waits for you"))
        mine = self.section("Yours, when you like")
        self.assertIn("- `PY1-O01`: listen (unlocks `PY1-B01.2`). Then `ack PY1-O01`", mine)
        self.assertIn("later: 1 more, whose turn has not come", mine)
        idle = self.section("Idle lanes")
        self.assertIn("PyApp: `PY1-B02` is next", idle)
        self.assertIn("Server: `SV1-B01` waits: PY1-B02 is todo", idle)
        self.assertIn("No nightly has run yet.", self.section("Last night"))
        self.assertEqual(git(self.root, "status", "--porcelain", "--ignore-submodules=all"), "", "the page is not tracked")

    def test_it_says_what_runs_and_what_was_decided_until_it_is_reviewed(self) -> None:
        self.queue(PyApp=[line("PY1-B01", locks="DESKTOP")], Server=[line("SV1-B01")])
        self.acts("PY1-B01", {"question": "Which colour?\nOptions: (a) recommended: green; (b) blue\n"}, {
            **finished("PY-V1-R-01", until="go"),
            "write": {DECISION: "# Green it is\n\nTaken by the session, for review.\n"},
            "result": report("PY1-B01", review="the button is\n  green now", needs="look at the drop"),
        })  # fmt: skip
        self.acts("SV1-B01", {}, {})
        thread, results = self.beside("run", "--answer-recommended")
        self.wait_until(lambda: len(self.calls("PY1-B01")) == 2)
        self.wait_until(lambda: "`SV1-B01` failed" in self.page())
        self.assertIn("The driver runs since", self.page())
        self.assertRegex(self.section("Runs"), r"- PyApp: `PY1-B01`, batch, since \d\d:\d\d, locks DESKTOP\n")
        self.assertIn('Then `answer SV1-B01 "<what to do>"`, or `ack SV1-B01`', self.section("Waits for you"))
        (self.plan / "go").touch()
        thread.join(90)
        done = self.section("Decided in your name")
        for said in (
            "`PY1-B01`: Which colour? Answered: recommended: green (`.tmp/orchestrator/questions/PY1-B01.md`)",
            f"`PY1-B01`: Green it is (`PlantLibrary_PyApp/{DECISION}`)",
            "`PY1-B01`: the button is green now",
            "`PY1-B01` says you are needed: look at the drop",
        ):
            self.assertIn(said, done)
        self.assertIn("The driver does not run.", self.page())
        self.assertIn("Green it is", self.drive("reviewed")[1], "it prints what it takes off the page")
        self.assertIn("Nothing.", self.section("Decided in your name"))
        now.note(self.root / drive.SCRATCH, "PY1-B09", "a later one")
        self.assertIn("a later one", self.drive("now")[1])

    def test_a_session_that_writes_nothing_for_half_an_hour_is_named(self) -> None:
        home = self.base / "home"
        step: dict[str, Any] = {"phase": "running", "pid": 1, "session": "abc", "begun": time.time() - 5000}
        with mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(home)}):
            self.assertEqual(now.silent(step), step["begun"])
            sub = home / "projects" / "G--x" / "abc" / "subagents" / "agent.jsonl"
            sub.parent.mkdir(parents=True)
            main = home / "projects" / "G--x" / "abc.jsonl"
            for path, age in ((main, 4000), (sub, 60)):
                path.write_text("{}\n")
                os.utime(path, (time.time() - age,) * 2)
            for folder in (sub.parent, sub.parent.parent):
                os.utime(folder, (time.time() - 4000,) * 2)
            self.assertEqual(now.silent(step), 0.0, "a subagent of it is at work")
            os.utime(sub, (time.time() - 3000,) * 2)
            self.assertAlmostEqual(now.silent(step), time.time() - 3000, delta=60)
            self.assertIn("**Silent since", now.running("PyApp", {**step, "id": "PY1-B01", "kind": "batch"}))
            self.assertEqual(now.silent({**step, "gate_since": time.time()}), 0.0, "the driver's gate runs")

    def test_the_driver_s_gate_is_named_and_is_no_silence(self) -> None:
        (self.repo("PyApp") / "check.py").write_text(rig.text(rig.HOLD), "utf-8")
        self.queue(PyApp=[line("PY1-B01")])
        hold = self.root / ".tmp" / "hold"
        hold.parent.mkdir(exist_ok=True)
        hold.touch()
        self.acts("PY1-B01", finished("PY-V1-R-01"))
        with mock.patch.object(now, "SILENT_S", 0.0):
            thread, results = self.beside("run")
            self.wait_until(lambda: (self.root / now.NAME).is_file() and "the driver's gate runs since" in self.page())
            self.assertNotIn("Silent since", self.page())
            hold.unlink()
            thread.join(60)
        self.assertEqual(results[0][0], 0, results[0][1])

    def test_a_page_that_says_nothing_new_is_not_written_again(self) -> None:
        self.assertTrue(now.write(self.root, f"# Now\n\n{now.STAMP} on 2026-12-24 10:00, x\n\nA\n"))
        self.assertFalse(now.write(self.root, f"# Now\n\n{now.STAMP} on 2026-12-24 10:05, x\n\nA\n"))
        self.assertTrue(now.write(self.root, f"# Now\n\n{now.STAMP} on 2026-12-24 10:05, x\n\nB\n"))


del LanesCase, PagesCase  # their own tests run where they are defined

if __name__ == "__main__":
    unittest.main()
