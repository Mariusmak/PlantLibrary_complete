# Master runbook — PlantLibrary

Written 2026-12-24 by the lead of the master audit, at superproject `a434a43` (PyApp `fea9084`, Server `41ddad9`,
SharedContracts `7480e95`, Dashboard `5e06b01`, AndroidApp `ece9c0e`, Workspace `7acd725`; the driver paused since
15:28). Why each step exists is in `PROPOSAL.md`, `QUICK_WINS.md` and `areas/01` to `07` beside this file.

## 0. What this is and what it replaces

The order of work for the next days. It **absorbs** stage `C` and act `A-3` of
`rework/PROMPTS_continuation-runbook_2026-12-14.md` (everything else there is done) and adds what the audit found:
repairs, a faster driver, one place for skills, the new folders and file names, and the features.

Three kinds of step:

| Kind | Where it runs | Form here | Who starts it |
|---|---|---|---|
| **Queue line** | a suite, through the driver | one line for `implementation/QUEUE.md`, section 6 | whoever supervises adds the line; the driver does the rest |
| **`SUP-n`** | the superproject (it has no lane) | a complete prompt block, section 5 | a hand-started session, the driver stopped where the step says so |
| **`KIT-1`** | the Repo Hygiene Kit's own checkout | a prompt block, section 5 | a hand-started session; the driver may run |

All 64 queue lines of section 6 were parsed with the driver's own parser (`scripts/orchestrator/suites.py`,
`parse_queue`, read-only): 32 with the prefixes of today's `scripts/gate.toml` files, 32 with the prefix that the
package-creating line named beside them adds. Ids are unique over the six queues, every `requires` names a line that
is queued or stands in an earlier wave. The driver's own dependency view (`drive.View.dead_ends`) over the six real
queues with the 64 lines appended in memory finds no line that could never start. The scripts are
`tools/measure/runbook_lines.py` (`check`, `emit`) and `tools/measure/dryview.py` beside this file.

## 1. Rules of this runbook

1. The superproject `CLAUDE.md` and the three skills bind every step. A step says *what*; the skills say *how*.
2. **Decisions.** Section 3 lists what the lead decided under the operator's order "choose the recommended option".
   A session cites the decision and does not ask again. It still stops for what is the operator's alone: deleting
   user data, a Docker volume or an image; spending money; publishing; anything that touches the operator's real
   photos or library.
3. **Order inside a suite** is the order of the lines in its `QUEUE.md`: the lane takes the first open line whose
   `requires` are met and whose locks are free. So a line is added *at the place* section 6 names.
4. **Order between suites** is `requires`. A plan line that must wait until another suite's batches are *built*
   (not only planned) carries a "Queue when" condition: it is added when the condition holds. From `SUP-4` on the
   driver knows the form `<plan id>*` ("every line that plan act added is done") and all lines can be queued at once.
5. **A `SUP` step** commits in the superproject, by explicit path, on `master`; where it changes files that the
   suites mirror, one commit in each suite first, then the gitlinks. It never pushes; pushes are the supervisor's.
6. **Captures come after repairs.** No batch photographs a screen that an open repair batch is about to change.
7. Nothing is deleted. Retired files move by `git mv`; byte-equal copies whose origin stays may be removed.

## 2. The lines queued today: stay, move, fall away

| Line | Verdict | Change |
|---|---|---|
| `PY1-B28` (running) | stays | none; features F1 and F2 need its linking by name whichever way pictures travel |
| `SV1-B19`, `SV1-B20`, `SV1-B21` | stay, first in the Server lane | planned from this audit (a P0: the pull cursor) |
| `SV1-B00` | stays | waits for `PY-V1-REFDATA-01` as today |
| `WD1-B24`, `WD1-B25`, `WD1-P03`, `WGP1-P03` | stay | planned or queued from this audit |
| `WD1-B05.2` | stays | none |
| `WDM1-B36` | stays, **later** | after the batches of `WDM1-P02` (the shell and Plants change what is signed off). The sign-off no longer blocks: the batch ends with the row open and a decision file (R-1) |
| `ADM1-B23.2` | stays | its question is a sign-off: same rule (R-1) |
| `ADM1-B46` | stays | none |
| `PY1-B08`, `PY1-B11`, `PY1-B03`, `PY1-B09`, `PY1-B12` | stay | none; they touch no screen |
| `PY1-B00`, `PY1-B01`, `PY1-B02` | stay, **later** | `PY1-B00` is a walkthrough: after the repair batches (`PY1-P09` sets its `requires`) |
| `PYDM1-B57`, `-B58`, `-B59` | stay, **later** | after the repair batches and after the capture command of `PYDM1-P03` (R-4) |
| `PY1-B10` | stays, **later**, smaller | after the repairs; `PY-V1-DV-15` leaves it (R-3); the audio leg of `PY-V1-DV-13` becomes its own row |
| `PYDM1-P01`, `PYDM1-B29` | stay | `PYDM1-P01` is the right repair for rows that waited on other rows; `PYDM1-B29` no longer requires the listen |
| `PY1-O01` (the listen) | stays the operator's, **blocks nothing** | required only by `SY1-B05` (R-1) |
| `PY1-B10.2` | stays | closes the audio row once the operator has listened; no batch requires it |
| `PYDM1-O01` (a copy of the real library) | **falls away** | `PY-DM-RTL-09` is proved on a generated library (R-2); the supervisor sets the line to `skip` after `PY1-P09` |
| `PY-V1-DV-15` (a bound Conductor instance; a row, left open in three batches) | **falls away** | closed by decision (R-3) |
| `PY1-B05`, `PY1-B10.3` | stay | the desktop's release |
| `AN1-B10` | stays | its `requires` follow the split of `SY1-B04` |
| `SY1-B04` | **changes** | split by `SY1-P03`: a scripted leg per client, one joint leg of twenty minutes |
| `SY1-B07`, `SY1-B05` | stay | `SY1-B05` is the only line that requires the operator's acts |

Of the old runbook: `A-3` is section 8 here; "what waits on you" is section 8; its ledger gets one closing line in
step `SUP-1`.

## 3. Decisions taken for the operator

Each was the recommended option of a choice the audit met. `SY1-P04` records them as decision files, marked "for
review". The reasons are in `PROPOSAL.md` section 5; the ones marked ◆ change product behaviour, security or
governance and are listed there for a veto.

| Id | Decision |
|---|---|
| R-1 | No act of the operator gates a batch. A listen or a sign-off is collected on one page with what it unlocks; the batch ends with that row open and a decision file; only release readiness (`SY1-B05`) requires them |
| R-2 | `PY-DM-RTL-09` is proved on a generated library of the size of a real one. No session reads the operator's library |
| R-3 | `PY-V1-DV-15` is closed: nothing is bound on a Conductor instance and nothing will be |
| R-4 | Capture and walkthrough batches run after the repair batches that change their screens |
| R-5 ◆ | Pictures leave the desktop: `Q-C2-833` (a) and `D-V1-02` are reversed for the user's own photos and for reference pictures with a clear licence |
| R-6 ◆ | Reference pictures are copied into the object store, not linked. Stored unasked: CC0, public domain, CC BY, CC BY-SA only; the licence is parsed per picture |
| R-7 ◆ | Care facts sync with their source and a "confirmed" flag; a user's correction on any device wins over every provider |
| R-8 ◆ | The planner's object catalogue ships as its own versioned bundle, apart from the design version; its drawings still pass the design gallery check |
| R-9 ◆ | The phone stays strict about HTTPS; the household guide is corrected and describes a trusted certificate at home |
| R-10 | V1 is released from a tag in each suite; new work goes into new packages `System_V2_Implementation` and `Garden_Planner_V2` on `main` |
| R-11 | Dated files are named `<YYYY-MM-DD>_<TYPE>_<topic>.md`, one form per repository, by Kit `0.4.0` and one script |
| R-12 | A capture set in git is a contact sheet, a manifest with hashes and the verdict; full pictures go to an evidence store outside the repositories |
| R-13 ◆ | Skills come from the superproject alone; the copies in the suites and under `.agents`, `.github/skills` are removed |
| R-14 | One gate per step, the driver's; the session runs a quick gate before its commit |
| R-15 | The test emulator runs on the graphics card; captures keep the software renderer if three compared pages differ |
| R-16 | The phone gets a read-only map of the garden plan; editing stays on desktop and web |
| R-17 | One reviewed data file for the 300 most common garden plants of Central Europe is the first source of months, spacing and sizes |
| R-18 | The Workspace is folded into the superproject after the V1 release (not planned as a step here) |
| R-19 ◆ | The driver answers a question with its recommended option by itself, except questions marked data, money, publish, volume or sign-off |
| R-20 ◆ | "Re-enrich" names at the button that plant text goes to an AI service when AI gap fill is on, and asks once per library; off by default as today |
| R-21 ◆ | A tick on "Water" on the phone records a watering event, with undo |

## 4. The order of work

Six lanes run beside each other all the time. The `SUP` steps are serial and most need the driver stopped; `KIT-1`
runs beside everything. "Day" is a working day of the machine, not a date.

| When | Superproject and Kit | PyApp | Server | SharedContracts | Dashboard | AndroidApp | Workspace |
|---|---|---|---|---|---|---|---|
| **Now** | `SUP-1` (the driver is paused: use it); `KIT-1` | `PY1-B28`, then K (`PY1-P07`), `PY1-P09` | `SV1-B19`, `-B20`, `-B21` | `SC1-P04` | `WD1-B24`, `-B25`, G-8 to G-11 | `ADM1-B23.2`; flaky tests and graphics card (`AN1-P02`) | `SY1-P04`, `SY1-P03` |
| **Day 1** | `SUP-2` skills from one place; `SUP-3` one gate per step | D, own photos up (`PY1-P05`, `PY1-P10`), the gate (`PY1-P04`) | `SV1-P04` | `SC1-P03` design changes | planner faults, shell and Plants (`WGP1-P03`, `WDM1-P02`), capture command | pictures the Server has (`AN1-P03`), sync writes, capture command | |
| **Day 2** | `SUP-4` the driver without a supervisor; `SUP-5` reviewer agent and evidence store | planner faults, plant facts, wizard and list, unreadable screens (F, E, L, M), capture command | V2 opens: pictures and care facts (`SV1-P05`) | V2 contract (`SC1-P05`), catalogue (`SCGP1-P01`) | `WD1-B05.2`, `WDM1-B36`; V2 opens (`WD1-P04`) | look batches, release proof; V2 opens (`AN1-P05`) | |
| **Day 3** | `SUP-6` what no gate sees, the nightly; `SUP-7` the move script and its rehearsal | the V1 rows, then walkthroughs and captures | members, tasks by push | contract wave, page contracts of the planner | tasks, facts, bulk work; planner registry | edit a plant, reminders | release chain when its lines are met |
| **Day 4** | `SUP-8` the flip (three hours, every lane idle) | release rows; V2 (`PY1-P12`), planner registry | planner 2 | the 300-plant file, 150 drawings | pictures and facts on the web | pictures and facts on the phone | |
| **After** | | planner 2 slices B to J | | | planner 2 slices B to J | tasks, labels, the plan map | |

The end date of V1 is set by the PyApp lane (about 40 steps to its release batch). Planner 2 is the long pole of
V2: ten slices in four suites, of which A (one catalogue, a tool registry) decides the price of the rest.

## 5. The superproject steps and the Kit step

Each block is the whole prompt of one session. Start it in the folder it names, with the model and effort of its
head line. "Driver stopped" means: `drive.py pause`, wait until `drive.py status` shows no lane with a step, start
the session, afterwards `drive.py run`. The supervisor does that; the session only checks it.

### SUP-1 — adopt the audit; driver safety and the cheap speed-ups

Opus, high. Driver stopped (about three hours). Predecessors: none. Locks: none.

```
Step SUP-1 of the PlantLibrary master runbook. You work in G:\Programmierung\PlantLibrary (the superproject, branch master). CLAUDE.md there binds you. The audit you execute lies in G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/ (read MASTER_RUNBOOK.md sections 0 to 3 and QUICK_WINS.md groups A and J first).

Check first: python scripts/orchestrator/drive.py status shows no lane with a step. If one runs, write that to .tmp/orchestrator/question.md and stop. Never start, pause or answer the driver.

Scope, in this order, one commit each:
1. Adopt the audit. Copy into rework/AUDIT_master-audit_2026-12-24/ (a dated set folder, one line in rework/INDEX.md): PROPOSAL.md, QUICK_WINS.md, STATUS.md, areas/ with raw/ and 03_dispositions.csv, tools/, screens/INDEX.md and the index file and contact sheets of each screens/ subfolder (files named INDEX_* and _sheet*), no other picture. Copy MASTER_RUNBOOK.md to rework/PROMPTS_master-runbook_2026-12-24.md, with its index line. In rework/PROMPTS_continuation-runbook_2026-12-14.md change the ledger only: one line saying that stage C and A-3 are absorbed by the master runbook. In CLAUDE.md, section Workflow, the sentence that names the open program names the new file and its section 9.
2. QUICK_WINS.md orders A-1 to A-4 (the driver sees a deleted or added empty file; a settings file and a hook for driver sessions that refuse destructive cleanups; one git error no longer ends all lanes; a red gate keeps its output). Each order's "Done when" is its acceptance.
3. Orders A-5 to A-8 (a finished step frees its locks before it waits for a gate slot; a step that changed only package files gates light; a question with a recommended first option is answered at once unless it is marked data, money, publish, volume or sign-off; the driver looks after Docker and the nightly).
4. Order J-1: the two open questions go onto rework/REGISTER_open-questions_2026-12-22.md with ids minted after the search of session rule 7, each with the decision of MASTER_RUNBOOK.md section 3 (R-20, R-21) as "taken for review". J-2 is not yours: it is step SUP-2.

Constraints: the driver's and the gate's own tests stay green and each order adds the failing case first. scripts/orchestrator/templates/ keeps the placeholders the driver fills. No suite is touched. Before each commit: python scripts/hygiene/repo_hygiene_check.py check with zero violations and the check that scripts/harness/README.md names for the edit. Byte endings as session rule 6 says.

Done when: the four commits exist; python scripts/orchestrator/drive.py dry-run reads all six queues without an error; your report lists, per order, the test that proves it and what you left out with the reason.

Commit lines: "rework: adopt the master audit of 2026-12-24", "drive: safety (audit A-1 to A-4)", "drive, gate: locks, light gate, recommended answers, health (audit A-5 to A-8)", "rework: two open questions (audit J-1)".
```

### KIT-1 — Repo Hygiene Kit 0.4.0: the date-first name form

Opus, high. The driver may run. Predecessors: none. Shared with the other project: run it once.

```
Step KIT-1 of the PlantLibrary master runbook. You work in G:\Programmierung\Repo_Hygiene_Template_Kit, the Kit's own checkout; its own guide and release procedure bind you. Two projects consume this Kit: change nothing for a consumer that does not opt in.

Read first: G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/03_folders.md finding FO-01 and areas/04_harness.md finding HA-09.

Scope: release 0.4.0 with one new pin key, name-form, with the values type-first (the default: today's <TYPE>_<topic>_<YYYY-MM-DD>.md) and date-first (<YYYY-MM-DD>_<TYPE>_<topic>.md, a set folder likewise). Everything that reads a name follows the pin: the standard pattern, the set-folder pattern, the HANDOVER and FINDING date rule, the scan of PROMPT and PROMPTS files and the prompt-file floor (today both look for names that begin with PROMPT: under date-first they would silently find nothing), the installed rule block in CLAUDE.md and AGENTS.md (it prints the pinned form), the installer's Verify section, the self-test. Add the documented way for a consumer to flip: pin change, renames, the Renamed table, one decision entry.

Constraints: a consumer pinned at 0.3.0 behaves the same after installing 0.4.0 without the key. No consumer repository is touched from here.

Done when: the Kit's own tests cover both forms, including a date-first PROMPTS file with a forbidden line that is found; the release is tagged the way the Kit's guide says; your report names the tag and the files a consumer's installer rewrites.

Commit line: as the Kit's release procedure prescribes, subject "0.4.0: name-form date-first".
```

### SUP-2 — skills from one place

Opus, high. Driver stopped (about two hours; every suite's tree clean). Predecessors: `SUP-1`. Locks: none.

```
Step SUP-2 of the PlantLibrary master runbook (rework/PROMPTS_master-runbook_2026-12-24.md). You work in G:\Programmierung\PlantLibrary on master and, for the mirrored files, in the six suites on main. CLAUDE.md binds you.

Check first: drive.py status shows no lane with a step and git status is clean in all seven repositories; else write the fact to .tmp/orchestrator/question.md and stop.

Read first: rework/AUDIT_master-audit_2026-12-24/areas/02_skills.md (the table "What matters" and the findings it names) and areas/03_folders.md finding FO-04.

Scope:
1. SK-09. The driver starts every suite session with --add-dir <superproject>, so that the superproject's .claude/skills and .claude/agents load there (measured by the reviewer; prove it again with one headless one-turn session per suite that lists its skills). Then the byte-equal copies leave the suites: Workspace first as the trial, the others when its proof is green. scripts/harness/check_harness_parity.py turns round: a suite must not hold a skill or agent the superproject holds; the skills that are a suite's own stay (the Design Kit's four in the three clients, the Server's scratch-gate). Each suite guide's first lines say that a hand-started session uses claude --add-dir .. .
2. SK-07 and FO-04. validate-real-stack, design-adoption and the agent real-stack-validator move by git mv to archive/skills/ of the superproject; the guard and .agents/README.md follow. In PyApp, Dashboard and AndroidApp the byte-equal copies under .agents/skills and .github/skills are removed (verify equality by git blob id first), with .agents and .github added to design/conformance/frozen_runtimes.txt and .github/hooks/impeccable.json removed in the same commit; the frozen .codex files are not edited. One decision entry per repository (ids after the search of session rule 7), citing MASTER_RUNBOOK section 3, R-13.
3. The stale passages, now one edit each: SK-01, SK-02, SK-03, SK-13, SK-16, and the emulator line of QUICK_WINS.md H-7 in android-validation.
4. SK-10 (the two switches in the driver's settings file that cut the unrelated skills from a session's first turn), SK-19 and SK-21 where they are superproject files; what is a suite's product file is left to that suite's queue line PY1-P11.
5. Append SK-14 and the stale methodology path (areas/raw/03_census.md, misfit 8) to handovers/FINDING_design-kit-findings-list_2026-12-04.md: the Design Kit is not patched from here.

Constraints: nothing is deleted except byte-equal copies whose origin stays. Each suite: one commit by explicit path, its hygiene check and design conformance check green, then one superproject commit that moves the six gitlinks. No push.

Done when: a headless session in each suite lists run-batch, plan-batch and real-stack-testing without a copy in that suite; the parity guard fails on a planted copy and passes without; the design conformance check is green in the three clients; your report gives the file counts removed per suite.

Commit lines: per suite "harness: skills come from the superproject (audit SK-09, FO-04)"; superproject "harness: one home for skills; retired skills archived; six gitlinks".
```

### SUP-3 — one gate per step

Opus, high. Driver stopped (about ninety minutes). Predecessors: `SUP-2`. Locks: none.

```
Step SUP-3 of the PlantLibrary master runbook (rework/PROMPTS_master-runbook_2026-12-24.md). You work in G:\Programmierung\PlantLibrary on master. CLAUDE.md binds you. Check first that drive.py status shows no lane with a step; else .tmp/orchestrator/question.md and stop.

Read first: rework/AUDIT_master-audit_2026-12-24/areas/01_process.md findings PR-02, PR-05, PR-07, PR-09 and areas/04_harness.md HA-05.

Scope:
1. PR-02. scripts/gate/gate.py gets --quick: lint, format, hygiene, the design audit, and the tests of the touched modules plus the files the batch's rows name. run-batch section 6 changes: the session runs its rows' validations and the quick gate, commits, ends. The driver runs the one complete gate at that commit and, when it is red, resumes the same session with the gate's output. The driver's prompt templates change with the skill. The independent check stays; the duplicate goes.
2. PR-09. A test that is red in the crowd is run once more alone by the gate itself and reported as "red in the crowd, green alone" (today only one pytest list has that); the count is a field of the gate's record.
3. PR-05, first part. The report of run-batch ends with a block "Findings:" of lines "F-<batch>-<nn> | suite | P0-P3 | one sentence | place"; the driver's result check accepts a report without findings and rejects a malformed line.
4. PR-07 (b). plan-batch: a row whose done-when hangs on a leg that another row owns is not planned as a row; it becomes a line of the owning row's done-when.

Constraints: no check leaves the complete gate. The gate's and the driver's own tests show each change by its failing case first. A batch planned before today still runs: the old wording resolves as CLAUDE.md "Older wording" says; add the one line there.

Done when: on a scratch copy of the PyApp a commit that touches one module passes --quick in a fraction of the complete gate's time and the driver's test shows a red complete gate resuming the session; your report gives both times.

Commit line: "gate, run-batch: one gate per step, quick gate for the session (audit PR-02, PR-09, PR-05, PR-07)".
```

### SUP-4 — the driver without a supervisor

Opus, xhigh. The driver may run while you work; it is stopped for your last commit and restarted after it.
Predecessors: `SUP-3`. Locks: none.

```
Step SUP-4 of the PlantLibrary master runbook (rework/PROMPTS_master-runbook_2026-12-24.md). You work in G:\Programmierung\PlantLibrary on master. CLAUDE.md binds you. Never start, pause or answer the driver; before your last commit check that drive.py status shows no lane with a step, else say so in your report and leave the work uncommitted in the tree.

Read first: rework/AUDIT_master-audit_2026-12-24/areas/01_process.md findings PR-01, PR-04, PR-05, PR-06, PR-07, PR-10, PR-12, PR-13 and areas/04_harness.md HA-24, HA-25.

Scope, all in scripts/orchestrator/ with its README and tests:
1. PR-06. NOW.md at the top of the superproject, rewritten after every step: what runs, what waits for the operator with the command, what was decided for review since the last "drive.py reviewed", last night's reds, lanes silent for 30 minutes. A new top-level file needs its hygiene decision entry.
2. PR-13 and R-1. An operator line never blocks a batch line: it is shown on NOW.md with what it unlocks; a sign-off question ends the step with the row open and a decision file.
3. PR-05, second part. The driver appends a report's findings to <suite>/implementation/FINDINGS.md and, when a page holds five lines or one of P0 or P1, inserts a plan line for them after the running step.
4. PR-01. A shared lock STACK-R beside the exclusive STACK in the queue grammar and the lock files: any number of STACK-R holders together, STACK waits for all and blocks all; a line that needs several locks reserves them in queue order (HA-24) and its waiting is logged. Queue lines change from STACK to STACK-R only where a suite's rows say that its specs use their own garden.
5. A requires cell accepts "<plan id>*": met when every line that plan act added is done (the driver records them when the plan step closes).
6. HA-25. A seventh lane for the superproject: its own QUEUE file, a line kind "task" whose note names a prompt block of a PROMPTS file by its heading, a flag that makes a task run alone (no other lane has a step), its own gate.toml (guards, hygiene, the driver's and the gate's own tests). Then write the lines of SUP-5 to SUP-8 into that queue.
7. PR-07 (c): dry-run warns when a batch's rows require rows of a line that stands later in the same queue. PR-12, our half: a machine-wide slot folder that a gate and the emulator take a slot from; the other project's driver is not yours.

Constraints: every queue file that parses today parses unchanged. The six queues' lines are edited only where point 4 allows it. Each point lands with its failing case in the driver's tests.

Done when: drive.py dry-run shows the seven lanes; a test shows two STACK-R steps running together and a STACK step waiting for both; NOW.md is written by a dry step; your report lists what you left out and why.

Commit line: "drive: NOW.md, operator lines never block, findings page, shared stack lock, plan-star requires, a lane for the superproject (audit PR-01, PR-04 to PR-07, PR-13, HA-24, HA-25)".
```

### SUP-5 — the reviewer agent and the evidence store

Opus, high. The driver may run. Predecessors: `SUP-2`. Locks: none.

```
Step SUP-5 of the PlantLibrary master runbook (rework/PROMPTS_master-runbook_2026-12-24.md). You work in G:\Programmierung\PlantLibrary on master. CLAUDE.md binds you.

Read first: rework/AUDIT_master-audit_2026-12-24/areas/06_gui.md section 7, areas/03_folders.md finding FO-05, areas/02_skills.md finding SK-24, and the contact sheets under screens/.

Scope:
1. An agent .claude/agents/gui-reviewer.md (Opus): it gets a contact sheet, the manifest and the page contract, and returns per picture pass or a finding with place, effect and change, in the fixed line form of the Findings block. It looks at pictures; it does not drive an app.
2. The evidence store (R-12): the driver sets PLANTLIBRARY_EVIDENCE for every session and gate (default G:/Programmierung/_evidence/PlantLibrary, created when missing, outside every repository). run-batch and the capture rules of gui-validation, android-validation and webapp-testing say: a capture set in git is the contact sheet, the manifest with size and SHA-256 of each file, and the verdict; the full files go to the store under <suite>/<row>-<run>/. What is tracked today stays.
3. The nightly renders every page of the three clients with each suite's capture command once that command exists (queue lines PYDM1-P03, WDM1-P03, ADM1-P03) and hands the sheets to the reviewer agent; its findings go the way of every finding.

Constraints: no suite is touched; the suites' capture commands are their own queue lines. No picture of the operator's data is ever taken: the commands use generated or fixture data only, and the skills say so.

Done when: the agent judges the audit's desktop sheet and returns findings in the line form; a dry capture writes sheet and manifest into a scratch repository and the full files into the store; your report shows both.

Commit line: "harness: a GUI reviewer agent; capture sets as sheet and manifest, full files in the evidence store (audit FO-05, SK-24)".
```

### SUP-6 — what no gate sees

Opus, high. The driver may run; restart after. Predecessors: `SUP-4`. Locks: none (the nightly takes its own).

```
Step SUP-6 of the PlantLibrary master runbook (rework/PROMPTS_master-runbook_2026-12-24.md). You work in G:\Programmierung\PlantLibrary on master. CLAUDE.md binds you.

Read first: rework/AUDIT_master-audit_2026-12-24/areas/04_harness.md findings HA-08, HA-16 to HA-19, HA-21 to HA-23 and the table "What the tests do not see"; areas/05_code.md section 3, point 4.

Scope:
1. HA-08. Before the driver pushes a SharedContracts step it runs the contract checks of each consumer against that commit; a nightly check compares the Server's OpenAPI export with SharedContracts' copy.
2. The nightly gains, each as one line of its summary with a baseline: a build from a clean checkout of every suite (HA-17), the AndroidApp's release build (HA-23), the axe check on the Dashboard's mocked pages (HA-21), the superproject's own guards (HA-19), "n design versions behind" per client (HA-18), the count of tests that were red in the crowd and green alone, the count of type errors in the PyApp (HA-16, a number to watch, not a gate).
3. A static guard: test classes named like a class of the product (Fake<Name>, Stub<Name>, _Fake<Name>) are listed; an allowlist names the process boundaries. New ones fail the guard; the present ones are its baseline and each suite's FINDINGS page gets them.

Constraints: nothing here weakens or widens a suite's gate; the nightly reports. No suite's product file is touched.

Done when: one nightly has run with the new lines and its summary lies under .tmp/orchestrator/nightly/; a planted contract change that breaks a consumer stops the push in the driver's test; your report gives the baseline numbers.

Commit line: "nightly, drive: consumers checked before a contract push; clean builds, release build, axe, guards, design lag, fake guard (audit HA-08, HA-16 to HA-23)".
```

### SUP-7 — the move script and its rehearsal

Opus, high. The driver may run (nothing tracked moves). Predecessors: `SUP-1`. Locks: none.

```
Step SUP-7 of the PlantLibrary master runbook (rework/PROMPTS_master-runbook_2026-12-24.md). You work in G:\Programmierung\PlantLibrary on master. CLAUDE.md binds you.

Read first: rework/AUDIT_master-audit_2026-12-24/areas/03_folders.md (all of it), areas/03_dispositions.csv, areas/raw/03_census.md (sections "Moves that code or tools must follow", "Held names", "Where the fixed rules do not fit").

Scope: scripts/layout/restructure.py with its tests, as section 4 of 03_folders.md describes it: verbs plan (the dry run with the mapping table for all seven repositories), apply --repo, verify, index. Its input is the CSV; group lines are expanded from git ls-files; a tracked file that no line covers stops plan with a list (files born after the census get their line by the CSV's rules: rework/AUDIT_master-audit_2026-12-24/ goes to docs/audits/2026-12-24_AUDIT_master-audit/, the runbook to docs/plans/). References are rewritten in live files only; journals, validation records, decision records and history are left and resolve through docs/archive/RENAMED.md. Rows of the CSV that code must follow in a suite (PyApp backend/, Documentation/, GUI/, .docpipeline/, .vscode/) are not applied by the script when the suite's own queue line (PY1-P11) has not run: plan says so.

Then the rehearsal: clone the seven repositories into .tmp/, apply there, run each clone's hygiene check and link check, and write the result with the full mapping table to rework/EVIDENCE_restructure-rehearsal_<date>.md (with its index line).

Constraints: no tracked file of the seven repositories moves in this step. The script never deletes; a remove-copy line is applied only after the blob ids are compared again.

Done when: plan and the rehearsal are green for all seven clones or every red is listed with its cause; the evidence file states how many references are rewritten, how many are left to the table, and which holds need a release.

Commit line: "layout: restructure.py and its rehearsal (audit FO-01 to FO-03, FO-11)".
```

### SUP-8 — the flip: new folders, new names, closed registers, guides

Opus, high. Driver stopped (about three hours; every tree clean). Predecessors: `KIT-1`, `SUP-2`, `SUP-7`; the
PyApp line `PY1-P11` done or its rows left out as `SUP-7` reports. Locks: none.

```
Step SUP-8 of the PlantLibrary master runbook (rework/PROMPTS_master-runbook_2026-12-24.md). You work in G:\Programmierung\PlantLibrary on master and in the six suites on main. CLAUDE.md binds you.

Check first: drive.py status shows no lane with a step; git status is clean in all seven repositories; the rehearsal evidence of SUP-7 is green; the Repo Hygiene Kit has the tag 0.4.0. Else write the fact to .tmp/orchestrator/question.md and stop.

Scope, one repository after the other in this order: Workspace, SharedContracts, Server, Dashboard, AndroidApp, PyApp, superproject.
1. Install Kit 0.4.0 by its installer and set name-form to date-first.
2. restructure.py apply --repo <name>, then verify. The decision entries it needs (the docs/ root, the released holds, the changed roots and exemptions, the name form) get ids after the search of session rule 7 and cite MASTER_RUNBOOK section 3, R-11.
3. In the superproject also: the paths in scripts/orchestrator/ (drive.py, nightly.py), the three guards, the skills that name reviews/ or a moved guide, .agents/README.md; the registers of 03_folders.md finding FO-07 (closed by script, the lines without an owner listed in NOW.md, then archived); the guide texts of areas/02_skills.md row 4 (SK-06, SK-11, SK-12, SK-17, SK-18, SK-22): each guide's layout table is the new tree, and the sentence about history packages becomes "everything under implementation/ is live".
4. One commit per repository, each suite's gate once after its commit (session rule 2: one gate at a time per suite), then the superproject commit that moves the six gitlinks.

Constraints: nothing is deleted. A red hygiene check, link check or gate stops the flip at that repository with the tree as it is and the cause in your report; you do not go on to the next. AGENTS.md and .codex/** are not edited beyond the Kit installer's marker blocks. No push.

Done when: in every repository the hygiene check is green with name-form date-first, verify finds no old name in live text, the gate is green, and drive.py dry-run reads the queues; your report lists per repository the moves, the references rewritten and the decision ids.

Commit lines: per repository "layout: docs/ tree and date-first names (audit FO-01 to FO-03)"; superproject the same and "six gitlinks".
```

## 6. Queue lines by suite

How to use them: add a line to the suite's `implementation/QUEUE.md` at the place given, in a commit of that suite
("queue: <ids> from the master runbook"), while no step of that suite runs. A line is ready when its wave is reached
and its "Queue when" holds. Wave 0 is ready now.

| Wave | Meaning |
|---|---|
| 0 | repairs and V1; no predecessor outside the queues |
| 1 | V2 opens: packages are created, contract and catalogue are planned |
| 2 | the Server and the clients plan against the contract; the planner's registry |
| 3 to 5 | slices that wait for built predecessors |

**Target order of the open lines in each lane** (first to last; a plan act puts its batches where its note says):

- **PyApp:** `PY1-B28` · `PY1-P07` · `PY1-P09` · `PY1-P05` · `PY1-P10` · `PY1-P04` · `PYGP1-P01` · `PY1-P06` ·
  `PY1-P08` · `PYDM1-P02` · `PYDM1-P03` · `PY1-B08` · `PY1-B11` · `PY1-B03` · `PY1-B09` · `PY1-B12` · `PY1-B00` ·
  `PY1-B01` · `PY1-B02` · `PYDM1-B57` · `PYDM1-B58` · `PYDM1-B59` · `PY1-B10` · `PYDM1-P01` · `PYDM1-B29` ·
  `PY1-B05` · `PY1-B10.3` · `PY1-P11` · `PY1-P12` · `PYGP1-P02` · the `PY2` and `PYGP2` lines.
  (`PY1-O01`, `PY1-B10.2` stand anywhere: nothing waits for them.)
- **Server:** `SV1-B19` · `SV1-B20` · `SV1-B21` · `SV1-P04` · `SV1-B00` · `SV1-P05` · `SVGP1-P01` · the `SV2` and
  `SVGP2` lines.
- **SharedContracts:** `SC1-P04` · `SC1-P03` · `SC1-P05` · `SCGP1-P01` · the `SC2` and `SCGP2` lines.
- **Dashboard:** `WD1-B24` · `WD1-B25` · `WD1-P03` · `WGP1-P03` · `WDM1-P02` · `WDM1-P03` · `WD1-B05.2` ·
  `WDM1-B36` · `WD1-P04` · `WGP1-P04` · the `WD2` and `WGP2` lines.
- **AndroidApp:** `ADM1-B23.2` · `AN1-P02` · `AN1-P03` · `ADM1-B46` · `ADM1-P03` · `ADM1-P02` · `AN1-P04` ·
  `AN1-B10` · `AN1-P05` · the `AN2` lines.
- **Workspace:** `SY1-P04` · `SY1-P03` · `SY1-B04` and its legs · `SY1-B07` · `SY1-B05`.

Models: a plan act is Opus at high. Three are not: `SC1-P05` and `SCGP1-P01` are Fable at xhigh (a wrong sync
contract or catalogue format costs every client weeks; the reason stands in the line), and the registry and contract
lines of the planner (`PYGP1-P02`, `WGP1-P04`, `SCGP2-P03`) and `SV1-P05` are Opus at xhigh. The model of a batch is
set by its plan act under session rule 1.

{{LINES}}

## 7. First steps, startable at once

1. **`SUP-1`** now: the driver has been paused since 15:28 and no step runs once `WD1-P02` has closed.
2. **`KIT-1`** beside it (another repository; once for both projects).
3. **Wave 0 lines**, added before the driver is started again. In this order of worth: `PY1-P07` (four P0: a click
   opens or edits the wrong plant), `PY1-P05` (three P0: pictures under a wrong licence, a pull that skips changes,
   backups that cannot be restored), `AN1-P02` (the phone's gate is steady, the emulator on the graphics card),
   `AN1-P03` (the phone shows photos), `SC1-P04`, `SY1-P04`, `PY1-P09`, `SV1-P04`, then the rest of wave 0.
4. `SUP-7` any time after `SUP-1` (it moves nothing).

## 8. What waits for the operator

Nothing here stops a lane. Each line says what it unlocks.

| Act | Unlocks |
|---|---|
| Veto, if you disagree: the decisions marked ◆ in section 3 (`PROPOSAL.md` section 5 has the reasons) | nothing; silence means they stand |
| Listen once with Narrator (`PY1-O01`): the audio leg of `PY-V1-DV-13` and of the planner | release readiness `SY1-B05` |
| Sign off the Dashboard's gate report (`WDM1-B36`) and the AndroidApp's (`ADM1-B23.2`) | release readiness `SY1-B05` |
| GitHub, Dashboard and AndroidApp repositories: the variables and the token their CI needs to read SharedContracts | green remote CI |
| Remove the scratch volumes and images the restore drill of `SV1-B06` left (listed in the Server's `STATE.md`): a volume, so yours | disk space only |
| Say whether the validation run of July used real plants or a real account (`areas/03_folders.md` FO-06: two tracked database folders in the Workspace, not opened by any session) | whether they may stay in the pushed history |
| Put the deny entries into your own `~/.claude/settings.json` (`areas/02_skills.md`, `SK-20`): a session you start by hand has no deny list | safety of hand-started sessions |
| Name a second place for the evidence store if you want a copy (`areas/03_folders.md` FO-05) | nothing |
| The Design Kit's next release from its findings list (the old `O-8`), now with `SK-14` and one stale path | shorter design skills |
| A frost and heat warning on the phone needs a weather service that is sent the garden's place: decide whether you want it (`areas/07_features.md` F4, line 10) | that one feature |
| The budget: at the measured 5 USD a step, the repairs are about 40 steps, the rest of V1 about 30, V2 without planner 2 about 90, planner 2 about 100 | how far the features go |

## 9. Ledger

| Step | What | Status |
|---|---|---|
| `SUP-1` | adopt the audit; driver safety and cheap speed-ups | todo |
| `KIT-1` | Repo Hygiene Kit 0.4.0 | todo |
| `SUP-2` | skills from one place | todo |
| `SUP-3` | one gate per step | todo |
| `SUP-4` | the driver without a supervisor | todo |
| `SUP-5` | reviewer agent, evidence store | todo |
| `SUP-6` | what no gate sees | todo |
| `SUP-7` | the move script and its rehearsal | todo |
| `SUP-8` | the flip | todo |
| Wave 0 lines | section 6 | in the suites' queues: a line's status there is the truth |
| Waves 1 to 5 | section 6 | queued when their condition holds |
| V1 release | `PY1-B05`, `PY1-B10.3`, `AN1-B10`, `SY1-B04`, `SY1-B07`, `SY1-B05` | in the queues |

Already queued from this audit before this file was written: `SV1-P02` (done; `SV1-B19`, `SV1-B20`), `SV1-P03`
(done; `SV1-B21`), `WD1-P02` (done; `WD1-B24`, `WD1-B25`), `WD1-P03`, `WGP1-P03`.
