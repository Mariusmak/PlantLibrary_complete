# scripts/harness — the superproject's static guards

This page **is** the inventory of the superproject's harness scripts, and each script's page is its
section below. Every script here is a static check or a one-off migration tool: Python stdlib only,
read-only unless its section says otherwise, no bytecode written, and none of them launches an app, a
build or a test of any kind. The checks cover the superproject and every submodule folder named in
`.gitmodules` that is present; an absent submodule folder is skipped with a printed line, never failed.

Written at step `B7-1` of the master rework program
(`docs/archive/2026-10_master-rework/2026-10-13_PROMPTS_master-rework-runbook.md` §3.3) on 2026-10-13, on base `55a0a28`; its run
evidence is `docs/archive/2026-10_master-rework/2026-10-13_EVIDENCE_harness-guards.md`. Refreshed at step `B7-3` on 2026-10-13
(`Q-B1-02` (a), RC-A2-18): the parity section re-verified after the Codex freeze (`B7-2`) and the
suite-skill table (`B1-2`), one section per script, and the scratch section added (`Q-A2-06` (a)). The
parity and scratch sections changed again at step `P-2` of the continuation runbook (2026-12-22), the parity
section at step `SUP-2` of the master runbook (2026-12-24). Rules adapted from the Conductor's `docs/harness/README.md` (Orchestrator_System @ `2e7adb3`, read-only).
Procedure for keeping it true: the `harness-upkeep` skill.

## The folder's rules

1. **One section per script.** Every file in this folder has exactly one row in the inventory and one
   section below; this page is the folder's one page. A script added here gets both in its own commit.
2. **The section template.** Every section has these headings in this order: **Purpose**,
   **Invocation** (the exact argv and every flag), **Reads and writes**, **Exit codes and verdict
   line**, **Register and lane**, **Open debts**, **Owner**, ending with "Verified at `<sha>`": the
   commit whose code the section was checked against. Re-read the code before moving the sha; never
   move it without.
3. **One verdict line, three exit codes.** A check prints its findings, then exactly one verdict line
   `<name>: pass — …`, `<name>: fail — …` or `<name>: error — could not run: …`, and exits 0 (pass),
   1 (findings) or 2 (could not run), like the hygiene kit's checker.
4. **Static and read-only.** A check never fixes what it finds. It reads git facts with
   `git --no-optional-locks` only and never runs a git write command, in this repository, a submodule
   or the Conductor checkout. It sets `sys.dont_write_bytecode` before any import; run it with
   `python -B` from the superproject root as well.
5. **The truth rule.** A section describes what the script does at its verified commit. A section that
   is no longer true is a defect. A step that changes a script updates its section, and the verified
   commit, in the same commit.
6. **No proof surface.** This page names the static checks only. A batch row's proof is its
   `validation` cell, never a line of this page, and this page names no test runner and no test
   invocation.
7. **Self-checks are static.** A `--self-test` mode works on temporary copies outside the repository,
   plants one defect per check, proves each is reported, and then checks the real tree. It is a mode of
   the checker, not a test.
8. **Procedures are skills.** An operator procedure that drives a harness is a skill, named here as
   "Procedure: the `<skill>` skill" and nothing more: `harness-upkeep` for this folder, `scratch-gate`
   for a suite's scratch (section "Scratch per repository").

## The inventory

| Script | Purpose | Kind | Verified at |
|---|---|---|---|
| `check_harness_parity.py` | the Codex freeze, bridge coverage, the one home of the skills and the run-batch commit contract | check | step `SUP-2`, 2026-12-24 |
| `check_package_newlines.py` | one line-ending style per package contract file | check | step `SUP-13`, 2026-12-31 |
| `check_batch_packages.py` | every package through the parser that reads its form, with the Conductor's parser's provenance | check | step `SUP-13`, 2026-12-31 |
| `check_fake_classes.py` | the stand-ins in the suites' tests: none that is new | check | step `SUP-6`, 2026-12-24 |
| `migrate_checklist_schema.py` | one-off V3 → 15-column checklist migration; **writes** | migration (closed) | not re-verified |

## `check_harness_parity.py`

**Purpose.** Six checks over the seven repositories:

1. *Codex freeze* — in every repository with a `FROZEN_AT` row, every file under `.codex/` equals its
   pinned SHA-256 (CRLF→LF-normalized bytes from `git show <freeze commit>:<path>`); an added, removed
   or changed file is a diagnostic. Exempt: the four Kit skill folders (`design-gate`, `design-audit`,
   `gallery-governance`, `impeccable`), `settings.local.json`, `__pycache__/`. `AGENTS.md` carries its
   one-line banner exactly once (line 1 or directly under the first heading) and, with the banner and
   the installer-owned marker blocks (`repo-hygiene`, `design-kit`) removed, equals its pinned digest.
2. *Bridge coverage* — every superproject `.claude/skills/*` folder is a frozen bridge row (status
   `frozen`, `runtime-adapted` or `Kit-installed`) or a row of the `## Claude-only skills` table in
   `.agents/README.md`.
3. *One home for skills* — a suite holds no `.claude/skills/` folder and no `.claude/agents/*.md` that the
   superproject holds or has retired to `docs/archive/skills/`, equal or not: a session gets the superproject's
   through `claude --add-dir ..`, and a suite's own copy would win over it. A folder the superproject does
   not know (the Design Kit's four, `scratch-gate`) is the suite's own.
4. *Run-batch commit contract* — the superproject's `.claude/skills/run-batch/SKILL.md` holds the
   strings of the commit rule (the session commits by explicit path on a green quick gate, never
   amends, never pushes; the complete gate is the driver's, or the session's own without one) and none of the four retired strings of the proposed commit. The `.codex` copies
   keep the frozen text; check 1 holds them.
5. *Codex compare* — only with `--with-codex-compare`: the superproject's `.claude/skills` against
   `.codex/skills` and the agent stem pairing `.md`↔`.toml`, the retired ones left out. Off by default since the freeze; kept for an unfreeze.
6. *Roots* — an absent or not-checked-out submodule folder is skipped with a printed line.

Every content compare normalizes CRLF to LF; `__pycache__/` is ignored.

**Invocation.** `python -B scripts/harness/check_harness_parity.py [flags]` from the superproject root.

| Flag | Effect |
|---|---|
| (none) | checks 1–4 and 6 on the working trees, then the verdict |
| `--self-test` | plants one defect per check in a temporary copy (an equal and a changed copy of a skill, a copy of an agent, a retired skill and a retired agent in a suite, a suite's own skill that must not count, a required and a retired run-batch string, the freeze plants for `.codex/` and `AGENTS.md` including the exempt edits and CRLF↔LF flips that must not count, bridge coverage, the multi-root skip; the codex compare too when it is on), proves each, then checks the real tree |
| `--with-codex-compare` / `--no-with-codex-compare` | check 5 on or off; default off |
| `--print-freeze-table REPO=COMMIT` | prints the freeze pins of one repository (`.` or a suite folder) from `git show COMMIT:<path>`; the only mode that calls git; its output goes into the pin tables, never edited by hand |

**Reads and writes.** Reads the working-tree `.claude/`, `.codex/` and `AGENTS.md` of all seven
repositories, `.gitmodules` and `.agents/README.md`; `--print-freeze-table` reads git objects. Writes
nothing (the self-test's copy lives in the system temp folder and is removed).

**Exit codes and verdict line.** 0 · 1 · 2. `harness parity: note: …` lines (pending freezes, the bridge
coverage state), `harness parity: FAIL: …` per diagnostic, then
`harness parity: pass — 7 repositories (superproject + 6 suites, 0 skipped); codex freeze green in 7 of 7 (0 pending); codex compare off; bridge coverage checked; no copy of a superproject skill or agent in a suite; run-batch commit contract`
(or `fail — <n> diagnostics; …`, or `error — could not run: …`).

**Register and lane.** RC-A2-08, RC-A1-21, RC-A1-18…20 (the freeze); `Q-A2-04` (a), `Q-G-09` (a),
`Q-A3-01` (a). Lane `B7` (`B7-1` wrote it, `B7-2` added the freeze and the bridge coverage). Continuation
runbook `P-2` moved check 4 from the proposed commit to the session's own (`Q-C2-817` (a)). Master runbook
`SUP-2` turned check 3 round (audit SK-09, FO-04): until then the suites held equal mirrors, with a table of
extra skills per suite (RC-A1-22).

**Open debts.** None recorded. The unfreeze recipe is in the script's docstring and in
`.agents/README.md`.

**Owner.** Lane `B7` of the master rework; after the program, whoever changes a skill, an agent
or the bridge README (the `harness-upkeep` skill). Verified at the commit of step `SUP-2` (2026-12-24).

## `check_package_newlines.py`

**Purpose.** Package contract files (`README.md`, `SCOPE.md`, `CONTEXT_INDEX.md`, `BATCH_PLAN.md`,
`TASK_CHECKLIST.md`, `TASK_CONTEXT.md`, `STATE.md`, and every `batches/<KEY>.md`) hold one line-ending style each. A package is a
folder with a tracked `BATCH_PLAN.md` or a tracked `batches/<KEY>.md`, or a folder of `implementation/` with a tracked `STATE.md`: since
2026-12-31 the ten V2 packages too. The live packages (and any unclassified one)
are counted; a closed one under `docs/archive/packages/` is listed, not counted.

**Invocation.** `python -B scripts/harness/check_package_newlines.py` (no flags).

**Reads and writes.** `git ls-files` per repository; tracked files only, `.tmp/` never; the working-tree
bytes. Writes nothing, fixes nothing.

**Exit codes and verdict line.** 0 · 1 · 2; `package-newlines: pass — 0 mixed contract files in 23
counted packages …`.

**Register and lane.** RC-A2-13 · `B7`.

**Open debts.** None recorded.

**Owner.** Lane `B7`; a step that adds, freezes or archives a package edits the classification table at
the top of the script in the same commit; `check_batch_packages.py` reads the same table. Verified at the commit of step `SUP-13` (2026-12-31).

## `check_batch_packages.py`

**Purpose.** Census of every package through the Conductor's own parser
(`conductor.batch_package.parse_package`), printing the parser's provenance first: module path, its git
checkout and commit, or the instance's `_sync_stamp.json`. That parser knows the old three files only. Every `batches/<KEY>.md` goes
through the driver's own reader (`batch_file_problems` in `scripts/orchestrator/suites.py`), in a V1 package too. Every package under `implementation/` is
counted; a closed one lies in `docs/archive/packages/` and is not read.

**Invocation.** `python -B scripts/harness/check_batch_packages.py [--parser-src <src>]`.

| Flag | Effect |
|---|---|
| (none) | the importable `conductor`, else `CONDUCTOR_SRC`, else instance 2's `src` |
| `--parser-src <src>` | a `src` folder holding `conductor/`, put first on the path; refused (exit 2) if another install shadows it |

**Reads and writes.** The package folders under each suite's `implementation/`; the parser module; `suites.py`; git facts of the parser checkout. Writes nothing.

**Exit codes and verdict line.** 0 · 1 · 2; `batch-packages: pass — 0 errors in 23 counted packages (…, 263 batch files);
… parser <path>`.

**Register and lane.** RC-A2-09; F-A7-02 · `B7`, used by `B4`.

**Open debts.** None recorded.

**Owner.** Lane `B7`; the live list is that of `check_package_newlines.py`. Verified at the commit of step `SUP-13` (2026-12-31).

## `check_fake_classes.py`

**Purpose.** Lists the classes, objects and interfaces in the suites' test code named `Fake<Name>` or `Stub<Name>`, with or
without leading underscores (Python, Kotlin, TypeScript), and fails on one that neither list beside it has:

- `fake_classes_allowed.txt`: the process boundaries a test may replace (third-party HTTP, the clock, a subprocess), as
  `<pattern over the id> | <boundary>`;
- `fake_classes_baseline.txt`: the ids that were there when the guard was written, `<suite folder>/<path>::<class>`. A line
  goes when its class is gone; none is added for a new class.

It reads names, not intent: a stand-in under another name (`_Dummy…`, a `MagicMock`, a patched function) is not seen. A class of the
product is never a boundary, whatever lies behind it.

**Invocation.** `python -B scripts/harness/check_fake_classes.py [--self-test]` from the superproject root. `--self-test` plants
one case per rule in a temporary copy, proves each, then checks the real tree.

**Reads and writes.** `git ls-files` per suite and the working-tree text of tracked `.py`, `.kt`, `.ts` and `.tsx` files, without
`archive/`, `references/`, `implementation/` and `docs/`. Writes nothing (the self-test's copy lies in the system temp folder).

**Exit codes and verdict line.** 0 · 1 · 2; `  NEW <id>` per finding, `  gone, take its line out …` per line without a class (it
fails nothing: a suite's step cannot edit this folder), then
`fake-classes: pass — 0 new stand-in(s); 0 in all, 0 named after a class of the product; 10 at a process boundary`.

**Register and lane.** Master audit `areas/05_code.md` section 3, point 4 · master runbook `SUP-6`. The nightly runs it with the
other guards. It is no step of `scripts/gate.toml`: a new class is the suite's to repair, and there it would stop a task of this
repository that may not touch the suite.

**Open debts.** None. The baseline has been empty since 2026-12-31 (`PY1-B36` took the last 16 classes out of the PyApp's tests).

**Owner.** Whoever changes the guard or a boundary; a suite's step that removes a stand-in names it in its report. Verified at the
commit of step `SUP-6` (2026-12-24).

## `migrate_checklist_schema.py`

**Purpose.** One-off migration of a package's `TASK_CHECKLIST.md` from the 14-column V3 schema to the
Conductor's 15-column schema, keeping the file's line endings (onboarding runbook Appendix B). **Writes**
the checklist it is given; refuses an already-migrated one. Not a check.

**Invocation.** See its docstring.

**Reads and writes.** The named checklist and `BATCH_PLAN.md` · rewrites the named `TASK_CHECKLIST.md`.

**Exit codes and verdict line.** See its docstring.

**Register and lane.** Onboarding steps 2a/2b · closed.

**Open debts.** None; kept for history.

**Owner.** None (closed). Not re-verified at `B7-1` or `B7-3`.

## Scratch per repository

Each suite's rule is its `CLAUDE.md` "Scratch policy"; this table restates it for orientation only, and
the suite text wins. In every suite the gate's logs are under `.tmp/gate/`. The superproject's one scratch
user is the driver (`scripts/orchestrator/`, under `.tmp/orchestrator/`).

| Repository | Scratch layout (as its `CLAUDE.md` states it) | Reclaim script | Gate procedure | Kit `scratch` module |
|---|---|---|---|---|
| superproject | `.tmp/` only, gitignored since step `P-4`; no scratch paragraph; the driver's `.tmp/orchestrator/` | none | none | off; due since step `P-4` uses scratch (`Q-A2-06` (a)): switched on by the kit's installer at the next re-pin |
| PlantLibrary_PyApp | `.tmp/` only, gitignored; a session's runs `.tmp/p/<slug>` | `scripts/harness/reclaim_scratch.py`, the `7ad02b1` port: report and `--reclaim`; no sweep, no lock | Procedure: the `scratch-gate` skill (`.claude/skills/scratch-gate/`, Claude-only) | on |
| PlantLibrary_Server | `.tmp/` only, gitignored; a session's runs `.tmp/p/<slug>` | `scripts/harness/reclaim_scratch.py` | Procedure: the `scratch-gate` skill (Claude-only) | on |
| PlantLibrary_SharedContracts | `.tmp/` only, gitignored; a session's runs `.tmp/p/<slug>` | none | none | on |
| PlantLibrary_Dashboard | `.tmp/` only, gitignored; a session's runs `.tmp/<slug>` | none | none | on |
| PlantLibrary_AndroidApp | `.tmp/` only, gitignored; a session's runs `.tmp/<slug>` | none | none | on |
| PlantLibrary_Workspace | `.tmp/` only, gitignored | none | none | on |

Everywhere: nothing runs elevated, and no scratch or output path points outside the repository. The
kit's module, once on, checks only that the scratch root is ignored by git and that no retired scratch
name is recreated; the interior of `.tmp/` is the suite's.

## Which check after which edit

| The edit | The check(s) |
|---|---|
| any file under `.claude/skills/**` or `.claude/agents/**`, in the superproject or a suite | `check_harness_parity.py` |
| a skill folder added to the superproject's `.claude/skills/` | its row in `.agents/README.md` (bridge or `## Claude-only skills`) in the same commit, then `check_harness_parity.py` (bridge coverage) |
| `.agents/README.md` | `check_harness_parity.py` (bridge coverage), then the hygiene checker |
| a skill or agent retired | `git mv` to `docs/archive/skills/`, its row in `docs/archive/RENAMED.md` and its line in `.agents/README.md` in the same commit, then `check_harness_parity.py` |
| anything under `.codex/**`, or `AGENTS.md` outside its installer-owned blocks | nothing may change there (the freeze); `check_harness_parity.py` reports it; restore from the freeze commit |
| the `run-batch/SKILL.md` | `check_harness_parity.py` (the commit-contract strings; changed wording changes `RUN_BATCH_REQUIRED` in the same commit) |
| a suite's `scripts/harness/reclaim_scratch.py` added or re-ported | that suite's `scratch-gate/SKILL.md` updated in the same commit (its flags, sweep and lock), then `check_harness_parity.py` and the suite's hygiene checker |
| any package contract file (`README.md`, `SCOPE.md`, `CONTEXT_INDEX.md`, `BATCH_PLAN.md`, `TASK_CHECKLIST.md`, `TASK_CONTEXT.md`, `STATE.md`, `batches/<KEY>.md`) | `check_package_newlines.py`, then `check_batch_packages.py` |
| a package's batch order, goals, `**Model:**`, primary rows, `**Requires:**` or checklist rows | `check_batch_packages.py` twice: with the default parser and with `--parser-src` at instance 2's `src` |
| a new package, or one that closes into `docs/archive/packages/` | the live list at the top of `check_package_newlines.py`, which `check_batch_packages.py` reads too, in the same commit |
| a test class named `Fake…` or `Stub…` added, renamed or removed in a suite | `check_fake_classes.py`; the nightly runs it too |
| any markdown file, `CLAUDE.md`, `AGENTS.md` or a repository's `hygiene/` files | that repository's hygiene checker (`scripts/hygiene/repo_hygiene_check.py check`) |
| a script in this folder | its section above (rule 5); for `check_harness_parity.py`, also its `--self-test` |

## Known limits

- Since the freeze (`B7-2`) the `.claude`↔`.codex` compare is off by default and covers the superproject
  only when switched on; every repository's `.codex/` and `AGENTS.md` are checked against their freeze
  pins instead.
- Bridge coverage reads the superproject's `.claude/skills/` only. A suite-only skill folder (the
  `scratch-gate` copies in PyApp and Server, the Design Template Kit's skills in the client suites) has
  no superproject counterpart and is not reported; the Kit's skills have the Kit's own
  parity check, and the `scratch-gate` copies are recorded in `.agents/README.md`'s Claude-only table.
- Check 3 goes by name: a superproject skill copied into a suite under another name is not seen. It reads
  `.claude/` only; the copies the Design Kit's installer put under `.agents/` and `.github/` of the clients are
  the Kit's parity check's.
- The two package checks know the live packages by one fixed list, which fails when one is gone; a package it
  does not name is counted, so a new package is guarded by default.
