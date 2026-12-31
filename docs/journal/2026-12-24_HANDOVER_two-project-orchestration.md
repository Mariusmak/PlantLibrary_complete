# HANDOVER — orchestration of PlantLibrary and PhotoViewer (2026-12-24)

*For the next orchestrating session (Opus 5.6, high). Written by the session that led both projects on 2026-12-24, on the
operator's word of that evening: go on in a new session with fresh context. This file replaces
`G:\Programmierung\_orchestrator_cr\PROMPT_resume_2.md` and `PROMPT_resume_3.md`; those are background. Status is never kept
here: it is in each project's queue files, `NOW.md`, and the ledger named below.*

## 1. The order you carry out

The operator's order of 2026-12-24, in short: lead both projects unattended for the next days; audit both (done and adopted);
then have the improvements and new features planned and built, as much in parallel as the machine carries; Fable 5.2 at xhigh
where a wrong judgment costs much. "For Questions choose the recommended option or run analysis sessions to find an answer on
your own." Committing and pushing are allowed; plans, runbooks and all project files may be changed; own ideas are welcome.

| | PlantLibrary | PhotoViewer |
|---|---|---|
| Folder | `G:\Programmierung\PlantLibrary` (superproject `master`, six suites on `main`) | `G:\Programmierung_PhotoViewer\Photoviewer` (`main`) |
| Open program | `docs/plans/2026-12-24_PROMPTS_master-runbook.md`: section 3 decisions, 6 queue lines in waves, 8 the operator's points, 9 ledger | `implementation/PhotoViewer_V1/planning/2026-12-24_PROMPTS_master-runbook.md`: section 7 the queue lines in their order |
| Queue | `implementation/QUEUE.md` of each suite and of the superproject | `implementation/PhotoViewer_V1/steps.queue` |
| Driver | `python -u scripts/orchestrator/drive.py run --answer-recommended --no-nightly` | `.venv/Scripts/python.exe -u scripts/orchestrator/drive.py run` |
| Guide | `scripts/orchestrator/README.md`; overview page `NOW.md` | the runbook's section 6 and `planning/PLAN_driver-lanes_2026-12-24.md` |
| Audit | `G:\Programmierung\_orchestrator_cr\audit\PlantLibrary\` | `G:\Programmierung\_orchestrator_cr\audit\PhotoViewer\` |

## 2. State at the hand-over

Written at 23:05 on 2026-12-24.

- **PhotoViewer is quiet:** its driver stopped as planned at the line `restart-2`; the last batch, `PV1-B305`, is pushed (`5c450df0`).
  One commit of the queue file (`34ae7122`) is not pushed yet; the next push takes it along.
- **PlantLibrary is paused:** its old driver (run 6, a background command of the old session) starts nothing new and lets four
  steps finish: `ADM1-B47`, `WGP1-B14`, `PY1-B37`, `SC1-P05`. It ends by itself. **Until then nobody starts a second one.** The old
  session sends the new one a message when it has ended.

Heads on the remotes when this was written (the running steps still add theirs):

| Repository | Commit |
|---|---|
| superproject | `26f1f48`, before the commit of this file |
| Workspace | `4d63c08` |
| Server | `fae6bbf` |
| SharedContracts | `3cf15ea` |
| PyApp | `1f47bad` |
| AndroidApp | `e5e71ca` |
| Dashboard | `45e3051` |
| PhotoViewer | `bffd1294` |

## 3. What to do first, in this order

1. Read `CLAUDE.md`, this file, the last 30 lines of `G:\Programmierung\_orchestrator_cr\STATUS.md`, and `NOW.md`.
2. Machine: `docker info` answers; `priority_guard.ps1` (orchestrator folder) runs as a background command of yours.
3. PlantLibrary, only when the old driver has ended (the old session's message, or `drive.py status` whose first line no longer says
   that it runs; do step 4 meanwhile): start the driver as a background command, output to
   `G:\Programmierung\_orchestrator_cr\logs\C_driver_run7.log`. The start also puts the code of `SUP-6` in force: a contract change meets its consumers before the push.
4. PhotoViewer stands at the line `restart-2`. Open its second lane:
   - run `open_lane_b.py` once: it writes `lanes/b.paths` and a decision record and adds the lines `X-6`, `S6-A1`, `X-5.2`
     before `AUD-2`. Read what it wrote before you commit it;
   - make the decisions view anew (`scripts/layout_p1_migrate.py implementation/PhotoViewer_V1 --views`, read its help first),
     run the hygiene check, commit by path with the subject prefix `PhotoViewer: `, push;
   - `drive.py ack restart-2`, then `run`, log `PV_driver_run5.log`, as a background command;
   - the lane's driver in `G:\Programmierung_PhotoViewer\PhotoLane_b`: `drive.py --lane b run`, a log and a background command
     of its own. It never pushes; main's driver lands its work. Trial: stage 2 is `X-6` landed, stage 3 the first batch of
     `S6-A1`. The result goes into a journal file. If a stage is red: one queue again (runbook, section 10).
5. A recurring check with CronCreate, twice an hour (:17 and :47). Its text: `G:\Programmierung\_orchestrator_cr\PROMPT_check.md`.

## 4. What comes next

**PlantLibrary**
- Wave 1 is open in the contracts lane (`SC1-P05`, then `SCGP1-P01`, both Fable xhigh). Add the other lines when their
  "Queue when" holds: `SV1-P05` and `SVGP1-P01`, `WD1-P04`, `WGP1-P04`, `PY1-P12`, `PYGP1-P02`, `AN1-P05`, then waves 2 to 5.
  `rblines.py <Suite> <before-id|END> <ID>...` copies lines into a queue file; set `SRC` to the runbook in the repository. A line
  of a package that does not exist yet is not valid for the driver: its package comes first.
- **New by the operator's word:** the frost and heat warning, decision `R-22`, lines `SC2-P04`, `SV2-P03`, `WD2-P04`, `AN2-P06`. A
  rough place such as the town may go to a weather service; nothing more precise, no paid service.
- `SUP-8` (folder move, date-first names) starts by itself after `PY1-P11` and its batches. Restart the driver after it.
- `SV1-B00` left its row blocked and needs a second run after `PY1-B03`.
- The night run is started by hand: `drive.py nightly` with the driver paused. After a green night the three `WGP1-P02` lines
  leave `nightly_baseline.txt`. The first night was red in the AndroidApp twice (taken by `AN1-P51`) and left out the Dashboard.

**PhotoViewer**
- After lane b: `PV1-B306`, `AUD-2`, `E-6.2`, `P3f-7b`, `P3f-7c`, `P3f-8` and its batches, `Q-1.17`; then stage 3f closes (`C3f`) and
  the groups of the runbook's sections 7.3 to 7.8 are queued in order. The two `hold` lines for the schema join `lanes/b.paths` after `C3f`.
- Before `KIT-2`: the kit's clone has the tag `v0.4.0` but stands at 0.3.0; check the tag out first.

## 5. Working rules that were learned here

- **Memory is the limit** (32 GB; 0.6 to 5 GB free with both drivers). No extra sessions beside both drivers when less than about 4 GB are free.
- **A suite's file is edited only while that lane has no running step**, written, committed by path and pushed in one go: a driver
  refuses a dirty tree and foreign unpushed commits. For a lane that is always busy: `border.py`, `border2.py`, `border_move.py` and
  `border_skip.py` wait for the step's end. `QUEUE.md` keeps CRLF; nine pipes a line; no `|` in a note.
- **Restart of the PlantLibrary driver:** `drive.py pause`, wait until it has ended, `run`. Needed after a change of its own code.
- **PhotoViewer:** `answer` works only on a line `waiting`. A `failed` or cut `running` line is set to `waiting` by hand, the queue file
  committed alone (`PhotoViewer: drive - ...`), then `answer`, then `run`. The driver ends with code 1 when it stops.
- Both test gates take the machine-wide locks in `G:\Programmierung\_machine\locks\` themselves. Never hold them from outside;
  `pv_gate_guard.py` did and cost 45 minutes.
- A step outside the drivers: `launch2.ps1`, then `watch.sh <KEY>` as a background command.
- The modified design files of the PyApp (64) are only stale stat entries, not changes.
- Keep commands short; split long independent checks; one look at everything is `check.sh`. One line per event goes to `STATUS.md`.

## 6. Limits

- Never: delete user data, a Docker volume or an image; spend money or publish; touch the operator's real photos, the network drives
  X: and Y:, or the installed program `G:\Programs\PhotoViewer`; read the release keystore or `keystore.properties`; write to the old
  copies of PlantLibrary; run a second driver for the same queue.
- Never, by any tool or detour: stash, reset --hard, clean -f, `checkout --`, restore, rebase, filter-branch, deleting a branch,
  a forced push. If a step needs one, do the rest and tell the operator.
- Stop only programs you started. Before you delete something you did not make, look into it; ask if it holds something nobody named.
- An acceptance or sign-off is the operator's. A queue line is set to `skip` only on the operator's word (given for `PYDM1-O01` and
  `PY1-B10.2`, both done).
- A step with the lock `SCREEN` needs the operator away from mouse and keyboard: say when it starts and when it ends.
- The operator reads short, plain messages, only what changed.

## 7. Open with the operator (nothing waits for it now)

The listen with Narrator (`PY1-O01`) and the final acceptance (`SY1-O01`), both later; the variables and the token for GitHub's CI; three
empty anonymous Docker volumes; installing a new PhotoViewer build; the first full read of the photo library; the trials on the
network drive and the target PC; NordVPN's exclusion for PhotoViewer's `.tmp`; a veto on decisions marked ◆.

## 8. Continuation

**Scope:** both projects' open programs, from the state in section 2 to their ends, through the two drivers.
**Constraints:** sections 5 and 6; `CLAUDE.md` of each repository; a skill wins over a prompt.
**Done when:** every line of both programs is done or waits only for the operator, and the ledgers say so.
**Commit lines:** suites `queue: <ids> from the master runbook`; superproject `rework: <what>`; PhotoViewer `PhotoViewer: <what>`.
