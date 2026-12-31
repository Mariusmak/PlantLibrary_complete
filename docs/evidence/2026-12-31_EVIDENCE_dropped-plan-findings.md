# EVIDENCE — the 58 findings of plan acts that the driver dropped, each with its outcome (2026-12-31)

*Step `SUP-12` of `docs/plans/2026-12-31_PROMPTS_gate-and-driver-repairs.md`; Opus 5.6 · high. Source: the findings blocks of the
reports of plan acts under `.tmp/orchestrator/runs/`, read with `findings.block()`. Until `SUP-11` (86816a2) the driver took no id of a plan act.*

## 0. In short

- **31 of the 58 still hold and nobody owns them,** three of P1 among them, all three the PyApp's. They stand in this step's report as
  `F-SUP-12-01` to `-31`, and the driver puts them on the pages of the suites (section 1).
- **27 are closed:** 14 repaired, 11 owned by a row, a batch or a queue line, 2 no longer true (section 2).
- **Eight more lines had not the form** and were dropped as well: 5 hold and go out as `F-SUP-12-32` to `-36`, 3 are closed (section 3).

Read on 2026-12-31 against the committed state of the suites (PyApp 50f6c01, Server 519f6a2, AndroidApp ca30bfe, Dashboard 0be3cac, SharedContracts ac652dd, Workspace 2ef2577): the code, the queues,
the packages and the findings pages. The new ids are needed because the driver takes only ids numbered for the step that reports them.

## 1. Those that hold

| First id | New id | Suite | Priority, before → today | Place today | The finding, and what was looked at |
|---|---|---|---|---|---|
| `F-PYDM1-P02-03` | `F-SUP-12-01` | PyApp | P1 → P1 | `app/gui/views/calendar_view.py:1463` | The popup that a Calendar marker opens gives no control the focus, so a keyboard user is left behind it (U-PY-11); needed before PY-V1-DV-13 of PY1-B10. The real `_TaskPopup` opened offscreen on 2026-12-31: the focus stays on the marker, the popup has none. Only the day form calls `focus_first_row`. |
| `F-PYDM1-P02-04` | `F-SUP-12-02` | PyApp | P1 → P1 | `app/gui/views/dashboard_view.py:734`, `app/gui/dialogs/sync_conflict_list_dialog.py:136` | Screen readers cannot find the buttons in table cells: Open on the Dashboard and Review conflict in the list of sync conflicts have a name, but Qt shows an empty cell in their place (U-PY-12). A table with such a button walked through `QAccessible` (PySide6 6.12.1): the cell is empty, the button is not reached. `SY1-B09_garden_planner_convergence.md` saw the same at the real screen. |
| `F-PYGP1-P02-01` | `F-SUP-12-03` | PyApp | P1 → P1 | `app/services/plan_catalogue.py:21` | The packaged V1 app cannot open the garden plan: the planner reads the catalogue from the SharedContracts folder beside the app; PY1-B05 requires neither PYGP2-B02, which ends that, nor packs the file itself. The path is unchanged. `PYGP2-B02` is open and stands behind `PY1-B05` in the queue; neither the line, its batch nor `PY-V1-REL-01` names the catalogue. |
| `F-PY1-P60-01` | `F-SUP-12-04` | PyApp | P2 → P2 | `app/gui/views/plant_detail_view.py:2728` | A note is stored by the computer's wall clock and sent without a zone, so other devices show it an hour or two off; a repair also decides how existing notes are read. `D-2026-12-30-03` (3) leaves notes out and hands them on to this finding; no row took it. |
| `F-PY2-P33-01` | `F-SUP-12-05` | PyApp | P2 → P2 | `app/gui/views/garden_plan_view.py:1605`, `app/gui/views/garden_plan_view.py:1366` | Deleting a place or the whole plan in the garden planner has no Undo, only a question before it; PY2-B04 leaves both to the planner packages, and none of them has a row. `PY2-B04.md` says so; nothing in `Garden_Planner_V2`. |
| `F-PYGP1-P02-02` | `F-SUP-12-06` | PyApp | P2 → P2 | `implementation/Garden_Planner_V2/STATE.md:51` | Three shared rules (resize, overlap, re-homing: D-2026-12-25-98 of SharedContracts) have no row on the desktop; each changes what a user meets in named cases, and PYGP2-P01 could plan them. The STATE page still says "Not planned yet" and waits for this finding; the queue line `PYGP2-P01` does not name them. |
| `F-PYGP1-P02-03` | `F-SUP-12-07` | PyApp | P3 → P3 | `app/gui/garden_plan/tools.py:1853` | A resize, turn or corner drag that ends where it began still saves an undo step and a change to sync; a move back to its start writes nothing. Neither `_finish_handle` nor `PlanUndoStack.apply` compares before with after. |
| `F-SC1-P51-01` | `F-SUP-12-08` | PyApp | P2 → P3 | `app/services/server_api_client.py:304` | A pull answer without has_more, from a Server older than contract 1.10.0, ends as a KeyError and not as a sync error with a message. `_call` turns only `httpx` errors. P2 before: the contract now has the Server updated first (`SC1-B27`), and today's sends the field. |
| `F-SC2-P38-01` | `F-SUP-12-09` | Server | P2 → P2 | `implementation/System_V2_Implementation/batches/SV2-B21.md:55` | SV2-B21 has to export glance of GET /me/server as an object (needs_you, worst) or null: typed as always null, the generated TypeScript and Kotlin clients do not compile. The batch is open and says only "`glance` is null". |
| `F-PYGP1-P01-03` | `F-SUP-12-10` | Server | P3 → P3 | `app/sync/registry.py:331` | A plant's place on the plan has no bound, while a shape has to lie within one garden size of the edge. Only finite numbers are asked for; the shared limit cases have no plant's place. |
| `F-WD2-P20-01` | `F-SUP-12-11` | Server | P3 → P3 | `app/api/routes/enrichment_jobs.py:226` | GET /enrichment-jobs has no garden filter and answers with the jobs of all gardens of the account; the web narrows them itself from WD2-B04 on. The route's parameters; no line of the queue names it. |
| `F-SY2-P31-02` | `F-SUP-12-12` | AndroidApp | P3 → P3 | `implementation/QUEUE.md:136` | AN2-P03 still plans own tasks with repeat, though the repeat is the series of AN2-P32 (PI-11) and that line leaves it only the tap for a whole bed; read in order, two repeats get planned. The half about `SC2-P03` is settled: its line cites `PI-11` and is done (6d6f9fd). |
| `F-WGP1-P04-02` | `F-SUP-12-13` | Dashboard | P2 → P2 | `implementation/Garden_Planner_V2/STATE.md:51` | The web's resize, overlap, re-homing and limits part from the shared case files in the cases D-2026-12-25-98 of SharedContracts names, and no row takes them; WGP2-P01 could. The STATE page still says "Not planned yet" and waits for this finding. |
| `F-WGP1-P04-01` | `F-SUP-12-14` | Dashboard | P3 → P3 | `src/pages/garden-plan/canvas/PlanCanvas.tsx:1612` | The plan's hover card opens after the pointer has already left the plan and then stays, because leaving does not stop a card that waits to open. It closes only a card that is there. `D-2026-12-25-220` leaves it out; `WGP2-B01` works around it; `WGP1-B17` does not name it. |
| `F-SV2-P61-02` | `F-SUP-12-15` | Dashboard | P3 → P3 | `e2e/support/second-account.ts:52` | The live tests read the old names KEYCLOAK_ADMIN and KEYCLOAK_ADMIN_PASSWORD out of the Server's compose file, so the dev stack cannot move to Keycloak's current names. Both files unchanged; the household's compose file has the new names already. |
| `F-SV2-P03-01` | `F-SUP-12-16` | SharedContracts | P2 → P2 | `implementation/QUEUE.md:156` | No line plans the contract step that makes the weather routes of SV2-B27 (built) and SV2-B28 served, though WD2-P04 and AN2-P06 need the regenerated clients; SC2-P39 covers SV2-P32 and SV2-P35 to -P39 only. No line of the queue or of the runbook of 2026-12-30 names `SV2-B27` or `SV2-B28`. |
| `F-SCGP2-P21-01` | `F-SUP-12-17` | SharedContracts | P2 → P2 | `design/contracts/pages/web/PageContract_Garden_plan.md:82` | The planner's page contracts have no place, icon or key for the align commands of several selected objects; PYGP2-P20 and WGP2-P21 can start now, SCGP2-P01 redraws the page only later. Neither planner contract has the word align; `SCGP2-B04` brought the rules and the look of a guide only. |
| `F-SY2-P20-01` | `F-SUP-12-18` | SharedContracts | P2 → P2 | `design/contracts/pages/web/PageContract_Garden_plan.md:211` | No line plans the page contracts of own objects (WGP2-P23, PYGP2-P22 build them) or of the web planner's kept steps and its mine-and-theirs panel (WGP2-B03, -B04; clauses in the Dashboard's D-2026-12-25-222). The harvest, the third part, is settled: `SC2-P73` plans its page. The planner's contract still says that the last step cannot be undone. |
| `F-SC1-P05-05` | `F-SUP-12-19` | SharedContracts | P2 → P2 | `implementation/System_V2_Implementation/decisions/2026-12/D-2026-12-24-86.md:92` | created_at and updated_at are in no payload, so after a first sync a client has no day a record was made; only a photo's taken_at was built (the rest of AN-09). `SV2-B01` built `taken_at`; `D-2026-12-24-86` left the rest out. The contract acts first, so it goes to SharedContracts. One repair with `F-SV2-P36-01`. |
| `F-SV2-P36-01` | `F-SUP-12-20` | SharedContracts | P3 → P3 | `design/contracts/pages/web/PageContract_Year.md:86` | The page Year counts a plant as added by a day that no payload carries, so Server and desktop will count different years; SC2-P39 has to say one day for both. The Server's `D-2026-12-31-13` hands it to `SC2-P39`, whose line does not say it. |
| `F-SC1-P54-01` | `F-SUP-12-21` | SharedContracts | P3 → P3 | `implementation/QUEUE.md:157` | No design draws the act of correcting a fact (F2-S3), which the lines WD2-P01 and AN2-P01 plan; SC2-P73 draws the plant page and does not name it. The strip of the care months, the other half, is settled: `D-2026-12-28-28` (1) keeps the strip for the bloom alone. |
| `F-SV1-P05-02` | `F-SUP-12-22` | SharedContracts | P3 → P3 | `schemas/plant.schema.json:44` | The facts of a species do not say that the same soil texture or propagation method twice in one list is refused, while the Server's tables hold each only once. The newer month lists have `uniqueItems`, these two have neither that nor a sentence. |
| `F-SV1-P54-01` | `F-SUP-12-23` | SharedContracts | P3 → P3 | `sync-contracts/operations.yaml:1028` | The contract gives a series' next task the number one above the highest and does not say what happens when another task has that id; the Server passes the number over (its D-2026-12-27-07, section 8), and no shared case covers it. No sentence and no case of `series-sync-cases` names a taken id. |
| `F-SY2-P20-02` | `F-SUP-12-24` | SharedContracts | P3 → P3 | `implementation/QUEUE.md:151` | Slice OB-6, a picture as an own object, is named in the two client lines only (WGP2-P04, PYGP2-P04); neither the contract line SCGP2-P03 nor the Server's SVGP2-P01 names it. Read in the four queues. |
| `F-WD1-P04-02` | `F-SUP-12-25` | SharedContracts | P2 → P3 | `design/contracts/pages/web/PageContract_Add_plant.md:70` | The page contract of Add plant still calls the planting date a product gap (P-6), though the API has the field; WD2-P74 builds Add > Plant in three steps, and no line redraws that page. Narrowed: the plant page and Areas are in the scope of `SC2-P73`; Add plant is in the prompt of none of `SC2-P72` to `SC2-P76`. |
| `F-SY2-P31-03` | `F-SUP-12-26` | Workspace | P3 → P3 | `docs/system/00_overview/05_DEFERRED_FEATURE_REGISTER.md:45` | SYS-GOAL-DEFER-010 (weather and frost) still reads as deferred, though R-22 put it into the V2 program and SV2-B27 is built. The register has the word `promoted` for this. |
| `F-SC1-P05-03` | `F-SUP-12-27` | superproject | P2 → P3 | `scripts/hygiene/repo_hygiene_check.py:164` | The hygiene checker reads two digits in the id of a decision entry, so after 99 ids of one day an entry in a HYGIENE_DECISIONS.md has no next number; decision files have used three since. A fault of the Kit. P2 before: decision files take three digits (`D-2026-12-30-163`), and the entries still found free ones. |
| `F-SV1-P05-01` | `F-SUP-12-28` | superproject | P3 → P3 | `.claude/skills/verify-stack/SKILL.md:102` | The verify-stack skill copies only the seed script into the api container; from SV2-B04 on scripts/seed_media has to be copied beside it, or the seed stops. `SV2-B04` is open and changes the Server's guide only. |
| `F-SV2-P61-01` | `F-SUP-12-29` | superproject | P3 → P3 | `scripts/orchestrator/nightly.py:225`, `.claude/skills/verify-stack/SKILL.md:43` | From SV2-B09 on the dev stack has a service scheduler that does not reload; the nightly restarts api and worker only, and the verify-stack skill does not list it. `SV2-B09` is open; both places unchanged. |
| `F-WGP1-P04-03` | `F-SUP-12-30` | superproject | P3 → P3 | `scripts/orchestrator/nightly_baseline.txt:10` | Three planner lines (nav, paint, place) still stand in the nightly's baseline, though WGP1-B13 (e6da7ac) repaired them; nav and place were green again in the live gate of 2026-12-31. `.tmp/gate/live.log` of the Dashboard, 207 passed. The last whole nightly is older than the repair. |
| `F-SC1-P05-04` | `F-SUP-12-31` | superproject | P3 → P3 | `scripts/harness/check_package_newlines.py:165`, `scripts/harness/check_batch_packages.py:65` | Neither the newline check nor the check of batch packages sees one of the ten V2 packages: they find a package by its BATCH_PLAN.md or TASK_CHECKLIST.md, which a package with batches/ has not. Both run on 2026-12-31: 13 counted packages each, all of V1. So a line in their tables alone would change nothing. |

## 2. Those that are closed

| First id | Priority | Outcome | Reason |
|---|---|---|---|
| `F-PYDM1-P02-01` | P2 | owned | `PY2-P71` (the desktop's frame) plans "pages built at first visit", which is the repair this finding asks for. |
| `F-PYDM1-P02-02` | P1 | repaired | `PY1-B50`, 7c26966: the timers of the Dashboard keep the keyboard's place (`D-2026-12-27-42` (6)). |
| `F-PYDM1-P05-01` | P3 | owned | The queue line `PY2-P01`; `System_V2_Implementation/STATE.md` of the PyApp names this id under it. |
| `F-PYGP1-P01-01` | P3 | repaired | `SCGP2-B02`, 464d18b: `api-examples/plan-limit-cases.example.json`; the Server runs them in `SVGP2-B01`. |
| `F-PYGP1-P01-02` | P3 | repaired | `SC1-B29`, 10e156c (design 1.24.1): "refused by a rule", "outline crosses" and `plan.desktop.refused.locked`. |
| `F-SC1-P05-01` | P1 | no longer true | The batches name the contracts: `SV2-B01` (done) required `SC2-B01`, and `SV2-B05` requires `SC2-B02`. |
| `F-SC1-P05-02` | P2 | repaired | CLAUDE.md, "Authority", names `System_V2_Implementation/` and `Garden_Planner_V2/` (the superproject's 36545b5). |
| `F-SC1-P05-06` | P2 | owned | The queue line `PY2-P01`, which sends the facts with their source; `D-2026-12-24-87` (7) of SharedContracts gives it the care plan's source. |
| `F-SC1-P51-02` | P3 | owned | `PYDM1-B81`, which pins the design version with these words. |
| `F-SC1-P52-01` | P3 | repaired | `PY1-B45`, 2de02ba: "It stays" for one plant. |
| `F-SC1-P55-01` | P3 | repaired | `PYGP2-B03`, d16b96c. |
| `F-SC1-P55-02` | P3 | owned | `WGP1-B17`, row `WD-GP1-EDIT-05`. |
| `F-SC1-P56-01` | P3 | owned | `PY2-P71` pins design 2.0.0 "with every version since the last pin", so also the one with "Care plan". |
| `F-SC1-P56-02` | P3 | owned | The contract has the rule since `SC2-B55`, 0080962 (`refused_delete` of `plan_object`), and `PYGP2-P22` plans against it; `STATE.md` of SharedContracts' `Garden_Planner_V2` points there. |
| `F-SC2-P33-01` | P3 | owned | `SC2-P73`, Tasks as List and Month; `WD2-P72` reads the held `WD2-B01` again, whose moves in the calendar these are. |
| `F-SC2-P37-01` | P2 | repaired | `SV2-B25`, e540e1d, exports `CareSeriesRule` as one object; served with its clients by `SC2-B40`, 7d6f89e. |
| `F-SC2-P38-02` | P2 | repaired | `SUP-11`, 86816a2. |
| `F-SC2-P62-01` | P3 | repaired | The skill says "never the manifest's bare commands" (the superproject's 36545b5). |
| `F-SCGP2-P21-02` | P3 | repaired | `SCGP2-B08`, 8554af8, with `D-2026-12-28-34`. |
| `F-SY2-P20-03` | P2 | repaired | As `F-SC1-P05-02`: 36545b5. |
| `F-SY2-P31-01` | P2 | repaired | `SC2-B45`, f93067a: the day's rain is in the same answer of the weather service; no second request. |
| `F-SY2-P31-04` | P3 | no longer true | `SY2-P61` is done (6a22b4a) and took three-digit ids. |
| `F-SY2-P61-01` | P2 | owned | The queue line `SV2-P65` and `SD-GAP-013` of the Workspace's register. Gardens can be shared since `SV2-B16` (58f1a80), so the gap is live until that line is built. |
| `F-SY2-P61-02` | P3 | repaired | The line `SV2-P64` in the Server's queue requires `SV2-P22*`. |
| `F-WD1-P04-01` | P2 | owned | As `F-SC2-P33-01`: `SC2-P73` and `WD2-P72`. |
| `F-WD1-P04-03` | P3 | owned | `SC2-P73` (Plants as Pictures and as List) and `WD2-P74`, with a selection; it reads the held `WD2-B03` again. |
| `F-WD2-P20-02` | P3 | repaired | `SC2-B05`, aef681f: `Pattern_screen_anatomy.md` has "Switch garden?" with that button. `WD2-B04` keeps "It can't be renamed in this version." until `G-4`. |

## 3. The eight lines without the form

The reports are those of `AN1-P56`, `PY1-P06` (five lines), `SC2-P21` and `SCGP2-P21`.

| Line | Outcome | Reason, or the new id and what was looked at |
|---|---|---|
| PY1-P06, second line: USDA's file did not answer and has no archived copy; the app asks for it at each start until it has one and waits up to 120 s for it. | holds, PyApp P2 | `F-SUP-12-32`, `app/providers/usda_plants_provider.py:227`. `app/main.py` starts the download at each start; address and limit unchanged. Not asked again today: whether the file is back. |
| PY1-P06, fifth line: Wikidata's P846 holds GBIF ids from before 2026 and P14607 the new ones; the app asks for P846 only. | holds, PyApp P3 | `F-SUP-12-33`, `app/providers/wikidata_provider.py:35`. Read in the code; Wikidata itself was not asked. |
| PY1-P06, fourth line: The desktop's Sources sample still names OpenFarm, and there is no copy key for (unconfirmed). | holds, SharedContracts P3 | `F-SUP-12-34`, `design/gallery/fixtures/desktop/sources.json:96`. No page contract of the desktop has the word. |
| AN1-P56: The phone's Home has no notice for a damaged database file in its page contract; AN2-B11 built it with the words of the AndroidApp's D-2026-12-29-12. | holds, SharedContracts P3 | `F-SUP-12-35`, `design/contracts/pages/android/PageContract_Home.md:139`. `AN2-B11` is done (59a2fc2); the contract has no such state. |
| PY1-P06, third line: No live check notices when a source of plant data moves or changes its answers (PY-08); it would be a step of the nightly. | holds, superproject P2 | `F-SUP-12-36`, `scripts/orchestrator/nightly_watch.py:296`. None of the eight looks of `nightly_watch.py` asks a source. |
| PY1-P06, first line: PyApp P2: a finished task's event has a UTC time | no longer true | `D-2026-12-30-03` (1): UTC is what the contract asks for; the history shows local time since `PY1-B58`, ddbff75. |
| SC2-P21: SharedContracts P3: the Calendar contract and tasks on the web | owned | As `F-SC2-P33-01`: `SC2-P73`. |
| SCGP2-P21, `-03`: the ids `D-2026-12-25-196` and `-197` given twice | no longer true | No tracked file of the seven repositories has one of the two today. |
