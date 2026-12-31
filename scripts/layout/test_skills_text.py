"""What the shared skills say of commands that the suites have: a word that went stale once comes back no more.

    python -m unittest discover -s scripts/layout        from the superproject
"""

from __future__ import annotations

import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2] / ".claude/skills"


def said(skill: str) -> str:
    return " ".join((SKILLS / skill / "SKILL.md").read_text("utf-8").split())


class SkillsText(unittest.TestCase):
    def test_android_validation_names_the_suite_s_capture_command(self) -> None:
        text = said("android-validation")
        self.assertIn("scripts/capture/capture.py", text)
        self.assertNotIn("once it has one", text)

    def test_sync_contracts_never_falls_back_on_the_generators_bare_commands(self) -> None:
        text = said("sync-contracts")
        self.assertIn("never the manifest's bare commands", text)
        self.assertNotIn("fallback", text)

    def test_plan_batch_says_that_blank_lines_do_not_count(self) -> None:
        """Where the rule stands and in the checklist that the auditor runs (F-SC2-P72-03)."""
        text = said("plan-batch")
        self.assertIn("one **How** at most 40. A blank line counts in neither.", text)
        self.assertIn("40 lines a **How**, blank lines not counted;", text)

    def test_verify_stack_copies_the_seeds_pictures_where_the_checkout_has_them(self) -> None:
        """The block of `seed` run as it stands, with a stand-in for docker (F-SUP-12-28)."""
        text = (SKILLS / "verify-stack/SKILL.md").read_text("utf-8")
        block = re.search(r"### `seed`.*?```bash\n(.*?)```", text, re.S)[1]
        with tempfile.TemporaryDirectory() as folder:
            for pictures in (False, True):
                if pictures:
                    (Path(folder) / "scripts/seed_media").mkdir(parents=True)
                script = f'set -e\ndocker() {{ echo "$@"; }}\nCOMPOSE="docker compose"\n{block}'
                done = subprocess.run([bash(), "-c", script], cwd=folder, capture_output=True, text=True, check=True)
                copied = re.findall(r"^cp (\S+) \S+:/srv/$", done.stdout, re.M)
                self.assertEqual(["scripts/seed_android_test_environment.py", *["scripts/seed_media"] * pictures], copied)
                self.assertIn("exec -T api python seed_android_test_environment.py", done.stdout.splitlines()[-1])

    def test_verify_stack_knows_the_scheduler(self) -> None:
        text = said("verify-stack")
        self.assertIn("from `SV2-B09` on scheduler too", text)
        self.assertIn("`$COMPOSE restart worker`, and `scheduler`", text)


def bash() -> str:
    """Git's own on Windows: the first on the path may be the one of WSL."""
    if os.name != "nt":
        return "bash"
    done = subprocess.run(["git", "--exec-path"], capture_output=True, text=True, check=True)
    return str(Path(done.stdout.strip()).parents[2] / "bin/bash.exe")


if __name__ == "__main__":
    unittest.main()
