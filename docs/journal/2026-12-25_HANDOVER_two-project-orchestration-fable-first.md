# HANDOVER — orchestration of PlantLibrary and PhotoViewer, Fable steps first (2026-12-25, night)

*For the next orchestrating session (Opus 5.6, high). Written by the session that led both projects from 11:23 on 2026-12-25, on the
operator's word: "the new orchestration should continue the same task as you did with the same instruction." It replaces
`2026-12-25_HANDOVER_two-project-orchestration.md`, which is background. Status is kept in the queue files, `NOW.md` and the ledgers;
section 2 is only the moment of the change.*

## 1. The orders you carry out

**The order of 2026-12-24, in short:** lead both projects unattended for the next days; audit both (done and adopted); have the
improvements and new features planned and built, as much in parallel as the machine carries; Fable 5.2 at xhigh where a wrong
judgment costs much. "For Questions choose the recommended option or run analysis sessions to find an answer on your own."
Committing and pushing are allowed; plans, runbooks and all project files may be changed; own ideas are welcome.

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

The design sessions of both orders are finished and their results adopted. What is left is to plan the remaining queue lines and to
build. Orders A and B go ahead of other V2 work.

| | PlantLibrary | PhotoViewer |
|---|---|---|
| Folder | `G:\Programmierung\PlantLibrary` (superproject `master`, six suites on `main`) | `G:\Programmierung_PhotoViewer\Photoviewer` (`main`); second lane `G:\Programmierung_PhotoViewer\PhotoLane_b` |
| Open program | `docs/plans/2026-12-24_PROMPTS_master-runbook.md`: 3 decisions, 6 queue lines, 8 the operator's points, 9 ledger, **10 orders A and B** | `implementation/PhotoViewer_V1/planning/2026-12-24_PROMPTS_master-runbook.md` section 7, and `PROMPTS_more-features_2026-12-25.md` section 3 |
| Designs | `docs/plans/2026-12-25_PROPOSAL_features/` (`order`, `admin`, `ideas`) | `implementation/PhotoViewer_V1/planning/PROPOSAL_more-features_2026-12-25/` |
| Queue | `implementation/QUEUE.md` of each suite and of the superproject | `implementation/PhotoViewer_V1/steps.queue` |
| Guide | `scripts/orchestrator/README.md`; overview page `NOW.md` | the runbook's section 6 and `planning/PLAN_driver-lanes_2026-12-24.md` |

**The operator's words of 2026-12-25, evening, on the Fable steps:**

> I plan to use a Fable reset soon to get my limit down and I get back all the usage I spent on Fable so it makes sense to move these sessions forward if possible.

> I want to use the reset when we nearly reach 100% so maybe tomorrow. Let's focus on Fable batches now and if some small opus batches are required first,nee can do this as well. Other batches that wait for other work coming in the next day could be switched later but then you can ask me again.

> If there are no other fable batches to start directly or fable batches that require only small opus batches, pause the work and let me decide on how to continue.

> I will decide tomorrow when starting the new orchestrator if I still focus on Fable batches and still run more fable chains or if we continue work on the products as before.

So: **both projects are paused until the operator has decided** (section 3, step 4). No plan is switched from Opus to Fable without asking.

## 2. State at the change

Written at 01:25 on 2026-12-26, after the last approved Fable step.

**Both projects are quiet and paused on the operator's word:** no driver runs, no lock is held, no question waits, no step is cut off, everything
finished is pushed. The old session's recurring check is switched off; it starts nothing any more.

- **The approved Fable steps are all done:** `SCGP2-P20` (`9c246c1`, own plan objects), `D-13.1` (`148f1878`, design drafts of the new window), `DA-13`
  (`b62f32f1`, the drafts judged: 40 approved, 19 changed, 2 added, `D-2026-12-26-01`), `NF-C1` (`c4f67531`, the copy into a library, `D-2026-12-26-04`).
  Before and between them `PV1-B315` (`890eb522`), `F4-0` (`e2216d27`), `AM-19` (`1b7a41d6`), `AM-20` (`caa07f06`), `AM-21` (`fa3902b4`).
- **PlantLibrary:** startable by `drive.py status`: `AN1-P52`, `WGP1-B15`, `PY1-B42`, `SV2-B17`, `SC1-P52`.
- **PhotoViewer, main lane:** next in the queue is `PV1-B314`. By `DA-13` the Kit act `D-13.2` (menu C-34, changes to C-24 and C-31) runs before
  `D-13.3`. With `AM-20` and `AM-21` done, the plan lines `S6-A` and `PK-1` have their first condition met; look at the lanes' plan, section 7, for the rest.
- **PhotoViewer, lane b:** clean, `PV1-B309` is next; it is 47 commits behind main and takes them in at its start.
- `git status` of the PyApp names 64 design files as modified: only stale stat entries, no changes.
- Last log numbers used: `C_driver_run30`, `PV_driver_run29`, `PVb_driver_run7`.

Heads on the remotes: superproject before the commit of this text `593bbffe`, Workspace `aed76f2c`, SharedContracts `fd935536`, Server `cf926be9`, PyApp
`70996b1c`, Dashboard `7e413511`, AndroidApp `cdd2a9f3`, PhotoViewer `ccaf0502`.

Done by this session on 2026-12-25, all pushed:
- PlantLibrary: the plans `SC2-P61`, `SC2-P04`, `SVGP1-P01`, `ADM1-P02`, `PYGP1-P02`, `PY1-P54`, `SV1-P52`, `SCGP2-P20` (Fable, own plan objects); the
  builds `SCGP2-B01`, `SCGP2-B02`, `SV2-B11`, `SV2-B07`, `PYGP1-B24`, `AN1-B27`, `AN1-B25`, `AN1-B28`, `AN1-B29`. The phone's base for the new-plant
  page is complete.
- PhotoViewer: `PV1-B308` (landed), `PV1-B312`, the plans `P3f-7b`, `P3f-7c`, `P3f-7e`.

## 3. What to do first, in this order

1. Read `CLAUDE.md`, this file, the last 30 lines of `G:\Programmierung\_orchestrator_cr\STATUS.md`, and `NOW.md`. Look for `HANDED OVER`: without
   it the old session may still run a driver, and then you start none and tell the operator. Write a line that you have taken over.
2. Make sure that no driver runs (`drive.py status` of both projects), that `docker info` answers, and how much memory is free (`look.sh`).
3. The recurring check with CronCreate at :17 and :47, text: "Recurring check of both projects. Follow
   `G:\Programmierung\_orchestrator_cr\PROMPT_check.md` (rules and limits: sections 5 and 6 of this file, by its full path)".
4. **Take the operator's decision:** more Fable steps first (4.1), or the products as before (4.2). If the start prompt or their first
   message says it, go on with it. If not, ask once, in a few lines with a recommendation, and start no step until they answer; the
   check only watches meanwhile.
5. Report to the operator in a few plain lines.

## 4. What comes next

### 4.1 If the operator wants more Fable steps

PlantLibrary has no Fable line left in any queue or plan. PhotoViewer has three, all later in its program:

| Order | Fable step | What has to run before it | How near |
|---|---|---|---|
| 1 | the cut of the search (stage 4), and probably its design drafts | `AM-19` is done; `S4-0` (Opus, a document step) and `Q-1.20` (Sonnet). `S4-0` writes the loop and names the cut's model; the runbook expects Fable | **near**: two small steps. Two reservations: `S4-0`'s block also reads the close register of stage 3f and the consolidation's record, which do not exist yet, so its queue line has to say that it uses what there is and names what is missing; and the cut measures the file-name index at size L, which needs the machine to itself |
| 2 | the first row of `HV-1` (which facts each photo has recorded) | stage 3f's rest (`PV1-B314`, `PV1-B313`, `E-6.2`, `P3f-8` and its batches, `Q-1.17`, `C3f`), then `I-3`, `I-4`, `OP-A`, `P-CONS` and its colour-profile batch, then the plan `HV-1` | far: days of Opus work |
| 3 | `P3g-C`, the cut of the new window | all of row 2's steps up to all batches of `P-CONS`, then `I-5`, `Q-1.19`, `D-13.2`, `D-13.3` | far |

Three plans stand on Opus and could be switched to Fable, **only after asking the operator when one is ready:**
- `SV2-P22` (registration and the reset link): needs `SC2-B09`, `SC2-B10` and the Server's `SV2-B08`, `SV2-B09`, `SV2-B12` to `SV2-B14` built. Seven builds.
- `SV2-P64` (the Administration's acts: block, remove, invite): needs `SV2-P63` (its condition is met) and `SV2-P22` with its batches.
- `P-CONS` (PhotoViewer's consolidation): needs `C3f`, `I-3`, `I-4` and `OP-A`.

### 4.2 If the products go on as before

Orders A and B go ahead of other V2 work. `drive.py status` names what is startable.

**PlantLibrary**
- **Phone, the operator's main use, a window of its own:** `AN2-B01`, `AN2-B03`, `AN2-B04`, then `AN2-B05` to `AN2-B07`; the plan `AN1-P52` (findings).
  Before it, with the lane idle: `kotlin.compiler.execution.strategy=in-process` in the AndroidApp's `gradle.properties` (about 2 GB less), with its
  gate, commit and push.
- Desktop: `PY1-B42`, `PY1-B44`, `PY1-B43`.
- Contracts: `SC2-B09` to `SC2-B11`, `SC2-B04` to `SC2-B06`, `SCGP2-B03` to `SCGP2-B06` (own objects, align).
- Server, all with `STACK`, one after the other: `SV2-B17`, `SV2-B08`, `SV2-B09`, `SV2-B12` to `SV2-B16`.
- Web: `WGP1-B15`, `WD1-B25` to `WD1-B27`, then `WD2-B04`, `WGP2-B01` to `WGP2-B04`.
- Plans in the queues, free to run: `SC1-P52`, `AN1-P04`, `PY1-P10`, `PY1-P04`, `PY1-P08`, `PYDM1-P02`, `PYDM1-P03`, `PY1-P11` (then `SUP-8`; restart the driver
  after it).
- Plan lines still to be put into the queues when their "Queue when" holds (runbook section 10, `qadd.py`, `qpush.sh`). Met now: `SV2-P63`, `SV2-P33`,
  `AN2-P31`, `PY2-P33`. Not yet: `SV2-P22`, `SC2-P24`, `SV2-P34`, `SV2-P01`, `SV2-P03`, `WGP2-P21`, `AN2-P21`, `AN2-P22`, `AN2-P23`, `AN2-P25`, `WD2-P21`, `WD2-P22`,
  `PY2-P20`, `PY2-P21`, and the further lines of the admin part and the ideas.
- The night run by hand (`drive.py nightly`, no driver running); after a green night the three `WGP1-P02` lines leave
  `scripts/orchestrator/nightly_baseline.txt`.

**PhotoViewer**
- Main lane: `PV1-B314`, `PV1-B313`, `E-6.2`, `P3f-8` and its batches, `Q-1.17`, then `C3f` and the groups of the runbook's 7.3 to 7.8. The document
  steps `F4-0`, `AM-19`, `D-13.1`, `DA-13`, `AM-20`, `AM-21`, `NF-C1` were brought forward and are done: leave those lines out when 7.3 and the more-features file are
  queued. The last comment "Next refill (Q-1; supersedes the one above)" is what `Q-1.17` continues at.
- Now that `AM-21` and `NF-C1` are done: `NF-3` and the other `NF` lines, `S6-A`, `PK-1` (`PROMPTS_more-features_2026-12-25.md` section 3, the runbook's 7.8).
- Lane b: `PV1-B309`, then `drive.py land` on main.
- Before `KIT-2`: the kit's clone has the tag `v0.4.0` but stands at 0.3.0; check the tag out first.

## 5. Working rules that were learned here

These are the orchestrator's own rules; change one when the machine shows that it is wrong, and write it into `STATUS.md`.

**Memory is the limit** (32 GB). Claude Code stops the background commands of an idle session when memory is short, and the drivers with
them. It happened five times on 2026-12-25; no work was lost.
- The stop can come at a steady 4.8 GB free. Before a start: at least 7 GB free; while running: keep more than 5 GB.
- **The phone alone reaches the limit** (emulator about 4 GB, Gradle and Kotlin about 4 to 5 GB): nothing runs beside an `EMULATOR` batch.
- **After every phone step, also after a stop, end Gradle:** `./gradlew.bat --stop` in the AndroidApp with
  `JAVA_HOME=C:/Users/Marius/.jdks/temurin-21`. Its idle processes kept 5.3 GB. Only when no phone step runs.
- `wslcache.sh` gives back what WSL keeps as file cache; harmless beside a running step.
- A contract batch (SharedContracts) ends with the try of the three apps: at most one other session beside it. `SV2-B08` and `SV2-B09`: only plans
  beside them (WSL rose to 11 to 13 GB).
- One project builds at a time, beside it one plan, two at most. Bounded runs only (`--max-steps N` with `--only`, or `--until ID`).
- After a stop: first find what took the memory, then resume, less at a time. Never start work on the condition "the driver is gone": it may
  have been stopped for memory.
- Do not go round the stop (a detached start, `CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP`): that switch is the operator's choice.
- The machine-wide lock `heavy` (`G:\Programmierung\_machine\locks\`) keeps the big test runs apart. Never hold it from outside.

**PlantLibrary's driver** (`PYTHONUTF8=1 python -u scripts/orchestrator/drive.py`, from the superproject)
- `run --answer-recommended --no-nightly --max-steps N --only ID,ID`. It takes up **all** interrupted steps whatever `--only` says; `--max-steps 0`
  takes them up and starts nothing new. Exit code 1 only means that lines are left; "`<ID> done at <sha>`" in the log is the sign.
- A suite's file is edited only while that lane has no running step; written, committed by path and pushed in one go.
- `PYTHONUTF8=1 python qadd.py <Suite> <before:ID|after:ID|END> <ID>... [--write]` puts plan lines into a queue with all agreed changes; `qpush.sh <Suite>
  "<ids>"` commits only that `QUEUE.md` and pushes. Put your own session's link into the trailers of `qpush.sh`, `pvmove.sh` and `pvinsert.sh` first. Queue files and
  runbook have CRLF: keep the file's own line endings.
- `plseq.sh <log no> <ID>...` runs steps strictly one after the other; a file `STOP_plseq` ends the row after the running step.
- A step that waits for a time of day, or for a lock, is not stuck: read `log.md` before you say so.

**PhotoViewer's driver** (`PYTHONUTF8=1 .venv/Scripts/python.exe -u scripts/orchestrator/drive.py`, from its folder)
- `run --until ID`, `run --max-steps N`; lane b in its own folder with `--lane b` before the verb. A ready lane is landed by the main driver at its
  start. When main brought a new driver or gate the lane's driver ends once and says so: start it again.
- A step that was cut off: `answer <ID> "<what happened, and go on>"`. It resumes that session, finishes the step and then ends.
- `steps.queue` is edited only with a clean tree and no running step; `pvmove.sh <ID> before|after <ID> "<why>"` moves one line, `pvinsert.sh <file> <ID> "<why>"` puts
  new lines before `<ID>`; both commit and push.
- Document steps that change existing files (`F4-0`, the `AM` steps) may not run in lane b.

**In general**
- Work happens in the checkouts themselves: `CLAUDE.md`, session rule 5. Pushes are plain, suites first, the superproject last.
- Findings of a finished batch that nobody owns get a queue line, or they are lost.
- Tools and logs: `G:\Programmierung\_orchestrator_cr\` (`look.sh`, `mem.ps1`, the scripts above, `logs\`). One line per event goes to `STATUS.md`.
- Keep commands short; run independent checks side by side; still run every check.

## 6. Limits

- Never: delete user data, a Docker volume or an image; spend money or publish; touch the operator's real photos, the network drives
  X: and Y:, or the installed program `G:\Programs\PhotoViewer`; read the release keystore or `keystore.properties`; write to the old
  copies of PlantLibrary; run a second driver for the same queue.
- Never, by any tool or detour: stash, reset --hard, clean -f, `checkout --`, restore, rebase, filter-branch, deleting a branch,
  a forced push. If a step needs one, do the rest and tell the operator.
- Exposing the server to the internet, a paid service, a public release and an open public registration are the operator's.
- Stop only programs you started. Before you delete something you did not make, look into it; ask if it holds something nobody named.
- An acceptance or sign-off is the operator's. A queue line is set to `skip` only on the operator's word (given for `PYDM1-O01` and
  `PY1-B10.2`, both done).
- A step with the lock `SCREEN` needs the operator away from mouse and keyboard: say when it starts and when it ends.
- Private data of the operator or the projects never goes to an outside service.
- The operator reads short, plain messages, only what changed. Say plainly when something of yours was wrong.

## 7. Open with the operator (nothing waits for it, except the first point)

- **How to go on: more Fable steps or the products** (section 3, step 4). They were told at 01:25 on 2026-12-26 that the
  last approved Fable step is done and the Fable reset can be used.
- A veto on what `DA-13` and `NF-C1` answered for them (`D-2026-12-26-01`, `D-2026-12-26-04`): icons, type, greyed-out entries, the copy's readings.
- Memory, asked on 2026-12-25 and not answered: a limit of 6 GB for WSL in `.wslconfig` with one restart of Docker; `.tmp`, `.venv` and `node_modules` as
  excluded folders in the VS Code user settings (Pylance held up to 6 GB); closing VS Code windows that are not needed.
- `PY1-B12` can be set to `skip` (its one row is in `PY1-B43`): needs the operator's word.
- From orders A and B: a veto on the decisions marked ◆ in the three design folders; the questions `Q-C2-845` to `Q-C2-850` on
  `docs/plans/2026-12-22_REGISTER_open-questions.md` (their defaults apply).
- From before: the listen with Narrator (`PY1-O01`) and the final acceptance (`SY1-O01`), both later; the variables and the token for GitHub's
  CI; three empty anonymous Docker volumes; installing a new PhotoViewer build; the first full read of the photo library; the trials on
  the network drive and the target PC; NordVPN's exclusion for PhotoViewer's `.tmp`.

## 8. Continuation

**Scope:** both projects' open programs with orders A and B, from the state in section 2 to their ends, through the two drivers, in the order
the operator chooses in section 3, step 4.
**Constraints:** sections 5 and 6; `CLAUDE.md` of each repository; a skill wins over a prompt.
**Done when:** every line of both programs is done or waits only for the operator, and the ledgers say so.
**Commit lines:** suites `queue: <ids> from the master runbook`; superproject `rework: <what>`; PhotoViewer `PhotoViewer: <what>`.
