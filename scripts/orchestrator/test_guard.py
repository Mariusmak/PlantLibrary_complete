"""The guard of the sessions (``hooks/guard_delete.py``): what it refuses and what it lets through, on
a scratch superproject with a suite and two worktrees. Commands are judged, never run.

    python -m unittest discover -s scripts/orchestrator        from the superproject
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "hooks"))
import guard_delete


def git(repo: Path, *args: str) -> None:
    who = ["-c", "user.name=Rig", "-c", "user.email=rig@example.invalid"]
    subprocess.run(["git", *who, *args], cwd=repo, check=True, capture_output=True)


class GuardCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        folder = cls.enterClassContext(tempfile.TemporaryDirectory(ignore_cleanup_errors=True))
        cls.base = Path(folder).resolve()
        cls.root = cls.base / "work"
        cls.suite = cls.root / "PlantLibrary_PyApp"
        other = cls.base / "other"
        for repo in (cls.root, cls.suite, other):
            repo.mkdir()
            git(repo, "init", "-q")
            git(repo, "commit", "-q", "--allow-empty", "-m", "x")
            (repo / ".tmp" / "p" / "run-1").mkdir(parents=True)
        cls.tree = cls.root / ".tmp" / "wt" / "one"
        git(cls.root, "worktree", "add", "-q", str(cls.tree), "-b", "one")
        git(cls.suite, "worktree", "add", "-q", str(cls.suite / ".tmp" / "wt2"), "-b", "two")
        cls.posix = "/" + cls.suite.as_posix().replace(":", "", 1)

    def why(self, command: str, tool: str = "Bash", cwd: Path | None = None) -> str:
        return guard_delete.judge(str(self.root), tool, command, str(cwd or self.suite))

    def refused(self, *commands: str, tool: str = "Bash", because: str = "") -> None:
        for command in commands:
            with self.subTest(command=command):
                self.assertIn(because, self.why(command, tool))
                self.assertTrue(self.why(command, tool), "it was let through")

    def allowed(self, *commands: str, tool: str = "Bash") -> None:
        for command in commands:
            with self.subTest(command=command):
                self.assertEqual(self.why(command, tool), "")


class Bash(GuardCase):
    def test_the_command_that_deleted_the_library_and_its_kin(self) -> None:
        self.refused('find . -name "*.db*" -delete', 'find -name "*.db*" -delete', because="target")
        self.refused('find "$APP" -name "*.db*" -delete', 'rm -rf "$X/"', "rm -rf $D", because="variable")
        self.refused("D=.tmp/p/run-1; rm -rf $D", "for s in a b; do rm -rf .tmp/p/$s; done", because="variable")
        self.refused("rm -rf ${D:?}/x", "rm -rf `cat f`", "rm -rf $(cat f)", because="variable")

    def test_a_literal_path_under_tmp_goes(self) -> None:
        suite = self.suite.as_posix()
        self.allowed("rm -rf .tmp/p/run-1", 'rm -rf ".tmp/p/run 1/"', "rm -r -f ./.tmp/a .tmp/b", "rm -fr -- .tmp/a")
        self.allowed(f"rm -rf {self.posix}/.tmp/a", f"rm -rf '{suite}/.tmp/a'", f'rm -rf "{str(self.suite)}\\.tmp\\a"')
        self.allowed(f"rm -rf {self.tree.as_posix()}/.tmp/a", f"rm -rf {self.root.as_posix()}/.tmp/a")
        self.allowed('find .tmp/p/run-1 -name "*.db" -delete', "find .tmp/p -type f -exec rm {} +")
        self.allowed("mkdir -p .tmp/a && rm -rf .tmp/a && echo done # rm -rf /", "X=1 timeout 5 rm -rf .tmp/a 2>/dev/null")

    def test_a_target_elsewhere_stays(self) -> None:
        self.refused("rm -rf app", "rm -r .", "rm -rf ../PlantLibrary_Server/app", "rm -rf .tmp/../app", because="below")
        self.refused("rm -rf .tmp", "rm -rf .tmp/", "rm -rf .tmp/p/..", because="below")
        self.refused("rm -rf .tmp/*", "rm -rf .tmp/p/run-?", "rm -rf .tmp/{a,b}", because="pattern")
        self.refused("rm -rf ~/x", "rm -rf /tmp/x", "rm -rf /", "rm -rf C:/Windows/Temp/x", 'rm -rf ""', "rm -rf")
        self.refused(f"rm -rf {(self.base / 'other/.tmp/p').as_posix()}", because="another project")

    def test_the_drivers_scratch_and_worktrees_stay(self) -> None:
        root = self.root.as_posix()
        self.refused(f"rm -rf {root}/.tmp/orchestrator", f"rm -rf {root}/.tmp/orchestrator/runs", because="driver's own")
        self.refused(f"rm -rf {root}/.tmp/wt", f"rm -rf {root}/.tmp/wt/one", "rm -rf .tmp/wt2", because="worktree")
        self.refused(f"rm -rf {root}/.tmp/wt/one/scripts", because="below")

    def test_a_cd_can_fail_so_both_folders_count(self) -> None:
        self.refused("cd .tmp/p && rm -rf run-1", because="below")
        self.refused('cd "$X" && rm -rf .tmp/a', because="cd")
        self.allowed(f"cd {self.root.as_posix()} && rm -rf .tmp/a", 'cd "$X"; ls')
        self.assertEqual(self.why("rm -rf run-1", cwd=self.suite / ".tmp" / "p"), "")

    def test_it_looks_into_other_shells_pipes_and_nested_commands(self) -> None:
        self.refused("bash -c 'rm -rf app'", 'sh -c "cd x; rm -rf $Y"', "eval 'rm -rf app'", "trap 'rm -rf \"$T\"' EXIT")
        self.refused("cmd //c rmdir //s //q app", 'cmd /c "rd /s /q app"', "echo $(rm -rf app)", '"$(rm -rf app)"')
        self.refused('powershell -NoProfile -Command "Remove-Item -Recurse app"', "bash <<'E'\nrm -rf app\nE")
        self.refused("git ls-files | xargs rm", "find . -name x | xargs -0 rm -rf", "(cd x; rm -rf app)")
        self.refused("if true; then rm -rf app; fi", "\\rm -rf app", "/bin/rm -rf app", "f() { rm -rf app; }; f")
        self.allowed('cmd //c "rd /s /q .tmp\\a"', "bash -c 'rm -rf .tmp/a'", "find .tmp/p | xargs grep x")

    def test_text_about_a_delete_is_no_delete(self) -> None:
        self.allowed(
            "git commit -q -m \"$(cat <<'EOF'\nit doesn't rm -rf $X (any more)\nEOF\n)\"",
            "cat > .tmp/x.sh <<'E'\nrm -rf $D\nE",
            'grep -rn "find .* -delete\\|rm -rf" docs',
            "echo 'rm -rf /'; adb shell \"rm -rf /sdcard/x\"",
            "python - <<'E'\nprint('rm -rf app')\nE",
            "rm x.py; rm -f \"$F\"; rmdir empty; git rm -r old",
        )

    def test_a_delete_it_cannot_read_is_refused_and_says_what_to_write(self) -> None:
        said = self.why("rm -rf 'app")
        self.assertIn("cannot read it", said)
        self.assertIn("rm -rf .tmp/<batch>/<folder>", said)
        self.allowed("echo 'an open quote about git")  # no delete in it: not the guard's business

    def test_git_and_docker_behind_their_options(self) -> None:
        self.refused("git push", "git -C ../PlantLibrary_Server push origin main", "git -c a=b push", because="driver pushes")
        self.refused("git -C x reset --hard", "git clean -xdf", "git -C x checkout .", "git -C x commit --amend --no-edit")
        self.refused("docker volume rm a", "docker compose down -v", "docker compose -f a.yml down --remove-orphans --volumes")
        self.refused("docker system prune -af", "docker rmi x", "docker image prune", because="operator's")
        self.allowed("git clean -n", "git status", "git log --grep push", "git commit -m 'push --amend'", "git stash list")
        self.allowed("git reset x.py", "git checkout-index -- a.db", "docker compose down", "docker compose up -d", "docker ps")


class PowerShell(GuardCase):
    def test_both_directions(self) -> None:
        self.refused("Remove-Item -Recurse -Force app", "Remove-Item app -r", "rm -Recurse app", "ri app -Recurse:$true", tool="PowerShell")
        self.refused("Remove-Item -Recurse $d", 'Remove-Item "$env:X\\a" -Recurse', "Remove-Item (Join-Path $a b) -Recurse", tool="PowerShell", because="variable")
        self.refused("Get-ChildItem -Recurse *.db | Remove-Item -Force", tool="PowerShell", because="pipe")
        self.refused("Remove-Item .tmp\\* -Recurse", "Get-ChildItem . | % { Remove-Item $_ -Recurse }", tool="PowerShell")
        self.refused("[IO.Directory]::Delete('app', $true)", "cmd /c rmdir /s /q app", "bash -c 'rm -rf app'", tool="PowerShell")
        self.refused("Set-Location .tmp; Remove-Item -Recurse p", "git -C x push", tool="PowerShell")
        self.allowed("Remove-Item -Recurse -Force .tmp\\p\\run-1", "Remove-Item '.tmp/a', \".tmp/b\" -Recurse -ErrorAction Ignore", tool="PowerShell")
        self.allowed(f'Remove-Item -LiteralPath "{self.suite}\\.tmp\\a" -Recurse', f"rm -r {self.tree}\\.tmp\\a", tool="PowerShell")
        self.allowed("Remove-Item Env:X", 'Remove-Item "$d/x.db"', "Write-Output 'Remove-Item -Recurse app'", tool="PowerShell")


class Process(GuardCase):
    def ask(self, raw: str) -> tuple[subprocess.CompletedProcess[str], float]:
        python = getattr(sys, "_base_executable", sys.executable)
        script = str(HERE / "hooks" / "guard_delete.py")
        began = time.perf_counter()
        done = subprocess.run([python, "-I", "-S", "-B", script, str(self.root)], input=raw, capture_output=True, text=True)
        return done, time.perf_counter() - began

    def test_the_hooks_contract_and_its_speed(self) -> None:
        call = {"tool_name": "Bash", "tool_input": {"command": "rm -rf app"}, "cwd": str(self.suite)}
        done, _ = self.ask(json.dumps(call))
        self.assertEqual((done.returncode, done.stdout), (2, ""))
        self.assertIn("Refused by the driver's guard", done.stderr)
        call["tool_input"] = {"command": "rm -rf .tmp/p/run-1"}
        runs = [self.ask(json.dumps(call)) for _ in range(5)]
        self.assertEqual({done.returncode for done, _ in runs}, {0})
        self.assertLess(min(seconds for _, seconds in runs), 0.2)
        self.assertEqual(self.ask("no json")[0].returncode, 2)


if __name__ == "__main__":
    unittest.main()
