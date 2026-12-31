# Master runbook — PlantLibrary

Written 2026-12-24 by the lead of the master audit, at superproject `a434a43` (PyApp `fea9084`, Server `41ddad9`,
SharedContracts `7480e95`, Dashboard `5e06b01`, AndroidApp `ece9c0e`, Workspace `7acd725`; the driver paused since
15:28). Why each step exists is in `PROPOSAL.md`, `QUICK_WINS.md` and `areas/01` to `07` beside this file.

## 0. What this is and what it replaces

**Replaced on 2026-12-30** as the open program by `docs/plans/2026-12-30_PROMPTS_master-runbook.md`. Its open step `SUP-8`
and every line of sections 6 and 10 that no queue has are carried there, each with a verdict; a line that stands in a
queue stays there. The decisions of section 3 and the orders of section 10 stay in force where that runbook names no
change. Nothing is started from this file any more; its ledger is closed below.

The order of work for the next days. It **absorbs** stage `C` and act `A-3` of
`docs/archive/2026-12_phase-c-and-process/2026-12-14_PROMPTS_continuation-runbook.md` (everything else there is done) and adds what the audit found:
repairs, a faster driver, one place for skills, the new folders and file names, and the features.

Three kinds of step:

| Kind | Where it runs | Form here | Who starts it |
|---|---|---|---|
| **Queue line** | a suite, through the driver | one line for `implementation/QUEUE.md`, section 6 | whoever supervises adds the line; the driver does the rest |
| **`SUP-n`** | the superproject | a complete prompt block, section 5 | since `SUP-4` the driver, from `implementation/QUEUE.md` of the superproject; before it a hand-started session |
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
| R-22 | The operator's own word, 2026-12-24: the frost and heat warning is built, and a rough place, such as the city, may be sent to a weather service. Never the exact place, never anything about the plants or the person. How: only the Server asks the service, never a phone or a browser; the place is a town picked by the user, kept and sent rounded to 0.1 degree (about 10 km); off until a town is picked; a service without cost and without a key |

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
1. Adopt the audit. Copy into docs/audits/2026-12-24_AUDIT_master-audit/ (a dated set folder, one line in docs/archive/2026-10_master-rework/INDEX.md): PROPOSAL.md, QUICK_WINS.md, STATUS.md, areas/ with raw/ and 03_dispositions.csv, tools/, screens/INDEX.md and the index file and contact sheets of each screens/ subfolder (files named INDEX_* and _sheet*), no other picture. Copy MASTER_RUNBOOK.md to docs/plans/2026-12-24_PROMPTS_master-runbook.md, with its index line. In docs/archive/2026-12_phase-c-and-process/2026-12-14_PROMPTS_continuation-runbook.md change the ledger only: one line saying that stage C and A-3 are absorbed by the master runbook. In CLAUDE.md, section Workflow, the sentence that names the open program names the new file and its section 9.
2. QUICK_WINS.md orders A-1 to A-4 (the driver sees a deleted or added empty file; a settings file and a hook for driver sessions that refuse destructive cleanups; one git error no longer ends all lanes; a red gate keeps its output). Each order's "Done when" is its acceptance.
3. Orders A-5 to A-8 (a finished step frees its locks before it waits for a gate slot; a step that changed only package files gates light; a question with a recommended first option is answered at once unless it is marked data, money, publish, volume or sign-off; the driver looks after Docker and the nightly).
4. Order J-1: the two open questions go onto docs/plans/2026-12-22_REGISTER_open-questions.md with ids minted after the search of session rule 7, each with the decision of MASTER_RUNBOOK.md section 3 (R-20, R-21) as "taken for review". J-2 is not yours: it is step SUP-2.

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
Step SUP-2 of the PlantLibrary master runbook (docs/plans/2026-12-24_PROMPTS_master-runbook.md). You work in G:\Programmierung\PlantLibrary on master and, for the mirrored files, in the six suites on main. CLAUDE.md binds you.

Check first: drive.py status shows no lane with a step and git status is clean in all seven repositories; else write the fact to .tmp/orchestrator/question.md and stop.

Read first: docs/audits/2026-12-24_AUDIT_master-audit/areas/02_skills.md (the table "What matters" and the findings it names) and areas/03_folders.md finding FO-04.

Scope:
1. SK-09. The driver starts every suite session with --add-dir <superproject>, so that the superproject's .claude/skills and .claude/agents load there (measured by the reviewer; prove it again with one headless one-turn session per suite that lists its skills). Then the byte-equal copies leave the suites: Workspace first as the trial, the others when its proof is green. scripts/harness/check_harness_parity.py turns round: a suite must not hold a skill or agent the superproject holds; the skills that are a suite's own stay (the Design Kit's four in the three clients, the Server's scratch-gate). Each suite guide's first lines say that a hand-started session uses claude --add-dir .. .
2. SK-07 and FO-04. validate-real-stack, design-adoption and the agent real-stack-validator move by git mv to docs/archive/skills/ of the superproject; the guard and .agents/README.md follow. In PyApp, Dashboard and AndroidApp the byte-equal copies under .agents/skills and .github/skills are removed (verify equality by git blob id first), with .agents and .github added to design/conformance/frozen_runtimes.txt and .github/hooks/impeccable.json removed in the same commit; the frozen .codex files are not edited. One decision entry per repository (ids after the search of session rule 7), citing MASTER_RUNBOOK section 3, R-13.
3. The stale passages, now one edit each: SK-01, SK-02, SK-03, SK-13, SK-16, and the emulator line of QUICK_WINS.md H-7 in android-validation.
4. SK-10 (the two switches in the driver's settings file that cut the unrelated skills from a session's first turn), SK-19 and SK-21 where they are superproject files; what is a suite's product file is left to that suite's queue line PY1-P11.
5. Append SK-14 and the stale methodology path (areas/raw/03_census.md, misfit 8) to docs/audits/2026-12-04_FINDING_design-kit-findings-list.md: the Design Kit is not patched from here.

Constraints: nothing is deleted except byte-equal copies whose origin stays. Each suite: one commit by explicit path, its hygiene check and design conformance check green, then one superproject commit that moves the six gitlinks. No push.

Done when: a headless session in each suite lists run-batch, plan-batch and real-stack-testing without a copy in that suite; the parity guard fails on a planted copy and passes without; the design conformance check is green in the three clients; your report gives the file counts removed per suite.

Commit lines: per suite "harness: skills come from the superproject (audit SK-09, FO-04)"; superproject "harness: one home for skills; retired skills archived; six gitlinks".
```

### SUP-3 — one gate per step

Opus, high. Driver stopped (about ninety minutes). Predecessors: `SUP-2`. Locks: none.

```
Step SUP-3 of the PlantLibrary master runbook (docs/plans/2026-12-24_PROMPTS_master-runbook.md). You work in G:\Programmierung\PlantLibrary on master. CLAUDE.md binds you. Check first that drive.py status shows no lane with a step; else .tmp/orchestrator/question.md and stop.

Read first: docs/audits/2026-12-24_AUDIT_master-audit/areas/01_process.md findings PR-02, PR-05, PR-07, PR-09 and areas/04_harness.md HA-05.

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
Step SUP-4 of the PlantLibrary master runbook (docs/plans/2026-12-24_PROMPTS_master-runbook.md). You work in G:\Programmierung\PlantLibrary on master. CLAUDE.md binds you. Never start, pause or answer the driver; before your last commit check that drive.py status shows no lane with a step, else say so in your report and leave the work uncommitted in the tree.

Read first: docs/audits/2026-12-24_AUDIT_master-audit/areas/01_process.md findings PR-01, PR-04, PR-05, PR-06, PR-07, PR-10, PR-12, PR-13 and areas/04_harness.md HA-24, HA-25.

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
Step SUP-5 of the PlantLibrary master runbook (docs/plans/2026-12-24_PROMPTS_master-runbook.md). You work in G:\Programmierung\PlantLibrary on master. CLAUDE.md binds you.

Read first: docs/audits/2026-12-24_AUDIT_master-audit/areas/06_gui.md section 7, areas/03_folders.md finding FO-05, areas/02_skills.md finding SK-24, and the contact sheets under screens/.

Scope:
1. An agent .claude/agents/gui-reviewer.md (Opus): it gets a contact sheet, the manifest and the page contract, and returns per picture pass or a finding with place, effect and change, in the fixed line form of the Findings block. It looks at pictures; it does not drive an app.
2. The evidence store (R-12): the driver sets PLANTLIBRARY_EVIDENCE for every session and gate (default G:/Programmierung/_evidence/PlantLibrary, created when missing, outside every repository). run-batch and the capture rules of gui-validation, android-validation and webapp-testing say: a capture set in git is the contact sheet, the manifest with size and SHA-256 of each file, and the verdict; the full files go to the store under <suite>/<row>-<run>/. What is tracked today stays.
3. The nightly renders every page of the three clients with each suite's capture command once that command exists (queue lines PYDM1-P03, WDM1-P03, ADM1-P03) and hands the sheets to the reviewer agent; its findings go the way of every finding.

Constraints: no suite is touched; the suites' capture commands are their own queue lines. No picture of the operator's data is ever taken: the commands use generated or fixture data only, and the skills say so.

Done when: the agent judges the audit's desktop sheet and returns findings in the line form; a dry capture writes sheet and manifest into a scratch repository and the full files into the store; your report shows both.

Commit line: "harness: a GUI reviewer agent; capture sets as sheet and manifest, full files in the evidence store (audit FO-05, SK-24)".
```

### SUP-6 — what no gate sees

Opus, high. A line of the superproject's queue; restart the driver after it. Predecessors: `SUP-4`, `SUP-5` (both edit
`nightly.py`). Locks: none (the nightly takes its own).

```
Step SUP-6 of the PlantLibrary master runbook (docs/plans/2026-12-24_PROMPTS_master-runbook.md). You work in G:\Programmierung\PlantLibrary on master. CLAUDE.md binds you.

Read first: docs/audits/2026-12-24_AUDIT_master-audit/areas/04_harness.md findings HA-08, HA-16 to HA-19, HA-21 to HA-23 and the table "What the tests do not see"; areas/05_code.md section 3, point 4.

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
Step SUP-7 of the PlantLibrary master runbook (docs/plans/2026-12-24_PROMPTS_master-runbook.md). You work in G:\Programmierung\PlantLibrary on master. CLAUDE.md binds you.

Read first: docs/audits/2026-12-24_AUDIT_master-audit/areas/03_folders.md (all of it), areas/03_dispositions.csv, areas/raw/03_census.md (sections "Moves that code or tools must follow", "Held names", "Where the fixed rules do not fit").

Scope: scripts/layout/restructure.py with its tests, as section 4 of 03_folders.md describes it: verbs plan (the dry run with the mapping table for all seven repositories), apply --repo, verify, index. Its input is the CSV; group lines are expanded from git ls-files; a tracked file that no line covers stops plan with a list (files born after the census get their line by the CSV's rules: docs/audits/2026-12-24_AUDIT_master-audit/ goes to docs/audits/2026-12-24_AUDIT_master-audit/, the runbook to docs/plans/). References are rewritten in live files only; journals, validation records, decision records and history are left and resolve through docs/archive/RENAMED.md. Rows of the CSV that code must follow in a suite (PyApp backend/, Documentation/, GUI/, .docpipeline/, .vscode/) are not applied by the script when the suite's own queue line (PY1-P11) has not run: plan says so.

Then the rehearsal: clone the seven repositories into .tmp/, apply there, run each clone's hygiene check and link check, and write the result with the full mapping table to docs/evidence/<date>_EVIDENCE_restructure-rehearsal.md (with its index line).

Constraints: no tracked file of the seven repositories moves in this step. The script never deletes; a remove-copy line is applied only after the blob ids are compared again.

Done when: plan and the rehearsal are green for all seven clones or every red is listed with its cause; the evidence file states how many references are rewritten, how many are left to the table, and which holds need a release.

Commit line: "layout: restructure.py and its rehearsal (audit FO-01 to FO-03, FO-11)".
```

### SUP-8 — the flip: new folders, new names, closed registers, guides

Opus, high. A line of the superproject's queue with the lock `ALONE`: the driver starts it when no other lane has a step and
starts none beside it (about three hours; every tree clean); restart the driver after it. Predecessors: `KIT-1`, `SUP-2`,
`SUP-5`, `SUP-6`, `SUP-7`; the PyApp's `PY1-P11` and every line it wrote. The block was amended at `SUP-4` with the hand list
of the rehearsal.

```
Step SUP-8 of the PlantLibrary master runbook (docs/plans/2026-12-24_PROMPTS_master-runbook.md). You work in G:\Programmierung\PlantLibrary on master and in the six suites on main. CLAUDE.md binds you.

Check first: drive.py status shows no lane with a step but this one; git status is clean in all seven repositories; every red of the rehearsal evidence of SUP-7 has its cause there; the Repo Hygiene Kit has the tag v0.4.0; PY1-P11 and every line it wrote are done. Else write the fact to .tmp/orchestrator/question.md and stop.

Read first: docs/evidence/2026-12-24_EVIDENCE_restructure-rehearsal.md, sections 3 to 6. Files have been born since: run plan again, and give each file that no line covers its rule before the first apply; implementation/FINDINGS.md (SUP-4, in every repository) is such a file and stays where it is, as implementation/QUEUE.md does.

Scope, one repository after the other in this order: Workspace, SharedContracts, Server, Dashboard, AndroidApp, PyApp, superproject.
1. Install Kit 0.4.0 and commit that first, by itself: install.py --target <repo>, then the same with --force. The name form has no pin key in 0.4.0: it is a column of the pin's roots table, and apply writes it as date-first.
2. restructure.py apply --repo <name> --entry-id <D-id>, then verify. The decision entries it needs (the docs/ root, the released holds, the changed roots and exemptions, the name form) get ids after the search of session rule 7 and cite MASTER_RUNBOOK section 3, R-11. A root that ends hands its Renamed table to the root that takes its files: every old name still resolves after it. apply never commits; on a red it leaves the tree staged.
3. By hand, in the same commit, what the rehearsal's section 5 lists and no script does. Line numbers are those of its day: find the text.
   - Server: tests/stack/helpers.py builds docs/guide/local_android_test_environment.md from pieces, now docs/guide/, and no static check sees it; scripts/seed_garden_plan_bound.py has a line that the longer path makes too long; scripts/orchestrator/nightly.py of the superproject reads the same document (USER_DOC).
   - PyApp: docs joins the root list of tests/test_repo_hygiene.py, with the decision entry that the test asks for.
   - Dashboard: implementation/System_V1_Implementation/CONTEXT_INDEX.md names the superproject's old rework folder; e2e/validation-smoke.spec.ts writes its evidence into the MVP package, which is archived by then.
   - Workspace: System_Design_Architecture leaves the live list of scripts/gate_packages.py; the sentence "The first active package is" of implementation/README.md goes; its list of known link breaks grows by the moves, each line with its cause.
   - The old name form as rule text, 13 places: each suite's CLAUDE.md, the superproject's, the README.md of Design_Migration_V1 in the PyApp (two), the Dashboard and the AndroidApp, and the Dashboard's Design_Migration_V1/CONTEXT_INDEX.md; the block of KIT-1 in this runbook quotes it and stays.
   - The layout table of every guide is the new tree; in the superproject's also the lines on the old roots.
4. In the superproject also: the paths in scripts/orchestrator/ (drive.py, nightly.py), in scripts/gate.toml and in the notes of implementation/QUEUE.md; the three guards: the live and the frozen package lists of check_batch_packages.py (System_Design_Architecture is archived), the folder names of check_package_newlines.py, which does not notice one that is gone, the list of retired skills of check_harness_parity.py; the skills that name docs/audits/ or a moved guide; .agents/README.md; the registers of 03_folders.md finding FO-07: closed by script, a line without an owner goes into the Findings: block of your report, which brings it onto the FINDINGS page of its suite (NOW.md is the driver's and takes no text), then archived; the guide texts of areas/02_skills.md row 4 (SK-06, SK-11, SK-12, SK-17, SK-18, SK-22), in which the sentence about history packages becomes "everything under implementation/ is live".
5. Per repository the Kit's commit and one commit for the rest, each suite's gate once after it (session rule 2: one gate at a time per suite), then the superproject commit that moves the six gitlinks. The driver runs every gate once more when you have ended, and then pushes.

Constraints: nothing is deleted. A red hygiene check, link check or gate stops the flip at that repository with the tree as it is and the cause in your report; you do not go on to the next. AGENTS.md and .codex/** are not edited beyond the Kit installer's marker blocks. No push.

Done when: in every repository the hygiene check is green with name-form date-first, verify finds no old name in live text and every old name in a Renamed table of a root that is still there, the gate is green, and drive.py dry-run reads the seven queues; your report lists per repository the moves, the references rewritten and the decision ids.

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

### PyApp

- **`PY1-P07`** (wave 0).

  ```
  | todo | PY1-P07 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group K (K-1 to K-6; source areas/raw/05_code_pyapp_gui.md PG-01 to PG-05, PG-14, PG-16, PG-29): one batch "a click reaches the right record", risk H, placed first of all open PyApp lines; every row is proved on the real MainWindow over a temp library whose profile and instance ids differ. |
  ```
- **`PY1-P05`** (wave 0).

  ```
  | todo | PY1-P05 | plan | opus | high | - | PY1-B28 | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group D (D-1 to D-7; sources areas/raw/05_code_pyapp_core.md PY-01, PY-02, PY-03, PY-11, PY-12, PY-14 and areas/01_unowned_findings.md F-GP3-1, U-PY-01, U-PY-09, F-GP3-4): two batches, first "pictures, backup, triggers" with D-1, D-3, D-5, D-6, then "pull and views tell the truth" with D-2, D-4, D-7; risk H; every row's test runs the real service over a temp library; place both lines before PY1-B08. |
  ```
- **`PY1-P04`** (wave 0).

  ```
  | todo | PY1-P04 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group C: one batch "the gate sees the start and stops proving isolation one test at a time" with rows C-1 and C-2; risk M; place its line next. |
  ```
- **`PYGP1-P01`** (wave 0).

  ```
  | todo | PYGP1-P01 | plan | opus | high | - | - | Amend Garden_Planner_V1 from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group F rows F-1 to F-5 (source areas/raw/05_code_garden_planner.md GP-01 to GP-03, GP-05, GP-07, GP-08, GP-10): one batch "the plan does what the hand did"; each row with an offscreen test over the real view and a temp library; risk M. |
  ```
- **`PY1-P06`** (wave 0).

  ```
  | todo | PY1-P06 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group E (E-1 to E-7; sources areas/raw/05_code_pyapp_core.md PY-05 to PY-10, PY-15, PY-18): two batches, "licences, keys, search" with E-1, E-2, E-5, E-7 and "providers answer for the right plant" with E-3, E-4, E-6; provider tests use recorded real responses, not invented payloads; E-1 before row PY-V1-OPS-01; risk M. |
  ```
- **`PY1-P08`** (wave 0).

  ```
  | todo | PY1-P08 | plan | opus | high | - | PY1-P07 | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group L (L-1 to L-7; source areas/raw/05_code_pyapp_gui.md PG-06 to PG-08, PG-10 to PG-13, PG-15, PG-17 to PG-19, PG-23): two batches, "the wizard keeps what was typed" with L-1 and "list, sync words, settings" with L-2 to L-7; L-6 is built together with D-4 of group D (one refresh signal); risk M. |
  ```
- **`PYDM1-P02`** (wave 0).

  ```
  | todo | PYDM1-P02 | plan | opus | high | - | - | Amend Design_Migration_V1 from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group M (M-1 to M-6; sources screens/desktop/INDEX_desktop.md GUI-D-01 to GUI-D-07, GUI-D-11, GUI-D-26 and areas/raw/05_code_pyapp_gui.md PG-09 and areas/01_unowned_findings.md U-PY-03, U-PY-04, U-PY-13, U-PY-14): one or two batches placed before PYDM1-B57 and PY1-B10, so that their captures show repaired screens; each row closes with an offscreen capture at 1600x1000 and 1280x800 in both themes; risk M. |
  ```
- **`PYDM1-P03`** (wave 0).

  ```
  | todo | PYDM1-P03 | plan | opus | high | - | - | Amend Design_Migration_V1: one batch that makes the capture of every page one command. Take the scripts of the master audit (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/tools/desktop_capture/: a generated library, the real MainWindow offscreen, 199 pictures in both themes at two sizes within minutes, no screen and no lock) into scripts/capture/, driven by a manifest of pages and states. A run writes a contact sheet, a manifest with hashes and, into the folder that the environment variable PLANTLIBRARY_EVIDENCE names, the full pictures (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/03_folders.md FO-05). The capture rows of PYDM1-B57 to PYDM1-B59 and of PY1-B10 that only need a picture then name this command; a row that needs a real window stays as it is. Placed before PYDM1-B57. Risk M. |
  ```
- **`PY1-P09`** (wave 0).

  ```
  | todo | PY1-P09 | plan | opus | high | - | - | Amend System_V1_Implementation and Design_Migration_V1 as decided in G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/MASTER_RUNBOOK.md section 3 (R-1 to R-4 and R-20, taken under the operator's standing order to choose the recommended option: record each as a decision file marked for review and do not ask again). (1) No act of the operator gates a batch: the audio leg of PY-V1-DV-13 becomes its own row, owned by line PY1-O01; PY1-B10.2, PYDM1-B29 and PY1-B05 no longer require it; the Workspace's release readiness names it. (2) PY-DM-RTL-09 is proved on a generated library of the size of a real one; the operator's own library is never read and the row no longer waits for a copy. (3) PY-V1-DV-15 is closed: no Conductor instance is bound and none is planned. (4) The capture and walkthrough batches PYDM1-B57 to PYDM1-B59, PY1-B00 and PY1-B10 require the repair batches planned by PY1-P07, PY1-P05, PY1-P08 and PYDM1-P02, so that no picture is taken of a screen about to change. (5) The release rows get validations that are commands and PySide6 gets an upper bound (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/01_unowned_findings.md U-PY-33, U-PY-34). (6) Re-enrich names at its button that plant text goes to an AI service when AI gap fill is on, and asks once per library; off by default as today (R-20). Risk M. |
  ```
- **`PY1-P10`** (wave 0).

  ```
  | todo | PY1-P10 | plan | opus | high | - | PY1-P05 | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F1 slice F1-S1: the desktop uploads the user's own photos of a garden plant to the Server (intent, upload, complete; a queue that survives a restart; files named by id as D-1 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md makes them) and shows the photos taken on the phone; no contract change. This reverses decision Q-C2-833 (a) for the user's own photos only (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/MASTER_RUNBOOK.md section 3, R-5): write the decision file, marked for review, and do not ask again. One batch after the batches of PY1-P05. Proof on the seeded stack with a real JPEG: taken on the desktop, read back through the API. Risk H. |
  ```
- **`PY1-P11`** (wave 1).

  ```
  | todo | PY1-P11 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/03_folders.md FO-08 and FO-09 and G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/04_harness.md HA-20: one batch that retires what the app no longer uses, by git mv into docs/archive/ with nothing deleted: backend/ with Dockerfile, docker-compose.yml and the one test that imports it; Documentation/; GUI/ except the two files the guide binds, which go to docs/guide/gui/; .docpipeline/ with run_docs_pipeline.sh; .vscode/DRIVER_*.ps1; scripts/harness/ except reclaim_scratch.py. The package list of pyproject.toml, the allowlist test, the guide and the hygiene declarations follow in the same commit. .claude/settings.local.json and .vscode/ leave the index and stay on disk. Placed after PY1-B05. Risk M. |
  ```
- **`PY1-P12`** (wave 1).

  ```
  | todo | PY1-P12 | plan | opus | high | - | PY1-P06, SY1-P04 | Create the package implementation/System_V2_Implementation with the prefix PY2 (scripts/gate.toml [records], the hygiene roots, SCOPE.md with the standing invariants of the V1 package); the package argument of this line is only its carrier. Its scope is the PyApp's share of the V2 program that Workspace line SY1-P04 writes down. First batches: slice F2-S1 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md (quality that tells the truth: unknown counts as missing, verified is per field, plausibility limits, the newest record of a provider wins, a refresh goes past the cache; sources G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_pyapp_core.md PY-17, PY-19, PY-20). Their lines stand after the V1 lines. Risk M. |
  ```
- **`PYGP1-P02`** (wave 2).

  ```
  | todo | PYGP1-P02 | plan | opus | xhigh | - | PYGP1-P01, SCGP1-P01 | Create the package implementation/Garden_Planner_V2 with the prefix PYGP2 (scripts/gate.toml [records], the hygiene roots, SCOPE.md with the standing invariants of the V1 package); the package argument of this line is only its carrier. Plan slice GP2-A of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 for the desktop in two batches: a tool registry (one module per tool with press, move, release, preview, finish, options; today a tool touches about ten files in two classes of 2,000 lines; source G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_garden_planner.md GP-30) and the object catalogue read from the one source that SharedContracts line SCGP1-P01 plans (GP-17, GP-18; tests check rules, never a count). Nothing a user sees changes: the 46 shared geometry cases, the recorded walkthroughs and the recorded run with 2,000 plants are the net and each row names them. The second batch requires the SharedContracts batch. Risk H. |
  ```
- **`PY2-P01`** (wave 3). Queue when: the batches of SC2-P01 are built (the regenerated client exists).

  ```
  | todo | PY2-P01 | plan | opus | high | - | PY1-P12, SC2-P01 | Plan into System_V2_Implementation the desktop's share of slices F1-S4 and F2-S2 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md: the reference pictures a user chose go up with author, licence and source through the regenerated client; care facts are pushed with their source and the confirmed flag; a correction made on another device arrives and wins over every provider from then on. Proof on the seeded stack: corrected on one client, read on the other with its source. Risk H. |
  ```
- **`PY2-P02`** (wave 3). Queue when: the batches of PY1-P12 are built.

  ```
  | todo | PY2-P02 | plan | opus | high | - | PY1-P12 | Plan into System_V2_Implementation slice F2-S5 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md: Permapeople as a provider with its key in Settings and its data kept as a separate layer that can be dropped (share-alike), Trefle read at the right level, provider tests on recorded real responses, one small live contract check for the nightly. Risk M. |
  ```
- **`PY2-P03`** (wave 4). Queue when: V1 is tagged in this suite.

  ```
  | todo | PY2-P03 | plan | opus | high | - | PY1-P12 | Plan into System_V2_Implementation the findings of priority P2 that no row owns: G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_pyapp_core.md, G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_pyapp_gui.md, G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/screens/desktop/INDEX_desktop.md and the PyApp lines of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/01_unowned_findings.md; grouped by module, at most six rows a batch; a finding that a done row already repaired is struck with its commit. The label sheet of slice F4-S2 is planned by PY2-P20. Risk M. |
  ```
- **`PYGP2-P01`** (wave 3). Queue when: slice GP2-A is built in this suite (the batches of PYGP1-P02).

  ```
  | todo | PYGP2-P01 | plan | opus | high | - | PYGP1-P02, SCGP2-P01 | Plan into Garden_Planner_V2 slice GP2-B of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 for the desktop: the canvas fills the window and the panels fold away; tools with icon, name and key; a palette that shows the drawings, with search, favourites and used lately; names on plants; inspector fields for everything drawn (line width, kind, text, height); layers with a lock (snapping with guides is built by PYGP2-P20); a list that does not cut its names (sources G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_garden_planner.md GP-11 to GP-15, GP-19, GP-20, GP-26, GP-28). The page contract of SCGP2-P01 comes first. Every row closes with the capture set of the planner in both themes at three window sizes, judged by the GUI reviewer agent against the page contract. Risk M. |
  ```
- **`PYGP2-P02`** (wave 4). Queue when: slice GP2-B is built in this suite.

  ```
  | todo | PYGP2-P02 | plan | opus | high | - | PYGP2-P01, SCGP2-P02 | Plan into Garden_Planner_V2 slices GP2-C and GP2-D of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 for the desktop: the four scaling modes (stretch, tile, nine-slice, radial) so that the 150 objects of SCGP2-P02 draw at any typed size; plants in rows, a grid or fill this bed with the species' spacing, the count, a warning when two plants are too close, make this drawn tree a plant; the rules run the shared vectors. The recorded run with 2,000 plants is repeated. Every row closes with the capture set of the planner in both themes at three window sizes, judged by the GUI reviewer agent against the page contract. Risk M. |
  ```
- **`PYGP2-P03`** (wave 4). Queue when: slice GP2-B is built in this suite.

  ```
  | todo | PYGP2-P03 | plan | opus | high | - | PYGP2-P01 | Plan into Garden_Planner_V2 slice GP2-E of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 for the desktop: print to a scale on A4 and A3 with legend, north arrow and scale bar; PDF, PNG, SVG; the plant list (species, amount, bed), the shopping list (planned and not yet planted) and the parts list (fence metres, paving square metres, soil litres) as CSV. Proof: a printed page measured against its scale by script. Risk L. |
  ```
- **`PYGP2-P04`** (wave 5). Queue when: the batches of SVGP2-P01 are built.

  ```
  | todo | PYGP2-P04 | plan | opus | high | - | PYGP2-P01, SCGP2-P03, SVGP2-P01 | Plan into Garden_Planner_V2 slices GP2-F and GP2-G of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 for the desktop, against the contract of SCGP2-P03 and the Server's SVGP2-P01: a photo, site plan or map picture as the background, set to scale by two points and their distance, faded and locked; curved edges; group; dimension lines that stay (align and distribute are built by PYGP2-P20); a picture as an own object through the same media route, and the SVG import that only converts (slice OB-6 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 2: own objects). Every row closes with the capture set of the planner in both themes at three window sizes, judged by the GUI reviewer agent against the page contract. Risk M. |
  ```
- **`PYGP2-P05`** (wave 5). Queue when: the plant file of SC2-P02 is reviewed and the vectors of SCGP2-P03 are built.

  ```
  | todo | PYGP2-P05 | plan | opus | high | - | PYGP2-P02, SCGP2-P03, SC2-P02 | Plan into Garden_Planner_V2 slices GP2-H and GP2-I of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 for the desktop: a year slider (each plant at its size in that year, from planting date and years to maturity) and a month slider (what blooms in its colour, what is harvested, which bed is free), fed by the reviewed plant file of SC2-P02; sun and shade for a date and hour and as hours of sun per spot, from the heights of trees, buildings, fences and hedges, the plan's north and the garden's latitude, with the shared vectors of SCGP2-P03; a plant that needs full sun in a spot with three hours is marked. Risk M. |
  ```
- **`PYGP2-P06`** (wave 5). Queue when: the batches of SVGP2-P01 are built.

  ```
  | todo | PYGP2-P06 | plan | opus | high | - | PYGP2-P04, SVGP2-P01 | Plan into Garden_Planner_V2 slice GP2-J of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 for the desktop: several plans for one garden (as it is, spring 2027), copy a plan, an example garden to start from; the second plan syncs like the first. Proof on the seeded stack with two clients. Risk M. |
  ```

### Server

- **`SV1-P04`** (wave 0).

  ```
  | todo | SV1-P04 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_server_contracts.md: (1) a test that validates every pull payload against the pinned SharedContracts schemas (SC-01, together with SharedContracts line SC1-P04) and the contract version reported from the pin (SC-04); (2) the production baseline can serve photos and check a Keycloak login (SV-09); (3) slice F6-S1 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md: the household Caddy serves the Dashboard's build on the API's host with a content security policy (WD-10), and the setup guide says that the phone needs HTTPS and how to get a trusted certificate at home (AN-07; G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/MASTER_RUNBOOK.md section 3, R-9: the app stays strict, do not ask again); (4) scripts/harness/ goes to docs/archive/ by git mv except reclaim_scratch.py (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/04_harness.md HA-20). Placed after SV1-B20. Risk M. |
  ```
- **`SV1-P05`** (wave 2).

  ```
  | todo | SV1-P05 | plan | opus | xhigh | - | SC1-P05 | Create the package implementation/System_V2_Implementation with the prefix SV2 (scripts/gate.toml [records], the hygiene roots, SCOPE.md with the standing invariants of the V1 package); the package argument of this line is only its carrier. Plan the Server's share of slices F1-S3, F1-S7 and F2-S2 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md against the contract of SharedContracts line SC1-P05: reference pictures of a species copied into the object store with author, licence and source (stored unasked only when CC0, public domain, CC BY or CC BY-SA; the licence is parsed per picture and never trusted from a filter); thumbnails in three widths made by the worker; routes to list a plant's photos, attach a reference picture, download for a profile shared with the garden, delete, choose the preview (SV-01, SV-11); signed addresses on the public base address; care facts writable with source and confirmed flag (SV-03); the upload takes organ with the word label that SC2-P20 announces; a seed with six real CC0 photos and their credit. Every row's proof meets PostgreSQL and a real object store. Risk H. |
  ```
- **`SVGP1-P01`** (wave 2).

  ```
  | todo | SVGP1-P01 | plan | opus | high | - | SCGP1-P01 | Create the package implementation/Garden_Planner_V2 with the prefix SVGP2 (scripts/gate.toml [records], the hygiene roots, SCOPE.md with the standing invariants of the V1 package); the package argument of this line is only its carrier. Plan the Server's share of slice GP2-A of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3: element kinds are checked against the catalogue of SharedContracts line SCGP1-P01 instead of lists in code, and the Server's limits run the shared vectors. Nothing a user sees changes. Risk M. |
  ```
- **`SV2-P01`** (wave 3). Queue when: the batches of SV1-P05 are built.

  ```
  | todo | SV2-P01 | plan | opus | high | - | SV1-P05 | Plan into System_V2_Implementation what phone and web need next (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F5-S5, F4-S4, F4-S6; source G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_server_contracts.md SV-08): a care task created by push. The members of a garden, the user on the first valid token and the harvest with its amount are planned by SV2-P21 and SV2-P20. Risk H. |
  ```
- **`SV2-P02`** (wave 4). Queue when: V1 is tagged in this suite.

  ```
  | todo | SV2-P02 | plan | opus | high | - | SV1-P05 | Plan into System_V2_Implementation the findings of priority P2 that no row owns (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_server_contracts.md and the Server lines of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/01_unowned_findings.md), at most six rows a batch; a finding that a done row already repaired is struck with its commit; SV-22 as one upkeep batch. Risk M. |
  ```
- **`SV2-P03`** (wave 3). Queue when: `SC2-P04` and `SV1-P05` are done.

  ```
  | todo | SV2-P03 | plan | opus | high | - | SV1-P05, SC2-P04 | Plan into System_V2_Implementation the Server's share of the frost and heat warning (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F4, line 10; decision R-22 of docs/plans/2026-12-24_PROMPTS_master-runbook.md in the superproject; contract SC2-P04): the garden's place and thresholds; a job that asks the chosen weather service once per place and a few times a day, keeps the answer, respects the request limit and shows an old forecast with its time when the service is silent; the rule that turns a forecast into warnings and names the outdoor plants concerned, by their hardiness where it is known; removing the place deletes it and its forecasts. A test shows that a request carries the rounded place and nothing else. The service is a process boundary: recorded answers in tests, one real request as evidence with a made-up garden in a large town. Risk H. |
  ```
- **`SVGP2-P01`** (wave 4).

  ```
  | todo | SVGP2-P01 | plan | opus | high | - | SVGP1-P01, SCGP2-P03 | Plan into Garden_Planner_V2 the Server's share of slices GP2-F, GP2-G and GP2-J of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 against SharedContracts line SCGP2-P03: a background picture of a plan through the media routes; props, curved vertices, groups and dimension lines on a shape; several plans for one garden with one primary, and their sync. Risk H. |
  ```

### SharedContracts

- **`SC1-P03`** (wave 0).

  ```
  | todo | SC1-P03 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/06_gui.md section 5 (five design contract changes: picture slot, badge icons, the meaning of plants, compact density, empty-state drawings): one design step with its gallery pages; then one re-pin line per client. Risk M. |
  ```
- **`SC1-P04`** (wave 0).

  ```
  | todo | SC1-P04 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_server_contracts.md SC-01 to SC-03: the entity schemas describe what the Server sends (seven of seven pull payload types fail their schema today; decide per field, mostly the schema is wrong); the media contract names the real routes and the served fields; the untrue statements of SC-03 go and the pull answer gets has_more; a check validates recorded Server payloads against the schemas so that the two cannot part again (the Server's half is Server line SV1-P04). One or two batches. Risk M. |
  ```
- **`SC1-P05`** (wave 1).

  ```
  | todo | SC1-P05 | plan | fable | xhigh | - | SC1-P04, SY1-P04 | Create the package implementation/System_V2_Implementation with the prefix SC2 (scripts/gate.toml [records], the hygiene roots, SCOPE.md with the standing invariants of the V1 package); the package argument of this line is only its carrier. Plan the contract of slices F1-S2 and F2-S2 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md: plant_image with taken_at, caption, title, author, author_url, source_page_url, license_id, license_url, kind, organ and is_preview, and the date of the shot in the pull payload; a profile's care facts writable and synced, each with its source and a confirmed flag, a correction being a change like any other; examples and schema checks for both. The product decisions behind it are recorded by Workspace line SY1-P04 (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/MASTER_RUNBOOK.md section 3, R-5 to R-7): cite them and do not ask again. Fable, because a wrong sync contract costs three clients weeks. Risk H. |
  ```
- **`SCGP1-P01`** (wave 1).

  ```
  | todo | SCGP1-P01 | plan | fable | xhigh | - | SY1-P04 | Create the package implementation/Garden_Planner_V2 with the prefix SCGP2 (scripts/gate.toml [records], the hygiene roots, SCOPE.md with the standing invariants of the V1 package); the package argument of this line is only its carrier. Plan slice GP2-A of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3: sync-contracts/plan_elements.json becomes the one source of the object catalogue (id, name, other names, category, default, smallest and largest size, ratio lock, layer, a scaling mode of stretch, tile, nine-slice or radial, optional properties); the manifest, the gallery fixture and the element sheet are generated from it; surface and line kinds become entries; the catalogue ships as its own versioned bundle apart from the design version (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/MASTER_RUNBOOK.md section 3, R-8, recorded by SY1-P04); the rules that both clients and the Server implement become shared vectors (resize of a rotated shape, overlap, re-homing, the Server's limits). The prefix u- of an object id is reserved for objects made by users and the bundle's check holds that; each client's catalogue lookup is one function with two sources, the bundle and the garden's own objects, the second empty for now; the drawing vocabulary (the primitives and the eleven paint roles) is a schema of the bundle (G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading What must be added to SC1-P05 and SCGP1-P01). Nothing a user sees changes. Fable, because this format sets the price of every later planner slice in four suites. Risk H. |
  ```
- **`SC2-P01`** (wave 2).

  ```
  | todo | SC2-P01 | plan | opus | high | - | SV1-P05 | Plan into System_V2_Implementation the contract step for the Server's picture and care-fact routes (Server line SV1-P05): export, diff, the regenerated clients, the list of consumers. Its batch requires the Server's batches. Risk M. |
  ```
- **`SC2-P02`** (wave 2).

  ```
  | todo | SC2-P02 | plan | opus | high | - | SC1-P05 | Plan into System_V2_Implementation slice F2-S4 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md: one reviewed data file for the 300 most common garden plants of Central Europe (bloom, sowing and harvest months, spacing, years to mature size, mature height and spread, toxicity for people with its source), its schema, and how each client reads it as the first source. Facts only, never copied sentences; every value names its source; the sources that may be stored are in G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/07_research.md Part C. Batches of 50 plants on Fable; a second session checks a sample of 30 against two references each before the file counts as reviewed. Risk M. |
  ```
- **`SC2-P03`** (wave 3).

  ```
  | todo | SC2-P03 | plan | opus | high | - | SV2-P01 | Plan into System_V2_Implementation the contract step for Server line SV2-P01 (a care task created by push; the members of a garden and the harvest are served by SC2-P23 and SC2-P22): entities, export, diff, the regenerated clients. Risk M. |
  ```
- **`SC2-P04`** (wave 3). Queue when: `SC1-P05` is done (the package exists).

  ```
  | todo | SC2-P04 | plan | opus | high | - | SC1-P05 | Plan into System_V2_Implementation the contract of the frost and heat warning (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F4, line 10; decision R-22 of docs/plans/2026-12-24_PROMPTS_master-runbook.md in the superproject). First choose the weather service from its own current documentation and terms (free, no key, forecast of the lowest and highest temperature for at least three days, Central Europe; compare at least the German weather service's open data and one ready JSON service over it) and record the choice, its attribution line and its request limit as a decision. Then: a garden's place as a town's name with latitude and longitude rounded to 0.1 degree, one field set that the planner's sun (SCGP2-P03) uses too; a town list shipped with the product, so that the search sends nothing; the warning as the clients read it (kind, day, temperature, place, source, time of the forecast, the plants concerned) and the two thresholds of a garden; page contracts for Today and Settings on phone and web, with the text that names the service and what it is sent before a town is saved. Risk H: personal data leaves the house. |
  ```
- **`SCGP2-P01`** (wave 2).

  ```
  | todo | SCGP2-P01 | plan | opus | high | - | SCGP1-P01 | Plan into Garden_Planner_V2 the page contracts of slice GP2-B of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 (points 1, 3 and 4: the canvas-first planner on desktop and web) with their gallery pages, as one design step. Risk M. |
  ```
- **`SCGP2-P02`** (wave 3). Queue when: the batches of SCGP1-P01 are built.

  ```
  | todo | SCGP2-P02 | plan | opus | high | - | SCGP2-P01 | Plan into Garden_Planner_V2 slice GP2-C of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 and the vectors of GP2-D: about 150 objects in 15 categories with their default sizes (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/07_research.md A.4), most of them parametric; batches of 20 drawings, each judged on a rendered sheet by the GUI reviewer agent before it lands; vectors for rows, grid and fill with a species' spacing. Risk M. |
  ```
- **`SCGP2-P03`** (wave 3). Queue when: the batches of SCGP1-P01 are built.

  ```
  | todo | SCGP2-P03 | plan | opus | xhigh | - | SCGP2-P01 | Plan into Garden_Planner_V2 the contract of slices GP2-F, GP2-G, GP2-I and GP2-J of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3: a plan's background picture with scale, offset, rotation and opacity; props, curved vertices, group_id and a dimension kind on plan_shape; several plans for one garden with one primary; a garden's latitude, typed by the user; vectors for the sun's position and a shadow's outline, checked against published tables for three latitudes. Risk H. |
  ```

### Dashboard

- **`WDM1-P02`** (wave 0).

  ```
  | todo | WDM1-P02 | plan | opus | high | - | WD1-P02 | Amend Design_Migration_V1 from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group N and G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/screens/dashboard/INDEX_dashboard.md (GUI-W-01, GUI-W-04, GUI-W-09 to GUI-W-16, GUI-W-19 to GUI-W-28): two batches, the shell and Plants first; each row closes with the capture of its page at 1440 and 1024 in both themes; placed before WDM1-B36. Risk M. |
  ```
- **`WDM1-P03`** (wave 0).

  ```
  | todo | WDM1-P03 | plan | opus | high | - | - | Amend Design_Migration_V1: one batch that makes the capture of every page one command. Take the scripts of the master audit (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/tools/web_capture/: the app against recorded fixtures, 187 pictures in both themes at three widths, no stack and no lock) into scripts/capture/, driven by a manifest of pages and states, with the axe check on every page. A run writes a contact sheet, a manifest with hashes and, into the folder that the environment variable PLANTLIBRARY_EVIDENCE names, the full pictures (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/03_folders.md FO-05). The capture rows that only need a picture then name this command. Placed before WDM1-B36. Risk M. |
  ```
- **`WD1-P04`** (wave 1).

  ```
  | todo | WD1-P04 | plan | opus | high | - | WD1-P03, SY1-P04 | Create the package implementation/System_V2_Implementation with the prefix WD2 (scripts/gate.toml [records], the hygiene roots, SCOPE.md with the standing invariants of the V1 package); the package argument of this line is only its carrier. Plan slices F5-S1, F5-S2 and F5-S3 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md (source G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_dashboard.md WD-22): tasks can be created, edited, deleted, filtered, and moved in the calendar, also by keyboard; planting date, a location's parent, sun and soil, tags and a favourite are shown and can be edited; work on several plants at once, CSV of the loaded lists, a print style. The API has all of it; of the contract only the page texts change. Their lines stand after the V1 lines. Risk M. |
  ```
- **`WGP1-P04`** (wave 2).

  ```
  | todo | WGP1-P04 | plan | opus | xhigh | - | WGP1-P03, SCGP1-P01 | Create the package implementation/Garden_Planner_V2 with the prefix WGP2 (scripts/gate.toml [records], the hygiene roots, SCOPE.md with the standing invariants of the V1 package); the package argument of this line is only its carrier. Plan slice GP2-A of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 for the web in two batches: a tool registry (one module per tool; today the state machine and the canvas component carry every tool; source G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_garden_planner.md GP-30) and the object catalogue read from the one source that SharedContracts line SCGP1-P01 plans (GP-17, GP-18; tests check rules, never a count). Nothing a user sees changes: the 46 shared geometry cases and the planner's live specs are the net and each row names them. The second batch requires the SharedContracts batch. Risk H. |
  ```
- **`WD2-P01`** (wave 3). Queue when: the batches of SC2-P01 are built (the regenerated client exists).

  ```
  | todo | WD2-P01 | plan | opus | high | - | WD1-P04, SC2-P01 | Plan into System_V2_Implementation slices F1-S6, F2-S3 (web) and F5-S4 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md: one PlantPicture component (fixed box, lazy, a drawn placeholder by growth habit instead of a grey square, the credit when large) on Plants as table and cards, the garden plant, the species page, Add plant and the planner's palette; Your photos with upload and the choice of the preview; the species page shows growth, safety and the twelve care months and hides an empty group; correct this fact. Risk M. |
  ```
- **`WD2-P02`** (wave 4). **Falls away** (section 10): `WD2-P22` plans it, larger. Never queued.

  ```
  | todo | WD2-P02 | plan | opus | high | - | WD1-P04, SC2-P03 | Plan into System_V2_Implementation slice F5-S5 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md: the members of a garden in Settings, against the contract step SC2-P03. Risk M. |
  ```
- **`WD2-P03`** (wave 4). Queue when: V1 is tagged in this suite.

  ```
  | todo | WD2-P03 | plan | opus | high | - | WD1-P04 | Plan into System_V2_Implementation the findings of priority P2 that no row owns (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_dashboard.md, G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/screens/dashboard/INDEX_dashboard.md and the Dashboard lines of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/01_unowned_findings.md), at most six rows a batch; a finding that a done row already repaired is struck with its commit. Slice F5-S6 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md (phone width: the sidebar as a drawer, tables as cards) as its own batches after a design step in SharedContracts. Risk M. |
  ```
- **`WD2-P04`** (wave 4). Queue when: the batches of `SV2-P03` are built.

  ```
  | todo | WD2-P04 | plan | opus | high | - | WD1-P04, SV2-P03 | Plan into System_V2_Implementation the web's share of the frost and heat warning (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F4, line 10; contract SC2-P04): pick, change and remove the garden's town in Settings, with the text that names the weather service and what it is sent; the two thresholds; the warning with its plants on the first page; states for no town, an old forecast and no answer. Risk M. |
  ```
- **`WGP2-P01`** (wave 3). Queue when: slice GP2-A is built in this suite (the batches of WGP1-P04).

  ```
  | todo | WGP2-P01 | plan | opus | high | - | WGP1-P04, SCGP2-P01 | Plan into Garden_Planner_V2 slice GP2-B of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 for the web: the canvas fills the window and the panels fold away; tools with icon, name and key; a palette that shows the drawings, with search, favourites and used lately; names on plants; inspector fields for everything drawn (line width, kind, text, height); layers with a lock (snapping with guides is built by WGP2-P21); a list that does not cut its names (sources G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_garden_planner.md GP-11 to GP-15, GP-19, GP-20, GP-26, GP-28). The page contract of SCGP2-P01 comes first. Every row closes with the capture set of the planner in both themes at three window sizes, judged by the GUI reviewer agent against the page contract. Risk M. |
  ```
- **`WGP2-P02`** (wave 4). Queue when: slice GP2-B is built in this suite.

  ```
  | todo | WGP2-P02 | plan | opus | high | - | WGP2-P01, SCGP2-P02 | Plan into Garden_Planner_V2 slices GP2-C and GP2-D of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 for the web: the four scaling modes (stretch, tile, nine-slice, radial) so that the 150 objects of SCGP2-P02 draw at any typed size; plants in rows, a grid or fill this bed with the species' spacing, the count, a warning when two plants are too close, make this drawn tree a plant; the rules run the shared vectors. The recorded run with 2,000 plants is repeated. Every row closes with the capture set of the planner in both themes at three window sizes, judged by the GUI reviewer agent against the page contract. Risk M. |
  ```
- **`WGP2-P03`** (wave 4). Queue when: slice GP2-B is built in this suite.

  ```
  | todo | WGP2-P03 | plan | opus | high | - | WGP2-P01 | Plan into Garden_Planner_V2 slice GP2-E of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 for the web: print to a scale on A4 and A3 with legend, north arrow and scale bar; PDF, PNG, SVG; the plant list (species, amount, bed), the shopping list (planned and not yet planted) and the parts list (fence metres, paving square metres, soil litres) as CSV. Proof: a printed page measured against its scale by script. Risk L. |
  ```
- **`WGP2-P04`** (wave 5). Queue when: the batches of SVGP2-P01 are built.

  ```
  | todo | WGP2-P04 | plan | opus | high | - | WGP2-P01, SCGP2-P03, SVGP2-P01 | Plan into Garden_Planner_V2 slices GP2-F and GP2-G of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 for the web, against the contract of SCGP2-P03 and the Server's SVGP2-P01: a photo, site plan or map picture as the background, set to scale by two points and their distance, faded and locked; curved edges; group; dimension lines that stay (align and distribute are built by WGP2-P21); a picture as an own object through the same media route (slice OB-6 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 2: own objects). Every row closes with the capture set of the planner in both themes at three window sizes, judged by the GUI reviewer agent against the page contract. Risk M. |
  ```
- **`WGP2-P05`** (wave 5). Queue when: the plant file of SC2-P02 is reviewed and the vectors of SCGP2-P03 are built.

  ```
  | todo | WGP2-P05 | plan | opus | high | - | WGP2-P02, SCGP2-P03, SC2-P02 | Plan into Garden_Planner_V2 slices GP2-H and GP2-I of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 for the web: a year slider (each plant at its size in that year, from planting date and years to maturity) and a month slider (what blooms in its colour, what is harvested, which bed is free), fed by the reviewed plant file of SC2-P02; sun and shade for a date and hour and as hours of sun per spot, from the heights of trees, buildings, fences and hedges, the plan's north and the garden's latitude, with the shared vectors of SCGP2-P03; a plant that needs full sun in a spot with three hours is marked. Risk M. |
  ```
- **`WGP2-P06`** (wave 5). Queue when: the batches of SVGP2-P01 are built.

  ```
  | todo | WGP2-P06 | plan | opus | high | - | WGP2-P04, SVGP2-P01 | Plan into Garden_Planner_V2 slice GP2-J of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3 for the web: several plans for one garden (as it is, spring 2027), copy a plan, an example garden to start from; the second plan syncs like the first. Proof on the seeded stack with two clients. Risk M. |
  ```

### AndroidApp

- **`AN1-P02`** (wave 0).

  ```
  | todo | AN1-P02 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group H rows H-1 to H-7 (sources areas/raw/05_code_android.md AN-04, AN-05, AN-08, AN-11 and areas/01_unowned_findings.md U-AN-01, U-AN-02, F-B44-01, F-B45-01, F-B44-02; areas/04_harness.md HA-GPU): two batches, first "the gate is steady and the device is fast" with H-6, H-7 placed next, then "what I do on the phone arrives" with H-1 to H-5; risk M. |
  ```
- **`AN1-P03`** (wave 0).

  ```
  | todo | AN1-P03 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md row H-8 (source areas/raw/05_code_android.md Part A slice S0, AN-01, AN-15): one batch "the phone shows the photos the server has"; no contract change; proof on the emulator against the seeded stack with a real JPEG; risk M. |
  ```
- **`ADM1-P02`** (wave 0).

  ```
  | todo | ADM1-P02 | plan | opus | high | - | AN1-P02 | Amend Design_Migration_V1 from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/06_gui.md section 4 (chips only when the state differs, compact task rows) and add capture rows for the empty, error, offline and large-font state of each page; placed after ADM1-B46. Risk M. |
  ```
- **`ADM1-P03`** (wave 0).

  ```
  | todo | ADM1-P03 | plan | opus | high | - | AN1-P02 | Amend Design_Migration_V1: one batch that makes a capture run on the emulator one command instead of a hundred turns (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/01_process.md PR-08): a script that takes pages and states from a manifest, resets the fixture, drives the app and writes PNG, UI dump and logcat in the house naming, a contact sheet and a manifest with hashes; the full files go to the folder that the environment variable PLANTLIBRARY_EVIDENCE names (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/03_folders.md FO-05). The emulator runs on the graphics card (H-7 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md). Capture rows then name this command. Placed after the first batch of AN1-P02. Risk M. |
  ```
- **`AN1-P04`** (wave 0).

  ```
  | todo | AN1-P04 | plan | opus | high | - | - | Amend System_V1_Implementation: the signed release build is made in the gate's real tier, installed on the emulator, and the smoke runs on it (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/01_unowned_findings.md U-AN-08; G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_android.md AN-23); a row for Gradle 9 (UB-03 of the unplanned backlog). Placed before AN1-B10. Risk M. |
  ```
- **`AN1-P05`** (wave 1).

  ```
  | todo | AN1-P05 | plan | opus | high | - | AN1-P02, SY1-P04 | Create the package implementation/System_V2_Implementation with the prefix AN2 (scripts/gate.toml [records], the hygiene roots, SCOPE.md with the standing invariants of the V1 package); the package argument of this line is only its carrier. Plan slices F4-S1 and F4-S5 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md: edit a plant on the phone (status, place, name, health, delete with undo; source G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_android.md AN-10); Done and Snooze on the reminder itself, and a reminder inside quiet hours moves to their end instead of vanishing (AN-16); a tick on Water records a watering event, with undo (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/MASTER_RUNBOOK.md section 3, R-21: do not ask again). No contract change. The line of the batch that edits a plant (F4-S1) stands directly behind this line and before ADM1-P02, because the operator's order of 2026-12-24 asks for editing on the phone; the other lines stand after the V1 lines. Risk M. |
  ```
- **`AN2-P01`** (wave 3). Queue when: the batches of SC2-P01 are built (the regenerated client exists).

  ```
  | todo | AN2-P01 | plan | opus | high | - | AN1-P05, SC2-P01 | Plan into System_V2_Implementation slices F1-S5 and F2-S3 (phone) of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md: one rule for the picture of a plant (the chosen photo, else the newest, else the species' reference picture, else a drawn placeholder by growth habit), Room version 4, pictures on the list, Today, Tasks, Add and on the plant page with the credit; the plant page shows growth, safety and the twelve care months, and a fact can be corrected. The mark of a label photo that AN2-P20 keeps on the phone goes up as organ label, and a photo's menu has mark as label or plant, caption, make it the plant's picture and delete. Proof on the emulator: reinstall, sign in, sync, the picture is there; airplane mode, it is still there. Risk H. |
  ```
- **`AN2-P02`** (wave 4). Queue when: the batches of AN2-P01 are built.

  ```
  | todo | AN2-P02 | plan | opus | high | - | AN2-P01 | Plan into System_V2_Implementation slices F4-S2 and F4-S3 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md: (the label of F4-S2 is planned by AN2-P22) the photo timeline with the true dates and a then-and-now view. Risk M. |
  ```
- **`AN2-P03`** (wave 4). Queue when: the batches of SC2-P03 are built.

  ```
  | todo | AN2-P03 | plan | opus | high | - | AN1-P05, SC2-P03 | Plan into System_V2_Implementation slices F4-S4 and F4-S6 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md against the contract step SC2-P03: own tasks with repeat; one tap for many plants (watered the whole bed), all event types. The harvest with its amount is planned by AN2-P21. Risk M. |
  ```
- **`AN2-P04`** (wave 4). Queue when: the batches of SCGP1-P01 are built (the catalogue bundle exists).

  ```
  | todo | AN2-P04 | plan | opus | high | - | AN1-P05, SCGP1-P01 | Plan into System_V2_Implementation slice GP2-K of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F3: a read-only map of the garden plan on the phone: tap a bed, see its plants, log care for all of them; from a plant, show it on the plan. Two tables, a Compose canvas, the catalogue bundle of SCGP1-P01. Editing stays on desktop and web (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/MASTER_RUNBOOK.md section 3, R-16). Risk M. |
  ```
- **`AN2-P05`** (wave 4). Queue when: V1 is tagged in this suite.

  ```
  | todo | AN2-P05 | plan | opus | high | - | AN1-P05 | Plan into System_V2_Implementation the findings of priority P2 that no row owns (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/05_code_android.md and the AndroidApp lines of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/01_unowned_findings.md), at most six rows a batch; a finding that a done row already repaired is struck with its commit; the libraries of AN-25 as one upkeep batch; .idea/ leaves the index and stays on disk (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/03_folders.md FO-09). Risk M. |
  ```
- **`AN2-P06`** (wave 4). Queue when: the batches of `SV2-P03` are built.

  ```
  | todo | AN2-P06 | plan | opus | high | - | AN1-P05, SV2-P03 | Plan into System_V2_Implementation the phone's share of the frost and heat warning (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md F4, line 10; contract SC2-P04): the warning on Today with the plants concerned and one tap to a task such as bring in, cover or water; a notification through the reminder worker, outside quiet hours, once per day and kind, with its own switch; pick, change and remove the garden's town in Settings with the text that names the weather service and what it is sent; the last known warning with its time when offline. The app asks for no location permission. Risk M. |
  ```

### Workspace

- **`SY1-P03`** (wave 0).

  ```
  | todo | SY1-P03 | plan | opus | high | - | - | Amend System_V1_Implementation (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md section 8; G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/01_process.md PR-01): split the cross-client smoke of SY1-B04 into one scripted leg per client, which needs that client's lock and the stack and is run by a checked-in script, and one joint leg of at most twenty minutes with all four locks that checks only what the three legs cannot: the same record seen on three devices. Keep the row ids; move rows between SY1-B04 and the new batches; correct the requires of AN1-B10 and SY1-B07. The operator's acts (the listen of PY1-O01, the sign-offs) are required by the release readiness batch SY1-B05 only (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/MASTER_RUNBOOK.md section 3, R-1; do not ask again). Risk M. |
  ```
- **`SY1-P04`** (wave 0).

  ```
  | todo | SY1-P04 | plan | opus | high | - | - | Record the product decisions of the master audit of 2026-12-24 as decision files of System_V1_Implementation, each marked as taken under the operator's standing order to choose the recommended option, for review: G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/MASTER_RUNBOOK.md section 3, R-1 to R-21, with their reasons in G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/PROPOSAL.md. Then create the package implementation/System_V2_Implementation with the prefix SY2 (scripts/gate.toml [records], the hygiene roots): its SCOPE.md is the V2 program, features F1 to F6 with their slices and the suite that owns each (G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md), the standing invariants, and the rule that V1 is released from a tag in each suite while V2 work goes on. It plans no batch. Risk M. |
  ```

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
| Settled 2026-12-24: the two database folders of the July validation run (`areas/03_folders.md` FO-06) hold test data. The run's own record (`EV-005`, `EV-011`) names fresh data folders, the server on this machine and a first upload of 17 data sources and 11 tags, no plant; a count of patterns over the files found no key and only `example.com` addresses. The database and the backup were not opened | nothing: they may stay |
| Put the deny entries into your own `~/.claude/settings.json` (`areas/02_skills.md`, `SK-20`): a session you start by hand has no deny list | safety of hand-started sessions |
| Name a second place for the evidence store if you want a copy (`areas/03_folders.md` FO-05) | nothing |
| The Design Kit's next release from its findings list (the old `O-8`), now with `SK-14` and one stale path | shorter design skills |
| Settled 2026-12-24: the frost and heat warning is planned (R-22; `SC2-P04`, `SV2-P03`, `WD2-P04`, `AN2-P06`); the garden's town, rounded to about 10 km, goes to a free weather service | nothing |
| The budget: at the measured 5 USD a step, the repairs are about 40 steps, the rest of V1 about 30, V2 without planner 2 about 90, planner 2 about 100 | how far the features go |

## 9. Ledger

| Step | What | Status |
|---|---|---|
| `SUP-1` | adopt the audit; driver safety and cheap speed-ups | adopted 2026-12-24 (this commit); orders A-1 to A-8 built on `driver/quick-wins-a` (`fd5266b`, `8b7ed0c`), merged at the next batch border |
| `KIT-1` | Repo Hygiene Kit 0.4.0 | done 2026-12-24, Kit `2f05e40`, tag `v0.4.0` |
| `SUP-2` | skills from one place | done 2026-12-24, merged and applied at the border of that evening; built on `driver/sup-2-3` (this commit); the suites' part is `scripts/layout/skills_home.py`, run on clones only: done when it was applied to the six suites at a border |
| `SUP-3` | one gate per step | done 2026-12-24, merged and applied at the border of that evening; built on `driver/sup-2-3` (this commit); in force when the branch is merged and the driver restarted |
| `SUP-4` | the driver without a supervisor | done 2026-12-24, merged and applied at the border of that evening; built on `driver/sup-4` (this commit); in force when the branch is merged and the driver restarted. The suites' part is `scripts/orchestrator/share_stack.py`, one call a suite at a border: no open line qualified for `STACK-R`, so it changes the queues' heads only. `SUP-6` and `SUP-8` stand in `implementation/QUEUE.md`; `SUP-6` starts when the row of `SUP-5` here begins with `done` |
| `SUP-5` | reviewer agent, evidence store | done 2026-12-24, merged and applied at the border of that evening; built on `driver/sup-5` (this commit); in force when the branch is merged and the driver restarted; the nightly draws a client once its capture command exists (`WDM1-B50`, the batches of `PYDM1-P03` and `ADM1-P03`) |
| `SUP-6` | what no gate sees | done 2026-12-24 (this commit); in force when the driver is restarted; the first night with the new lines: `nightly/2026-12-24_202509` |
| `SUP-7` | the move script and its rehearsal | done 2026-12-24 (this commit), `2026-12-24_EVIDENCE_restructure-rehearsal.md`; its section 5 lists what `SUP-8` edits by hand |
| `SUP-8` | the flip | carried 2026-12-30 into `docs/plans/2026-12-30_PROMPTS_master-runbook.md`, section 5: its prompt and its ledger row are there; its line stands in the superproject's queue |
| Wave 0 lines | section 6 | in the suites' queues: a line's status there is the truth |
| Waves 1 to 5 | section 6 | closed here 2026-12-30: the lines that no queue has are carried by section 6 of `docs/plans/2026-12-30_PROMPTS_master-runbook.md`, their conditions written into `requires` |
| V1 release | `PY1-B05`, `PY1-B10.3`, `AN1-B10`, `SY1-B04`, `SY1-B07`, `SY1-B05` | in the queues |

Already queued from this audit before this file was written: `SV1-P02` (done; `SV1-B19`, `SV1-B20`), `SV1-P03`
(done; `SV1-B21`), `WD1-P02` (done; `WD1-B24`, `WD1-B25`), `WD1-P03`, `WGP1-P03`.

## 10. The operator's orders of the evening of 2026-12-24

About 23:07 the operator ordered, for PlantLibrary: the web planner with the desktop planner's functions; own objects
made on the desktop, synced and placeable on the web; align to other objects; the phone's main use, a new plant by its
name with several photos of plant and label, to be edited later; text read from a label; NFC tags and QR codes that open
a plant; harvest logged on the phone; several gardens, created, shared and switched on all three clients; an account that
a person registers themselves; and more useful features, worked out by Fable 5.2 sessions. About 23:15: an administration
of the whole ecosystem, on the web if that is enough, with a separate account if useful. "Start sessions for the points
above with the recommended model on your own so the things will be planned and implemented".

Three designs answer it. They lie in `docs/plans/2026-12-25_PROPOSAL_features/` (a copy; the lines name the working copies in
`G:/Programmierung/_orchestrator_cr/features_2026-12-24/`):

| Folder | What | Decisions | Lines |
|---|---|---|---|
| `order/` | the nine points of the first order: `DESIGN.md`, the planner's matrix `PARITY.md` | `R-23` to `R-55` | 34, ids `P20` to `P30` |
| `admin/` | the Administration: `PROPOSAL.md` for the operator, `DESIGN.md` | `R-A1` to `R-A47` | 18, ids from `P61` |
| `ideas/` | fifteen further features, `N1` to `N15` | `PI-01` to `PI-29` | 42, ids from `P31` |

The decisions marked with a diamond there may be vetoed by the operator; silence means they stand. They were taken under the
delegation of 2026-12-24 and are filed by the Workspace's lines `SY2-P20`, `SY2-P31` and `SY2-P61`.

**The order of work** from here on (it changes section 4 and the target order of section 6 where they differ):

1. Repairs of P0 and P1 and the running V1 lines, as before.
2. The V2 packages come earlier: `SV1-P05`, `AN1-P05`, `WD1-P04`, `PY1-P12`; so does `GP2-A` on both planners.
3. The lines of `order/`, by its table "The order over all suites". What the operator can use first: the desktop's garden
   from a list, the phone's new plant, harvest, tags and codes.
4. The Administration's ground `SV2-P61` before registration (`SV2-P22`); then its groups C to H.
5. The lines of `ideas/`, group A first; then the other V2 lines of section 6, each when its "Queue when" holds.
6. `SV2-P01` and `SC2-P03` (what is left of them: a task created by push) before `SC2-P31`.

Thirteen lines of section 6 were changed for this (`SCGP1-P01` in its queue too) and one falls away (`WD2-P02`). A
line of the three files is put into a queue with the changes that `order/QUEUE_LINES.md` ("Against PL-ideas", "Against
PL-admin") and `admin/QUEUE_LINES.md` ("Lines of the other plans that change") name.
