"""One home for the skills: take the superproject's skills and agents out of the six suites.

    python scripts/layout/skills_home.py                     the plan for every suite; writes nothing
    python scripts/layout/skills_home.py plan --suite PyApp  the plan for one
    python scripts/layout/skills_home.py apply --suite PyApp the act in one suite, checked and committed; no push

Step SUP-2 of docs/plans/2026-12-24_PROMPTS_master-runbook.md (section 3, R-13; audit SK-07, SK-09, FO-04). In one suite,
in one commit:

- every file under .claude/skills/<name>/ and .claude/agents/<name>.md whose name the superproject holds, or holds
  retired in docs/archive/skills/, is removed. Its git blob must be one the superproject held at that same path in its own
  history; one that is not stops the suite, because it carries a change that lives nowhere else;
- every file under .agents/skills/ and .github/skills/ whose blob equals the suite's own .claude/skills/ file, which
  stays, is removed. One that differs is left and named. Where that ends the two mirrors, .agents and .github go into
  design/conformance/frozen_runtimes.txt, so that the Design Kit neither compares nor writes them again, and
  .github/hooks/impeccable.json goes, whose hook calls a removed file;
- the suite's CLAUDE.md says where the skills come from, and hygiene/HYGIENE_DECISIONS.md gets the entry. Its id is the
  next free one of the day over the superproject, the suites, their branches and worktrees, in text and in file names.

`apply` refuses a suite that is not on main, whose index is not empty or whose tree has a change of its own (a file that
differs only in its line endings has none). It runs the suite's hygiene check and, where the suite has one, its design
conformance check on the result. When one is red it writes every file back and commits nothing. It never pushes.

Exit 0 done or planned, 1 refused or red, 2 could not run.
"""

from __future__ import annotations

import argparse
import datetime
import os
import re
import subprocess
import sys
import textwrap
from dataclasses import dataclass, field
from pathlib import Path

ORDER = ("Workspace", "Server", "SharedContracts", "Dashboard", "AndroidApp", "PyApp")
SUBJECT = "harness: skills come from the superproject (audit SK-09, FO-04)"
OWN = (".claude/skills/", ".claude/agents/")
MIRRORS = (".agents", ".github")
HOOK = ".github/hooks/impeccable.json"
FROZEN = "design/conformance/frozen_runtimes.txt"
GUIDE = "CLAUDE.md"
RECORD = "hygiene/HYGIENE_DECISIONS.md"
OLD = re.compile(
    r"The shared skills and agents under `\.claude/` are byte-identical mirrors of the superproject's: never edit one"
    r" here; a need of this suite goes into this file or a package's `SCOPE\.md`\."
)
NEW = (
    "The shared skills and agents are the superproject's too, and no copy is kept here: a session started by hand in"
    " this folder is `claude --add-dir ..`, the driver's sessions get it themselves. A need of this suite goes into"
    " this file or a package's `SCOPE.md`."
)
FREEZE = {
    ".agents": ".agents # its skill copies are removed, no tool here reads them: master audit 2026-12-24, FO-04",
    ".github": ".github # its skill copies are removed, no tool here reads them (workflows stay): FO-04",
}


class Refused(Exception):
    """The suite stays as it is, and why."""


def git(repo: Path, *args: str, stdin: str | None = None, ok: tuple[int, ...] = (0,)) -> str:
    done = subprocess.run(
        ["git", "-C", str(repo), *args], input=None if stdin is None else stdin.encode("utf-8"), capture_output=True
    )
    if done.returncode not in ok:
        raise RuntimeError(f"git {' '.join(args[:3])} in {repo}: {done.stderr.decode('utf-8', 'replace').strip()}")
    return done.stdout.decode("utf-8", "replace")


def tracked(repo: Path, *paths: str) -> dict[str, str]:
    """Path -> blob id of HEAD."""
    found = {}
    for entry in git(repo, "ls-tree", "-r", "-z", "HEAD", "--", *paths).split("\0"):
        if entry:
            meta, path = entry.split("\t", 1)
            found[path] = meta.split()[2]
    return found


def held(root: Path) -> dict[str, set[str]]:
    """Path -> every blob the superproject's history has held there."""
    raw = git(root, "log", "--format=", "--raw", "--no-abbrev", "--no-renames", "--diff-merges=separate", "--", *OWN)
    found: dict[str, set[str]] = {}
    for row in raw.splitlines():
        if row.startswith(":"):
            meta, path = row.split("\t", 1)
            blob = meta.split()[3]
            if set(blob) != {"0"}:
                found.setdefault(path, set()).add(blob)
    return found


def names(root: Path) -> set[tuple[str, str]]:
    """(the folder below .claude, the name) of every skill and agent the superproject holds or has retired."""
    found = set()
    for path in tracked(root, *OWN, "docs/archive/skills"):
        parts = path.split("/")
        if parts[0] == ".claude":
            found.add((parts[1], parts[2]))
        else:
            found.add(("agents" if len(parts) == 4 else "skills", parts[3]))
    return found


def changes(repo: Path) -> list[str]:
    """What differs from HEAD, untracked files too; a file that differs in its line endings only does not."""
    found = {p for p in git(repo, "ls-files", "-z", "-o", "--exclude-standard").split("\0") if p}
    for row in git(repo, "diff", "--ignore-cr-at-eol", "--no-renames", "--numstat", "-z", "HEAD").split("\0"):
        cells = row.split("\t", 2)
        if len(cells) == 3 and cells[:2] != ["0", "0"]:
            found.add(cells[2])
    gone = git(repo, "diff", "--no-renames", "--name-only", "--diff-filter=ADT", "-z", "HEAD")
    return sorted(found | {p for p in gone.split("\0") if p})


def next_id(root: Path, day: str) -> str:
    """The next free D-<day>-<nn>, after the highest one that stands anywhere."""
    form = re.compile(rf"D-{day}-(\d\d)(?!\d)")
    taken = set()
    for repo in [root, *(p for p in root.glob("PlantLibrary_*") if (p / ".git").exists())]:
        refs = git(repo, "for-each-ref", "--format=%(refname)", "refs/heads", "refs/remotes").split()
        for ref in ["HEAD", *refs]:
            taken.update(form.findall(git(repo, "ls-tree", "-r", "--name-only", ref)))
            taken.update(form.findall(git(repo, "grep", "-h", "-o", f"D-{day}-[0-9]*", ref, "--", ok=(0, 1))))
        trees = [r[9:] for r in git(repo, "worktree", "list", "--porcelain").splitlines() if r.startswith("worktree ")]
        for tree in (Path(t) for t in trees if Path(t).is_dir()):
            taken.update(form.findall(git(tree, "grep", "--untracked", "-h", "-o", f"D-{day}-[0-9]*", ok=(0, 1))))
            taken.update(form.findall(git(tree, "ls-files", "-o", "-c", "--exclude-standard")))
    number = max((int(n) for n in taken), default=0) + 1
    if number > 99:
        raise Refused(f"no free decision id is left for {day}")
    return f"D-{day}-{number:02d}"


@dataclass
class Plan:
    suite: str
    repo: Path
    copies: list[str] = field(default_factory=list)  # the superproject's files
    mirrors: list[str] = field(default_factory=list)  # equal to the suite's own .claude/skills
    hook: list[str] = field(default_factory=list)
    freeze: list[str] = field(default_factory=list)
    guide: bool = False
    left: list[str] = field(default_factory=list)
    refusals: list[str] = field(default_factory=list)

    @property
    def removed(self) -> list[str]:
        return [*self.copies, *self.mirrors, *self.hook]


def text_of(path: Path) -> tuple[str, str]:
    """The text with LF, and the ending the file is written back with."""
    raw = path.read_bytes().decode("utf-8")
    return raw.replace("\r\n", "\n"), "\r\n" if "\r\n" in raw else "\n"


def guide_with_new_sentence(text: str) -> str | None:
    """The guide with the sentence changed and its paragraph wrapped as it was; None when it is not there."""
    paragraphs = text.split("\n\n")
    for at, paragraph in enumerate(paragraphs):
        lines = paragraph.split("\n")
        flat, count = OLD.subn(lambda _: NEW, " ".join(lines))
        if count == 1:
            width = 0 if len(lines) == 1 else max(map(len, lines))
            wrapped = textwrap.wrap(flat, width, break_long_words=False, break_on_hyphens=False) if width else [flat]
            return "\n\n".join([*paragraphs[:at], "\n".join(wrapped), *paragraphs[at + 1 :]])
    return None


def plan(root: Path, suite: str, known: set[tuple[str, str]], blobs: dict[str, set[str]]) -> Plan:
    repo = root / f"PlantLibrary_{suite}"
    if not (repo / ".git").exists():
        raise RuntimeError(f"{repo} is not checked out")
    out = Plan(suite, repo)
    branch = git(repo, "branch", "--show-current").strip()
    if branch != "main":
        out.refusals.append(f"it is on {branch or 'no branch'}, not on main")
    if git(repo, "diff", "--cached", "--name-only"):
        out.refusals.append("its index holds staged changes")
    if own := changes(repo):
        out.refusals.append(f"its tree has {len(own)} change(s) of its own: {', '.join(own[:5])}")

    mine = tracked(repo, *OWN)
    for path, blob in mine.items():
        if tuple(path.split("/")[1:3]) not in known:
            continue
        out.copies.append(path)
        if blob not in blobs.get(path, ()):
            out.refusals.append(f"{path} is no copy: the superproject never held {blob[:10]} there")
    staying = {path: blob for path, blob in mine.items() if path not in set(out.copies)}
    for mirror in MIRRORS:
        for path, blob in tracked(repo, f"{mirror}/skills").items():
            if staying.get(".claude" + path[len(mirror) :]) == blob:
                out.mirrors.append(path)
            else:
                out.left.append(f"{path} (equal to no file that stays)")
    if out.mirrors:
        out.hook = list(tracked(repo, HOOK))
        frozen = [row.split("#")[0].strip() for row in (repo / FROZEN).read_text("utf-8").splitlines()]
        out.freeze = [m for m in MIRRORS if m not in frozen]
    if out.removed:
        out.guide = guide_with_new_sentence(text_of(repo / GUIDE)[0]) is not None
        if not out.guide:
            out.refusals.append(f"{GUIDE} does not hold the sentence about the mirrors")
    return out


def entry(found: Plan, ident: str, commit: str) -> str:
    counts = f"{len(found.copies)} files under `.claude/skills/` and `.claude/agents/`"
    acts = [
        f"{counts} are removed: each one's git blob is one the superproject held at the same path (its commit"
        f" `{commit}` and before). Its `.claude/` and `docs/archive/skills/` are their home now."
    ]
    if found.mirrors:
        acts.append(
            f"{len(found.mirrors)} files under `.agents/skills/` and `.github/skills/` are removed: each one's git blob"
            " equals this repository's own `.claude/skills/` file, which stays. No tool in use here reads the two"
            f" folders. `{HOOK}` goes with them, because its hook calls a removed file; `.github/workflows/` stays."
        )
        acts.append(
            f"`{FROZEN}` names `.agents` and `.github`: the Design Kit neither compares nor writes them again. If a"
            " tool that reads them comes into use, the two lines are taken out and the Kit's installer writes them."
        )
    if found.left:
        acts.append("Left where it is, for review: " + "; ".join(f"`{x.split(' (')[0]}`" for x in found.left) + ".")
    acts.append(f"`{GUIDE}` says that a session started by hand here is `claude --add-dir ..`. `.codex/` is not edited.")
    items = "\n".join(
        textwrap.fill(act, 118, initial_indent=f"{n}. ", subsequent_indent="   ", break_long_words=False,
                      break_on_hyphens=False)
        for n, act in enumerate(acts, 1)
    )
    head = textwrap.fill(
        "Step `SUP-2` of the superproject's `docs/plans/2026-12-24_PROMPTS_master-runbook.md`, under its section 3, R-13"
        " (skills come from the superproject alone), adopted by the operator on 2026-12-24 with the master audit"
        " (findings SK-07, SK-09, FO-04). Written by the superproject's `scripts/layout/skills_home.py`.",
        118, break_long_words=False, break_on_hyphens=False,
    )
    day = ident[2:12]
    return (
        f"\n## {day} — the skills have one home\n\n### {ident} — copies of the superproject's skills removed\n\n"
        f"{head}\n\nPreconditions measured {day}: on `main`, the tree without a change of its own, every file below"
        f" compared by\nblob id. The id is the next free one of the day over the seven repositories, their branches and"
        f" worktrees.\n\nDispositions:\n\n{items}\n\nNo directive line: no root, exemption, hold or allowlist entry"
        f" changes.\n\nVerify after: `python scripts/hygiene/repo_hygiene_check.py check`, 0 violations.\n\n"
        f"Commit line: `{SUBJECT}`\n"
    )


def show(found: Plan) -> None:
    print(f"{found.suite}: {len(found.removed)} files to remove ({len(found.copies)} of the superproject's,"
          f" {len(found.mirrors)} mirrors, {len(found.hook)} hook file)")
    folders = sorted({"/".join(p.split("/")[:3]) for p in found.removed})
    for row in textwrap.wrap(", ".join(folders), 116, break_on_hyphens=False):
        print(f"    {row}")
    if found.freeze:
        print(f"  {FROZEN}: + {', '.join(found.freeze)}")
    for row in found.left:
        print(f"  left: {row}")
    for row in found.refusals:
        print(f"  REFUSED: {row}")


def checks(repo: Path) -> list[tuple[str, list[str]]]:
    found = [("hygiene", [sys.executable, "-B", "scripts/hygiene/repo_hygiene_check.py", "check"])]
    if (repo / FROZEN).is_file():
        found.append(("the Kit's parity", ["node", "scripts/design/check-parity.mjs"]))
        found.append(("design conformance", ["node", "scripts/design/run-all.mjs", "--out-dir", ".tmp/skills_home"]))
    return found


def apply(root: Path, found: Plan) -> None:
    repo = found.repo
    if found.refusals:
        raise Refused("; ".join(found.refusals))
    if not found.removed:
        print(f"{found.suite}: nothing to do")
        return
    commit = git(root, "rev-parse", "--short=7", "HEAD").strip()
    ident = next_id(root, datetime.date.today().isoformat())
    edited = [GUIDE, RECORD, *([FROZEN] if found.freeze else [])]
    before = {path: (repo / path).read_bytes() for path in [*found.removed, *edited]}

    try:
        for path in found.removed:
            (repo / path).unlink()
            for folder in (repo / path).parents:
                if folder == repo or any(folder.iterdir()):
                    break
                folder.rmdir()
        text, ending = text_of(repo / GUIDE)
        write(repo / GUIDE, str(guide_with_new_sentence(text)), ending)
        text, ending = text_of(repo / RECORD)
        write(repo / RECORD, text.rstrip("\n") + "\n" + entry(found, ident, commit), ending)
        if found.freeze:
            text, ending = text_of(repo / FROZEN)
            write(repo / FROZEN, text.rstrip("\n") + "\n" + "".join(FREEZE[m] + "\n" for m in found.freeze), ending)
        stage(repo, before)
        for name, command in checks(repo):
            done = subprocess.run(command, cwd=repo, capture_output=True, text=True, encoding="utf-8", errors="replace")
            rows = (done.stdout + done.stderr).strip().splitlines()
            print(f"  {name}: exit {done.returncode}: {rows[-1] if rows else ''}")
            if done.returncode:
                raise Refused(f"{name} is red, nothing is committed:\n" + "\n".join(rows[-15:]))
        listed = git(repo, "diff", "--cached", "--no-renames", "--name-only", "-z").split("\0")
        if (staged := {p for p in listed if p}) != set(before):
            raise Refused(f"the index holds other files than planned: {sorted(staged ^ set(before))[:5]}")
        body = f"{len(found.removed)} byte-equal copies removed; {ident}."
        git(repo, "commit", "-q", "-F", "-", stdin=f"{SUBJECT}\n\n{body}\n")
    except BaseException:
        for path, raw in before.items():
            (repo / path).parent.mkdir(parents=True, exist_ok=True)
            (repo / path).write_bytes(raw)
        stage(repo, before)
        print(f"{found.suite}: every file is written back")
        raise
    sha = git(repo, "rev-parse", "--short=7", "HEAD").strip()
    print(f"{found.suite}: {len(found.removed)} files removed, {ident}, commit {sha}, not pushed")
    if stay := [d for d in {"/".join(p.split("/")[:3]) for p in found.removed} if (repo / d).exists()]:
        print(f"  still there, with files git ignores: {', '.join(sorted(stay))}")


def write(path: Path, text: str, ending: str) -> None:
    path.write_bytes(text.replace("\n", ending).encode("utf-8"))


def stage(repo: Path, paths: dict[str, bytes]) -> None:
    git(repo, "add", "-A", "--pathspec-from-file=-", "--pathspec-file-nul", stdin="\0".join(paths))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("verb", nargs="?", choices=("plan", "apply"), default="plan")
    parser.add_argument("--suite", choices=ORDER, help="one suite; `apply` needs it")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2], help="the superproject")
    options = parser.parse_args()
    if options.verb == "apply" and not options.suite:
        parser.error("apply takes one suite at a time: --suite")
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    root = options.root.resolve()
    try:
        known, blobs = names(root), held(root)
        found = [plan(root, suite, known, blobs) for suite in ([options.suite] if options.suite else ORDER)]
        for each in found:
            show(each)
        if options.verb == "apply":
            apply(root, found[0])
        elif not options.suite:
            print(f"plan: {sum(len(f.removed) for f in found)} files in {len(found)} suites; nothing was written")
        return 1 if any(f.refusals for f in found) else 0
    except Refused as why:
        print(f"refused: {why}")
        return 1
    except (RuntimeError, OSError) as error:
        print(f"could not run: {error}")
        return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
