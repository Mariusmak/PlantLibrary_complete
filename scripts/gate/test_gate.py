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
            env={**os.environ, **env},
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
            self.assertIn(f"green alone, {times} in 14 days", out)
            self.assertEqual(times == 3, "put it on the list" in out)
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


class CouldNotRun(GateCase):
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
