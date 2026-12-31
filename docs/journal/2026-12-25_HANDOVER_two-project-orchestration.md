# HANDOVER — orchestration of PlantLibrary and PhotoViewer (2026-12-25)

*For the next orchestrating session (Opus 5.6, high). Written by the session that led both projects from 23:02 on 2026-12-24, on
the operator's word of 2026-12-25: "The new orchestrator session should do the same task you did here, follow the same plan and the
same instructions." It replaces `2026-12-24_HANDOVER_two-project-orchestration.md`, which is background. Status is kept in the
queue files, `NOW.md` and the ledgers; section 2 is only the moment of the change.*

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

## 2. State at the change

Written at 11:23 on 2026-12-25.

**Both projects are quiet:** no driver runs, no machine lock is held, no question waits, everything finished is pushed.

- **PlantLibrary:** done today among others `SC2-B07` (`0df7beb`, harvest and tags in the contract), `SC2-B08` (`7595850`, shared gardens announced),
  `SV2-B10` (`7342dea`, the Server's harvest part), `PY1-B41` (`26edb2a`, drawings stay on the plan). All four V2 packages exist. No step is
  interrupted. Startable by `drive.py status`: `SV2-B11`, `SCGP2-B01`, `AN1-B27`; also `PY1-B42`, whose requirement `PY1-B41` is done.
- **PhotoViewer, main lane:** done today among others `PV1-B311` (`bcc1d44d`) and the plan `P3f-7d` (`3a7f99fd`). Next is `PV1-B312`. Clean and pushed.
- **PhotoViewer, lane b:** `PV1-B308` was cut off at about 10:31 on 2026-12-25 for want of memory and stands as `running`. Its work lies
  uncommitted in `G:\Programmierung_PhotoViewer\PhotoLane_b` (3 files changed, 7 new): keep it. Go on with
  `drive.py --lane b answer PV1-B308 "<what happened, go on>"`; the lane is four commits behind main, all of the queue or a plan.
- `git status` of the PyApp names 64 design files as modified: only stale stat entries, no changes.
- Last log numbers used: `C_driver_run20`, `PV_driver_run20`, `PVb_driver_run6`.
- The old session's recurring check is switched off; it starts nothing any more.

Heads on the remotes:

| Repository | Commit |
|---|---|
| superproject, before the commit of this text | `a77d8725` |
| Workspace | `aed76f2c` |
| SharedContracts | `5e5f7c0f` |
| Server | `449a964f` |
| PyApp | `9742f926` |
| Dashboard | `7e413511` |
| AndroidApp | `0d80b9d9` |
| PhotoViewer | `7004dee1` |

## 3. What to do first, in this order

1. Read `CLAUDE.md`, this file, the last 30 lines of `G:\Programmierung\_orchestrator_cr\STATUS.md`, and `NOW.md`. Write a line to
   `STATUS.md` that you have taken over.
2. Make sure that no driver runs (`drive.py status` of both projects), that `docker info` answers, and how much memory is free.
3. The recurring check with CronCreate at :17 and :47, text: "Recurring check of both projects. Follow
   `G:\Programmierung\_orchestrator_cr\PROMPT_check.md` (rules and limits: sections 5 and 6 of this file, by its full path)".
4. Start the work by section 5's rule of one building project. Recommended first window: PhotoViewer builds (`PV1-B308` in lane b,
   `PV1-B312` in the main lane), and beside it PlantLibrary only plans, one or two at a time: `SC2-P61`, `SC2-P04`, `SVGP1-P01`,
   `ADM1-P02`. Then PlantLibrary's next build round (section 4) while PhotoViewer plans or rests.
5. Report to the operator in a few plain lines.

## 4. What comes next

**PlantLibrary, the build round for order A**
- Desktop: `PY1-B42` (tags), `PY1-B43` (the garden list), `PYGP1-B24`, then the plan `PYGP1-P02`.
- Contracts: `SC2-B09`, `SC2-B10`, `SC2-B11`, the design steps `SC2-B04` to `SC2-B06`, `SCGP2-B01` to `SCGP2-B04` (objects, align).
- Server: `SV2-B11` (tag and label codes), `SV2-B07` to `SV2-B09`, `SV2-B12` to `SV2-B14` (the Administration's ground), `SV2-B15`, `SV2-B16`
  (several gardens, invitations). All of them take `STACK`, so one after the other.
- Web: `WGP1-B15`, `WD1-B25` to `WD1-B27`, then `WD2-B04` and `WGP2-B01` to `WGP2-B04`.
- Phone, the operator's main use: `AN1-B25`, `AN1-B28`, `AN1-B29`, `AN2-B01`, `AN2-B03`, `AN2-B04`, then `AN2-B05` to `AN2-B07`. They need
  `EMULATOR`: a time window of their own.

**PlantLibrary, plan lines still to be put into the queues,** each when its "Queue when" in the runbook holds (`qadd.py`, `qpush.sh`):
`SV2-P22` after the batches of `SV2-P61`; `SC2-P24` after `SV2-P22`; `SV2-P33`, `SV2-P34`, `SV2-P01`, `SV2-P03`; `WGP2-P21` after the batches of `WGP1-P04`;
`AN2-P21`, `AN2-P22`, `AN2-P23`, `AN2-P25`, `AN2-P31`; `WD2-P21`, `WD2-P22`; `PY2-P20`, `PY2-P21`; the further lines of the admin part and the ideas.
In the queues already and free to run: `SC2-P61`, `SC2-P04`, `SVGP1-P01`, `ADM1-P02`, `AN1-P04`, `PY1-P10`, `PY1-P04`, `PY1-P08`, `PYDM1-P02`.

**PlantLibrary, the rest:** `SUP-8` starts by itself after `PY1-P11` and its batches; restart the driver after it. The night run is started by
hand (`drive.py nightly`, no driver running); after a green night the three `WGP1-P02` lines leave `scripts/orchestrator/nightly_baseline.txt`.

**PhotoViewer**
- Main lane, in the queue's order: `PV1-B312` (a rescan misses a folder made just before), `E-6.2`, `P3f-7b`, `P3f-7c`, `P3f-7e` (three findings
  of `PV1-B311`), `P3f-8` and its batches, `Q-1.17`; then stage 3f closes (`C3f`) and the groups of the runbook's 7.3 to 7.8.
- Lane b: `PV1-B308`, `PV1-B309`, then `drive.py land` on main. The lane's trial is green (`journal/2026-12-25_lane-b-trial.md`).
- `AM-21` directly after `AM-20`, `HV-1` in its changed form, the `NF` lines: `PROMPTS_more-features_2026-12-25.md`, section 3.
- Before `KIT-2`: the kit's clone has the tag `v0.4.0` but stands at 0.3.0; check the tag out first.

## 5. Working rules that were learned here

These are the orchestrator's own rules; change one when the machine shows that it is wrong, and write it into `STATUS.md`.

**Memory is the limit** (32 GB, of which VS Code takes 5 to 7 GB and Docker about 4.5 GB). Claude Code stops the background
commands of an idle session when memory is critically low, and the drivers with them. It happened many times; no work was lost.
- **One project builds at a time.** Beside one project's batches the other runs one plan, two at most. Never five sessions and a contract check.
- **Bounded runs only,** never an open-ended driver: `--max-steps N` with `--only`, or `--until ID`.
- Before a start: at least about 7 GB free. After a stop: first find what took the memory, then resume, less at a time.
- An `EMULATOR` batch gets a window of its own.
- Do not go round the stop (a detached start, `CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP`): that switch is the operator's choice.
- The machine-wide lock `heavy` (`G:\Programmierung\_machine\locks\`) keeps the big test runs apart: PhotoViewer's gate, the gates of PyApp,
  Dashboard and AndroidApp (the driver's and since `bb4f8b8` a session's own), and the check of a contract with the three apps. That check
  runs one app after the other since `08d6d76` (about 8 minutes). The lock does not make room for more sessions. Never hold it from outside.

**PlantLibrary's driver** (`python -u scripts/orchestrator/drive.py`, from the superproject)
- `run --answer-recommended --no-nightly --max-steps N --only ID,ID`. It takes up **all** interrupted steps whatever `--only` and `--lanes`
  say; `--max-steps 0` takes them up and starts nothing new. After a change of the driver's own code it has to be started again.
- A suite's file is edited only while that lane has no running step; written, committed by path and pushed in one go.
- `PYTHONUTF8=1 python qadd.py <Suite> <before:ID|after:ID|END> <ID>... [--write]` puts plan lines into a queue with all agreed changes, checked with
  the driver's parser; without `--write` it only shows them. `qpush.sh <Suite> "<ids>"` commits only that `QUEUE.md` and pushes; put your own
  session's link into its trailer first. Queue files and runbook have CRLF: a script keeps the file's own line endings.
- A step that waits for a time of day, or for a lock, is not stuck: read `log.md` before you say so.

**PhotoViewer's driver** (`.venv/Scripts/python.exe -u scripts/orchestrator/drive.py`, with `PYTHONUTF8=1`)
- `run --until ID`, `run --max-steps N`; lane b the same in its own folder with `--lane b` before the verb. When main brought a new driver or gate the
  lane's driver ends once and says so: start it again. It never pushes; `land` on main brings its work in (a gate of about 8 minutes).
- A step that was cut off: `answer <ID> "<what happened, and go on>"`. It resumes that session, finishes the step and then ends.
- The gate uses 4 workers since `25465194`; the full one takes 17 to 30 minutes.

**In general**
- Work happens in the checkouts themselves: `CLAUDE.md`, session rule 5. Pushes are plain, suites first, the superproject last.
- Findings of a finished batch that nobody owns get a queue line, or they are lost.
- Logs: `G:\Programmierung\_orchestrator_cr\logs\` (`C_driver_run<n>.log`, `PV_driver_run<n>.log`, `PVb_driver_run<n>.log`); section 2 names the last
  numbers. One line per event goes to `STATUS.md`.
- Keep commands short; split long independent checks; still run every check.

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

## 7. Open with the operator (nothing waits for it now)

- From orders A and B: a veto on the decisions marked ◆ in the three design folders; the six questions `Q-C2-845` to `Q-C2-850` on
  `docs/plans/2026-12-22_REGISTER_open-questions.md` (their defaults apply).
- `PY1-B12` can be set to `skip` (its one row is in `PY1-B43`): needs the operator's word.
- Memory: closing VS Code windows that are not needed would help most. The switch that turns the stop off was named and not recommended.
- From before: the listen with Narrator (`PY1-O01`) and the final acceptance (`SY1-O01`), both later; the variables and the token for GitHub's
  CI; three empty anonymous Docker volumes; installing a new PhotoViewer build; the first full read of the photo library; the trials on
  the network drive and the target PC; NordVPN's exclusion for PhotoViewer's `.tmp`.

## 8. Continuation

**Scope:** both projects' open programs with orders A and B, from the state in section 2 to their ends, through the two drivers.
**Constraints:** sections 5 and 6; `CLAUDE.md` of each repository; a skill wins over a prompt.
**Done when:** every line of both programs is done or waits only for the operator, and the ledgers say so.
**Commit lines:** suites `queue: <ids> from the master runbook`; superproject `rework: <what>`; PhotoViewer `PhotoViewer: <what>`.
