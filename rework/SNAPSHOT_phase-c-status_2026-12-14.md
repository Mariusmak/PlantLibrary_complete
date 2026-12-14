# SNAPSHOT — Phase C after the pause: what ran, what works, what is open (2026-12-14)

*Written 2026-12-14 (Fable 5.2, an operator-requested session; Fable because the same session reconciles three
process kits across seven repositories). Read-only work: no suite file was changed, no test was run, no stack was
started. Measured at superproject `9553d37` with the suites at their own `HEAD`. Sources: the packages' checklists,
`git` in all seven repositories, the paused orchestrator's notes in `G:\Programmierung\_orchestrator\` (`STATUS.md`,
`queue.json`), the question register, and the usage counters of the Claude Code session records of 2026-12-03 to
2026-12-05. It decides nothing. What to do next is `PROMPTS_continuation-runbook_2026-12-14.md`; why the process
should change is `PROPOSAL_process-and-layout-reconciliation_2026-12-14.md`.*

## 0. In short

- **Phase C ran for 56 hours and you paused it.** The orchestrator session started 2026-12-03 14:30 and you wrote
  "Pause now" on 2026-12-05 at 22:22 (local time). Nothing has run since. Nothing was lost: no batch was cut off.
- **Three finished batches are not integrated yet.** Server `b21c825` (`SV1-B06`: the security review row closed on
  your sign-off), PyApp `cc9c4e3` (`PY1-B25`) and AndroidApp `ae16e7a` (`AN1-B05`, media) are committed in their
  suites, not pushed, and the superproject does not point at them. Their eleven question rows (`Q-C2-805` to `-815`)
  are not in the register. This is the first step of the continuation runbook.
- **How far it got.** 161 batches ran. Of the 793 rows in the 14 live packages, 409 of the 751 in the 13 packages
  that hold product work are `done`. The Server and SharedContracts are finished for V1 and for the garden planner.
  The Dashboard is nearly finished. The AndroidApp is about two thirds through. The PyApp is the long pole: its GUI
  rework is built but 128 rows still wait for their proof, and 48 V1 rows are open.
- **You can try all four parts today**, after you start Docker Desktop: the Server stack, the Dashboard in a browser,
  the Android app on the emulator against that stack, and the desktop app offline or against the stack (section 4).
- **Three problems grew during the run** (section 5): the plan grew almost as fast as it was worked off (150 new
  batches against 161 run); 432 question rows were written, about 160 of them still wait for your veto; and one
  long-lived orchestrator session held everything together by hand.
- **About 75 planned batches are left** before the release chain can close, plus whatever they find (section 6).

## 1. Where the program stopped

| Fact | Measured 2026-12-14 |
|---|---|
| Superproject | `master` at `9553d37`, equal to `origin/master`; the tree shows three moved gitlinks and nothing else |
| Workspace | `main` `bc3dca9`, pushed, clean |
| SharedContracts | `main` `f8d6e93`, pushed; 7 files under `design/` differ in line endings only |
| Dashboard | `main` `6aae3fe`, pushed; 164 files under `design/` differ in line endings only |
| Server | `main` `b21c825`, **one commit ahead of `origin/main` and of the gitlink** (`4dab90e`) |
| PyApp | `main` `cc9c4e3`, **one commit ahead** (gitlink `498beca`); 64 files under `design/` differ in line endings only |
| AndroidApp | `main` `ae16e7a`, **one commit ahead** (gitlink `ad8863b`); 98 files under `design/` differ in line endings only |
| Line-ending-only files | `git diff --ignore-cr-at-eol` is empty in every suite: no content change waits anywhere (the known state of `Q-C2-39`, `Q-C2-124`). Cause: the Kit's sync writes `design/assets/**` and a few more paths with LF, and each client's `.gitattributes` pins LF only for part of `design/`, so git lists the rest as modified under `core.autocrlf=true` |
| Orchestrator | session `7aea785c`, paused; its watchdog schedule is cancelled; its notes: `G:\Programmierung\_orchestrator\STATUS.md` |
| Resource locks | `queue.json` still names `AN1-B05` as holder of `STACK` and `EMULATOR`; that session ended on 2026-12-05 22:41, so both are free |
| Machine | Docker Desktop is not running; the emulator image `plantlibrary_test_noGUI` exists; a debug APK built 2026-12-05 22:37 exists; PyApp `.venv` and Dashboard `node_modules` exist; G: 868 GB free, C: 484 GB free |

## 2. What ran, stage by stage

| Stage | What it was | Status |
|---|---|---|
| `S1` | Close the master rework (`R-5`) | done 2026-12-03 |
| `S2` | Re-verify the GUI rework of the three clients | **Dashboard:** done except the gate batch `WDM1-B36` and four rows that waited on the Server. **AndroidApp:** 25 rows left in eight batches, mostly legs on the emulator, then the gate batch `ADM1-B23`. **PyApp:** the nine re-verification batches `PYDM1-B51` to `-B59` have not run (128 rows) |
| `S3` | Wave B foundations | Server, SharedContracts, Dashboard and AndroidApp done. PyApp open: `PY1-B08`, `PY1-B11`, `PY1-B01`, `PY1-B00`. Dashboard open: `WD1-B00` (live walkthrough) |
| `S4` | Server V1 endpoints, contract wave 2, the clients' wave D | closed 2026-12-04 23:40. Server and contracts done. Dashboard `WD1-B01`, `-B02` done. AndroidApp `AN1-B01` to `-B05` done, `-B06`, `-B07` open. PyApp `PY1-B02` open, `PY1-B03` blocked on a condition that is met by now |
| `S5` | The garden planner in five suites | closed 2026-12-05 17:41. The cross-client walkthrough (`SY1-GP-02`) passed scenarios 2, 4 and 5 and failed 1 and 3; the five findings `F-GP2-1` to `-5` were routed. Three are fixed (PyApp sync conflicts), two are open (`PYGP1-B21`, `WGP1-B10`). The walkthrough has not been run again |
| `S6` | Harden and release | Server `SV1-B06` done (not integrated yet). Dashboard `WD1-B05` partly. AndroidApp `AN1-B22` partly (the signed build waits for your keystore). PyApp `PY1-B05` not started. The release chain `AN1-B09` → `AN1-B10` with `SY1-B04` → `SY1-B07` → `SY1-B05` has not started |

## 3. Rows per package

Counted from each `TASK_CHECKLIST.md` at the suite's `HEAD`. "Open" is `todo`, `needs-reverify`, `gated` and
`blocked` together; `deferred` rows are not counted as open.

| Suite | Package | Rows | Done | Open | What the open rows are |
|---|---|---|---|---|---|
| Server | `System_V1_Implementation` | 58 | 54 | 1 | `SV-SYNC-REFDATA-01` waits for a recorded decision; 3 rows deferred |
| Server | `Garden_Planner_V1` | 13 | 13 | 0 | |
| SharedContracts | `System_V1_Implementation` | 44 | 44 | 0 | design Configuration at `1.21.0` |
| SharedContracts | `Garden_Planner_V1` | 9 | 9 | 0 | |
| Workspace | `System_V1_Implementation` | 21 | 14 | 7 | `SY1-B03` (one row), then the release chain |
| Dashboard | `System_V1_Implementation` | 41 | 21 | 18 | 8 rows behind `Q-C2-626`; the CI row; two walkthrough rows; 3 static rows |
| Dashboard | `Design_Migration_V1` | 82 | 76 | 6 | `WDM1-B18` (3), `WDM1-B20` (1), the gate batch (2) |
| Dashboard | `Garden_Planner_V1` | 25 | 23 | 2 | `WGP1-B10`, `WGP1-B12`; both may run since the `1.21.0` re-pin |
| AndroidApp | `System_V1_Implementation` | 67 | 37 | 28 | sync hardening, settings, design docs, deferred validations, release |
| AndroidApp | `Design_Migration_V1` | 83 | 41 | 27 | 25 rows to re-verify, the gate batch (2) |
| PyApp | `System_V1_Implementation` | 63 | 12 | 48 | test-tree repair (15 rows), sync, walkthroughs, deferred validations, release |
| PyApp | `Design_Migration_V1` | 199 | 27 | 156 | 128 rows to re-verify, 28 `todo` |
| PyApp | `Garden_Planner_V1` | 46 | 38 | 8 | five follow-up batches from the walkthrough |
| | **Total** | **751** | **409** | **301** | |

The fourteenth live package, Workspace `System_Design_Architecture`, holds 41 deferred rows and no work.

## 4. What you can try today

Everything below is built at the suites' current `HEAD`. "Proven" means a batch row with its validation is `done`;
it does not mean the whole part was accepted. Start Docker Desktop first for everything except the offline desktop.

| Part | Ready? | How | What is in it, and what is not |
|---|---|---|---|
| Server stack | **yes** | In a session in `PlantLibrary_Server`: `/verify-stack up`. It starts the compose stack, runs the migrations and waits for readiness. API `http://localhost:8000`, Keycloak `http://localhost:8080`. Test user `testgrower`, garden `Test Backyard Garden` | All V1 endpoints: catalog and profiles, external search (GBIF, opt-in), manual profiles, tags, enrichment jobs, provider status, admin review, sign-out that ends the Keycloak session, readiness that reports schema skew, the garden planner API, backup and restore, the household install. **Do not reseed**: the seed script empties every garden (`Q-C2-731`) |
| Dashboard | **yes, with the stack** | In `PlantLibrary_Dashboard`: `npm run dev`, then `http://localhost:5173`, sign in as `testgrower` | Plants, Plant profile, Search with external candidates, Add plant, Calendar, Tasks, Locations, Statistics, Admin review, Sources, Settings, the garden planner (view and edit). Not built: refresh species data, retry a job, review categories (`WDM1-B18`), delete a location (`WDM1-B20`). Known defects: the Locations fact line count (`WGP1-B10`), a record deleted on another device shows as a failed save (`WGP1-B12`). The final visual gate is not signed |
| AndroidApp on the emulator, against the stack | **yes** | In a session in `PlantLibrary_AndroidApp`: `/android-validation up`, then `/android-validation install`. The skill starts the emulator without a window; to watch it, start the same image yourself without `-no-window`. The three `adb reverse` rules are needed after every emulator boot | Sign-in through Keycloak, Today, Plants and plant detail, Add with search and the offline inbox, care actions and reminders, photos with upload state and retry, the Sync page. Not yet: sync and conflict hardening (`AN1-B06`), settings and locations (`AN1-B07`), the enrichment trigger (`AN-V1-ADD-05`). No signed release build: only the debug APK |
| AndroidApp on your phone | not checked | The debug APK is `PlantLibrary_AndroidApp\app\build\outputs\apk\debug\app-debug.apk` | No session tried a physical device against this stack; the app is set up for `localhost` through `adb reverse` |
| PyApp offline | **yes** | In `PlantLibrary_PyApp`, with the `.venv` interpreter: `python main.py --offline` | The whole desktop app with the reworked GUI and the garden planner. The GUI rework is built but 128 of its rows are not proven yet, so expect rough edges |
| PyApp against the stack | **yes** | The same, without `--offline`; sign in through Keycloak | Sync with conflict review (the fixes of `PY1-B18` to `-B25`). Open: a queued write may go to the wrong garden's push when you use more than one garden (`PY1-B26`); Locations and the planner can show different counts (`PYGP1-B21`) |
| All clients together | partly | Stack up, then the three clients | The convergence walkthrough passed three of five scenarios on 2026-12-05; fixes for three of its five findings are in. It has not been run again |

**One caution for the PyApp.** Do not run `pytest` there by hand yet. Some tests still open the personal app-data
library unless `PLANT_LIBRARY_APP_DATA` points under `.tmp` (`Q-C2-339`, `Q-C2-346`); the row that makes this safe
for every run, `PY-V1-TEST-07` in `PY1-B14`, is still `todo`. Running the app itself is safe.

## 5. What went wrong or grew, and the questions that arose

1. **The plan grew as fast as it shrank.** The package census counted 185 batches and 562 rows on 2026-12-03 and
   counts 335 batches and 793 rows today. 161 batch keys ran; 150 batches were added. Most new batches hold one or
   two rows that an earlier batch found: 77 of the 181 batch sessions ran a single-row batch.
2. **Thirteen design versions in three days.** The Configuration went from `1.8.0` to `1.21.0`. Every step was a
   SharedContracts batch with its own plan touch, and then a re-pin batch with its own plan touch in each of the
   three clients, even where the client changed nothing but the version number. 41 batch sessions were re-pins or
   design steps.
3. **Questions outran the operator.** The register holds 432 `Q-C2` rows from these 56 hours. One is open
   (`Q-C2-626`). About 160 were answered by the orchestrator with the recommended option and still wait for your
   veto; about 50 of the unconfirmed rows read, widen, narrow or amend a validation cell, a done-when, a scope or a
   contract (a keyword count). The register is 1.1 MB and the runbook's mirror of it is most of the runbook.
4. **Rows wait on a status word, not on a fact.** Several `blocked` and `gated` rows wait for conditions that are met
   by now (`PY-V1-CLIENT-01`, `PY-V1-TAGS-01`, `WD-DM1-PAGE-14` to `-16`, `WD-DM1-WRITE-06`, `WD-GP1-LIST-02`,
   `WD-GP1-SYNC-01`, `WD-V1-CI-01`). Each needs a plan session only to change the word.
5. **Real defects were found by the real-screen runs, and that is the good news.** The cross-client walkthrough
   found a silent overwrite after a sync conflict (`F-GP2-3`), now fixed. The planner's frame-rate bound was missed
   in the Dashboard and in the PyApp and met after several rounds each. The security review found seven items; five
   were fixed and you deferred two with register entries.
6. **Test debt in the PyApp.** Tests that depend on their order, tests that share one database engine, and four known
   failures with owner rows are still open (`PY1-B13` to `-B17`). Every PyApp closeout meets them.
7. **Two password incidents** (a test password reached a session's output in `AN1-B19` and `WDM1-B41`). The
   orchestrator added a rule for stack sessions. The password is the local test identity's.
8. **The orchestrator was one session doing a script's work.** It ran 1,391 turns at an average of 213,000 tokens of
   context and wrote one integration script by hand for each of its 104 cycles. When it paused, everything paused.

## 6. What is open

In the order the dependencies allow. Keys are batches; the package checklists are the truth.

| Lane | Open work | Needs |
|---|---|---|
| Server | A plan act for the enrichment cooldown row your sign-off routed (`Q-C2-764`); `SV-SYNC-REFDATA-01` | the stack for any code row |
| SharedContracts | Nothing planned. New design or contract steps only when a client row needs one | — |
| Dashboard | `WGP1-B10`, `WGP1-B12`; `WD1-B05` again (the CI row); `WD1-B09`; `WD1-B10` after `Q-C2-626`; `WD1-B00`; a plan act for `WDM1-B18` and `-B20`; the gate batch `WDM1-B36` with your sign-off | the stack for most |
| AndroidApp | `AN1-B06` → `AN1-B07` → `AN1-B03` (rest) → `AN1-B09`; `AN1-B17`; `AN1-B08`; the eight re-verify remainders `ADM1-B28` to `-B37`; `AN1-B15`, `AN1-B16`; the gate batch `ADM1-B23`; `AN1-B22` (signed build) | emulator; stack for most; your keystore for the signed build |
| PyApp, sync and planner | `PY1-B26` → `PYGP1-B23`; `PY1-B22`; `PYGP1-B21`; `PY1-B23`; `PYDM1-B71` → `-B72` → `-B73` → `-B74` → `PYGP1-B20`; `PYGP1-B18`, `-B19` | one writer: strictly one after the other |
| PyApp, test tree | `PY1-B13`, `PY1-B15` to `-B17`, then `PY1-B14` again | should run before the re-verification, because every closeout meets these tests |
| PyApp, GUI proof | `PYDM1-B51` to `-B59` (128 rows), `PYDM1-B60`, `-B65` to `-B67`; then the gate batch `PYDM1-B29` | desktop for the right-to-left and real-window legs |
| PyApp, V1 | `PY1-B08`, `-B11`, `-B01`, `-B02`, `-B03`, `-B12`, `-B09`, `-B10`, `-B00`; `PY1-B05` last | stack; desktop and screen for the walkthroughs |
| Release chain | `AN1-B09` → `AN1-B10` with `SY1-B04` → `SY1-B07` → `SY1-B05`; before it a second run of the convergence walkthrough | every client lane above |

## 7. What waits on you

| What | Why it matters |
|---|---|
| The veto list: about 160 `Q-C2` rows taken as (a) | Until confirmed they can still be reversed; `Q-C2-733` keeps or reopens the walkthrough row. The runbook proposes one sitting by groups, not row by row |
| `Q-C2-626` (open) | Eight Dashboard rows wait behind it |
| The AndroidApp release keystore (`Q-C2-772`) | The signed build of `AN-V1-REL-01` cannot be shown without it |
| GitHub repository settings for the Dashboard's and the AndroidApp's CI (the variables for the private SharedContracts repository) | Their remote CI may run red on every push until then |
| The scratch volumes and images `SV1-B06` left | Disk only; sessions never delete volumes or images |
| A copy of a populated library for `PY-DM-RTL-09` (`Q-C2-17`) | One PyApp row stays open until then |
| The Narrator listen for the planner (`Q-C2-459`) and the sign-off of the Dashboard's gate report (`WDM1-B36`) | Attended acts nobody else can do |
| The Design Kit release from the findings list (`O-8`) | Not urgent |
| The decisions of the reconciliation proposal | They shape every batch still to run |

## 8. How this was measured, and what was not verified

- Row and batch counts: a script over the checklists and plans at each suite's `HEAD`; the totals agree with the
  static census (`check_batch_packages.py`: 0 errors, 14 counted packages, 335 batches, 793 rows).
- Session figures: the usage counters of 280 session records under the user profile's Claude Code project folders;
  of each session only the first prompt line was read, to tell a batch run from a plan act.
- The reason for the pause and the orchestrator's last state: the last messages of session `7aea785c` and its
  `STATUS.md`.
- **Not verified:** that the apps start today (no app was launched and no stack was started); the state of the
  stack's database volume; the remote CI state on GitHub; anything about a physical phone. The classification of
  open rows by the kind of proof they need is a keyword search over the validation cells, not a reading of each cell.
