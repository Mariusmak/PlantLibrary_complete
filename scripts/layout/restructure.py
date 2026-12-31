#!/usr/bin/env python3
"""Move the seven repositories to the docs/ tree with date-first names (audit FO-01 to FO-03, FO-11).

    python scripts/layout/restructure.py plan [--out <dir>]
    python scripts/layout/restructure.py apply --repo <name> --entry-id D-YYYY-MM-DD-nn [--copies]
    python scripts/layout/restructure.py verify [--repo <name>]
    python scripts/layout/restructure.py index --repo <name>

`<name>` is a suite's folder name, or `.` for the superproject. The input is the audit's
`areas/03_dispositions.csv`; a group line `x/** (n files)` stands for every tracked file under `x` that has no
line of its own; a file born after the census takes its line from LATE_RULES; a file that neither covers
stops `plan` and `apply` with a list.

`plan` writes nothing in the project. `apply` changes one repository's working tree and index and never
commits: `git mv`, the references in live files (to the new paths of all seven repositories),
`docs/archive/RENAMED.md`, the `INDEX.md` files, the hygiene pin and one decision entry. It ends with the
hygiene check and the link check, and leaves the tree staged when either is red. Journals, validation and
decision records, archived and frozen files keep their old names, which resolve through the RENAMED tables.

Nothing is deleted. A `remove-copy` line is reported only; `--copies` removes such a copy after its blob id
equals the origin's once more, and only where nothing else still compares it.

Taken from the Repo Hygiene Kit instead of built again (`--kit`, read-only): the date-first name forms, the
pin and record parsers, the checker's run, appending with a file's own line ending.

Exit codes: 0 done and green; 1 a red (listed); 2 refused, nothing changed. Stdlib only; git on PATH.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import functools
import importlib.util
import os
import posixpath
import re
import subprocess
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

sys.dont_write_bytecode = True

SUITES = ("PlantLibrary_Workspace", "PlantLibrary_SharedContracts", "PlantLibrary_Server", "PlantLibrary_PyApp",
          "PlantLibrary_Dashboard", "PlantLibrary_AndroidApp")
REPOS = (".", *SUITES)
CSV_PLACES = ("rework/AUDIT_master-audit_2026-12-24/areas/03_dispositions.csv",
              "docs/audits/2026-12-24_AUDIT_master-audit/areas/03_dispositions.csv")
RENAMED = "docs/archive/RENAMED.md"
PIN, RECORD = "hygiene/CONSUMED_HYGIENE.md", "hygiene/HYGIENE_DECISIONS.md"
ROOT_FOLDERS = ("docs/plans", "docs/audits", "docs/journal", "docs/evidence")
LINK_CHECKER = "PlantLibrary_Workspace/scripts/check_markdown_links.py"
LINK_BASELINE = "scripts/check_markdown_links_baseline.txt"

# Rows that code, tests, packaging or a guide of the suite must follow (FO-08): the suite's own line does them.
WAITS = {"PlantLibrary_PyApp": ("PY1-P11", ("backend/", "Dockerfile", "docker-compose.yml", "Documentation/", "GUI/",
                                            ".docpipeline/", "run_docs_pipeline.sh", ".vscode/"))}

# Files born after the census: (repository or *, pattern, action, new path, why). The census's own rules, for the
# places where files are born; anything else stops the plan.
LIVE = r"^implementation/(System_V\d+_Implementation|Design_Migration_V\d+|Garden_Planner_V\d+)/"
LATE_RULES = (
    (".", r"^rework/AUDIT_master-audit_2026-12-24/(.+)$", "move", r"docs/audits/2026-12-24_AUDIT_master-audit/\1", "the master audit"),
    (".", r"^rework/PROMPTS_master-runbook_2026-12-24\.md$", "move", "docs/plans/2026-12-24_PROMPTS_master-runbook.md", "the open runbook"),
    (".", r"^rework/EVIDENCE_(.+)_(\d{4}-\d\d-\d\d)\.md$", "move", r"docs/evidence/\2_EVIDENCE_\1.md", "evidence of no package"),
    (".", r"^archive/skills/(.+)$", "archive", r"docs/archive/skills/\1", "retired skill (SUP-2)"),
    (".", r"^rework/PROMPTS_(.+)_(\d{4}-\d\d-\d\d)\.md$", "move", r"docs/plans/\2_PROMPTS_\1.md", "a runbook of the open program"),
    (".", r"^rework/PROPOSAL_(.+)_(\d{4}-\d\d-\d\d)/(.+)$", "move", r"docs/plans/\2_PROPOSAL_\1/\3", "a proposal set"),
    (".", r"^handovers/HANDOVER_(.+)_(\d{4}-\d\d-\d\d)\.md$", "move", r"docs/journal/\2_HANDOVER_\1.md", "a handover of the open program"),
    ("PlantLibrary_Workspace", r"^docs/proposals/PROPOSAL_(.+)_(\d{4}-\d\d-\d\d)/(.+)$", "move", r"docs/plans/\2_PROPOSAL_\1/\3",
     "a proposal set"),
    ("*", r"^(NOW\.md|\.claude/.+|\.github/.+|hygiene/.+|scripts/.+|docs/(plans|audits|journal|evidence|guide|system|archive)/.+)$",
     "keep", "", "born in its place"),
    ("*", LIVE, "keep", "", "live package"),
    ("*", r"^implementation/(QUEUE|README|FINDINGS)\.md$", "keep", "", "queue, package index, findings"),
    ("*", (r"^(app|backend|src|core|feature|tests|e2e|public|design|deploy|openapi|resources|alembic|gradle|generated|schemas"
           r"|api-examples|page-contracts|sync-contracts|design-tokens)/"), "keep", "", "product"),
)

# Classes of the files that hold references. Only `live` is rewritten.
KIT_FILES = re.compile(r"^(\.(claude|agents|github)/skills/(impeccable|design-gate|design-audit|gallery-governance)/|\.github/hooks/"
                       r"|design/|scripts/design/|scripts/hygiene/|tests/test_repo_hygiene_kit\.py$)")
RECORD_FILES = re.compile(LIVE + r"((journal|validation|decisions|views|current_state|evidence)/|(.*/)?STATE_\d{4}-\d\d)")
CONTRACT_FILES = re.compile(r"^(generated|openapi|schemas|design-tokens)/")
# A folder whose files part, but whose name in a text means one of the places (Markdown only; code is read by hand).
MEANT = {"PlantLibrary_Workspace/system_description": "PlantLibrary_Workspace/docs/system",
         "PlantLibrary_Workspace/system_description/PlantLibrary_System_Description": "PlantLibrary_Workspace/docs/system",
         "PlantLibrary_Workspace/docs/proposals": "PlantLibrary_Workspace/docs/plans"}
SELF = ("scripts/layout/restructure.py", "scripts/layout/test_restructure.py")
# Files that name an old place on purpose: the batch that moved it, the test that keeps it out of live text, an ignored folder on disk.
SAYS_OLD = {("PlantLibrary_PyApp", ".gitignore"), ("PlantLibrary_PyApp", "tests/test_repo_hygiene.py"),
            ("PlantLibrary_PyApp", "implementation/System_V1_Implementation/batches/PY1-B46.md"),
            ("PlantLibrary_Server", "implementation/System_V1_Implementation/batches/SV1-B23.md")}

_GROUP = re.compile(r"^(.*)/\*\* \(\d+ files\)$")
_TYPES = "PROPOSAL|PROMPTS|PROMPT|PLAN|EVIDENCE|AUDIT|REGISTER|MATRIX|SNAPSHOT|HANDOVER|FINDING"
_CH = r"[\w.\-~%+@]"
_TOKEN = re.compile(rf"(?<![\w.\-/\\~%@])(?:[A-Za-z]:(?=[/\\]))?(?:(?:{_CH}*[/\\]+)+{_CH}*|(?:{_TYPES})_{_CH}+)")
_LINK = re.compile(r"(\]\()(<?)([^)\s>]+)")
_PARTS = re.compile(r"""(["'])[\w.\-/]+\1(?:\s*[/,]\s*(["'])[\w.\-/]+\2)+""")  # ROOT / "docs" / "x.md", join("docs", "x.md")
_ROW = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|")
_EARLIER = re.compile(r"^\|\s*`([^`]+)`[^|]*\|\s*`([^`]+)`")
_INDEX_ROW = re.compile(r"^\|\s*`([^`|]+)`\s*\|\s*(.*?)\s*\|\s*$")
_INDEX_LINE = re.compile(r"^- \d{4}-\d\d-\d\d · `?([^`·]+?)`? · [A-Z]+ · (.+)$")
_SHAPE = re.compile(r"<TYPE>_<topic>_<(?:YYYY-MM-DD|date)>")
_PROJECT_MARK = re.compile(r"^(.*?(?:SW_Development|Programmierung/PlantLibrary)/)(.*)$")
_SUITE_MARK = re.compile(r"^(.*?)(" + "|".join(SUITES) + r")(?:/(.*))?$")


class Refused(Exception):
    """Exit 2; nothing was changed."""


# --------------------------------------------------------------------------- git, the kit


def git(repo: Path, *args: str, stdin: bytes | None = None, write: bool = False) -> bytes:
    env = dict(os.environ) if write else dict(os.environ, GIT_OPTIONAL_LOCKS="0")
    proc = subprocess.run(["git", "-c", "core.quotepath=off", "-c", "core.longpaths=true", "-C", str(repo), *args], check=False,
                          capture_output=True, input=stdin, env=env, timeout=900)
    if proc.returncode != 0:
        raise Refused(f"git {args[0]} in {repo}: {proc.stderr.decode('utf-8', 'replace').strip()[:600]}")
    return proc.stdout


def load_module(name: str, path: Path):
    if not path.is_file():
        raise Refused(f"not found: {path}")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def full(repo: str, rel: str) -> str:
    """A repository-relative path as a project-relative one."""
    return rel if repo == "." else f"{repo}/{rel}" if rel else repo


def split_full(path: str) -> tuple[str, str]:
    head, _, rest = path.partition("/")
    return (head, rest) if head in SUITES else (".", path)


def parents(path: str) -> list[str]:
    parts = path.split("/")
    return ["/".join(parts[:n]) for n in range(1, len(parts))]


# --------------------------------------------------------------------------- the plan: files and their new paths


@dataclass
class Item:
    repo: str
    old: str
    new: str
    action: str
    why: str
    waits: str = ""


@dataclass
class Plan:
    project: Path
    blobs: dict[str, dict[str, str]] = field(default_factory=dict)  # repo -> path -> blob id
    items: dict[tuple[str, str], Item] = field(default_factory=dict)
    copies: list[tuple[str, str, str, str]] = field(default_factory=list)  # repo, path, origin, verdict
    uncovered: list[str] = field(default_factory=list)
    late: list[tuple[str, str, str]] = field(default_factory=list)
    checks: list[str] = field(default_factory=list)
    problems: list[str] = field(default_factory=list)
    earlier: dict[str, list[tuple[str, str]]] = field(default_factory=dict)  # rows of the RENAMED tables

    def moves(self, repo: str) -> dict[str, str]:
        """old -> new for the files that `apply` moves in this repository."""
        return {i.old: i.new for (r, _), i in self.items.items() if r == repo and i.new and not i.waits}


def tracked(repo: Path) -> dict[str, str]:
    out = {}
    for entry in git(repo, "ls-files", "-s", "-z").decode("utf-8", "surrogateescape").split("\0"):
        if entry and not entry.startswith("160000"):
            meta, path = entry.split("\t", 1)
            out[path] = meta.split()[1]
    return out


def line_done(project: Path, repo: str, line_id: str) -> bool:
    queue = project / repo / "implementation/QUEUE.md"
    if not queue.is_file():
        return False
    return bool(re.search(rf"^\|\s*done\b[^|]*\|\s*{re.escape(line_id)}\s*\|", queue.read_text(encoding="utf-8"), re.MULTILINE))


def renamed_rows(path: Path) -> list[tuple[str, str]]:
    if not path.is_file():
        return []
    rows = [_ROW.match(line) for line in path.read_text(encoding="utf-8").splitlines()]
    return [(m[1], m[2]) for m in rows if m]


def make_plan(project: Path, csv_path: Path | None, kit) -> Plan:
    plan = Plan(project)
    csv_path = csv_path or next((project / p for p in CSV_PLACES if (project / p).is_file()), project / CSV_PLACES[0])
    if not csv_path.is_file():
        raise Refused(f"no dispositions: {csv_path}")
    exact, groups = {}, {}
    with csv_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            group = _GROUP.match(row["path"])
            (groups if group else exact)[group[1] if group else row["path"]] = row
    for repo in REPOS:
        plan.blobs[repo] = tracked(project / repo)
        plan.earlier[repo] = renamed_rows(project / repo / RENAMED)
    for repo in REPOS:
        flips = date_first_renames(project / repo, plan.blobs[repo], kit)
        line_id, prefixes = WAITS.get(repo, ("", ()))
        waiting = bool(line_id) and not line_done(project, repo, line_id)
        for rel in plan.blobs[repo]:
            place = full(repo, rel)
            row, new = exact.get(place), ""
            if row:
                new = split_full(row["new_path"])[1] if row["new_path"] else ""
            else:
                folder = next((f for f in reversed(parents(place)) if f in groups and f not in SUITES), None)
                if folder:
                    row = groups[folder]
                    if row["new_path"]:
                        new = split_full(row["new_path"].removesuffix("/**"))[1] + place[len(folder):]
            if row:
                action, why = row["action"], row["reason"]
            else:
                late = next(((m, a, n, w) for r, p, a, n, w in LATE_RULES if r in ("*", repo) and (m := re.match(p, rel))), None)
                if late is None:
                    plan.uncovered.append(place)
                    continue
                match, action, template, why = late
                new = match.expand(template) if template else ""
                plan.late.append((place, action, why))
            if action == "keep" and rel in flips:
                action, new, why = "rename", flips[rel], "dated file of a live package (FO-01)"
            if action == "check":
                plan.checks.append(f"{place} — {why}")
            item = Item(repo, rel, new, action, why)
            if waiting and new and rel.startswith(prefixes):
                item.waits = line_id
            plan.items[(repo, rel)] = item
    for (repo, rel), item in plan.items.items():
        if item.action == "remove-copy":
            plan.copies.append((repo, rel, *compare_copy(plan, repo, rel)))
    for repo in REPOS:
        moves = plan.moves(repo)
        stay = {p.lower() for p in plan.blobs[repo] if p not in moves}
        seen: dict[str, str] = {}
        for old, new in moves.items():
            if new.lower() in stay or new.lower() in seen:
                plan.problems.append(f"collision in {repo}: {old} -> {new}")
            seen[new.lower()] = old
            if os.name == "nt" and len(str(project / repo / new)) > 259:
                plan.problems.append(f"path longer than 259 characters: {full(repo, new)}")
    return plan


def date_first_renames(repo: Path, files: dict[str, str], kit) -> dict[str, str]:
    """The dated files and set folders in the roots of live packages, by the kit's own name forms."""
    pin = kit.checker.load_pin(repo / PIN)
    record = kit.checker.load_record(repo / RECORD, repo, RECORD)
    rules = kit.checker.Rules(repo, pin, record)
    types = tuple(kit.checker.TYPE_ENUM) + tuple(record.enum_add)
    out = {}
    for root in pin.roots:
        if not re.match(LIVE, root.path + "/"):
            continue
        for rel in files:
            if not rel.startswith(root.path + "/"):
                continue
            head, _, tail = rel[len(root.path) + 1:].partition("/")
            place = f"{root.path}/{head}"
            if rules.is_held(place) or rules.is_exempt(place):
                continue
            new = kit.new_path(place, types, is_dir=bool(tail))
            if new:
                out[rel] = new + ("/" + tail if tail else "")
    return out


def compare_copy(plan: Plan, repo: str, rel: str) -> tuple[str, str]:
    """The origin of a remove-copy line and whether the blob ids are equal now."""
    if rel.startswith((".agents/", ".github/")):
        origin_repo, origin = repo, ".claude/" + rel.split("/", 1)[1]
        candidates = [origin]
    else:
        origin_repo, origin = ".", rel
        candidates = [rel, "docs/archive/skills/" + rel.removeprefix(".claude/skills/").removeprefix(".claude/"),
                      "archive/skills/" + rel.removeprefix(".claude/skills/").removeprefix(".claude/")]
    blob = plan.blobs[repo][rel]
    for candidate in candidates:
        if candidate in plan.blobs[origin_repo]:
            same = plan.blobs[origin_repo][candidate] == blob
            return full(origin_repo, candidate), "equal" if same else "NOT equal"
    return full(origin_repo, origin), "origin missing"


# --------------------------------------------------------------------------- old path -> new path


def compact(moves: dict[str, str], files) -> list[tuple[str, str]]:
    """The table of the moves: one row per folder that moves whole with its names unchanged, else one per file."""
    tree: dict[str, list[str]] = defaultdict(list)
    for path in files:
        for folder in parents(path):
            tree[folder].append(path)
    rows, done = [], set()
    for path in sorted(moves):
        if path in done:
            continue
        for folder in parents(path):
            under = tree[folder]
            tail = path[len(folder):]
            if not moves[path].endswith(tail):
                continue
            base = moves[path][: -len(tail)]
            if base and not (base + "/").startswith(folder + "/") and all(moves.get(p) == base + p[len(folder):] for p in under):
                rows.append((folder + "/", base + "/"))
                done.update(under)
                break
        else:
            rows.append((path, moves[path]))
            done.add(path)
    return rows


class Mapping:
    """Every old path of the project and its new one: the plan's moves and the rows of the RENAMED tables."""

    def __init__(self, plan: Plan, planned: bool = True) -> None:
        self.files: dict[str, str] = {}
        self.exists: set[str] = set()
        self.folders: set[str] = set()
        self.after: set[str] = set()
        folder_rows: dict[str, str] = {}
        for repo in REPOS:
            now = plan.blobs[repo]
            moves = plan.moves(repo) if planned else {}
            for old, new in moves.items():
                self.files[full(repo, old)] = full(repo, new)
            exact_new = {new for old, new in plan.earlier[repo] if not old.endswith("/")}
            for old, new in plan.earlier[repo]:
                if not old.endswith("/"):
                    if new in now and old not in now:
                        self.files.setdefault(full(repo, old), full(repo, moves.get(new, new)))
                    continue
                folder_rows[full(repo, old[:-1])] = full(repo, new[:-1])
                for path in now:
                    if path.startswith(new) and path not in exact_new and old + path[len(new):] not in now:
                        self.files.setdefault(full(repo, old + path[len(new):]), full(repo, path))
            for path in now:
                self.exists.add(full(repo, path))
                self.after.add(full(repo, moves.get(path, path)))
        for path in self.exists:
            self.folders.update(parents(path))
        self.after_folders = {f for p in self.after for f in parents(p)}
        self.moved_folders = self._folders(folder_rows)
        self.names = self._names()
        self.suffixes = self._suffixes()

    def _folders(self, folder_rows: dict[str, str]) -> dict[str, str | None]:
        """A folder that is gone after the moves: its one new place, or None when its files part."""
        bases: dict[str, set[str]] = defaultdict(set)
        for old, new in self.files.items():
            repo, old_rel = split_full(old)
            prefix = "" if repo == "." else repo + "/"
            old_dir, new_dir = posixpath.dirname(old_rel), posixpath.dirname(split_full(new)[1])
            for folder in ([*parents(old_dir), old_dir] if old_dir else []):
                below = old_dir[len(folder):]
                if not below:
                    bases[prefix + folder].add(prefix + new_dir)
                elif new_dir.endswith(below):
                    bases[prefix + folder].add(prefix + new_dir[: -len(below)])
                else:
                    bases[prefix + folder].add("")
        held = Counter(folder for old in self.files for folder in parents(old))
        self.whole = {f for f in bases if held[f] > 1} | folder_rows.keys()
        out = {f: next(iter(b)) if len(b) == 1 and "" not in b else None for f, b in bases.items() if f not in self.after_folders}
        out.update({f: n for f, n in folder_rows.items() if f not in self.after_folders})
        return out

    def _names(self) -> dict[str, str | None]:
        """Base names that change (files, set folders); None when a file keeps the old name somewhere."""
        names: dict[str, str | None] = {}
        for old, new in [*self.files.items(), *((o, n) for o, n in self.moved_folders.items() if n)]:
            a, b = old.rsplit("/", 1)[-1], new.rsplit("/", 1)[-1]
            if a != b and re.match(rf"^(?:{_TYPES})_", a):
                names[a] = b if names.get(a, b) == b else None
                if a.endswith(".md"):
                    names.setdefault(a[:-3], b[:-3])
        for path in self.after | self.after_folders:
            name = path.rsplit("/", 1)[-1]
            if name in names:
                names[name] = None
        return names

    def _suffixes(self) -> dict[str, set[tuple[str, str]]]:
        """Path ends of two and more segments -> (old, new) of what they can mean; new == '' for a file that stays."""
        out: dict[str, set[tuple[str, str]]] = defaultdict(set)

        def ends(path: str):
            parts = split_full(path)[1].split("/")
            return ("/".join(parts[n:]) for n in range(len(parts) - 1))

        for old, new in self.files.items():
            for end in ends(old):
                out[end].add((old, new))
        for old, new in self.moved_folders.items():
            for end in ends(old):
                out[end].add((old, new or "?"))
        for path in (self.exists | self.folders) - self.files.keys() - self.moved_folders.keys():
            for end in ends(path):
                if end in out:
                    out[end].add((path, ""))
        return dict(out)

    def target(self, path: str, follow: bool = True) -> tuple[str, str]:
        """('move', new) | ('part', '') a folder whose files part | ('stay', path) | ('none', '')

        A path that never existed below a folder that moves whole follows the folder, when the folder's own
        path is no everyday word (`strategy/proposal` is prose, `strategy/Cross_Platform_Strategy/x` is not) and
        more than one moved file, or a row of its own, says that the folder moved.
        """
        if path in self.files and path not in self.after:
            return "move", self.files[path]
        if path in self.moved_folders:
            new = self.moved_folders[path]
            return ("move", new) if new else ("part", "")
        if path in self.exists or path in self.folders or path in self.after or path in self.after_folders:
            return "stay", path
        for folder in reversed(parents(path)) if follow else ():
            if folder in self.exists or folder in self.folders and folder not in self.moved_folders:
                break
            inside = split_full(folder)[1]
            if folder in self.whole and self.moved_folders.get(folder) and ("/" in inside or "_" in inside):
                return "move", self.moved_folders[folder] + path[len(folder):]
        return "none", ""


# --------------------------------------------------------------------------- the references


@dataclass(frozen=True)
class Ref:
    repo: str
    file: str
    line: int
    old: str
    new: str
    how: str  # link | own | project | end | name | parts (built from quoted pieces)
    klass: str  # live | record | history | frozen | kit | contract | hand


def file_class(repo: str, rel: str, item: Item | None) -> str:
    if repo == "." and rel in SELF:
        return "self"
    if rel == "AGENTS.md" or rel.startswith(".codex/"):
        return "frozen"
    if rel in (PIN, RENAMED, "docs/archive/INDEX.md") or (repo, rel) == ("PlantLibrary_Workspace", LINK_BASELINE):
        return "self"
    if rel == RECORD or (repo, rel) in SAYS_OLD:
        return "record"
    place = item.new if item and item.new else rel
    if place.startswith("docs/archive/") or rel.startswith(("implementation/MVP/", "references/")):
        return "history"
    if re.fullmatch(r"docs/((plans|audits|journal|evidence)/)?INDEX\.md", place):
        return "record"  # written by this script; its words may tell a former name
    if RECORD_FILES.match(rel) or place.startswith("docs/evidence/") or re.match(r"docs/audits/[^/]+_AUDIT_", place):
        return "record"
    if KIT_FILES.match(rel):
        return "kit"
    if repo == "PlantLibrary_SharedContracts" and CONTRACT_FILES.match(rel):
        return "contract"
    return "live"


class Rewriter:
    def __init__(self, mapping: Mapping) -> None:
        self.m = mapping
        self.token = functools.lru_cache(maxsize=None)(self._token)

    # -- one path-like word; returns (kind, new word, how): kind is '' | 'edit' | 'hand'
    def _token(self, word: str, repo: str, folder: str, new_folder: str, open_end: bool, markdown: bool) -> tuple[str, str, str]:
        if word.startswith("//") or re.match(r"\\[^\w\\/]", word):  # a comment, a regular expression
            return "", "", ""
        sep = "\\\\" if "\\\\" in word else "\\" if "\\" in word and "/" not in word else "/"
        path = re.sub(r"[\\/]+", "/", word)
        tail = path[len(path.rstrip("/.")):] if path.rstrip("/.") else ""
        path = path[: len(path) - len(tail)] if tail else path
        glob = ""
        if open_end and not word.endswith(("/", "\\")):
            path, _, glob = path.rpartition("/")
            tail, glob = "", "/" + glob
        if not path or path.strip("./") == "":
            return "", "", ""

        def render(new: str) -> str:
            return (new + glob + tail).replace("/", sep)

        if "/" not in path and not tail.startswith("/") and not glob:
            new = self.m.names.get(path, "")
            if new is None:
                return "hand", "", "name"
            return ("edit", render(new), "name") if new else ("", "", "")

        lead = ""
        if path.startswith("/"):
            lead, path = "/", path.lstrip("/")
        for prefix, base, rel, how in self._readings(path, repo, folder, lead):
            # a plain word is first tried beside its own file: only what exists there counts
            kind, new = self.m.target(full(base, rel) if rel else base, follow=how != "dir" or prefix != "")
            if kind == "none" and how == "own" and prefix.startswith("."):
                break
            if kind == "none":
                continue
            meant = MEANT.get(full(base, rel) if rel else base) if kind == "part" and markdown else None
            if meant:
                kind, new = "move", meant
            if kind == "part":
                return "hand", "", how
            if kind == "stay":
                return "", "", how
            if how == "dir":
                shown = posixpath.relpath(new, new_folder or ".")
                if not prefix and shown.startswith("../"):
                    shown = split_full(new)[1] if split_full(new)[0] == repo else new
                how = "own"
            elif split_full(new)[0] != base:
                shown = new
            else:
                shown = prefix + split_full(new)[1]
            return ("edit", render(lead + shown), how) if shown != path else ("", "", how)

        if "/" not in path:  # `PROPOSAL_x_<date>/`: a set folder by its name alone
            new = self.m.names.get(path) if tail.startswith("/") else ""
            return ("edit", render(lead + new), "name") if new else ("", "", "")
        found = self.m.suffixes.get(path)
        if not found:
            return self._name_inside(path, render, lead)
        if any(not new for _, new in found):
            return "", "", "end"
        shown = {path if (new + "/").endswith("/" + path + "/") else split_full(new)[1] for _, new in found}
        if "?" in {new for _, new in found} or len(shown) > 1:
            return "hand", "", "end"
        new = shown.pop()
        return ("edit", render(lead + new), "end") if new != path else ("", "", "end")

    def _readings(self, path: str, repo: str, folder: str, lead: str):
        suite = _SUITE_MARK.match(path)
        if suite and (suite[1] == "" or suite[1].endswith("/")):
            if re.fullmatch(r"(\.\./)+", suite[1]):
                yield "..", *self._joined(folder, path), "dir"
            if suite[3] is not None:
                yield f"{suite[1]}{suite[2]}/", suite[2], suite[3], "project"
            return
        mark = _PROJECT_MARK.match(path)
        if mark:
            yield mark[1], ".", mark[2], "project"
            return
        if path.startswith(("./", "../")):
            yield ".", *self._joined(folder, path), "dir"
            above = path
            while above.startswith("../"):
                above = above[3:]
            yield path[: len(path) - len(above)], repo, above, "own"
            if repo != ".":
                yield path[: len(path) - len(above)], ".", above, "project"
            return
        if folder and not lead:
            yield "", *self._joined(folder, path), "dir"
        yield "", repo, path, "own"
        if repo != ".":
            yield "", ".", path, "project"

    @staticmethod
    def _joined(folder: str, path: str) -> tuple[str, str]:
        joined = posixpath.normpath(posixpath.join(folder, path))
        return (".", "\0") if joined.startswith("..") else split_full(joined)

    def _name_inside(self, path: str, render, lead: str) -> tuple[str, str, str]:
        """A path that resolves nowhere may still end in a name that changes (`proposal/PROPOSAL_x_<date>.md`)."""
        parts = path.split("/")
        new = [self.m.names.get(p, p) for p in parts]
        if None in new:
            return "hand", "", "name"
        return ("edit", render(lead + "/".join(new)), "name") if new != parts else ("", "", "")

    def text(self, text: str, repo: str, rel: str, new_rel: str, klass: str) -> tuple[str, list[Ref]]:
        """The text with its references rewritten (for a live file), and every reference found."""
        refs: list[Ref] = []
        folder, new_folder = posixpath.dirname(full(repo, rel)), posixpath.dirname(full(repo, new_rel))
        markdown = rel.endswith(".md")
        out, in_block, in_fence, changed, of_file = [], False, False, False, klass
        index, in_renamed = posixpath.basename(rel) == "INDEX.md", False
        for number, line in enumerate(text.split("\n"), start=1):
            klass = "record" if rel == "implementation/QUEUE.md" and re.match(r"\| done\b", line) else of_file  # only open lines are live
            if "repo-hygiene:begin" in line:
                in_block = True
            if in_block:
                in_block = "repo-hygiene:end" not in line
                out.append(line)
                continue
            if markdown and line.lstrip().startswith(("```", "~~~")):
                in_fence = not in_fence
            if index and line.startswith("#"):
                in_renamed = "Renamed" in line
            if in_renamed:  # an index's own table of old names stays what it is
                out.append(line)
                continue
            spans: list[tuple[int, int, str]] = []
            links: list[tuple[int, int]] = []
            if markdown and not in_fence and "](" in line:
                masked = re.sub(r"`[^`]*`", lambda m: " " * len(m[0]), line)
                for match in _LINK.finditer(masked):
                    start, end = match.span(3)
                    links.append((start, end))
                    new = self.link(match[3], folder, new_folder)
                    if new is not None:
                        spans.append((start, end, new))
                        # a link that breaks only because its own file moves is no old name
                        refs.append(Ref(repo, rel, number, match[3], new, "link", klass))
            if "/" in line or "\\" in line or "_2" in line:
                for match in _TOKEN.finditer(line):
                    start, end = match.span()
                    if any(a < end and start < b for a, b in links):
                        continue
                    word = match[0]
                    if word[:2] in ("\\n", "\\r", "\\t") and len(word) > 2 and word[2] not in "/\\":
                        word, start = word[2:], start + 2
                    open_end = line[end:end + 1] in ("*", "<", "{", "…", "$", "[") and line[end:end + 2] != "</"
                    kind, new, how = self.token(word, repo, folder, new_folder, open_end, markdown)
                    if kind == "edit":
                        spans.append((start, end, new))
                        refs.append(Ref(repo, rel, number, word, new, how, klass))
                    elif kind == "hand":
                        refs.append(Ref(repo, rel, number, word, "", how, "hand" if klass == "live" else klass))
            for match in _PARTS.finditer(line) if not markdown else ():
                pieces = re.findall(r"""["']([^"']+)["']""", match[0])
                word = "/".join(piece.strip("/") for piece in pieces)
                done = any(start < match.end() and match.start() < end for start, end, _ in spans)  # one piece holds the path
                if not done and self.token(word, repo, folder, new_folder, False, False)[0]:  # code is changed by a person
                    refs.append(Ref(repo, rel, number, word, "", "parts", "hand" if klass == "live" else klass))
            if klass == "live" and index and re.match(LIVE, rel) and _SHAPE.search(line):
                spans += [(*m.span(), "<YYYY-MM-DD>_<TYPE>_<topic>") for m in _SHAPE.finditer(line)]
            if klass == "live" and spans:
                for start, end, new in sorted(spans, reverse=True):
                    line = line[:start] + new + line[end:]
                changed = True
            out.append(line)
        return ("\n".join(out) if changed else text), refs

    def link(self, raw: str, folder: str, new_folder: str) -> str | None:
        if re.match(r"^[a-zA-Z][\w+.\-]*:", raw) or raw.startswith(("#", "/")):
            return None
        path, sharp, anchor = raw.partition("#")
        slash = "/" if path.endswith("/") else ""
        joined = posixpath.normpath(posixpath.join(folder, path.replace("\\", "/")))
        if joined.startswith(".."):
            return None
        kind, new = self.m.target(joined)
        if kind not in ("move", "stay"):
            return None
        shown = posixpath.relpath(new, new_folder or ".") + slash
        if posixpath.normpath(path) == posixpath.normpath(shown):
            return None
        return shown + sharp + anchor


_WORKER: Rewriter | None = None


def _start(mapping: Mapping) -> None:
    global _WORKER
    _WORKER = Rewriter(mapping)


def _scan(jobs: list[tuple[str, str, str, str, str]]) -> list[tuple[str, str, str | None, list[Ref]]]:
    results = []
    for path, repo, rel, new_rel, klass in jobs:
        try:
            data = Path(path).read_bytes()
        except OSError:
            continue
        if b"\0" in data[:8192]:
            continue
        text = data.decode("utf-8", "surrogateescape")
        new, refs = _WORKER.text(text, repo, rel, new_rel, klass)
        if refs:
            results.append((repo, rel, new if new != text else None, refs))
    return results


BINARY = (".png", ".jpg", ".jpeg", ".webp", ".ico", ".db", ".sqlite", ".zip", ".jar", ".pdf", ".docx", ".ttf", ".woff", ".woff2", ".pyc")


def scan(plan: Plan, mapping: Mapping, planned: bool = True) -> tuple[dict[tuple[str, str], str], list[Ref]]:
    """All files of the seven repositories: the new text of each live file that changes, and every reference."""
    jobs = []
    for repo in REPOS:
        for rel in plan.blobs[repo]:
            if rel.lower().endswith(BINARY):
                continue
            item = plan.items.get((repo, rel))
            klass = file_class(repo, rel, item)
            if klass == "self":
                continue
            new_rel = item.new if planned and item and item.new and not item.waits else rel
            jobs.append((str(plan.project / repo / rel), repo, rel, new_rel, klass))
    workers = min(6, max(1, (os.cpu_count() or 2) // 2)) if len(jobs) > 400 else 1
    edits, refs = {}, []
    if workers == 1:
        _start(mapping)
        results = _scan(jobs)
    else:
        with ProcessPoolExecutor(workers, initializer=_start, initargs=(mapping,)) as pool:
            chunks = [jobs[n::workers * 6] for n in range(workers * 6)]
            results = [r for part in pool.map(_scan, chunks) for r in part]
    for repo, rel, text, found in results:
        refs += found
        if text is not None:
            edits[(repo, rel)] = text
    # a skill or agent file that a suite mirrors byte for byte takes the superproject's text
    for repo in SUITES:
        for rel, blob in plan.blobs[repo].items():
            if rel.startswith(".claude/") and plan.blobs["."].get(rel) == blob and file_class(repo, rel, None) == "live":
                edits.pop((repo, rel), None)
                refs = [r for r in refs if (r.repo, r.file) != (repo, rel)]
                if (".", rel) in edits:
                    edits[(repo, rel)] = edits[(".", rel)]
                refs += [Ref(repo, rel, r.line, r.old, r.new, r.how, r.klass) for r in refs if (r.repo, r.file) == (".", rel)]
    refs.sort(key=lambda r: (REPOS.index(r.repo), r.file, r.line))
    return edits, refs


# --------------------------------------------------------------------------- the link check


def broken_links(project: Path, repo: str, files) -> dict[tuple[str, int], list[tuple[str, str]]]:
    """The Workspace's own link checker over one repository's tracked Markdown: (file, line) -> [(target, reason)].

    The checker leaves out every path with a folder such as `.tmp` in it: a project that lies below one (a
    rehearsal's clones) would pass unread, so the project's own ancestors are taken off its list.
    """
    checker = load_module("check_markdown_links", project / LINK_CHECKER)
    checker.EXCLUDE_DIR_NAMES = checker.EXCLUDE_DIR_NAMES - set(project.resolve().parts)
    checker.heading_slugs = functools.lru_cache(maxsize=None)(checker.heading_slugs)
    checker.find_case_mismatch = lambda resolved: None
    out: dict[tuple[str, int], list[tuple[str, str]]] = defaultdict(list)
    base = (project / repo).resolve()
    for rel in files:
        if rel.lower().endswith(".md") and not set(rel.split("/")[:-1]) & checker.EXCLUDE_DIR_NAMES and (base / rel).is_file():
            for _, line, target, reason in checker.check_file(base / rel, base, project.resolve(), False):
                out[(rel, line)].append((target, reason))
    return dict(out)


# --------------------------------------------------------------------------- hygiene: holds, roots, the entry


@dataclass
class Hygiene:
    releases: list[tuple[str, str, str]] = field(default_factory=list)  # kind, path, why
    declares: list[str] = field(default_factory=list)
    roots_before: list = field(default_factory=list)
    roots_after: list[tuple[str, str, str]] = field(default_factory=list)


def hygiene_changes(plan: Plan, repo: str, refs: list[Ref], kit) -> Hygiene:
    base = plan.project / repo
    pin = kit.checker.load_pin(base / PIN)
    record = kit.checker.load_record(base / RECORD, base, RECORD)
    moves, files = plan.moves(repo), plan.blobs[repo]
    after = {moves.get(p, p) for p in files}
    after_dirs = {f for p in after for f in parents(p)}
    out = Hygiene(roots_before=pin.roots)
    citers: dict[str, Counter] = defaultdict(Counter)
    names = {o.rsplit("/", 1)[-1] for o in moves}
    for ref in refs:
        for hit in {ref.old.replace("\\", "/").rstrip("/").rsplit("/", 1)[-1]} & names:
            citers[hit][ref.klass] += 1
    for rel, note in record.held.items():
        if rel not in moves:
            continue
        counts = citers[rel.rsplit("/", 1)[-1]]
        said = ", ".join(f"{n} {k}" for k, n in sorted(counts.items())) or "none found"
        if moves[rel].startswith("docs/archive/"):
            why = f"archived as {moves[rel]}; references by file class: {said}; an old name resolves through {RENAMED}"
        else:
            why = f"moved to {moves[rel]}, held there under the same terms; references by file class: {said}"
            out.declares.append(f"- held-name: {moves[rel]} — {note}")
        out.releases.append(("held-name", rel, why))
    gone = lambda rel: rel not in after and rel not in after_dirs
    for kind, trees in (("exempt-tree", record.exempt_trees), ("exempt-subfolder", record.exempt_subfolders)):
        for rel in trees:
            if gone(rel) and (rel in moves or any(p.startswith(rel + "/") for p in moves)):
                out.releases.append((kind, rel, "moved by git mv in this commit"))
    if "docs/archive" in after_dirs | {"docs/archive"} and "docs/archive" not in record.exempt_trees:
        out.declares.append("- exempt-tree: docs/archive — legacy; closed packages, finished tracks and retired texts, moved in by git mv; "
                            "outside every root")
    for line in sorted(record.held_lines):
        if line[0] in moves and posixpath.dirname(moves[line[0]]) in ROOT_FOLDERS:
            out.declares.append(f"- held-line: {moves[line[0]]}:{line[1]} — the file moved in this commit")
    for root in pin.roots:
        if root.path != "docs" and (root.path in after_dirs) and root.path not in ROOT_FOLDERS:
            out.roots_after.append((root.path, root.kind, "date-first"))
    for folder in ROOT_FOLDERS:
        if folder in after_dirs:
            out.roots_after.append((folder, "general", "date-first"))
    if "root-allowlist" in pin.modules:
        top_before, top_after = {p.split("/")[0] for p in files}, {p.split("/")[0] for p in after} | {"docs"}
        out.declares += [f"- allowlist: {t} — the docs/ tree (master runbook, R-11)" for t in sorted(top_after - record.allowlist)]
        out.declares += [f"- allowlist-remove: {t} — its files moved to docs/ in this commit"
                         for t in sorted((top_before - top_after) & record.allowlist)]
    return out


def new_pin(data: bytes, roots: list[tuple[str, str, str]]) -> bytes:
    """The pin with its roots table made anew; every other byte stays."""
    lines = data.split(b"\n")
    start = next(i for i, line in enumerate(lines) if line.startswith(b"## Deliverable roots"))
    first = next(i for i in range(start, len(lines)) if lines[i].startswith(b"|---"))
    last = first
    while last + 1 < len(lines) and lines[last + 1].startswith(b"|"):
        last += 1
    end = b"\r" if lines[first].endswith(b"\r") else b""
    rows = [f"| `{p}` | {k} | {f} |".encode() + end for p, k, f in roots]
    if last + 1 == len(lines) and not lines[last].endswith(b"\r"):
        rows[-1] = rows[-1].rstrip(b"\r")
    return b"\n".join([*lines[: first + 1], *rows, *lines[last + 1:]])


def entry_text(plan: Plan, repo: str, hygiene: Hygiene, refs: list[Ref], entry_id: str, today: str) -> list[str]:
    moves = plan.moves(repo)
    actions = Counter(plan.items[(repo, old)].action for old in moves)
    mine = [r for r in refs if r.repo == repo]
    live = [r for r in mine if r.klass == "live"]
    waiting = [i for (r, _), i in plan.items.items() if r == repo and i.waits]
    before = {(r.path, r.pattern) for r in hygiene.roots_before}
    lines = [
        f"## {today} — the docs/ tree and date-first names", "",
        f"### {entry_id} — files moved to docs/, date-first names, holds and roots redeclared", "",
        "Authority: the master runbook of 2026-12-24, section 3, R-11 (audit FO-01 to FO-03, FO-11). Carried out by the superproject's",
        "`scripts/layout/restructure.py apply`.", "", "Dispositions:", "",
        f"1. Moved by `git mv`: {len(moves)} files ({', '.join(f'{n} {a}' for a, n in sorted(actions.items()))}). The table is `{RENAMED}`:",
        "   an old name in a journal, a validation or decision record, a frozen or an archived file resolves through it.",
        f"2. References: {len(live)} rewritten in {len({r.file for r in live})} live files; {len(mine) - len(live)} left.",
        "3. Roots of the pin: " + ("; ".join(f"`{p}` {f}" for p, _, f in hygiene.roots_after) or "none") + "."
        + (" Dropped: " + ", ".join(f"`{p}`" for p, _ in sorted(before) if p not in {r[0] for r in hygiene.roots_after}) + "."
           if {p for p, _ in before} - {r[0] for r in hygiene.roots_after} else ""),
        f"4. Ended: {sum(k == 'held-name' for k, *_ in hygiene.releases)} holds, {sum(k != 'held-name' for k, *_ in hygiene.releases)} exempt trees or folders.",
    ]
    if waiting:
        lines.append(f"5. Not moved: {len(waiting)} files that wait for `{waiting[0].waits}`.")
    directives = [f"- release: {rel} — {why}" for _, rel, why in hygiene.releases] + hygiene.declares
    return [*lines, "", *directives] if directives else lines


# --------------------------------------------------------------------------- INDEX.md and RENAMED.md


TAKEN_OVER = "\n## Lines taken over from the indexes that were written anew\n"
PLACES = {"plans": "proposals, plans, runbooks, open registers", "audits": "audits, reviews, findings lists",
          "journal": "handovers and dated notes of no package", "evidence": "evidence of no package",
          "guide": "standing how-to texts", "system": "the canonical system description",
          "archive": "history; old names resolve through `archive/RENAMED.md`"}


def title_of(path: Path) -> str:
    if path.is_dir():
        for name in ("README.md", "INDEX.md", "STATE.md"):
            if (path / name).is_file():
                return title_of(path / name)
        documents = sorted(path.glob("*.md"))
        folders = sorted(p.name for p in path.iterdir() if p.is_dir())
        return title_of(documents[0]) if documents else "holds " + ", ".join(f"`{n}/`" for n in folders) if folders else ""
    if path.suffix != ".md":
        return ""
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("# "):
            return line[2:].strip().replace("|", "\\|")
    return ""


def index_text(base: Path, folder: str, files, old_lines: dict[str, str], archived=()) -> str:
    """A sorted listing, newest first. The words of a line that exists stay; a new line takes the document's title."""
    here = base / folder
    known, kept = dict(old_lines), ""
    if (here / "INDEX.md").is_file():
        text = (here / "INDEX.md").read_text(encoding="utf-8")
        kept = text.partition(TAKEN_OVER)[2].strip("\n") if folder == "docs/archive" else ""
        for line in text.partition(TAKEN_OVER)[0].splitlines():
            if m := _INDEX_ROW.match(line):
                known.setdefault(m[1].rstrip("/"), m[2])
    names = set()
    for path in files:
        if path.startswith(folder + "/"):
            head, slash, _ = path[len(folder) + 1:].partition("/")
            if folder == "docs/archive" and head == "packages" and slash:
                head = "/".join(path[len(folder) + 1:].split("/")[:2])
            names.add(head + slash)
    names -= {"INDEX.md", "RENAMED.md"}
    if folder == "docs":
        known = {n: w for n, w in PLACES.items()}
    dated = sorted((n for n in names if re.match(r"\d{4}-\d\d", n)), reverse=True)
    rows = [f"| `{n}` | {known.get(n.rstrip('/')) or title_of(here / n) or '—'} |"
            for n in [*dated, *sorted(names - set(dated))]]
    head = [f"# {folder}/ — index", "", "Written by the superproject's `scripts/layout/restructure.py index`, newest first; no line is added by hand."]
    if folder == "docs/archive":
        head.append("Old paths and names resolve through `RENAMED.md`. History: read for context, never for requirements.")
    more = [f"| `{n}` | {w} |" for n, w in archived]
    if more or kept:
        more = [TAKEN_OVER.strip("\n"), "", kept or "| Name | What |\n|---|---|", *more, ""]
    return "\n".join([*head, "", "| Name | What |", "|---|---|", *rows, "", *more])


def rewritten_indexes(plan: Plan, repo: str) -> list[str]:
    """The INDEX.md files that `apply` writes anew: their words are carried over, their "Renamed" rows go to RENAMED.md."""
    moves = plan.moves(repo)
    return [rel for rel in plan.blobs[repo] if posixpath.basename(rel) == "INDEX.md"
            and (rel == "docs/INDEX.md" or posixpath.dirname(moves.get(rel, "")) in ROOT_FOLDERS)]


def old_index_lines(plan: Plan, repo: str, rewriter: Rewriter) -> tuple[dict[str, str], list[tuple[str, str]]]:
    """What the indexes of today say, by the name after the move; and the lines of archived files whose index is rewritten."""
    known: dict[str, str] = {}
    archived: list[tuple[str, str]] = []
    moves, anew = plan.moves(repo), rewritten_indexes(plan, repo)
    gone = {posixpath.basename(n): n for n in moves.values() if n.startswith("docs/archive/")}
    for rel in sorted(plan.blobs[repo]):
        if posixpath.basename(rel) != "INDEX.md" or not (rel in moves or rel in anew):
            continue
        text = (plan.project / repo / rel).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
        text, _ = rewriter.text(text, repo, rel, "docs/plans/INDEX.md", "live")
        for line in text.partition("\n## Renamed")[0].split("\n"):
            m = _INDEX_ROW.match(line) or _INDEX_LINE.match(line)
            if not m or m[2].startswith("**held**"):
                continue
            name = posixpath.basename(m[1].strip().rstrip("/"))
            words = m[2] if "|" in line[:1] else m[2].replace("|", "\\|")
            known.setdefault(name, words)
            if rel in anew and name in gone:
                archived.append((gone[name].removeprefix("docs/archive/"), words))
    return known, sorted(archived, reverse=True)


def renamed_text(rows: list[tuple[str, str]], entry_id: str, today: str, old: str) -> str:
    head = old or ("# Renamed — old paths and where they are now\n\n"
                   "Paths are relative to this repository. A row that ends in `/` stands for everything below it; the longest row wins.\n"
                   "Journals, records, frozen and archived files keep the old names; this table resolves them.\n")
    table = [f"\n## {today} — `{entry_id}`\n", "| Old path | New path |", "|---|---|", *(f"| `{a}` | `{b}` |" for a, b in rows), ""]
    return head + "\n".join(table)


def earlier_names(plan: Plan, repo: str) -> list[tuple[str, str]]:
    """The rows of the "Renamed" tables in an INDEX.md that is written anew: old name -> today's place."""
    moves, rows = plan.moves(repo), []
    places = dict(moves)
    for old, new in compact(moves, plan.blobs[repo]):
        places[old.rstrip("/")] = new.rstrip("/")
    for rel in rewritten_indexes(plan, repo):
        folder, inside = posixpath.dirname(rel), False
        for line in (plan.project / repo / rel).read_text(encoding="utf-8").splitlines():
            if line.startswith("#"):
                inside = "Renamed" in line
            m = _EARLIER.match(line) if inside else None
            if m:
                old, new = (posixpath.normpath(posixpath.join(folder, c)) for c in m.groups())
                slash = "/" if m[2].endswith("/") else ""
                if new in places and old != new and (old + slash, places[new] + slash) not in rows:
                    rows.append((old + slash, places[new] + slash))
    return rows


# --------------------------------------------------------------------------- apply


def move_files(base: Path, moves: dict[str, str], files) -> int:
    """`git mv`, a whole folder at once where it moves whole and its new place is free.

    A folder that another program holds open cannot be renamed on Windows: its files are moved one by one, and the
    empty folder stays until that program lets go of it.
    """
    calls: list[tuple[list[str], str]] = []
    done: set[str] = set()
    for old, new in compact(moves, files):
        if old.endswith("/") and not (base / new).exists():
            calls.append(([old[:-1]], new[:-1]))
            done.update(p for p in moves if p.startswith(old))
    same_name: dict[tuple[str, str], list[str]] = defaultdict(list)
    for old, new in moves.items():
        if old in done:
            continue
        if posixpath.basename(old) == posixpath.basename(new):
            same_name[(posixpath.dirname(old), posixpath.dirname(new))].append(old)
        else:
            calls.append(([old], new))
    calls += [(olds, folder + "/") for (_, folder), olds in same_name.items()]
    made: list[tuple[str, str]] = []
    try:
        for olds, new in calls:
            (base / new).parent.mkdir(parents=True, exist_ok=True)
            if new.endswith("/"):
                (base / new).mkdir(parents=True, exist_ok=True)
            for n in range(0, len(olds), 100):
                try:
                    git(base, "mv", "--", *olds[n:n + 100], new, write=True)
                except Refused as exc:
                    under = [p for p in moves if p.startswith(olds[0] + "/")]
                    if "Permission denied" not in str(exc) or not under:
                        raise
                    for old in under:
                        (base / moves[old]).parent.mkdir(parents=True, exist_ok=True)
                        git(base, "mv", "--", old, moves[old], write=True)
                        made.append((old, moves[old]))
                    continue
                made += [(old, new + posixpath.basename(old) if new.endswith("/") else new) for old in olds[n:n + 100]]
    except Refused as exc:
        for old, new in reversed(made):
            (base / old).parent.mkdir(parents=True, exist_ok=True)
            git(base, "mv", "--", new, old, write=True)
        raise Refused(f"{exc} — the {len(made)} moves before it were taken back") from None
    for folder in sorted({f for p in moves for f in parents(p)}, key=len, reverse=True):  # git mv leaves an emptied parent
        if (base / folder).is_dir() and not any((base / folder).iterdir()):
            try:
                (base / folder).rmdir()
            except OSError:
                print(f"left: the empty folder {folder}, held open by another program")
    return len(calls)


def write_text(path: Path, text: str, like: bytes | None = None) -> None:
    """LF or CRLF as the file had it; a new file takes the platform's checkout form."""
    crlf = like.split(b"\n", 1)[0].endswith(b"\r") if like else os.name == "nt"
    text = text.replace("\r\n", "\n")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8", "surrogateescape"))


def apply(plan: Plan, repo: str, kit, args, out) -> int:
    base, today = plan.project / repo, args.date
    refuse = [f"{len(plan.uncovered)} tracked files have no line: {', '.join(plan.uncovered[:5])}"] if plan.uncovered else []
    refuse += plan.problems
    dirty = git(base, "status", "--porcelain", "--ignore-submodules=all").decode("utf-8", "replace").splitlines()
    if dirty:
        refuse.append(f"the tree is not clean ({len(dirty)} paths)")
    if b'"date-first"' not in (base / kit.INSTALLED_CHECKER).read_bytes():
        refuse.append("the installed hygiene checker does not know date-first: take in Kit 0.4.0 first")
    if not re.fullmatch(r"D-\d{4}-\d\d-\d\d-\d\d", args.entry_id or ""):
        refuse.append("--entry-id D-YYYY-MM-DD-nn is needed: mint it after the search of session rule 7")
    elif args.entry_id in (base / RECORD).read_text(encoding="utf-8"):
        refuse.append(f"{args.entry_id} is in the record already")
    code, lines = kit.run_installed_checker(kit.Repo(repo, base))
    if code != 0:
        refuse.append("the hygiene check is not green before the change: " + " / ".join(lines[-3:]))
    if refuse:
        raise Refused("; ".join(refuse))

    moves, files = plan.moves(repo), plan.blobs[repo]
    mapping = Mapping(plan)
    edits, refs = scan(plan, mapping)
    mine = {rel: text for (owner, rel), text in edits.items() if owner == repo}
    copies = [c for c in plan.copies if c[0] == repo and removable(plan, c)] if args.copies else []
    if not moves and not mine and not copies:
        out(f"restructure: {repo} — nothing to do")
        return 0
    hygiene = hygiene_changes(plan, repo, refs, kit)
    lines_before, archived = old_index_lines(plan, repo, Rewriter(mapping))
    anew = rewritten_indexes(plan, repo)
    mine = {rel: text for rel, text in mine.items() if rel not in anew}
    before = broken_links(plan.project, repo, files)
    rows = compact(moves, files) + earlier_names(plan, repo)
    pin, record = (base / PIN).read_bytes(), (base / RECORD).read_bytes()

    calls = move_files(base, moves, files)
    touched = [PIN, RECORD, RENAMED]
    for rel, text in mine.items():
        (base / moves.get(rel, rel)).write_bytes(text.encode("utf-8", "surrogateescape"))
        touched.append(moves.get(rel, rel))
    (base / PIN).write_bytes(new_pin(pin, hygiene.roots_after))
    (base / RECORD).write_bytes(kit.append(record, entry_text(plan, repo, hygiene, refs, args.entry_id, today)))
    old_table = (base / RENAMED).read_text(encoding="utf-8") if (base / RENAMED).is_file() else ""
    write_text(base / RENAMED, renamed_text(rows, args.entry_id, today, old_table))
    after = sorted({moves.get(p, p) for p in files})
    if copies:
        git(base, "rm", "-q", "--", *(c[1] for c in copies), write=True)
        after = [p for p in after if p not in {c[1] for c in copies}]
    for rel in anew:  # its words are carried over above
        (base / moves.get(rel, rel)).write_bytes(b"\r\n" if b"\r\n" in (base / moves.get(rel, rel)).read_bytes() else b"\n")
    touched += write_indexes(base, after, lines_before, archived)

    inverse = {new: old for old, new in moves.items()}
    left, pending, red = [], [], []
    applied = {(rel, line): found for (rel, line), found in broken_links(plan.project, repo, after).items()}
    planned = mapping.after | mapping.after_folders
    baseline = []
    for (rel, line), found in sorted(applied.items()):
        old = inverse.get(rel, rel)
        was = len(before.get((old, line), []))
        klass = file_class(repo, old, plan.items.get((repo, old)))
        for number, (target, reason) in enumerate(found):
            text = f"{full(repo, rel)}:{line} -> {target}"
            goal = posixpath.normpath(posixpath.join(posixpath.dirname(full(repo, rel)), target.partition("#")[0]))
            if number < was or klass != "live":
                baseline.append(text)
                if number >= was:
                    left.append(f"{text} ({reason})")
            elif split_full(goal)[0] != repo and goal in planned and not (plan.project / goal).exists():
                pending.append(f"{text} — waits for {split_full(goal)[0]}")
            else:
                red.append(f"{text} ({reason})")
    if repo == "PlantLibrary_Workspace" and (base / LINK_BASELINE).is_file():
        old_base = (base / LINK_BASELINE).read_bytes()
        write_text(base / LINK_BASELINE, "\n".join(sorted(set(baseline))) + "\n", old_base)
        touched.append(LINK_BASELINE)
    git(base, "add", "--", *sorted(set(touched)), write=True)
    for top in sorted({p.split("/")[0] for p in files} - {p.split("/")[0] for p in after}):
        if (base / top).exists():
            out(f"left: {full(repo, top)} holds untracked files; look at them before the folder goes")

    code, lines = kit.run_installed_checker(kit.Repo(repo, base))
    for line in lines if code else lines[-1:]:
        out(line)
    out(f"links: {sum(map(len, before.values()))} broken before, {sum(map(len, applied.values()))} after: {len(left)} new in files that are "
        f"left as they are, {len(pending)} wait for a repository not moved yet, {len(red)} red")
    for line in [f"pending: {p}" for p in pending] + [f"red: {r}" for r in red]:
        out(line)
    hand = [r for r in refs if r.repo == repo and r.klass == "hand"]
    out(f"restructure: {repo} — {len(moves)} files moved in {calls} git mv, {len(mine)} files with "
        f"{sum(r.repo == repo and r.klass == 'live' for r in refs)} references rewritten, {len(copies)} copies removed, "
        f"{len(hand)} references by hand, entry {args.entry_id}; staged, not committed")
    return 1 if code or red else 0


def removable(plan: Plan, copy: tuple[str, str, str, str]) -> bool:
    repo, rel, _, verdict = copy
    if verdict != "equal":
        return False
    if not rel.startswith((".agents/", ".github/")):
        return True
    frozen = plan.project / repo / "design/conformance/frozen_runtimes.txt"  # else check-parity.mjs turns red
    return frozen.is_file() and bool(re.search(rf"^{re.escape(rel.split('/')[0])}(\s|$)", frozen.read_text(encoding="utf-8"), re.MULTILINE))


def write_indexes(base: Path, files, old_lines: dict[str, str], archived=()) -> list[str]:
    touched = []
    dirs = {f for p in files for f in parents(p)} | {"docs/archive"}
    for folder in (*ROOT_FOLDERS, "docs/archive", "docs"):
        if folder in dirs and (folder != "docs" or "docs/INDEX.md" in files):
            index = base / folder / "INDEX.md"
            like = index.read_bytes() if index.is_file() else None
            write_text(index, index_text(base, folder, files, old_lines, archived if folder == "docs/archive" else ()), like)
            touched.append(f"{folder}/INDEX.md")
    return touched


# --------------------------------------------------------------------------- plan and verify


def tsv(path: Path, head: tuple[str, ...], rows) -> None:
    clean = lambda v: str(v).encode("utf-8", "replace").decode().replace("\t", " ").replace("\n", " ").replace("\r", "")
    path.write_bytes("".join("\t".join(map(clean, row)) + "\n" for row in [head, *rows]).encode("utf-8"))


def report(plan: Plan, kit, out_dir: Path | None, out) -> int:
    mapping = Mapping(plan)
    _, refs = scan(plan, mapping)
    out("| repository | tracked | move | archive | rename | waits | copies equal | references: live, rewritten | in files | left to the table | by hand | holds | trees |")
    out("|---" * 13 + "|")
    total: Counter = Counter()
    releases = []
    for repo in REPOS:
        items = [i for (r, _), i in plan.items.items() if r == repo]
        mine = [r for r in refs if r.repo == repo]
        hygiene = hygiene_changes(plan, repo, refs, kit)
        releases += [(repo, *r) for r in hygiene.releases]
        row = {
            "tracked": len(plan.blobs[repo]),
            **{a: sum(i.action == a and not i.waits for i in items) for a in ("move", "archive", "rename")},
            "waits": sum(bool(i.waits) for i in items),
            "copies": sum(c[0] == repo and c[3] == "equal" for c in plan.copies),
            "live": sum(r.klass == "live" for r in mine),
            "files": len({r.file for r in mine if r.klass == "live"}),
            "left": sum(r.klass not in ("live", "hand") for r in mine),
            "hand": sum(r.klass == "hand" for r in mine),
            "holds": sum(r[0] == "held-name" for r in hygiene.releases),
            "trees": sum(r[0] != "held-name" for r in hygiene.releases),
        }
        total.update(row)
        out(f"| {repo} | " + " | ".join(str(v) for v in row.values()) + " |")
    out("| **all** | " + " | ".join(str(v) for v in total.values()) + " |")
    out("")
    left = Counter(r.klass for r in refs if r.klass not in ("live", "hand"))
    out("left to the table, by class of the file: " + ", ".join(f"{n} {k}" for k, n in left.most_common()))
    for repo, (line_id, _) in WAITS.items():
        waiting = [i for (r, _), i in plan.items.items() if r == repo and i.waits]
        if waiting:
            tops = Counter(i.old.split("/")[0] for i in waiting)
            out(f"waits: {repo} {line_id} has not run: {len(waiting)} files stay ({', '.join(f'{k} {n}' for k, n in sorted(tops.items()))})")
    bad = [c for c in plan.copies if c[3] != "equal"]
    if plan.copies:
        out(f"copies: {len(plan.copies)} remove-copy files compared by blob id: {len(plan.copies) - len(bad)} equal, {len(bad)} not; "
            "reported only, step SUP-2 removes them (--copies)")
    for kind, rows in (("NOT EQUAL", [" ".join(c) for c in bad]), ("check", plan.checks), ("PROBLEM", plan.problems)):
        for row in rows:
            out(f"{kind.lower() if kind == 'check' else kind}: {row}")
    if plan.late:
        out(f"born after the census: {len(plan.late)} files, by rule: " + ", ".join(f"{n} {w}" for w, n in Counter(w for *_, w in plan.late).most_common()))
    out(f"holds and trees to release: {len(releases)}")
    for repo, kind, rel, why in releases:
        out(f"  {repo}: {kind} {rel} — {why}")
    if out_dir:
        out_dir.mkdir(parents=True, exist_ok=True)
        tsv(out_dir / "mapping.tsv", ("repository", "old path", "new path"),
            [(repo, *row) for repo in REPOS for row in compact(plan.moves(repo), plan.blobs[repo])])
        tsv(out_dir / "references.tsv", ("repository", "file", "line", "old", "new", "how", "class"),
            [(r.repo, r.file, r.line, r.old, r.new, r.how, r.klass) for r in refs])
        shapes = [(repo, rel, n) for repo in REPOS for rel in plan.blobs[repo] if rel.endswith(".md") and rel not in (PIN, RECORD)
                  and file_class(repo, rel, plan.items.get((repo, rel))) == "live"
                  and not (rel.endswith("/INDEX.md") and (re.match(LIVE, rel) or plan.items[(repo, rel)].new or rel == "docs/INDEX.md"))
                  for n, line in enumerate((plan.project / repo / rel).read_text(encoding="utf-8", errors="replace").splitlines(), 1)
                  if _SHAPE.search(line)]
        tsv(out_dir / "by_hand.tsv", ("repository", "file", "line", "what"),
            [(r.repo, r.file, r.line, r.old) for r in refs if r.klass == "hand"] + [(*s, "the old name form as rule text") for s in shapes])
        out(f"tables in {out_dir.as_posix()}")
    if plan.uncovered:
        out(f"STOP: {len(plan.uncovered)} tracked files have no line in the dispositions and no rule:")
        for place in plan.uncovered:
            out(f"  {place}")
    red = bool(plan.uncovered or plan.problems or bad)
    out(f"restructure: plan — {'red' if red else 'green'}")
    return int(red)


def verify(plan: Plan, only: str | None, out) -> int:
    """After the moves: no old name in live text; every row of a table leads to something that exists."""
    mapping = Mapping(plan, planned=False)
    _, refs = scan(plan, mapping, planned=False)
    refs = [r for r in refs if only in (None, r.repo)]
    old = [r for r in refs if r.klass == "live"]
    hand = [r for r in refs if r.klass == "hand"]
    dead = []
    for repo in REPOS:
        if only in (None, repo):
            files = plan.blobs[repo]
            folders = {f for p in files for f in parents(p)}
            dead += [f"{repo}: {a} -> {b}" for a, b in plan.earlier[repo] if b.rstrip("/") not in files and b.rstrip("/") not in folders]
    for r in old:
        out(f"old name: {full(r.repo, r.file)}:{r.line} {r.old} -> {r.new}")
    for r in hand:
        out(f"by hand: {full(r.repo, r.file)}:{r.line} {r.old}")
    for row in dead:
        out(f"dead row: {row}")
    left = Counter(r.klass for r in refs if r.klass not in ("live", "hand"))
    out("left in records and history, resolved by the tables: " + (", ".join(f"{n} {k}" for k, n in left.most_common()) or "none"))
    out(f"restructure: verify — {'red' if old or dead else 'green'}: {len(old)} old names in live text, {len(dead)} dead rows, {len(hand)} by hand")
    return int(bool(old or dead))


# --------------------------------------------------------------------------- command line


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Move the repositories to the docs/ tree (dry run: plan).")
    parser.add_argument("verb", choices=("plan", "apply", "verify", "index"))
    parser.add_argument("--project", type=Path, default=Path(__file__).resolve().parents[2], help="the superproject")
    parser.add_argument("--csv", type=Path, help="the dispositions (default: the audit's)")
    parser.add_argument("--kit", type=Path, help="the Repo Hygiene Kit's checkout (default: beside the superproject)")
    parser.add_argument("--repo", help="a suite's folder name, or . for the superproject")
    parser.add_argument("--entry-id", help="apply: the decision entry's id")
    parser.add_argument("--date", default=dt.date.today().isoformat(), help="apply: the entry's date")
    parser.add_argument("--copies", action="store_true", help="apply: also remove the byte-equal copies")
    parser.add_argument("--out", type=Path, help="plan: a folder for mapping.tsv, references.tsv, by_hand.tsv")
    args = parser.parse_args(argv)
    try:
        project = args.project.resolve()
        kit = load_module("rename_date_first", (args.kit or project.parent / "Repo_Hygiene_Template_Kit").resolve() / "tools/rename_date_first.py")
        kit.checker = kit.load_checker()
        repo = args.repo and (args.repo.strip("/\\") or ".")
        if repo and repo not in REPOS:
            raise Refused(f"--repo {repo}: one of {', '.join(REPOS)}")
        if args.verb in ("apply", "index") and not repo:
            raise Refused(f"{args.verb} needs --repo")
        if args.verb == "index":
            for rel in write_indexes(project / repo, sorted(tracked(project / repo)), {}):
                print(f"wrote {full(repo, rel)}")
            return 0
        plan = make_plan(project, args.csv, kit)
        if args.verb == "plan":
            return report(plan, kit, args.out, print)
        return apply(plan, repo, kit, args, print) if args.verb == "apply" else verify(plan, repo, print)
    except Refused as exc:
        print(f"restructure: refused — {exc}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
