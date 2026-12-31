"""skills_home.py over a small superproject with two suites, in real git repositories; nothing is pushed or fetched.

    python -m unittest discover -s scripts/layout        from the superproject

In place of the suites' hygiene and design checks stand two small scripts, red while `.tmp/red` exists.
"""

from __future__ import annotations

import datetime
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "skills_home.py"
DAY = datetime.date.today().isoformat()
GUIDE = """\
# CLAUDE.md

This file adds this suite's facts. The shared skills and agents under `.claude/` are byte-identical mirrors of
the superproject's: never edit one here; a need of this suite goes into this file or a package's `SCOPE.md`.

## Build
"""
PYTHON_CHECK = "import sys, pathlib\nsys.exit(1 if pathlib.Path('.tmp/red').exists() else print('check: pass'))\n"


class SkillsHome(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve() / "super"
        self.make(self.root, {".claude/skills/run-batch/SKILL.md": "first\n", ".gitignore": "PlantLibrary_*/\n.tmp/\n"})
        self.write(self.root, {
            ".claude/skills/run-batch/SKILL.md": "second\n",
            ".claude/skills/run-batch/notes.md": "notes\n",
            ".claude/agents/reviewer.md": "reviewer\n",
            ".claude/skills/old-skill/SKILL.md": "old\n",
            ".claude/agents/old-agent.md": "old agent\n",
        })
        self.commit(self.root, "more")
        (self.root / "docs/archive/skills").mkdir(parents=True)
        self.git(self.root, "mv", ".claude/skills/old-skill", "docs/archive/skills/old-skill")
        self.git(self.root, "mv", ".claude/agents/old-agent.md", "docs/archive/skills/old-agent.md")
        self.commit(self.root, "retired")
        copies = {
            ".claude/skills/run-batch/SKILL.md": "first\n",  # behind: the superproject has gone on since
            ".claude/skills/old-skill/SKILL.md": "old\n",
            ".claude/agents/reviewer.md": "reviewer\n",
            ".claude/agents/old-agent.md": "old agent\n",
            ".claude/skills/own/SKILL.md": "own\n",
            "CLAUDE.md": GUIDE,
            "hygiene/HYGIENE_DECISIONS.md": "# Decisions\n",
            "scripts/hygiene/repo_hygiene_check.py": PYTHON_CHECK,
            ".gitignore": ".tmp/\n",
        }
        self.workspace = self.root / "PlantLibrary_Workspace"
        self.make(self.workspace, copies)
        self.client = self.root / "PlantLibrary_PyApp"
        mirrors = {f"{m}/skills/own/SKILL.md": "own\n" for m in (".agents", ".github")}
        self.make(self.client, {
            **copies, **mirrors,
            ".agents/skills/pointer/SKILL.md": "equal to nothing\n",
            ".github/hooks/impeccable.json": "{}\n",
            ".github/workflows/ci.yml": "on: push\n",
            "design/conformance/frozen_runtimes.txt": ".codex # frozen\n",
            "scripts/design/check-parity.mjs": "",
            "scripts/design/run-all.mjs": "import { existsSync } from 'node:fs';\n"
                                          "process.exit(existsSync('.tmp/red-design') ? 1 : 0);\n",
        })

    def git(self, repo: Path, *args: str) -> str:
        done = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(done.returncode, 0, f"git {args}: {done.stderr}")
        return done.stdout.strip()

    def write(self, repo: Path, files: dict[str, str]) -> None:
        for path, body in files.items():
            (repo / path).parent.mkdir(parents=True, exist_ok=True)
            (repo / path).write_bytes(body.encode("utf-8"))

    def make(self, repo: Path, files: dict[str, str]) -> None:
        repo.mkdir(parents=True)
        self.git(repo, "init", "-q", "-b", "main")
        for key, value in {"user.name": "Rig", "user.email": "rig@example.invalid", "core.autocrlf": "true"}.items():
            self.git(repo, "config", key, value)
        self.write(repo, files)
        self.commit(repo, "the start")

    def commit(self, repo: Path, subject: str) -> None:
        self.git(repo, "add", "-A")
        self.git(repo, "commit", "-q", "-m", subject)

    def run_script(self, *args: str) -> tuple[int, str]:
        done = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), *args, "--root", str(self.root)],
            capture_output=True, text=True, encoding="utf-8",
        )
        return done.returncode, done.stdout + done.stderr

    def files(self, repo: Path) -> set[str]:
        return set(self.git(repo, "ls-files").splitlines())

    def assert_untouched(self, repo: Path, head: str) -> None:
        self.assertEqual(self.git(repo, "rev-parse", "HEAD"), head)
        self.assertEqual(self.git(repo, "diff", "--cached", "--name-only"), "")

    def test_the_plan_writes_nothing(self) -> None:
        head = self.git(self.client, "rev-parse", "HEAD")
        code, out = self.run_script("plan", "--suite", "PyApp")
        self.assertEqual(code, 0, out)
        self.assertIn("PyApp: 7 files to remove (4 of the superproject's, 2 mirrors, 1 hook file)", out)
        self.assertIn("left: .agents/skills/pointer/SKILL.md", out)
        self.assert_untouched(self.client, head)
        self.assertEqual(self.git(self.client, "status", "--porcelain"), "")

    def test_a_suite_loses_the_copies_and_keeps_its_own(self) -> None:
        guide = self.workspace / "CLAUDE.md"
        guide.write_bytes(guide.read_bytes().replace(b"\n", b"\r\n"))  # another ending is no change
        code, out = self.run_script("apply", "--suite", "Workspace")
        self.assertEqual(code, 0, out)
        left = {p for p in self.files(self.workspace) if p.startswith(".claude/")}
        self.assertEqual(left, {".claude/skills/own/SKILL.md"})
        self.assertFalse((self.workspace / ".claude/agents").exists())
        self.assertEqual(self.git(self.workspace, "log", "-1", "--format=%s"),
                         "harness: skills come from the superproject (audit SK-09, FO-04)")
        body = guide.read_bytes()
        self.assertIn(b"`claude --add-dir ..`", body)
        self.assertNotIn(b"mirrors", body)
        self.assertEqual(body.count(b"\n"), body.count(b"\r\n"))
        self.assertLessEqual(max(map(len, body.splitlines())), len(GUIDE.splitlines()[2]))
        self.assertIn(f"### D-{DAY}-01 ", (self.workspace / "hygiene/HYGIENE_DECISIONS.md").read_text("utf-8"))
        self.assertEqual(self.run_script("apply", "--suite", "Workspace")[0], 0)  # again: nothing to do
        self.assertEqual(self.git(self.workspace, "rev-list", "--count", "HEAD"), "2")

    def test_a_client_loses_the_two_mirrors_too(self) -> None:
        code, out = self.run_script("apply", "--suite", "PyApp")
        self.assertEqual(code, 0, out)
        left = {p for p in self.files(self.client) if p.startswith((".agents/", ".github/", ".claude/"))}
        self.assertEqual(left, {
            ".claude/skills/own/SKILL.md", ".agents/skills/pointer/SKILL.md", ".github/workflows/ci.yml"
        })
        frozen = (self.client / "design/conformance/frozen_runtimes.txt").read_text("utf-8").splitlines()
        self.assertEqual([row.split()[0] for row in frozen], [".codex", ".agents", ".github"])

    def test_a_copy_that_carries_a_change_stops_the_suite(self) -> None:
        self.write(self.workspace, {".claude/skills/run-batch/SKILL.md": "a local change\n"})
        self.commit(self.workspace, "a change that lives nowhere else")
        head = self.git(self.workspace, "rev-parse", "HEAD")
        code, out = self.run_script("apply", "--suite", "Workspace")
        self.assertEqual(code, 1)
        self.assertIn(".claude/skills/run-batch/SKILL.md is no copy", out)
        self.assert_untouched(self.workspace, head)
        self.assertTrue((self.workspace / ".claude/agents/reviewer.md").is_file())

    def test_a_tree_in_work_and_another_branch_are_refused(self) -> None:
        head = self.git(self.workspace, "rev-parse", "HEAD")
        self.write(self.workspace, {"new.py": "x = 1\n"})
        self.assertIn("1 change(s) of its own: new.py", self.run_script("apply", "--suite", "Workspace")[1])
        self.git(self.workspace, "add", "new.py")
        self.assertIn("its index holds staged changes", self.run_script("apply", "--suite", "Workspace")[1])
        self.commit(self.workspace, "new")
        self.git(self.workspace, "switch", "-q", "-c", "other")
        code, out = self.run_script("apply", "--suite", "Workspace")
        self.assertEqual(code, 1)
        self.assertIn("it is on other, not on main", out)
        self.assertEqual(self.git(self.workspace, "rev-parse", "HEAD~1"), head)

    def test_a_red_check_writes_every_file_back(self) -> None:
        for red, repo, suite in (("red", self.workspace, "Workspace"), ("red-design", self.client, "PyApp")):
            with self.subTest(red=red):
                self.write(repo, {f".tmp/{red}": ""})
                head = self.git(repo, "rev-parse", "HEAD")
                before = {p: (repo / p).read_bytes() for p in self.files(repo)}
                code, out = self.run_script("apply", "--suite", suite)
                self.assertEqual(code, 1, out)
                self.assertIn("nothing is committed", out)
                self.assert_untouched(repo, head)
                self.assertEqual({p: (repo / p).read_bytes() for p in self.files(repo)}, before)

    def test_the_id_follows_the_highest_one_anywhere(self) -> None:
        self.write(self.client, {f"decisions/D-{DAY}-07.md": "a name\n"})
        self.commit(self.client, "a file name")
        self.git(self.client, "switch", "-q", "-c", "side")
        self.write(self.client, {"note.md": f"see D-{DAY}-11\n"})
        self.commit(self.client, "text on a branch")
        self.git(self.client, "switch", "-q", "main")
        self.assertEqual(self.run_script("apply", "--suite", "Workspace")[0], 0)
        self.assertIn(f"D-{DAY}-12", self.git(self.workspace, "log", "-1", "--format=%b"))
        tree = self.root.parent / "tree"
        self.git(self.root, "worktree", "add", "-q", "-b", "other", str(tree))
        self.write(tree, {"draft.md": f"not committed: D-{DAY}-20\n"})
        self.assertEqual(self.run_script("apply", "--suite", "PyApp")[0], 0)
        self.assertIn(f"D-{DAY}-21", self.git(self.client, "log", "-1", "--format=%b"))


if __name__ == "__main__":
    unittest.main()
