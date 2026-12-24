# Area 5 — Code

Six reviews by Opus sessions, each with its own file under `areas/raw/`, read at superproject `eea2994` (Server
`6482775`, SharedContracts `7480e95`, PyApp `fea9084`, Dashboard `9e42a4f`, AndroidApp `ece9c0e`). This file is the
lead's summary: the counts, what the lead checked at the source, the faults that repeat across the suites, and the
order of repair. Each finding's place, effect, change, size and priority is in its raw file under the id given here.
All P0 and P1 findings that are small enough are work orders in `QUICK_WINS.md` (groups B to M).

## 1. Counts

| Review | File | Findings | P0 | P1 | P2 | P3 | How |
|---|---|---|---|---|---|---|---|
| Server and SharedContracts | `raw/05_code_server_contracts.md` (`SV-01` to `SV-22`, `SC-01` to `SC-04`) | 26 | 2 | 12 | 11 | 1 | read; 8 faults reproduced on in-memory SQLite; nothing on PostgreSQL, MinIO, Keycloak |
| PyApp without the GUI | `raw/05_code_pyapp_core.md` (`PY-01` to `PY-31`) | 31 | 3 | 13 | 13 | 2 | read whole; 9 small scripts on temp data |
| PyApp GUI without the planner | `raw/05_code_pyapp_gui.md` (`PG-01` to `PG-30`) | 30 | 5 | 18 | 6 | 1 | read in large part; 6 offscreen scripts on temp libraries |
| Garden planner, all clients | `raw/05_code_garden_planner.md` (`GP-01` to `GP-32`) | 32 | 3 | 15 | 13 | 1 | read; probes on both clients' code, no app on screen |
| Dashboard without the planner | `raw/05_code_dashboard.md` (`WD-01` to `WD-33`) | 33 | 0 | 13 | 17 | 3 | all of `src/` read; a few unit probes; 11 kept traces read |
| AndroidApp | `raw/05_code_android.md` (`AN-01` to `AN-28`) | 28 | 0 | 11 | 14 | 3 | read only; nothing built or run |
| **Sum** | | **180** | **13** | **82** | **74** | **11** | |

Besides these, `areas/01_unowned_findings.md` lists 100 faults that the 93 session reports of the last two days
named without giving them a row (1 P0, 30 P1); where one is the same fault as a review finding, `QUICK_WINS.md`
names both ids.

## 2. The thirteen P0 and the one unowned P0, each read at the source line by the lead

| Id | Fault | Place | Work order |
|---|---|---|---|
| `SV-02` | The pull cursor can skip a change for good (ids are handed out before commit; a later id can commit first) | `PlantLibrary_Server/app/api/routes/sync.py:522-535` | B-1 (queued as `SV1-B19`) |
| `SV-01` | No plant type can have a picture: nothing writes, serves or syncs one | `app/api/routes/media.py:44,69` | feature F1 |
| `PY-01` | Parallel image downloads overwrite each other: a picture under another author's name and licence | `PlantLibrary_PyApp/app/services/image_service.py:323-329` | D-1 |
| `PY-02` | The desktop's pull moves its cursor past changes it could not apply | `app/services/sync_service.py` pull loop | D-2 |
| `PY-03` | A backup taken while the app writes can be unrestorable; restore is not atomic | `app/services/backup_service.py:36-50,72-84` | D-3 |
| `PG-01`, `PG-02` | "Open plant" on Locations and in the Calendar opens a different plant (ids swapped) | `app/gui/views/locations_view.py:276`, `calendar_view.py:1297`, `main_window.py:1059` | K-1 |
| `PG-03` | Opening a species selects an unrelated garden plant; toolbar Edit and Delete act on it | `app/gui/views/plant_list_view.py:1510` | K-2 |
| `PG-04` | Editing a garden plant after a sync writes old values back and sends them | `app/gui/dialogs/edit_instance_dialog.py:320` | K-3 |
| `PG-05` | "Create manually" after a search saves the searched species | `app/gui/wizard/add_plant_wizard.py:365` | K-4 |
| `GP-01` | The web saves a self-crossing outline; the desktop Inspector raises on it | `PlantLibrary_Dashboard/src/pages/garden-plan/tools/machine.ts:121`, PyApp `garden_plan/inspector.py:361` | F-1 |
| `GP-02`, `GP-03` | An arrow nudge moves the element selected 600 ms later; Ctrl+Z after a nudge undoes the step before | PyApp `app/gui/garden_plan/tools.py:1611-1618` | F-2 |
| `F-GP3-1` (unowned) | After "Keep server" open pages keep the old value and the next edit writes it back | `app/gui/views/settings_view.py:1828-1834` | D-4 |

Also read by the lead: `SV-04`, `SV-06`, `SV-07` (Server), `AN-04`, `AN-05`, `U-AN-02` (phone), `WD-01`, `WD-04`,
`WD-06`, `WD-09`, `WD-11` (web), `GP-07` (planner), `PG-15`, `GUI-D-04` (desktop), `U-PY-01`. No finding the lead
read was wrong. One was corrected: the quarantine list of the PyApp holds 4 tests, not the 24 an older note says.

## 3. Faults that repeat across the suites

These are the same mistake made in several places. Each needs one rule and one check, not thirty repairs.

1. **"Whatever is selected now" instead of "what the user acted on".** The desktop passes two bare integers for
   "profile" and "instance" and three views disagree about their order (`PG-01` to `PG-03`); a nudge is applied to
   the selection of the moment the timer fires (`GP-02`); the web's Retry and Undo use the garden of the moment
   (`WD-03`). Rule: an action carries its target (a small typed reference), from the click to the write.
2. **A stale copy is written back whole.** Desktop edit dialog (`PG-04`), conflict "Keep server" (`F-GP3-1`),
   `keep_mine` on the Server (`SV-14`), the web without `If-Match` (`WD-04`), two writers with one base version
   (`SV-06`), the phone's edit behind its own pending create (`U-AN-01`). Rule: a write carries only the changed
   fields and the version it was based on; the Server locks the record while it compares.
3. **A failure reported as success, or swallowed.** "Sync complete." after a skipped sync (`PG-15`); the pull that
   skips what it could not apply (`PY-02`); a failed lookup cached as "no data" for 60 days (`PY-15`); "upload
   complete" believed unseen (`SV-10`); a short server fault marks a photo failed for good (`AN-13`);
   `_refresh_all_views` swallows every exception. And the reverse on the web: a failed refresh hides good data
   (`WD-01`). Rule: three outcomes everywhere: done, not done (kept for retry, counted, shown), refused (named).
4. **A stand-in hid the fault.** Three `_FakeImageService` classes number files by call count, so the collision
   could not show (`PY-01`); provider fixtures invent payload shapes, so dead and misread providers stay green
   (`PY-06`, `PY-08`); the seed photo is 1 × 1 pixel, so no capture showed that pictures are missing; view tests
   stub the shell, so swapped ids pass (`PG-29`); the Server's default tests never meet PostgreSQL (`SV-21`); the
   phone's token test only ever stores a valid token (`AN-05`). The project rule "never fake the layer under test"
   is right and nothing enforces it. Check: a static guard that lists test classes named like a class under `src/`
   or `app/` (`Fake<Name>`, `Stub<Name>`, `_Fake<Name>`), with an allowlist for process boundaries
   (`areas/04_harness.md`).
5. **One rule written twice or more.** Planner rules on desktop and web with no shared case for nine of them
   (`GP-30`); the licence check in four places (`PY-06`); three provider registries (`PG-17`); three definitions of
   "today" on the web (`WD-19`) and one more in the Server's container clock (`SV-19`); the object catalogue typed
   in three files (`GP-18`). Rule: shared vectors in SharedContracts for every rule two clients implement.
6. **A limit without a word.** 50 species in the planner's library (`GP-16`), 100 rows sorted and 1,000 listed on
   the desktop (`PG-12`), lists cut on the web (`WD-18`), pull and push without limits on the Server (`SV-16`).
   Rule: a cut list says "n of m" and offers the rest.

## 4. Suite by suite, the first things

- **Server.** The sync write path first (`SV-02`, `SV-04` to `SV-06`, `SV-13`), then deletes (`SV-07`), then the
  deploy defaults (`SV-09`, `SV-17`, `SV-18`). Planned from this audit as `SV1-B19` and `SV1-B20`. After them:
  a PostgreSQL leg in the default tests (`SV-21`), members of a garden (`SV-08`), pictures (`SV-01`, `SV-11`).
- **SharedContracts.** The entity schemas do not describe what the Server sends and no check notices (`SC-01`); the
  media contract names routes and fields that do not exist (`SC-02`). One check that validates recorded Server
  payloads against the schemas closes both.
- **PyApp.** Group K (a click reaches the right record), then D (data safety), then the gate (C), then E (plant
  facts), L (wizard, list, sync words), M (screens that cannot be read). The dead second server `backend/`
  (`PY-29`: 28 files, four dependencies, nothing imports it) goes to the archive with one decision entry.
- **Garden planner.** Group F (faults), then the tool registry and the one catalogue source (`GP-30`, `GP-18`)
  before anything is added (feature `GP2-A`).
- **Dashboard.** G-1 to G-7, then G-8 to G-11. Found sound by the reviewer and worth saying: the generated client's
  use, the auth flow, optimistic updates with rollback on the planner, focus handling in dialogs.
- **AndroidApp.** H-1 to H-7. Found sound: tokens encrypted with the Keystore, `allowBackup=false`, one sync pass at
  a time, tombstones, a version guard on pull, reminders that survive a reboot. Structure that slows change
  (`AN-27`), libraries one to two years behind (`AN-25`) and the release build that is never made (`AN-23`) belong
  to the release chain.

## 5. Not read, not run

- Nothing was run against PostgreSQL, MinIO, Keycloak or a device; no gate and no suite (the machine is shared).
- Android: read only. Dashboard: live specs and unit tests mostly searched, not read.
- PyApp GUI: three detail dialogs, `theme_utils.py`, several small widgets and the `.qss` files were not read;
  `plant_list_view.py` lines 1 to 440 not read.
- PyApp core: `tests/` surveyed by search, so "no test" means "no test names it".
- The Workspace has no product code. The superproject's scripts are in `areas/04_harness.md`.
