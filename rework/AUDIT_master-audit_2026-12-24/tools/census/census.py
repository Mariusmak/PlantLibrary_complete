"""Read-only census: one disposition per tracked document, group rows for the rest."""
import collections
import csv
import json
import os
import re
import subprocess

ROOT = "G:/Programmierung/PlantLibrary"
SCRATCH = ROOT + "/.tmp/audit-2026-12-24/census"
OUT = "G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/03_dispositions.csv"
REPOS = ["", "PlantLibrary_Workspace", "PlantLibrary_SharedContracts", "PlantLibrary_Server",
         "PlantLibrary_PyApp", "PlantLibrary_Dashboard", "PlantLibrary_AndroidApp"]
SHORT = {"": "super", "PlantLibrary_Workspace": "Workspace", "PlantLibrary_SharedContracts": "Contracts",
         "PlantLibrary_Server": "Server", "PlantLibrary_PyApp": "PyApp",
         "PlantLibrary_Dashboard": "Dashboard", "PlantLibrary_AndroidApp": "Android"}


def ls(repo):
    cwd = ROOT + ("/" + repo if repo else "")
    out = subprocess.run(["git", "--no-optional-locks", "-c", "core.quotepath=off", "-C", cwd,
                          "ls-files", "-s", "-z"], capture_output=True, check=True).stdout
    res = []
    for rec in out.decode("utf-8").split("\0"):
        if not rec:
            continue
        meta, path = rec.split("\t", 1)
        mode, sha, _ = meta.split()
        if mode != "160000":
            res.append((path, sha))
    return res


FILES = {r: ls(r) for r in REPOS}

TYPES = "PROPOSAL|PROMPTS|PROMPT|PLAN|EVIDENCE|AUDIT|REGISTER|MATRIX|SNAPSHOT|HANDOVER|FINDING"
DATED = re.compile(r"^(%s)_(.+)_(\d{4}-\d{2}-\d{2})(\.[A-Za-z0-9]+)?$" % TYPES)


def datefirst(name):
    m = DATED.match(name)
    if not m:
        return name
    return "%s_%s_%s%s" % (m.group(3), m.group(1), m.group(2), m.group(4) or "")


def datefirst_path(path):
    """Rename every dated segment (file or set folder) of a destination path."""
    return "/".join(datefirst(s) for s in path.split("/"))


# ---------------------------------------------------------------- rules
# (repo, regex on repo-relative path, action, destination template or None, reason)
# Destination uses \1.. groups of the regex; dated names in it are turned date-first.
R = []


def rule(repo, rx, action, dest, reason, keepnames=False):
    R.append((repo, re.compile(rx), action, dest, reason, keepnames))


ANY = "*"
# frozen and harness, all repositories
rule(ANY, r"^AGENTS\.md$", "keep", None, "frozen (Q-G-09 (a))")
rule(ANY, r"^\.codex/", "keep", None, "frozen (Q-G-09 (a))")
RETIRED_WHY = "front matter says retired/history; superproject copy is the origin"
rule("", r"^\.claude/skills/(design-adoption|validate-real-stack)/(.*)$", "archive", r"docs/archive/skills/\1/\2",
     "retired skill; check_harness_parity.py and .agents/README.md name it and must follow")
rule("", r"^\.claude/agents/(real-stack-validator\.md)$", "archive", r"docs/archive/skills/agents/\1",
     "retired agent; check_harness_parity.py must follow")
rule(ANY, r"^\.claude/(skills/(design-adoption|validate-real-stack)/|agents/real-stack-validator\.md)", "remove-copy", None,
     "retired; byte-equal mirror of the superproject file (same blob), origin archived under docs/archive/skills/")
rule(ANY, r"^\.claude/settings\.local\.json$", "check", None,
     "a tracked local settings file: decide whether to untrack it (keys: permissions, hooks, description)")
rule(ANY, r"^\.(agents|github)/skills/gui-validation/", "check", None,
     "NOT byte-equal to .claude/skills/gui-validation: a pointer stub. Delete the pointer or keep it for the other runtime?")
rule(ANY, r"^\.(agents|github)/skills/", "remove-copy", None, "@copy")
rule(ANY, r"^\.github/", "keep", None, "workflows and hooks stay")
rule(ANY, r"^\.claude/", "keep", None, "live harness (suite files mirror the superproject by design)")
rule(ANY, r"^hygiene/", "keep", None, "hygiene kit pin and decision record")
rule(ANY, r"^(CLAUDE|README|PRODUCT|DESIGN|CONTRACT_VERSION)\.md$", "keep", None, "top-level standing document")
rule(ANY, r"^implementation/(System_V1_Implementation|Design_Migration_V1|Garden_Planner_V1)/", "keep", None,
     "live package: stays as it is")
rule(ANY, r"^implementation/(QUEUE|README)\.md$", "keep", None, "live queue / package index")

# ---- superproject
rule("", r"^\.agents/", "keep", None, "bridge table read by check_harness_parity.py")
rule("", r"^scripts/", "keep", None, "gate, guards, driver")
rule("", r"^\.git(ignore|modules)$", "keep", None, "git config")
rule("", r"^rework/(REGISTER_open-questions_2026-12-22\.md)$", "move", r"docs/plans/\1",
     "live: the open-questions page; scripts/orchestrator/drive.py:57 writes it and must follow")
rule("", r"^rework/(EVIDENCE_process-canary_2026-12-23\.md)$", "move", r"docs/evidence/\1", "evidence of no package")
rule("", r"^rework/(REGISTER_deferred-validations_2026-10-13\.md)$", "move", r"docs/plans/\1",
     "lines still open by its own State column (132 planned, 52 deferred, 14 proposed, 2 gated, 1 blocked); live packages point at it")
rule("", r"^rework/(REGISTER_unplanned-backlog_2026-10-13\.md)$", "move", r"docs/plans/\1",
     "lines still open: UB-01 (cleartext HTTP), UB-03 (Gradle 9) and others have no row")
rule("", r"^rework/(PROMPTS_continuation-runbook_2026-12-14\.md)$", "archive", r"docs/archive/2026-12_phase-c-and-process/\1",
     "replaced by the new master runbook; cited by QUEUE.md headers, scripts/orchestrator/README.md")
rule("", r"^rework/((PROMPTS_phase-c-runbook|PROPOSAL_process-and-layout-reconciliation|SNAPSHOT_phase-c-status)_[0-9-]+\.md)$",
     "archive", r"docs/archive/2026-12_phase-c-and-process/\1", "closed or decided (rework/INDEX.md)")
rule("", r"^rework/(.*)$", "archive", r"docs/archive/2026-10_master-rework/\1", "closed track: master rework")
rule("", r"^handovers/(FINDING_design-kit-findings-list_2026-12-04\.md)$", "move", r"docs/audits/\1",
     "open: 11 of 28 Kit findings open, checked at Kit v1.19.0 which is still the newest tag")
rule("", r"^handovers/INDEX\.md$", "move", "docs/journal/INDEX.md",
     "becomes the index of docs/journal/; lines of retired files go to docs/archive/INDEX.md")
rule("", r"^handovers/(HANDOVER_batch-package-schema-drift_2026-09-15\.md)$", "archive", r"docs/archive/2026-09_conductor-onboarding/\1",
     "closed track; held name (D-2026-09-16-03)")
rule("", r"^handovers/((FINDING_kit-|HANDOVER_repo-hygiene-)[^/]*)$", "archive", r"docs/archive/2026-09_repo-hygiene/\1",
     "resolved (kit 0.2.0/0.2.1/0.3.0) or closed track: repo hygiene")
rule("", r"^handovers/(.*)$", "archive", r"docs/archive/2026-10_master-rework/\1",
     "closed: the master rework close and hand-back (continuation is the closed Phase C runbook)")
rule("", r"^onboarding/(.*)$", "archive", r"docs/archive/2026-09_conductor-onboarding/\1", "finished track")
rule("", r"^repo-hygiene/(.*)$", "archive", r"docs/archive/2026-09_repo-hygiene/\1", "finished track")
rule("", r"^reviews/INDEX\.md$", "move", "docs/audits/INDEX.md",
     "root of the review skills: security-audit, code-quality-review, pathfinder name reviews/ and must follow")
rule("", r"^archive/(.*)$", "archive", r"docs/archive/root/\1", "already retired material (exempt-tree archive)")

# ---- Workspace
W = "PlantLibrary_Workspace"
rule(W, r"^scripts/", "keep", None, "gate and tooling scripts")
rule(W, r"^(\.gitignore|SW_Development\.code-workspace)$", "keep", None, "workspace / git config")
rule(W, r"^REPOSITORY_MAP\.md$", "archive", "docs/archive/workspace-mvp/REPOSITORY_MAP.md",
     "stale: D: paths and 'not yet a Git repository'; README.md cites it and must follow")
rule(W, r"^implementation/Server_VM_Setup/(.*)$", "archive", r"docs/archive/packages/Server_VM_Setup/\1",
     "no state file; MVP-era Proxmox guide, superseded by Server deploy/SETUP_GUIDE.md")
rule(W, r"^implementation/System_Design_Architecture/(.*)$", "archive", r"docs/archive/packages/System_Design_Architecture/\1",
     "closed: STATE.md says superseded 2026-10-13", True)
rule(W, r"^implementation/System_Tooling/(.*)$", "archive", r"docs/archive/packages/System_Tooling/\1",
     "closed: STATE.md has no further batch; exempt-tree", True)
rule(W, r"^implementation/System_Integration_MVP/(.*)$", "archive", r"docs/archive/packages/System_Integration_MVP/\1",
     "closed: SYS-B00..B16 terminal (MVP); exempt-tree", True)
SD = r"^system_description/PlantLibrary_System_Description/"
rule(W, SD + r"((0\d|1[0-2])_[^/]+/.*)$", "move", r"docs/system/\1", "canonical system description chapter", True)
rule(W, SD + r"((validation|completion)/.*)$", "archive", r"docs/archive/packages/PlantLibrary_System_Description/\1",
     "derivation checklists and completion package: done", True)
rule(W, SD + r"((README|SYSTEM_DESCRIPTION|SYSTEM_DESCRIPTION_TRACEABILITY|GLOSSARY|OPEN_DECISIONS|CHANGELOG)\.md)$",
     "move", r"docs/system/\1", "canonical system description, top file", True)
rule(W, SD + r"(.*)$", "archive", r"docs/archive/packages/PlantLibrary_System_Description/\1",
     "derivation control files: STATE.md says complete and frozen", True)
rule(W, r"^methodology/VALIDATION_METHODOLOGY\.md$", "move", "docs/guide/VALIDATION_METHODOLOGY.md",
     "named by the CLAUDE.md of Server, SharedContracts, Dashboard, AndroidApp")
rule(W, r"^methodology/(.*)$", "archive", r"docs/archive/methodology/\1",
     "lead rule; NOTE Design_Migration_V1 packages and the Design Kit cite the GUI methodology by path", True)
rule(W, r"^strategy/(.*)$", "archive", r"docs/archive/strategy/\1", "closed strategy package (exempt-tree)", True)
rule(W, r"^MVP_Reconciliation/(.*)$", "archive", r"docs/archive/2026-07-10_SNAPSHOT_mvp-reconciliation/\1",
     "MVP reconciliation set; three members held by live BATCH_PLAN/TASK_CONTEXT anchors")
rule(W, r"^prompts/(.*)$", "archive", r"docs/archive/prompts/\1", "retired prompts and V3 references")
rule(W, r"^archive/(.*)$", "archive", r"docs/archive/workspace-mvp/\1", "already retired material")
rule(W, r"^docs/INDEX\.md$", "keep", None, "stays as the index of docs/ (rewritten by the move)")
rule(W, r"^docs/local_development\.md$", "move", "docs/guide/local_development.md", "standing how-to")
rule(W, r"^docs/(PROPOSAL_fable5-[^/]+)/(.*)$", "move", r"docs/plans/\1/\2",
     "open: proposal only, operator decision pending (UB-05, UB-08)")
rule(W, r"^docs/(EVIDENCE_[^/]+)$", "move", r"docs/evidence/\1", "research evidence of the strategy proposal")
rule(W, r"^docs/(PROMPT_fable5-[^/]+)$", "archive", r"docs/archive/prompts/\1", "prompt already run 2026-07-11")
rule(W, r"^docs/proposals/INDEX\.md$", "move", "docs/plans/INDEX.md", "becomes the index of docs/plans/")
rule(W, r"^docs/proposals/(PROPOSAL_garden-planner_2026-10-14)/(.*)$", "move", r"docs/plans/\1/\2",
     "base of the live Garden_Planner_V1 packages")
rule(W, r"^docs/proposals/(PROPOSAL_enrichment-v2_2026-07-10\.md)$", "move", r"docs/plans/\1",
     "open: UB-04, operator decision pending")
rule(W, r"^docs/proposals/(PROPOSAL_repo-restructure-mvp-v1-split_2026-07-15)/(.*)$", "archive",
     r"docs/archive/proposals/\1/\2", "executed and closed (proposals/INDEX.md)")
rule(W, r"^docs/proposals/(PROPOSAL_garden-designer_2026-07-10\.md)$", "archive", r"docs/archive/proposals/\1",
     "superseded by the garden planner set")
rule(W, r"^docs/proposals/(.*)$", "archive", r"docs/archive/proposals/\1",
     "MVP-era recommendation, overtaken by the V1 packages; held name")
rule(W, r"^docs/PlantLibrary_System_Artefact/(.*)$", "archive", r"docs/archive/design-system-html-export/\1",
     "browser 'save page' export of the old design proposal", True)
rule(W, r"^docs/(Fable5_Prompt_Improvements)$", "archive", r"docs/archive/prompts/\1", "session transcript without extension")

rule(W, r"^system_description/README\.md$", "archive", "docs/archive/packages/PlantLibrary_System_Description/system_description_README.md",
     "pointer to the one package below it; renamed to avoid a clash with docs/system/README.md", True)

# ---- PyApp
P = "PlantLibrary_PyApp"
rule(P, r"^app/gui/main_window\.md$", "archive", "docs/archive/module-notes/app/gui/main_window.md",
     "sampled, stale: 'Actions (inner class)' is app/gui/actions.py:11; 'no public API' is false")
rule(P, r"^app/(providers/usda_plants_provider|services/ai_extraction_service)\.md$", "keep", None,
     "module note, sampled: matches its module")
rule(P, r"^app/(gui/views/(admin_review|plant_detail|plant_list)_view|gui/wizard/steps/step2_choose_match)\.md$",
     "archive", r"docs/archive/module-notes/app/\1.md",
     "module note not read; module has 15 or more commits after the note")
rule(P, r"^app/.*\.md$", "keep", None, "module note not read; module has 0-5 commits after the note")
rule(P, r"^(app|tests|scripts|resources|design|deploy)/", "keep", None, "product source, tests, tooling, design canon")
rule(P, r"^(main\.py|alembic\.ini|package\.json|pyproject\.toml|\.env\.example|\.gitignore|\.gitattributes)$", "keep", None, "build and config")
rule(P, r"^\.impeccable/", "keep", None, "design tool state read by impeccable")
rule(P, r"^\.vscode/(DRIVER_[^/]+\.ps1)$", "archive", r"docs/archive/vscode-drivers/\1",
     ".vscode/tasks.json:13,43 runs them and must follow")
rule(P, r"^\.vscode/", "keep", None, "editor config (tasks.json must drop the two DRIVER tasks)")
rule(P, r"^backend/(.*)$", "archive", r"docs/archive/backend/\1",
     "old second server; cited by tests/test_p0_config.py, pyproject.toml, harness lists, Dockerfile, docker-compose.yml")
rule(P, r"^(Dockerfile|docker-compose\.yml)$", "archive", r"docs/archive/backend/\1",
     "serves only backend/ (CMD backend.main:app; worker backend.worker.broker)")
rule(P, r"^run_docs_pipeline\.sh$", "archive", "docs/archive/docpipeline/run_docs_pipeline.sh", "old docs pipeline; not opened by app/")
rule(P, r"^\.docpipeline/(.*)$", "archive", r"docs/archive/docpipeline/\1", "old docs pipeline; not opened by app/")
rule(P, r"^Documentation/(.*)$", "archive", r"docs/archive/Documentation/\1",
     "not opened by app/ since eef6219; test_repo_hygiene.py:100 requires the folder; CLAUDE.md:195 cites one file", True)
rule(P, r"^GUI/(screen_structures/.*|SCREEN_STRUCTURE_(INDEX|SUMMARY)\.md)$", "archive", r"docs/archive/GUI/\1",
     "history since B6c-6 (banner, DMD-14)", True)
rule(P, r"^GUI/(.*/)?\.gitkeep$", "archive", r"docs/archive/GUI/\1.gitkeep", "empty placeholder")
rule(P, r"^GUI/(.*)$", "move", r"docs/guide/gui/\1",
     "LIVE guidance: CLAUDE.md:76-80,349 binds it (misfit with 'GUI/ to archive'); CLAUDE.md and PRODUCT.md must follow", True)

# ---- Dashboard
D = "PlantLibrary_Dashboard"
rule(D, r"^references/", "keep", None,
     "live Design_Migration_V1 cites it as specification input (Screen_Structure_Index.md:40, Screen_Structure_add_plant.md:6); exempt-tree")
rule(D, r"^docs/(.*)$", "move", r"docs/guide/\1", "standing suite note")
rule(D, r"^RUN_DASHBOARD$", "archive", "docs/archive/RUN_DASHBOARD", "one-line run note without extension; README.md covers it")
rule(D, r"^(src|tests|e2e|public|scripts|design|\.impeccable)/", "keep", None, "product source, tests, tooling, design canon")
rule(D, r"^[^/]+\.(json|js|ts|html)$|^\.(gitignore|gitattributes|prettierignore|prettierrc\.json)$", "keep", None, "build and config")

# ---- AndroidApp / Server docs
for x in ("PlantLibrary_AndroidApp", "PlantLibrary_Server"):
    rule(x, r"^docs/(.*)$", "move", r"docs/guide/\1", "standing suite note; code comments and skills cite the path")
A = "PlantLibrary_AndroidApp"
rule(A, r"^\.idea/", "keep", None, "IDE project files (see Surprises)")
rule(A, r"^(app|core|feature)/", "keep", None, "product source and module READMEs")
rule(A, r"^(scripts|design|gradle|\.impeccable)/", "keep", None, "tooling, design canon, Gradle")
rule(A, r"^(build\.gradle\.kts|settings\.gradle\.kts|gradle\.properties|gradlew(\.bat)?|\.gitignore|\.gitattributes)$", "keep", None, "build and config")

# ---- Server, SharedContracts product
S = "PlantLibrary_Server"
rule(S, r"^(app|tests|scripts|deploy|openapi)/", "keep", None, "product source, tests, tooling, deploy texts, API export")
rule(S, r"^(alembic\.ini|pyproject\.toml|\.gitignore)$", "keep", None, "build and config")
C = "PlantLibrary_SharedContracts"
rule(C, r"^generated/", "keep", None, "generated client (its docs/ are generated too)")
rule(C, r"^(api-examples|design-tokens|design|openapi|page-contracts|schemas|scripts|sync-contracts|tests)/", "keep", None,
     "the contract bundle itself and its tooling")
rule(C, r"^(openapitools\.json|\.gitignore|\.gitattributes)$", "keep", None, "build and config")

# ---- closed suite packages
rule(ANY, r"^implementation/MVP/(.*)$", "archive", r"docs/archive/packages/MVP/\1",
     "closed MVP package (frozen 2026-07-10, exempt-tree)", True)
rule(P, r"^implementation/Archive_PreMVP/(.*)$", "archive", r"docs/archive/packages/Archive_PreMVP/\1",
     "closed pre-MVP archive (exempt-tree); 12+ app docstrings cite its paths", True)
rule(ANY, r".", "check", None, "no rule matched")


def dispose(repo, path):
    for r_repo, rx, action, dest, reason, keepnames in R:
        if r_repo != ANY and r_repo != repo:
            continue
        m = rx.search(path)
        if not m:
            continue
        new = ""
        if dest:
            new = m.expand(dest)
            if not keepnames:
                new = datefirst_path(new)
        elif action == "keep":
            new = ""
        return action, new, reason
    raise RuntimeError(path)


SHA = {r: dict(FILES[r]) for r in REPOS}


def pre(repo, p):
    return (repo + "/" if repo else "") + p


ROWS = []  # per file
for repo in REPOS:
    for path, sha in FILES[repo]:
        action, new, reason = dispose(repo, path)
        if reason == "@copy":
            origin = ".claude/" + path.split("/", 1)[1]
            if SHA[repo].get(origin) == sha:
                reason = ("byte-equal copy (same blob) of .claude/skills/" + path.split("/")[2] +
                          "/; change check-parity.mjs input first (design/conformance/frozen_runtimes.txt) and the impeccable hooks")
            else:
                action, reason = "check", "not byte-equal to " + origin
        if action == "rename" or (action == "keep" and new):
            raise RuntimeError(path)
        ROWS.append(dict(repo=repo, path=path, sha=sha, action=action, new=new, reason=reason,
                         size=os.path.getsize(ROOT + "/" + pre(repo, path))))

# prove byte equality of every remove-copy row
for r in ROWS:
    if r["action"] == "remove-copy":
        origin = (SHA[""] if r["path"].startswith((".claude/skills/design-adoption/", ".claude/skills/validate-real-stack/",
                                                   ".claude/agents/real-stack-validator")) else SHA[r["repo"]])
        opath = r["path"] if origin is SHA[""] and r["repo"] else ".claude/" + r["path"].split("/", 1)[1]
        assert origin.get(opath) == r["sha"], (r["repo"], r["path"])

# destinations must be unique per repository
seen = collections.Counter((r["repo"], r["new"]) for r in ROWS if r["new"])
dups = [k for k, v in seen.items() if v > 1]
exists = [(r["repo"], r["new"]) for r in ROWS if r["new"] and r["new"] in SHA[r["repo"]]]
assert not dups and not exists, (dups[:5], exists[:5])

# ---------------------------------------------------------------- csv
DOC_EXT = {".md", ".txt", ".rst", ".pdf", ".docx", ".html", ".csv", ".tsv"}
HARNESS = re.compile(r"^\.(claude|codex|agents|github)/")
PRODUCT = re.compile(r"^(app/(?!.*\.md$)|src/|core/(?!.*README)|feature/(?!.*README)|tests/|scripts/(?!.*\.md$)|resources/|design/|generated/|public/|e2e/(?!.*\.md$))")
NOT_DOC_NAMES = re.compile(r"(^|/)(requirements[^/]*\.txt|gate_known[^/]*\.txt|quarantine\.txt|check_markdown_links_baseline\.txt)$")


def is_doc(r):
    p = r["path"]
    ext = os.path.splitext(p)[1].lower()
    if HARNESS.match(p) or PRODUCT.match(p) or NOT_DOC_NAMES.search(p):
        return False
    if re.search(r"(^|/)evidence[^/]*/", p):
        return False
    if p == "docs/Fable5_Prompt_Improvements" or p == "RUN_DASHBOARD":
        return True
    return ext in DOC_EXT


for r in ROWS:
    r["doc"] = is_doc(r)
json.dump(ROWS, open(SCRATCH + "/rows.json", "w", encoding="utf-8"))
docs = [r for r in ROWS if r["doc"]]
rest = [r for r in ROWS if not is_doc(r)]


def mapped_base(r, folder):
    """Destination folder of `folder` if this file keeps its relative path below it."""
    if not r["new"]:
        return ""
    rel = r["path"][len(folder) + 1:]
    if r["new"].endswith("/" + rel):
        return r["new"][:-len(rel) - 1]
    return None


groups = []
singles = []


def walk(repo, folder, items):
    """items: non-document rows under folder. Group at the highest level with one disposition."""
    if folder:
        keys = {(r["action"], r["reason"], mapped_base(r, folder)) for r in items}
        harness_too_high = folder in (".claude", ".claude/skills", ".claude/agents", ".codex/skills", ".agents",
                                      ".github", "implementation", "docs")
        if len(keys) == 1 and None not in {k[2] for k in keys} and not (harness_too_high and folder.startswith((".claude", "implementation"))):
            action, reason, base = keys.pop()
            groups.append((repo, folder, items, action, reason, base))
            return
    sub = collections.defaultdict(list)
    for r in items:
        rel = r["path"][len(folder) + 1:] if folder else r["path"]
        if "/" in rel:
            sub[(folder + "/" if folder else "") + rel.split("/")[0]].append(r)
        else:
            singles.append(r)
    for f, it in sorted(sub.items()):
        walk(repo, f, it)


for repo in REPOS:
    walk(repo, "", [r for r in rest if r["repo"] == repo])

table = []
for r in docs + singles:
    table.append((pre(r["repo"], r["path"]), r["action"], pre(r["repo"], r["new"]) if r["new"] else "", r["reason"]))
for repo, folder, items, action, reason, base in groups:
    note = reason
    if any(d["repo"] == repo and d["path"].startswith(folder + "/") for d in docs):
        note += " [non-document files; documents have own rows]"
    table.append(("%s/** (%d files)" % (pre(repo, folder), len(items)), action,
                  pre(repo, base) + "/**" if base else "", note))
table.sort()
with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["path", "action", "new_path", "reason"])
    w.writerows(table)

covered = len(docs) + len(singles) + sum(len(g[2]) for g in groups)
print("files", len(ROWS), "covered", covered, "csv rows", len(table), "documents", len(docs),
      "single non-docs", len(singles), "groups", len(groups))
print("no rule:", [pre(r["repo"], r["path"]) for r in ROWS if r["reason"] == "no rule matched"])
acts = ["keep", "rename", "move", "archive", "remove-copy", "check"]
print("repo|files|docs|csvrows|" + "|".join(acts))
rowc = collections.Counter()
for t in table:
    head = t[0].split("/")[0]
    repo = head if head in REPOS else ""
    rowc[(repo, t[1])] += 1
for repo in REPOS:
    rr = [r for r in ROWS if r["repo"] == repo]
    print("|".join([SHORT[repo], str(len(rr)), str(sum(1 for r in docs if r["repo"] == repo)),
                    str(sum(rowc[(repo, a)] for a in acts))] + [
        "%d rows / %d files / %.1f MB" % (rowc[(repo, a)], sum(1 for r in rr if r["action"] == a),
                                          sum(r["size"] for r in rr if r["action"] == a) / 1e6) for a in acts]))
print("TOTAL", len(ROWS), len(table), {a: (sum(rowc[(r, a)] for r in REPOS), sum(1 for r in ROWS if r["action"] == a),
                                           round(sum(r["size"] for r in ROWS if r["action"] == a) / 1e6, 1)) for a in acts})
print("docs by action", collections.Counter(r["action"] for r in docs))
for repo in REPOS:
    print("docs", SHORT[repo], dict(collections.Counter(r["action"] for r in docs if r["repo"] == repo)))
print("checks:")
for t in table:
    if t[1] == "check":
        print("  ", t[0], "|", t[3])
for repo in REPOS:
    rr = [r for r in ROWS if r["repo"] == repo]
    before = sorted({r["path"].split("/")[0] + ("/" if "/" in r["path"] else "") for r in rr})
    after = set()
    for r in rr:
        if r["action"] == "remove-copy":
            continue
        p = r["new"] or r["path"]
        after.add(p.split("/")[0] + ("/" if "/" in p else ""))
    after = sorted(after)
    print("TOP", SHORT[repo], len(before), len(after))
    print("   before:", " ".join(before))
    print("   after:", " ".join(after))
