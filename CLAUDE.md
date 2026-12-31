# PlantLibrary superproject

It owns no product code: it pins the six suite repositories as submodules and carries the skills and agents their
sessions use, the gate they run, the driver, the static checks over all seven repositories, and the records of the
cross-repository programs. This file binds every session started here and in a suite; each suite `CLAUDE.md` adds that suite's parameters.
The driver gives a suite's session the skills and agents of this repository; started by hand in a suite it is
`claude --add-dir ..`.

## Testing

- **Never fake the layer under test.** Tests substitute only *process boundaries* — subprocesses, third-party HTTP, the
  clock, randomness. The composition root, domain services, persistence, and routes/rendering always run for real. A
  fixture class that re-implements logic living in `src/` is a defect, not a fixture.
- Any test spanning more than one module (integration, e2e, browser, acceptance, a row's validation) follows the
  `real-stack-testing` skill.
- UI tests fail on uncaught console exceptions, unasserted 4xx/5xx, and server-side exceptions — not only on missing
  selectors. A skipped required test is not a pass.

## Authority

- **Requirements live in the batch packages, never in this file:** `implementation/System_V1_Implementation/` of each
  suite and, where it has them, `System_V2_Implementation/`, `Design_Migration_V1/`, `Garden_Planner_V1/` and
  `Garden_Planner_V2/`. Everything under `implementation/` is live. A closed package lies in its repository's
  `docs/archive/packages/`: history, read for context, never for requirements, never edited.
- Where prose conflicts with a SharedContracts schema, contract or generated artifact, **the contract wins**. A suite
  `CLAUDE.md` adds parameters to these rules and never relaxes them.
- **A prompt never overrides a skill.** A pasted instruction (operator prompt, runbook entry, handover) says *what* to
  work on and may narrow it; `run-batch`, `plan-batch` and `real-stack-testing` say *how*, including what counts as
  proof. On a conflict **the skill wins**: one line in the report. A proof is widened only by a decision or a plan act.
- **Questions.** A session takes every choice inside its rows' scope and notes it "for review" in its journal file. It
  stops for the operator's: product behaviour, the user's data, security, a validation or done-when narrowed or deleted,
  a missed bound, money or publishing, deleting a volume or an image. A repeating question gets a standing answer. What
  is open is one line each on `docs/plans/2026-12-22_REGISTER_open-questions.md`.
- **A decision is recorded where its rule lives:** `decisions/<yyyy-mm>/<id>.md` in the package it concerns (several
  suites, or the process: the Workspace's `System_V1_Implementation`); an exemption, hold, release, root or allowlist
  change as a `D-YYYY-MM-DD-nn` entry in that repository's `hygiene/HYGIENE_DECISIONS.md`.
- **Codex is frozen; `CLAUDE.md` is the live text** (Q-G-09 (a)): `AGENTS.md` and `.codex/**` are kept, never edited,
  deleted or mirrored; only the installer-owned marker blocks in `AGENTS.md` stay live. See `.agents/README.md`.

## Repository layout

| Path | Purpose |
|---|---|
| `PlantLibrary_Workspace/` | Coordination, no product code: methodology, canonical system description, system-level packages |
| `PlantLibrary_Server/`, `PlantLibrary_SharedContracts/` | The API server (Docker is its authoritative local runtime); the contract bundle every suite pins (OpenAPI export, schemas, sync and page contracts, design tokens, generated clients) |
| `PlantLibrary_PyApp/`, `PlantLibrary_AndroidApp/`, `PlantLibrary_Dashboard/` | The clients: desktop (PySide6, SQLite, offline-first), Android (Kotlin, Compose), web (React, TypeScript, Vite) |
| `.claude/`, `.agents/README.md` | The one home of the shared skills and agents, never copied into a suite; their origins and what is frozen |
| `scripts/gate/`, `scripts/orchestrator/`, `scripts/harness/`, `scripts/layout/`, `scripts/hygiene/` | The gate (each suite's steps: its own `scripts/gate.toml`); the driver, the nightly and the page `NOW.md`; the static guards (`README.md` names the check for each edit); the folder move (`restructure.py`, whose `verify` finds an old name in live text), the move of a `STATE.md` to the page layout, its checker, `views/DECISIONS.md` made anew, and `skills_home.py`, which takes skill copies out of a suite; the installed hygiene checker |
| `NOW.md`, `implementation/QUEUE.md`, `implementation/FINDINGS.md` | Written by the driver: what runs and what waits for the operator (not tracked); this repository's own queue, whose lines are tasks; the findings nobody owns yet. A suite has the last two as well |
| `docs/plans/`, `docs/audits/`, `docs/journal/`, `docs/evidence/`, `hygiene/` | Declared deliverable roots, each with its `INDEX.md`: the open program (runbooks, orders, open questions), audits and reviews, handovers, evidence of no package; the hygiene pin and decision record |
| `docs/archive/` | Retired material: the closed programs, the first root's papers, skills and agents under `skills/`; never a requirements source. An old path or name resolves through its `RENAMED.md` |

A new top-level path needs an allowlist entry: a decision entry in `hygiene/HYGIENE_DECISIONS.md`.

## Workflow

- **Plan and execute** from the suite's folder, always with the package path: `/plan-batch implementation/<Package> <what
  to plan>`; `/run-batch implementation/<Package> [batch-key]`, one batch per invocation.
- **The gate** is the whole closeout: `python ../scripts/gate/gate.py` from the suite's folder; exit 0 green, 1 red, 2
  could not run. A session of the driver runs `--quick <KEY>` before its commit and the driver the complete gate at that
  commit, a red one going back to the session; without the driver the session runs the complete one. `--record <KEY>`
  writes the batch's record, `--real <step> --locks <LOCK>` adds a real-tier step. A test on the quarantine list proves nothing.
- **In a package:** new batches in `batches/<KEY>.md`, decisions in `decisions/`, dated notes in `journal/`; `STATE.md` is
  a page of at most 200 lines, rewritten, never appended. Batches planned before 2026-12-22 drain in the three old files.
  A row's status (its `TASK_CHECKLIST.md` cell or its `## Row` heading) is the only progress truth.
- **The driver** (`scripts/orchestrator/README.md`) runs one lane per suite and one for the superproject from each
  `implementation/QUEUE.md`: a session per line, its checks, the pushes, the gitlink commits. No act of the operator holds
  up a batch: a row that lacks only their sign-off stays open with a decision file marked `[sign-off]`. A finding of a
  report goes to `implementation/FINDINGS.md` of the suite that has to act.
- **One writer per repository.** Each suite is its own repository on `main` with its own remote; the superproject, on
  `master` (remote `Mariusmak/PlantLibrary_complete`), records it as a gitlink: the suite commits first, then one
  superproject commit moves the gitlink.
- **The open program** is `docs/plans/2026-12-30_PROMPTS_master-runbook.md`; its section 9 is its steps' only status.
- **Before a commit here:** `python scripts/hygiene/repo_hygiene_check.py check` with zero violations, and the check
  `scripts/harness/README.md` names for the edit made.

## Older wording

Prompts, rows, anchors and package files written before 2026-12-22 are read like this, and none brings an old form back.
A closeout in generations or chunks, its cap, ledger or runner, "scoped matrix": the gate. The gate or
`gate.py --record <KEY>` asked of a session of the driver, before 2026-12-24: `gate.py --quick <KEY>`; one that ran the
complete gate all the same ends as well. `validate-real-stack`: the session runs the row's validation itself. "Propose
the commit", "never commits": the session commits on a green gate. The test slot: the locks of session rule 2. "One fresh
session per step", the orchestrating session: a queue line of the driver. An evidence file for what a machine checks: the
gate's record. A continuation entry, a decision or a register in `STATE.md`: a journal file or a decision file. The
question register, a runbook's §Q, "listed for veto": the batch's journal file, or the open-questions page.
`DRIVER_SCRIPT.md`, `_ACT_STATE.md`: never followed.

## Engineering standards

- **Product invariants live with the product:** each live package's `SCOPE.md` `## Standing invariants` and the suite
  guides, never this file.
- **Windows-first:** Windows 11, PowerShell and Git Bash, no POSIX-only assumptions. The literal `python` resolves to the
  base interpreter even in an active virtual environment: use the interpreter the suite guide names.
- Never put real secrets, tokens, or chat IDs in code, config examples, fixtures, logs, or commits — placeholders only.
- **Leave what you did not make.** Remove only the dead code your own change orphaned; older dead or duplicated code is a
  finding, never deleted in passing. State the assumptions a change rests on in its report.
- **Cheapest check first; narrowest rerun after a red.** Lint and format on the touched files, then the row's validation,
  then the gate, once, after the last edit. After a red: the failing case → its file → the named command. An improvised
  whole-suite run is never part of a batch's proof.
- **Scratch stays under the suite's `.tmp/`:** git-ignored, reclaimable, never committed, never outside the repository.
- **Pictures:** git gets a capture set's contact sheet, manifest and verdict; its full files go to the evidence store
  outside the repositories (`PLANTLIBRARY_EVIDENCE`; `run-batch` §4.8). Never a picture of the operator's data.

## Session rules

1. **Models.** `opus`, `sonnet`, `fable` mean Opus 5.6, Sonnet 5.6, Fable 5.2, at high effort or above, whatever version
   older text names. A batch runs on Opus when a row is risk H or M or touches sync, schema, auth or security; on Sonnet
   when its rows are risk L: tests, documents, or work a script checks completely (the canary of 2026-12-23 speaks for
   these and says nothing about product code). Every other session runs on Opus; on Fable only where a wrong judgment costs weeks, with the reason
   stated; never on Haiku. A subagent runs on the model its definition names. An old row's `model` cell (`opus/sol`,
   `sonnet/terra`, `haiku/luna`) is a parsed contract and is left as it is.
2. **Locks.** `STACK`, `EMULATOR`, `DESKTOP`, `SCREEN`, one holder each on this machine; `STACK-R` is a share of the stack
   for a step that works in a garden of its own and restarts, migrates and seeds nothing. The driver takes them for the
   step that names them; without it, the session makes sure nobody else holds one. A `SCREEN` step announces its start and
   end and asks nothing. Tests, builds and static checks need no lock; a suite runs one gate at a time.
3. **Headless.** A session that cannot ask writes the question to `.tmp/orchestrator/question.md`, repeats it in its
   report and stops. It never ends its turn while background work runs: long commands run in the foreground, tool timeout
   up to 3,600,000 ms. Unattended sessions run in permission mode `auto`, never `bypassPermissions`.
4. **Bound suites.** None is bound on a Conductor instance. Were one bound, its tracked files change only while that
   project is held and no attempt is open.
5. **Commits.** A session commits its own work on a green gate without waiting for a confirmation: by explicit path, in
   the repositories it was given, on their branch; it never amends and never pushes. Pushes are the driver's, the
   operator's, or a step's that says so: plain `git push`, each moved suite's `main` first, the superproject last, after
   `git -C <suite> branch -r --contains <sha>` shows every gitlink on its remote; never forced, never another's branch.
6. **Bytes.** Instruction and package files are LF in the index and mostly CRLF in this checkout: write a file back with
   its own line endings (`git ls-files --eol` before the commit); never change `core.autocrlf`.
7. **Decision ids.** Mint a `D-<date>-<nn>` only after a search for that date's ids, in text and in file names, over the
   superproject, each submodule (`git -C <suite> grep`), and every branch and worktree. After 99 a decision file goes on
   with three digits; an entry of a `HYGIENE_DECISIONS.md` takes a free number below 100: the Kit's checker reads two digits.
8. **Subagents.** Fan out in one message with a fixed return schema; a verdict is a claim, verified once on the critical
   path; one that dies on a limit is finished inline or recorded as not read. Headless: in the foreground. The three in use
   under `.claude/agents/`, each with an inline fallback: `batch-plan-auditor` (Sonnet) audits a plan draft,
   `batch-closeout-reviewer` (Opus) reviews a batch's product-source diff once, before the gate, `gui-reviewer` (Opus)
   looks at a capture set against the page contracts.
9. **Read-only sources.** The Conductor checkouts (`C:\Programmierung\Orchestrator_System` and its worktrees) and the kits
   (`C:\Programmierung\Design_Template_Kit`, `C:\Programmierung\Repo_Hygiene_Template_Kit`): git reads with
   `--no-optional-locks`, no writes; a live instance is read from its store `mode=ro`, never polled over REST; a kit
   defect is a finding, never patched from here.
10. **Elevation.** Nothing runs elevated unless the operator's own act says so; nothing is quoted from a credential or a
    config file beyond the keys a step names. A sandbox permission (the Server's Docker pipe) is not elevation.

<!-- repo-hygiene:begin -->
## Repository hygiene (installed by the Repo Hygiene Template Kit — do not hand-edit this block)

Deliverable roots, exemptions and holds are declared in `hygiene/CONSUMED_HYGIENE.md` and
`hygiene/HYGIENE_DECISIONS.md`; read both before creating, renaming or moving a markdown file. A new
file in a declared root has the form that the root's `Pattern` cell in the pin names: `date-first` is
`<YYYY-MM-DD>_<TYPE>_<topic>.md`, `standard` is `<TYPE>_<topic>_<YYYY-MM-DD>.md`, and `date-anywhere` is
`HANDOVER` or `FINDING` first with the date anywhere after it. `TYPE ∈ {PROPOSAL, PROMPT, PROMPTS, PLAN,
EVIDENCE, AUDIT, REGISTER, MATRIX, SNAPSHOT, HANDOVER, FINDING}`; the date is the git-created date; the
file gets a line in that root's `INDEX.md` in the same commit; `INDEX.md`/`README.md` are exempt; a
numbered chapter set is one dated folder, named in the same form without `.md`, with one index line. A rename is `git mv` plus a mapping-table row and a
reference sweep; a name cited by a file that must not be edited is held, and old names resolve through
the root's "Renamed" table. A `PROMPT`/`PROMPTS` file and a handover's continuation section state scope,
constraints, done-when and the commit line — never a proof surface or a test invocation; proof belongs
to the document that owns the verification order. An exemption, a hold, a release, an enum extension,
a root change or an allowlist change is a `D-YYYY-MM-DD-nn` entry in `hygiene/HYGIENE_DECISIONS.md`,
never a silent edit. The checker under `scripts/hygiene/` is the contract; how it is run and read is
the kit's `installer/INSTALL.md`, Verify section. Kit: `../Repo_Hygiene_Template_Kit` @ `0.4.0`. A prompt never
overrides this block.
<!-- repo-hygiene:end -->
