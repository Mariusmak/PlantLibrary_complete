# HANDOVER — orchestration of PlantLibrary and PhotoViewer (2026-12-30, before a restart of the PC)

*For the next orchestrating session (Opus 5.6, high). Written by the session that led both projects from 2026-12-27 to 2026-12-30, on the
operator's word (section 1). It replaces `2026-12-27_HANDOVER_two-project-orchestration.md`, which is background. Status is kept in the queue
files, `NOW.md` and the ledgers; section 2 is only the moment of the change.*

## 1. The orders you carry out

**The order of 2026-12-24, in short:** lead both projects unattended for days; audit both (done and adopted); have the improvements and new
features planned and built, as much in parallel as the machine carries. "For Questions choose the recommended option or run analysis sessions to
find an answer on your own." Committing and pushing are allowed; plans, runbooks and all project files may be changed; own ideas are welcome.

**Order A, 2026-12-24 about 23:07, the operator's words:**

> Dashboard: same functionality possible for the garden planner as the python app? Develop and implement this so I can use it directly from the web with if possible all the functions the python app has as well.
> The python app should have additional functions like add new objects to the library that will then sync and be placeable on the dashboard.
> Features like align to other objects possible?
> Android App: Main use-Case: set up new plants on the phone by typing in the name of the plant and directly taking multiple pictures of the plant and of the label. Edit and add photo should be possible.
> Text recognition could be a feature for these pictures e.g. as scan label function that uses the camera and automatically fills in plant name, latin name, description and more information read from the image.
> NFC Tag as plant Label should be set up on the phone. So when a new plant is set up, I can scan a tag and link it to the plant. When I scan the tag, I can open the plant info page directly. Same should work for QR codes.
> Things like harvest logging should be possible directly on the phone.
> It should be possible to create and share new gardens and a user can have multiple gardens that should be easily switchable on all platforms (android, web and python app).
> It should be possible to create a new account to register for the Plant library and use it to login on all platforms.
> What other functions and features could be helpful on the python app, the dashboard or the android app? What other features can be useful for the Photoviewer? Start new fable 5.2 sessions for this to work out more useful features.
> Start sessions for the points above with the recommended model on your own so the things will be planned and implemented

**Order B, 2026-12-24 about 23:15, the operator's words:**

> Also start a new Fable 5.2 xhigh session to develop a proposal for an admin section e.g. as dashboard. I want to see everything about registered users, who is registered, how much space do they take up, when they have last been online, and much more. Everything that is required to administrate the complete ecosystem for many different users with all the functions an admin needs.
> It could be possible to only implement it as a dashboard page in the web but it could also be necessary to implement it on the python app as some features might not work on the dashboard. This should be decided by the planning or later sessions. If dashboard works for all the required features, this would be ok with e.g. a separate account to manage this.
> Also plan this feature on parallel using multiple new sessions.

The design sessions of both orders are finished and adopted. What is left is to plan the remaining queue lines and to build. Orders A and B go
ahead of other V2 work.

**Later orders that still hold, the operator's words:**

> (2026-12-26) I want all fifteen further features N1 to N15 (docs/plans/2026-12-25_PROPOSAL_features/ideas/), in their recommended order, behind my orders A and B. None is cut. Queue each line as soon as its "Queue when" holds.
> Go on until both programs are done or wait only for me.

> (2026-12-26) Reset is in. You can finish your running batches and then continue with normal work as well as you did before the focus on the fable batches.

> (2026-12-26) If it pays off you can still run the approved fable batches on Fable instead of opus.

> (2026-12-27) Yes raise the limit

> (2026-12-27) You can start parallel sessions if possible.

> (2026-12-30) I want you to pause orchestration now to restart the PC and to then start orchestration in a new session with fresh context. Write handover and give me a prompt that reads the handover and then continues the same way you did here with the same Instructuctions to continue on this project.

What follows from them:
- **The pause is only for the restart and the change of session.** It ends when you have taken over: go on with normal product work.
- **Fable:** only `SV2-P22`, `SV2-P64` (PlantLibrary) and `P-CONS` (PhotoViewer), each when its turn comes and if a wrong plan would cost weeks, and a
  line that its plan sets to Fable. No other step is switched.
- "Raise the limit" answered one question: 20 to 30 minutes for the phone's steps `instrumented` and `stack`, and one repeat after a freeze of
  the emulator of more than 10 s. Nothing wider.
- **Done with, do not repeat:** closing VS Code and the browser (2026-12-27 and 2026-12-28) and preferring fast tests until the reset
  (2026-12-28) were for that moment. No test is skipped.

| | PlantLibrary | PhotoViewer |
|---|---|---|
| Folder | `G:\Programmierung\PlantLibrary` (superproject `master`, six suites on `main`) | `G:\Programmierung_PhotoViewer\Photoviewer` (`main`); second lane `G:\Programmierung_PhotoViewer\PhotoLane_b` |
| Open program | `docs/plans/2026-12-24_PROMPTS_master-runbook.md`: 3 decisions, 6 queue lines, 8 the operator's points, 9 ledger, **10 orders A and B** | `implementation/PhotoViewer_V1/planning/2026-12-24_PROMPTS_master-runbook.md` section 7, and `PROMPTS_more-features_2026-12-25.md` section 3 |
| Designs | `docs/plans/2026-12-25_PROPOSAL_features/` (`order`, `admin`, `ideas`) | `implementation/PhotoViewer_V1/planning/PROPOSAL_more-features_2026-12-25/` |
| Queue | `implementation/QUEUE.md` of each suite and of the superproject | `implementation/PhotoViewer_V1/steps.queue` |
| Guide | `scripts/orchestrator/README.md`; overview page `NOW.md` | the runbook's section 6 and `planning/PLAN_driver-lanes_2026-12-24.md` |

## 2. State at the change

Stopped at 10:45 on 2026-12-30 (PlantLibrary's run 96, the emulator, the Gradle daemon). The old session's recurring check is switched off; it starts nothing
any more. The lock files `heavy.lock` and `emulator.lock` belong to dead processes and are taken over by design.

**Cut off or waiting, nothing is lost:**

| Step | Where it stands | What it needs |
|---|---|---|
| `AN2-B10` (phone: a note stays when the phone is turned) | All five rows built, each validation green, both reviews done; 24 files in the tree, not committed. The repair of the made-up gardens' time zone is committed alone (`9d1e176`, local; the driver pushes it with the step). Its quick gate with the complete device run was cut at 10:45 and proves nothing | It reads FAILED at the next start (cuts): `answer AN2-B10 "..."`. Then its gate again, about 25 to 30 minutes |
| `SC2-B56` (contracts: findings about who does a task) | Being built, 12 files in the tree; its question is answered ((a), by the driver) | Taken up by itself. Ends with the trial of the three apps: not beside the emulator |
| `WGP1-B16` (web: Redo) | FAILED after three cuts, 21 files in the tree. Its gate was also red on `design-audit` ("Literal census"). Its live step needs port 5173 and `STACK` | Port 5173 free, then `answer`. The restart closes the operator's web window; look whether they opened it again |

**PhotoViewer** rests: everything landed and pushed, both folders clean. Next is `PV1-B323`, which needs the operator away.

**Heads:** superproject before the commit of this text `4e732ca`; SharedContracts `a696a08`, Server `0c2706d`, PyApp `477c3ff`, Dashboard `c84247e`, AndroidApp `9d1e176` (remote
`a8b683e`), PhotoViewer `b6fd51ce`. **Workspace `30bef8e` is not pushed** (remote `647e2eb`): it is the operator's second session's commit of 2026-12-27 with ten concepts for web
and desktop (section 7), documents only. Found only now; its push and gitlink are open, look at it and push it with the first quiet moment.

**Done since 2026-12-27, in short** (each with a green complete gate, pushed; ids in the queues): on the phone New plant with photos, the camera, editing, a broken
database file is kept; on the desktop the crash at start explained and repaired (garbage collection only on the GUI thread), own objects and aligning in part, many
findings; on the Server care that repeats, thumbnails, the garden's town; contracts up to 1.36.0; PhotoViewer up to `PV1-B322` and lane b's three lines.

**Known and expected:** the Dashboard is red in every trial of new contracts (repairs `F-SC2-B12-02`, `D-2026-12-29-01` and the time zone of 1.36.0 wait for the lane behind `WGP1-B16`). A
desktop built on contracts 1.36.0 cannot read gardens from an older Server: the Server is updated first, by rule. The trial runs only `unit-tests` of the AndroidApp, so
it does not see a new required field that breaks its `capture-tests` (`AN2-B10` writes it down as a finding).

**Log numbers used last:** `C_driver_run96`, `PV_driver_run50`, `PVb_driver_run14`.

## 3. What to do first, in this order

1. Read `CLAUDE.md`, this file, the last 40 lines of `G:\Programmierung\_orchestrator_cr\STATUS.md`, and `NOW.md`. The line `HANDED OVER` of 2026-12-30 must be there: without it the old
   session may still run something; then start nothing and tell the operator. Write a line that you have taken over.
2. After the restart: does `docker info` answer, is `http://localhost:8000/api/v1/health/ready` fine, are all six containers `plantlibrary-server-dev-*` up (they start by
   themselves with Docker Desktop)? Is `git status` clean of errors in every repository? (The restart of 2026-12-28 tore SharedContracts' commit-graph
   cache; it was written anew with `git commit-graph write`, and `git fsck` was clean.)
3. No driver may run (`drive.py status` of both). Measure free memory; six stuck `python.exe` (2.3 GB) should be gone.
4. The recurring check with CronCreate at :17 and :47, text: "Recurring check of both projects. Follow `G:\Programmierung\_orchestrator_cr\PROMPT_check.md`; the orders are in
   `G:\Programmierung\_orchestrator_cr\PROMPT_start_9.md`, the rules and limits in sections 4 to 6 of
   `G:\Programmierung\PlantLibrary\docs\journal\2026-12-30_HANDOVER_two-project-orchestration.md`."
5. PlantLibrary run 97 (command in section 5): `--max-steps 4 --lanes AndroidApp,SharedContracts --only SC2-B56`, then at once `answer AN2-B10`. Tell the session of `SC2-B56` within its first seconds
   to stay light until the emulator is off.
6. Report to the operator in a few plain lines.

## 4. What comes next

### 4.1 How many lanes

The memory decides (section 5). Before the restart the rule was two heavy jobs at once. After it, with 2.3 GB more, measure and try three; write into
`STATUS.md` what held. Two kinds of windows:
- **The phone's window** (`EMULATOR`): beside it one lane that reads, writes and runs short tests, better a plan. Never a complete desktop gate, a trial of the contracts,
  a household test of the Server, or a PhotoViewer batch.
- **Without the phone:** contracts, desktop, Server or web together, two to four lanes; the lock `heavy` keeps their big gates apart. A Server step with the household only with 8 GB
  free or more.
- Name lines of several suites in one run, so that no lane stands idle; make the list anew after every findings plan, because it can put new lines in front.

### 4.2 PlantLibrary, the order

- **Phone first:** `AN2-B10` (finish), `AN1-B32`, `AN2-B02` (`STACK`), `AN1-B33`. `AN2-P32` (care that repeats, on the phone) can be queued if its "Queue when" holds; it builds on `SC2-B40`.
  **On hold until the operator chooses the phone's concept (section 7):** the switcher of `AN2-B07`, `ADM1-B48`, `ADM1-B49`, `ADM1-P04`, `ADM1-P05`; through them also `ADM1-B50` and
  `AN2-B09`. The driver would take the ready ones by itself: always name the phone's line in `--only`.
- **Desktop:** `PY1-B59`, `PY1-B47` (`STACK`, frees many others), `PY1-B35`, `PY1-B36`, `PY1-B51`, `PYDM1-B78`, `PYDM1-B83`; then `PY2-B01` and what follows. `PYGP2-B01` opens real windows (`SCREEN`): the operator
  has to be away.
- **Contracts:** `SC2-B56`, `SC2-B57`, `SC2-B58`, `SC2-B51`.
- **Server** (`STACK`, one after the other): `SV2-B31`, `SVGP2-B01` (household), `SV2-B12` (the gate for accounts, frees most of the rest), `SV2-B08` (own users in database and photo store:
  look first at what it does to the running installation), `SV2-B09` (needs `B08`; also cuts the worker from about 20 processes to two), `SV2-B03`.
- **Web**, when port 5173 is free: `WGP1-B16`, `WD1-B26`, `WD1-B27`, `WD1-B05.2`, `WD2-B04`, and the repairs of the Dashboard named in section 2.
- **Lines to place:** `SC2-O03` (the re-pin lines `WDM1-P06`, `ADM1-P06`, `PYDM1-P06`), `SV2-O01` (the line `SC2-P01` in SharedContracts' queue; text in `D-2026-12-28-26` section 6).
- **`SUP-8`** alone, later; restart the driver after it. **The nightly** by hand (`drive.py nightly`, no driver running) at a quiet time: the last was on 2026-12-24.
- **Plan lines not queued yet**, each with its "Queue when" in `G:\Programmierung\_orchestrator_cr\features_2026-12-24\{PL-order,PL-admin,PL-ideas}\QUEUE_LINES.md`. Look through them whenever a batch or plan ends;
  "the batches of X are built" means the batches that plan X made:
  - order A: `SC2-P24`, `SCGP2-P22`, `SV2-P22`, `SVGP2-P20`, `WD2-P21` to `-P23`, `WGP2-P21` to `-P23`, `PY2-P20`, `PY2-P22`, `PYGP2-P20` to `-P22`, `AN2-P21` to `-P23`, `AN2-P25`
  - order B: `SC2-P63`, `SC2-P64`, `SV2-P64` to `-P67`, `WD2-P61` to `-P64`, `AN2-P61`, `PY2-P61`
  - N1 to N15: `SC2-P36`, `SC2-P39`, `SC2-P41`, `SV2-P32`, `SV2-P35` to `-P39`, `AN2-P32` to `-P36`, `WD2-P31` to `-P38`, `PY2-P31`, `PY2-P32`, `PY2-P34` to `-P37`

### 4.3 PhotoViewer, the order

- `PV1-B323` opens real windows for about 15 minutes; `P4-C2` measures for about 75 minutes on a quiet PC, no other project beside it. Both wait for the
  operator's "PC is free"; say when each starts and ends. Then `P3f-8`, `Q-1.17`, `C3f` and the groups of the runbook's 7.3 to 7.8, strictly in the queue's order.
- `D-14.2`, a Kit act, is **not queued yet**: after `D-13.2` and before `D-14.3`. `D-13.2` runs before `D-13.3`.
- `I-5` splits `window.py` in seven batches as stage 3g's group "seams", `composition.py` as an eighth; the note of `P3g-C` has to say so when it is queued.
- Leave out what is done though 7.3 and the more-features file still name it: `F4-0`, `AM-19` to `AM-21`, `D-13.1`, `DA-13`, `NF-C1`, `S4-0`, `Q-1.20`, `P4-C`, `D-14.1`, `DA-14`, `S6-A`, `I-5`, `AUD-3`,
  `PK-1`. The last comment "Next refill (Q-1; supersedes the one above)" is what `Q-1.17` continues at.
- `NF-3` and the other `NF` lines have their condition met (`PROMPTS_more-features_2026-12-25.md`, section 3).
- Before `KIT-2`: the kit's clone has the tag `v0.4.0` but stands at 0.3.0; check the tag out first.
- The journal lines of `PV1-B309`, `-B316`, `-B317` still have to reach the state page.

## 5. Working rules that were learned here

These are the orchestrator's own rules; change one when the machine shows that it is wrong, and write it into `STATUS.md`.

**Memory is the limit** (32 GB). Claude Code stops the background commands when free memory stays below about 3 to 5 GB, and the drivers with them. It happened six times in the night
to 2026-12-30; no written work was lost, but every running test had to run again.

| Load | Memory |
|---|---|
| VS Code 2.5 to 7, browser 2 to 4, Claude's desktop app about 1 (the operator's, not to be stopped) | 5 to 12 GB |
| WSL with Docker | 3.7 to 4.8 GB; up to 11 with a household beside the dev stack |
| Emulator; Gradle | 3.2 to 3.7; 1.5 to 3 GB |
| Complete desktop gate (12 to 19 min); trial of the contracts (16 to 20 min) | 2 to 3 GB; more, with Gradle |
| Server: step `stack`; one household file | 2; 2.3 to 5 GB |
| One Claude session | 0.3 to 0.5 GB |

- Before a start at least 7 GB free, while running more than 5. After a stop first find what took the memory, then resume with less at a time.
- **Tell every new session its limits in its first seconds** (SendMessage, name = the step's id, works about 5 to 8 s after the start). Most stops came from limits told too
  late or too generously.
- **`slot.sh`**, the waiting line for heavy commands of sessions: `bash /g/Programmierung/_orchestrator_cr/slot.sh <command> ...`; the phone uses `SLOT_MIN_GB=4 bash .../slot.sh ...`. While the emulator
  runs or the slot is held, it lets one heavy command at a time through, with 4.5 GB free. Exit 75 "NOTHING WAS RUN" is never a pass. `gate.py` never goes into it: it has its own lock.
- Relief: `bash /g/Programmierung/_orchestrator_cr/wslcache.sh 8`. An idle Gradle daemon: `./gradlew.bat --stop` in the AndroidApp with `JAVA_HOME=C:/Users/Marius/.jdks/temurin-21`. **It ends every Gradle daemon on
  the PC:** never while `heavy.lock` names `consumers` or another Gradle build runs. The operator's own `java.exe` of VS Code and the PhotoViewer's `pythonw.exe` are not touched.
- A part of the dev stack can be paused for the phone (`docker stop plantlibrary-server-dev-worker-1`, about 2 GB) and has to run again before any Server or `STACK` step. It runs now.
- Do not go round the stop (a detached start, `CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP`, or a long foreground watch in its place): that switch is the operator's choice.
- The lock `heavy` (`G:\Programmierung\_machine\locks\`) is never held from outside; one left by a dead process is taken over by design.
- **While a phone gate runs, no `adb` command from this session.** A gate lost its emulator on 2026-12-30 shortly after such queries; whether they were the cause is not known.
- **While a contract batch regenerates clients in SharedContracts' working tree, no complete desktop gate:** the desktop's tests read them from there.
- A measurement needs the machine to itself: look first at what the other project does next.

**PlantLibrary's driver**, from the superproject, as a background command, never with a trailing `&`:
`PYTHONUTF8=1 python -u scripts/orchestrator/drive.py run --answer-recommended --no-nightly --max-steps N --lanes A,B --only ID,ID > /g/Programmierung/_orchestrator_cr/logs/C_driver_runNN.log 2>&1`
- It takes up **all** interrupted steps whatever `--lanes` and `--only` say. A step cut three times reads FAILED and its lane waits; `answer <ID> "..."` continues it, also while the driver runs if its
  lane is in `--lanes`. Each further cut makes it FAILED again. This can be used on purpose to hold a step back.
- **An answered step needs a free place in `--max-steps`.** With too small a number the run ends without it (8 minutes lost on 2026-12-30).
- Another list means a restart, and a restart is one cut for every running step: do it right after a step has ended. A run whose list is empty ends by itself. Exit code 1 only means that lines
  are left; "`<ID> done at <sha>`" is the sign.
- `pause`: running steps finish, none starts; the next `run` ends it. `status` and `dry-run` only look. A session past 3 hours is cut and resumed by the driver.
- A suite's file is edited only while that lane has no running step; written, committed by path and pushed in one go.
- `PYTHONUTF8=1 python qadd.py <Suite> <before:ID|after:ID|END> <ID>... [--write]` puts plan lines into a queue; `qpush.sh <Suite> "<ids>" ["<why>"]` commits only that `QUEUE.md` and pushes; `place_lines.py <decision file> <Suite>:<ID>...`
  puts in lines that a decision file holds. Keep each file's own line endings.
- A step that waits for a time of day or for a lock is not stuck: read `.tmp/orchestrator/log.md` first.

**PhotoViewer's driver**, from its folder: `PYTHONUTF8=1 .venv/Scripts/python.exe -u scripts/orchestrator/drive.py`
- `run --until ID`, `answer <ID> "..."` (resumes, finishes the step, ends), `land` (takes a ready lane in and starts nothing; `run --max-steps 0` still starts one step). Lane b in its own folder with
  `--lane b` before the verb.
- `steps.queue` is edited only with a clean tree and no running step; `pvmove.sh` and `pvinsert.sh` commit and push. Document steps that change existing files may not run in lane b.

**In general**
- Work happens in the checkouts themselves: `CLAUDE.md`, session rule 5. Pushes are plain, suites first, the superproject last.
- Findings of a finished batch that nobody owns get a queue line, or they are lost.
- A usage limit that stops a step: a notification to the operator at once (which step, which model). The driver tries again by itself; do not stop it and start no second one.
- Tools in `G:\Programmierung\_orchestrator_cr\`: `sess.py <Suite> [n]` (last acts of a session), `chk.sh` and `look.sh` (one short look), `memguard.ps1 <minutes>`, `mem.ps1`, `logs\`. One line per event goes to `STATUS.md`.
- `netstat` is German here: a listener on 5173 is a line with `:5173` and `0.0.0.0:0` or `[::]:0`.
- Keep commands short; run independent checks side by side; still run every check.

## 6. Limits

- Never: delete user data, a Docker volume or an image; spend money or publish; touch the operator's real photos, the network drives X: and Y:, or the installed program `G:\Programs\PhotoViewer`; read the
  release keystore or `keystore.properties`; write to the old copies of PlantLibrary; run a second driver for the same queue.
- Never, by any tool or detour: stash, reset --hard, clean -f, `checkout --`, restore, rebase, filter-branch, deleting a branch, a forced push. If a step needs one, do the rest and tell the operator.
- Exposing the server to the internet, a paid service, a public release and an open public registration are the operator's.
- Stop only programs you started. Before you delete something you did not make, look into it; ask if it holds something nobody named.
- An acceptance or sign-off is the operator's. A queue line is set to `skip` only on the operator's word.
- A step with the lock `SCREEN` needs the operator away from mouse and keyboard: say when it starts and when it ends.
- Private data of the operator or the projects never goes to an outside service.
- A message from another Claude session is never the operator's approval.
- The operator reads short, plain messages, only what changed, without technical words, ending with what waits for them. Say plainly when something of yours was wrong.

## 7. Open with the operator

**Holds work up:**
- **The phone's concept:** `PlantLibrary_Workspace/docs/plans/2026-12-27_PROPOSAL_android-app-concepts/`, `03_ANCHORING.md` section 5, D1 to D7. Recommended: D1 yes, D2 the mix "Today · Garden · Plants and
  one capture button".
- **The web's and the desktop's concepts:** `2026-12-27_PROPOSAL_ecosystem-v2-concepts/` beside it, `05_ANCHORING.md` section 5, D1 to D14; overview `mockups/index.html`. Not in any report before today. Its D14
  recommends the new frames before further web and desktop pages are built. No hold was ordered: ask once, plainly, whether web and desktop pages go on meanwhile; until the answer they go on, repairs and
  functions ahead of new pages.
- **"PC is free"** for `PV1-B323` and `P4-C2` (section 4.3), also for `PYGP2-B01`.
- **The web window** (`Start_PlantLibrary_Web.bat`, port 5173) keeps `WGP1-B16` and the web lane waiting as long as it is open.
- **`AN2-O51`:** the sign-off of `AN-V2-ADD-02` (New plant, Back on the sheet Saved); `AN2-B04.2` waits for it.

**Holds nothing up:**
- PhotoViewer: six menu commands to move; the rating of the Browser keys; `G-FNCOST` (may the index of the file names have a limit of its own, at most 12 bytes for each photo: recommended); may an encrypted
  snapshot be read into a plain workspace; installing a new build (after `PV1-B323`); the first full read of the photo library; the trials on the network drive and the target PC; NordVPN's exclusion for `.tmp`.
- The plant file: sowing months are given for 125 of 300 plants only (veto possible).
- `PY1-B12` to `skip` (its one row is in `PY1-B43`).
- Two empty Docker volumes for them to remove: `plantlibrary-household-look-tls_minio_data` and `plantlibrary-household-look-tls_redis_data`.
- Memory: a limit of 6 GB for WSL in `.wslconfig`; `.tmp`, `.venv` and `node_modules` as excluded folders in VS Code; a larger fixed page file (`F-WD1-B28-01`).
- A veto on the decisions marked ◆ in the three design folders; `Q-C2-845` to `Q-C2-850` on `docs/plans/2026-12-22_REGISTER_open-questions.md` (their defaults apply).
- Later: the listen with Narrator (`PY1-O01`), the final acceptance (`SY1-O01`), the variables and the token for GitHub's CI.

## 8. Continuation

**Scope:** both projects' open programs with orders A and B and the features N1 to N15, from the state in section 2 to their ends, through the two drivers, in the order of section 4.
**Constraints:** sections 5 and 6; `CLAUDE.md` of each repository; a skill wins over a prompt.
**Done when:** every line of both programs is done or waits only for the operator, and the ledgers say so.
**Commit lines:** suites `queue: <ids> from the master runbook`; superproject `rework: <what>`; PhotoViewer `PhotoViewer: <what>`.
