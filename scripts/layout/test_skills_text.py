"""What the shared skills say of commands that the suites have: a word that went stale once comes back no more.

    python -m unittest discover -s scripts/layout        from the superproject
"""

from __future__ import annotations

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


if __name__ == "__main__":
    unittest.main()
