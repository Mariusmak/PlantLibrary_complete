"""The nightly's pictures, on the nightly's rig: a suite's capture command is a small script that writes a
set in the store's form, the agent is played by ``claude_double.py``. No model, no window.

    python -m unittest discover -s scripts/orchestrator        from the superproject
"""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import drive
import nightly_pictures
import test_nightly
from test_drive import git, text

CAPTURE = """
import hashlib, json, os, sys
from pathlib import Path
row, out = sys.argv[sys.argv.index("--row") + 1], Path(sys.argv[sys.argv.index("--out") + 1])
mode = Path(".tmp/mode").read_text() if Path(".tmp/mode").is_file() else ""
if mode == "broken":
    sys.exit("no window")
if mode == "dirty":
    Path("shot.png").write_bytes(b"x")
kept = Path(os.environ["PLANTLIBRARY_EVIDENCE"]) / "PyApp" / f"{row}-1"
kept.mkdir(parents=True, exist_ok=True)
files = []
for name in ("plants__full__light.png", "plants__full__dark.png"):
    (kept / name).write_bytes(name.encode())
    found = ["wider than its window"] if mode == "fault" and "dark" in name else []
    files.append({"file": name, "size": 1, "sha256": "", "findings": found})
out.mkdir(parents=True)
(out / "manifest.json").write_text(json.dumps({"store": kept.as_posix(), "files": files}))
print("password" if "PLANTLIBRARY_STACK_PASSWORD" in os.environ else "2 pictures")
sys.exit(mode == "fault")
"""
TABLE = """
[capture]
command = ["{python}", "-B", "capture.py"]
"""
KEY = "NIGHT-B[0-9.]+"
LIGHT, DARK = "plants__full__light.png", "plants__full__dark.png"


def report(*pictures: str, findings: tuple[str, ...] = ()) -> dict[str, str]:
    rows = ["Set: x, 2 pictures, 2 opened in full", "Pictures:", *pictures, "Findings:", *(findings or ("none",))]
    return {"result": "\n".join(rows)}


class Pictures(test_nightly.NightlyCase):
    def setUp(self) -> None:
        super().setUp()
        repo = self.repo("PyApp")
        (repo / "capture.py").write_text(text(CAPTURE), "utf-8")
        gate = repo / "scripts/gate.toml"
        gate.write_text(gate.read_text("utf-8") + TABLE, "utf-8")
        self.commit("PyApp", "a capture command")
        self.ident = f"{nightly_pictures.ROW}-PyApp"

    def mode(self, word: str) -> None:
        path = self.repo("PyApp") / ".tmp/mode"
        path.parent.mkdir(exist_ok=True)
        path.write_text(word)

    def move(self) -> None:
        git(self.repo("PyApp"), "commit", "-q", "--allow-empty", "-m", "a step")

    def key(self, night: int = 1) -> str:
        first = sorted((self.root / ".tmp/orchestrator/nightly").glob("*_*/"))
        day = drive.dt.datetime.now().strftime("%Y%m%d")
        assert len(first) < night, "ask before the night begins"
        return f"NIGHT-B{day}{f'.{night}' if night > 1 else ''}"

    def found(self, night: int, number: str = "01", what: str = "The name is cut; change: show all of it") -> str:
        return f"F-{self.key(night)}-{number} | PyApp | P2 | {what} | {LIGHT}: first column"

    def test_the_set_goes_to_the_agent_and_its_findings_into_the_night(self) -> None:
        finding = self.found(1)
        ident = finding.split(" | ")[0]
        self.acts(self.ident, report(f"{LIGHT} | {ident}", f"{DARK} | {ident}", findings=(finding,)))
        code, said = self.night()
        self.assertEqual(code, 0, said)
        (row,) = [row for row in said if row.startswith("Pictures:")]
        self.assertIn("PyApp 2 looked at, 1 new finding(s)", row)
        night = self.root / ".tmp/orchestrator/nightly" / row.split("the findings: ")[1].split("/")[0]
        block = (night / "findings/PyApp.md").read_text("utf-8")
        self.assertEqual(block, f"Findings:\n{finding}\n")
        self.assertEqual(nightly_pictures.forms.bad_findings(block, self.key(2).split(".")[0]), [])
        (call,) = self.calls()
        argv = call["argv"]
        self.assertEqual(argv[argv.index("--agent") + 1], "gui-reviewer")
        self.assertEqual(argv[argv.index("--tools") + 1], "Read,Glob,Grep")
        self.assertIn((self.base / "evidence/PyApp/NIGHTLY-1").as_posix(), call["prompt"])
        self.assertIn("design/contracts/pages/desktop", call["prompt"])
        self.assertEqual((night / "pictures/PyApp/capture.txt").read_text().strip(), "2 pictures")  # no password

    def test_a_commit_is_drawn_once_and_a_known_finding_stays_known_while_it_is_seen(self) -> None:
        old, gone = self.found(1), self.found(1, "02")
        ids = [row.split(" | ")[0] for row in (old, gone)]
        self.acts(
            self.ident,
            report(f"{LIGHT} | {ids[0]}, {ids[1]}", f"{DARK} | pass | sheet", findings=(old, gone)),
            report(f"{LIGHT} | {ids[0]}", f"{DARK} | pass | full"),
            report(f"{LIGHT} | {ids[0]}", f"{DARK} | pass | full"),
        )
        self.night()
        code, said = self.night()
        self.assertEqual((code, len(self.calls())), (0, 1), said)
        self.assertIn("Pictures: PyApp as on an earlier night", said)
        self.move()
        self.night()
        self.assertIn(gone, self.calls()[1]["prompt"])
        self.assertIn(old, self.calls()[1]["prompt"])
        self.move()
        self.night()
        self.assertIn(old, self.calls()[2]["prompt"])
        self.assertNotIn(gone, self.calls()[2]["prompt"])

    def test_what_a_machine_saw_is_a_red_of_the_night(self) -> None:
        self.mode("fault")
        self.acts(self.ident, report(f"{LIGHT} | pass | full", f"{DARK} | pass | full"))
        code, said = self.night()
        self.assertEqual(code, 0, said)
        reds = {name: entry["why"] for name, entry in self.kept("baseline").items()}
        self.assertEqual(reds, {f"PyApp capture {DARK}": "wider than its window"})

    def test_a_command_that_draws_nothing_or_soils_the_tree_costs_its_step_only(self) -> None:
        self.mode("broken")
        code, said = self.night()
        self.assertEqual(code, 2)
        self.assertTrue(any("PyApp capture (it exited 1 with 0 manifest(s): no window" in row for row in said), said)
        self.mode("dirty")
        code, said = self.night()
        self.assertTrue(any("it changed the suite's tree, first shot.png" in row for row in said), said)
        self.assertEqual(self.calls(), [])

    def test_a_reviewer_that_fails_or_leaves_a_picture_out_is_asked_again_the_next_night(self) -> None:
        self.acts(
            self.ident,
            {"result": "a usage limit", "subtype": "error", "exit": 1},
            report(f"{LIGHT} | pass | full"),
            report(f"{LIGHT} | pass | full", f"{DARK} | pass | full"),
        )
        self.assertIn("Pictures: PyApp drawn, NOT looked at", self.night()[1])
        self.assertIn("Pictures: PyApp 1 looked at, 0 new finding(s), 1 without a verdict", self.night()[1])
        self.assertIn("Pictures: PyApp 2 looked at, 0 new finding(s)", self.night()[1])
        self.assertIn("Pictures: PyApp as on an earlier night", self.night()[1])
        self.assertEqual(len(self.calls()), 3)

    def test_a_large_set_is_looked_at_in_parts_that_know_the_findings_before_them(self) -> None:
        finding = self.found(1)
        ident = finding.split(" | ")[0]
        with mock.patch.object(nightly_pictures, "PART", 1):
            self.acts(
                self.ident,
                report(f"{LIGHT} | {ident}", findings=(finding,)),
                report(f"{DARK} | {ident}"),
                report(f"{LIGHT} | {ident}"),
                {"result": "a usage limit", "subtype": "error", "exit": 1},
            )
            self.assertIn("Pictures: PyApp 2 looked at, 1 new finding(s)", " ".join(self.night()[1]))
            first, second = (call["prompt"] for call in self.calls())
            self.assertRegex(first, rf"from 01\. Judge .*:\n{LIGHT}\n\n")
            self.assertRegex(second, rf"from 101\. Judge .*:\n{DARK}\n\n")
            self.assertNotIn(finding, first)
            self.assertIn(finding, second)
            self.move()
            self.assertIn("Pictures: PyApp 1 looked at, 0 new finding(s), 1 without a verdict", self.night()[1])
        files = [{"file": f"p{n % 3}__{n}__light.png", "page": f"p{n % 3}"} for n in range(60)]
        parts = nightly_pictures.parts_of({"files": files})
        self.assertEqual([len(part) for part in parts], [40, 20])
        self.assertEqual({name[:2] for name in parts[1]}, {"p2"})

    def test_a_suite_whose_gate_did_not_run_is_not_drawn(self) -> None:
        (self.repo("PyApp") / "x.py").write_text("x = 1\n")
        said = self.night()[1]
        self.assertFalse(any(row.startswith("Pictures:") for row in said), said)
        self.assertEqual(self.calls(), [])


class Settings(unittest.TestCase):
    def test_the_dashboards_npm_script_is_enough(self) -> None:
        with tempfile.TemporaryDirectory() as name:
            repo = Path(name)
            self.assertEqual(nightly_pictures.settings(repo), {})
            (repo / "package.json").write_text(json.dumps({"scripts": {"dev": "vite"}}))
            self.assertEqual(nightly_pictures.settings(repo), {})
            (repo / "package.json").write_text(json.dumps({"scripts": {"capture": "node scripts/capture/capture.mjs"}}))
            self.assertEqual(nightly_pictures.settings(repo)["command"][1:], ["run", "--silent", "capture", "--"])


if __name__ == "__main__":
    unittest.main()
