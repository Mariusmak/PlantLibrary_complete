"""The gate's own tests: the real ``gate.py`` as a process, over small suites on disk.

    python -m unittest discover -s scripts/gate        from the superproject

Standard library, except that the interpreter needs pytest: the gate starts the real one. Each
suite lies in a temporary folder outside the repository, as the harness checks' self-tests do.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import textwrap
import time
import unittest
from pathlib import Path
from unittest import mock

GATE = Path(__file__).resolve().parent / "gate.py"
PYTEST_STEP = """
[[step]]
name = "pytest"
kind = "pytest"
paths = ["tests"]
processes = {processes}
test_timeout = 60
quarantine = "tests/quarantine.txt"
[step.env]
APP_DATA = "{{scratch}}/app-data"
"""


class GateCase(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(folder.cleanup)
        self.suite = Path(folder.name).resolve()
        self.write("tests/quarantine.txt", "# none\n")

    def write(self, name: str, text: str) -> None:
        path = self.suite / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(text), encoding="utf-8")

    def settings(self, body: str) -> None:
        head = f"suite = 'Small'\npython = [{sys.executable!r}]\n"
        self.write("scripts/gate.toml", head + body)

    def pytest_suite(self, processes: int = 2, more: str = "", **files: str) -> None:
        self.settings(PYTEST_STEP.format(processes=processes) + more)
        for name, text in files.items():
            self.write(f"tests/{name}.py", text)

    def gate(self, *args: str, **env: str) -> tuple[int, str]:
        done = subprocess.run(
            [sys.executable, "-B", str(GATE), *args],
            cwd=self.suite,
            env={**os.environ, "PLANTLIBRARY_GATE_FREE_GB": "0", **env},
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual("", done.stderr)
        self.assertLessEqual(len(done.stdout.splitlines()), 25, done.stdout)
        return done.returncode, done.stdout

    def record(self) -> dict:
        text = (self.suite / ".tmp/gate/record.json").read_text(encoding="utf-8")
        return json.loads(text)

    def last_step(self) -> dict:
        return self.record()["steps"][-1]


class Verdicts(GateCase):
    def test_every_step_runs_after_a_red_one_and_the_verdict_is_red(self) -> None:
        self.settings(
            """
            [[step]]
            name = "first"
            command = ["{python}", "-c", "print('the reason'); raise SystemExit(3)"]
            [[step]]
            name = "second"
            command = ["{python}", "-c", "print('fine')"]
            """.replace("            ", "")
        )
        code, out = self.gate()
        self.assertEqual(1, code)
        self.assertIn("FAIL first", out)
        self.assertIn("the reason", out)
        self.assertIn("PASS second", out)
        self.assertIn("GATE RED", out.splitlines()[-1])
        self.assertEqual(["red", "green"], [s["state"] for s in self.record()["steps"]])

    def test_green_suite_ends_with_0_and_writes_the_batch_record(self) -> None:
        self.pytest_suite(
            more='[records]\nAB1 = "package/validation"\n',
            test_one="def test_a(): pass\n",
            test_two="import pytest\ndef test_b(): pytest.skip('no')\n",
        )
        code, out = self.gate("--record", "AB1-B07")
        self.assertEqual(0, code, out)
        text = (self.suite / "package/validation/AB1-B07_gate.json").read_text("utf-8")
        data = json.loads(text)
        self.assertEqual(("green", 0, "AB1-B07"), (data["verdict"], data["exit"], data["key"]))
        step = data["steps"][-1]
        self.assertEqual((1, 1, 2), (step["passed"], step["skipped"], step["files"]))

    def test_other_settings_run_their_steps_and_the_suite_s_file_stays(self) -> None:
        self.settings("[[step]]\nname = 'own'\ncommand = ['no-such-program']\n[[real]]\nname = 'live'\ncommand = ['x']\n")
        own = (self.suite / "scripts/gate.toml").read_bytes()
        step = "[[step]]\nname = 'other'\ncommand = ['{python}', '-c', 'print(1)']\n"
        with tempfile.TemporaryDirectory() as folder:
            other = Path(folder, "checks.toml")
            other.write_text(f"suite = 'Small'\npython = [{sys.executable!r}]\n{step}", encoding="utf-8")
            code, out = self.gate("--full", "--settings", str(other))
            self.assertEqual((0, ["other"]), (code, [s["name"] for s in self.record()["steps"]]), out)
            code, out = self.gate("--settings", str(other), "--real", "live")
            self.assertEqual(2, code, out)
        self.assertEqual(own, (self.suite / "scripts/gate.toml").read_bytes())
        self.assertIn("no gone.toml here", self.gate("--settings", "gone.toml")[1])

    def test_forty_reds_still_fit_the_output_and_all_are_in_the_record(self) -> None:
        self.pytest_suite(
            test_many="""
                import pytest
                @pytest.mark.parametrize("n", range(40))
                def test_n(n): assert n < 0
                """
        )
        code, out = self.gate()
        self.assertEqual(1, code)
        self.assertIn("more in the record", out)
        self.assertIn("none was run again alone", out)
        self.assertEqual(40, len(self.last_step()["red"]))
        self.assertFalse(self.last_step()["green_alone"])

    def test_a_collection_error_is_red(self) -> None:
        self.pytest_suite(test_broken="import no_such_module\n")
        code, out = self.gate()
        self.assertEqual(1, code)
        self.assertIn("No module named 'no_such_module'", out)
        self.assertEqual(["tests/test_broken.py"], list(self.last_step()["red"]))

    def test_each_process_has_its_own_folder_and_the_performance_cores(self) -> None:
        body = """
            import os, pathlib
            def test_folder():
                folder = pathlib.Path(os.environ["APP_DATA"])
                assert folder.is_dir() and not any(folder.iterdir())
                (folder / "library.db").write_text("mine")
                print("CPUS", os.process_cpu_count())
                assert ".tmp" in folder.parts
            """
        self.pytest_suite(processes=1, test_one=body, test_two=body)
        toml = (self.suite / "scripts/gate.toml").read_text("utf-8")
        self.write("scripts/gate.toml", 'cores = "performance"\n' + toml)
        code, out = self.gate()
        self.assertEqual(0, code, out)
        sys.path.insert(0, str(GATE.parent))
        import gate

        mask = gate.performance_mask()
        expected = f"{mask.bit_count()} performance-core" if mask else "all"
        self.assertEqual(expected, self.record()["cores"])


class Quarantine(GateCase):
    def listed(self, body: str, line: str) -> tuple[int, str]:
        self.pytest_suite(test_q=body)
        self.write("tests/quarantine.txt", f"tests/test_q.py::{line}\n")
        return self.gate()

    def test_a_listed_red_is_expected(self) -> None:
        code, out = self.listed("def test_a(): assert 0\n", "test_a | a cause | ROW-1")
        self.assertEqual(0, code, out)
        self.assertIn("1 quarantined", out)

    def test_a_listed_test_that_passes_is_red_until_its_line_goes(self) -> None:
        code, out = self.listed("def test_a(): pass\n", "test_a | a cause | ROW-1")
        self.assertEqual(1, code)
        self.assertIn("listed, but passes", out)

    def test_a_listed_test_that_is_skipped_or_gone_is_red(self) -> None:
        body = "import pytest\ndef test_a(): pytest.skip('no')\n"
        self.assertIn("listed, but skipped", self.listed(body, "test_a | c | ROW-1")[1])
        code, out = self.listed("def test_b(): pass\n", "test_a | c | ROW-1")
        self.assertEqual(1, code)
        self.assertIn("not among the tests run", out)

    def test_only_the_exact_test_is_expected_to_fail(self) -> None:
        body = "def test_a(): assert 0\ndef test_ab(): assert 0\n"
        code, _ = self.listed(body, "test_a | c | ROW-1")
        self.assertEqual(1, code)
        self.assertEqual(["tests/test_q.py::test_ab"], list(self.last_step()["red"]))

    def test_a_line_without_an_owner_row_cannot_run(self) -> None:
        code, out = self.listed("def test_a(): assert 0\n", "test_a | a cause")
        self.assertEqual(2, code)
        self.assertIn("quarantine.txt:1", out)


class EndedProcesses(GateCase):
    def test_a_hung_and_a_crashed_test_are_red_and_the_rest_of_the_file_runs(self) -> None:
        self.pytest_suite(
            processes=1,
            test_end="""
                import os, subprocess, sys, time
                def test_before(): pass
                def test_hangs():
                    child = [sys.executable, "-c", "import time; time.sleep(120)"]
                    process = subprocess.Popen(child)
                    open("child.pid", "w").write(str(process.pid))
                    time.sleep(120)
                def test_hangs_not(): pass
                def test_crashes(): os._exit(9)
                def test_after(): pass
                """,
        )
        toml = (self.suite / "scripts/gate.toml").read_text("utf-8")
        self.write("scripts/gate.toml", toml.replace("= 60", "= 3"))
        started = time.monotonic()
        code, _ = self.gate()
        self.assertEqual(1, code)
        self.assertLess(time.monotonic() - started, 60)
        step = self.last_step()
        self.assertEqual(3, step["passed"])
        red = {node.split("::")[1]: why for node, why in step["red"].items()}
        self.assertEqual({"test_hangs", "test_crashes"}, set(red))
        self.assertIn("time limit", red["test_hangs"])
        self.assertIn("exit 9", red["test_crashes"])
        log = (self.suite / ".tmp/gate/pytest/000.log").read_text("utf-8")
        self.assertIn("in test_hangs", log)  # the stack of the hang
        if os.name == "nt":
            pid = (self.suite / "child.pid").read_text()
            query = ["tasklist", "/FI", f"PID eq {pid}", "/NH"]
            alive = subprocess.run(query, capture_output=True).stdout
            self.assertNotIn(b"python", alive)  # nothing it started outlives it

    def test_a_listed_hang_is_expected_and_a_named_limit_holds(self) -> None:
        self.pytest_suite(
            more='[step.timeouts]\n"tests/test_h.py::test_hangs" = 2\n',
            test_h="import time\ndef test_hangs(): time.sleep(120)\ndef test_b(): pass\n",
        )
        self.write("tests/quarantine.txt", "tests/test_h.py::test_hangs | hangs | ROW-1\n")
        code, out = self.gate()
        self.assertEqual(0, code, out)
        self.assertIn("1 passed, 0 skipped, 1 quarantined", out)


class UnderLoad(GateCase):
    LOAD = """
        from pathlib import Path
        def test_load():
            seen = Path("seen")
            first = not seen.exists()
            seen.touch()
            assert not first
        """

    def test_a_red_that_is_green_alone_passes_and_is_counted(self) -> None:
        self.pytest_suite(test_l=self.LOAD)
        for times in (1, 2, 3):
            (self.suite / "seen").unlink(missing_ok=True)
            code, out = self.gate()
            self.assertEqual(0, code, out)
            self.assertIn(f"red in the crowd, green alone, {times} in 14 days", out)
            self.assertEqual(times == 3, "put it on the list" in out)
            self.assertEqual(1, self.record()["red_in_crowd_green_alone"])
            self.assertEqual(1, self.last_step()["red_in_crowd_green_alone"])
        self.assertIn("tests/test_l.py::test_load", self.last_step()["green_alone"])
        kept = list((self.suite / ".tmp/gate/green_alone").glob("*.log"))
        self.assertTrue(kept)
        self.assertIn("assert not True", kept[0].read_text("utf-8"))

    def test_one_process_is_no_load_so_its_red_stands(self) -> None:
        self.pytest_suite(processes=1, test_l=self.LOAD)
        self.assertEqual(1, self.gate()[0])

    def test_a_file_that_measures_time_runs_after_the_others(self) -> None:
        other = "import time\ndef test_x(): time.sleep(1); open(__name__, 'w')\n"
        timed = "import os\ndef test_t(): assert {'test_b', 'test_c'} <= set(os.listdir())\n"
        self.pytest_suite(test_a=timed, test_b=other, test_c=other)
        toml = (self.suite / "scripts/gate.toml").read_text("utf-8")
        alone = 'alone = ["tests/test_a.py"]\nprocesses = 3'
        self.write("scripts/gate.toml", toml.replace("processes = 2", alone))
        code, out = self.gate()
        self.assertEqual(0, code, out)
        self.assertNotIn("green alone", out)

    def test_a_red_that_needs_its_file_s_order_stays_red(self) -> None:
        self.pytest_suite(
            test_o="state = []\ndef test_a(): state.append(1)\ndef test_b(): assert not state\n"
        )
        self.assertEqual(1, self.gate()[0])


class Together(GateCase):
    """Files that do not load the window share a process; a verdict comes from a green group or a file's own process."""

    PID = "import os\ndef test_p(): open(f'pid-{__name__}', 'w').write(str(os.getpid()))\n"

    def suite_of(self, more: str = "", settings: str = "", **files: str) -> tuple[int, str]:
        self.write("app/window.py", "")
        self.write("app/shell.py", "import app.window\n")
        together = f'[step.together]\nnot_importing = ["app.window"]\n{more}'
        self.pytest_suite(more=together, **files)
        path = self.suite / "scripts/gate.toml"
        path.write_text(path.read_text("utf-8").replace("processes = 2", f"processes = 2\n{settings}"), "utf-8")
        return self.gate()

    def pids(self) -> dict[str, str]:
        return {path.name.removeprefix("pid-test_"): path.read_text() for path in self.suite.glob("pid-*")}

    def shares(self) -> list[list[str]]:
        """The files that ran in one process with another."""
        by: dict[str, list[str]] = {}
        for name, pid in self.pids().items():
            by.setdefault(pid, []).append(name)
        return sorted(sorted(names) for names in by.values() if len(names) > 1)

    def test_files_share_a_process_and_those_that_load_the_window_do_not(self) -> None:
        code, out = self.suite_of(
            test_a=self.PID,
            test_b=self.PID,
            test_c=self.PID,
            test_window=f"import app.window\n{self.PID}",
            test_shell=f"def test_s():\n    from app import shell\n{self.PID}",
            test_types=f"from typing import TYPE_CHECKING\nif TYPE_CHECKING:\n    import app.window\n{self.PID}",
        )
        self.assertEqual(0, code, out)
        self.assertEqual([["a", "b", "c", "types"]], self.shares())
        step = self.last_step()
        self.assertEqual((7, 6, 1, 4), tuple(step[k] for k in ("passed", "files", "groups", "files_in_groups")))
        self.assertNotIn("apart", step)
        self.assertIn("6 files, 2 processes, 4 files in 1 groups", out)
        durations = json.loads((self.suite / ".tmp/gate/pytest_durations.json").read_text("utf-8"))
        self.assertEqual(6, len(durations))

    def test_a_conftest_that_loads_the_window_counts_for_its_folder(self) -> None:
        self.write("tests/gui/conftest.py", "def pytest_configure():\n    import app.shell\n")
        self.write("tests/gui/test_d.py", self.PID)
        self.write("tests/gui/test_e.py", self.PID)
        code, out = self.suite_of(test_a=self.PID, test_b=self.PID)
        self.assertEqual(0, code, out)
        self.assertEqual([["a", "b"]], self.shares())

    def test_only_what_the_suite_lets_share_does(self) -> None:
        self.pytest_suite(test_a=self.PID, test_b=self.PID)
        self.assertEqual(0, self.gate()[0])
        self.assertEqual([], self.shares())

    def test_a_group_is_no_larger_than_the_suite_says(self) -> None:
        code, out = self.suite_of("files = 2\n", **{f"test_{name}": self.PID for name in "abcde"})
        self.assertEqual(0, code, out)
        self.assertEqual([["a", "b"], ["c", "d"]], self.shares())

    def test_the_named_the_timed_and_the_listed_files_stay_by_themselves(self) -> None:
        self.write("tests/own.txt", "tests/test_named.py | it leaves the clock changed\n")
        self.suite_of('apart = "tests/own.txt"\n', 'alone = ["tests/test_timed.py"]', **{
            f"test_{name}": self.PID for name in ("a", "b", "named", "timed", "listed")
        })
        self.write("tests/quarantine.txt", "tests/test_listed.py::test_p | a cause | ROW-1\n")
        code, out = self.gate()
        self.assertEqual(1, code)
        self.assertIn("listed, but passes", out)
        self.assertEqual([["a", "b"]], self.shares())

    def test_what_a_file_leaves_behind_makes_no_red_and_is_said(self) -> None:
        code, out = self.suite_of(
            test_a="import os\ndef test_a(): os.environ['LEFT'] = '1'\n",
            test_b="import os\ndef test_b(): assert 'LEFT' not in os.environ\n",
            test_c=self.PID,
        )
        self.assertEqual(0, code, out)
        step = self.last_step()
        self.assertEqual({}, step["red"])
        self.assertEqual({}, step["green_alone"])
        self.assertEqual(["tests/test_b.py::test_b"], list(step["red_in_group_green_alone"]))
        self.assertEqual(["tests/test_a.py", "tests/test_b.py", "tests/test_c.py"], step["apart"][0]["files"])
        self.assertEqual(3, step["passed"])
        self.assertIn("1 of them run again file by file", out)
        self.assertIn("its file belongs on the list", out)

    def test_what_is_red_in_its_own_process_is_red(self) -> None:
        code, _ = self.suite_of(test_a=self.PID, test_b="def test_b(): assert 0\n", test_c="import no_such_module\n")
        self.assertEqual(1, code)
        step = self.last_step()
        self.assertEqual({"tests/test_b.py::test_b", "tests/test_c.py"}, set(step["red"]))
        self.assertEqual({}, step["red_in_group_green_alone"])

    def test_a_red_that_shows_at_a_neighbour_is_not_lost(self) -> None:
        """B is at fault, and in the group A's test is red for it: A alone is green, so B has to run alone too."""
        self.write("tests/conftest.py", """
            import sys, pytest
            @pytest.fixture(autouse=True)
            def clean():
                yield
                assert not sys.__dict__.pop("opened", None)
            """)
        code, _ = self.suite_of(test_a="def test_a(): pass\n", test_b="import sys\nsys.opened = 1\ndef test_b(): pass\n")
        self.assertEqual(1, code)
        self.assertEqual(["tests/test_b.py::test_b"], list(self.last_step()["red"]))
        self.assertEqual(["tests/test_a.py::test_a"], list(self.last_step()["red_in_group_green_alone"]))

    def test_a_process_that_ends_badly_proves_none_of_its_files(self) -> None:
        crash = "import os\ndef test_x(): os._exit(9)\n"
        code, _ = self.suite_of(test_a=self.PID, test_b=crash, test_c="def test_c(): assert 0\n")
        self.assertEqual(1, code)
        self.assertEqual({"tests/test_b.py::test_x", "tests/test_c.py::test_c"}, set(self.last_step()["red"]))
        self.assertEqual(1, self.last_step()["passed"])
        at_exit = "import atexit, os\ndef test_x(): atexit.register(os._exit, 9)\n"
        self.write("tests/test_b.py", at_exit)
        self.write("tests/test_c.py", self.PID)
        self.assertEqual(1, self.gate()[0])
        self.assertEqual(["tests/test_b.py::<pytest>"], list(self.last_step()["red"]))

    def test_a_green_that_needs_its_neighbour_is_red_in_a_full_gate(self) -> None:
        code, out = self.suite_of(
            test_a="import os\ndef test_a(): os.environ['LEFT'] = '1'\n",
            test_b="import os\ndef test_b(): assert 'LEFT' in os.environ\n",
        )
        self.assertEqual(0, code, out)
        self.assertEqual(1, self.gate("--full")[0])
        self.assertEqual(["tests/test_b.py::test_b"], list(self.last_step()["red"]))
        self.assertNotIn("groups", self.last_step())

    def test_a_changed_file_runs_by_itself_and_a_quick_gate_groups_nothing(self) -> None:
        def git(*args: str) -> None:
            who = ["-c", "user.name=t", "-c", "user.email=t@example.invalid"]
            subprocess.run(["git", *who, *args], cwd=self.suite, check=True, capture_output=True)

        self.write(".gitignore", ".tmp/\n__pycache__/\n.pytest_cache/\npid-*\n")
        self.suite_of("", 'skip_if_only = ["*.md"]', **{f"test_{name}": self.PID for name in "abc"})
        self.assertEqual([["a", "b", "c"]], self.shares())
        git("init", "-q")
        git("add", ".")
        git("commit", "-q", "-m", "first")
        git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.write("tests/test_c.py", f"{self.PID}\n# changed\n")
        self.assertEqual(0, self.gate()[0])
        self.assertEqual([["a", "b"]], self.shares())
        self.write("tests/test_b.py", f"{self.PID}\n# changed\n")
        self.write("tests/test_a.py", f"{self.PID}\n# changed\n")
        self.assertEqual(0, self.gate("--quick")[0])
        self.assertEqual([], self.shares())

    def test_wrong_settings_do_not_run(self) -> None:
        for more, said in (
            ("", ""),
            ('apart = "tests/no.txt"\n', "no.txt does not exist"),
            ('apart = "tests/own.txt"\n', "test_gone.py, which does not exist"),
            ("size = 3\n", "together belongs to"),
        ):
            self.write("tests/own.txt", "tests/test_gone.py | a reason\n")
            code, out = self.suite_of(more, test_a=self.PID, test_b=self.PID)
            self.assertEqual(2 if said else 0, code, out)
            self.assertIn(said, out)
        (self.suite / "app/window.py").unlink()  # the suite renamed it: no file would load it any more
        (self.suite / "scripts/gate.toml").write_text(
            (self.suite / "scripts/gate.toml").read_text("utf-8").replace("size = 3\n", ""), "utf-8"
        )
        code, out = self.gate()
        self.assertEqual(2, code, out)
        self.assertIn("app.window, which is not here", out)


class RunnersUnderLoad(GateCase):
    """A red of Vitest, Playwright or Gradle is run once more alone, as a red of pytest is. A stand-in
    for each runner is red in its first run and does in the second what the test says."""

    def runner(self, name: str, command: list[str], first: str, again: int = 0) -> tuple[int, str]:
        self.write(name, f"""
            import sys
            from pathlib import Path
            calls = Path("calls")
            seen = calls.read_text().splitlines() if calls.exists() else []
            calls.write_text("\\n".join([*seen, " ".join(sys.argv[1:])]))
            if seen:
                raise SystemExit({again})
            print({first!r})
            raise SystemExit(1)
            """)
        (self.suite / "calls").unlink(missing_ok=True)
        self.settings(f"[[step]]\nname = 'web'\ncommand = {command!r}\n")
        return self.gate()

    def calls(self) -> list[str]:
        return (self.suite / "calls").read_text("utf-8").splitlines()

    VITEST = ["{python}", "x/vitest.mjs", "run", "tests/live", "--minWorkers=1", "--maxWorkers=8", "--bail=0"]
    RED = " FAIL  tests/a.test.tsx > the page > saves\n FAIL  tests/b.test.ts [ tests/b.test.ts ]\n"

    def test_vitest_runs_the_red_files_again_alone(self) -> None:
        code, out = self.runner("x/vitest.mjs", self.VITEST, self.RED)
        self.assertEqual(0, code, out)
        self.assertEqual("run tests/a.test.tsx tests/b.test.ts --bail=0 --minWorkers=1 --maxWorkers=1", self.calls()[1])
        self.assertIn("red in the crowd, green alone, 1 in 14 days: tests/a.test.tsx > the page > saves", out)
        self.assertEqual((2, 2), (self.record()["red_in_crowd_green_alone"], len(self.last_step()["green_alone"])))

    def test_a_red_that_stays_red_alone_is_red_and_named(self) -> None:
        code, out = self.runner("x/vitest.mjs", self.VITEST, self.RED, again=1)
        self.assertEqual((1, 2), (code, len(self.calls())))
        self.assertEqual({"tests/a.test.tsx > the page > saves", "tests/b.test.ts"}, set(self.last_step()["red"]))
        self.assertEqual(0, self.record()["red_in_crowd_green_alone"])
        self.assertIn("red alone too", out)

    def test_what_names_no_test_or_more_than_a_test_is_not_run_again(self) -> None:
        many = "".join(f" FAIL  tests/a{n}.test.ts > x\n" for n in range(11))
        for first in ("no test is named", self.RED + "Unhandled Errors", many):
            with self.subTest(first=first[-20:]):
                self.assertEqual(1, self.runner("x/vitest.mjs", self.VITEST, first)[0])
                self.assertEqual(1, len(self.calls()))

    def test_playwright_runs_the_red_test_again_alone(self) -> None:
        red = "  1) [mocked] \u203a e2e\\plan.spec.ts:12:3 \u203a the plan \u203a opens \u2500\u2500\u2500\n"
        command = ["{python}", "@playwright/test/cli.js", "test", "--project=mocked"]
        code, out = self.runner("@playwright/test/cli.js", command, red + red)
        self.assertEqual(0, code, out)
        self.assertEqual("test e2e/plan.spec.ts:12 --project=mocked --workers=1", self.calls()[1])
        self.assertEqual(["e2e/plan.spec.ts:12 the plan \u203a opens"], list(self.last_step()["green_alone"]))

    GRADLE = ["{root}/gradlew.bat", "testDebugUnitTest", "--rerun", "--continue", "--console=plain"]

    def gradle(self, more: str = "") -> tuple[int, str]:
        self.write("gradlew.bat", f'@"{sys.executable}" "%~dp0gradle.py" %*\n')
        report = '<testsuite><testcase name="syncs" classname="a.b.SyncTest"><failure/></testcase>'
        report += '<testcase name="ok" classname="a.b.SyncTest"/></testsuite>'
        self.write("core/data/build/test-results/testDebugUnitTest/TEST-a.b.SyncTest.xml", report)
        return self.runner("gradle.py", self.GRADLE, "> Task :core:data:testDebugUnitTest FAILED\n" + more)

    def test_gradle_runs_the_red_classes_again_alone(self) -> None:
        code, out = self.gradle()
        self.assertEqual(0, code, out)
        want = ":core:data:testDebugUnitTest --rerun --tests a.b.SyncTest --continue --console=plain"
        self.assertEqual(want, self.calls()[1])
        self.assertIn(":core:data a.b.SyncTest.syncs", self.last_step()["green_alone"])

    def test_a_gradle_task_that_is_no_test_stands(self) -> None:
        self.assertEqual(1, self.gradle("> Task :app:compileDebugKotlin FAILED\n")[0])
        self.assertEqual(1, len(self.calls()))


class KnownFindings(GateCase):
    def lint(self, *found: str) -> tuple[int, str]:
        script = f"[print('Would change:', f) for f in {list(found)!r}]; exit({bool(found)})"
        self.write("lint.py", script)
        self.settings(
            "[[step]]\nname = 'lint'\ncommand = ['{python}', 'lint.py']\n"
            "finding = '^Would change: (.+)$'\nknown = 'known.txt'\n"
        )
        self.write("known.txt", "a/one.py\na/two.py | debt | ROW-1\n")
        return self.gate()

    def test_the_findings_must_be_exactly_the_known_ones(self) -> None:
        self.assertEqual(0, self.lint("a\\one.py", "a/two.py")[0])
        code, out = self.lint("a/one.py", "a/two.py", "a/three.py")
        self.assertEqual((1, True), (code, "new: a/three.py" in out))
        code, out = self.lint("a/one.py")
        self.assertEqual((1, True), (code, "gone, remove its line: a/two.py" in out))


class PackageFilesOnly(GateCase):
    """``skip_if_only``: a step is light when the work changed nothing else."""

    LIGHT = """
[[step]]
name = "other"
command = ["{python}", "-c", "print(1)"]
skip_if_only = ["implementation/**", "*.md"]
"""

    def git(self, *args: str) -> str:
        who = ["-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "core.autocrlf=false"]
        done = subprocess.run(["git", *who, *args], cwd=self.suite, check=True, capture_output=True, text=True)
        return done.stdout.strip()

    def work(self, **files: str) -> str:
        for name, body in files.items():
            self.write(name.replace("__", "/").replace("_md", ".md").replace("_py", ".py"), body)
        self.git("add", "-A")
        self.git("commit", "-qm", "x")
        return self.git("rev-parse", "HEAD")

    def setUp(self) -> None:
        super().setUp()
        self.pytest_suite(
            test_package="def test_p(): pass\n",
            test_app="def test_a(): pass\n",
            test_listed="def test_l(): assert 0\n",
            more='',
        )
        toml = (self.suite / "scripts/gate.toml").read_text("utf-8")
        keys = 'skip_if_only = ["implementation/**", "*.md"]\nlight = ["tests/test_package.py"]\n'
        keys += 'alone = ["tests/test_app.py"]\n'
        self.write("scripts/gate.toml", toml.replace("test_timeout = 60\n", "test_timeout = 60\n" + keys) + self.LIGHT)
        self.write("tests/quarantine.txt", "tests/test_listed.py::test_l | a cause | ROW-1\n")
        self.write(".gitignore", ".tmp/\n__pycache__/\n")
        self.git("init", "-q", "-b", "main")
        self.base = self.work(app_py="x = 1\n", implementation__a_md="a\n")
        self.git("update-ref", "refs/remotes/origin/main", self.base)

    def light(self, *args: str) -> bool:
        code, out = self.gate(*args)
        self.assertEqual(0, code, out)
        steps = self.record()["steps"]
        self.assertEqual([1 if steps[0].get("light") else 3], [steps[0]["files"]])
        self.assertEqual(steps[0].get("light"), steps[1].get("light"))
        self.assertEqual(bool(steps[0].get("light")), "light (package files only)" in out)
        return bool(steps[0].get("light"))

    def test_package_files_run_the_light_list_and_a_product_file_runs_all(self) -> None:
        self.assertFalse(self.light(), "nothing changed: a whole run")
        self.work(implementation__p__b_md="b\n", README_md="r\n")
        self.assertTrue(self.light())
        self.assertTrue(self.light("--base", self.base))
        self.assertFalse(self.light("--full"))
        durations = json.loads((self.suite / ".tmp/gate/pytest_durations.json").read_text("utf-8"))
        self.assertEqual(3, len(durations))
        self.assertTrue(self.light())
        durations = json.loads((self.suite / ".tmp/gate/pytest_durations.json").read_text("utf-8"))
        self.assertEqual(3, len(durations), "a light run forgot the other files' times")
        self.work(app_py="x = 2\n")
        self.assertFalse(self.light())

    def test_what_is_not_committed_counts_and_line_endings_do_not(self) -> None:
        self.work(implementation__b_md="b\n")
        (self.suite / "app.py").write_bytes(b"x = 1\r\n")
        self.assertTrue(self.light())
        (self.suite / "app.py").write_bytes(b"x = 3\n")
        self.assertFalse(self.light())
        (self.suite / "app.py").write_bytes(b"x = 1\n")
        self.write("new.py", "")
        self.assertFalse(self.light())

    def test_neither_a_push_nor_a_late_base_hides_a_product_commit(self) -> None:
        self.git("rm", "-q", "app.py")
        self.git("commit", "-qm", "moved away")
        late = self.git("rev-parse", "HEAD")
        self.work(implementation__b_md="b\n")
        self.assertFalse(self.light("--base", late), "origin/main still lacks the first commit")
        self.git("update-ref", "refs/remotes/origin/main", late)
        self.assertTrue(self.light())
        self.assertFalse(self.light("--base", self.base), "it was pushed, and is the step's all the same")
        self.git("update-ref", "-d", "refs/remotes/origin/main")
        self.assertFalse(self.light(), "nothing to compare with")
        self.assertEqual(2, self.gate("--base", "no-such-commit")[0])

    def test_a_folder_below_is_no_root_file(self) -> None:
        self.work(docs__a_md="a\n")
        self.assertFalse(self.light())

    def test_wrong_settings_do_not_run(self) -> None:
        for body in (
            "[[step]]\nname = 'a'\ncommand = ['x']\nskip_if_only = ['a']\nlight = ['b']\n",
            "[[step]]\nname = 'a'\ncommand = ['x']\n[[real]]\nname = 'b'\ncommand = ['x']\nskip_if_only = ['a']\n",
        ):
            self.settings(body)
            self.assertEqual(2, self.gate()[0])


class Quick(GateCase):
    """``--quick``: the checks that are not tests, whole; of the tests those of the change and of the rows."""

    git, work = PackageFilesOnly.git, PackageFilesOnly.work

    def setUp(self) -> None:
        super().setUp()
        self.pytest_suite(
            more='[[step]]\nname = "lint"\ncommand = ["{python}", "-c", "print(1)"]\n'
                 '[records]\nAB1 = "implementation/P/validation"\n',
            test_store="from app.db import (\n    other,\n    store,\n)\ndef test_s(): assert store.X\n",
            test_patched="def test_p(): assert 'app.db.store.X'\n",
            test_view="import app.view\ndef test_v(): pass\n",
            test_view_colours="def test_c(): pass\n",
            test_named="def test_n(): pass\n",
            test_other="import app.db.storehouse\ndef test_o(): pass\n",
            test_package="def test_k(): pass\n",
            test_listed="def test_l(): assert 0\n",
        )
        toml = (self.suite / "scripts/gate.toml").read_text("utf-8")
        keys = 'test_timeout = 60\nskip_if_only = ["implementation/**"]\nlight = ["tests/test_package.py"]\n'
        self.write("scripts/gate.toml", toml.replace("test_timeout = 60\n", keys))
        self.write("tests/quarantine.txt", "tests/test_listed.py::test_l | a cause | ROW-1\n")
        self.write("tests/conftest.py", "import sys; sys.path.insert(0, '.')\n")
        for name in ("db/store", "db/other", "db/storehouse", "view", "db/__init__", "__init__"):
            self.write(f"app/{name}.py", "X = 1\n")
        self.write("implementation/P/batches/AB1-B02.md", "# Batch AB1-B02\n\n**Files:** `tests/test_named.py`, `tests/gone.py`\n")
        self.write("implementation/P/BATCH_PLAN.md", "## Batch AB1-B01 \u2014 old\n\n**Primary rows:** `AB-V1-X-01`\n\n## Batch AB1-B03\n")
        self.write("implementation/P/TASK_CHECKLIST.md", "| AB-V1-X-01 | todo | `tests/test_named.py` |\n| AB-V1-X-02 | todo | tests/test_other.py |\n")
        self.write(".gitignore", ".tmp/\n__pycache__/\n")
        self.git("init", "-q", "-b", "main")
        self.work()
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")

    def ran(self, *args: str) -> set[str]:
        """The test files of a quick gate that is green."""
        code, out = self.gate("--quick", *args)
        self.assertEqual(0, code, out)
        self.assertIn("GATE GREEN  Small, quick tier", out)
        tests, lint = self.record()["steps"]
        self.assertEqual(("lint", "green", None), (lint["name"], lint["state"], lint.get("quick")))
        self.assertTrue(tests["quick"])
        return {Path(name).stem.removeprefix("test_") for name in tests.get("ran", [])}

    def test_the_tests_of_a_touched_module_run_and_no_other(self) -> None:
        self.work(app__db__store_py="X = 2\n")
        self.assertEqual({"store", "patched"}, self.ran())
        self.write("app/view.py", "X = 2\n")  # not committed
        self.assertEqual({"store", "patched", "view", "view_colours"}, self.ran())

    def test_a_touched_test_and_the_files_the_rows_name_run(self) -> None:
        self.work(tests__test_other_py="def test_o(): assert 1\n")
        self.assertEqual({"other"}, self.ran())
        self.assertEqual({"other", "named"}, self.ran("AB1-B02"))
        self.assertEqual({"other", "named"}, self.ran("AB1-B01"), "a batch in the old three files")

    def test_package_files_run_the_light_list_and_nothing_changed_runs_none(self) -> None:
        self.assertEqual(set(), self.ran())
        self.work(implementation__P__STATE_md="s\n")
        self.assertEqual({"package"}, self.ran())
        self.work(app__view_py="X = 3\n")
        self.assertEqual({"package", "view", "view_colours"}, self.ran())

    def test_a_red_is_red_and_the_whole_gate_still_runs_all(self) -> None:
        self.work(tests__test_other_py="def test_o(): assert 0\n")
        self.assertEqual(1, self.gate("--quick")[0])
        self.work(tests__test_other_py="def test_o(): pass\n")
        self.assertEqual(0, self.gate()[0])
        self.assertEqual((8, None), (self.record()["steps"][0]["files"], self.record()["steps"][0].get("quick")))
        durations = self.suite / ".tmp/gate/pytest_durations.json"
        self.assertEqual({"other"}, self.ran())
        self.assertEqual(8, len(json.loads(durations.read_text("utf-8"))), "a quick run forgot the others' times")

    def test_more_files_than_the_limit_are_said(self) -> None:
        for n in range(45):
            self.write(f"tests/test_many_{n}.py", "import app.view\ndef test_m(): pass\n")
        self.work()
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.work(app__view_py="X = 3\n")
        ran = self.ran("--processes", "8")
        self.assertEqual(40, len(ran))
        self.assertLessEqual({"view", "view_colours"}, ran, "the module's own come first")
        self.assertIn("40 of 47 files that touch the change", self.record()["steps"][0]["note"])

    def test_a_record_of_a_batch_says_that_the_gate_was_quick(self) -> None:
        self.assertEqual({"named"}, self.ran("AB1-B02", "--record", "AB1-B02"))
        text = (self.suite / "implementation/P/validation/AB1-B02_gate.json").read_text("utf-8")
        self.assertEqual("quick", json.loads(text)["tier"])

    def test_the_key_of_a_plan_act_or_a_task_names_no_rows(self) -> None:
        self.work(app__view_py="X = 2\n")
        for key in ("AB1-P72", "AB1-P72.2", "SUP-13"):
            self.assertEqual(self.ran(), self.ran(key), key)

    def test_what_a_quick_gate_does_not_take(self) -> None:
        for args in (("--quick", "--full"), ("--quick", "AB1-B09"), ("--quick", "ZZ1-B01"), ("--quick", "ZZ1-P01"), ("--quick", "AB1-72")):
            self.assertEqual(2, self.gate(*args)[0], args)

    def command(self, command: list[str], changed: str) -> str:
        """The command a quick gate runs in the step's place after ``changed``; empty: left out."""
        for name in ("x/vitest.mjs", "@playwright/test/cli.js", "gradle.py"):
            self.write(name, "import sys; open('.tmp/ran', 'w').write(' '.join(sys.argv[1:]))\n")
        self.write("gradlew.bat", f'@"{sys.executable}" "%~dp0gradle.py" %*\n')
        self.settings(f"[[step]]\nname = 'web'\ncommand = {command!r}\n[records]\nAB1 = 'implementation/P/validation'\n")
        self.write("core/data/build.gradle.kts", "")
        self.work()
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.write(changed, "changed\n")
        (self.suite / ".tmp/ran").unlink(missing_ok=True)
        code, out = self.gate("--quick")
        self.assertEqual(0, code, out)
        self.write(changed, "")
        ran = self.suite / ".tmp/ran"
        return ran.read_text("utf-8") if ran.exists() else ""

    def test_the_other_runners_run_the_part_of_the_change(self) -> None:
        vitest = ["{python}", "x/vitest.mjs", "run", "--maxWorkers=8"]
        self.assertEqual("related src/a.ts --run --passWithNoTests --maxWorkers=8", self.command(vitest, "src/a.ts"))
        self.assertEqual("", self.command(vitest, "docs/a.md"))
        playwright = ["{python}", "@playwright/test/cli.js", "test", "--project=mocked"]
        self.assertEqual("test e2e/a.spec.ts --project=mocked --pass-with-no-tests", self.command(playwright, "e2e/a.spec.ts"))
        self.assertEqual("", self.command(playwright, "src/b.ts"))
        gradle = ["{root}/gradlew.bat", "testDebugUnitTest", "--rerun", "--continue"]
        self.assertEqual(":core:data:testDebugUnitTest --rerun --continue", self.command(gradle, "core/data/src/A.kt"))
        self.assertEqual("", self.command(gradle, "docs/b.md"))
        self.assertEqual("testDebugUnitTest --rerun --continue", self.command(gradle, "settings.gradle.kts"))
        assemble = ["{root}/gradlew.bat", ":app:assembleDebug"]
        self.assertEqual(":app:assembleDebug", self.command(assemble, "docs/c.md"), "no test step: whole")

    def test_a_red_of_a_quick_gate_s_other_runner_is_run_again_alone(self) -> None:
        self.write("x/vitest.mjs", f"""
            import sys
            from pathlib import Path
            calls = Path(".tmp/calls")
            seen = calls.read_text() if calls.exists() else ""
            calls.write_text(seen + " ".join(sys.argv[1:]) + "\\n")
            print({RunnersUnderLoad.RED!r})
            raise SystemExit(not seen)
            """)
        self.settings(f"[[step]]\nname = 'web'\ncommand = {RunnersUnderLoad.VITEST!r}\n")
        self.work()
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.write("src/a.ts", "changed\n")
        code, out = self.gate("--quick")
        self.assertEqual(0, code, out)
        first, second = (self.suite / ".tmp/calls").read_text("utf-8").splitlines()
        self.assertTrue(first.startswith("related src/a.ts"), first)
        self.assertEqual("run tests/a.test.tsx tests/b.test.ts --bail=0 --minWorkers=1 --maxWorkers=1", second)
        self.assertEqual((True, 2), (self.last_step()["quick"], self.record()["red_in_crowd_green_alone"]))


class RealTier(GateCase):
    """A real-tier step that is asked for runs, and one that ran no test is never green."""

    git, work = PackageFilesOnly.git, PackageFilesOnly.work
    STEP = "[[step]]\nname = 'a'\ncommand = ['{python}', '-c', '0']\n"

    def real(self, *steps: str) -> None:
        self.settings(self.STEP + "".join(f"[[real]]\n{step}\n" for step in steps))
        self.write(".gitignore", ".tmp/\n__pycache__/\n")
        self.git("init", "-q", "-b", "main")
        self.work()
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")

    def test_a_quick_gate_runs_a_real_step_whole_when_no_test_of_it_touches_the_change(self) -> None:
        self.write("live/test_one.py", "def test_1(): pass\n")
        self.write("live/test_two.py", "def test_2(): pass\n")
        self.real("name = 'stack'\nkind = 'pytest'\npaths = ['live']")
        code, out = self.gate("--quick", "--real", "stack")
        self.assertEqual(0, code, out)
        self.assertEqual((2, 2), (self.last_step()["passed"], self.last_step()["files"]))
        self.assertIn("whole: no test of it touches the change", out)
        self.write("live/test_one.py", "def test_1(): assert 1\n")
        self.assertEqual(0, self.gate("--quick", "--real", "stack")[0])
        self.assertEqual(["live/test_one.py"], self.last_step()["ran"], "the change's own files are enough")

    def test_a_quick_gate_runs_a_real_step_s_own_command(self) -> None:
        self.write("x/vitest.mjs", "import sys; open('.tmp/ran', 'w').write(' '.join(sys.argv[1:]))\n")
        self.real("name = 'data-live'\ncommand = ['{python}', 'x/vitest.mjs', 'run', 'tests/live']")
        for changed in ("docs.md", "src.ts"):
            self.write(changed, "changed\n")
            self.assertEqual(0, self.gate("--quick", "--real", "data-live")[0])
            self.assertEqual("run tests/live", (self.suite / ".tmp/ran").read_text("utf-8"), changed)
            (self.suite / ".tmp/ran").unlink()

    def test_a_real_step_that_ran_no_test_is_not_green(self) -> None:
        self.write("live/test_one.py", "import pytest\ndef test_1(): pytest.skip('no stack')\n")
        paths = "kind = 'pytest'\npaths = ['live']"
        self.write("skips.py", "print('  3 skipped')\n")
        self.real(
            f"name = 'skips'\n{paths}",
            f"name = 'selects'\n{paths}\nargs = ['-k', 'nothing']",
            "name = 'playwright'\ncommand = ['{python}', 'skips.py']",
        )
        for name in ("skips", "selects", "playwright"):
            for quick in ([], ["--quick"]):
                with self.subTest(name=name, quick=quick):
                    code, out = self.gate(*quick, "--real", name)
                    self.assertEqual((2, "not run"), (code, self.record()["verdict"]), out)
                    self.assertEqual("not run", self.last_step()["state"])
                    self.assertIn("it ran no test", out)

    def test_what_an_output_says_of_the_tests_that_ran(self) -> None:
        sys.path.insert(0, str(GATE.parent))
        from gate_runners import ran_no_test

        none = ("  3 skipped", "\x1b[2m      Tests \x1b[22m \x1b[33m2 skipped\x1b[39m (2)", "No test files found, exiting with code 0",
                "Error: No tests found", "==== 4 deselected in 0.1s ====", "Finished 0 tests on avd(AVD) - 16", "no tests ran in 0.01s")
        some = ("  198 passed (23.7m)", "      Tests  595 passed (595)", "2 skipped, 1 passed in 3s", "Finished 54 tests on avd(AVD) - 16", "done", "")
        self.assertEqual([True] * len(none), [ran_no_test([line]) for line in none])
        self.assertEqual([False] * len(some), [ran_no_test([line]) for line in some])
        self.assertFalse(ran_no_test(["  2 skipped", "  5 passed (53.0s)"]))
        self.assertFalse(ran_no_test(["Finished 0 tests on a", "Finished 16 tests on a"]))

    def test_a_second_real_and_a_second_locks_add_to_the_first(self) -> None:
        for name in ("one", "two"):
            self.write(f"{name}.py", f"open('.tmp/{name}', 'w')\n")
        self.real(*(f"name = '{n}'\nlocks = ['{lock}']\ncommand = ['{{python}}', '{n}.py']" for n, lock in (("one", "STACK"), ("two", "SCREEN"))))
        code, out = self.gate("--real", "one", "--locks", "STACK", "--real", "two", "one", "--locks", "SCREEN")
        self.assertEqual(0, code, out)
        self.assertEqual(["a", "one", "two"], [step["name"] for step in self.record()["steps"]])
        self.assertEqual("machine + one + two", self.record()["tier"])
        self.assertTrue((self.suite / ".tmp/one").exists() and (self.suite / ".tmp/two").exists())

    def test_a_real_step_waits_for_memory_and_then_starts_all_the_same(self) -> None:
        sys.path.insert(0, str(GATE.parent))
        import gate

        folder = self.suite / ".tmp/gate"
        folder.mkdir(parents=True)
        context = gate.Context(self.suite, folder, sys.executable, 1)
        step = {"name": "household", "command": ["{python}", "-c", "0"], "real": True}

        def run(free: list[float], limit: float) -> tuple[gate.Result, int, str]:
            naps: list[float] = []
            said: list[str] = []
            with (
                mock.patch.dict(os.environ, {gate.FREE: "6"}),
                mock.patch.object(gate, "free_gb", side_effect=free),
                mock.patch.object(gate.time, "sleep", naps.append),
                mock.patch.object(gate, "FREE_WAIT_S", limit),
                mock.patch("builtins.print", lambda text, **_: said.append(text)),
            ):
                return gate.run_step(step, context), len(naps), "".join(said)

        result, naps, said = run([1.8, 2.0, 7.0], 60)
        self.assertEqual((gate.GREEN, 2, 7.0, ""), (result.state, naps, result.data["free_gb"], result.note))
        self.assertEqual("household: waits for memory: 1.8 GB free, 6 wanted", said)
        result, naps, said = run([1.8], 0)
        self.assertEqual((gate.GREEN, 0, 1.8), (result.state, naps, result.data["free_gb"]))
        self.assertIn("started with 1.8 GB free, 6 wanted", result.note)
        self.assertGreater(gate.free_gb(), 0)
        step.pop("real")
        self.assertEqual(0, run([], 60)[1], "a step of the machine tier looks at no memory")


class CouldNotRun(GateCase):
    git, work = PackageFilesOnly.git, PackageFilesOnly.work

    def test_what_has_no_verdict_ends_with_2(self) -> None:
        self.assertEqual(2, self.gate()[0], "no settings file")
        self.settings("[[step]]\nname = 'x'\n")
        self.assertEqual(2, self.gate()[0], "a step without a command")
        self.settings("[[step]]\nname = 'x'\ncommand = ['no-such-program']\n")
        self.assertEqual(2, self.gate()[0], "a program that is not there")
        self.assertEqual("not run", self.record()["verdict"])
        self.assertEqual(2, self.gate("--record", "ZZ9-B01")[0], "a key with no folder")

    def test_a_real_step_needs_its_lock_and_its_environment(self) -> None:
        self.settings(
            "[[step]]\nname = 'a'\ncommand = ['{python}', '-c', '0']\n"
            "[[real]]\nname = 'stack'\nlocks = ['STACK']\nneeds_env = ['GATE_T_URL']\n"
            "command = ['{python}', '-c', '0']\n"
        )
        self.assertEqual(0, self.gate()[0])
        self.assertEqual(1, len(self.record()["steps"]))
        self.assertIn("needs the lock STACK", self.gate("--real", "stack")[1])
        held = ("--real", "stack", "--locks", "STACK")
        code, out = self.gate(*held)
        self.assertEqual((2, True), (code, "GATE_T_URL" in out))
        self.assertEqual(0, self.gate(*held, GATE_T_URL="x")[0])
        self.assertEqual(2, len(self.record()["steps"]))
        self.assertEqual(2, self.gate("--real", "other")[0])

    def test_the_whole_stack_covers_a_share_and_not_the_reverse(self) -> None:
        for lock, held, code in (("STACK-R", "STACK", 0), ("STACK-R", "STACK-R", 0), ("STACK", "STACK-R", 2)):
            self.settings(
                "[[step]]\nname = 'a'\ncommand = ['{python}', '-c', '0']\n"
                f"[[real]]\nname = 'stack'\nlocks = ['{lock}']\ncommand = ['{{python}}', '-c', '0']\n"
            )
            self.assertEqual(code, self.gate("--real", "stack", "--locks", held)[0], (lock, held))

    def test_what_others_commit_beside_a_run_is_no_change_of_the_tree(self) -> None:
        """The superproject: the driver moves a gitlink on master while the gate of a task runs there."""
        change = "import subprocess as s; open('{}', 'a').write('x'); s.run(['git', *'{} commit -qam y'.split()], check=True)"
        who = "-c user.name=t -c user.email=t@example.invalid"
        self.write(".gitignore", ".tmp/\n")
        for name in ("pages/queue.md", "mine.md"):
            self.write(name, "one\n")
        for args in (["init", "-q"], ["add", "."], [*who.split(), "commit", "-qm", "x"]):
            subprocess.run(["git", *args], cwd=self.suite, check=True, capture_output=True)
        base = "skip_if_only = ['*.md']\ncommand = ['{python}', '-c', 'raise SystemExit(0)']\n"
        for beside, path, code in (("pages/*", "pages/queue.md", 0), ("pages/*", "mine.md", 2), ("other/*", "pages/queue.md", 2)):
            step = f'command = ["{{python}}", "-c", "{change.format(path, who)}"]\n'
            self.write("scripts/gate.toml", f"beside = ['{beside}']\nsuite = 'S'\npython = [{sys.executable!r}]\n[[step]]\nname = 'a'\n{step}[[step]]\nname = 'b'\n{base}")
            subprocess.run(["git", *who.split(), "commit", "-qam", "settings", "--allow-empty"], cwd=self.suite, check=True)
            got, out = self.gate("--base", "HEAD")
            self.assertEqual(code, got, (beside, path, out))

    def test_a_second_gate_in_the_same_suite_does_not_start(self) -> None:
        sleep = "import time; open('up', 'w'); time.sleep(6)"
        self.settings(f'[[step]]\nname = "a"\ncommand = ["{{python}}", "-c", "{sleep}"]\n')
        first = subprocess.Popen(
            [sys.executable, "-B", str(GATE)], cwd=self.suite, stdout=subprocess.DEVNULL
        )
        while not (self.suite / "up").exists():
            time.sleep(0.1)
        code, out = self.gate()
        self.assertEqual((2, True), (code, "another gate" in out))
        self.assertEqual(0, first.wait())

    def test_a_sessions_gate_holds_the_machines_lock_and_another_one_takes_none(self) -> None:
        machine = self.suite / "machine"
        self.write("look.py", "from pathlib import Path\np = Path('machine/heavy.lock')\nPath('seen').write_text(p.read_text() if p.is_file() else '')\n")
        self.settings('[[step]]\nname = "a"\ncommand = ["{python}", "look.py"]\n')
        for who in ("PlantLibrary session: gate PyApp PY1-B01", ""):
            code, out = self.gate(PLANTLIBRARY_GATE_TURN=who, MACHINE_LOCK_DIR=str(machine))
            self.assertEqual(0, code, out)
            seen = (self.suite / "seen").read_text("utf-8")
            self.assertEqual(who, json.loads(seen)["holder"] if seen else "")
            self.assertFalse((machine / "heavy.lock").exists())

    def test_a_sessions_gate_waits_for_another_heavy_run(self) -> None:
        sys.path.insert(0, str(GATE.parents[1] / "orchestrator"))
        import machine_lock

        self.settings('[[step]]\nname = "a"\ncommand = ["{python}", "-c", "open(\'up\', \'w\')"]\n')
        turn = {"PLANTLIBRARY_GATE_TURN": "a session", "MACHINE_LOCK_DIR": str(self.suite / "machine")}
        with mock.patch.dict(os.environ, turn):
            with machine_lock.held(machine_lock.HEAVY, "PhotoViewer: gate", 0, print) as mine:
                self.assertTrue(mine)
                waiting = subprocess.Popen(
                    [sys.executable, "-B", str(GATE)], cwd=self.suite, stdout=subprocess.PIPE, text=True, encoding="utf-8"
                )
                self.assertIn("a session: waits for the machine's lock 'heavy': PhotoViewer: gate", waiting.stdout.readline())
                self.assertFalse((self.suite / "up").exists())
            out = waiting.communicate(timeout=60)[0]
        self.assertEqual(0, waiting.returncode, out)
        self.assertTrue((self.suite / "up").exists())

    def test_with_slot_it_says_what_it_is_and_runs_when_it_is_let(self) -> None:
        self.settings('[[step]]\nname = "a"\ncommand = ["{python}", "-c", "open(\'up\', \'w\')"]\n')
        for who, said in (("the driver", "SLOT heavy"), ("", "SLOT light")):
            turn = {"PLANTLIBRARY_GATE_TURN": who, "MACHINE_LOCK_DIR": str(self.suite / "machine")}
            for answer, code in (("go\n", 0), ("", 2)):  # "": who started it is gone
                (self.suite / "up").unlink(missing_ok=True)
                asked = subprocess.Popen(
                    [sys.executable, "-B", str(GATE), "--slot"], cwd=self.suite, env={**os.environ, **turn},
                    stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8",
                )
                self.assertEqual(said, asked.stdout.readline().strip())
                self.assertEqual(bool(who), (self.suite / "machine/heavy.lock").exists(), "it asks with the lock in hand")
                self.assertFalse((self.suite / "up").exists())
                out = asked.communicate(answer, timeout=60)[0]
                self.assertEqual((code, code == 0), (asked.returncode, (self.suite / "up").exists()), out)

    def test_a_gate_whose_steps_are_all_light_takes_no_turn_and_waits_for_none(self) -> None:
        sys.path.insert(0, str(GATE.parents[1] / "orchestrator"))
        import machine_lock

        look = "command = ['{python}', 'look.py']\n"
        self.write("look.py", "from pathlib import Path\np = Path('.tmp/machine/heavy.lock')\nPath('.tmp/seen').write_text(p.read_text() if p.is_file() else '')\n")
        self.settings(f"[[step]]\nname = 'lint'\n{look}[[step]]\nname = 'tests'\nskip_if_only = ['*.md']\n{look}[[real]]\nname = 'live'\n{look}")
        self.write(".gitignore", ".tmp/\n__pycache__/\n")
        self.git("init", "-q", "-b", "main")
        self.work()
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        turn = {"PLANTLIBRARY_GATE_TURN": "a session", "MACHINE_LOCK_DIR": str(self.suite / ".tmp/machine")}

        def held_by_it(*args: str) -> bool:
            code, out = self.gate(*args, **turn)
            self.assertEqual(0, code, out)
            return "a session" in (self.suite / ".tmp/seen").read_text("utf-8")

        self.assertTrue(held_by_it("--quick"), "nothing changed: every step runs whole")
        self.write("plan.md", "a plan\n")
        with mock.patch.dict(os.environ, turn), machine_lock.held(machine_lock.HEAVY, "PhotoViewer: gate", 0, print) as mine:
            self.assertTrue(mine)
            for args in (["--quick"], ["--base", "HEAD"]):  # a session's, the driver's
                code, out = self.gate(*args, **turn)
                self.assertEqual((0, False), (code, "waits for" in out), out)
        for args in (["--quick", "--real", "live"], ["--full"]):
            self.assertTrue(held_by_it(*args), args)
        self.write("app.py", "x = 1\n")
        self.assertTrue(held_by_it("--quick"), "a product file")

    def test_the_lock_is_given_back_before_a_real_step_that_is_not_heavy(self) -> None:
        look = "from pathlib import Path; import sys; Path(sys.argv[1]).write_text(str(Path('machine/heavy.lock').exists()))"
        self.write("look.py", look)
        step = "name = '{0}'\ncommand = ['{{python}}', 'look.py', '{0}']\n".format
        live = f"[[real]]\n{step('live')}locks = ['STACK']\nheavy = false\n"
        self.settings(f"[[step]]\n{step('unit')}{live}brings = ['timed']\n[[real]]\n{step('timed')}[[real]]\n{step('build')}")
        turn = {"PLANTLIBRARY_GATE_TURN": "a session", "MACHINE_LOCK_DIR": str(self.suite / "machine")}
        for asked in (["live"], ["live", "build"], ["build", "live", "timed"]):
            with self.subTest(asked=asked):
                self.assertIn("needs the lock STACK", self.gate("--real", *asked, **turn)[1], "its own locks stay")
                code, out = self.gate("--real", *asked, "--locks", "STACK", **turn)
                self.assertEqual(0, code, out)
                ran = [each["name"] for each in self.record()["steps"]]
                self.assertEqual({"unit", "timed", *asked}, set(ran))
                self.assertEqual((len(set(ran)), "live"), (len(ran), ran[-1]), "each once, the one that is not heavy last")
                held = {name: (self.suite / name).read_text("utf-8") for name in ran}
                self.assertEqual({name: str(name != "live") for name in ran}, held)
        for red in ("live", "timed"):
            self.write("look.py", f"{look}; raise SystemExit(sys.argv[1] == '{red}')")
            self.assertEqual(1, self.gate("--real", "live", "--locks", "STACK", **turn)[0], f"{red}: red stays red")
        for wrong, says in (
            (f"[[step]]\n{step('a')}heavy = false\n", "heavy = false belongs to a real-tier step"),
            (f"[[step]]\n{step('a')}[[real]]\n{step('b')}heavy = true\n", "heavy = false belongs to a real-tier step"),
            (f"[[step]]\n{step('a')}brings = ['b']\n", "brings belongs to a real-tier step"),
            (f"[[step]]\n{step('a')}{live}brings = ['gone']\n", "no real-tier step gone"),
        ):
            self.settings(wrong)
            self.assertIn(says, self.gate("--real", "live", "--locks", "STACK")[1])

    def test_a_change_of_documents_waits_for_no_turn_before_a_step_that_is_not_heavy(self) -> None:
        self.settings(
            "[[step]]\nname = 'tests'\nskip_if_only = ['*.md']\ncommand = ['{python}', '-c', '0']\n"
            "[[real]]\nname = 'live'\nheavy = false\ncommand = ['{python}', '-c', '0']\n"
        )
        self.write(".gitignore", ".tmp/\n")
        self.git("init", "-q", "-b", "main")
        self.work()
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.write("plan.md", "a plan\n")
        turn = {"PLANTLIBRARY_GATE_TURN": "a session", "MACHINE_LOCK_DIR": str(self.suite / ".tmp/machine")}
        code, out = self.gate("--real", "live", **turn)
        self.assertEqual((0, False), (code, (self.suite / ".tmp/machine").exists()), out)

    def test_the_design_audit_s_paths_are_one_value(self) -> None:
        for paths, code in (("'--paths', 'a.ts', 'b.ts'", 2), ("'--paths'", 2), ("'--paths', 'a.ts,b.ts', '--json'", 0), ("'--paths', 'a.ts'", 0)):
            self.settings(f"[[step]]\nname = 'design-audit'\ncommand = ['{{python}}', '-c', '0', {paths}]\n")
            got, out = self.gate()
            self.assertEqual((code, bool(code)), (got, "commas between the files" in out), out)

    def test_a_tree_that_changes_under_the_run_has_no_verdict(self) -> None:
        self.write(".gitignore", ".tmp/\n")
        change = "open('tracked.txt', 'a').write('x')"
        self.settings(f'[[step]]\nname = "a"\ncommand = ["{{python}}", "-c", "{change}"]\n')
        self.write("tracked.txt", "one\n")
        who = ["-c", "user.name=t", "-c", "user.email=t@example.invalid"]
        for args in (["init", "-q"], ["add", "."], [*who, "commit", "-qm", "x"]):
            subprocess.run(["git", *args], cwd=self.suite, check=True, capture_output=True)
        code, out = self.gate()
        self.assertEqual((2, True), (code, "the tree changed" in out))


if __name__ == "__main__":
    unittest.main()
