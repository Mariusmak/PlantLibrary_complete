# HANDOVER — orchestration of PlantLibrary and PhotoViewer (2026-12-27, night)

*For the next orchestrating session (Opus 5.6, high). Written by the session that led both projects from 12:17 on 2026-12-26, on the operator's
word (section 1). It replaces `2026-12-25_HANDOVER_two-project-orchestration-fable-first.md`, which is background. Status is kept in the queue files,
`NOW.md` and the ledgers; section 2 is only the moment of the change.*

## 1. The orders you carry out

**The order of 2026-12-24, in short:** lead both projects unattended for the next days; audit both (done and adopted); have the improvements and
new features planned and built, as much in parallel as the machine carries. "For Questions choose the recommended option or run analysis
sessions to find an answer on your own." Committing and pushing are allowed; plans, runbooks and all project files may be changed; own ideas
are welcome.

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

The design sessions of both orders are finished and their results adopted. What is left is to plan the remaining queue lines and to build.
Orders A and B go ahead of other V2 work.

**The operator's orders of 2026-12-26, newest last.** The first is from the start text, the others are messages to the session:

> I want all fifteen further features N1 to N15 (docs/plans/2026-12-25_PROPOSAL_features/ideas/), in their recommended order, behind my orders A and B. None is cut. Queue each line as soon as its "Queue when" holds.
> Go on until both programs are done or wait only for me.

> Reset is in. You can finish your running batches and then continue with normal work as well as you did before the focus on the fable batches.

> If it pays off you can still run the approved fable batches on Fable instead of opus.

> I want you to pause work on the next quiet phase and write a handover and then start a new session that takes over the orchestration as you did it here with the same task and the same instructions. I want to get a new session with fresh context for the orchestration. Try to parallelize tasks if possible

What follows from them:
- **The pause was only for the change of session.** It ends when you have taken over: go on with normal product work (section 4).
- **Fable:** the Fable-first phase is over. "The approved fable batches" are three plans, none of them ready yet: `SV2-P22`, `SV2-P64`
  (PlantLibrary) and `P-CONS` (PhotoViewer). Each may run on Fable at xhigh when its turn comes, if a wrong plan would cost weeks. Leaning: `SV2-P22` and
  `SV2-P64` (passwords, who gets in, the administrator's acts) on Fable; `P-CONS` on Fable only if the register of `OP-A` leaves hard choices open. None
  is pulled ahead for it, no other step is switched, and a line that its plan sets to Fable stays on Fable.
- **Parallel work** is wanted wherever the machine carries it: section 4.1.

| | PlantLibrary | PhotoViewer |
|---|---|---|
| Folder | `G:\Programmierung\PlantLibrary` (superproject `master`, six suites on `main`) | `G:\Programmierung_PhotoViewer\Photoviewer` (`main`); second lane `G:\Programmierung_PhotoViewer\PhotoLane_b` |
| Open program | `docs/plans/2026-12-24_PROMPTS_master-runbook.md`: 3 decisions, 6 queue lines, 8 the operator's points, 9 ledger, **10 orders A and B** | `implementation/PhotoViewer_V1/planning/2026-12-24_PROMPTS_master-runbook.md` section 7, and `PROMPTS_more-features_2026-12-25.md` section 3 |
| Designs | `docs/plans/2026-12-25_PROPOSAL_features/` (`order`, `admin`, `ideas`) | `implementation/PhotoViewer_V1/planning/PROPOSAL_more-features_2026-12-25/` |
| Queue | `implementation/QUEUE.md` of each suite and of the superproject | `implementation/PhotoViewer_V1/steps.queue` |
| Guide | `scripts/orchestrator/README.md`; overview page `NOW.md` | the runbook's section 6 and `planning/PLAN_driver-lanes_2026-12-24.md` |

## 2. State at the change

Written at 01:25 on 2026-12-27. **Both projects are quiet:** no driver runs, no lock is held, no question waits, no step is cut off, everything finished is
pushed. The old session's recurring check is switched off; it starts nothing any more.

- **PlantLibrary** is paused by `drive.py pause`; the next `run` ends that. `AN2-B03` (the camera) was the last step, done at `6bc0a1b` after 4 h 20 min.
- **PhotoViewer, main lane:** clean, next in the queue is `PV1-B318`. **Lane b:** clean, next is `PV1-B309`.
- `git status` of the superproject names the Dashboard and the Server as moved: their queue commits, which the driver records with their next step. The PyApp's
  modified design files are only stale stat entries, no changes.
- `AN2-B03` left three findings. The plan line `AN1-P53`, which the driver wrote, takes those of the AndroidApp; `F-AN2-B03-02` (the chip "New inbox item" has no
  icon in the design) is kept in the driver's `state.json` and goes to its suite's `FINDINGS.md` with the next run.
- **Until `F-AN2-B03-03` is repaired, a phone batch should not reach its gate between 00:00 and 01:00:** one test is red in that hour every night.
- Last log numbers used: `C_driver_run36`, `PV_driver_run36`, `PVb_driver_run7`. `PV_driver_run36` was the plan `PK-1`.

Heads on the remotes: superproject before the commit of this text `5ec0851`, Workspace `aed76f2`, SharedContracts `d68288c`, Server `2353445`, PyApp `92d1ac4`,
Dashboard `b628eb9`, AndroidApp `a20c76b`, PhotoViewer `11f5806f`.

Done on 2026-12-26, all pushed:
- **PlantLibrary, plans:** `SV2-P01`, `SC2-P02`, `SC2-P03`, `SC2-P31` (Fable: care that comes back, gives `SC2-B29` to `SC2-B31`), `AN1-P52` (gives `AN1-B30`),
  `SC1-P52` (gives `SC2-B32`, `SCGP2-B07`, `SC1-B28` and more).
- **PlantLibrary, builds:** `SC2-B19`; `SC2-B20` to `SC2-B25` (Fable: all 300 garden plants are written, not yet checked: `SC2-B32`, then `SC2-B26`);
  `PY1-B42`; `AN2-B01` (edit a plant on the phone), `AN2-B03` (the camera for several photos).
- **PhotoViewer:** `S4-0`, `Q-1.20`, `P4-C` (Fable: the cut of the search, 23 rows), `D-14.1` (Fable) and `DA-14` (design drafts of the search), `S6-A`,
  `PV1-B314`, `I-5`, `AUD-3`, `PK-1`.
- **AndroidApp:** the Kotlin compiler runs inside Gradle (`9a2f15b`), about 2 GB less.
- Queue lines added: `SV2-P63`, `SV2-P33`, `SV2-P04`, `AN2-P31`, `PY2-P33`, `PY2-P04`, and the re-pins `WDM1-P05`, `ADM1-P05`, `PYDM1-P05`.

## 3. What to do first, in this order

1. Read `CLAUDE.md`, this file, the last 30 lines of `G:\Programmierung\_orchestrator_cr\STATUS.md`, and `NOW.md`. The line `HANDED OVER` of the night to
   2026-12-27 must be there: without it the old session may still run a driver; then start none and tell the operator. Write a line that
   you have taken over.
2. Make sure that no driver runs (`drive.py status` of both projects), that `docker info` answers, and how much memory is free (`look.sh`).
3. The recurring check with CronCreate at :17 and :47, text: "Recurring check of both projects. Follow
   `G:\Programmierung\_orchestrator_cr\PROMPT_check.md`; the orders are in `G:\Programmierung\_orchestrator_cr\PROMPT_start_8.md`, the rules and limits in
   sections 4 to 6 of this file" (with this file's full path).
4. Start the first bounded run of section 4.1. PlantLibrary's `run` ends the pause by itself.
5. Report to the operator in a few plain lines.

## 4. What comes next

### 4.1 Parallel work: two kinds of windows

One run of PlantLibrary's driver works **all its lanes at once**: name in `--only` the lines of several suites, not of one. On 2026-12-26 the run
beside the phone named only one other line, and five lanes stood idle for hours. Do not repeat that.

**Window A, while a phone batch runs** (`EMULATOR`, about 3 hours each). Only light sessions fit beside it, 0.3 to 0.5 GB each:
- **Design steps of SharedContracts:** `SC1-B28`, `SC2-B04`, `SC2-B05`, `SC2-B06`, then `SC2-B14` to `SC2-B16`. They hold no lock and change only `design/`, which the
  driver does not try with the three apps (`NOT_READ` in `consumers.py`; `SC2-B03` ran without a try). Web, desktop and phone wait for them.
- **Plans:** Server `SV2-P63`, `SV2-P33`; AndroidApp `AN1-P53` (between two phone batches, it is the same lane); PyApp `PY1-P04`, `PY1-P08`, `PY1-P10`, `PYDM1-P02`, `PYDM1-P03`, `PY2-P33`; the seven lines of 4.2 that are ready to be queued; PhotoViewer's plan and document steps.
- Not beside the phone: a contract batch that ends with the try, a second `STACK` batch, a PhotoViewer batch (its gate takes 3.7 GB).
- First run, a proposal: `--max-steps 6 --only AN2-B04,SC1-B28,SC2-B04,SC2-B05,SC2-B06,SV2-P63`. With less than 6 GB free beside the phone leave out the Server's plan.

**Window B, without the phone.** Three or four lanes together; the lock `heavy` keeps their big test runs apart by itself:
- one contract batch of SharedContracts (`SC2-B32`, `SC2-B29` to `SC2-B31`, `SCGP2-B07`, `SCGP2-B03`, `SC2-B26`, `SC2-B27`, `SC2-B09` to `SC2-B11`),
- one PyApp batch without `STACK` (`PY1-B34`, `PY1-B39`, `PY1-B40`),
- one batch with `STACK`, of the web, the Server or the desktop (`WGP1-B15`, `SV2-B17`, `PY1-B44`, `PY1-B43`),
- one PhotoViewer batch in the main lane, or lane b.

Measured on 2026-12-26: a contract batch with its try, `PY1-B42` with `STACK` and a PhotoViewer document step left at least 9.5 GB free most of the time and
6.3 GB once. Four building lanes were not tried: begin with three, record the memory (`mem.ps1`), add the fourth when more than 9 GB stay free.
`SV2-B17`, `SV2-B08` and `SV2-B09` start the household stack (WSL up to 11 to 13 GB): beside them only plans.

A batch that waits only for the lock `STACK` or `heavy` costs nothing. Give a run enough steps (`--max-steps` 6 to 10) that no lane runs dry at night.

### 4.2 PlantLibrary, the order

- **Phone first, the operator's main use:** `AN2-B04` (New plant itself), then `AN2-B05` to `AN2-B07`. `AN1-B30` must run before `AN2-B06`. The file order would take `AN1-B30` or `ADM1-P04` first: name the
  line in `--only`.
- **Repairs of P1:** `SV2-B17` (the household's first user can use the phone), `PY1-B44` (a corrected record gets through).
- Desktop: `PY1-B44`, `PY1-B43`, `PY1-B34`.
- Contracts: `SC2-B29` to `SC2-B31` (N1); `SC2-B32`, then `SC2-B26` (another session checks 30 plants and makes 1.0.0), `SC2-B27`; `SC2-B09` to `SC2-B11`; `SCGP2-B07`,
  `SCGP2-B03` to `SCGP2-B06` (align, own objects); the design steps of window A.
- Server, all with `STACK`, one after the other: `SV2-B17`, `SV2-B18`, `SV2-B08`, `SV2-B09`, `SV2-B12` to `SV2-B16`.
- Web: `WGP1-B15`, `WD1-B25` to `WD1-B27`, then `WD2-B04`, `WGP2-B01` to `WGP2-B04`.
- `PY1-P11`, then `SUP-8`; restart the driver after `SUP-8`.
- **Plan lines ready to be queued, not yet done.** Their "Queue when" holds by the state of 2026-12-26, 22:45, and `qadd.py` takes them (tried without
  `--write`): Server `SV2-P31` (N1), `SV2-P34` (N6), `SV2-P03` (the weather warning); SharedContracts `SC2-P33`, `SC2-P35`, `SC2-P34`, `SC2-P32`. Put them behind the lines of
  orders A and B. They are the light work that fits beside the phone. An older list called `SV2-P34` and `SV2-P03` not ready; that was out of date.
- **All other plan lines** stand in the runbook's sections 6 and 10 and the three `QUEUE_LINES.md` under `G:\Programmierung\_orchestrator_cr\features_2026-12-24\`
  (`PL-order`, `PL-admin`, `PL-ideas`), each with its "Queue when". Look through them whenever a batch or plan ends; read "the batches of X are built" as
  the batches that the plan X made, not as X itself. Next in sight: `SV2-P64` and `SV2-P22` (the Server's ground), `SC2-P24`, `SVGP2-P20`, `AN2-P21`, `WD2-P21`,
  `PY2-P20`, `WGP2-P21`, `PYGP2-P20`.
- The night run by hand (`drive.py nightly`, no driver running), the last was on 2026-12-24. After a green night the three `WGP1-P02` lines leave
  `scripts/orchestrator/nightly_baseline.txt`.

### 4.3 PhotoViewer, the order

- **Main lane, as queued:** `PV1-B318`, `PV1-B319`, `PV1-B320`, `PV1-B313`, `E-6.2`, `PV1-B321` to `PV1-B323`, `P4-C2`, `P3f-8`, `Q-1.17`; then `C3f` and the groups of the runbook's
  7.3 to 7.8. The driver takes them strictly in this order.
- `PV1-B323` opens real windows for about 15 minutes: tell the operator before and after. They should install no new build before it is done.
- `P4-C2` measures at size L and needs a quiet machine for about 75 minutes: no other project beside it, no try of the contracts either.
- **Lane b:** `PV1-B309`, then `PV1-B316`, `PV1-B317`, then `drive.py land` on main. It is 88 commits behind main and takes them in at its start.
- `D-14.2`, a Kit act, is **not queued yet**: it runs after `D-13.2` and before `D-14.3`. `D-13.2` runs before `D-13.3`.
- `I-5` splits `window.py` in seven batches as stage 3g's group "seams", `composition.py` as an eighth. Option A was decided by the delegation; the note of
  `P3g-C` has to say so when it is queued.
- Leave out of 7.3 and the more-features file what was brought forward and is done: `F4-0`, `AM-19`, `AM-20`, `AM-21`, `D-13.1`, `DA-13`, `NF-C1`, `S4-0`, `Q-1.20`, `P4-C`,
  `D-14.1`, `DA-14`, `S6-A`, `I-5`, `AUD-3`, `PK-1`. The last comment "Next refill (Q-1; supersedes the one above)" is what `Q-1.17` continues at.
- `NF-3` and the other `NF` lines have their condition met (`PROMPTS_more-features_2026-12-25.md`, section 3).
- Before `KIT-2`: the kit's clone has the tag `v0.4.0` but stands at 0.3.0; check the tag out first.

## 5. Working rules that were learned here

These are the orchestrator's own rules; change one when the machine shows that it is wrong, and write it into `STATUS.md`.

**Memory is the limit** (32 GB). Claude Code stops the background commands of an idle session when memory is short, and the drivers with
them. It happened five times on 2026-12-25 and not once on 2026-12-26; no work was lost.
- The stop can come at a steady 4.8 GB free. Before a start: at least 7 GB free; while running: keep more than 5 GB.
- **The phone:** emulator 3.2 to 3.7 GB, Gradle 2.3 to 3.5, WSL 1.6 to 2.6. Free beside it: 6.4 to 9 GB with `AN2-B01`, 4.7 to 5.7 GB with `AN2-B03`.
- **After the last phone step of a window, also after a stop, end Gradle:** `./gradlew.bat --stop` in the AndroidApp with
  `JAVA_HOME=C:/Users/Marius/.jdks/temurin-21`. Only when no phone step runs.
- `wslcache.sh` gives back what WSL keeps as file cache; harmless beside a running step.
- VS Code took between 3.1 and 6.7 GB; it is the operator's and is not stopped.
- Bounded runs only (`--max-steps N` with `--only`, or `--until ID`).
- After a stop: first find what took the memory, then resume, less at a time. Never start work on the condition "the driver is gone": it may
  have been stopped for memory.
- Do not go round the stop (a detached start, `CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP`): that switch is the operator's choice.
- The machine-wide lock `heavy` (`G:\Programmierung\_machine\locks\`) keeps the big test runs apart. Never hold it from outside. One left by a dead
  process is taken over by design.
- **A measurement needs the machine to itself.** Before one starts, look at what the other project does next: the try of `SC2-B19` ran into the
  measurement of `P4-C` and cost it 24 minutes. A contract step counts as heavy unless it changes only `design/`, tests, scripts or documents.

**PlantLibrary's driver** (`PYTHONUTF8=1 python -u scripts/orchestrator/drive.py`, from the superproject)
- `run --answer-recommended --no-nightly --max-steps N --only ID,ID`. It takes up **all** interrupted steps whatever `--only` says; `--max-steps 0`
  takes them up and starts nothing new. Exit code 1 only means that lines are left; "`<ID> done at <sha>`" in the log is the sign.
- `pause`: running steps finish, none starts; the next `run` ends it. `dry-run` shows whether every line can start in its turn.
- A session that runs past 3 hours is cut and resumed by the driver itself: normal for a phone batch.
- The try of the three apps takes 8 to 10 minutes. To put it off, stop the driver when the log says that the contracts are tried; the next run
  goes on at that point.
- A suite's file is edited only while that lane has no running step; written, committed by path and pushed in one go.
- `PYTHONUTF8=1 python qadd.py <Suite> <before:ID|after:ID|END> <ID>... [--write]` puts plan lines into a queue with all agreed changes; `qpush.sh <Suite>
  "<ids>" ["<why>"]` commits only that `QUEUE.md` and pushes; `place_lines.py <decision file> <Suite>:<ID>...` puts in lines that a decision file holds. Queue files and
  runbook have CRLF: keep the file's own line endings. A finding's id has the form `F-SC2-31-01`; `F-SC2-P31-01` is refused.
- `plseq.sh <log no> <ID>...` runs steps strictly one after the other; a file `STOP_plseq` ends the row after the running step.
- A step that waits for a time of day, or for a lock, is not stuck: read `log.md` before you say so.

**PhotoViewer's driver** (`PYTHONUTF8=1 .venv/Scripts/python.exe -u scripts/orchestrator/drive.py`, from its folder)
- `run --until ID`, `run --max-steps N`; lane b in its own folder with `--lane b` before the verb. A ready lane is landed by the main driver at its
  start. When main brought a new driver or gate the lane's driver ends once and says so: start it again.
- A step that was cut off: `answer <ID> "<what happened, and go on>"`. It resumes that session, finishes the step and then ends.
- `steps.queue` is edited only with a clean tree and no running step; `pvmove.sh <ID> before|after <ID> "<why>"` moves one line, `pvinsert.sh <absolute path
  of a file> <ID> "<why>"` puts new lines before `<ID>`; both commit and push.
- Document steps that change existing files (`F4-0`, the `AM` steps) may not run in lane b.

**In general**
- Work happens in the checkouts themselves: `CLAUDE.md`, session rule 5. Pushes are plain, suites first, the superproject last.
- Findings of a finished batch that nobody owns get a queue line, or they are lost.
- A line "met a usage limit" or "hit a usage limit" in a driver's log: tell the operator at once with a notification (which step, which
  model). The driver tries again by itself every 30 minutes; do not stop it and start no second one.
- Tools and logs: `G:\Programmierung\_orchestrator_cr\` (`look.sh`, `mem.ps1 <minutes>`, the scripts above, `logs\`). One line per event goes to `STATUS.md`.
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

## 7. Open with the operator (nothing waits for it)

- PhotoViewer, `G-FNCOST`: may the index of the file names have its own limit of at most 12 bytes for each photo (recommended)? It holds up only
  `SC-16` to `SC-18`, and the figures of `P4-C2` may still change the recommended form.
- PhotoViewer: may an encrypted snapshot be read into a plain workspace (the restore dialog, later)?
- A veto on what was answered for them on 2026-12-26: PhotoViewer `D-2026-12-26-01`, `-04` to `-10` and the split of `window.py`; SharedContracts `D-2026-12-26-06`, `-07`, `-09`, `-10`.
- Two empty Docker volumes for them to remove: `plantlibrary-household-look-tls_minio_data` and `plantlibrary-household-look-tls_redis_data`.
- Memory, asked on 2026-12-25 and not answered: a limit of 6 GB for WSL in `.wslconfig` with one restart of Docker; `.tmp`, `.venv` and `node_modules` as
  excluded folders in the VS Code user settings; closing VS Code windows that are not needed.
- `PY1-B12` can be set to `skip` (its one row is in `PY1-B43`): needs the operator's word.
- From orders A and B: a veto on the decisions marked ◆ in the three design folders; the questions `Q-C2-845` to `Q-C2-850` on
  `docs/plans/2026-12-22_REGISTER_open-questions.md` (their defaults apply).
- From before: the listen with Narrator (`PY1-O01`) and the final acceptance (`SY1-O01`), both later; the variables and the token for GitHub's
  CI; three empty anonymous Docker volumes; installing a new PhotoViewer build (after `PV1-B323`); the first full read of the photo library; the
  trials on the network drive and the target PC; NordVPN's exclusion for PhotoViewer's `.tmp`.

## 8. Continuation

**Scope:** both projects' open programs with orders A and B and the features N1 to N15, from the state in section 2 to their ends, through the two
drivers, in the order of section 4.
**Constraints:** sections 5 and 6; `CLAUDE.md` of each repository; a skill wins over a prompt.
**Done when:** every line of both programs is done or waits only for the operator, and the ledgers say so.
**Commit lines:** suites `queue: <ids> from the master runbook`; superproject `rework: <what>`; PhotoViewer `PhotoViewer: <what>`.
