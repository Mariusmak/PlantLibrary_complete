# Queue lines for the features N1 to N15

Plan lines in the form of a suite's `implementation/QUEUE.md` (eight cells, nine pipes, no `|` in a note). Each starts
one session that calls `plan-batch` and writes the batches. The design they plan from is
`G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md`; the decisions are in `DECISIONS.md` beside it.

**How to use them.** Add a line to the suite's queue in a commit of that suite ("queue: <ids> from the feature design of
2026-12-24"), while no step of that suite runs, behind the lines the runbook has for that suite. A line is added only
when

1. its "Queue when" holds, and
2. every id in its `requires` stands in a queue already (the driver calls an unknown id a dead end: "no queue has the
   line …"), and
3. its prefix is in that suite's `scripts/gate.toml` `[records]`. On 2026-12-24 that is true of `SY2` and `SC2` only;
   `SV2`, `AN2`, `WD2` and `PY2` come with the lines `SV1-P05`, `AN1-P05`, `WD1-P04` and `PY1-P12` of the master runbook.

Ids begin at 31 in each prefix so that they do not meet the lines of the other design session or the runbook's; the
driver's own ids begin at 51. No line holds a lock: a plan act reads and writes files. The model is Opus at high;
`SC2-P31` at xhigh (`DECISIONS.md` PI-05). The batches' models are set by each plan act under session rule 1.

**Checked** with the driver's own parser (`scripts/orchestrator/suites.py`, `parse_queue`, imported, nothing started):
see the end of this file.

## Order

| Group | Lines | When |
|---|---|---|
| A: first, need no contract of another feature | `SY2-P31`; `AN2-P31` (N3); `SV2-P33`, `SC2-P38`, `WD2-P33`, `PY2-P33` (N4, N5, N6's page); `SV2-P34` (N6) | as soon as the suite's V2 package exists |
| B: the care loop | `SC2-P31`, `SV2-P31`, `SC2-P37`, `AN2-P32`, `WD2-P31`, `PY2-P31` (N1); `SC2-P33` (its pages) | after `SV2-P01` is planned (task create by push) |
| C: weather and absence | `SC2-P32`, `SV2-P32`, `AN2-P33`, `WD2-P32`, `PY2-P32` (N2, N7) | after R-22 is built (`SC2-P04`, `SV2-P03`) and N1 |
| D: people and records | `SC2-P34`, `SV2-P35` (N8); `SV2-P36` (N9, N13); `SC2-P35`, `SV2-P37`, `SV2-P38` (N10, N11 names, N12); `SC2-P39`, `SC2-P40`; `AN2-P34`, `AN2-P35`, `WD2-P34`, `WD2-P35`, `WD2-P36`, `PY2-P34`, `PY2-P35` | after group B; N8 after the members of `SV2-P01` |
| E: last | `SC2-P36`, `SV2-P39`, `PY2-P36` (N15); `WD2-P37` (N14); `SC2-P41`, `AN2-P36`, `WD2-P38`, `PY2-P37` (the German UI) | N14 after `F5-S6`; the German UI after `v1-final` and only if PI-25 stands |

## Workspace

- **`SY2-P31`**. Queue when: now.

  ```
  | todo | SY2-P31 | plan | opus | high | - | SY1-P04 | Take the feature design G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md (features N1 to N15, written 2026-12-24 for the operator's question what other functions could be helpful) into the V2 program. (1) Record the decisions PI-01 to PI-29 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/DECISIONS.md as decision files of System_V2_Implementation, each marked as taken under the operator's standing order to choose the recommended option, for review; list the ones that file marks with a diamond on one page for a veto. (2) Add N1 to N15 with their slices and the suite that owns each to SCOPE.md below F1 to F6; the line of F4-S4 says that its repeat is the series of N1 (PI-11). (3) The deferred register: SYS-GOAL-DEFER-007, -009 and -016 stay deferred, each with the sentence of FEATURES.md section 3 that says why. It plans no batch. Risk M. |
  ```

## SharedContracts

- **`SC2-P31`** (N1). Queue when: `SC1-P05` is done; before `SC2-P03` is planned, or change that line's note in the same commit.

  ```
  | todo | SC2-P31 | plan | opus | xhigh | - | SY2-P31, SC1-P05 | Plan into System_V2_Implementation slice N1-S1 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N1. Care that comes back. Announce (D-2026-12-24-85): the entity care_series (its plant or place, the task kind, a title, a rule of one of two shapes: every n days, or in named months on a day; active months; an anchor after_done or calendar; origin; paused_until; ends_on); on care_task the fields series_id, occurrence, closed_reason and snooze_reason; on garden an IANA time zone. Operations: a series is created, changed and deleted by push; a task is created by push with an id derived from the series' id and the occurrence number (a name-based UUID), a second create of that id being already there and no conflict; a series has at most one open task; the Server's next task wins over a device's. The date rule and the learned-rhythm rule as vectors, at least 40 cases (a season from November to February, 29 February, a pause, an end date, two closes on different days). No word is added to an existing enum; recurrence_rule stays unused. Before the form is fixed, read how the generated Python, TypeScript and Kotlin clients take an unknown entity type in a pull: a client built from v1-final must go on working, else stop and ask (PI-04). F4-S4 takes this series: if SC2-P03 is open, change its note to cite it (PI-11). xhigh, because a fault here doubles or loses tasks on every device. Risk H. |
  ```
- **`SC2-P32`** (N2). Queue when: `SC2-P04` is done (the weather contract exists).

  ```
  | todo | SC2-P32 | plan | opus | high | - | SC2-P31, SC2-P04 | Plan into System_V2_Implementation slice N2-S1 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N2. The watering round, with weather and place. Announce: on garden_location the field shelter (open, covered, indoors, greenhouse; empty means the parent's) and sort_order served; in the garden's weather payload of SC2-P04 the day's rain sum beside the lowest and highest temperature, and the advice of a day (rain did it, rain is coming, hot) with a garden's three thresholds (defaults 8 mm in three days, 10 mm coming, 30 degrees). Vectors: reference evaporation after Hargreaves from the day's lowest and highest temperature, the rounded latitude and the day of the year, checked against the worked examples of FAO Irrigation and Drainage Paper 56 for three latitudes before a vector is written; the advice rule on twenty weather weeks. The request to the weather service stays the one of R-22 and nothing more is sent (PI-13). Advice never closes a task and indoor places get none (PI-12). Risk M. |
  ```
- **`SC2-P33`** (pages of N1, N2, N3, N4, N7). Queue when: `SC2-P31` is done.

  ```
  | todo | SC2-P33 | plan | opus | high | - | SC2-P31 | Plan into System_V2_Implementation one design step with its gallery pages for what features N1, N2, N3, N4 and N7 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md change or add on phone, web and desktop: a plant's care plan and the sheet of a series, the suggested plan when a plant is added, Checked not needed and the learned-rhythm line; the round by place with its advice line on Today and on the first pages, and a place's shelter; the phone's widget in two sizes; the find list of the quick switchers; the hand-over sheet as a printed page and the question on return. Then one re-pin line per client. Risk M. |
  ```
- **`SC2-P34`** (N8, N7's end date). Queue when: `SC2-P03` (the members' contract step) stands in the queue.

  ```
  | todo | SC2-P34 | plan | opus | high | - | SY2-P31, SC2-P03 | Plan into System_V2_Implementation slices N8-S1 and N7-S4 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, headings N8. Who did it and N7. Holiday hand-over. Announce: created_by on plant_event and plant_note, completed_by and assigned_to on care_task, each a member's id that the Server stamps from the token and never reads from a payload (PI-22), served with the member's display name; the activity answer of a garden; on garden_membership the member's away range and an optional end date. If the members contract of SC2-P03 or the design of the operator's order of 2026-12-24 (G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/) already has one of these fields, take that field and drop this one. Risk M. |
  ```
- **`SC2-P35`** (N10, N12, N11 names). Queue when: `SC2-P31` is done.

  ```
  | todo | SC2-P35 | plan | opus | high | - | SC2-P31 | Plan into System_V2_Implementation slices N10-S1, N12-S1 and N11-S1 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, headings N10. Problem log, N12. Seeds, sowing, cuttings and N11. Your language. Announce: the entity plant_problem (its plants or place, kind, name, first_seen, severity 1 to 3, state, a text) and problem_id on plant_event and plant_image; the entity seed_lot (species, variety, supplier as a text, acquired on, packed year or best before, amount and unit, where kept, notes, a picture) and on plant_instance the fields origin, seed_lot_id, parent_plant_id, sown_on, sown_count and came_up_count, a lot's amount being what was bought less the sum of its sowings and never a number that a device overwrites; on taxon the list names (name, language, preferred). No word is added to an existing enum and no money stands on a lot (PI-04, PI-26). Examples and schema checks for each. Risk M. |
  ```
- **`SC2-P36`** (N15). Queue when: the batches of `SC2-P35` are built.

  ```
  | todo | SC2-P36 | plan | opus | high | - | SC2-P35 | Plan into System_V2_Implementation slice N15-S1 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N15. Take your garden with you: the garden archive as a documented format: a ZIP with one JSON file in the shapes of the sync contract (every synced entity of the contract at that version), the pictures by id, and a manifest with the contract version, counts and hashes; its schema; two example archives built by a script; the rule that a reader refuses an archive of a newer contract and names the version. An import always makes a new garden (PI-29). Risk M. |
  ```
- **`SC2-P37`** (contract step of N1). Queue when: `SV2-P31` is done (planned).

  ```
  | todo | SC2-P37 | plan | opus | high | - | SV2-P31 | Plan into System_V2_Implementation the contract step for Server line SV2-P31 (the series of feature N1, G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N1. Care that comes back): export, diff, the announced marks taken off what is now served, the regenerated clients, the list of consumers. Its batch requires the Server's batches. Risk M. |
  ```
- **`SC2-P38`** (contract steps of N4 and N6). Queue when: `SV2-P33` and `SV2-P34` are done (planned).

  ```
  | todo | SC2-P38 | plan | opus | high | - | SV2-P33, SV2-P34 | Plan into System_V2_Implementation the contract steps for the Server lines SV2-P33 (the find route of feature N4) and SV2-P34 (the host status of feature N6) of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md: one batch per Server line, each requiring that line's batches, with export, diff, the regenerated clients and the list of consumers. The table of forty find queries with the expected first hit becomes a shared fixture, so that the desktop's local search is held by the same cases. Risk L. |
  ```
- **`SC2-P39`** (contract steps of N2, N8, N9, N10, N11, N12, N13, N15). Queue when: `SV2-P32` and `SV2-P35` to `SV2-P39` are done (planned).

  ```
  | todo | SC2-P39 | plan | opus | high | - | SV2-P32, SV2-P35, SV2-P36, SV2-P37, SV2-P38, SV2-P39 | Plan into System_V2_Implementation the contract steps for the Server lines SV2-P32 and SV2-P35 to SV2-P39 (features N2, N8, N9, N10, N11, N12, N13 and N15 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md): one batch per Server line, each requiring that line's batches, with export, diff, the announced marks taken off what is now served, the regenerated clients and the list of consumers. The hand-worked table of a seeded year (N9) becomes a shared fixture for the Server and the desktop. Risk M. |
  ```
- **`SC2-P40`** (pages of N6, N8 to N10, N12 to N15). Queue when: `SC2-P33` and `SC2-P35` are done.

  ```
  | todo | SC2-P40 | plan | opus | high | - | SC2-P33, SC2-P35 | Plan into System_V2_Implementation one design step with its gallery pages for what features N6, N8, N9, N10, N12, N13, N14 and N15 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md add: the page Host and the members' backup line; the name on an act and This week in the garden; the page Year and its print; a problem's sheet, the list of open problems and the warning when a plant is added; the seed box and the stages of a sowing; the calendar feed's key in Settings; the web's as-of line when the Server cannot be reached; export and import of a garden. Then one re-pin line per client. Risk M. |
  ```
- **`SC2-P41`** (N11 part 2). Queue when: `v1-final` is tagged in the three clients, and PI-25 was not struck.

  ```
  | todo | SC2-P41 | plan | opus | high | - | SC2-P40 | Plan into System_V2_Implementation slice N11-S4 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N11. Your language, part 2: one text catalogue (a key, English, German) as the source of every text a client shows; the page contracts cite keys instead of sentences; a generator writes Android string resources with values-de, a typed table for the web and the desktop's lookup; a script that fails on a literal text in a view; dates, numbers, the first day of the week and units follow the locale. Only if decision PI-25 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/DECISIONS.md stands: if the operator struck it, end with one sentence and plan nothing. Risk M. |
  ```

## Server

- **`SV2-P31`** (N1). Queue when: `SV2-P01` stands in the queue and `SC2-P31` is done.

  ```
  | todo | SV2-P31 | plan | opus | high | - | SV1-P05, SV2-P01, SC2-P31 | Plan into System_V2_Implementation slice N1-S2 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N1. Care that comes back, against the contract of SC2-P31: care_series by REST and by push (create, change, delete); a task created by push (the path that SV2-P01 builds) carries its series and occurrence; closing a task, by REST or by a pushed update, makes the next one with the derived id and the date of the shared rule, and a second create of that id is already there; at most one open task per series; the plan suggested from a species' care_schedule and watering interval as a read route that writes nothing; today by the garden's time zone on every route that reads a date (audit WD-19). Each row's proof meets PostgreSQL; one stack test in which two clients close the same task offline and one next task exists; a client built from v1-final still syncs. Risk H. |
  ```
- **`SV2-P32`** (N2). Queue when: the batches of `SV2-P03` are built (the weather job runs).

  ```
  | todo | SV2-P32 | plan | opus | high | - | SV2-P31, SV2-P03, SC2-P32 | Plan into System_V2_Implementation slice N2-S2 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N2. The watering round, with weather and place, against SC2-P32 and on the weather job of SV2-P03: the job keeps the day's rain sum per garden town; reference evaporation is computed and not fetched; the advice per garden and day by the shared vectors with the garden's three thresholds; shelter on a place with the parent's as its default; sort_order served. A test shows that the request to the weather service equals the one of R-22 and that only one more value is read from the answer. The service is a process boundary: recorded answers in tests. Risk M. |
  ```
- **`SV2-P33`** (N4). Queue when: the package exists (`SV1-P05` done).

  ```
  | todo | SV2-P33 | plan | opus | high | - | SV1-P05 | Plan into System_V2_Implementation slice N4-S1 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N4. Find anything: one route that finds in one garden its plants (own name, the species' names, the place and its parents, tags, notes), its places and its tasks (title); each hit with its kind, a title, one line of context and what to open; at most 30, a name's start before a word inside a text; a trigram index by a migration; the garden's role check as on every route. Proof on PostgreSQL: a seeded garden and a table of forty queries with the expected first hit. Risk L. |
  ```
- **`SV2-P34`** (N6). Queue when: the batches of `SV1-P04` are built (the household Caddy serves the Dashboard).

  ```
  | todo | SV2-P34 | plan | opus | high | - | SV1-P05, SV1-P04 | Plan into System_V2_Implementation slices N6-S1 to N6-S3 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N6. The host looks after itself: a backup service in deploy/household/compose.yml that works over the compose network (no Docker socket, nothing on the host, no elevation: PI-18), runs the dump, the mirror and the retention of deploy/backup/backup.sh every night, leaves a status file and copies to a second folder if one is named; a weekly restore check into a scratch database beside the real one, counted and then dropped, never a volume and never the real database (PI-20); a host admin named by e-mail in the environment and a status route that answers 404 to everyone else (PI-19): last backup and last check, sizes, free space, version, contract, schema head, devices with last_seen_at (written at each sync from now on), failed jobs; one backup line that every member may read; the setup guide. The proof runs in the real tier under scratch names and removes neither a volume nor an image: one it had to make stays and is listed for the operator. Risk M. |
  ```
- **`SV2-P35`** (N8, N7's end date). Queue when: the batches of `SV2-P01` are built (members exist).

  ```
  | todo | SV2-P35 | plan | opus | high | - | SV2-P01, SC2-P34 | Plan into System_V2_Implementation slices N8-S2 and N7-S4 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, headings N8. Who did it and N7. Holiday hand-over, against SC2-P34 and on the members of SV2-P01: created_by, completed_by and assigned_to are stamped from the token on every write path of log entries, notes and tasks, REST and push, and never read from a payload; they are served with the member's display name; the activity route of a garden; a member's away range; a membership that ends by itself on its date. Proof on the stack with two signed-in members: one waters, the other's pull carries the name; a payload that names another member is ignored. Risk M. |
  ```
- **`SV2-P36`** (N9, N13). Queue when: the batches of `SV2-P31` are built.

  ```
  | todo | SV2-P36 | plan | opus | high | - | SV2-P31 | Plan into System_V2_Implementation slices N9-S1 and N13-S1 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, headings N9. The garden year and N13. Calendar feed. The year route: care acts per month and kind, harvest per species and place (a sum per unit, no unit converted), first and last flower per plant beside the year before, plants added and lost by place, tasks on their day, late or skipped, plants without an act for 90 days, picture pairs; added up when asked for and stored nowhere (PI-23); held by a hand-worked table of a seeded year. The calendar feed of a garden: read by a long random key per member and garden that is kept as a hash, shown once and revocable; read-only; one all-day entry per day, kind and place for open tasks and for the coming occurrences of eight weeks; the warnings of R-22 as entries; one task as a file without a key (PI-27). Proof: the feed read by a calendar library; a revoked key and a key of another garden read nothing. Risk M. |
  ```
- **`SV2-P37`** (N10, N12). Queue when: the batches of `SC2-P35` and of `SV2-P31` are built.

  ```
  | todo | SV2-P37 | plan | opus | high | - | SV2-P31, SC2-P35 | Plan into System_V2_Implementation slices N10-S2 and N12-S2 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, headings N10. Problem log and N12. Seeds, sowing, cuttings, against SC2-P35: plant_problem and seed_lot by REST and by push with their links on log entries, pictures and plants; the query behind the warning (a problem of the same name on a plant of the same family in the same place within three years); a lot's amount as what was bought less the sum of its sowings, so that two devices sowing offline never overwrite each other; cuttings that know their mother. The product records and gives no diagnosis and no remedy (PI-24). Risk M. |
  ```
- **`SV2-P38`** (N11 names). Queue when: the batches of `SC2-P35` and of `SV2-P33` are built.

  ```
  | todo | SV2-P38 | plan | opus | high | - | SV2-P33, SC2-P35 | Plan into System_V2_Implementation slice N11-S2 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N11. Your language, part 1, against SC2-P35: a species' names per language are filled from GBIF's vernacular names (the language read per record) and from Wikidata's labels and aliases, through the provider path that exists, with recorded real answers for thirty common garden plants as fixtures; they are served as names on the taxon and found by the profile search and by the find route of SV2-P33; a member's own name for a species wins. Nothing is sent that is not sent today. Risk M. |
  ```
- **`SV2-P39`** (N15). Queue when: the batches of `SC2-P36` and of `SV2-P37` are built.

  ```
  | todo | SV2-P39 | plan | opus | high | - | SV2-P37, SC2-P36 | Plan into System_V2_Implementation the Server's part of slice N15-S2 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N15. Take your garden with you, against the format of SC2-P36: the export of a garden as a job for its owner, the archive offered for one day; the import of an archive into a new garden whose owner is the importer and never into a garden that exists (PI-29); large archives are streamed; an archive of a newer contract is refused with its version. Proof on the stack with a real object store: export, import as new, export again, the two archives equal but for ids and times. No route deletes a garden or an account. Risk M. |
  ```

## AndroidApp

- **`AN2-P31`** (N3). Queue when: the package exists (`AN1-P05` done).

  ```
  | todo | AN2-P31 | plan | opus | high | - | AN1-P05 | Plan into System_V2_Implementation feature N3 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N3. The phone's home screen: one Glance widget Today in two sizes (up to five due tasks of the active garden, each with a tick that goes through the repository call the app uses and its queue; the count; the time of the last sync), redrawn after each write, after each sync and by the daily reminder run and by no timer of its own; three static shortcuts (Add plant, Photo, Tasks); a share target that takes one or several images into the inbox. After sign-out the widget shows Sign in and no name; it is declared for the home screen only (PI-15). No contract change. Proof through the real repository over a real Room database, and on the emulator with the widget placed by script, a tick, the queue entry and the redraw; the redraw after a failed write is a case. Risk M. |
  ```
- **`AN2-P32`** (N1). Queue when: the batch of `SC2-P37` is built (the regenerated client exists).

  ```
  | todo | AN2-P32 | plan | opus | high | - | AN1-P05, SC2-P37 | Plan into System_V2_Implementation slices N1-S3 and N1-S6 (phone) of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N1. Care that comes back, with the regenerated client of SC2-P37: series in Room with its migration; closing a task offline makes the next one with the derived id and the shared date rule, whose vectors run in the unit tests; Checked, not needed; the plan on the plant's Tasks tab; make, change and end a series (this is the sheet of F4-S4: AN2-P03 keeps the tap for a whole bed, the event kinds and the harvest amount; change its note if it is open); the suggested plan when a plant is added; the learned-rhythm line with its one button. Proof on the emulator with a set clock: tick, the next task appears, its reminder comes on its day; two devices close the same task and one next task exists. Risk H. |
  ```
- **`AN2-P33`** (N2). Queue when: the batches of `AN2-P32`, of `AN2-P06` and the batch of `SC2-P39` for `SV2-P32` are built.

  ```
  | todo | AN2-P33 | plan | opus | high | - | AN2-P32, AN2-P06, SC2-P39 | Plan into System_V2_Implementation slice N2-S3 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N2. The watering round, with weather and place, on the town of AN2-P06: Today groups the due water tasks by place in walking order, each with a count and one Done here; the advice line with Skip these, rain and with It rained here; the reminder's digest names the round and the advice in one line; a place's shelter can be set; offline the last advice with its time, and none that is older than a day. Advice never closes a task by itself (PI-12). Risk M. |
  ```
- **`AN2-P34`** (N4, N5, N7, N8 on the phone). Queue when: the batches of `AN2-P32` and the batches of `SC2-P39` for `SV2-P35` are built.

  ```
  | todo | AN2-P34 | plan | opus | high | - | AN2-P32, SC2-P38, SC2-P39 | Plan into System_V2_Implementation the phone's small shares of four features of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md: N4-S4 (the search also lists tasks and tags), N5-S3 (a filter by health; the conflict page shows the Server's values), N7-S3 (away: no reminder in the range and one question on return) and N8-S3 (the name on an act, This week under More, I'll do it on a task). Tags stay excluded on the phone (SYS-GOAL-DEFER-016). One batch per feature. Risk M. |
  ```
- **`AN2-P35`** (N10, N12, N11 names on the phone). Queue when: the batches of `SC2-P39` for `SV2-P37` and `SV2-P38` are built.

  ```
  | todo | AN2-P35 | plan | opus | high | - | AN2-P32, SC2-P39 | Plan into System_V2_Implementation slices N10-S3, N12-S3 and N11-S3 (phone) of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, headings N10. Problem log, N12. Seeds, sowing, cuttings and N11. Your language: a problem in three taps with a photo, the open problems on Today, the look-again series that ends with the problem; the seed box, Sow from a lot, the stage taps came up, pricked out and planted out, cuttings with their mother, Sow now; a species' name in the device's language with the botanical name beneath, found by every stored name. All of it works offline. Proof on the emulator against the seeded stack: made offline with a photo, synced, read back through the API. Risk M. |
  ```
- **`AN2-P36`** (N11 part 2 on the phone). Queue when: the batch of `SC2-P41` is built and `v1-final` is tagged in this suite.

  ```
  | todo | AN2-P36 | plan | opus | high | - | AN2-P35, SC2-P41 | Plan into System_V2_Implementation slice N11-S5 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N11. Your language, part 2: every text of the app comes from the catalogue of SC2-P41 as string resources with values-de, and the app follows the device's language (audit AN-28); batches per page group on Sonnet, held by the script that fails on a literal text; a capture set of every page in German, judged by the GUI reviewer agent for cut texts. Only if decision PI-25 stands. Risk M. |
  ```

## Dashboard

- **`WD2-P31`** (N1). Queue when: the batch of `SC2-P37` is built (the regenerated client exists).

  ```
  | todo | WD2-P31 | plan | opus | high | - | WD1-P04, SC2-P37 | Plan into System_V2_Implementation slices N1-S4 and N1-S6 (web) of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N1. Care that comes back, with the regenerated client of SC2-P37: the plan on the garden plant's page; make, change and end a series (the task form of F5-S1 gains the series' fields); the coming occurrences of a month drawn in the calendar as outlines, computed by the shared vectors and stored nowhere; snoozed tasks return on their day; Checked, not needed; the suggested plan in Add plant; the learned-rhythm line with its one button. Risk M. |
  ```
- **`WD2-P32`** (N2, N7). Queue when: the batches of `WD2-P31`, `WD2-P04` and `WD2-P01` and the batch of `SC2-P39` for `SV2-P32` are built.

  ```
  | todo | WD2-P32 | plan | opus | high | - | WD2-P31, WD2-P04, WD2-P01, SC2-P39 | Plan into System_V2_Implementation slices N2-S4 (web), N7-S1 and N7-S3 (web) of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, headings N2. The watering round and N7. Holiday hand-over: the first page groups the due water tasks by place with the advice line and Done here; a place's shelter in its edit panel; the hand-over sheet for a range of days, computed from the series, one page per place in walking order with each plant's picture by the one picture rule, its dates and tick boxes, a plant's notes only where the owner ticked it (PI-21), the plan as a small map, printed by a print style; away for the signed-in member and the one question on return. Proof with a set clock: the dates on the sheet equal the series' dates; a capture of the printed sheet judged by the GUI reviewer agent. Risk M. |
  ```
- **`WD2-P33`** (N4, N5, N6's page). Queue when: the batches of `SC2-P38` are built.

  ```
  | todo | WD2-P33 | plan | opus | high | - | WD1-P04, SC2-P38 | Plan into System_V2_Implementation slices N4-S2, N5-S2 and N6-S4 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, headings N4. Find anything, N5. Small things, every day and N6. The host looks after itself: the quick switcher and the Plants field use the find route (closes audit WD-05); the calendar also draws done and snoozed tasks with marks of their own; keys g then a letter, n, t, slash and a sheet of all keys on the question mark, none of them while a text field has the focus; lists refresh when the window gets the focus again; the page Host for a host admin, which shows and starts nothing (SYS-GOAL-DEFER-005), and one backup line in every member's Settings. A line that a batch of WD2-P03 already repairs is struck. Risk L. |
  ```
- **`WD2-P34`** (N8, N13, N15 on the web). Queue when: the batches of `SC2-P39` for `SV2-P35`, `SV2-P36` and `SV2-P39` are built.

  ```
  | todo | WD2-P34 | plan | opus | high | - | WD1-P04, SC2-P39 | Plan into System_V2_Implementation the web's shares of N8-S3, N13-S2 and N15-S2 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, headings N8. Who did it, N13. Calendar feed and N15. Take your garden with you: the name on an act, the page This week in the garden, assign a task and I'll do it; the calendar feed's key in Settings (make, show once, last read, revoke, and the sentence that only a calendar fetching from the device reaches a home server: PI-27); Export this garden with the sentence that says what the file holds, and Import as a new garden. One batch per feature; a feature whose Server batch is not built waits as a row. Risk M. |
  ```
- **`WD2-P35`** (N9). Queue when: the batch of `SC2-P39` for `SV2-P36` is built.

  ```
  | todo | WD2-P35 | plan | opus | high | - | WD1-P04, SC2-P39 | Plan into System_V2_Implementation slice N9-S2 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N9. The garden year: the page Year with a year picker: harvest per species and per place, first flowers beside last year's, added and lost by place, care per month, forgotten plants, on time or late, picture pairs; a print style that makes it a small book; a year with little in it says so plainly. Proof against the hand-worked table that SC2-P39 holds; a capture of the page and of its print. Risk L. |
  ```
- **`WD2-P36`** (N10, N12, N11 names on the web). Queue when: the batches of `SC2-P39` for `SV2-P37` and `SV2-P38` are built.

  ```
  | todo | WD2-P36 | plan | opus | high | - | WD1-P04, SC2-P39 | Plan into System_V2_Implementation slices N10-S4 (web), N12-S5 and N11-S3 (web) of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, headings N10. Problem log, N12. Seeds, sowing, cuttings and N11. Your language: a problem's sheet, the list of open problems on the first page, the history of a plant and of a place, the warning when a plant is added to a place; the seed box, sowing and its stages, cuttings with their mother; a species' name in the browser's language with the botanical name beneath, found by every stored name. Risk M. |
  ```
- **`WD2-P37`** (N14). Queue when: the batches of `WD2-P03` for `F5-S6` (phone width) and of `WD2-P01` are built, and PI-28 was not struck.

  ```
  | todo | WD2-P37 | plan | opus | high | - | WD2-P03, WD2-P01 | Plan into System_V2_Implementation feature N14 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N14. The web as an app on any phone, on the phone width of F5-S6: a web manifest with icons; a service worker that keeps the app's own files, takes over at once after an update and reloads the page once; the answers last read for Today, Tasks, Plants and the plants opened are kept on the device and shown with their time when the Server cannot be reached, for reading only (SYS-NONGOAL-004 stays); they are removed at sign-out and not kept on a device marked as a shared computer at sign-in (PI-28); the photo field of F1-S6 opens the camera on a phone. No push messages. Proof in a browser test at 390 px: installable, the network cut, Today shows with its time, a tick is refused with the banner, storage empty after sign-out. Only if decision PI-28 stands. Risk M. |
  ```
- **`WD2-P38`** (N11 part 2 on the web). Queue when: the batch of `SC2-P41` is built and `v1-final` is tagged in this suite.

  ```
  | todo | WD2-P38 | plan | opus | high | - | WD2-P36, SC2-P41 | Plan into System_V2_Implementation slice N11-S6 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N11. Your language, part 2: every text of the web comes from the catalogue of SC2-P41 as a typed table; the language follows the browser; dates and numbers follow the locale on every page (closes audit WD-25); batches per page group on Sonnet, held by the script that fails on a literal text; a capture set of every page in German, judged by the GUI reviewer agent for cut texts. Only if decision PI-25 stands. Risk M. |
  ```

## PyApp

- **`PY2-P31`** (N1). Queue when: the batch of `SC2-P37` is built (the regenerated client exists).

  ```
  | todo | PY2-P31 | plan | opus | high | - | PY1-P12, SC2-P37 | Plan into System_V2_Implementation slices N1-S5 and N1-S6 (desktop) of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N1. Care that comes back, with the regenerated client of SC2-P37: series in SQLite with their migration and their sync; the wizard makes series from the species' schedule instead of twelve dated tasks; the plan on the Care tab where the dead button Show monthly view stands; make, change and end a series; Checked, not needed; snoozed tasks return on the first page and in the due count; the switch for due tasks when the app opens does what it says; the learned-rhythm line with its one button. The shared vectors run in the tests; every row is proved on the real MainWindow over a temp library, the sync rows on the seeded stack. Risk H. |
  ```
- **`PY2-P32`** (N2, N7). Queue when: the batches of `PY2-P31` and the batch of `SC2-P39` for `SV2-P32` are built.

  ```
  | todo | PY2-P32 | plan | opus | high | - | PY2-P31, SC2-P39 | Plan into System_V2_Implementation slices N2-S4 (desktop), N7-S2 and N7-S3 (desktop) of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, headings N2. The watering round and N7. Holiday hand-over: the first page groups the due water tasks by place with the advice line; a place's shelter in the place dialog; the hand-over sheet as a PDF with the same pages as the web's (through the print path that the planner's slice GP2-E builds if it exists then, else a PDF writer of its own); away and the one question on return. The sheet works without a server; the advice needs one. Proof with a set clock: the PDF's text read back, its dates equal the series' dates. Risk M. |
  ```
- **`PY2-P33`** (N4, N5). Queue when: the package exists (`PY1-P12` done) and `PY1-B37` is done (the backup is repaired).

  ```
  | todo | PY2-P33 | plan | opus | high | - | PY1-P12, PY1-B37 | Plan into System_V2_Implementation slices N4-S3 and N5-S1 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, headings N4. Find anything and N5. Small things, every day. First the quick switcher finds plants, places, tasks and tags, and the full-text index gains the plant's own name, notes, tags and places; it passes a table of forty queries with the expected first hit (the shared fixture of SC2-P38 when that exists). Then the desktop's list of N5 in three batches: work on the selected plants; tag a plant that exists; Add another like this and Duplicate with a count; row-menu acts that act; snooze by choice and reopen; change and delete a log entry and a note, with amount, unit and product in the form; the place dialog's stored fields; saved filters; a trash with put back and undo on every delete; the automatic backup on the repaired backup of PY1-B37. A line that a batch of PY2-P03 already repairs is struck. Every row on the real MainWindow over a temp library. Risk M. |
  ```
- **`PY2-P34`** (N9, N8 on the desktop). Queue when: the batches of `SC2-P39` for `SV2-P35` and `SV2-P36` are built.

  ```
  | todo | PY2-P34 | plan | opus | high | - | PY1-P12, SC2-P39 | Plan into System_V2_Implementation slices N9-S3 and N8-S3 (desktop) of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, headings N9. The garden year and N8. Who did it: the year computed locally, held by the hand-worked table that SC2-P39 has as a shared fixture, so that a library without a server has its year; a year picker on Statistics; the page Year and its print; the name on an act and This week in the garden when the library is connected. Risk L. |
  ```
- **`PY2-P35`** (N10, N12, N11 names on the desktop). Queue when: the batches of `PY2-P31` and the batches of `SC2-P39` for `SV2-P37` and `SV2-P38` are built.

  ```
  | todo | PY2-P35 | plan | opus | high | - | PY2-P31, SC2-P39 | Plan into System_V2_Implementation slices N10-S4 (desktop), N12-S4 and N11-S3 (desktop) of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, headings N10. Problem log, N12. Seeds, sowing, cuttings and N11. Your language: a problem's sheet, the list of open problems, the history of a plant and of a place, the warning when a plant is added (the dead + Add of the Care tab goes); the seed box as a page, sowing and its stages, cuttings with their mother, a seed list read from CSV; a species' name in the system's language with the botanical name beneath, found by every stored name. All of it works without a server. Risk M. |
  ```
- **`PY2-P36`** (N15). Queue when: the batches of `SC2-P36` are built.

  ```
  | todo | PY2-P36 | plan | opus | high | - | PY1-P12, SC2-P36 | Plan into System_V2_Implementation slice N15-S3 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N15. Take your garden with you, against the format of SC2-P36: the desktop writes a garden archive and reads one as a new library or a new garden, never into what exists (PI-29); it reads the Server's archive and the Server reads the desktop's; the CSV import gets a page that shows the columns, lets them be matched, previews the result and adds a plant to a species the library already has. The JSON export of today stays as it is. Risk M. |
  ```
- **`PY2-P37`** (N11 part 2 on the desktop). Queue when: the batch of `SC2-P41` is built and `v1-final` is tagged in this suite.

  ```
  | todo | PY2-P37 | plan | opus | high | - | PY2-P35, SC2-P41 | Plan into System_V2_Implementation slice N11-S7 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N11. Your language, part 2: every text of the desktop comes from the catalogue of SC2-P41; the language follows the system, with a choice in Settings; dates and numbers follow the locale; batches per page group on Sonnet, held by the script that fails on a literal text; the offscreen capture of every page in German, judged by the GUI reviewer agent for cut texts. Only if decision PI-25 stands. Risk M. |
  ```

## Check

Run 2026-12-24 23:29 with `python -B check_lines.py G:/Programmierung/PlantLibrary` (the script is beside this file; it
imports `scripts/orchestrator/suites.py` and reads the six queues and `gate.toml` files; it writes nothing and starts
nothing).

- All 42 lines pass `parse_queue`: eight cells, nine pipes, status `todo`, kind `plan` with a `-P` id, a known model and
  effort, no lock, a note. Workspace 1, SharedContracts 11, Server 9, AndroidApp 6, Dashboard 8, PyApp 7.
- Parsed together with each suite's queue of today, no id stands twice. All ids are 31 to 41, below the driver's own 51.
- Prefixes: `SY2` and `SC2` are in `gate.toml` today. `SV2`, `AN2`, `WD2`, `PY2` are not: the parser was given them as
  they will be after `SV1-P05`, `AN1-P05`, `WD1-P04`, `PY1-P12`. Before that the driver refuses such a line ("no package
  for the prefix"): hence rule 3 at the top.
- `requires`: every id is a line of this file, a line in a queue today (`SY1-P04`, `SC1-P05`, `SV1-P04` done; `PY1-B37`
  todo) or a line of the master runbook's section 6 that is not queued yet (`SC2-P03`, `SC2-P04`, `SV1-P05`, `SV2-P01`,
  `SV2-P03`, `AN1-P05`, `AN2-P06`, `WD1-P04`, `WD2-P01`, `WD2-P03`, `WD2-P04`, `PY1-P12`): hence rule 2. No line waits
  for itself through the others.
- Not checked by a machine: that each "Queue when" is true on the day a line is added.
