"""The driver's own tests: scratch git repositories with bare remotes, the real gate, and a stand-in
for the ``claude`` executable (``claude_double.py``). No model, no network.

    python -m unittest discover -s scripts/orchestrator        from the superproject
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import threading
import time
import unittest
from pathlib import Path
from typing import Any
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import drive
import suites

SUPER = HERE.parents[1]
DOUBLE = [sys.executable, "-B", str(HERE / "claude_double.py")]
SUITES = {"PyApp": "PY1", "Server": "SV1", "Workspace": "SY1"}
PACKAGE = "implementation/System_V1_Implementation"
QUEUE = suites.QUEUE
PAGE = drive.QUESTIONS_PAGE
HEAD = "| Status | Id | Kind | Model | Effort | Locks | Requires | Note |\n|---|---|---|---|---|---|---|---|\n"
GATE = """
suite = "{suite}"
python = [{python!r}]
[records]
{prefix} = "implementation/System_V1_Implementation/validation"
[[step]]
name = "check"
command = ["{{python}}", "-B", "check.py"]
"""
CHECK = """
import sys
from pathlib import Path
flag = Path(".tmp/red")
print("a red test" if flag.is_file() else "all green")
sys.exit(flag.is_file())
"""
QUESTIONS = """
# Open questions

Ids go on from the closed register: the next one is `Q-C2-828`.

| Id | Question | Options (recommended first) | What waits | Asked |
|---|---|---|---|---|
| — | none is open | | | |

The end.
"""
BATCH_FILE = """
# Batch {key} — a new batch

**Goal:** something works.
**Requires:** none
**Model:** opus
**Locks:** none
**Real tier:** none
**Notes:** none

## Row {row} [todo]

`skill: none` · `risk: M`

**Files:** `x.py`
**Task:** do it
**Done when:** it is done
**Validation:**

```text
python check.py
```

**How:** with care.

## Outcome
"""


def text(raw: str, **values: str) -> str:
    raw = textwrap.dedent(raw).lstrip()
    return raw.format(**values) if values else raw


def git(repo: Path, *args: str) -> str:
    done = subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, encoding="utf-8")
    assert done.returncode == 0, f"git {args} in {repo}: {done.stderr}"
    return done.stdout.strip()


def line(ident: str, kind: str = "batch", locks: str = "-", requires: str = "-", note: str = "") -> str:
    session = "opus | high" if kind in ("batch", "plan") else "- | -"
    return f"| todo | {ident} | {kind} | {session} | {locks} | {requires} | {note} |"


def finished(row: str, **more: Any) -> dict[str, Any]:
    """A session that did its batch: the row's status set, its work committed."""
    checklist = f"{PACKAGE}/TASK_CHECKLIST.md"
    return {"replace": {checklist: [f"| {row} | todo |", f"| {row} | done |"]}, "commit": f"{row}: done", **more}


def build(root: Path) -> None:
    """The superproject with three suites, each with its own bare remote beside it."""
    work = root / "work"
    work.mkdir()
    for name, prefix in [*SUITES.items(), ("", "")]:
        repo = work / f"PlantLibrary_{name}" if name else work
        remote = root / "remotes" / f"{name or 'super'}.git"
        main = "main" if name else "master"
        git(root, "init", "-q", "--bare", "-b", main, str(remote))
        repo.mkdir(exist_ok=True)
        git(repo, "init", "-q", "-b", main)
        git(repo, "remote", "add", "origin", remote.as_posix())
        files = {".gitignore": ".tmp/\n__pycache__/\n"}
        if name:
            code = prefix[:2]
            rows = "".join(f"| {code}-V1-R-0{n} | todo | none |\n" for n in range(1, 5))
            batches = "".join(
                f"## Batch {prefix}-B0{n} — batch {n}\n\n**Primary rows:** `{code}-V1-R-0{n}`\n\n" for n in range(1, 5)
            )
            files |= {
                "check.py": text(CHECK),
                "scripts/gate.toml": text(GATE, suite=name, prefix=prefix, python=sys.executable),
                f"{PACKAGE}/TASK_CHECKLIST.md": "| ID | status | skill |\n|---|---|---|\n" + rows,
                f"{PACKAGE}/BATCH_PLAN.md": "# Plan\n\n" + batches,
                QUEUE: "# Queue\n\n" + HEAD,
            }
        else:
            listed = "".join(
                f'[submodule "PlantLibrary_{s}"]\n\tpath = PlantLibrary_{s}\n\turl = ../{s}\n' for s in SUITES
            )
            files |= {".gitmodules": listed, ".claude/settings.json": "{}\n", PAGE: text(QUESTIONS)}
            shutil.copytree(SUPER / "scripts/gate", repo / "scripts/gate", ignore=shutil.ignore_patterns("__pycache__"))
        for path, body in files.items():
            (repo / path).parent.mkdir(parents=True, exist_ok=True)
            (repo / path).write_bytes(body.encode("utf-8"))
        git(repo, "-c", "advice.addEmbeddedRepo=false", "add", "-A")
        git(repo, "commit", "-q", "-m", "the start")
        git(repo, "push", "-q", "origin", main)


class DriverCase(unittest.TestCase):
    env = {
        **{f"GIT_{role}_{what}": value for role in ("AUTHOR", "COMMITTER") for what, value in
           (("NAME", "Rig"), ("EMAIL", "rig@example.invalid"))},
        "GIT_CONFIG_COUNT": "2",
        "GIT_CONFIG_KEY_0": "core.autocrlf",
        "GIT_CONFIG_VALUE_0": "false",
        "GIT_CONFIG_KEY_1": "safe.directory",
        "GIT_CONFIG_VALUE_1": "*",
        "CLAUDECODE": "1",  # as if the driver were started from a session
        "CLAUDE_CODE_SESSION_ID": "the parent",
    }

    @classmethod
    def setUpClass(cls) -> None:
        cls.enterClassContext(mock.patch.dict(os.environ, cls.env))
        cls.master = Path(cls.enterClassContext(tempfile.TemporaryDirectory(ignore_cleanup_errors=True)))
        build(cls.master)

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name).resolve() / "rig"
        shutil.copytree(self.master, self.base)
        self.root = self.base / "work"
        for name in [*SUITES, ""]:
            remote = self.base / "remotes" / f"{name or 'super'}.git"
            git(self.repo(name) if name else self.root, "remote", "set-url", "origin", remote.as_posix())
        self.plan = self.base / "double"
        self.plan.mkdir()
        trace = self.base / "git.trace"
        patched = mock.patch.dict(os.environ, {"CLAUDE_DOUBLE": str(self.plan), "GIT_TRACE": str(trace)})
        patched.start()
        self.addCleanup(patched.stop)
        self.addCleanup(self.nothing_forbidden, trace)

    def nothing_forbidden(self, trace: Path) -> None:
        """Every git command of every test: none resets, stashes, cleans, forces or deletes."""
        ran = trace.read_text("utf-8", errors="replace") if trace.is_file() else ""
        for word in ("reset", "stash", "clean", "restore", "checkout", "rebase", "gc --prune", "branch -D"):
            self.assertNotIn(f"built-in: git {word}", ran)
        self.assertNotRegex(ran, r"git push .*(--force|-f\b|--delete|\+)")

    # ---- the rig

    def repo(self, suite: str) -> Path:
        return self.root / f"PlantLibrary_{suite}"

    def queue(self, **lanes: list[str]) -> None:
        for suite, lines in lanes.items():
            path = self.repo(suite) / QUEUE
            path.write_bytes(("# Queue\n\n" + HEAD + "\n".join(lines) + "\n").encode("utf-8"))
            self.commit(suite, "the queue")

    def commit(self, suite: str, subject: str, push: bool = True) -> str:
        repo = self.repo(suite) if suite else self.root
        git(repo, "add", "-A")
        git(repo, "commit", "-q", "-m", subject)
        if push:
            git(repo, "push", "-q", "origin", "HEAD")
        if suite and push:
            git(self.root, "commit", "-q", "-m", f"{suite}: {subject}", "--", repo.name)
            git(self.root, "push", "-q", "origin", "HEAD")
        return git(repo, "rev-parse", "HEAD")

    def acts(self, ident: str, *actions: dict[str, Any]) -> None:
        (self.plan / f"{ident}.json").write_text(json.dumps(actions), "utf-8")

    def arguments(self, *args: str) -> list[str]:
        fast = ["--poll", "0.2", "--limit-wait", "0.1"]
        return ["--root", str(self.root), "--claude", json.dumps(DOUBLE), *fast, *args]

    def drive(self, *args: str) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = drive.main(self.arguments(*args))
        return code, out.getvalue()

    def calls(self, ident: str = "") -> list[dict[str, Any]]:
        found = [json.loads(p.read_text("utf-8")) for p in sorted((self.plan / "calls").glob("*.json"))]
        return [call for call in found if ident in ("", call["id"])]

    def statuses(self, suite: str) -> dict[str, str]:
        return {x.id: x.status for x in suites.queue(suite, self.repo(suite))}

    def scratch(self, name: str) -> str:
        path = self.root / drive.SCRATCH / name
        return path.read_text("utf-8") if path.is_file() else ""

    def step(self, suite: str) -> dict[str, Any] | None:
        lanes = json.loads(self.scratch("state.json") or '{"lanes": {}}')["lanes"]
        return lanes.get(suite, {}).get("step")

    def locks(self) -> list[str]:
        folder = self.root / drive.SCRATCH / "locks"
        return sorted(p.name for p in folder.glob("*"))

    def pushed(self, suite: str) -> bool:
        repo = self.repo(suite) if suite else self.root
        branch = "main" if suite else "master"
        remote = self.base / "remotes" / f"{suite or 'super'}.git"
        return git(remote, "rev-parse", branch) == git(repo, "rev-parse", "HEAD")

    def assert_published(self, suite: str) -> None:
        self.assertTrue(self.pushed(suite), f"{suite} is not pushed")
        self.assertTrue(self.pushed(""), "master is not pushed")
        recorded = git(self.root, "ls-tree", "HEAD", f"PlantLibrary_{suite}").split()[2]
        self.assertEqual(recorded, git(self.repo(suite), "rev-parse", "HEAD"))


class OneStep(DriverCase):
    def test_a_batch_runs_is_checked_and_is_published(self) -> None:
        self.queue(PyApp=[line("PY1-B01", note="mind the gap")])
        self.acts("PY1-B01", finished("PY-V1-R-01"))
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        [call] = self.calls()
        self.assertEqual(call["cwd"], "PlantLibrary_PyApp")
        self.assertTrue(call["prompt"].startswith(f"/run-batch {PACKAGE} PY1-B01\n"), call["prompt"])
        self.assertIn("Never push", call["prompt"])
        self.assertIn("mind the gap", call["prompt"])
        given = dict(zip(call["argv"][1::2], call["argv"][2::2], strict=False))
        self.assertEqual(given["--model"], "claude-opus-5-6")
        self.assertEqual((given["--effort"], given["--permission-mode"]), ("high", "auto"))
        self.assertTrue(given["--settings"].endswith("settings.json"))
        self.assertFalse(call["nested"], "the child saw the parent session's variables")
        log = git(self.repo("PyApp"), "log", "--format=%s", "-3").splitlines()
        self.assertRegex(log[0], r"^drive: PY1-B01 done at [0-9a-f]{7}$")
        self.assertEqual(log[1], "PY-V1-R-01: done")
        work = git(self.repo("PyApp"), "rev-parse", "--short=7", "HEAD~1")
        self.assertEqual(self.statuses("PyApp"), {"PY1-B01": f"done {work}"})
        self.assertRegex(git(self.root, "log", "-1", "--format=%s"), r"^drive: PY1-B01 - PyApp [0-9a-f]{7}$")
        self.assert_published("PyApp")
        self.assertIsNone(self.step("PyApp"))
        rows = self.scratch("costs.tsv").splitlines()
        self.assertEqual(rows[0].split("\t"), drive.COSTS)
        self.assertEqual(dict(zip(drive.COSTS, rows[1].split("\t"), strict=True))["output_tokens"], "20")
        self.assertEqual(len(self.scratch("gates.tsv").splitlines()), 2)
        self.assertIn("built-in: git push origin main", (self.base / "git.trace").read_text("utf-8"))

    def test_a_failed_check_resumes_the_same_session_once(self) -> None:
        self.queue(PyApp=[line("PY1-B01")])
        half = {"write": {"x.py": "x = 1\n"}}
        self.acts("PY1-B01", half, finished("PY-V1-R-01"))
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        first, second = self.calls()
        session = first["argv"][first["argv"].index("--session-id") + 1]
        self.assertEqual(second["argv"][second["argv"].index("--resume") + 1], session)
        self.assertIn("c: 1 path(s) are not committed: x.py", second["prompt"])
        self.assert_published("PyApp")
        self.assertIn("2 runs, 1 sessions, 0.50 USD", self.drive("status")[1])

    def test_a_second_failure_stops_the_lane_and_no_other(self) -> None:
        self.queue(PyApp=[line("PY1-B01", locks="DESKTOP"), line("PY1-B02")], Workspace=[line("SY1-B01")])
        partial = {"replace": {f"{PACKAGE}/TASK_CHECKLIST.md": ["R-01 | todo", "R-01 | needs-reverify (half)"]}}
        self.acts("PY1-B01", {**partial, "commit": "half"}, {})
        self.acts("SY1-B01", finished("SY-V1-R-01"))
        code, out = self.drive("run")
        self.assertEqual(code, 1)
        self.assertIn("PY1-B01 FAILED, PyApp stands: d: PY-V1-R-01 is needs-reverify and no decision file", out)
        self.assertEqual(self.calls("PY1-B02"), [])
        self.assertEqual(self.statuses("PyApp")["PY1-B01"], "todo")
        self.assertFalse(self.pushed("PyApp"))
        self.assertEqual(self.locks(), [])
        self.assert_published("Workspace")
        # the operator lets it start again: a new session, once the tree and the remote are in order
        self.assertEqual(self.drive("ack", "PY1-B01")[0], 0)
        self.assertIn("1 commit(s) of main are not on origin", self.drive("run")[1])
        git(self.repo("PyApp"), "push", "-q", "origin", "main")
        fixed = {"replace": {f"{PACKAGE}/TASK_CHECKLIST.md": ["needs-reverify (half)", "done"]}}
        self.acts("PY1-B01", {**fixed, "commit": "whole"})
        self.acts("PY1-B02", finished("PY-V1-R-02"))
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        self.assertEqual(len({c["argv"][c["argv"].index("-n") - 1] for c in self.calls("PY1-B01")}), 2)

    def test_a_red_gate_of_the_driver_fails_the_step(self) -> None:
        self.queue(PyApp=[line("PY1-B01")])
        self.acts("PY1-B01", finished("PY-V1-R-01", write={".tmp/red": ""}), {})
        code, out = self.drive("run")
        self.assertEqual(code, 1)
        self.assertRegex(self.step("PyApp")["check"], r"^e: .*gate\.py exited 1: .*check")
        self.assertFalse(self.pushed("PyApp"))
        self.assertIn("goes on in the session", self.drive("status")[1])

    def test_a_session_error_and_a_step_without_a_commit(self) -> None:
        self.queue(PyApp=[line("PY1-B01")])
        self.acts("PY1-B01", {"exit": 1, "subtype": "error_max_turns"}, {})
        self.drive("run")
        self.assertIn("a: the session ended as error_max_turns, exit 1", self.calls()[1]["prompt"])
        self.assertIn("HEAD did not move", self.step("PyApp")["check"])

    def test_a_usage_limit_is_waited_out(self) -> None:
        self.queue(PyApp=[line("PY1-B01")])
        limited = {"exit": 1, "subtype": "error_during_execution", "result": "You've hit your weekly limit"}
        self.acts("PY1-B01", limited, limited, finished("PY-V1-R-01"))
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        self.assertIn("A usage limit stopped you", self.calls()[2]["prompt"])
        self.assertEqual(len(self.scratch("limits.log").splitlines()), 2)

    def test_a_session_past_the_wall_clock_is_ended(self) -> None:
        self.queue(PyApp=[line("PY1-B01")])
        self.acts("PY1-B01", {"until": "never"}, {"until": "never"})
        self.drive("--timeout", "1", "run")
        self.assertIn("a: the session ran past", self.step("PyApp")["check"])

    def test_an_executable_that_is_too_old_starts_nothing(self) -> None:
        self.queue(PyApp=[line("PY1-B01")])
        (self.plan / "version").write_text("2.1.201")
        self.drive("run")
        self.assertIn("need 2.1.280 or newer", self.step("PyApp")["check"])
        self.assertEqual(self.calls(), [])


class Rows(DriverCase):
    def test_a_row_held_by_a_decision_of_the_step_is_an_end(self) -> None:
        self.queue(PyApp=[line("PY1-B01")])
        checklist = {f"{PACKAGE}/TASK_CHECKLIST.md": ["R-01 | todo", "R-01 | blocked (no key)"]}
        decision = {f"{PACKAGE}/decisions/2026-12/D-1.md": "# D-1\n\nPY-V1-R-01 waits for the key.\n"}
        self.acts("PY1-B01", {"replace": checklist, "commit": "blocked"}, {"write": decision, "commit": "why"})
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        self.assertIn("PY-V1-R-01 is blocked and no decision file of this step names it", self.calls()[1]["prompt"])
        self.assertIn("left open: PY-V1-R-01 blocked (D-1)", out)

    def test_a_gated_batch_waits_for_its_plan_line(self) -> None:
        path = self.repo("PyApp") / PACKAGE / "TASK_CHECKLIST.md"
        path.write_text(path.read_text("utf-8").replace("R-01 | todo", "R-01 | gated"), "utf-8")
        self.queue(PyApp=[line("PY1-B01"), line("PY1-P01", "plan", note="release PY-V1-R-01")])
        self.acts("PY1-P01", {"replace": {f"{PACKAGE}/TASK_CHECKLIST.md": ["R-01 | gated", "R-01 | todo"]}, "commit": "p"})
        self.acts("PY1-B01", finished("PY-V1-R-01"))
        self.assertIn("none of its rows can run (PY-V1-R-01 gated)", self.drive("dry-run")[1])
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        self.assertEqual([c["id"] for c in self.calls()], ["PY1-P01", "PY1-B01"])
        self.assertTrue(self.calls()[0]["prompt"].startswith(f"/plan-batch {PACKAGE} release PY-V1-R-01\n"))

    def test_a_plan_act_must_not_write_a_line_that_can_never_start(self) -> None:
        after, own = f"{PACKAGE}/note.md", "the order |\n"
        self.queue(PyApp=[line("PY1-P01", "plan", note="the order")])
        circle = line("PY1-B01", requires="PY1-O01") + "\n" + line("PY1-O01", "operator", requires="PY1-B01", note="x")
        self.acts(
            "PY1-P01",
            {"replace": {QUEUE: [own, own + circle + "\n"]}, "commit": "a circle"},
            {"write": {after: "n\n"}, "commit": "the circle stays"},
        )
        self.drive("run", "--max-steps", "1")
        self.assertIn(f"{QUEUE}: PY1-B01 can never start: PY1-O01 is todo", self.calls()[1]["prompt"])
        self.assertIn("PY1-O01 can never start", self.step("PyApp")["check"])

    def test_a_planned_batch_needs_its_form_and_its_queue_line(self) -> None:
        self.queue(PyApp=[line("PY1-P01", "plan", note="a new batch")])
        batch = f"{PACKAGE}/batches/PY1-B05.md"
        whole = text(BATCH_FILE, key="PY1-B05", row="PY-V1-R-05")
        self.acts(
            "PY1-P01",
            {"write": {batch: whole.replace("**Model:** opus\n", "")}, "commit": "planned"},
            {
                "write": {batch: whole},
                "replace": {QUEUE: ["a new batch |\n", "a new batch |\n" + line("PY1-B05", requires="PY1-P01") + "\n"]},
                "commit": "planned well",
            },
        )
        done = {"replace": {batch: ["PY-V1-R-05 [todo]", "PY-V1-R-05 [done]"]}, "commit": "PY-V1-R-05"}
        self.acts("PY1-B05", done)
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        said = self.calls()[1]["prompt"]
        self.assertIn("PY1-B05.md: the head has no **Model:** line", said)
        self.assertIn(f"PY1-B05.md is new and {QUEUE} has no line for it", said)
        self.assertEqual(self.calls()[2]["id"], "PY1-B05")
        self.assertRegex(self.statuses("PyApp")["PY1-B05"], "^done ")


class Lanes(DriverCase):
    def test_one_lock_has_one_holder_and_lanes_without_it_run_beside(self) -> None:
        self.queue(
            PyApp=[line("PY1-B01")],
            Server=[line("SV1-B01", locks="STACK")],
            Workspace=[line("SY1-B01", locks="STACK, SCREEN")],
        )
        self.acts("PY1-B01", finished("PY-V1-R-01", until="both"))
        self.acts("SV1-B01", finished("SV-V1-R-01", until="both"))
        self.acts("SY1-B01", finished("SY-V1-R-01"))
        results: list[tuple[int, str]] = []
        thread = threading.Thread(target=lambda: results.append(self.drive("run")))
        thread.start()
        self.wait_until(lambda: len(self.calls()) == 2)
        self.assertEqual({c["id"] for c in self.calls()}, {"PY1-B01", "SV1-B01"})
        (self.plan / "both").write_text("")
        thread.join(60)
        code, out = results[0]
        self.assertEqual(code, 0, out)
        server, workspace = self.calls("SV1-B01")[0], self.calls("SY1-B01")[0]
        self.assertGreater(workspace["began"], server["ended"])
        self.assertEqual(server["locks"], ["STACK"])
        self.assertEqual(workspace["locks"], ["SCREEN", "STACK"])
        self.assertLess(out.index("SY1-B01 takes the real screen now"), out.index("SY1-B01 has ended"))
        self.assertEqual(self.locks(), [])

    def test_a_lane_waits_for_a_row_and_a_line_of_another_suite(self) -> None:
        self.queue(
            PyApp=[line("PY1-B01", requires="SV-V1-R-02, SY1-O01"), line("PY1-B02")],
            Server=[line("SV1-B02", requires="PY1-B02")],
            Workspace=[line("SY1-O01", "operator", note="sign it")],
        )
        for ident, row in (("PY1-B01", "PY-V1-R-01"), ("PY1-B02", "PY-V1-R-02"), ("SV1-B02", "SV-V1-R-02")):
            self.acts(ident, finished(row))
        dry = self.drive("dry-run")[1]
        self.assertIn("waits    PY1-B01: SV-V1-R-02 is todo; SY1-O01 is todo", dry)
        self.assertIn("starts   PY1-B02", dry)
        self.assertIn("waits    SV1-B02: PY1-B02 is todo", dry)
        self.assertIn("waits    SY1-O01: it is yours: sign it", dry)
        code, out = self.drive("run")
        self.assertEqual(code, 1)
        self.assertEqual([c["id"] for c in self.calls()], ["PY1-B02", "SV1-B02"])
        self.assertIn("SY1-O01 waits: it is yours: sign it", out)
        self.assertEqual(self.drive("ack", "SY1-O01")[0], 0)
        self.assert_published("Workspace")
        self.assertEqual(self.drive("run")[0], 0)
        self.assertEqual(self.calls()[-1]["id"], "PY1-B01")

    def test_a_server_step_that_did_not_end_keeps_the_stack(self) -> None:
        self.queue(
            Server=[line("SV1-B01", locks="STACK, DESKTOP")], Workspace=[line("SY1-B01", locks="STACK")]
        )
        self.acts("SV1-B01", {}, {})
        self.drive("run", "--lanes", "Server")
        self.assertEqual(self.locks(), ["STACK"])
        self.assertIn("SY1-B01: STACK is held by SV1-B01", self.drive("dry-run")[1])
        self.drive("ack", "SV1-B01")
        self.assertEqual(self.locks(), [])

    def test_a_lock_file_made_by_hand_holds_the_lock(self) -> None:
        self.queue(PyApp=[line("PY1-B01", locks="DESKTOP")])
        self.acts("PY1-B01", finished("PY-V1-R-01"))
        path = self.root / drive.SCRATCH / "locks" / "DESKTOP"
        path.parent.mkdir(parents=True)
        path.write_text("I am at the desktop\n")
        code, out = self.drive("run")
        self.assertIn("PY1-B01 waits: DESKTOP is held by I am at the desktop", out)
        self.assertEqual((code, self.calls(), self.locks()), (1, [], ["DESKTOP"]))
        path.unlink()
        self.assertEqual(self.drive("run")[0], 0)

    def test_what_keeps_a_lane_from_starting(self) -> None:
        self.queue(PyApp=[line("PY1-B01")], Server=[line("SV1-B01")], Workspace=[line("SY1-B01")])
        (self.repo("PyApp") / "left.txt").write_text("somebody's")
        checklist = self.repo("PyApp") / PACKAGE / "TASK_CHECKLIST.md"
        checklist.write_bytes(checklist.read_bytes().replace(b"\n", b"\r\n"))  # no change
        (self.repo("Server") / "more.txt").write_text("more")
        self.commit("Server", "not pushed", push=False)
        question = self.repo("Workspace") / drive.QUESTION
        question.parent.mkdir(parents=True)
        question.write_text("old")
        code, out = self.drive("run")
        self.assertEqual((code, self.calls()), (1, []))
        self.assertIn("PyApp starts nothing: 1 changed path(s) in the tree, first left.txt", out)
        self.assertIn("Server starts nothing: 1 commit(s) of main are not on origin", out)
        self.assertIn("Workspace starts nothing: .tmp/orchestrator/question.md is there", out)

    def test_a_broken_queue_stops_its_lane_only(self) -> None:
        self.queue(PyApp=["| todo | PY1-B01 | batch |"], Workspace=[line("SY1-B01")])
        self.acts("SY1-B01", finished("SY-V1-R-01"))
        code, out = self.drive("run")
        self.assertEqual(code, 1)
        self.assertIn("implementation/QUEUE.md: line 5: 3 cells", out)
        self.assert_published("Workspace")

    def test_max_steps_and_only(self) -> None:
        self.queue(PyApp=[line("PY1-B01"), line("PY1-B02")], Server=[line("SV1-B01")])
        self.acts("PY1-B02", finished("PY-V1-R-02"))
        self.acts("PY1-B01", finished("PY-V1-R-01"))
        self.drive("run", "--only", "PY1-B02")
        self.assertEqual([c["id"] for c in self.calls()], ["PY1-B02"])
        self.drive("run", "--max-steps", "1", "--lanes", "PyApp")
        self.assertEqual([c["id"] for c in self.calls()], ["PY1-B02", "PY1-B01"])

    def wait_until(self, holds: Any, seconds: float = 60) -> None:
        end = time.monotonic() + seconds
        while not holds():
            self.assertLess(time.monotonic(), end, "waited too long")
            time.sleep(0.05)


class Operator(DriverCase):
    def test_a_question_and_its_answer(self) -> None:
        self.queue(PyApp=[line("PY1-B01", locks="DESKTOP")])
        asked = "# Which colour | shade?\nOptions: (a) green; (b) blue\n\nThe page shows it.\n"
        self.acts("PY1-B01", {"write": {"x.py": "half"}, "question": asked}, finished("PY-V1-R-01"))
        code, out = self.drive("run")
        self.assertEqual(code, 1)
        self.assertIn("PY1-B01 WAITS for your answer", out)
        self.assertEqual(self.locks(), [])
        page = (self.root / PAGE).read_text("utf-8")
        self.assertIn("| `Q-C2-828` | Which colour / shade? | (a) green; (b) blue | PyApp, `PY1-B01` | 2", page)
        self.assertIn("the next one is `Q-C2-829`", page)
        self.assertNotIn("none is open", page)
        self.assertTrue(self.pushed(""))
        self.assertIn("The page shows it.", self.drive("status")[1])
        self.drive("run")
        self.assertEqual(len(self.calls()), 1, "a waiting lane started something")
        self.assertEqual(self.drive("answer", "PY1-B01", "(a), but darker")[0], 0)
        self.assertEqual((self.root / PAGE).read_text("utf-8"), text(QUESTIONS).replace("828", "829"))
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        self.assertIn("(Q-C2-828):\n\n(a), but darker\n", self.calls()[1]["prompt"])
        self.assertIn("--resume", self.calls()[1]["argv"])
        self.assert_published("PyApp")

    def test_an_answer_and_a_pause_reach_a_running_driver(self) -> None:
        self.queue(PyApp=[line("PY1-B01"), line("PY1-B02")], Server=[line("SV1-B01"), line("SV1-B02")])
        self.acts("PY1-B01", {"question": "Now?"}, finished("PY-V1-R-01"))
        self.acts("PY1-B02", finished("PY-V1-R-02", until="go"))
        self.acts("SV1-B01", finished("SV-V1-R-01", until="go"))
        results: list[tuple[int, str]] = []
        thread = threading.Thread(target=lambda: results.append(self.drive("run")))
        thread.start()
        Lanes.wait_until(self, lambda: (self.step("PyApp") or {}).get("phase") == "waiting")  # type: ignore[arg-type]
        told = subprocess.run(
            [sys.executable, "-B", str(HERE / "drive.py"), *self.arguments("answer", "PY1-B01", "yes")],
            capture_output=True,
            text=True,
        )
        self.assertIn("The running driver takes it up", told.stdout)
        Lanes.wait_until(self, lambda: self.calls("PY1-B02"))  # type: ignore[arg-type]
        self.drive("pause")
        (self.plan / "go").write_text("")
        thread.join(60)
        self.assertEqual(self.calls("SV1-B02"), [])
        self.assertRegex(self.statuses("Server")["SV1-B01"], "^done ")
        self.assertRegex(self.statuses("PyApp")["PY1-B02"], "^done ")
        self.assertIn("paused", results[0][1])

    def test_a_step_finished_by_hand_is_closed(self) -> None:
        self.queue(PyApp=[line("PY1-B01")])
        path = self.repo("PyApp") / PACKAGE / "TASK_CHECKLIST.md"
        self.assertIn("does not", self.drive("status")[1])
        path.write_bytes(path.read_bytes().replace(b"R-01 | todo", b"R-01 | done"))
        sha = self.commit("PyApp", "by hand", push=False)
        self.assertIn("close PY1-B01 --at <sha>", self.drive("dry-run")[1])
        self.assertEqual(self.drive("close", "PY1-B01", "--at", "HEAD~1")[0], 0)
        self.assertIn("name the last one", self.scratch("log.md"))
        code, out = self.drive("close", "PY1-B01", "--at", sha[:9])
        self.assertEqual(code, 0, out)
        self.assertEqual(self.statuses("PyApp")["PY1-B01"], f"done {sha[:7]}")
        self.assert_published("PyApp")
        self.assertEqual(self.calls(), [])

    def test_somebody_elses_commit_holds_the_push_of_master(self) -> None:
        self.queue(PyApp=[line("PY1-B01")])
        self.acts("PY1-B01", finished("PY-V1-R-01"))
        (self.root / "note.md").write_text("a note")
        self.commit("", "process: a note", push=False)
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        self.assertIn("master is not pushed: 1 commit(s) are not the driver's", out)
        self.assertTrue(self.pushed("PyApp"))
        self.assertFalse(self.pushed(""))
        self.assertIn("drive: PY1-B01 - PyApp", git(self.root, "log", "-1", "--format=%s"))
        git(self.root, "push", "-q", "origin", "master")

    def test_a_push_that_fails_is_made_up_before_the_next_step(self) -> None:
        self.queue(PyApp=[line("PY1-B01"), line("PY1-B02")])
        self.acts("PY1-B01", finished("PY-V1-R-01"))
        self.acts("PY1-B02", finished("PY-V1-R-02"))
        remote = self.base / "remotes" / "PyApp.git"
        remote.rename(remote.with_suffix(".away"))
        with mock.patch.object(drive.Driver, "lane_problems", return_value=[]):
            out = self.drive("run", "--max-steps", "1")[1]
        self.assertIn("PyApp: the push failed", out)
        remote.with_suffix(".away").rename(remote)
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        self.assert_published("PyApp")


class Restart(DriverCase):
    def driver(self) -> subprocess.Popen[str]:
        return subprocess.Popen(
            [sys.executable, "-B", str(HERE / "drive.py"), *self.arguments("run")],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )

    def test_a_session_outlives_its_driver_and_is_taken_up_again(self) -> None:
        self.queue(PyApp=[line("PY1-B01", locks="DESKTOP")])
        self.acts("PY1-B01", finished("PY-V1-R-01", until="go"))
        first = self.driver()
        Lanes.wait_until(self, lambda: self.calls() and (self.step("PyApp") or {}).get("pid"))  # type: ignore[arg-type]
        self.assertIn("another driver runs", self.drive("run")[1])
        first.kill()
        first.communicate()
        self.assertEqual(self.locks(), ["DESKTOP"])
        threading.Timer(1.0, lambda: (self.plan / "go").write_text("")).start()
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        self.assertIn("PY1-B01 was running when the driver stopped; taken up again", out)
        self.assertEqual(len(self.calls()), 1, "a second session was started")
        self.assert_published("PyApp")
        self.assertEqual(self.locks(), [])

    def test_a_session_that_died_with_the_machine_goes_on(self) -> None:
        self.queue(PyApp=[line("PY1-B01")])
        self.acts("PY1-B01", {"until": "never"}, finished("PY-V1-R-01"))
        first = self.driver()
        Lanes.wait_until(self, lambda: self.calls() and (self.step("PyApp") or {}).get("pid"))  # type: ignore[arg-type]
        first.kill()
        first.communicate()
        step = self.step("PyApp") or {}
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(step["pid"])], capture_output=True, check=True)
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        self.assertIn("This session was cut off", self.calls()[1]["prompt"])
        self.assertIn(step["session"], self.calls()[1]["argv"])


class DryRun(DriverCase):
    def test_it_prints_every_lane_and_starts_nothing(self) -> None:
        self.queue(
            PyApp=[line("PY1-B01", locks="STACK"), line("PY1-B02", locks="DESKTOP")],
            Server=[line("SV1-B01", locks="STACK"), line("SV1-B02")],
        )
        before = [git(self.repo(s), "rev-parse", "HEAD") for s in SUITES]
        code, out = self.drive("dry-run")
        self.assertEqual(code, 0)
        self.assertIn("PyApp\n  starts   PY1-B01  batch, opus/high, locks STACK", out)
        self.assertIn("next     PY1-B02 waits: PY1-B01 comes first, one step at a time in a suite", out)
        self.assertIn("Server\n  waits    SV1-B01: STACK is held by PY1-B01\n  starts   SV1-B02", out)
        self.assertIn("Workspace\n  starts   nothing: no open line", out)
        self.assertEqual(before, [git(self.repo(s), "rev-parse", "HEAD") for s in SUITES])
        self.assertEqual((self.calls(), self.step("PyApp")), ([], None))
        self.assertIn("Every open line can start in its turn.", out)
        one = self.drive("dry-run", "PY1-B02")[1]
        self.assertIn(f"/run-batch {PACKAGE} PY1-B02", one)
        self.assertIn("--permission-mode auto", one)

    def test_a_line_is_not_its_repeat_and_a_circle_is_named(self) -> None:
        self.queue(
            PyApp=[
                line("PY1-B01"),
                line("PY1-O01", "operator", requires="PY1-B01", note="listen"),
                line("PY1-B01.2", requires="PY1-O01"),
                line("PY1-B02", requires="PY1-O02"),
                line("PY1-O02", "operator", requires="PY1-B02, PY1-B01", note="look"),
            ],
            Server=[line("SV1-B01", requires="PY1-P09")],
        )
        out = self.drive("dry-run")[1]
        self.assertEqual(
            [row.strip() for row in out.splitlines() if row.startswith("  never")],
            [
                "never    PY1-B02: PY1-O02 is todo",
                "never    PY1-O02: PY1-B02 is todo",
                "never    SV1-B01: no queue has the line PY1-P09",
            ],
        )


KIT_EMITTER = """
import { readFileSync, writeFileSync } from 'node:fs';
const version = readFileSync('design/DESIGN_VERSION.md', 'utf-8').match(/\\d+\\.\\d+\\.\\d+/)[0];
writeFileSync('design/stacks/qt-qss/generated/tokens.py', `# Configuration: ${version}\\n`);
"""
CONFIGURATION = "# C\n\n| Design version | `{v}` — the log |\n| `decisions/` | up to `{v}` |\n| Local | {local} |\n"
PIN = """
# Pin

| Kit path | `../../kit` |
| Design version | `1.0.0` |
| Configuration source | `PlantLibrary_SharedContracts/design/` @ `{sha}` (1.0.0 BINDING; synced copy) |
| Kit ref | `v1` |
| Last upgrade task | `PY-9` (design 0.9.0 → 1.0.0); before it `PY-8` |
| Pinned on | `2026-01-01` |
"""


class Repin(DriverCase):
    def design(self, version: str, **more: str) -> str:
        repo = self.repo("SharedContracts")
        files = {
            "design/CONFIGURATION.md": CONFIGURATION.format(v=version, local="canonical"),
            "design/DESIGN_VERSION.md": f"# {version}\n",
            "design/tokens.json": "{}\n",
            "design/contracts/pages/desktop/A.md": "desktop\n",
            "design/contracts/pages/web/B.md": f"web {version}\n",
            f"design/decisions/{version}.md": "why\n",
            **more,
        }
        for path, body in files.items():
            (repo / path).parent.mkdir(parents=True, exist_ok=True)
            (repo / path).write_bytes(body.encode("utf-8"))
        git(repo, "add", "-A")
        git(repo, "commit", "-q", "-m", version)
        return git(repo, "rev-parse", "--short=7", "HEAD")

    def setUp(self) -> None:
        super().setUp()
        kit = self.base / "kit"
        for path, body in {
            "anchoring-kit/emitters/emit-stack.mjs": KIT_EMITTER,
            **{f"{part}/README.md": "x" for part in ("gallery", "tools", "template")},
            "package.json": '{"dependencies": {}}',
        }.items():
            (kit / path).parent.mkdir(parents=True, exist_ok=True)
            (kit / path).write_text(body, "utf-8")
        git(kit, "init", "-q")
        git(kit, "add", "-A")
        git(kit, "commit", "-q", "-m", "kit")
        git(kit, "tag", "v1")
        self.repo("SharedContracts").mkdir()
        git(self.repo("SharedContracts"), "init", "-q", "-b", "main")
        sha = self.design("1.0.0")
        client = self.repo("PyApp") / "design"
        shutil.copytree(self.repo("SharedContracts") / "design", client)
        shutil.rmtree(client / "contracts/pages/web")
        for path, body in {
            "CONFIGURATION.md": CONFIGURATION.format(v="1.0.0", local="mine") + f"\nSynced at `{sha}` (`1.0.0`; first)\n",
            "conformance/CONSUMED_DESIGN.md": text(PIN, sha=sha),
            "stacks/qt-qss/generated/tokens.py": "# Configuration: 1.0.0\n",
        }.items():
            (client / path).parent.mkdir(parents=True, exist_ok=True)
            (client / path).write_bytes(body.encode("utf-8"))
        self.queue(PyApp=[line("PY1-R01", "repin", note="1.1.0")])

    def test_a_version_only_step_is_taken_without_a_session(self) -> None:
        sha = self.design("1.1.0")
        self.assertIn("starts   PY1-R01  repin, no session", self.drive("dry-run")[1])
        code, out = self.drive("run")
        self.assertEqual((code, self.calls()), (0, []), out)
        design = self.repo("PyApp") / "design"
        self.assertEqual((design / "stacks/qt-qss/generated/tokens.py").read_text(), "# Configuration: 1.1.0\n")
        self.assertTrue((design / "decisions/1.1.0.md").is_file())
        self.assertFalse((design / "contracts/pages/web").exists(), "a platform this client does not carry")
        pin = (design / "conformance/CONSUMED_DESIGN.md").read_text("utf-8")
        self.assertIn(f"@ `{sha}` (1.1.0 BINDING; PY1-R01, version only, by the driver; before it `", pin)
        self.assertIn("| Last upgrade task | `PY1-R01` (design 1.0.0 → 1.1.0", pin)
        self.assertIn("before it `PY-9` (design 0.9.0 → 1.0.0) |", pin)
        local = (design / "CONFIGURATION.md").read_text("utf-8")
        self.assertIn("| Design version | `1.1.0` — the log |", local)
        self.assertIn("| Local | mine |", local)
        self.assertIn(f"Synced at `{sha}` (`1.1.0`; PY1-R01", local)
        self.assertRegex(git(self.repo("PyApp"), "log", "-2", "--format=%s"), rf"PY1-R01: re-pin to design 1.1.0 \(SharedContracts {sha}\)")
        self.assert_published("PyApp")

    def test_a_step_with_something_to_build_is_refused_before_a_write(self) -> None:
        self.design("1.1.0", **{"design/contracts/pages/desktop/A.md": "desktop, new\n"})
        self.assertEqual(self.drive("run")[0], 1)
        self.assertIn("changes design/contracts/pages/desktop/A.md; plan a batch", self.step("PyApp")["check"])
        self.assertEqual(git(self.repo("PyApp"), "status", "--porcelain"), "")


class Files(unittest.TestCase):
    PREFIXES = {"PY1": PACKAGE}

    def parse(self, *lines: str) -> list[suites.Line]:
        return suites.parse_queue("PyApp", HEAD + "\n".join(lines), self.PREFIXES)

    def test_a_line_and_its_repeat(self) -> None:
        first, again = self.parse(line("PY1-B14", locks="STACK, DESKTOP", requires="`PY1-B15`, PY-V1-X-01"), line("PY1-B14.2"))
        self.assertEqual((first.locks, first.requires), (("STACK", "DESKTOP"), ("PY1-B15", "PY-V1-X-01")))
        self.assertEqual((again.id, again.key, again.prefix), ("PY1-B14.2", "PY1-B14", "PY1"))

    def test_a_wrong_line_is_named(self) -> None:
        for bad, why in {
            line("PY1-B14").replace("todo", "doing"): "the status is 'doing'",
            line("PY1-B14").replace("todo", "done"): "the status is 'done'",
            line("PY1-B14").replace("opus", "haiku"): "model 'haiku'",
            line("PY1-B14").replace("high", "low"): "effort 'low'",
            line("PY1-B14", locks="SCREEN, GPU"): "unknown lock 'GPU'",
            line("PY1-B14", "plan", note="x"): "has the form <prefix>-P<nn>",
            line("PY1-P14", "plan"): "says in its note",
            line("XX1-B14"): "no package for the prefix XX1",
        }.items():
            with self.assertRaisesRegex(suites.QueueError, re.escape(why)):
                self.parse(bad)
        with self.assertRaisesRegex(suites.QueueError, "stands twice"):
            self.parse(line("PY1-B14"), line("PY1-B14"))

    def test_a_status_changes_one_cell_and_no_line_ending(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "QUEUE.md"
            body = "# Q\r\n\r\n" + HEAD.replace("\n", "\r\n") + line("PY1-B01") + "\r\n" + line("PY1-B02") + "\r\n"
            path.write_bytes(body.encode())
            suites.set_status(path, "PY1-B02", "done 1234567")
            want = body.replace("| todo | PY1-B02", "| done 1234567 | PY1-B02")
            self.assertEqual(path.read_bytes().decode(), want)

    def test_the_form_of_a_batch_file(self) -> None:
        good = text(BATCH_FILE, key="PY1-B05", row="PY-V1-R-05")
        cases = {
            good: "",
            good.replace("# Batch PY1-B05", "# Batch PY1-B06"): "the first line is not",
            good.replace("**Locks:** none", "**Locks:** GPU"): "**Locks:** is none, or of",
            good.replace("**Model:** opus", "**Model:** opus/sol"): "**Model:** is one word",
            good.replace("[todo]", "[open]"): "not of the form '## Row",
            good.replace("**Done when:** it is done\n", ""): "has no **Done when:** line",
            good.replace("python check.py\n", ""): "no command block",
            good.replace("## Outcome\n", ""): "no '## Outcome'",
        }
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "PY1-B05.md"
            for body, why in cases.items():
                path.write_text(body, "utf-8")
                found = suites.batch_file_problems(path)
                self.assertTrue(any(why in one for one in found) if why else not found, (why, found))


if __name__ == "__main__":
    unittest.main()
