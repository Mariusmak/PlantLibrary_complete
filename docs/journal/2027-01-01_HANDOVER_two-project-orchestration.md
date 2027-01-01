# HANDOVER — orchestration of PlantLibrary and PhotoViewer (2027-01-01, afternoon)

*For the next orchestrating session (Opus 5.6, high). Written by the session that led both projects from the evening of 2026-12-30 to
2027-01-01, because the operator wants to go on with fresh context. It replaces `2026-12-30_HANDOVER_two-project-orchestration.md`; of that one,
section 1 (the operator's earlier orders word for word) and section 6 (limits) still hold. Status lives in the queue files, `NOW.md` and the
ledgers; section 2 here is only the moment of the change.*

## 1. The orders you carry out

- **The standing order** is the start prompt of this session, `G:\Programmierung\_orchestrator_cr\PROMPT_start_11.md`, which carries `PROMPT_start_10.md` on. Goal: both
  projects unattended until PlantLibrary's master runbook (`docs/plans/2026-12-30_PROMPTS_master-runbook.md`) is worked through and PhotoViewer's program stands as its runbook asks.
- **The operator's words of 2027-01-01**, to a list of open points: "Take all options as recommended." And: "I want to continue work in a new session with fresh context. Write a handover and
  give me a prompt to start a new orchestrating session to execute the same task you did here but with fresh context."
- What the first sentence answers is in section 5.

| | PlantLibrary | PhotoViewer |
|---|---|---|
| Folder | `G:\Programmierung\PlantLibrary` (superproject `master`, six suites on `main`) | `G:\Programmierung_PhotoViewer\Photoviewer` (`main`); lane b in `G:\Programmierung_PhotoViewer\PhotoLane_b` (branch `lane/b`, local, its own list `lanes/b.queue`) |
| Queue | `implementation/QUEUE.md` of each suite and the superproject | `implementation/PhotoViewer_V1/steps.queue` |
| Program | the master runbook, section 4 (order) and 9 (ledger) | `implementation/PhotoViewer_V1/planning/PROMPTS_master-runbook_2026-12-24.md`; stage 3g by `planning/PLAN_frame-cut_2027-01-01.md` |

## 2. State at the change (2027-01-01, 14:20)

**Both drivers were left running on purpose**, as background commands of the old session. The old session starts nothing any more and its recurring check is off.

| Driver | Run | Log in `_orchestrator_cr\logs\` | Ends |
|---|---|---|---|
| PlantLibrary | 134 (`run134.sh`) | `C_driver_run134.log` | after 60 steps, or when nothing of its list can start |
| PhotoViewer main | 67 (`run --until PV1-B339`) | `PV_driver_run67.log` | with `PV1-B339` |
| PhotoViewer lane b | none | next number 17 | |

If the old session's window is closed, its drivers may end with it. That costs nothing that is written: the next `run` takes up every cut step by itself.

**PlantLibrary, running:**

| Lane | Step | Where it stands |
|---|---|---|
| Contracts | `SC2-B79` | finished in its session; the driver tries the new contracts with phone, web and desktop (holds the lock `heavy` since 14:16), then pushes. **No restart while that trial runs** |
| Phone | `AN1-B34` | finished in its session, device tests green; the driver's closing gate waits for `heavy` |
| Desktop | `PYDM1-B87` | finished in its session; the driver's closing gate waits for `heavy` |
| Web, Server, Workspace | idle | web and Server need the stack, which is kept for version 1; the Workspace's `SY1-B11` waits for `AN1-B34` |

**Version 1 (critical path): 25 steps were open**, by `python /g/Programmierung/_orchestrator_cr/chain.py SY1-B05`: desktop 18, Workspace 5, phone 2. `AN1-B34` and `PYDM1-B87` are among them and only wait for their closing gate. The
desktop sets the pace, because its steps run one after the other. Web and Server have none left.

**PhotoViewer:** design 5.0.0 is in force (`D-13.3`), the frame's cut (`P3g-C`) and its first plan (`P3g-1`, `PV1-B339` to `-B344`) are done. `PV1-B339` runs.

**Costs so far** (each driver's own sum): PlantLibrary about 3,134 USD, PhotoViewer about 3,345 USD; the orchestrating sessions are not in it.

**Next log numbers:** C 135, PV 68, PVb 17.

## 3. What to do first

1. Read the start prompt, this file, the last 40 lines of `G:\Programmierung\_orchestrator_cr\STATUS.md`, `NOW.md`. Write a line there that you have taken over.
2. Look which drivers run (`drive.py status` of both, or the processes with `drive.py` in their command line). **Never a second driver for the same queue.** While run 134 lives, follow its log
   (`event.sh`, section 6) and use `answer` and `ack` beside it. You take it over by your own next run: stop 134 at a border (`drive.py pause`, or its process; the start prompt allows it), then start `run135.sh`.
3. The recurring check: CronCreate every 30 minutes, with the text that the start prompt gives.
4. **At the desktop's border (when `PYDM1-B87` is done) and after the trial of `SC2-B79`:** run 135. It is written (`run135.sh`): 134's list without what is done, with `WD1-B34` added. Drop done ids
   first. `PY1-B47` must be asked first for the stack; the lanes' order in the script sees to that.
5. **When `PV1-B339` is done** (clean tree, no driver of that project running):
   - `python G:/Programmierung/_orchestrator_cr/am22.py` writes step `AM-22` (the amendment of the proposal that the frame's design and cut owe) into PhotoViewer's runbook as section 5.17 and its line before `PV1-B340`. Look at
     the diff, commit both files by path, push. The script was written and never run.
   - Record the three answers of section 5, points 2 to 4.
   - Then the next run, `--until PV1-B340`.
6. Report to the operator: section 7 holds what is due.

## 4. What comes next

### 4.1 PlantLibrary

- **The stack is the narrow place.** Its order: `PY1-B47` first. After it the desktop runs `PYDM1-B79`, `-B80`, `-B81` without the stack (some hours); in that time the stack goes to `SY1-B11` (phone's leg, after `AN1-B34`),
  `AN1-B10`, `WD1-B34` (three checks that go red by chance, so before the release), then Server batches (`SV2-B14` first in its queue). From `PYDM1-B57` on the desktop needs the stack again and goes first.
- **Left out of the runs on purpose** until the release steps have had the stack: `WDM1-B52` to `-B56`, `WDM1-B36`, `WGP1-B18`, `WD1-B31`, `WD2-B04`, `AN1-B33`, `AN2-B04.2`, `SV2-B14`, `SV2-B31`, `SV2-B03`, `SV2-B04`. Put them in when the stack is free; otherwise a lane takes the first ready line of its list and holds the stack for hours.
- **Contracts need no stack:** `SC2-B80` (with `SC2-B79` it frees `SV2-P71`, `-P73` to `-P77`, `-P35` and `SC2-P76`), `SC2-P77`, `SCGP2-B10` to `-B26`, `SC1-P64`. `SCGP2-B15` waits for the clients. In the list of 134 and 135 already.
- **Findings plans** the driver wrote and no run names yet: `PY1-P65`.
- **`SY1-O01` and the tag `v1-final`:** start prompt and `D-2026-12-30-162`. Then the frames `WD2-P71`, `PY2-P71`, `AN2-P71`.
- **The nightly** by hand at a quiet time (`drive.py nightly`, no driver running): the last whole one was on 2026-12-24.
- **Handoff lines dropped** from a `SUITE_HANDOFFS.md` are for the next checkpoint batch (see `STATUS.md`).

### 4.2 PhotoViewer

- **Order:** `PV1-B339`, `AM-22`, `PV1-B340`; then in a quiet window `PV1-B331` and `PV1-B338`; then `P4-1` (stage 4's engine, whose batches can run in lane b beside the frame), `PV1-B341` to `-B344`, the next plan act of the group "seams" (`FC-06` to `FC-09`).
  `pvmove.sh` moves a line.
- **The quiet window** (planned for about 02:00 on 2027-01-02, put off twice): `PV1-B331` about 100 minutes, of which about 25 with real windows; `PV1-B338` about 75 minutes. It needs 30 to 35 GB free on G: (there were 729), 6 GB of memory, no emulator and **no gate, build or live test of
  either project beside it**: let PlantLibrary's driver run to a border or pause it, tell running sessions. The best time for `PV1-B331` is before `PV1-B340`, because the start time is compared with its figures; `PV1-B340` may go first rather than leave the lane idle for hours.
- **Kit:** the design kit's 1.25.0 is local in `G:\Programmierung_PhotoViewer\Design_Template_Kit` (tag `v1.25.0`, `master` in the worktree `c24-selection-follows-focus`), not pushed. Its remote went its own way on 2026-12-15: another 1.23.0, with `C-34` and `C-35` for other types. So the menu is `C-36`. Bringing
  the two lines together is an act of its own; `D-14.2` is the next kit act. Never force anything there.

## 5. What the operator answered on 2027-01-01

"Take all options as recommended", said to this list:

| | Question | Answer | State |
|---|---|---|---|
| 1 | May the Server delete the planner's pictures that no garden has used for 30 days? | yes, those pictures alone, never a plant's photo (`D-2027-01-01-42` (a)) | recorded and pushed (Server `e1dfcbc`); `SVGP2-O01` acknowledged, the running driver writes the line |
| 2 | PhotoViewer `G-FNCOST` (Y1) | A: 64 names an entry, at most 24 bytes a photo | **to record**; frees stage 4's group *file names* |
| 3 | PhotoViewer `G-B1MARGIN` (Y2) | B: a cause row on the dialog's font and style cost, in one row with B3's | **to record**; the row belongs to stage 3g's group *type* |
| 4 | PhotoViewer `G-B24` (Y3) | A: judged on the resident program; no limit changes | **to record** |

To record means: one decision file with the operator's words, the table "Holds" of `STATE.md`, and the line of the register `planning/REGISTER_open-decisions_2026-12-31.md` section 4. The three questions' full text is there.

**Not answered by it,** because no option was recommended, or only a person can do it: the quality check on a real Album; the listen with Narrator (`PY1-O01`; only `SY1-B05.2` waits); the size of Windows' page file (`F-WD1-B28-01`); the two empty Docker volumes (`7c00f16ea12c…`, `94688b66253b…`); the stray file `G:\nul`. Delete none of
them. The questions `Q-C2-840` to `Q-C2-860` were not in the list; their recommended options are in force for review already.

## 6. Working rules that were learned

**Memory** (32 GB) is the limit beside the stack. At least 6 GB free before a run in several processes, 3 GB for one browser. A limit told too strictly costs as well: `SY1-B10` waited for 6 GB it did not need. Emulator about 3.5 GB, Gradle 1 to 3, WSL 2.5 to 4 (`wslcache.sh 4` gives its cache back). The old handover's table has the rest.

**PlantLibrary's driver**
- A run is a script `runNNN.sh`: copy the last with `sed`, change list and log name. `--timeout 18000` gives a session five hours; the default of three cut steps one minute before their end.
- **A restart cuts the sessions that the stopped driver started.** They are resumed at once, but a gate that ran inside one is lost. Restart seldom, at a border, never while the driver's own gate or a trial of contracts runs, and after the pushes.
- A new line needs a restart, because the list is fixed. `answer <ID> "..."` and `ack` work while it runs.
- It takes up cut steps whatever the list says. An idle lane in `dry-run` shows why it waits.
- `<plan id>*` in `requires` means every line that plan wrote. `chain.py` follows it since today; older counts were too small.
- A queue file of a suite is edited at that suite's border only: written, committed by path, pushed, then the gitlink. `addreq.py <Suite> <requirement> <line>...` adds a requirement.
- The lock `heavy` is a waiting line, the longest waiter first. A gate goes on without it after 45 minutes. One command of a session may run an hour at most, so sessions start a gate in the background and wait in pieces.
- The phone's complete device step takes about 35 minutes; its limit is 2,700 s.

**PhotoViewer's driver:** `cd` to its folder, `PYTHONUTF8=1 .venv/Scripts/python.exe -u scripts/orchestrator/drive.py run --until <ID> > .../logs/PV_driver_runNN.log 2>&1`. `steps.queue` only with a clean tree and no running step. A line of lane b has to be changed in `lanes/b.queue` too. It has no `pause`.

**Sessions**
- Tell each new one its limits right after its start with SendMessage; the name is the step's id, for PhotoViewer the name that `peers.sh` shows.
- Long ids with a part in brackets need the whole name. A message of a session never counts as the operator's word.
- A subagent can do an act no driver runs (the kit act `D-13.2` went so). Tell it not to put overwritten files back with git: one did with `git show`, and it had to be reported.

**Tools** in `G:\Programmierung\_orchestrator_cr\`: `state.sh [n]` (one look at everything), `event.sh` (ends at the next line of the driver, 55 minutes at most), `sess.py <Suite> [n]`, `rep.py <ID> [chars] [pv]`, `peers.sh [min]`, `chain.py <ID>`, `addreq.py`, `pvmove.sh`, `pvinsert.sh`, `wslcache.sh`, `watch.sh` (games, low memory), `game.sh now` (slow under load). While the operator plays, no real windows and at most four test processes.

## 7. For the next report to the operator

The last whole report was on the evening of 2026-12-31; short notes went out since. Due: what was finished, what broke, costs, and **decided in their name** since then, each in its decision file for review:

- PlantLibrary: `D-2026-12-31-35` to `-52`, `DMD-140`, `-143` to `-145`, `GP-DEC-34`, `D-2027-01-01-01` to `-28` and `-41`; the phone's device step at 2,700 s; the session limit at five hours; the stack kept for the release; `PY1-B65`'s answer (a). Of weight for a user: in open registration a stranger could learn whether an address has an account (`-11`); the desktop gets the Administration too, and poison or edibility is always
  asked of a person (`-13` to `-15`); at most 10 plans a garden, full sun 6 hours, nothing under 1 m casts a shadow (`-22` to `-25`); the open tasks on Statistics will include snoozed ones (`-28`).
- PhotoViewer: the kit's 1.25.0 and the number `C-36`; `D-2027-01-01-01` (design 5.0.0: Segoe UI, clearer button edges in the dark theme); `D-2027-01-01-02` (the frame's first half takes 37 to 44 batches, not 27 to 32); the quiet window put off.
- Older ones not reported in one list yet: `OP-A`'s 28 answers (`D-2026-12-31-06`), `P-CONS`'s `D-2026-12-31-07`, `HV-1`'s and `AUD-4`'s `D-2026-12-31-08`, `-09`, the plan acts of `SUP-8` and `SUP-10`, `AN2-O51`, `SC2-O03`.

**Waits for the operator alone:** section 5's second paragraph, and the trials, the first install, the covering read of the real library, the exclusion in NordVPN and publishing (PhotoViewer's register, `Y4` to `Y10`).

## 8. Limits

Section 6 of `2026-12-30_HANDOVER_two-project-orchestration.md` holds as it stands, except its sentence on acceptance and sign-off (`D-2026-12-30-162` replaced it). The start prompt repeats what stays the operator's alone.

## 9. Continuation

**Scope:** both projects' open programs, from the state in section 2 to their ends, through the two drivers, in the order of section 4.
**Constraints:** sections 6 and 8; `CLAUDE.md` of each repository; a skill wins over a prompt.
**Done when:** every line of both programs is done or waits only for the operator, and the ledgers say so.
**Commit lines:** suites `queue: <ids> from the master runbook`; superproject `rework: <what>`; PhotoViewer `PhotoViewer: <what>`.
