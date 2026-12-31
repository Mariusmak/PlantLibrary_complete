"""Tests of restructure.py: a small project of seven real git repositories, the real Repo Hygiene Kit beside it.

    python -m unittest discover -s scripts/layout        from the superproject

The kit is found beside the superproject or by REPO_HYGIENE_KIT; without it these tests fail, they do not skip.
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = Path(os.environ.get("REPO_HYGIENE_KIT") or HERE.parents[2] / "Repo_Hygiene_Template_Kit")
SUITES = ("Workspace", "SharedContracts", "Server", "PyApp", "Dashboard", "AndroidApp")
WS, SV, PY = "PlantLibrary_Workspace", "PlantLibrary_Server", "PlantLibrary_PyApp"
V1 = "implementation/System_V1_Implementation"
ENTRY = "D-2026-12-24-90"

CSV = f"""path,action,new_path,reason
CLAUDE.md,keep,,guide
scripts/** (1 files),keep,,tools
rework/INDEX.md,archive,docs/archive/2026-10_master-rework/INDEX.md,closed
rework/PROMPTS_run_2026-10-13.md,archive,docs/archive/2026-10_master-rework/2026-10-13_PROMPTS_run.md,closed
rework/REGISTER_open_2026-12-22.md,move,docs/plans/2026-12-22_REGISTER_open.md,live
reviews/INDEX.md,move,docs/audits/INDEX.md,index
reviews/tool.py,move,docs/audits/tool.py,tool
.claude/skills/old/** (1 files),archive,docs/archive/skills/old/**,retired
{WS}/implementation/Old/** (2 files),archive,{WS}/docs/archive/packages/Old/**,closed
{WS}/docs/how to.md,keep,,odd name
{WS}/methodology/GUIDE.md,move,{WS}/docs/guide/GUIDE.md,standing
{WS}/methodology/** (1 files),archive,{WS}/docs/archive/methodology/**,closed
{SV}/docs/a.md,move,{SV}/docs/guide/a.md,note
{SV}/docs/b.md,move,{SV}/docs/guide/b.md,note
{SV}/.claude/skills/old/** (1 files),remove-copy,,copy
{PY}/.agents/skills/x/** (1 files),remove-copy,,copy
{PY}/backend/** (1 files),archive,{PY}/docs/archive/backend/**,stub
"""


def run(*argv: str, cwd: Path, code: int | None = 0) -> str:
    done = subprocess.run(argv, cwd=cwd, check=False, capture_output=True, text=True, encoding="utf-8")
    text = done.stdout + done.stderr
    if code is not None and done.returncode != code:
        raise AssertionError(f"exit {done.returncode}, not {code}: {' '.join(argv)}\n{text}")
    return text


class RestructureCase(unittest.TestCase):
    def setUp(self) -> None:
        self.assertTrue((KIT / "tools/rename_date_first.py").is_file(), f"no Repo Hygiene Kit at {KIT}")
        holder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(holder.cleanup)
        # below a `.tmp` on purpose: the link checker leaves such paths out, and a rehearsal lies there
        self.top = Path(holder.name).resolve() / ".tmp" / "p"
        self.top.mkdir(parents=True)
        (self.top / "dispositions.csv").write_text(CSV, encoding="utf-8")
        self.project = self.top / "project"
        self.project.mkdir()
        self.build()

    def write(self, repo: str, rel: str, text: str) -> None:
        path = self.project / repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))

    def read(self, repo: str, rel: str) -> str:
        return (self.project / repo / rel).read_bytes().decode("utf-8")

    def commit(self, repo: str) -> None:
        run("git", "add", "-A", ".", cwd=self.project / repo)
        run("git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "x", cwd=self.project / repo)

    def build(self) -> None:
        for repo in (".", *(f"PlantLibrary_{s}" for s in SUITES)):
            (self.project / repo).mkdir(exist_ok=True)
            run("git", "init", "-q", cwd=self.project / repo)
            run("git", "config", "core.autocrlf", "false", cwd=self.project / repo)
            self.write(repo, "CLAUDE.md", "# Guide\n")
            self.write(repo, ".gitignore", ".tmp/\n" + ("PlantLibrary_*/\n" if repo == "." else ""))
        with (self.top / "dispositions.csv").open("a", encoding="utf-8") as handle:
            for repo in ("", *(f"PlantLibrary_{s}/" for s in SUITES)):
                handle.write("".join(f"{repo}{f},keep,,standing\n" for f in ("AGENTS.md", ".gitignore")))
                handle.write(f"{repo}CLAUDE.md,keep,,guide\n" if repo else "")
        real = HERE.parents[1] / WS / "scripts/check_markdown_links.py"
        checker = os.environ.get("LINK_CHECKER") or real
        self.write(WS, "scripts/check_markdown_links.py", Path(checker).read_text(encoding="utf-8"))
        self.write(WS, "scripts/check_markdown_links_baseline.txt", "\n")
        # the superproject
        self.write(".", "rework/INDEX.md", "# rework\n\n| File | What |\n|---|---|\n| `PROMPTS_run_2026-10-13.md` | The run |\n"
                                           "| `REGISTER_open_2026-12-22.md` | What is open |\n")
        self.write(".", "rework/PROMPTS_run_2026-10-13.md", "# Run\n\nSee `rework/REGISTER_open_2026-12-22.md`.\n")
        self.write(".", "rework/REGISTER_open_2026-12-22.md", "# Open\n")
        self.write(".", "reviews/INDEX.md", "# reviews\n\n## Renamed 2026-10-01\n\n| old | new |\n|---|---|\n")
        self.write(".", "reviews/tool.py", 'LINE = re.compile(r"^x\\.\\d+ .*\\.\\d+$")\n')
        self.write(".", ".claude/skills/old/SKILL.md", "old\n")
        self.write(".", "scripts/tool.py", 'PAGE = "rework/REGISTER_open_2026-12-22.md"\nOLD = r"rework\\PROMPTS_run_2026-10-13.md"\n')
        self.write(".", "AGENTS.md", "# Frozen\n\n`rework/PROMPTS_run_2026-10-13.md`\n")
        # the Workspace
        self.write(WS, "implementation/Old/STATE.md", "# Old\n\n[guide](../../methodology/GUIDE.md) [beside](PLAN.md)\n")
        self.write(WS, "implementation/Old/PLAN.md", "# Plan\n")
        self.write(WS, "methodology/GUIDE.md", "# The guide\r\n\r\n[old](../implementation/Old/STATE.md#old) `implementation/Old/PLAN.md`\r\n")
        self.write(WS, "methodology/notes.txt", "x\n")
        self.write(WS, f"{V1}/TASK.md", "# Task\n\n[g](../../methodology/GUIDE.md) `../Old/STATE.md` `proposal/PROPOSAL_v1_2026-07-10.md`\n"
                   "`../../../PlantLibrary_Server/docs/a.md:12` `D:\\x\\SW_Development\\rework\\REGISTER_open_2026-12-22.md`\n"
                   "`implementation/Old/` `implementation/Old/never/was.md` `implementation/Old/{STATE.md,PLAN.md}`\n"
                   "https://example.org/implementation/Old/STATE.md and my_methodology/GUIDE.md stay\n")
        self.write(WS, f"{V1}/journal/2026-10-01_a.md", "was `methodology/GUIDE.md`\n")
        self.write(WS, f"{V1}/proposal/PROPOSAL_v1_2026-07-10.md", "# V1\n")
        # Server, PyApp
        for name in "ab":
            self.write(SV, f"docs/{name}.md", f"# {name}\n")
        self.write(SV, ".claude/skills/old/SKILL.md", "old\n")
        self.write(SV, "app/main.py", '"""See docs/a.md."""\n')
        self.write(SV, "app/doc.py", 'DOC = ROOT / "docs" / "b.md"\nTREES = [("PlantLibrary_Workspace", "methodology"), ("docs", "none.md"),\n'
                   '         ("PlantLibrary_Workspace", "implementation/Old")]\n')
        self.write(PY, "backend/main.py", "x = 1\n")
        self.write(PY, "app/x.py", "# backend/main.py\n")
        self.write(PY, ".claude/skills/x/SKILL.md", "x\n")
        self.write(PY, ".agents/skills/x/SKILL.md", "x\n")
        roots = {".": "rework,reviews", WS: f"{V1}/proposal"}
        for repo in (".", *(f"PlantLibrary_{s}" for s in SUITES)):
            root = roots.get(repo, f"{V1}/planning")
            run(sys.executable, "-B", str(KIT / "installer/install.py"), "--target", ".", "--roots", root, "--floor", "0", cwd=self.project / repo)
            record = "\n## 2026-10-01 — anchored\n\n### D-2026-10-01-01 — anchored\n\nFloor 0.\n"
            if repo == WS:
                self.write(WS, f"{V1}/proposal/INDEX.md", self.read(WS, f"{V1}/proposal/INDEX.md") + "\n- `PROPOSAL_v1_2026-07-10.md`\n")
                record += ("\n- exempt-tree: implementation/Old — frozen; closed\n"
                           "- held-name: methodology/GUIDE.md — live; cited by CLAUDE.md:1; target on release: x\n"
                           "- held-name: implementation/Old/PLAN.md — frozen; cited by AGENTS.md:1; target on release: x\n")
            path = "hygiene/HYGIENE_DECISIONS.md"
            self.write(repo, path, self.read(repo, path) + record)
            self.commit(repo)

    def tool(self, *args: str, code: int | None = 0) -> str:
        return run(sys.executable, "-B", str(HERE / "restructure.py"), *args, "--project", str(self.project), "--kit", str(KIT),
                   "--csv", str(self.top / "dispositions.csv"), cwd=self.top, code=code)

    def apply(self, repo: str, *more: str, code: int = 0) -> str:
        return self.tool("apply", "--repo", repo, "--entry-id", ENTRY, "--date", "2026-12-24", *more, code=code)


class PlanTests(RestructureCase):
    def test_plan_changes_nothing_and_names_what_waits(self) -> None:
        out = self.tool("plan", "--out", str(self.top / "out"))
        self.assertIn("plan — green", out)
        self.assertIn("PY1-P11 has not run: 1 files stay (backend 1)", out)
        self.assertIn("2 remove-copy files compared by blob id: 2 equal", out)
        self.assertIn(f"{WS}: held-name implementation/Old/PLAN.md", out)
        table = (self.top / "out/mapping.tsv").read_text(encoding="utf-8")
        self.assertIn(f"{WS}\timplementation/Old/\tdocs/archive/packages/Old/", table)
        hand = [r for r in (self.top / "out/by_hand.tsv").read_text(encoding="utf-8").splitlines() if "app/doc.py" in r]
        self.assertEqual([f"{SV}\tapp/doc.py\t1\tdocs/b.md", f"{SV}\tapp/doc.py\t2\t{WS}/methodology"], hand)
        self.assertNotIn("backend", table)
        for repo in (".", WS, SV, PY):
            self.assertEqual("", run("git", "status", "--porcelain", cwd=self.project / repo))

    def test_a_done_queue_line_ends_the_wait(self) -> None:
        self.write(PY, "implementation/QUEUE.md", "| status | id |\n|---|---|\n| done abc1234 | PY1-P11 | plan |\n")
        self.commit(PY)
        self.assertNotIn("has not run", self.tool("plan"))

    def test_an_uncovered_file_stops_plan_and_apply(self) -> None:
        self.write(SV, "odd.md", "x\n")
        self.commit(SV)
        self.assertRegex(self.tool("plan", code=1), rf"STOP: 1 tracked files[^\n]*\n  {SV}/odd\.md")
        self.assertIn("1 tracked files have no line", self.apply(WS, code=2))

    def test_a_copy_that_changed_is_red_and_never_removed(self) -> None:
        self.write(SV, ".claude/skills/old/SKILL.md", "changed\n")
        self.commit(SV)
        self.assertIn("NOT EQUAL", self.tool("plan", code=1))
        self.apply(SV, "--copies")
        self.assertEqual("changed\n", self.read(SV, ".claude/skills/old/SKILL.md"))


class ApplyTests(RestructureCase):
    def test_the_workspace(self) -> None:
        out = self.apply(WS)
        self.assertIn("0 red", out)
        task = self.read(WS, f"{V1}/TASK.md")
        for new in ("[g](../../docs/guide/GUIDE.md)", "`../../docs/archive/packages/Old/STATE.md`", "`proposal/2026-07-10_PROPOSAL_v1.md`",
                    "`../../../PlantLibrary_Server/docs/guide/a.md:12`", "`D:\\x\\SW_Development\\docs\\plans\\2026-12-22_REGISTER_open.md`",
                    "`docs/archive/packages/Old/`", "`docs/archive/packages/Old/never/was.md`", "`docs/archive/packages/Old/{STATE.md,PLAN.md}`",
                    "https://example.org/implementation/Old/STATE.md and my_methodology/GUIDE.md stay"):
            self.assertIn(new, task)
        guide = self.read(WS, "docs/guide/GUIDE.md")  # a moved file: its links are made anew, its CRLF stays
        self.assertEqual("# The guide\r\n\r\n[old](../archive/packages/Old/STATE.md#old) `docs/archive/packages/Old/PLAN.md`\r\n", guide)
        self.assertIn("`methodology/GUIDE.md`", self.read(WS, f"{V1}/journal/2026-10-01_a.md"))
        self.assertIn("(../../methodology/GUIDE.md)", self.read(WS, "docs/archive/packages/Old/STATE.md"))
        self.assertIn("docs/archive/packages/Old/STATE.md:3 -> ../../methodology/GUIDE.md",
                      self.read(WS, "scripts/check_markdown_links_baseline.txt"))
        self.assertIn("| `implementation/Old/` | `docs/archive/packages/Old/` |", self.read(WS, "docs/archive/RENAMED.md"))
        record = self.read(WS, "hygiene/HYGIENE_DECISIONS.md")
        for line in ("- release: implementation/Old —", "- release: implementation/Old/PLAN.md —", "- release: methodology/GUIDE.md —",
                     "- held-name: docs/guide/GUIDE.md — live; cited by"):
            self.assertIn(line, record)
        self.assertIn(f"| `{V1}/proposal` | proposal | date-first |", self.read(WS, "hygiene/CONSUMED_HYGIENE.md"))
        self.assertFalse((self.project / WS / "methodology").exists())
        status = run("git", "status", "--porcelain", cwd=self.project / WS)
        self.assertNotRegex(status, r"(?m)^(.[^ ]|\?\?)")  # all staged
        self.commit(WS)
        self.assertIn("nothing to do", self.tool("apply", "--repo", WS, "--entry-id", "D-2026-12-24-91"))

    def test_all_repositories_then_verify(self) -> None:
        for repo in (WS, "PlantLibrary_SharedContracts", SV, "PlantLibrary_Dashboard", "PlantLibrary_AndroidApp", PY, "."):
            self.apply(repo)
            if run("git", "status", "--porcelain", cwd=self.project / repo):
                self.commit(repo)
        out = self.tool("verify")
        self.assertIn("verify — green: 0 old names in live text, 0 dead rows", out)
        self.assertEqual('PAGE = "docs/plans/2026-12-22_REGISTER_open.md"\n'
                         'OLD = r"docs\\archive\\2026-10_master-rework\\2026-10-13_PROMPTS_run.md"\n', self.read(".", "scripts/tool.py"))
        self.assertIn("| `2026-12-22_REGISTER_open.md` | What is open |", self.read(".", "docs/plans/INDEX.md"))
        self.assertIn("`rework/PROMPTS_run_2026-10-13.md`", self.read(".", "AGENTS.md"))
        self.assertEqual('"""See docs/guide/a.md."""\n', self.read(SV, "app/main.py"))  # docs/ into docs/guide/
        self.assertIn('ROOT / "docs" / "b.md"', self.read(SV, "app/doc.py"))  # a path in pieces is for a person
        self.assertIn(f"by hand: {SV}/app/doc.py:1 docs/b.md", out)
        self.assertIn('("PlantLibrary_Workspace", "docs/archive/packages/Old")', self.read(SV, "app/doc.py"))  # one piece holds it
        self.assertEqual("x = 1\n", self.read(PY, "backend/main.py"))  # waits
        # verify is red for a planted old name, and for a row that leads nowhere
        self.write(SV, "app/late.py", "# docs/a.md\n")
        self.commit(SV)
        self.assertIn(f"old name: {SV}/app/late.py:1 docs/a.md -> docs/guide/a.md", self.tool("verify", code=1))
        run("git", "rm", "-q", "docs/guide/b.md", cwd=self.project / SV)
        self.assertIn("dead row: PlantLibrary_Server: docs/b.md", self.tool("verify", code=1))

    def test_a_regular_expression_and_a_done_line_stay(self) -> None:
        line = "| {} | S-1 | task | rework/PROMPTS_run_2026-10-13.md |\n"
        self.write(".", "implementation/QUEUE.md", line.format("done abc1234") + line.format("todo"))
        self.commit(".")
        self.apply(".")
        self.assertEqual('LINE = re.compile(r"^x\\.\\d+ .*\\.\\d+$")\n', self.read(".", "docs/audits/tool.py"))
        done, todo = self.read(".", "implementation/QUEUE.md").splitlines()
        self.assertIn("rework/PROMPTS_run_2026-10-13.md", done)
        self.assertIn("docs/archive/2026-10_master-rework/2026-10-13_PROMPTS_run.md", todo)

    def test_index_is_the_same_on_a_second_run_and_takes_a_new_file(self) -> None:
        self.apply(".")
        before = self.read(".", "docs/plans/INDEX.md")
        self.tool("index", "--repo", ".")
        self.assertEqual(before, self.read(".", "docs/plans/INDEX.md"))
        self.write(".", "docs/plans/2026-12-25_PLAN_next.md", "# The next plan\n")
        run("git", "add", "docs/plans", cwd=self.project)
        self.tool("index", "--repo", ".")
        lines = self.read(".", "docs/plans/INDEX.md").splitlines()
        self.assertLess(lines.index("| `2026-12-25_PLAN_next.md` | The next plan |"),
                        lines.index("| `2026-12-22_REGISTER_open.md` | What is open |"))

    def test_copies_go_only_with_the_flag_and_where_no_check_compares_them(self) -> None:
        self.assertIn("1 copies removed", self.apply(SV, "--copies"))
        self.assertFalse((self.project / SV / ".claude/skills/old").exists())
        self.apply(PY, "--copies")
        self.assertTrue((self.project / PY / ".agents/skills/x/SKILL.md").exists())

    def test_apply_refuses(self) -> None:
        self.assertIn("mint it after the search", self.tool("apply", "--repo", SV, code=2))
        self.write(SV, "app/main.py", "dirty\n")
        self.assertIn("the tree is not clean", self.apply(SV, code=2))
        self.assertTrue((self.project / SV / "docs/a.md").exists())

    def test_a_link_that_was_broken_before_is_no_red(self) -> None:
        self.write(SV, "docs/a.md", "# a\n\n[gone](nowhere.md)\n")
        self.commit(SV)
        self.assertIn("1 broken before, 1 after: 0 new", self.apply(SV))

    def test_a_link_that_breaks_is_red_and_the_tree_stays_staged(self) -> None:
        self.write(SV, "app/README.md", "# app\n\n[skill](../.claude/skills/old/SKILL.md)\n")
        self.commit(SV)
        out = self.apply(SV, "--copies", code=1)
        self.assertIn(f"red: {SV}/app/README.md:3 -> ../.claude/skills/old/SKILL.md (file not found)", out)
        self.assertIn("R  docs/a.md -> docs/guide/a.md", run("git", "status", "--porcelain", cwd=self.project / SV))


class MoveTests(RestructureCase):
    def test_a_failed_move_takes_the_others_back(self) -> None:
        sys.path.insert(0, str(HERE))
        self.addCleanup(sys.path.remove, str(HERE))
        import restructure

        base = self.project / SV
        with self.assertRaisesRegex(restructure.Refused, "1 moves before it were taken back"):
            restructure.move_files(base, {"docs/a.md": "x/a2.md", "docs/none.md": "x/none2.md"}, ["docs/a.md", "docs/b.md", "docs/none.md"])
        self.assertEqual("", run("git", "status", "--porcelain", cwd=base))


if __name__ == "__main__":
    unittest.main()
