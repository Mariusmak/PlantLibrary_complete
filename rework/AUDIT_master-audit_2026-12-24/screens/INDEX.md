# screens/ — what each screenshot shows

Made on 2026-12-24 for the master audit. No picture shows the operator's data, library, photos, programs or
browser: the desktop and the web were rendered without a screen from generated and fixture data; the phone pictures
are the project's own capture set of 2026-12-23, taken on the test emulator against the seeded dev stack.

| Folder | Pictures | Made by | Index |
|---|---|---|---|
| `desktop/` | 199 PNG: the real `MainWindow` of the PyApp at `fea9084`, Qt offscreen, a generated library of 30 plants (and a 600-plant one for timing), light and dark at 1600 × 1000, eight states also at 1280 × 800 | script `PlantLibrary/.tmp/audit-2026-12-24/desktop-shots/` | `desktop/INDEX_desktop.md`: one line per picture, 28 findings `GUI-D-01` to `GUI-D-28`, what was not reached |
| `dashboard/` | 187 PNG: the Dashboard at `9e42a4f`, headless Chromium on a private dev server, every `/api` call answered by fixtures (72 plants, 17 locations, 36 tasks, 5 conflicts, a plan of 18 × 12 m); light and dark at 1440 × 900, the busiest pages also at 1024 and 390 px | script `PlantLibrary/.tmp/audit-2026-12-24/web-shots/` (`node server.mjs`, then `node run.mjs "<regex>"`) | `dashboard/INDEX_dashboard.md`: one line per picture, 29 findings `GUI-W-01` to `GUI-W-29`, what was not reached |
| `android/` | 31 PNG: 15 pages in light and dark plus the launcher, AndroidApp at `ece9c0e` | copied from the project's capture set `PlantLibrary_AndroidApp/implementation/System_V1_Implementation/validation/evidence/AN-V1-DV-04-20261223-01/head/` | below |
| `android/base_before_migration/` | 4 PNG: the same pages before the design migration | copied from `PlantLibrary_AndroidApp/implementation/Design_Migration_V1/current_state/screenshots/00_current` | below |
| `planner/` | 6 PNG: the garden planner on desktop and web as recorded in the joint walkthrough | copied from the Workspace evidence `SY1-GP-03-20261223-01` | below |

The audit took no new picture on the emulator: the `EMULATOR` lock was held once for four minutes to measure the
graphics card (`areas/04_harness.md`, HA-GPU). Phone states that the capture set does not hold (empty, error,
offline, large font) were therefore not looked at.

## android/

File names are `<page>__android__<light|dark>.png`.

| Page | Shows | Seen by the lead |
|---|---|---|
| `launcher` | the app icon on the home screen | ok |
| `login` | server address, issuer, client, Sign in | ok |
| `garden_selection` | the gardens of the account with role | ok |
| `initial_sync` | first sync with progress | ok |
| `home` | Today: care due, sync health, inbox, recent plants | rows have an empty pale-green square where a picture belongs |
| `plants` | the plant list with search and facets | no picture in any row; "Synced" and "Medium confidence" chips repeat on every row |
| `plant_detail` | a plant: About, Timeline, Tasks, photos | no picture on top; most facts read "Not set" |
| `add` | Add: search, capture now, enter by hand | candidates without picture |
| `camera`, `photo_review` | the in-app camera and "Use photo" | ok |
| `tasks` | Tasks: overdue, today, later | rows very tall: two and a half tasks on a screen |
| `more` | More: sync, settings, places, identification jobs | ok |
| `sync`, `conflicts`, `conflict_detail` | the sync queue, the conflict list, "keep mine / take the server's" | the server's values are not shown in a conflict (known gap `IM-P01`) |
| `settings` | garden, server, theme, reminders, log out | ok |

`_sheet_light_a.png` is a contact sheet of the light set made by the lead.

## android/base_before_migration/

`home`, `plants`, `plant_detail`, `tasks` in light: the look before the design migration, for comparison.

## planner/

| File | Shows | Seen by the lead |
|---|---|---|
| `desktop_plan_three-placed.png` | desktop planner, three plants placed in a bed | small canvas; side panels cut their texts ("Bed s…", "To…", tab "Elem▸"); plants are small circles without names; a selected plant has a 120 px box |
| `desktop_plan_empty.png` | desktop planner, new plan | heavy hatched background; tools as a list of words |
| `desktop_area-dialog.png` | the area dialog | no sun, soil or description field (the web has them) |
| `desktop_conflict-review.png` | the planner's conflict review | raw values ("Position x 15.0 / 13.0"), no picture |
| `web_plan.png` | web planner, view mode | the plan is about 550 × 310 px in a 1440 px page; "?" glyphs; odd chip prefixes ("- Owner", "OK Connected") |
| `web_locations.png` | web Locations tree | ok |
