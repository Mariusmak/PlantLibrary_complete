# Area 1 — Process: the driver runs, reconciled

Read at superproject `eea2994` on 2026-12-24 14:30. Sources: `.tmp/orchestrator/costs.tsv` (109 lines, 94 sessions),
`gates.tsv` (96 driver gates), `log.md` (255 lines), `runs/` (93 result records, prompts, gate outputs),
`questions/` (9 files), `nightly/`, `state.json`, the six `QUEUE.md`, `G:\Programmierung\_orchestrator_cr\STATUS.md`
(three orchestrator sessions) and `logs\machine.tsv`. The scripts that produced every figure below are in
`G:\Programmierung\PlantLibrary\.tmp\audit-2026-12-24\lead\` (`process.py`, `logparse.py`, `lanes.py`, `runs.py`).
Not read: the session transcripts (`logs\*.jsonl`), the 2026-12-03 to 12-05 Phase C run (its figures are in the
proposal of 2026-12-14 and are taken from there).

## 1. The measured run (2026-12-23 08:22 to 2026-12-24 14:26)

| | |
|---|---|
| Driver window | 30.1 h, of which about 2.7 h paused for two hand-overs: 27.4 h up |
| Steps finished | 92 (80 batch runs, 14 plan acts, 3 operator lines acknowledged); 94 sessions, 10 resumed |
| Cost | 492 USD; median 3.72 USD and 18 min per step; mean 5.24 USD and 32 min |
| By suite | AndroidApp 188 USD / 25 steps (7.54 each); Dashboard 142 / 26 (5.46); PyApp 133 / 33 (4.02); Workspace 15 / 4; SharedContracts 10 / 4; Server 4 / 2 |
| By model | Opus 84 sessions 480 USD; Sonnet 10 sessions 12 USD |
| By token class | output 39 %, cache read 33 %, cache write 21 % of the money; 84,000 tokens of context re-read per turn (median); cost follows the turn count (r = 0.90) |
| Model time against wall time | 12.5 h of model time in 44.0 h of session time: **28 %**. The other 72 % is tools: gates, builds, the emulator, Playwright, waiting |
| Lanes busy at once | mean 1.98 of six; 0 lanes for 214 min, 1 lane for 230 min |
| Driver gates | 96 runs, 6.4 h; PyApp 36 runs with a median of 538 s (max 936 s); 4 red, **all four flaky tests**, no true defect caught |
| Questions | 11 in 94 steps (before the driver: 432 in 280 sessions). Median wait about 25 min, one 7 h |
| Rows left open at a "done" step | 19 of 92 steps; 60 rows left `needs-reverify` |
| Lock use | `STACK` held 23.8 h = **87 %** of the driver's up time (Dashboard 16.4 h, AndroidApp 6.0 h); `EMULATOR` 13.5 h; `DESKTOP` 3.3 h |
| Lanes waiting for `STACK` | Dashboard 6.3 h, AndroidApp 3.8 h, Server 1.4 h |

Compared with Phase C before the driver (31 million tokens and many questions per batch) the driver is a large gain and
should stay. What follows is where the remaining time and money go.

## 2. Findings

### PR-01 One Docker stack is the bottleneck of three lanes
- place: `lanes.py` over `log.md`: `STACK` held 23.8 h of 27.4 h by 30 steps; idle gaps before a `STACK` step: Dashboard
  378 min, AndroidApp 229 min, Server 83 min. `scripts/orchestrator/README.md:61` ("`STACK` is kept by a Server step that
  waits or failed"). Queue: every remaining Dashboard line, both AndroidApp lines, 9 of 20 PyApp lines and `SV1-B00`,
  `SY1-B04` name `STACK`.
- effect: two of the three client lanes stand still about a quarter of the time; the release chain (`SY1-B04` needs all four
  locks) can only start when everything else is quiet. With the features proposed in area 7 the Server lane will hold
  `STACK` exclusively much more often, and the clients will starve.
- change: split the lock in two, in `drive.py` and the queue grammar: `STACK` (exclusive: a step that may edit the
  Server's `app/`, `deploy/` or a migration, a seed reset, the nightly, the cross-client walkthroughs) and `STACK-R`
  (shared: a client step that only talks to the API with its own garden). Any number of `STACK-R` holders run together;
  `STACK` waits for all of them and blocks them. Precondition, one batch each: the Dashboard's live specs and the
  AndroidApp's instrumented stack tests create and use their own garden (finding `F-WD1-B10-12` names the five specs
  that still take "the first garden in the list"). A second compose project was considered and not chosen: 32 GB RAM,
  9 GB free with one stack, the emulator and the second project running.
- size: M (driver S, isolation of the specs M)      priority: P1      confidence: high
- covered by: nothing found (`P-4` finding "a line that needs several locks reserves none while it waits" is related)

### PR-02 Every step runs the whole gate twice; in the PyApp that is 17 minutes of a 45-minute step
- place: `runs/PYDM1-B67.gate.txt` (`pytest 454.9 s … 8 processes`, driver run) and the session's own run before its
  commit (`run-batch` §6); `gates.tsv` PyApp median 538 s; PyApp lane 25.0 h for 33 steps. Canary evidence
  `rework/EVIDENCE_process-canary_2026-12-23.md` ("the PyApp's gate … runs twice").
- effect: about 37 % of the PyApp lane's time is the gate. The PyApp lane sets the end date.
- change: one full gate per step, the driver's. The session runs its rows' validations and a new `gate.py --quick`
  (lint, format, hygiene, design audit, and pytest on the test files of the touched modules plus the files named in the
  rows), commits, and ends; the driver runs the full gate at that commit and, when it is red, resumes the same session
  with the gate output (it already resumes sessions). `run-batch` §6 and the driver's prompt change together. The
  independent check stays, the duplicate goes. Not chosen: trusting the session's gate record (a record the judged party
  writes is weaker proof).
- size: M      priority: P1      confidence: high
- covered by: nothing found

### PR-03 Eleven per cent of the PyApp gate re-runs tests one by one in child processes
- place: `PlantLibrary_PyApp/tests/test_app_data_isolation_phase11_plant_detail_view.py:1-8` ("Each listed test … runs
  alone in its own child pytest whose `PLANT_LIBRARY_APP_DATA` is an empty sentinel folder"); eleven such files plus
  `test_pytest_isolation.py`; `.tmp/gate/pytest_durations.json`: 377 s of 3,346 CPU-seconds.
- effect: about 50 s of every PyApp gate run, twice per step today; each child starts Python and Qt again.
- change: prove the same thing for every test at once: the gate already gives all test processes
  `PLANT_LIBRARY_APP_DATA={scratch}/app-data` (`scripts/gate.toml:57`); add a session-finish check in
  `tests/conftest.py` that fails the run when a `plant_library.db*` exists under that sentinel folder, and name the test
  that was running when it appeared (an autouse fixture comparing the folder before and after each test). Then the
  eleven listing files go. The proof gets wider (all 1,717 tests instead of the listed ones) and cheaper.
- size: S      priority: P1      confidence: medium (confirm that no listed test relies on running alone for another reason)
- covered by: nothing found (`PY-V1-TEST-14` created the files)

### PR-04 A question waits for the supervising session's hourly look
- place: `log.md`: `PYDM1-B51 WAITS` 01:49 → answer 02:22; `ADM1-B33.2` 00:50 → 01:22; `PY1-P01` 03:56 → 04:21;
  `PYDM1-B51` 02:43 → 03:22; the answers all arrive at minute :22, the heartbeat of the orchestrator session
  (`_orchestrator_cr\STATUS.md`: "Heartbeat cron hourly at :17"). `ADM1-B23.2` waited 07:25 → 14:25 for a sign-off.
- effect: about 4 lane-hours in this run, plus a 7 h stall of the AndroidApp lane; a model session is kept alive for a
  day only to answer.
- change: the operator's standing word is "choose the recommended option". Put it into the driver: `drive.py run
  --answer-recommended` answers a question whose first option is marked recommended at once, writes the answer as a
  decision "taken by the driver under the standing instruction, for review", and adds one line to a review page (PR-06).
  Kept for the operator, by a `class:` word on the question's first line that the session must set: `data`, `money`,
  `publish`, `volume`, `sign-off`. A sign-off question no longer blocks its lane: the batch ends with the row open
  and a decision file, the lane goes on, and the sign-off is one line on the review page (the rule the second
  orchestrator session already improvised on 2026-12-23 21:55).
- size: S      priority: P1      confidence: high
- covered by: nothing found

### PR-05 Findings are named and not filed: at least 45 in two days have no row
- place: the "Notes" and "For review" parts of the session reports (`.tmp/audit-2026-12-24/lead/all_results.md`,
  grep "no row"): e.g. `WD1-B15` "with the Server unreachable, one press of Refresh empties Locations, Admin review and
  the garden plan"; `WD1-B22` "the plan's library lists only the first 50 of 84 species and does not say so";
  `PYDM1-B5x` "a photo the user adds to a plant profile never shows in the Media tab"; `AN1-B07` "logging out on one
  phone also …"; `WD1-B16` "the location tree can change order between loads, because the Server's list isn't sorted";
  the refused connections of the Dashboard's live gate ("the cause is still unknown and no row owns it" in three
  batches).
- effect: real defects found at full price are read by nobody. Each waits for a plan act that no queue line asks for;
  the same fault is rediscovered by later batches (the refused connections: four times).
- change: (1) `run-batch` report gets a fixed block `Findings:` with one line per finding in a parsable form
  (`F-<batch>-<nn> | suite | P0-P3 | one sentence | place`). (2) The driver appends them to
  `<suite>/implementation/FINDINGS.md` (one page per suite, a line leaves when a row takes it). (3) When a suite's page
  holds five lines or one P0/P1, the driver inserts a plan line `<SUITE>-P<nn>` after the running step by itself.
  The backlog extracted from the 93 reports of this run is `areas/01_unowned_findings.md` (see section 4).
- size: M      priority: P1      confidence: high
- covered by: nothing found

### PR-06 "For review" and "Needs you" lines have no reader
- place: 20 of 93 reports end with a non-empty "Needs you:"; the orchestrators took 14 choices "for review"
  (`_orchestrator_cr\STATUS.md` lines 71-93), three of them narrow a proof or a done-when (`Q-C2-829/830`, `ADM1-B33.2`,
  `PY1-P01`). `rework/REGISTER_open-questions_2026-12-22.md` holds only open questions.
- effect: the operator cannot see what was decided in their name without reading journals in six repositories.
- change: one page `NOW.md` at the top of the superproject, rewritten by the driver after every step: what runs, what
  waits for the operator (with the command), what was decided for review since the last `drive.py reviewed` (one line
  each with its decision file), last night's reds. It replaces the supervising session's STATUS file and
  `drive.py status` as the place to look.
- size: S      priority: P1      confidence: high
- covered by: nothing found

### PR-07 The proof batches of the PyApp design migration ran before the rows they wait for
- place: `log.md` 2026-12-24: `PYDM1-B51` left 13 rows `needs-reverify (DMD-118)`, `-B52` 9, `-B53` 8, `-B54`, `-B55`, `-B56`,
  `-B60`; `PlantLibrary_PyApp/implementation/Design_Migration_V1/decisions/2026-12/DMD-118.md` ("What is left is a runtime
  leg that a row of `../System_V1_Implementation/` carries … The carriers are in `PY1-B10`"). Queue order: section "The
  proof of the new user interface" stands before "V1" (`PY1-B10`).
- effect: seven sessions (69 USD, 5.5 h) could close only part of their rows; `PYDM1-P01` must now gather about 60 rows
  into one more batch. The same pattern in the AndroidApp (`ADM1-B32`, `-B33`, `-B30`, `-B23` left rows for a second run).
- change: (a) now: keep `PYDM1-P01` as queued, it is the right repair. (b) As a rule in `plan-batch`: a row whose
  done-when depends on a leg owned by another row is not planned as a row; it is a line in the owning row's done-when
  ("also closes X"). One fact, one owner. (c) `drive.py dry-run` warns when a batch's rows `require` rows of a line that
  stands later in the same queue.
- size: S (rule and check)      priority: P1      confidence: high
- covered by: `PYDM1-P01` covers the repair, not the rule

### PR-08 Long device and browser sessions are the money: ten steps are a third of the cost
- place: `process.py`: `ADM1-B45` 27.69 USD / 262 turns, `AN1-B07` 24.74 / 238, `AN1-B16` 21.94 / 281, `WD1-B16`
  15.43 / 184; AndroidApp 7.54 USD per step against 4.02 in the PyApp. Each turn re-reads about 84,000 tokens.
- effect: a capture run on the emulator costs four times a code batch.
- change: make the device work one command instead of a hundred turns: a checked-in capture script per client that
  takes the page list and the states from a manifest, drives the app, and writes PNG, UI dump and logcat in the house
  naming (`android-validation:capture` exists per page; what is missing is the loop and the fixture reset around it).
  The session then reads the result. Also start `claude` for such steps with a compaction threshold, and give them the
  emulator with the graphics card (area 4, HA-GPU) so that a turn does not wait on a slow frame.
- size: M      priority: P2      confidence: medium
- covered by: nothing found

### PR-09 Red gates in this run were flaky tests only; two of the three causes are still open
- place: `gates.tsv`: red at `PYGP1-B21`, `PYDM1-B74`, `PYGP1-B19`, `PYDM1-B51`; causes `test_gesture_saves_within_100_ms`
  (three times) and the Qt teardown "no such table" (repaired by `PY1-B29`). Dashboard: "refused connections" in the live
  gate (`WD1-B05`, `-B18`, `-B16`, `-B17`; no row). AndroidApp: `SettingsAccountTest` (`F-B44-02`, `F-B45-01`), a one-hour
  hang in `SyncPolicyTest` (`F-B44-01`); no row.
- effect: `ADM1-B45`, `PY1-B26` and `WD1-B16.2` each passed their gate "on the 4th run": three extra gate runs per step.
- change: a queue line per suite for the open flakes, first in its lane (`QUICK_WINS.md` G-3 and H-6). In `gate.py`:
  a red test is re-run alone once automatically and reported as "red in the crowd, green alone" (today only pytest has
  `alone`), and the count of such tests is a line of the nightly summary so that a growing number is seen.
- size: S each      priority: P1      confidence: high
- covered by: `PY1-B29` (PyApp, done); the others nothing found

### PR-10 The supervising session is the only thing that notices a stopped Docker, a stale lock or a quiet lane
- place: `_orchestrator_cr\STATUS.md` 23:47 ("Docker Desktop was down; started it"), 13:45 ("Docker Desktop was stopped
  (cause unknown)"); `P-4` finding "the driver does not look whether Docker runs before a `STACK` step".
- effect: without a model session watching, a `STACK` step starts against a dead stack and burns a session.
- change: the driver checks before a `STACK` step that the API answers `/health` and starts the containers if not
  (what the nightly already does); a step whose session has written nothing for 30 minutes is named in `NOW.md`.
- size: S      priority: P1      confidence: high
- covered by: named as a finding at `P-4`, no row

### PR-11 Small batches pay the fixed price again and again
- place: `PYDM1-B65`, `-B66`, `-B67` (20 to 27 min each, one after the other, same package, same kind of row); 14 plan
  acts for 80 batch runs; fixed price per PyApp step: two gates (17 min) and about 85,000 tokens of reading.
- effect: three steps cost three times the fixed price for work one session could do.
- change: the queue grammar allows `PYDM1-B65+B66+B67` on one line when the batches are of one package, need the same
  locks and model, and have no row of risk H; `run-batch` runs them one after the other and commits each on its own, the
  gate runs once at the end. `plan-batch` proposes the grouping when it writes the lines.
- size: M      priority: P2      confidence: medium
- covered by: nothing found

### PR-12 Two projects on one machine: the emulator on the CPU, both gates on all performance cores
- place: `_orchestrator_cr\priority_guard.ps1` (sets qemu to BelowNormal by hand); `PlantLibrary_PyApp/scripts/gate.toml:9`
  (`cores = "performance"`, 8 processes); `machine.tsv` (free RAM 7 to 10 GB of 32); the PhotoViewer driver's gates on the
  same disk; memory note "PhotoViewer driver shares the machine".
- effect: timing tests go red when both projects work (`GP-PERF-05`); the emulator's software renderer takes about ten of
  twenty threads.
- change: (1) the emulator with `-gpu host` on the RTX 5070 Ti (measured in area 4). (2) A machine-wide token file for
  heavy steps, shared by both drivers: `G:\Programmierung\_machine\slots\` with N slot files; a gate takes one slot per
  four processes, the emulator one; a driver starts a heavy step only when a slot is free. Two lines in each driver.
  (3) Timing bounds are judged only in the steps listed under `alone` and in the nightly, never in the crowd.
- size: S to M      priority: P1      confidence: medium
- covered by: `Q-C2-829/830`, `PY1-P01` for the one test; the rest nothing found

### PR-13 Operator-only lines sit in the middle of a lane
- place: `PY1-O01` (Narrator listen) between `PY1-B10` and `PY1-B10.2` and so before `PYDM1-B29` and `PY1-B05`;
  `WDM1-B36` asks for a sign-off; `PYDM1-O01` (copy of the real library).
- effect: the PyApp's release path stops at a 5-minute listen; in the last run a sign-off cost the AndroidApp lane 7 h.
- change: operator acts never block: each is collected on `NOW.md` under "Yours, when you like" with what it unlocks;
  the row behind it stays open with a decision file and the lane goes on; a release line requires them explicitly.
  In the queues: `PY1-B10.2` and what follows no longer require `PY1-O01`; only `SY1-B05` (release readiness) does.
- size: S      priority: P1      confidence: high
- covered by: the practice of 2026-12-23 21:55, not written anywhere

## 3. What would double the throughput without weakening proof

In the order of their effect on the end date (the PyApp lane sets it; the client lanes follow):

1. PR-02 one gate per step: −20 % of every PyApp step, more in the AndroidApp.
2. PR-01 the shared stack lock: the Dashboard and AndroidApp lanes lose their 25 % waiting; the PyApp's nine `STACK`
   lines no longer wait for a client capture run.
3. PR-04 and PR-13 no lane waits for a person: about 11 lane-hours in this run.
4. PR-09 and PR-12 no flaky red: three steps passed their gate on the fourth run.
5. PR-03 and PR-11 smaller fixed price.
6. PR-08 device work as a script.

Together a step of the median kind falls from about 25 to about 15 minutes of lane time and the lanes overlap; that is
roughly a doubling. None of it removes a check: the full gate still runs at every commit, the real tier still runs
where a row names it and every night.

## 4. The unowned findings

`areas/01_unowned_findings.md` lists what the 93 session reports named without a row (extracted by a reader agent and
checked against the packages). The P0/P1 ones are work orders in `QUICK_WINS.md`.

## 5. Stage C of the continuation runbook: what is open and what it is worth

Open queue lines at `eea2994`: PyApp 20, AndroidApp 3, Dashboard 2, Server 1, Workspace 3. See `MASTER_RUNBOOK.md`
section 2 for each line's fate. In short: everything that leads to a releasable V1 stays (the PyApp's V1 block, the
release chain); the PyApp's re-verification is collapsed into the one gathering batch (`PYDM1-P01`); the three
operator lines stop blocking; `PY-V1-DV-15` (a bound Conductor instance) and `PYDM1-O01` fall away.
