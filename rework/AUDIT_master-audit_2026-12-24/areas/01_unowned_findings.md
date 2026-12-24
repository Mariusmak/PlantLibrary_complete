# 01 — Findings the headless sessions named and no planned row owns (audit of 2026-12-24)

## Read

- **Input:** `.tmp/audit-2026-12-24/lead/all_results.md`, all 2,749 lines (the 93 reports of 2026-12-23/24).
- **State searched (commits):** superproject `eea2994`, PyApp `fea9084`, Server `6482775`, SharedContracts `7480e95`,
  Dashboard `9e42a4f`, AndroidApp `ece9c0e`, Workspace `7acd725`.
- **Ownership check:** each suite's `TASK_CHECKLIST.md`, `BATCH_PLAN.md`, `STATE.md`, `batches/*.md` and `QUEUE.md`
  (keyword search over all live packages), plus the journals and evidence files a report pointed to for "more findings"
  (PyApp `PYDM1-B52` to `-B56`, `PY1-B26`; Dashboard `WD1-B00`, `-B15`, `-B16`, `-B18`; Android `ADM1-B45`, `AN1-B06`;
  Workspace `SY1-B09` § 6).
- **Source opened to confirm:** marked **[src]** in the "place" column. Everything else rests on the session's report.
- **Not done:** no test, gate, build or app was run; other journals and evidence packs were not read; nothing under
  `.tmp/orchestrator/runs/` was analysed; open items older than these 93 reports (for example the Android `STATE.md`
  list) were not collected unless a report repeated them.
- **Choice made:** "owned" means a row or an open queue line covers the fault. A journal, a `STATE.md` note or a
  "proposed row" is not an owner.

**Read this first:** `SY1-B09` proposed the ids `PY-V1-SYNC-11`, `PY-V1-SYNC-12` and `PY-V1-DIAG-02` for its findings
`F-GP3-1`, `-3`, `-2`. All three ids now belong to **different** rows (`PY1-B27`, `PY1-B28`). The three findings look
owned and are not.

## Unowned findings

### PyApp

| id | source step | what is wrong | place | kind | pri | size | owned by |
|---|---|---|---|---|---|---|---|
| F-GP3-1 | SY1-B09, PY1-B23 | After "Keep server" from Settings the planner and open pages still show the old value, and moving the area then writes the old position back for the next sync to send. | `app/gui/views/settings_view.py:1828-1834` (only refreshes its own status) **[src]** | data | P0 | M | nothing found |
| U-PY-01 | PYDM1-B55 | Your own photo added to a plant (also in the Add wizard) never appears, although the app says it was added. | `app/services/image_service.py:131` stores no licence, `:176` hides rows without one; `add_plant_wizard.py:1305` **[src]** | bug | P1 | S | nothing found |
| U-PY-02 | PY1-B29, PYDM1-B65 | Closing the app while a sync, export, list load or USDA download runs kills the process abnormally. | `main_window.py:416` `closeEvent`; `settings_view.py:1005` | bug | P1 | M | nothing found (`PY-DM-FIX-26` fixed only the plant list) |
| F-GP3-2 | SY1-B09, PY1-B22 | The desktop app died with an access violation while a plant was dragged in the planner. | garden planner; `validation/SY1-B09_…md` | bug | P1 | M | nothing found. `PY1-B27`/`-B29` (after it) may have removed the cause; not re-tested |
| U-PY-03 | PYDM1-B53 | A dialog's buttons lose their style on opening: Save is not green, Delete is not red. | `resources/styles/*.qss`, dialog scaffold | UX | P1 | M | nothing found |
| U-PY-04 | PYDM1-B53 | Disabled primary, outline and ghost buttons look enabled. | `resources/styles/light.qss:591` | a11y | P1 | S | nothing found (build with U-PY-03) |
| U-PY-05 | PY1-B26 | One pull cursor serves all gardens, so a pull after switching may skip a change. | `app/services/sync_service.py` `last_pull_cursor` | data | P1 | M | nothing found (`PY-V1-DV-14` only records the cursor) |
| F-GP3-3 / U-PY-06 | SY1-B09, PYDM1-B52, -B53 | Sync, conflict and provider times are UTC shown as local time. | `app/gui/widgets/formatters.py:91-98` (no zone conversion) **[src]** | bug | P1 | S | nothing found |
| U-PY-07 | PYDM1-B52 | "Any region" is sent to the plant providers as if it were a region. | `wizard/steps/step1_enter_name.py:261` **[src]** (stores the combo text) | bug | P1 | S | nothing found |
| U-PY-08 | PYDM1-B52 | After one failed search the match banner stays red over a later good result. | `wizard/steps/step2_choose_match.py:997`, reset only `:1318` | bug | P1 | S | nothing found |
| U-PY-09 | PYDM1-B56 | Deleting a location keeps its care task with no plant or place: never in the Calendar, still counted as due, and the delete prompt says nothing. | `task_repo.py:256` counts it **[src]**; `locations_view.py` | data | P1 | M | nothing found |
| U-PY-10 | PYDM1-B55 | The Dashboard rebuilds its task rows every 30 s, so a keyboard user loses the focus. | `dashboard_view.py` | a11y | P1 | S | nothing found |
| U-PY-11 | PYDM1-B56 | The popup opened from a Calendar marker focuses no control. | `calendar_view.py` `_open_task_popup` | a11y | P1 | S | nothing found (must precede `PY-V1-DV-13`) |
| U-PY-12 | PYDM1-B53, SY1-B09 | Screen readers cannot find the Dashboard's "Open" buttons or the conflict row's "Review conflict". | `dashboard_view.py`; conflict list dialog | a11y | P1 | M | nothing found |
| U-PY-13 | PYDM1-B54 | Month chips are 28 px high (minimum 32); this holds `PY-DM-FIX-20` and three more rows and can turn the gate red (`cmp16`). | `light.qss:755`, `dark.qss:760` | a11y | P1 | S | nothing found (`STATE.md` Holds: "waits for a plan act") |
| U-PY-14 | PYDM1-B52 | Pills and badges, and the toolbar search field, draw square corners; `PY-V1-DV-08` will fail on it. | `radius_full` 999 in both QSS; `theme_utils.py:267` | UX | P1 | S | nothing found |
| U-PY-15 | SC1-B23, SC1-P02 | The desktop still draws a field in error with an edge of about 1.45:1: design 1.22.0 is not taken over. | `design/conformance/CONSUMED_DESIGN.md` = 1.21.0 **[src]** | a11y | P1 | S | nothing found |
| F-GP3-4 | PYGP1-B21, SY1-B09 | A location deleted on the Locations page leaves a nameless outline; by the code an act on it can reach another area (not driven). | garden planner / Locations delete | data | P1 | M | nothing found (`PY-GP1-AREA-02` proposed only) |
| U-PY-16 | PY1-B26 | Changes queued for a garden that is gone or left stay "failed" for good, with no way to drop or move them. | sync outbox; Settings | UX | P2 | M | nothing found |
| U-PY-17 | PY1-B26 | A write is re-routed to its own garden by matching the Server's rejection text; a reworded message leaves it waiting. | `sync_service.py` | data | P2 | S | nothing found |
| U-PY-18 | PYGP1-B23 | In the conflict review two different records with the same name look equal. | `sync_conflict_dialog.py` | UX | P2 | S | nothing found |
| U-PY-19 | PYGP1-B23 | A null field in the manual conflict form is saved as an empty string. | same dialog | data | P2 | S | nothing found |
| U-PY-20 | PYGP1-B23 | Raw ids still show in conflict titles ("Tag Link 1234abcd") and in `tag_link.entity_id`. | same dialog | UX | P2 | S | nothing found |
| U-PY-21 | PYDM1-B53 | Frames inside dialogs paint the page colour, and the compact sidebar cuts its icons. | both QSS; `dialog_scaffold.py` | UX | P2 | M | nothing found |
| U-PY-22 | PYDM1-B55 | Captions lose "&" ("Pests  diseases", "Save  close"). | `plant_detail_view.py:866,931,1021,1039`; `provider_setup_dialog.py:258`; `settings_view.py:553` | bug | P2 | S | nothing found |
| U-PY-23 | PYDM1-B55 | The reason on a disabled menu entry has 2.5:1 contrast in the light theme. | `QMenu` disabled style | a11y | P2 | S | nothing found |
| U-PY-24 | PYDM1-B73 | Long names are clipped in the Dashboard's Plant column (and likely "Confidence and source"). | `dashboard_view.py` | UX | P2 | S | nothing found |
| U-PY-25 | PYDM1-B54, -B56 | Counts never use the singular: "1 plants", "1 profiles", "1 sub-locations". | `plant_list_view.py:1888` **[src]**; Statistics; delete prompt | UX | P2 | S | nothing found (`PY-DM-SHELL-05` covers the status line only) |
| U-PY-26 | PYDM1-B52 | Offline, Wikidata reads "No new data - Responded normally". | `wikidata_provider.py:326-336` | bug | P2 | S | nothing found |
| U-PY-27 | PYDM1-B52, -B53 | The Add plant window opens with its bottom below the screen. | wizard | UX | P2 | S | nothing found |
| U-PY-28 | PYDM1-B52 | Small drawing faults: chip word cut ("Low confider"), "Review conflict" overlaps its row, native price spinbox, light accent in dark, second focus rectangle, raw date `2026-12-24`, odd Tab order in the genus list. | Admin review, wizard, both QSS | UX | P2 | M | nothing found |
| U-PY-29 | PYDM1-B55 | Field codes reach the user ("Review {plant} {field_name}", "Water Requirement") and a direct search match still shows a percent. | Dashboard names; Admin review; Search | a11y | P2 | S | nothing found |
| U-PY-30 | PYDM1-B56 | Statistics gives bloom periods no text, and a failed load shows no error and no Retry. | Statistics view (Assertions 8, 9) | UX | P2 | M | nothing found |
| U-PY-31 | SY1-B09 § 6 | Names are cut in the conflict list and the planner's garden list, and the delete dialog counts "2 plants" where elsewhere 4. | conflict list; planner | UX | P2 | S | nothing found |
| U-PY-32 | PY1-B22 | With a second app instance open the log cannot roll over and ordinary records are lost. | `app/logging_config.py` | bug | P2 | S | nothing found (`PY-V1-OPS-01` is open but does not name it: amend) |
| U-PY-33 | PY1-P02 | `PySide6>=6.8` lets the release build take the version that crashed at startup. | `pyproject.toml:12` **[src]** | harness | P2 | S | nothing found (`PY-V1-REL-01` does not name it: amend) |
| U-PY-34 | PY1-P01 | The release rows' validations are not commands ("packaged smoke", "doc review"). | `TASK_CHECKLIST.md:55-56` **[src]** | harness | P2 | S | nothing found (needed before `PY1-B05`) |
| U-PY-35 | PY1-B13, PYDM1-B53 | ruff is not pinned; `.venv` 0.17.6 reports 689 errors the gate's 0.15.20 passes, so CI can go red. | `pyproject.toml` | harness | P2 | S | nothing found |
| U-PY-36 | PY1-B13, PYDM1-B55 | Tests replace real services (`FakeBackupService`; an image-service stand-in that hid U-PY-01). | `tests/integration/test_first_sync_assistant.py`; `tests/test_phase11_plant_detail_view.py` | harness | P2 | S | nothing found |
| U-PY-37 | PYGP1-B21 | Seven Settings tests read with no library of their own and leave a database file. | `tests/gui/test_other_views.py` | harness | P2 | S | nothing found |
| U-PY-38 | PYDM1-B67 | A gate took 15 instead of 5-6 min; seven tests passed the one-minute limit in the parallel run. Cause not looked at. | gate | flaky test | P2 | S | nothing found |
| U-PY-39 | 15+ PyApp steps | 64 files under `design/` always show as modified (line endings only). | `design/**`, `.gitattributes` | harness | P2 | S | nothing found (`Q-C2-39` is a manual workaround) |
| U-PY-40 | PYGP1-B20 | A placed plant dragged in from the garden list still toasts "Moved …". | `garden_plan/tools.py` | UX | P3 | S | nothing found |
| U-PY-41 | PYDM1-B56 | Harvest's button is primary (contract: outline); the edit dialog's title says "Edit location", not the name. | Calendar; Locations | UX | P3 | S | nothing found |
| U-PY-42 | PYDM1-B65 | A list view closed during its first load would stay on the skeleton (no path in the app today). | `plant_list_view.py` | bug | P3 | S | nothing found |
| U-PY-43 | PYDM1-B54, -B66, PY1-B23, PY1-B14 | Leftovers: `plant_list_view.md` says "specimens"; two Delete triggers escape a grep; `D-10` is outdated; one test compares `instance_count`; `.tmp/p/app-data` folders pile up. | named in the reports | doc | P3 | S | nothing found |

### AndroidApp

| id | source step | what is wrong | place | kind | pri | size | owned by |
|---|---|---|---|---|---|---|---|
| U-AN-01 | AN1-B06 | A new plant and an edit to it, both still waiting, go up as two changes and the edit conflicts with yourself. | `core/sync` push; `QueuedUpdatesTest.anEditBehindAPendingCreate_…` | bug | P1 | M | nothing found |
| U-AN-02 | AN1-B06 | Undoing a synced task completion never clears the completion time on the Server. | `core/sync/…/PayloadJson.kt:24-28` drops nulls; Server `sync/registry.py:499` changes it only if the key is present **[src]** | data | P1 | S | nothing found |
| U-AN-03 | SC1-B23, SC1-P02 | The phone does not yet draw the stronger edge of a field in error (design 1.22.0). | pin 1.21.0 **[src]** | a11y | P1 | S | nothing found |
| F-B44-01 | ADM1-B44 | An instrumented test can deadlock in its teardown and hang the gate for an hour. | `core/sync/src/androidTest/…/SyncPolicyTest.kt:134-139`, unchanged by `ADM1-B45` **[src]** | flaky test | P1 | S | nothing found |
| F-B45-01 / F-B44-02 | AN1-B08, ADM1-B44, -B45 | Two `SettingsAccountTest` cases fail now and then (5 s wait for a 10 s job; keyboard moves the button). | `app/src/androidTest/…/SettingsAccountTest.kt` | flaky test | P1 | S | nothing found (`ADM1-B46` only says "not this batch's fault") |
| U-AN-04 | AN1-B03 | The plant page's About section does not show that plant's identification job with Retry. | plant page (`PlantDetailScreen.kt`) | UX | P2 | M | nothing found (`AN-V1-ADD-06` proposed only) |
| F-B33-04 | ADM1-B33 | More can list an identification job with no plant name (read in code, not seen). | `MoreViewModel.kt:119` | bug | P2 | S | nothing found |
| F-B33-05 | ADM1-B33 | At font size 2.0 "Waiting to sync" pushes Today's chevron under the text. | `HomeScreen.kt` | a11y | P2 | S | nothing found |
| U-AN-05 | ADM1-B30, -B45 | `AN-DM1-THEME-01` is unblocked but no queue line re-runs it (`ADM1-B30` must be picked by key). | `implementation/QUEUE.md` **[src]** | harness | P2 | S | row open, no queue line |
| U-AN-06 | AN1-B09, -B16, ADM1-B33.2, -B23.2 | TalkBack was never listened to, group labels not heard as headings, and Sync/Conflicts/Resolve not walked by keyboard. | those pages | a11y | P2 | M | nothing found (attended listen, `Q-C2-308`) |
| U-AN-07 | AN1-B08 | At font size 2.0, 10 of 55 device tests failed; nine were never investigated and the count was not re-measured. | `app/src/androidTest` | a11y | P2 | S | unclear (`AN1-B09` fixed several faults); confidence low |
| U-AN-08 | AN1-B22 | The signed release APK was never installed on a device. | release build | harness | P2 | S | nothing found |
| U-AN-09 | AN1-B03, AN1-P01 | Three docs still put the identification job in the outbox; the suite `CLAUDE.md` says fourteen modules. | `docs/`, `CLAUDE.md:5` **[src]** | doc | P3 | S | nothing found |
| U-AN-10 | AN1-B06, -B09 | No test for Retry's sync request or the one-pull lock; sync speed with many records never measured. | `core/sync` | harness | P3 | S | nothing found |

### Dashboard

| id | source step | what is wrong | place | kind | pri | size | owned by |
|---|---|---|---|---|---|---|---|
| F-WD1-B15-10 | WD1-B15.2 | With the Server unreachable, one press of Refresh empties Locations, Admin review and the garden plan, under a banner that says the data is still shown; other pages add errors. | `pages/locations/LocationsPage.tsx:183-194` **[src]**; `SourcesPage.tsx:150` has the right condition | bug | P1 | M | nothing found |
| F-WD1-B10-12 | WD1-B10.2 | Four live specs write into the first garden of an unordered list, and the test account also holds the operator's own garden. | `e2e/live/dv-operations.spec.ts:439`, `dv-toast.spec.ts:163,216` (PATCHes a plant), `qa-resilience.spec.ts:78,775`, `dv-due-today.spec.ts:55` (read only) **[src]** | data | P1 | S | nothing found |
| U-WD-01 | 10 steps (see Recurring) | Live gates go red on single refused connections to port 5173; about 22 min lost each time. | dev server; `vite.config.ts` has no `server.watch.ignored` **[src]** | flaky test | P1 | M | nothing found |
| F-WD1-B22-01 | WD1-B22 | The garden plan's plant library shows only the first 50 of 84 species and does not say so. | `pages/garden-plan/panels/PlantPanel.tsx:94` `LIBRARY_LIMIT` **[src]** | bug | P1 | S | nothing found |
| U-WD-02 | WD1-B18 | At 1280 px the Calendar's day detail squeezes a task title to about 25 px, breaking words. | Calendar day detail, `pages.css` | UX | P1 | S | nothing found |
| F-WD1-B17-08 | WD1-B17.2 | For a viewer at 1280 px the reason beside "Complete" squeezes the Dashboard's task names to a few letters. | Dashboard task rows | UX | P2 | S | nothing found |
| U-WD-03 | WD1-B15 | The sidebar is as tall as the page: on Plants "Sign out" and the connection state start about 2,560 px down. | app shell | UX | P2 | S | nothing found |
| U-WD-04 | WD1-B15 | Primary, secondary and ghost buttons and chips have no hover colour; radio border and pressed danger colour are off. | components CSS | UX | P2 | S | nothing found |
| U-WD-05 | WD1-B00 | The Dashboard says "Broken images · 3 waiting for a decision", but no decision is offered. | Dashboard / Admin review | UX | P2 | S | nothing found |
| U-WD-06 | WD1-B00 | Every overdue Calendar marker is cut right after "overdue", so tasks cannot be told apart. | Calendar grid (contract asks for the cut) | UX | P2 | M | nothing found |
| U-WD-07 | WD1-B16, WD1-B00 | Sources at 1280 px: job message and times need sideways scroll, an undeclared warning notice, plus toolbar and header nits. | Sources; toolbar | UX | P2 | S | nothing found |
| F-WD1-B10-11 | WD1-B10 | Completing a task deleted on another device says "Couldn't save" with a Retry that can only fail. | Dashboard / Calendar | UX | P2 | S | nothing found (needs a contract text) |
| U-WD-08 | WD1-B22 | If "Create garden" succeeds but its answer is lost, the old toast's Retry can make a second garden. | Create garden page | data | P2 | S | nothing found |
| F-WD1-B22-02 | WD1-B22 | Pages may remount again and again while reading the memberships keeps failing (review only, not reproduced). | app shell | bug | P2 | S | nothing found |
| F-WD1-B19-01 | WD1-B19 | "Provider readiness" is a name on an element without a role (Search, Add plant). | provider badges | a11y | P2 | S | nothing found |
| F-WD1-B19-02 | WD1-B19 | Admin review's comparison table and Statistics' tables get no tab stop if they scroll (not measured). | those pages | a11y | P2 | S | nothing found |
| WD-GP1-AREA-03 (proposed) | SY1-B09 | After another device removed an area's outline, the Inspector still offers "Remove from plan". | garden-plan Inspector | UX | P2 | S | nothing found |
| U-WD-09 | WD1-B05, -B18, WGP1-B12, -B13 | A cold dev server eats up to 56 of the first test's 60 s; `dv-a11y` reads Search's status before providers answered. | `e2e/live`, `gate.toml` | flaky test | P2 | S | nothing found |
| U-WD-10 | WGP1-B12 | The 409 toast names the step, not the record; undo on a removed record says "changed", not "deleted". | `commands/useCommands.ts` | UX | P3 | S | nothing found |
| U-WD-11 | WDM1-B20 | The garden plan could now offer "Delete location" (`GP-DEC-06`). | garden plan | UX | P3 | M | nothing found |
| U-WD-12 | WD1-B00, SY1-P02, WD1-B20 | Plural text for one provider and a conflicts-only subtitle on all Admin tabs; no row writes `WD1-B05`'s release notes; auth doc misses a case (`F-WD1-B20-01`). | Add plant, Admin review, docs | doc | P3 | S | nothing found |
| F-WD1-B19-03 | WD1-B19 | A conflict in the dev garden was resolved while that session ran nothing; source unexplained. | dev stack | harness | P3 | S | nothing found |

### Server

| id | source step | what is wrong | place | kind | pri | size | owned by |
|---|---|---|---|---|---|---|---|
| CC-79 (`D-3`) | WD1-B17 | A deleted plant's open tasks are still listed and counted ("1 task due today" above an empty list). | `app/api/routes/tasks.py` `list_tasks` and `dashboard_support.py:111-120` do not filter `PlantInstance.deleted_at`; `sync/registry.py:896` does not cascade **[src]** | bug | P1 | S | nothing found (Dashboard filed it as a "Server finding"; no Server row) |
| F-WD1-B16-11 | WD1-B16.2, WD1-B10.2 | Locations and gardens come in no fixed order, so the location tree reshuffles between loads. | `routes/locations.py:138` no `order_by` **[src]**; gardens list | bug | P2 | S | nothing found |
| U-SV-01 | PY1-P03 | Creating a plant profile takes no client id or care data: a lost answer can leave a duplicate that cannot be deleted. | `POST /plant-profiles` | data | P2 | M | nothing found (`PY1-B28` lists it as a known limit) |
| U-SV-02 | PY1-P03 | A pushed plant shares its profile with the garden but not the profile's taxon (scientific name). | sync push | data | P2 | M | nothing found |
| U-SV-03 | AN1-B16 | Plant position, confidence per field, and quantity, unit and product of a care event are never served although the plant page asks for them. | read routes; SharedContracts | bug | P2 | L | nothing found |
| U-SV-04 | WD1-B05, WDM1-B20, SV1-B18 | No length limit on some texts; any location delete is accepted (the web is the only guard); each stack test leaves rows in the dev database. | API schemas; delete route; `tests/stack` | bug | P3 | S | nothing found |

### SharedContracts

| id | source step | what is wrong | place | kind | pri | size | owned by |
|---|---|---|---|---|---|---|---|
| U-SC-01 | SC1-P02 | A field in warning state has an edge of 1.25:1 (light), 1.56:1 (dark): the design has no warning state for fields. | design roles | a11y | P2 | M | nothing found |
| U-SC-02 | ADM1-B45 | Glyphs for the care strip, More's Sync row and "Capture now" are missing (words only), and a label for "Keep the other device's change". | design assets, copy keys | UX | P2 | M | nothing found |
| U-SC-03 | AN1-B03, -B06, -B07, WDM1-P01, -B18, WD1-B00, -B10, -B20, -B22 | Many shown texts have no contract key (job states, empty/error texts, singular blocked delete, "no match", session check), so each app words them itself; Refresh/Retry are still marked unplanned. | page contracts | doc | P2 | M | nothing found |
| U-SC-04 | SC1-P01 | Pressing Identify again within an hour answers "Done" at once, with no words why nothing ran. | plant page contract `R5` | UX | P2 | S | nothing found (noted in `STATE.md:50`) |
| U-SC-05 | WD1-B16, PYDM1-B66, WDM1-B20, ADM1-B34, -B32 | Contracts disagree with the apps: "Plants here" (own vs sum), old count names, Delete still a gap, IA §3.5, wrap vs "no silent second line". | `PageContract_Locations`, IA, `C-05` | doc | P3 | S | nothing found |

### Superproject and Workspace (process, harness)

| id | source step | what is wrong | place | kind | pri | size | owned by |
|---|---|---|---|---|---|---|---|
| U-SY-01 | PYDM1-B55, AN1-B16 | Two questions for the operator are not on the open-questions page, which says "none is open": AI gap fill on Re-enrich (can send plant text to the Claude API unannounced) and whether ticking "Water" records a watering. | `rework/REGISTER_open-questions_2026-12-22.md` **[src]** | harness | P1 | S | nothing found (PyApp `STATE.md:87`; `ADM1-B45` leaves the tick out) |
| U-SY-02 | PYGP1-B18 | An unattended session deleted 15,489 files and a tracked fixture through `find -delete` with an unset variable; no guard was added. | `.claude/settings.json` deny list has no such entry **[src]** | harness | P1 | S | nothing found (`Q-C2-832` only restores the file) |
| U-SY-03 | AN1-B16, SV1-B18, WD1-B10.2, -B16, -B17 | Sessions share one stack and account with the operator's garden and leave test gardens, plants, jobs behind (31 gardens seen, two "Test Backyard Garden"). | local stack; live specs | harness | P2 | M | nothing found |
| U-SY-04 | many | `STATE.md` status tables are wrong after most batches, because a batch may edit only three sections. | `run-batch` §6 | doc | P2 | S | nothing found |
| U-SY-05 | SY1-B03, SC1-B22, SY1-B09 | `SUITE_HANDOFFS.md` is partly stale and `SY1-B09`'s proposed row ids collide with real rows. | Workspace package | doc | P2 | S | nothing found |
| U-SY-06 | PY1-B22 | Apps started from agent sessions have Windows Error Reporting off, so "no Windows error" proves nothing. | `gui-validation` skill: use `CREATE_DEFAULT_ERROR_MODE` | harness | P2 | S | nothing found |
| U-SY-07 | WGP1-B13, WD1-P01, SY1-B09 | The nightly baseline still lists three fixed reds; the deferred-validations register is stale; the walkthrough's need for a SharedContracts export is unwritten. | `scripts/orchestrator/nightly_baseline.txt` **[src]**; `rework/` | doc | P3 | S | nothing found |

**Counts (table rows)**

| Suite | P0 | P1 | P2 | P3 | total |
|---|---|---|---|---|---|
| PyApp | 1 | 17 | 24 | 4 | 46 |
| AndroidApp | 0 | 5 | 7 | 2 | 14 |
| Dashboard | 0 | 5 | 13 | 4 | 22 |
| Server | 0 | 1 | 4 | 1 | 6 |
| SharedContracts | 0 | 0 | 4 | 1 | 5 |
| Superproject/Workspace | 0 | 2 | 4 | 1 | 7 |
| **All** | **1** | **30** | **56** | **13** | **100** |

## Already owned (checked)

- Android Snooze calendar without task days, `GAP-AN-88`: `ADM1-B46` / `AN-DM1-COMP-19`; `GAP-AN-89` to `-91`: `AN-DM1-COMP-20`.
- Android focus rings `GAP-AN-63`, `-64` and `AN-V1-UI-03` to `-09`: taken over and done by `ADM1-B45` (except the care-task tick, see U-SY-01).
- `F-B02-11` (Plants search at 2.0) and `F-B35-05` (Camera subject): done in `ADM1-B45` (`AN-DM1-PLANTS-03`, `-CAMERA-04`).
- `F-B32-02` (toast cut) and `F-B02-04` (Plants place): `ADM1-B44`.
- `F-B33-01`, `-02` (names, broken words): `ADM1-B33`; `F-B34-01` to `-06`: shared header, `ADM1-B34`.
- Android offline banner over the title, status bar, Snooze Save out of reach: `AN1-B09`.
- Android sign-off of the design: `Q-C2-839`, answered 2026-12-24 14:25; `ADM1-B23.2` resumes.
- PyApp startup crash (`PYDM1-B74`, `PY1-P02`): `PY1-B27` / `PY-V1-DIAG-02`.
- PyApp teardown flakes, "no such table", `test_enrichment_worker.py` crash, 100 ms save test (PY1-B16, -B26, -B29, PYGP1-B18/-B19/-B21/-B23, PYDM1-B71): `PY1-B29` (`PY-V1-DIAG-03`, `PY-V1-TEST-01`, `-19`).
- PyApp first sync of the desktop library (8 plants, rejected rows, profile links): `PY1-B28`; user tags still rejected: `PY-V1-TAGS-01` (blocked, `PY1-B03`); Server side: `SV1-B00` / `SV-SYNC-REFDATA-01`.
- PyApp logging stops after migrations: `PY-V1-OPS-01` (`PY1-B11`).
- PyApp quarantined tests (add flow, job row): `PY-DM-ADD-01`, `-ADD-03` (`PYDM1-B57`), `PY-DM-SWEEP-01` (`PYDM1-B58`).
- PyApp filter-panel and Source-dialog tests: `PY-DM-FIX-19`, `-23` (done). Re-enrich asking unchosen providers and six more: fixed in `PYDM1-B55`.
- Dashboard long names, toasts, Sources sections: `WD1-B18`; four small a11y faults: `WD1-B19`; shell faults `F-WD1-B15-01` to `-09`: `WD1-B20`, `-B21`; `F-WD1-B16-01` to `-10`: `WD1-B22`; `F-WD1-B17-01` to `-07`: `WD1-B23`.
- Dashboard long garden name in the sidebar (`WD1-B18`): fixed by `WD1-B22` (`components.css:1343`). "Loaded at" on Sources (`WDM1-B18`): now in `SourcesPage.tsx:96-100`.
- Dashboard red live specs (nav, place, paint): `WGP1-B13`. Three design deviations for sign-off: `WDM1-B36`.
- Design 1.22.0 for the Dashboard: `WD1-B21`.
- Workspace `SD-GAP-005` still open: `SY1-REL-03`.

## Decisions taken "for review" and "Needs you"

"Narrows" = a proof or done-when was read more weakly than written, or closed beside a known failure.

**Still wanting the operator**

- `PYDM1-B55`: should Re-enrich always run the AI gap fill (recommended: offer it as its own choice)? `DMD-122` (3). Not on the register.
- `AN1-B16`: should ticking "Water" also record a watering? (no file). Not on the register.
- `PY1-P03`: review `Q-C2-833` (desktop profiles are created on the Server and cannot be deleted there) **before `PY1-B28` runs**; it is queued now.
- `PY1-P01`: `Q-C2-838` chosen for you; the save tests no longer notice a slow disk or more frequent disk waits. **Narrows.**
- `AN1-B07`: logging out on one phone signs out the user's other phones; kept as the row says (`D-2026-12-23-07`).
- `AN1-B22`: keep a second copy of the release keystore and passwords; a debug install must sync before uninstall.
- `PYDM1-B60`: after the push, read the GitHub `design-conformance` run; the row stays open until then (`DMD-124`).
- `WDM1-B36` (queued): the Dashboard design sign-off, with three proposed deviations (698 kB script, links under 32 px, nothing below 640 px).

**Narrows a proof or done-when**

- `ADM1-B28`: dark and right-to-left of the chevron were inferred from another page; capture from an older build.
- `ADM1-B32.2`: `COMP-03` closed although the filled-button focus ring failed in another leg; 44 dp accepted elsewhere (`AVD-04`).
- `ADM1-B33.2`: the orchestrator answered `Q-C2-834` (a): Add and Resolve keep the saved scientific name until a sync. **Done-when gets an exception.**
- `ADM1-B33.2`: `COMP-11` closed although its focus ring was invisible on filled buttons (since repaired).
- `ADM1-B35`: Camera row closed without the subject line (since built).
- `ADM1-B37`: two grep counts differ from the row cell and were read as met.
- `AN1-B09`: "checklist passes" read with a known gap (list rows at 200 %); 44 dp where the anchor says 48.
- `AN1-B22`: the migration-test leg is read from another batch's run.
- `PY1-B26`: the row's test command was run split by file; four additions beyond the row (`D-2026-12-23-06`).
- `PY1-B29` / `PYGP1-B21`: the save test judges a median of 20 (`Q-C2-829`, `-830`).
- `PYDM1-B52`: one check run without `--offline`; `regression_scope.py` legs read as the gate (`DMD-119`). Same reading in `-B53`, `-B54`, `-B56` (`DMD-120`, `-121`, `-123`).
- `PYDM1-B54`: three greps of `PY-DM-CTL-01` read as superseded (`DMD-121` (3)).
- `PYDM1-B60`: "design 1.9.0 unchanged" read as "moves no design version" (`DMD-124`).
- `PYDM1-B65`: "no result signal named finished" read for one worker only (`DMD-125`).
- `PYDM1-B66`: the living count stays in `living_quantity`, not `instance_count` as the row says (`DMD-126`).
- `PYGP1-B20`: one existing test expectation changed although the row asked for none (`GP-DEC-32`).
- `WD1-B05`: focus return proven on the production build only; "longest text" read as 200/4000 characters.
- `WD1-B09`: the token test that passed is a rewritten 10-test file, not the 5-test file that failed at base.
- `WD1-B10`: the accessibility spec adds data by SQL because no route makes it.
- `WD1-B16`: "Plants here" of a parent counts its own plants (row) while `PageContract_Locations` `R3` asks for the sum.
- `WD1-B17`: `DV-24` closed although its spec holds one fault outside its clauses.
- `WD1-B15.2`: `DV-18` closed beside `F-WD1-B15-10`, which no done-when clause covers.
- `ADM1-B23`: `Q-C2-837` (a) "not yet", chosen by the orchestrator; no proof narrowed.

**Other choices for review (behaviour or wording, no proof weakened)**

- `ADM1-B31`, `-B34`: older captures read, not retaken; the IA is older than the app.
- `ADM1-B32`: long button labels wrap although `C-05` forbids a silent second line (`B32-RUN2`).
- `ADM1-B44`: toast actions move under the message; message limit stays three lines.
- `ADM1-B45`: a log with "Add details" open is held from sync; a second tap within 1 s counts as one.
- `ADM1-P01`: `F-B02-04` judged fixed from code, so test first.
- `AN1-B03`: jobs re-read after each sync; own wording for "no match"; failure reason kept only in memory.
- `AN1-B06`: what Retry/Edit/Discard do; discarding a never-sent plant deletes its logs and photos after a confirmation; empty server value clears the phone's; low battery stops only periodic sync.
- `AN1-B07`: logout keeps synced data and waiting changes on the phone; files cells read broadly.
- `AN1-B08`, `-B15`, `-B16`: generated `DESIGN.md`; `--rerun`/`--parallel` added; seed without truncate, scores are the session's judgement.
- `AN1-P01`: `AN-V1-DV-13`, `-14` deferred.
- `PY1-B13` to `-B17`, `-B22`: offline smoke judged by exit code; small test-shape choices; crash logging also covers threads and all Qt messages.
- `PY1-B23`: the sync toast counts all unresolved conflicts, stays 6 s.
- `PY1-B27`: 0 crashes in 40 is a count, not a proof.
- `PYDM1-B67`: Space now opens a rail item; proven offscreen only.
- `PYDM1-B71` to `-B73`: evidence placement; an extra stacking assertion; "Open" keeps its natural width.
- `PYGP1-B23`: unnamed reference fields still show ids and can be typed.
- `SC1-B22`, `-B23`, `-P02`: contract states two Server rules; error badges, notices, toasts and panels get the stronger edge too.
- `SV1-B18`, `SV1-P01`: patch version; the hour is a code constant; failed jobs do not hide a completed one.
- `SY1-B09`, `-P01`, `-P02`: tested an earlier PyApp commit; all five scenarios re-run; release chain waits for more evidence.
- `WD1-B18`, `-B20`, `-B22`, `-B23`, `WDM1-B18`, `-B20`, `-P01`: new UI texts without contract keys and small layout or retry behaviours (each in its journal; `DM-DEC-76`).
- `WD1-B18`: 20 specs reformatted by mistake, kept in their own commit `715378f`.
- `WD1-P01`: capture rows create a throwaway Keycloak user and a membership row by SQL.
- `WGP1-B10` to `-B13`, `-P02`: live legs run as their own command; a queued step waits for a conflict reload; a new `live-build` gate step.

## Recurring

| fault | steps | best known cause |
|---|---|---|
| Refused connection on dev port 5173, live gate red | WD1-B05, -B10, -B15.2, -B16, -B16.2, -B17, -B17.2, -B18, -B20, WGP1-B13 | Unknown. `WD1-B20` suspects Playwright traces under `.tmp/`, which the dev server watches (no ignore in `vite.config.ts`). That cannot be all: `WD1-B05` saw it under `vite preview`. An emulator running is a second, unproven suspicion. |
| Cold dev server / slow first page | WD1-B05, -B18, WGP1-B12, -B13 | first compile (seen: 47 s for `/login`) |
| Android `SettingsAccountTest` red then green | AN1-B08, ADM1-B44, -B45 | 5 s wait for a real sync job; keyboard moves the tapped button |
| Desktop teardown flakes and 100 ms save test | PY1-B16, -B22, -B26, -B27, PYGP1-B18, -B19, -B21, -B23, PYDM1-B51, -B71, -B74 | **fixed by `PY1-B29`** (windows outliving their library; disk flush). No report after it shows them. |
| `design/**` shows as modified | PY1-B13 to -B17, -B27, -B29, PYGP1-B20, PYDM1-B55, -B60, -B66, -B71 to -B73 | CRLF working copy against `eol=lf` in `.gitattributes`; content equal |
| Stale `STATE.md` counts | AN1-B15, -B17, PY1-B13, -B14, -B17, SC1-B22, -B23, SV1-B18, SY1-B03, -B09, WD1-B09, WDM1-B20, WGP1-B10 | `run-batch` allows only three sections |
| Desktop dies or ends abnormally | PY1-B22, -B29, SY1-B09, PYDM1-B65 | workers destroyed or abandoned while running; `FIX-26`/`DIAG-03` fixed part, close-time and drag crash open |
| Times in UTC | SY1-B09, PYDM1-B52, -B53 | `format_date` gets the stored UTC value |
| Pages keep old data after a conflict or pull | PY1-B23, SY1-B09 | resolving from Settings refreshes no other view |
| Deleted location leaves its outline | PYGP1-B21, SY1-P01, SY1-B09 | two delete rules (Locations page vs planner) |
| Test data piling up on the shared stack | AN1-B16, SV1-B18, WD1-B10.2, -B16, -B17 | specs and walkthroughs do not clean up; one account |
| Server lists unsorted | WD1-B10.2, -B16.2 | missing `order_by` |

## Proposed plan lines

**PyApp** (all `plan` into `System_V1_Implementation` / `Design_Migration_V1`, before `PY1-B05`)
1. *Data and sync truth:* F-GP3-1, U-PY-01, U-PY-05, U-PY-09, F-GP3-3, F-GP3-4 — after a resolve/pull every view is current; own photos show; cursor per garden; location delete handles tasks and outline; local times. (Opus, `STACK`.)
2. *Desktop look and keyboard:* U-PY-03, -04, -13, -14, -15, -10, -11, -12 (plus -21 to -25) — one QSS/dialog batch before `PY-V1-DV-08`/`-13` and `PYDM1-B57`, so the captures show repaired screens.
3. *Stability and release:* U-PY-02, F-GP3-2 (re-test), -32, -33, -34, -35 — close waits for workers, drag crash re-run, log rollover, PySide pin, real release validations.

**AndroidApp**
1. *Sync writes:* U-AN-01, U-AN-02 — create plus edit fold into one; a cleared value is sent.
2. *Gate stability:* F-B44-01, F-B45-01, F-B44-02 and a step time limit (before `ADM1-B46` if possible).
3. *Small UI:* U-AN-03 (design 1.22.0), F-B33-04, -05, U-AN-04; add the queue line for `ADM1-B30` (U-AN-05).

**Dashboard**
1. *Keep loaded data:* F-WD1-B15-10, before `WDM1-B36`.
2. *Gate safety:* F-WD1-B10-12, U-WD-01, U-WD-09 — one helper that names the seeded garden; ignore `.tmp/` in the watcher; warm the server.
3. *Visible layout:* F-WD1-B22-01, U-WD-02, F-WD1-B17-08, U-WD-03, F-WD1-B19-01/-02.

**Server**
1. *Read truth:* CC-79, F-WD1-B16-11 (filter deleted plants' tasks; sort locations and gardens).
2. *Profile writes:* U-SV-01, U-SV-02 — client id on create; share the taxon.

**SharedContracts**
1. *One design/copy step:* U-SC-02, -03, -04 (and -01 if a warning state is wanted); the clients re-pin in the same wave as 1.22.0.

**Superproject**
1. *Unattended safety:* U-SY-01, U-SY-02, U-SY-03 — register the two questions; deny or hook recursive deletes; keep test runs out of the operator's account.

## Quick wins (P0/P1, small)

| item | files | change | done when |
|---|---|---|---|
| U-SY-01 | `rework/REGISTER_open-questions_2026-12-22.md` | two lines, ids from `Q-C2-840` | both questions listed |
| U-PY-01 | `app/services/image_service.py` | a user's own photo counts as shown (licence of its own, or the filter lets `USER_LOCAL` through) | added photo is in the gallery, over the real service |
| F-GP3-1 (first half) | `settings_view.py`, `main_window.py` | `conflicts_resolved` refreshes all views | planner shows the kept position without Refresh |
| F-WD1-B10-12 | the four `e2e/live` specs, `e2e/support/dv-live.ts` | use the seeded-garden helper | no spec reads `gardens[0]` |
| CC-79 | `routes/tasks.py`, `routes/dashboard_support.py` | filter `PlantInstance.deleted_at` | deleted plant's task neither listed nor counted |
| F-GP3-3 | `app/gui/widgets/formatters.py` | convert stored UTC to local | sync line matches the wall clock |
| U-PY-07 | `step1_enter_name.py:261` | "Any region" means none | providers get no region |
| F-WD1-B22-01 | `PlantPanel.tsx:94` | page or say "first 50 of n" | all species reachable |
| U-AN-02 | `PayloadJson.kt` | keep explicit nulls on push | Server `completed_at` empty after undo |
| F-B44-01 | `SyncPolicyTest.kt` tearDown | wait for the cancelled pass before `close()` | no deadlock in repeated runs |

## Notes for the lead

- The P0 is F-GP3-1: the wrong local write was seen once and had not reached the Server.
- F-WD1-B10-12 is worth a fast look: whether it can touch the operator's garden depends on list order, which is not
  guaranteed. No sign that it has (`WD1-B10.2` says no test record went in for its own, repaired spec).
- `PY1-B28` is queued while its decision `Q-C2-833` still says "for review".
- Priorities are my judgement from the reports; only the **[src]** items were checked against code.
