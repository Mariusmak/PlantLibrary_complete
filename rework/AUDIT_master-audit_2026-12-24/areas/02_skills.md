# Area 2 — Skills, agents, instruction files

Lead's summary and decisions first; the reviewer's full findings (`SK-01` to `SK-24`, each with place, effect, change,
size, priority) follow unchanged below the line. Read at superproject `eea2994`. The reviewer measured 370 suite session
transcripts of 2026-12-03 to 12-24 and ran six one-turn probes; the lead checked `SK-09`'s mechanism against
`scripts/orchestrator/drive.py` (`session_arguments` passes `--settings` only) and the deny list against
`.claude/settings.json`.

## What matters

| # | Finding | Decision of the lead | Where it runs |
|---|---|---|---|
| 1 | **Seven commits for one skill edit** (`SK-09`): 130 files in the suites are byte-equal copies of superproject skills and agents, because a suite session cannot see the superproject's `.claude/skills`. Tested: `claude -p --add-dir <superproject>` loads them | **Take it.** The driver passes `--add-dir`; the copies leave the suites; the parity check turns round (a suite must not hold a superproject skill). Workspace first as the trial (51 copies, no product risk). A hand-started suite session uses `claude --add-dir ..`; say so in each suite guide's first lines | runbook step `SUP-2` |
| 2 | **Stale skill text that a headless session must break** (`SK-01` JDK in `android-validation`; `SK-02` "GUI steps are human steps" and three recipes that do not exist in `verify-stack`; `SK-03` a foreign red has no ending the driver accepts; `SK-13` the plan auditor looks for doubled ids in the old file only) | Fix all four in the same step as #1, so that each is one edit | `SUP-2` |
| 3 | **Dead weight in every session**: retired skills and agent (`SK-07`), 32 of 44 listed skills unrelated to the project (`SK-10`: two switches in the driver's settings file take the first turn from 17,700 to 11,000 tokens), about 600 unused Kit copies under `.agents` and `.github/skills` in the three clients (`SK-08`), old session loops in the PyApp (`SK-21`), a tracked local settings file with a hook on every edit (`SK-19`) | Take all. The three retired items move to `archive/skills/` of the superproject by `git mv` (nothing is deleted; an archived skill is not loaded). `SK-08`: remove; the Kit's installer can write them again, and nothing in the project uses Copilot or Codex (frozen by `Q-G-09`) | `SUP-2`; the PyApp's own files in queue line `PY1-P11` |
| 4 | **Guides that lag** (`SK-06` the PyApp guide, 394 lines, with four wrong passages; `SK-11` the superproject guide still treats `P-4` and `P-6` as open and does not name `scripts/orchestrator/`; `SK-18` fourteen modules; `SK-12`, `SK-17`, `SK-22`) | Take all; one text step per repository, together with the folder move of area 3 (the guides' layout tables change there anyway) | `SUP-8` |
| 5 | **Long skills** (`SK-14` the Kit's `design-gate` and `design-audit`, 27,400 characters in each design row; `SK-16` `gui-validation` says each rule four times) | `SK-16` here. `SK-14` is the Kit's: a finding for the Kit's next release, not patched from here | `SUP-2`; Kit |
| 6 | **Missing tools** (`SK-24`): a device script for the emulator, a capture script for the desktop, `compare-base`, a flake-triage skill, a GUI reviewer agent | Take 1, 2 and 5 now: they are what area 6 (the GUI audit) and area 1 (`PR-08`) need. 3 and 4 after the flakes of `PR-09` are gone | `SUP-5` (agent); queue lines `PYDM1-P03`, `WDM1-P03`, `ADM1-P03` (scripts) |

What the reviewer measured about load: the fixed text of a batch session is 10,700 to 25,500 tokens; the context at the
first edit is 100,000 to 155,000. So the instructions are not the main weight, code and package reading is. The cuts
above are still worth it (they are free), but the larger lever on tokens is fewer turns (area 1, `PR-08`).

## For the operator, taken by the lead as recommended

- `SK-08`: nothing in the project uses GitHub Copilot or another agent runtime; the copies are removed. If Copilot is
  in use, say so and the two lines in `frozen_runtimes.txt` are taken out again.
- `SK-20`: a session you start by hand in a suite has no deny list (the driver's sessions have). Put the deny entries
  into your own `~/.claude/settings.json` once; no session can do that for you.

---

# 02 Skills, agents, instruction files (raw) - audit 2026-12-24

## Read

- **Commits:** superproject `eea2994`; PyApp `fea9084`; Server `6482775`; SharedContracts `7480e95`; Dashboard `9e42a4f`;
  AndroidApp `ece9c0e`; Workspace `7acd725`.
- **Read whole:** superproject `CLAUDE.md`, `.claude/settings.json`, `.agents/README.md`; the three agents; `run-batch`,
  `plan-batch`, `real-stack-testing`, `verify-stack`, `android-validation`, `gui-validation`, `sync-contracts`,
  `harness-upkeep`, `validate-real-stack`, `design-adoption`, `design-gate`, `design-audit`; all six suite `CLAUDE.md`
  (PyApp's lines cut at 900 characters); eight `SCOPE.md`; the driver's templates and README.
- **Read in part:** `drive.py` (prompt, arguments, launch, checks), `check_harness_parity.py` (rules and tables),
  `scratch-gate` (both copies), `webapp-testing`, `impeccable`, `gallery-governance`, the Kit's `check-parity.mjs`,
  Workspace `SKILLS.md`.
- **Measured:** hashes of every tracked file under `.claude`, `.agents`, `.codex`, `.github`; the `skill` cell of every row
  of the live packages; the 110 prompts in `.tmp/orchestrator/runs`; tool calls, loaded instruction files and token use in
  the 370 suite session transcripts of 2026-12-03 to 12-24 under `~/.claude/projects` (counts and sizes; no personal data).
- **Run:** `check_harness_parity.py` (pass, 7 of 7); the Kit's `check-parity.mjs` on a scratch copy; six one-turn `claude -p`
  probes in an empty scratch repository, no session file kept, about 0.15 USD in all.
- **Not read:** the bodies of `code-quality-review`, `security-audit`, `pathfinder`, `systematic-debugging`,
  `test-driven-development`, `ui-ux-pro-max` (only size, front matter and use); impeccable's 95 files besides `SKILL.md`; the
  text of the suites' `AGENTS.md` and `.codex/**` (frozen; hash and size only); `PRODUCT.md`, `DESIGN.md` (size only); most
  of `CONTEXT_INDEX.md` (keyword search only); subagent transcripts beyond their tool-call counts.

**Two premises of the brief do not hold.**

1. *The superproject `CLAUDE.md` is loaded in a suite session.* The transcripts' "instructions" record lists the global file,
   `PlantLibrary\CLAUDE.md` and the suite's own, in all six suites. Claude Code walks up the folders for `CLAUDE.md` past the
   git root; for **skills** it stops at the git root, so superproject skills are not found from a suite.
2. *There are not seven copies of all 78 skill files.* Ten skill files and three agents are in all seven repositories.

## Table: skills and agents

"Rows" = rows of the live packages that name it, old form and new form together (MVP and archives left out); "open" = not
`done`. "Calls" = Skill or Agent tool calls in the 370 transcripts and their subagents. A skill started by the prompt's slash
is not a call, so run-batch and plan-batch are higher than shown. **Every mirror is byte-equal after LF normalisation; the one
difference is `scratch-gate`, which differs between PyApp and Server on purpose.**

| Name | Files / lines / KB | Where | Rows (open) | Calls | Verdict | Reason |
|---|---|---|---|---|---|---|
| run-batch | 1 / 170 / 11.8 | super + 6 | 80 driver prompts | 183 | keep, one fix | SK-03 |
| plan-batch | 1 / 234 / 15.1 | super + 6 | 1; 14 driver prompts | 83 | keep | the old-form paragraph goes when the old files have drained |
| real-stack-testing | 3 / 104 / 5.0 | super + 6 | 254 (29) | 71 | keep | short and used |
| test-driven-development | 3 / 542 / 21.3 | super + 6 | 65 (5) | 17 | shorten | 318-line SKILL.md for one technique; content not reviewed |
| validate-real-stack | 2 / 91 / 2.9 | super + 6 | 0 | 18, last on 2026-12-05 | **retire** | SK-07 |
| design-adoption | 1 / 27 / 1.4 | super, Workspace | 0 | 0 | **retire** | SK-07 |
| verify-stack | 1 / 191 / 9.1 | super, PyApp, Dashboard, AndroidApp, Workspace | 28 (9) | 29 | **fix** | SK-02, SK-05 |
| android-validation | 1 / 335 / 18.3 | super, AndroidApp | 34 (5) | 24 | **fix** | SK-01, SK-05 |
| gui-validation | 1 / 375 / 35.5 | super, PyApp, Workspace | 27 (21) | 8 | shorten | SK-16 |
| webapp-testing | 6 / 524 / 24.0 | super, Dashboard, Workspace | 47 (2) | 16 | keep | used by the Dashboard's current batches |
| sync-contracts | 1 / 96 / 5.6 | super, PyApp, Server, SharedContracts, Workspace | 17 (1) | 19 | **fix** | SK-12 |
| systematic-debugging | 7 / 914 / 32.4 | super | 1 (0) | 0 | keep | operator skill; the one row was in PyApp, where it cannot be found |
| harness-upkeep | 1 / 56 / 5.3 | super | never named | 0 | fix | SK-17 |
| code-quality-review | 3 / 339 / 10.3 | super | never named | 0 | keep | operator only by design; costs nothing in suite sessions |
| security-audit | 15 / 2326 / 102 | super | never named | 0 | keep | same |
| pathfinder | 3 / 357 / 21.5 | super | never named | 0 | keep | same |
| ui-ux-pro-max | 28 / 3264 / 508 | super, Workspace (and `.codex`) | 0 | 0 | retire in Workspace, keep in super | the Kit's `wizard/lib/axes-to-tokens.mjs:62` reads the superproject copy |
| scratch-gate | 1 / 97 / 5.1 | PyApp, Server | never named | 0 | fix or retire | SK-15 |
| design-gate (Kit) | 1 / 202 / 13.5 | 3 clients, 4 folders each | 327 (83) | 112 | shorten in the Kit | SK-14 |
| design-audit (Kit) | 1 / 204 / 14.4 | same | 319 (76) | 56 | shorten in the Kit | SK-14 |
| gallery-governance (Kit) | 1 / 210 / 12.3 | same | not in a `skill` cell; text of 7 rows | 0 | keep | binding rule of the design block |
| impeccable (Kit) | 96 / 50,234 / 2,155 | 3 clients in `.claude`, `.agents`, `.github`; Dashboard also `.codex` | 7 (4) | 0 | keep one copy a client | SK-08; one AndroidApp session read its files with `cat` |
| agent batch-closeout-reviewer | 44 lines | super + 6 | run-batch §6.1 | 238 | keep | the most used agent |
| agent batch-plan-auditor | 47 lines | super + 6 | plan-batch §5.3 | 91 | **fix** | SK-13 |
| agent real-stack-validator | 27 lines | super + 6 | 0 | 4, last on 2026-12-05 | **retire** | SK-07 |

Rows also name four things that are no skill here: `security-review` (Claude Code's own; one Server row, done), and
`screenshot-capture`, `visual-review`, `external-audit` (Workspace `SDA-PAR-01`, `-02`, `SDA-QA-01`, deferred in a superseded
package: no act needed).

## Findings

### SK-01 android-validation builds with a JDK the suite no longer uses
- place: `.claude/skills/android-validation/SKILL.md:55` "`$env:JAVA_HOME = 'C:\Program Files\Android\Android Studio\jbr'` (JBR 21 — the only JDK proven against this build)" and `:97` "with `JAVA_HOME` set to the JBR"; against `PlantLibrary_AndroidApp/CLAUDE.md:20` "Eclipse Temurin 21 at `C:/Users/Marius/.jdks/temurin-21`, named by `JAVA_HOME` for every Gradle command" and the same rule in both AndroidApp `SCOPE.md` files and `scripts/gate.toml:31`
- effect: a session that follows the skill installs an APK built with another JDK than the gate's, against the operator's answer `Q-C2-123`. The skill is loaded in most device batches. Also stale: `:75` "`scripts/run_headless_tests.ps1` once `AN-V1-TEST-02` creates it" (the script exists).
- change: line 55 and 97 say "the JDK the suite guide names"; line 74-75 drops "once ... creates it". Mirror to AndroidApp.
- size: S      priority: P1      confidence: high (whether a JBR build fails was not tried)
- covered by: nothing found

### SK-02 verify-stack still makes GUI steps the human's and names recipes that do not exist
- place: `.claude/skills/verify-stack/SKILL.md:143` "GUI steps are human steps: print **one** exact numbered instruction ... then wait for confirmation"; against `run-batch` §4.6 (a turn never waits), the driver's prompt "Nobody reads along", and `PlantLibrary_Dashboard/CLAUDE.md:95` "without the operator (`D-2026-12-23-05`)"
- effect: nine open rows name this skill (`PY-V1-WALK-01`, `AN-V1-ACC-01`, `SY1-SMOKE-01` and others). A headless session must break the skill, or stop and wait for nobody. Lines 78-85 also present `scripts/offline_smoke.py`, `pytest -m app_e2e` and `pytest -m server_integration` as recipes; none exists (rows `PY-V1-TEST-02`, `-03`, `PY-V1-INT-01` are `todo`). Line 40 gives the emulator `10.0.2.2`, where the AndroidApp guide `:61` and android-validation `:61-68` say `localhost` through `adb reverse`. Line 34's compose command lacks `--context desktop-linux`, which the Server guide `:21-24` asks for.
- change: step 3 becomes "GUI steps run through the client's own driver: Playwright, `android-validation`, `gui-validation`; assert facts, the picture is the record; a judgment only the operator can give goes to the question file". Take out the three missing recipes until their rows are done, correct the emulator address, add the context.
- size: S      priority: P1      confidence: high
- covered by: the missing recipes by `PY-V1-TEST-02`, `PY-V1-TEST-03`, `PY-V1-INT-01`; the skill text: nothing found

### SK-03 A red the batch did not cause has no ending the driver accepts
- place: `.claude/skills/run-batch/SKILL.md:144` "A red it did not cause: ... the rows become `needs-reverify`, and the batch stops without a commit"; against `scripts/orchestrator/drive.py`, `verify_work`: "c: N path(s) are not committed", "c: HEAD did not move: the step made no commit"
- effect: a session that obeys the skill fails the driver's check c, is resumed once with "Finish the step and commit it, or say why", fails again, and the lane stops as failed instead of as waiting. The reason is only in the session's report.
- change: add to that bullet: "Under the driver, write `.tmp/orchestrator/question.md`: the red, why it is not this batch's, the owner row, the recommended act." `verify` reads that file before it looks at the tree, so the lane waits with the reason shown. Mirror.
- size: S      priority: P1      confidence: high for the code path; whether it has happened: not seen in `log.md`
- covered by: nothing found

### SK-06 The PyApp guide is twice the size of the others and partly wrong
- place: `PlantLibrary_PyApp/CLAUDE.md`, 394 lines, 24.4k characters (the others: 4.6k to 10.9k)
  - `:199` "A `backend/` directory (FastAPI + PostgreSQL) will live alongside `app/`"; `:206` "Self-hosted server ... Phase 1"; `:214` "When the sync layer ships (Phase 2) ... migration `0009`"; `:218` "A new `SyncWorker(QThread)` will handle bidirectional sync". The Server is its own suite, `app/gui/workers/sync_worker.py:52` and migrations up to `m0018` exist.
  - `:64-72` and `:72` "`LIGHT_THEME` copies string values at module load time. Update both `SEMANTIC[...]` and `LIGHT_THEME[...]`": no such dictionaries are in `app/`; `:54` of the same file says tokens are emitted and read through `theme_utils.py`.
  - `:229-235` the CI table lists a Windows `pyinstaller plant_library.spec` job and a backend test job; `.github/workflows/ci.yml` has neither, and no `.spec` file is tracked.
  - `:87` "`/impeccable teach`": a deprecated alias of `init` in the vendored impeccable 3.8.0 (its `SKILL.md:154`).
- effect: every PyApp session, the lane with the most batches, starts with about 2,500 tokens of old or searchable text, and a session that trusts the token paragraph looks for dictionaries that are gone.
- change: cut the section `## Cross-Platform` (`:193-236`; keep the `platformdirs`, font-stack and `keyring` lines under Conventions), `### QSS template variable naming` (`:60-73`), `### impeccable commands` (`:82-94`; keep the Kit emitter line and the two detector lines); move `## Module Index` (`:250-339`) to `Documentation/MODULE_INDEX.md` with one pointer line; merge `### Architecture rules` into the layer table where they repeat it (sessions, threading, providers). Target: at most 190 lines.
- size: M      priority: P1      confidence: high
- covered by: `PY-V1-DOC-01` adds a Validation section only; nothing found for the cut

### SK-07 Retired skills and the retired agent are still loaded by every session
- place: `.claude/skills/validate-real-stack/` and `.claude/agents/real-stack-validator.md` in all seven repositories; `.claude/skills/design-adoption/` in the superproject and Workspace
- effect: each session lists a skill and an agent whose text is "do not use"; six suites carry them. Sessions called the skill 18 times up to 2026-12-05 and not once since the change of 2026-12-22.
- what breaks when they go: no row, batch file or queue line names `validate-real-stack`. `check_harness_parity.py` does: `SHARED_SKILLS`, `ALLOWED_SKILL_DIFFERENCES`, `SUITE_EXTRA_SKILLS` (Workspace `design-adoption`) and its self-test; the bridge table of `.agents/README.md`; the "Older wording" line of `run-batch` and `CLAUDE.md`, which explains the word and can stay. All other mentions are records (audits, evidence, decisions). The frozen `.codex` copies stay.
- change: `git rm` the three; edit the parity script, `.agents/README.md` and `scripts/harness/README.md` in the same commit; one commit per suite.
- size: S      priority: P1      confidence: high
- covered by: nothing found

### SK-09 Shared skills need seven commits an edit; `--add-dir` makes the copies unnecessary
- place: `scripts/orchestrator/drive.py:480-491` (`session_arguments` passes `--settings`, no `--add-dir`); `scripts/harness/check_harness_parity.py` `SHARED_SKILLS`, `SUITE_EXTRA_SKILLS`
- effect: 130 tracked files in the suites are copies of superproject files (PyApp 16, Server 14, SharedContracts 14, Dashboard 20, AndroidApp 15, Workspace 51). Each edit costs six suite commits, six gitlinks and a parity run, so stale lines such as SK-01 stay.
- how discovery works: Claude Code loads skills from the start folder up to **that repository's** root. A suite is its own git repository, so the superproject's skills are invisible there; that is why the copies exist. **Tested** with 2.1.355 in an empty scratch repository: `claude -p --add-dir G:/Programmierung/PlantLibrary` loads the superproject's skills **and** its three agents, and a slash command from there runs.
- change (recommended): the driver adds `--add-dir <superproject>`; the copies are removed from the suites in the same step (while both exist, the added one gets a prefix and the suite's copy wins); the parity check turns round: a suite must **not** hold a folder of a superproject skill. The Kit's four skills stay in the clients. Do one suite first (Workspace: most copies, least product risk).
- risk: (1) a session the operator starts by hand in a suite needs `claude --add-dir ..`, or starts in the superproject; without it `/run-batch` is unknown, which fails loudly. (2) A suite cloned alone has no skills; its guide already says the rules live in the superproject. (3) `--add-dir` makes the superproject a working folder for the file tools; the driver's check of the suite's tree does not look there. A small folder that holds only the shared `.claude/` would narrow this. (4) Not tested: `permissions.additionalDirectories` in a settings file, and a preloaded skill of an agent that comes from the added folder. Test the second before the copies go.
- rejected: a git-ignored copy made at session start (a second state that can be old, and `.claude/` would be half tracked); symlinks (need rights on Windows and break in git).
- size: M      priority: P1      confidence: high for the mechanism, medium for the subagent preload
- covered by: nothing found

### SK-10 Two thirds of the skill list in a headless session is unrelated to the project
- place: `scripts/orchestrator/drive.py:489` passes `.claude/settings.json`, which sets no skill switch
- effect: a PyApp session lists 44 skills in 26,100 characters; 32 are Claude's own or the account's (office files, phone widgets, morning brief). Probe, first turn with the Skill tool: 17,700 tokens as it is, 11,000 with the switches. The rest of the saving is an even start and fewer wrong matches (`design`, `run`, `verify`, `batch` sound like house terms).
- change: a driver settings file with the deny list plus `"disableBundledSkills": true, "syncClaudeAiSkills": false`. **Tested:** 40 listed skills fall to 3. A row that names `security-review` needs it on; the only one is done.
- size: S      priority: P1      confidence: high (measured on Sonnet in an empty repository)
- covered by: nothing found

### SK-11 The superproject guide lags behind its own program
- place: `CLAUDE.md`
  - `:61` (Workflow) "**The driver** (from step `P-4`; until then the operator starts each session)": `P-4` is done, the driver has run 94 sessions.
  - session rule 1, `:98`: "on trial until the canary, step `P-6`, confirms it": `P-6` is done (2026-12-23); its evidence "supports Sonnet for tests and documents of risk L. It says nothing about product code".
  - the layout table names `scripts/gate/`, `harness/`, `layout/`, `hygiene/` and not `scripts/orchestrator/`.
  - title "SW_Development"; session rule 9 and all suite guides give `C:\Programmierung\...` paths that do not exist on this machine (the global file translates them).
- effect: 13,000 characters read by every session, with a rule whose state is undecided.
- change: state the driver as fact; write the canary's result into rule 1 (Sonnet for risk L tests and documents); add the `scripts/orchestrator/` row; replace the suite guides' "(`C:\...` when this suite is opened alone)" by nothing, since the file is loaded on its own.
- size: S      priority: P1      confidence: high
- covered by: nothing found

### SK-13 The plan auditor checks the old form
- place: `.claude/agents/batch-plan-auditor.md`: "grep the existing TASK_CHECKLIST.md for ID collisions; check every `requirements` entry ...; every `baseline_id` traces" and "this line is the AC142 discipline leg (AM-52)"; against `plan-batch` §1.3 and §7 "IDs collision-free over `batches/`, `BATCH_PLAN.md` and `TASK_CHECKLIST.md`"
- effect: new rows live in `batches/<KEY>.md`. An auditor that looks only in `TASK_CHECKLIST.md` can pass a doubled id. Used 91 times. `AC142` and `AM-52` are the Conductor's and mean nothing here.
- change: "search `batches/`, `BATCH_PLAN.md` and `TASK_CHECKLIST.md`"; name `Requires:`, `baseline`, `Validation` as the batch file does; drop the two ids; add the queue line to what is checked.
- size: S      priority: P1      confidence: high
- covered by: nothing found

### SK-23 The offline smoke is done by hand in three of four PyApp sessions
- place: `PlantLibrary_PyApp/CLAUDE.md:346-348` "every batch closes with an **offline startup smoke** ... No gate step runs it"
- effect: 79 of 104 PyApp transcripts hold a hand-made `main.py --offline` run, each with its own way to end the app; the result is a word in a report, where the gate would record it.
- change: bring `PY-V1-TEST-02` (the `--smoke-exit` flag and `scripts/offline_smoke.py`) to the front of the PyApp queue and add to its done-when: a step in `scripts/gate.toml`. Then the paragraph in the guide and in two `SCOPE.md` files goes.
- size: M      priority: P1      confidence: high
- covered by: `PY-V1-TEST-02` (`todo`), which should come earlier; its gate step: nothing found

### SK-04 "design-gate always" and "`none` loads nothing" stand side by side
- place: the Kit block in three client guides (`PlantLibrary_Dashboard/CLAUDE.md:115-116`) "Before touching any rendered surface ... run the `design-gate` skill ... A prompt never overrides this block"; against `run-batch` `:66` "**`skill`** is the only thing that activates a skill. `none` loads nothing, even when the row touches GUI files"
- effect: for a row with `skill: none` that touches a rendered surface, both rules claim to win. `design-gate` §2 itself sides with run-batch.
- change: in `plan-batch` §7 add the check "a row whose files include a rendered surface names `design-gate+design-audit`", so the case does not arise; in the Kit block add "in a batch, the row's `skill` cell decides".
- size: S      priority: P2      confidence: high for the text, low for harm done
- covered by: nothing found

### SK-05 Skills that rows or guides name are missing where they are needed
- place: `PlantLibrary_Server/CLAUDE.md:125` "**verify-stack** (superproject `.claude/skills/verify-stack/`) is the stack and evidence authority": no copy in the Server, two transcripts read it as a file; Workspace `SY1-SMOKE-01` (`todo`) names `android-validation:walkthrough`, no copy in Workspace
- effect: `run-batch` §3.3 says a row that names a skill command is not done unless the command ran; the Skill tool cannot find it.
- change: SK-09 solves both. If it is not taken: add both copies and their `SUITE_EXTRA_SKILLS` entries.
- size: S      priority: P2      confidence: high
- covered by: nothing found

### SK-08 `.agents` and `.github/skills` in the clients are unused copies of the Kit's skills
- place: PyApp 201 files, Dashboard 199, AndroidApp 199, about 4.3 MB a suite; the brief's "103 files under `.github`, 99 under `.agents`" are these: impeccable (96 files), `design-gate`, `design-audit`, `gallery-governance`, one hook, and three real workflow files
- effect: together with `.claude` and `.codex` 996 tracked files are copies of four Kit skills. Claude Code reads only `.claude`; `.github/skills` and `.github/hooks/impeccable.json` are for Copilot, `.agents` for Codex and others. No document says either is in use. Every search without a path meets four hits per phrase, and each Kit update writes them all. PyApp's `.agents` and `.github` copies of `gui-validation` are pointers to a path that does not resolve (`../../.claude/...`).
- change: add `.agents` and `.github` with a reason to `design/conformance/frozen_runtimes.txt`, then `git rm -r .agents .github/skills .github/hooks`; keep `.github/workflows`. **Tested** on a scratch copy: without the two lines the Kit's parity check fails (a CI step, `design-conformance.yml:119`), with them it passes with the folders absent, and the check's own header says that the installer does not write into a listed folder. Needs a hygiene decision entry per suite.
- size: S      priority: P2      confidence: high for Claude Code; that nobody uses Copilot is an assumption (operator to confirm)
- covered by: nothing found

### SK-12 sync-contracts: three stale statements
- place: `.claude/skills/sync-contracts/SKILL.md:87` "in the suite's `STATE.md` continuation log"; `:25` and `:52` "row `SC-TOOL-01` — fall back to the manifest's direct per-target commands while open" (the row is `done`; the script regenerated 1.7.0, 1.8.0 and 1.8.2); `:62-64` "coordinate an in-flight SDA design bump" (that package is superseded)
- effect: a dated entry goes into a page that may not have any; a session may take the slower fallback.
- change: `:87` "in the batch's journal file"; drop the fallback and the SDA clause.
- size: S      priority: P2      confidence: high
- covered by: nothing found

### SK-14 design-gate and design-audit cost 27,400 characters in each design row
- place: `.claude/skills/design-gate/SKILL.md` (13.5k) and `design-audit/SKILL.md` (14.4k), Kit-owned; `design-gate:72` "`run-batch` §4.3" (now §3.3); `design-gate:201`, `design-audit:202` "Under an orchestrator ... raises `request_human_decision`" (a Conductor call; here it is the question file)
- effect: about 6,800 tokens, more than the batch file or the package page. They are the two most named skills (327 and 319 rows).
- change, in the Kit: `design-gate` keeps §0, §4, §5 and §7 and moves §3's table and §6 (a restatement of §5) to a reference file; `design-audit` keeps §4's table, §5 and §7 and moves §3, §4's notes and §6 to references. Correct the two stale statements. No check changes.
- size: M      priority: P2      confidence: high for the size, medium for what the Kit can cut for its other users
- covered by: nothing found; a Kit change, so a finding for the Kit, never patched from here

### SK-15 The Server's scratch-gate says its script is missing; both old harness folders are dead weight
- place: `PlantLibrary_Server/.claude/skills/scratch-gate/SKILL.md:3` "Not runnable yet - this suite has no scripts/harness/"; against `PlantLibrary_Server/CLAUDE.md:139-142`, which sends the operator to `reclaim_scratch.py` "in the operator's `scratch-gate` skill"; the script is there
- effect: the skill stops for a reason that is gone. `scripts/harness/` in PyApp and Server is 12,400 lines of Python; the guides say "No session runs it" except that one script.
- change: one row per suite: keep `reclaim_scratch.py`, remove the rest with `tests/acceptance/test_harness_port.py` and the guide's paragraph, and either correct the skill or retire it (no call in 370 transcripts).
- size: M      priority: P2      confidence: high
- covered by: the guides say "until a row retires it"; no such open row found

### SK-16 gui-validation says each rule four times
- place: `.claude/skills/gui-validation/SKILL.md`, 375 lines, 35.5k characters: §2 and §3 state the same rules, §17 again as anti-patterns, appendices A to C again as checklists; §16 is a 13-row story of one session of 2026-07-13
- effect: about 8,900 tokens; 21 open PyApp rows name it.
- change: keep §2, §4 to §7, §9, §10, §12 to §14; delete §3, §17 and appendices A to C; move §16 to `references/lessons.md`. Aim at 150 lines. No rule is lost: each deleted line has its twin in §2 or §4 to §14 (check line by line in the edit).
- size: S      priority: P2      confidence: high
- covered by: nothing found

### SK-17 Upkeep documents describe an older state
- place: `.agents/README.md` "The copies below are not compared yet" (`SUITE_EXTRA_SKILLS` compares them), "a 38-line pointer that does not resolve" (the `.claude` copy is full now), "(149 lines, behind this copy's 188)" (equal now); `.claude/skills/harness-upkeep/SKILL.md:17-18` "Run every check from the superproject root (`C:\Programmierung\SW_Development`)", and its table does not name `batches/`, `decisions/`, `journal/`
- effect: whoever edits a skill follows a wrong map.
- change: rewrite the "Suite copies" section to five lines (or delete it with SK-09); correct the two places in `harness-upkeep`.
- size: S      priority: P2      confidence: high
- covered by: nothing found

### SK-18 AndroidApp has fifteen Gradle modules, its guide says fourteen
- place: `PlantLibrary_AndroidApp/CLAUDE.md:5` "Fourteen Gradle modules" and the map at `:8-11`; `settings.gradle.kts:39` `include(":core:notifications")`, added by `d0cd30f` (`AN1-B04`, 2026-12-04)
- effect: a session looks for the care reminders in the wrong module; `docs/module_architecture.md`, called "the full table", does not name the module either.
- change: "Fifteen", add `notifications` to the map and a row to the table.
- size: S      priority: P2      confidence: high
- covered by: nothing found

### SK-19 PyApp alone has a tracked local settings file, with an impeccable hook on every edit
- place: `PlantLibrary_PyApp/.claude/settings.local.json` "PostToolUse ... `impeccable/scripts/hook.mjs`"; against `PlantLibrary_PyApp/CLAUDE.md:39` "load it only when the row's `skill` contains `impeccable:<command>`" and `drive.py:488` "a suite has no settings of its own"
- effect: a Node start (limit 5 s) after each edit, in one suite only. No hook output was found in the 104 transcripts. Its three allow entries name `Improvements/...`, a folder that is gone.
- change: remove the file from git (`.claude/settings.local.json` into `.gitignore`).
- size: S      priority: P2      confidence: medium (that the hook runs is inferred from its cache file, written 2026-12-23)
- covered by: nothing found

### SK-20 A session started by hand in a suite has no deny list
- place: `scripts/orchestrator/README.md` "The deny list of `.claude/settings.json` is given to each session with `--settings`: a suite has no settings of its own"
- effect: Claude Code reads project settings from the start folder. In a suite session that the driver did not start, `git stash`, `reset --hard`, `clean -f` and forced pushes are not denied.
- change: put the 28 deny entries into the operator's `~/.claude/settings.json` (the operator's own act), or start such sessions with the same `--settings`.
- size: S      priority: P2      confidence: high from the documentation, not tried
- covered by: nothing found

### SK-21 Old automation in PyApp that starts sessions outside the process
- place: `PlantLibrary_PyApp/run_docs_pipeline.sh`, `.docpipeline/` (5 files, June 2026), `.vscode/DRIVER_CLAUDE_ACT_RUN_REPEATEDLY.ps1`, `DRIVER_CODEX_ACT_RUN_REPEATEDLY.ps1`, `DRIVER_COMMON.ps1`, wired in `.vscode/tasks.json`
- effect: a VS Code task can still start a session loop in `acceptEdits` beside the driver. The pipeline's prompts are in `Archive_PreMVP`.
- change: remove the four scripts, `.docpipeline/` and the tasks that call them; keep `launch.json`; drop the exemption lines in `hygiene/HYGIENE_DECISIONS.md:142` (by a new entry) and `design/conformance/audit_exclude.txt:34`.
- size: S      priority: P3      confidence: high
- covered by: nothing found

### SK-22 Small stale lines
- place: `PlantLibrary_Server/implementation/Garden_Planner_V1/README.md:53` and `PlantLibrary_SharedContracts/implementation/Garden_Planner_V1/README.md:57` "`STATE.md` | Durable status, decisions, blockers, continuation log"; `PlantLibrary_Dashboard/implementation/System_V1_Implementation/CONTEXT_INDEX.md:19` "`scripts/generate-theme.mjs`, `predev`/`prebuild` wiring" (retired at `WDM1-B01`, says the suite guide `:27`); Workspace `SKILLS.md` §4 "item-by-item user approval before any file is written" (plan-batch commits without approval) and the "banner in each V1 `DRIVER_SCRIPT.md`"
- effect: small; each is read only when the package's own page is opened.
- change: correct the first three; mark Workspace `SKILLS.md` as a record of July 2026.
- size: S      priority: P3      confidence: high
- covered by: nothing found
- not stale: "Opus 5.5" in three `Design_Migration_V1/README.md` files is the "Created" line, a record; `_ACT_STATE.md` and `DRIVER_SCRIPT.md` appear only as "never used" or "legacy pointer".

### SK-24 Missing tools: five proposals
What the transcripts show being done by hand, and what I would make of it. Three are scripts, not skills: a script costs no reading.

1. **`device.ps1` for AndroidApp (script; android-validation points to it).** 22 of 75 AndroidApp sessions drove the emulator with their own `adb` code (`dev.ps1`, `ui.ps1`, `tour.py`, `setfield.py`). Spec: `scripts/device.ps1 up|install|dump|tap -Text|type|theme|shot <label>|down`, each command doing the observe, act, verify loop of the skill's Interaction protocol, printing one line, taking the serial explicitly, filing screenshots in the skill's name form. The skill then drops its inline PowerShell (`:123-168`). P2, M.
2. **`capture` for PyApp (script).** 99 of 104 sessions set the offscreen platform, 22 took pictures with code of their own. Spec: `scripts/capture_page.py --page <id> --theme light|dark --size WxH --data <fixture library> --out .tmp/...`, starting the real `main.py` composition on a disposable library, refusing the operator's data folder, naming files as the capture rows ask. Check `PYDM1`'s capture rows and `current_state/SCREENSHOT_CAPTURE_GUIDE.md` first. P2, M.
3. **`compare-base` (script in `scripts/gate/`).** 140 of 370 sessions used `git archive` or a worktree to see how the base commit behaves. Spec: `compare_base.py --base <sha> -- <command>` exports the base into `.tmp/`, runs the same command on both trees and prints only the difference (new reds, gone reds, new literals). It answers "did my batch cause this red", which SK-03 needs. P2, M.
4. **`flake-triage` (skill, operator or a row).** 26 PyApp sessions touched the quarantine. Spec: input one test id; run it alone, repeated, and beside its neighbours with the gate's parallel setting; name the class (timing, order, shared state, product race); output a row draft with the evidence, or the one quarantine line with its owner. It never raises a limit and never lists a test of its own batch. P2, S.
5. **`gui-reviewer` (agent, read-only, Opus).** Pictures are taken and measured, and the closing reviewer reads only the diff. Spec: input the page contract, the Gallery fragment and the captures of one page in both themes; return at most ten findings, each with the picture, the region and the contract line it breaks; no taste, no fixes; "not judged" where the picture does not show it. Runs once per rendered page before a visual gate; the operator's sign-off stays. P3, S.

Not proposed: a design re-pin skill (`scripts/orchestrator/repin.py` does it), release packaging (`PY-V1-REL-01` covers it; it has no tracked `.spec` file to start from, so that row is larger than it reads), feature discovery (no session did it by hand).
- size: M      priority: P2      confidence: medium (the counts are pattern matches on commands, one count per session)
- covered by: capture and packaging partly by the rows named; the rest: nothing found

## Contradiction pairs (point 3) in one list

| Pair | Finding |
|---|---|
| android-validation `:55` JBR / AndroidApp guide `:20` Temurin | SK-01 |
| verify-stack `:143` human steps / driver prompt "Nobody reads along" | SK-02 |
| verify-stack `:40` `10.0.2.2` / AndroidApp guide `:61` `localhost` through reverse | SK-02 |
| run-batch `:144` stop without a commit / `drive.py` check c | SK-03 |
| Kit block "before any rendered surface" / run-batch `:66` "`none` loads nothing" | SK-04 |
| Server scratch-gate "no script" / Server guide `:141` | SK-15 |
| PyApp hook on each edit / PyApp guide `:39` impeccable only by row | SK-19 |
| plan auditor "TASK_CHECKLIST.md" / plan-batch §7 "over `batches/`, ..." | SK-13 |

The driver's prompt and run-batch agree on commits, pushes and the question file.

## Load (point 4)

Text a batch session has to read before it starts, characters / 4. Global guide 1.1k characters, superproject guide 13.1k,
run-batch 11.6k are in each line; the batch file is the median of the package's new-form files ("old" = none, the session
reads parts of the three old files).

| Suite, package | Suite guide | SCOPE | STATE page | Batch file | DESIGN.md + two design skills | Sum, tokens |
|---|---|---|---|---|---|---|
| PyApp System_V1 | 24.4k | 2.0k | 7.0k | 8.0k | - | 16,800 |
| PyApp Design_Migration | 24.4k | 4.3k | 7.6k | old | 40.1k | 25,500 |
| Dashboard System_V1 | 10.7k | 1.8k | 5.0k | 5.7k | - | 12,300 |
| Dashboard Design_Migration | 10.7k | 4.5k | 3.8k | old | 40.1k | 21,200 |
| AndroidApp System_V1 | 9.4k | 2.2k | 5.6k | old | - | 10,700 |
| AndroidApp Design_Migration | 9.4k | 4.5k | 6.9k | 7.3k | 40.1k | 23,500 |
| Server System_V1 | 10.5k | 2.4k | 5.1k | 8.3k | - | 13,000 |
| SharedContracts System_V1 | 7.5k | 2.3k | 5.9k | 9.4k | - | 12,700 |
| Workspace System_V1 | 4.6k | 2.1k | 4.4k | 7.5k | - | 11,100 |

`run-batch` does not ask for the whole `STATE.md`; it is counted as the upper case.

Measured in the batch transcripts (medians): the first request holds 55,000 to 68,000 tokens over all sessions and 45,000 to
54,000 in the latest ones (system prompt and tools included); at the **first edit** the context is 100,000 to 155,000.
So the fixed text is not the main weight: reading code and package files between start and first edit adds 45,000 to 97,000.

Where to cut, by yield: the design skills (SK-14, up to 3,500 tokens in design rows), the PyApp guide (SK-06, about 2,500),
gui-validation (SK-16, about 5,000 where it is loaded), the skill list (SK-10). Nothing here touches a proof. In the
superproject guide only "Older wording" (`:70-78`) can go, once the old three files have drained. The repository-hygiene block
(1.5k characters) is read twice in each suite session, once in each guide; the Kit owns it.

## Folders (point 7)

| Folder | Where, tracked files | What | Verdict |
|---|---|---|---|
| `.github/workflows` | all, 1 to 3 | CI | keep |
| `.github/skills`, `.github/hooks` | PyApp 101, Dashboard 100, AndroidApp 100 | Kit skills for Copilot | remove (SK-08) |
| `.agents` | PyApp 100, Dashboard 99, AndroidApp 99 | Kit skills for other tools | remove (SK-08) |
| `.agents/README.md` | superproject | the record of skill origins and of the freeze; the parity check reads it | keep, correct (SK-17) |
| `.codex` | superproject 59, Dashboard 111, PyApp 16, AndroidApp 15, others 12 each | frozen by `Q-G-09` (a); no session reads it | leave: the operator decided "never deleted". 96 of the Dashboard's 111 files are impeccable, which the freeze exempts |
| `.impeccable` | the three clients, 1 | `design.json`, emitted by the Kit, checked by drift | keep |
| `.idea` | AndroidApp, 18 | Android Studio project files, three run configurations | keep; `deploymentTargetSelector.xml` is a personal choice of device and could be ignored |
| `.docpipeline`, `.vscode/DRIVER_*` | PyApp, 5 and 3 | tools of June 2026 | remove (SK-21) |

`AGENTS.md` (superproject 34 lines, PyApp 527, others 48 to 63) does not appear among the files a session loads, so its frozen
text misleads nobody under Claude Code.

## Quick wins

| Finding | Files | Change | Done when |
|---|---|---|---|
| SK-01 | `.claude/skills/android-validation/SKILL.md` + AndroidApp copy | the JDK of the suite guide | no `jbr` in the skill; parity check passes |
| SK-02 | `.claude/skills/verify-stack/SKILL.md` + 4 copies | GUI steps by the client's driver; three missing recipes out | no "human step"; each named command exists |
| SK-03 | `.claude/skills/run-batch/SKILL.md` + 6 copies | the question file for a foreign red | the bullet names the file; parity check passes |
| SK-13 | `.claude/agents/batch-plan-auditor.md` + 6 copies | the three places for ids; no `AC142`, `AM-52` | the terms match plan-batch §4 |
| SK-07 | the three retired folders and files, parity script, `.agents/README.md` | `git rm` | parity check and its self-test pass |
| SK-10 | a driver settings file, `drive.py:489` | two switches beside the deny list | a session's list holds the suite's skills and three more |
| SK-11 | `CLAUDE.md` | four corrections | the driver, the canary result and `scripts/orchestrator/` are stated |

Do them as one act: SK-01, -02, -03, -07 and -13 touch mirrored files, so one round of suite commits carries all. If SK-09 is
taken first, each is a single edit.

## Notes for the lead

- **Order:** SK-09 before the text corrections saves five rounds of mirroring. If SK-09 needs the operator's word, do the
  corrections now.
- **For the operator:** SK-08 (is Copilot used?), SK-20 (own settings file), SK-09 (a hand-started session needs a flag).
- **Outside my area:** four driver checks in `log.md` failed at PyApp's pytest step with the gate at 415 to 934 seconds, where
  the guide says 5 to 6 minutes.
- `check_harness_parity.py` passes today: the mirrors are true, their content is what is stale.
- My scratch, including the scripts behind the counts, is in `.tmp/audit-2026-12-24/skills/`.
