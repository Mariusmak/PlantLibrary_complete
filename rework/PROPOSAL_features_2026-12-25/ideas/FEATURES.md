# More useful features for PlantLibrary's three clients

Written 2026-12-24 for the operator's question "What other functions and features could be helpful on the python app,
the dashboard or the android app?". A design, not an implementation: headless sessions build it through the driver from
the lines in `QUEUE_LINES.md`. The choices are in `DECISIONS.md`; ◆ marks what the operator may want to veto.

**Not designed here** (another session, `../PL-order/`, has them): planner parity on the web, own objects, align, plant
set-up on the phone, label scan, NFC and QR, harvest logging, creating, sharing and switching gardens, accounts. Where a
feature below builds on one of them, it says so.

## 0. How this was worked out

**Read** (working trees, 2026-12-24 23:10; superproject `db69410`, Workspace `4d63c08`, Server `fae6bbf`,
SharedContracts `3cf15ea`, PyApp `1f47bad`, AndroidApp `e5e71ca`, Dashboard `45e3051`): the audit's features
(`audit/PlantLibrary/areas/07_features.md`, F1 to F6) and research; the master runbook sections 3, 4, 6, 8, 9; the V2
program (`PlantLibrary_Workspace/implementation/System_V2_Implementation/SCOPE.md`); the canonical system description
(`PlantLibrary_Workspace/system_description/PlantLibrary_System_Description/`, goals, non-goals, deferred register); the
contract decisions `D-2026-12-24-85` to `-87` of SharedContracts; three inventories of the clients, the Server and the
contracts by read-only subagents. The claims that carry a decision were read again by this session at the line given.

**Not done:** nothing was built, started or tested; no product of another maker was tried by hand (their features are
their makers' claims on store pages and sites); the operator's library, photos and browser were not opened; who lives
in the operator's household and which phones they use is not known (it matters for N11 and N14: see `DECISIONS.md`).

**What is planned already and therefore not planned again** (named where a feature touches it):

| Planned | Where |
|---|---|
| Pictures on every client, reference pictures, photo timeline, then and now | F1, `F4-S3`; `SC2-B01`, `SV1-P05`, `PY1-P10`, `PY2-P01`, `AN2-P01`, `AN2-P02`, `WD2-P01` |
| Care facts with source on every device, the 300-plant file with bloom, sowing and harvest months | F2; `SC2-B02`, `SC2-P02`, `PY1-P12`, `PY2-P02` |
| Planner 2: catalogue, canvas, spacing, print and lists, background, year and month slider, sun and shade, several plans, the phone's map | F3; the `GP2` lines |
| Edit a plant on the phone; Done and Snooze on the reminder; a tick on Water records a watering | `F4-S1`, `F4-S5`, R-21; `AN1-P05` |
| QR and NFC labels, the label sheet | `F4-S2`; `AN2-P02`, `PY2-P03` (the other session designs it further) |
| Own tasks with repeat; one tap for a whole bed; all event types; harvest with an amount | `F4-S4`, `F4-S6`; `SV2-P01`, `SC2-P03`, `AN2-P03` |
| Tasks, planting date, sun and soil, tags, favourite, bulk work, CSV, a print style on the web | `F5-S1` to `F5-S3`; `WD1-P04` |
| Members of a garden | `F5-S5`; `SV2-P01`, `SC2-P03`, `WD2-P02` |
| The web at phone width | `F5-S6`; `WD2-P03` |
| Household install, HTTPS at home | F6, R-9; `SV1-P04` |
| Frost and heat warning, a garden's town | R-22; `SC2-P04`, `SV2-P03`, `WD2-P04`, `AN2-P06` |
| Findings of priority P2 nobody owns | `PY2-P03`, `SV2-P02`, `WD2-P03`, `AN2-P05` |

The July catalogue `PROP-FN-001` to `-041` (`PlantLibrary_Workspace/docs/PROPOSAL_fable5-product-strategy-v1_2026-07-11/02_FUNCTION_CATALOG.md`)
is history and never a requirement; its ids are named below only so that a reader finds the earlier thought.

## 1. Five people, a year and a week

**A balcony, twelve pots.** *Year:* sows tomatoes in March, puts the pots out after mid-May, waters daily in July, is
away two weeks in August, brings the oleander in before the first frost. *Week:* water (more when it is hot, not when it
rained into the open boxes), feed every second week, pick. *Where the product leaves them:* a task never comes back: the
desktop makes one task per schedule month when the plant is added and none after it
(`PlantLibrary_PyApp/app/services/task_service.py:123`, `plant_creation_service.py:397`); the column `recurrence_rule`
is written by nothing on the desktop or the Server (`app/db/models/events.py:76`,
`PlantLibrary_Server/app/db/models/events.py:73`). "Water every 7 to 14 days" is a sentence in a description. The
product does not know rain. Nothing helps to hand the pots to a neighbour.

**A kitchen garden.** *Year:* sorts the seed box in January, sows from February, pricks out, plants out, fights slugs
and blight, harvests from June, asks in November what was worth it. *Week:* the round with the watering can, a look at
problems, the harvest basket. *Where it leaves them:* no seed stock on any client (no table, no page); a sown tray has
only the status word `germinating`; a pest is one of two event words and a free text; the Statistics pages count plants
by status and place and know nothing of a year (`PlantLibrary_Server/app/api/schemas.py:354-363`).

**A collector with eighty house plants.** *Week:* a watering round where every plant has its own rhythm, which changes
with the season. *Year:* repots, takes cuttings, swaps, treats spider mites for six weeks, wants to see a plant grow in
its pictures. *Where it leaves them:* the same dead task list; a snoozed task never comes back on the desktop's first
page (`task_service.py:113-121` sets `snoozed`, the due list reads `open` only); no course of a treatment; a cutting
does not know its mother; the desktop's search box and its quick switcher do not find a plant by its own name
(`app/db/fts.py:17`, `app/gui/main_window.py:966`).

**A family that shares a garden.** *Week:* "did somebody water already?", "who cuts the hedge?", a child who wants to
tick something. One has an Android phone, one perhaps an iPhone, one only the kitchen calendar. *Where it leaves them:*
no record says who did an act (`PlantLibrary_Server/app/db/models/sync.py:24-42` has no user); no way to an iPhone
(`SYS-NONGOAL-006`) and the web has no layout below 1024 px and nothing to install; every text of all three clients is
English and none can be translated (no `stringResource` in the phone's sources and only `res/values`; `lang="en"` and no
text catalogue on the web; no translator call on the desktop).

**The operator who hosts it.** *Week:* wants to see in one look that it runs. *Year:* an update, a disk that fills, once
the day when a backup is needed. *Where it leaves them:* the nightly backup is a cron line the operator writes by hand,
the copy to another disk is by hand (`PlantLibrary_Server/deploy/SETUP_GUIDE.md:206-215`); the web's Settings say
"Backup and restore run on the server." and nothing else (`PlantLibrary_Dashboard/src/pages/settings/SettingsPage.tsx:45`);
the restore drill of `SV1-B06` ran once, two schema versions ago; a device's `last_seen_at` is a column nothing writes
(`app/db/models/garden.py:74`); no member can take their data out.

**What only this product can do**, because it holds the plants, the plan, the care log and the pictures together:
a rhythm learned from what was really done to *this* plant; a watering round in the walking order of the places, less the
places the rain reached; a sheet for the neighbour with each plant's picture; "this bed had blight two years running";
a year's review that sets harvest, losses and pictures beside the places. The features below are chosen for that.

## 2. The accepted features, best first

Size: S one batch, M one or two, L three or four, XL more. Risk as in a batch row (L, M, H).

| # | Feature | Who, how often | Suites | Size | Risk | Needs |
|---|---|---|---|---|---|---|
| N1 | **Care that comes back** | everyone, every week | SC, SV, AN, WD, PY | L | H | task create by push (`SV2-P01`) |
| N2 | **The watering round**, with weather and place | everyone with pots or beds, daily in summer | SC, SV, AN, WD, PY | M | M | N1, R-22 (`SC2-P04`, `SV2-P03`) |
| N3 | **The phone's home screen**: widget, shortcuts, share | phone users, daily | AN | M | M | nothing |
| N4 | **Find anything** | everyone, daily | SV, WD, PY, AN | M | L | nothing |
| N5 | **Small things, every day** | everyone, every session | PY, WD, AN | M per client | M | nothing |
| N6 | **The host looks after itself** | the operator, weekly; once in earnest | SV, WD | M | M | nothing |
| N7 | **Holiday hand-over** | pots, house plants, family; one to three times a year | WD, PY, AN, (SV) | M | M | N1 |
| N8 | **Who did it** | a family, daily | SC, SV, AN, WD, PY | M | M | members (`SV2-P01`) |
| N9 | **The garden year** | everyone, monthly and once a year | SV, WD, PY | M | L | better with harvest amounts and `taken_at` |
| N10 | **Problem log**: pests and diseases with their course | kitchen garden, collector; some times a season | SC, SV, AN, WD, PY | L | M | N1 for the follow-up |
| N11 | **Your language**: plant names first, then the UI in German | a household that does not think in English | SC, SV, AN, WD, PY | M, then XL | M | the V1 tag for the UI part |
| N12 | **Seeds, sowing, cuttings** | kitchen garden, balcony; weekly from February to June | SC, SV, AN, WD, PY | XL | M | sowing months (`SC2-P02`) help |
| N13 | **Calendar feed** | a family with a shared calendar; set once, seen daily | SV, WD | S | M | N1 for repeats |
| N14 | **The web as an app on any phone** | a member without an Android phone | WD | M | M | `F5-S6` (`WD2-P03`) |
| N15 | **Take your garden with you** | every member once; the operator at a move | SC, SV, PY, WD | L | M | nothing |

At the measured 5 USD a step this is 42 plan acts (`QUEUE_LINES.md`) and roughly 110 batches, about 750 to 800 USD if all of it is built.
The order is the order of worth: cut from the bottom. N1 to N6 are the part that changes every week of every user and
cost about a third.

---

## N1. Care that comes back

**The user's view.** A plant has a small plan: "water every 5 days from April to October, every 12 in winter; feed
every 14 days from March to September; cut back in February". Ticking "water" makes the next one. "Checked, still moist"
asks again in two days without pretending it was watered. After some weeks the product says: "You water this one every
9 days, the plan says 7. Change it?" Adding a plant offers the plan its species suggests; one tap takes it. Nothing has
to be re-entered every year.

**Why first.** It is the product's weekly loop and it is not there. Other products are judged by it: reviews of care apps
complain most that the rhythm ignores what the user did (snoozing never changes it, watering early is not possible, no
soil check) [13]. HortusFox and Plant-it, the self-hosted ones, both have repeating tasks [3][4].

**What exists.** The species' monthly schedule (`care_schedule`: month, kind, text, priority) and
`watering_frequency_days` on the Server and in the feed (`PlantLibrary_Server/app/db/models/profile.py:88`, `:211`);
the task with its kinds and states; the phone's reminder worker and its offline writes
(`core/data/.../repository/FieldActionsRepository.kt:113-283`); the desktop's rule-based schedule maker
(`app/services/care_schedule_generation_service.py:40`); `F4-S4` "own tasks with repeat" (planned, no rule designed).
What blocks: a task can only be made over REST (`app/api/routes/tasks.py:144` is the one constructor); a push may only
change `status`, `completed_at`, `snoozed_until` (`app/sync/registry.py:1112-1114`); "today" is the Server process's
date (`routes/tasks.py:110`), which the audit has as `WD-19`.

**Design.**

- A new synced entity **`care_series`** ("a rhythm"): the plant or the place it is for; the task kind; a title; the rule;
  `active_months` (empty: all year); `anchor` (`after_done`: the next is counted from the day it was done, right for
  water and feed; `calendar`: fixed dates, right for a yearly cut); `origin` (`user`, `species`, `learned`);
  `paused_until`; `ends_on`. The rule is one of two shapes: every *n* days (1 to 730), or in the months *m₁…* on day *d*.
  No RRULE text: two shapes cover the garden and can be tested completely. The unused column `recurrence_rule` stays unused.
- A task gains `series_id`, `occurrence` (a count from 1), `closed_reason` (`rain`, `not_needed`, `away`, `other`) and
  `snooze_reason`. **A series has at most one open task.** No word is added to an existing enum; all of it is announced
  first (`D-2026-12-24-85`).
- **The next task.** Whoever closes a task makes the next one: a client offline, or the Server for a REST call. Its id is
  derived from the series' id and the occurrence number (a name-based UUID), so two devices that close the same task
  offline make the *same* next task and the second push is "already there", not a second task. The due date is computed
  by one shared rule, held as vectors in SharedContracts and run by the Server and all three clients (season wrap from
  November to February, 29 February, a pause, an end date). When two devices closed the task on different days, the first
  to reach the Server counts and the Server's next task replaces the local one at the next pull.
- **"Checked, not needed"** on a water task snoozes it by a third of its interval (at least one day) with the reason
  `not_needed`. A snoozed task is due again on its day on every client: today the desktop's first page and the web's
  calendar drop it (`task_service.py:113-121`; `PlantLibrary_Dashboard/src/pages/calendar/calendar-queries.ts:64-75`).
- **A plan from the species.** "Suggest a plan" turns the species' schedule months and watering interval into series and
  shows them; the user takes all, some or none. Offered when a plant is added, on the plant's Tasks tab, and as a list
  "plants without a plan". ◆ It never makes tasks unasked (the desktop's wizard keeps its switch).
- **The learned rhythm.** From the plant's real watering (or feeding) events: when at least four intervals of the running
  season differ from the rule by a quarter or more, the plant page and the task carry one line with one button. ◆ Never
  changed silently. A pure function with vectors; it runs on the device, on the events it has.
- **The garden's time zone** (an IANA name on the garden, set from the device that creates it): "today" is the garden's
  day on every client and on the Server. Closes `WD-19`.
- The desktop shows the plan where a dead button stands today ("Show monthly view",
  `app/gui/views/plant_detail_view.py:1010`) and makes the "due tasks when the app opens" switch real
  (`settings_view.py:118-124`). The web's calendar draws the coming occurrences of a month as outlines, computed, not stored.

**Change to a planned slice.** `F4-S4` should not invent a repeat of its own: `SV2-P01`, `SC2-P03` and `AN2-P03` take the
series of N1. So N1's contract line stands **before** `SC2-P03` is planned, or `SC2-P03` cites it. `F5-S1` (tasks on the
web) gains the series fields in its task form.

**Slices.**

| Slice | What | Suite | Size |
|---|---|---|---|
| `N1-S1` | announce `care_series`, the task's four fields, the garden's time zone; the date rule and the learned-rhythm rule as vectors (at least 40 cases) | SharedContracts | M |
| `N1-S2` | series create, change, delete by REST and by push; closing makes the next; the suggestion from a species; "today" by the garden's zone | Server | M |
| `N1-S3` | the phone: series in Room, closing offline makes the next, "Checked, not needed", the plan on the plant's Tasks tab, make and change a series (this is `F4-S4`'s sheet), take the suggested plan when adding | AndroidApp | L |
| `N1-S4` | the web: the plan on the garden plant's page, make and change, coming occurrences in the calendar, snoozed tasks return | Dashboard | M |
| `N1-S5` | the desktop: series in SQLite, the wizard makes series instead of twelve dated tasks, the plan on the Care tab, snoozed tasks return, the start-up reminder | PyApp | L |
| `N1-S6` | the learned rhythm on the three clients | AN, WD, PY | S each |

**Offline.** Complete on phone and desktop; the web needs the Server as always. **Privacy.** Nothing leaves the house.
**Proof.** The vectors run in four suites. On the stack: two clients close the same task offline, both sync, one next
task exists with the Server's date. On the emulator with a set clock: tick, the next appears, its reminder comes on its
day. A `v1-final` client still syncs against the new Server (V2 scope, rule 5). **Risk H.** A sync fault here doubles
or loses tasks on every device; an unknown entity type in the pull must not stop an old client (the plan act checks how
each generated client reads one before it fixes the form). A flood is ruled out by "one open task per series".

---

## N2. The watering round, with weather and place

**The user's view.** In the morning the phone says: "Watering: balcony (6), greenhouse (4), living room (3). The beds
got 14 mm since Tuesday: skip them?" One tap per place when it is done. On a hot day: "32 °C today: look at the pots."
The round is in the order the gardener walks. The same grouping on the web and the desktop.

**Whom, how often.** Everyone with something outside, daily from May to September. Planta sells exactly this ("local
climate and weather data" in its schedule) and is criticised where it is wrong [1][2][13]; it does not know which of
the user's plants stand under a roof. This product does.

**What exists.** The frost and heat warning (R-22) brings the garden's town, a weather job on the Server, its kept
forecasts and the privacy rule (`SC2-P04`, `SV2-P03`); places form a tree with `sort_order` in the desktop and the
contract (`sync-contracts/entities.yaml:213`, not exposed yet); "one tap for a whole bed" is `F4-S6`; the phone's Today
and reminders (`feature/home/.../HomeScreen.kt:237`, `core/notifications/.../ReminderPlan.kt:71`).

**Design.**

- A place gains **`shelter`**: `open` (rain reaches it), `covered` (balcony under a roof, porch), `indoors`,
  `greenhouse`; a place without one takes its parent's. And `sort_order` is served: the walking order.
- The weather job keeps, per garden town and day, the rain sum next to the lowest and highest temperature it already
  keeps. ◆ Nothing new is sent: the same request to the same service with the same rounded town (R-22); the answer has
  one more value. Evaporation is **computed**, not fetched: reference evapotranspiration by Hargreaves from the day's
  lowest and highest temperature, the rounded latitude and the day of the year (FAO Irrigation Paper 56; the plan act
  checks the formula against the paper's worked examples). So any service that R-22's choice picks is enough [5][6][16].
- **The advice** (a shared rule with vectors; three thresholds a garden can change):
  `rain did it` for `open` places when the rain of the last three days is at least 8 mm and at least the evaporation of
  those days; `rain is coming` when today and tomorrow bring 10 mm or more; `hot` for `open` and `covered` places at
  30 °C or more. `indoors` and `greenhouse` never get weather advice.
- ◆ **Advice never closes a task.** It stands on the round; "Skip these, rain" closes the open-sky water tasks with the
  reason `rain` (N1) and their next date counts from today. "It rained here" does the same without any weather, for the
  day the town's value is wrong: ten kilometres are far for a shower.
- **The round**: Today (phone), the first page (web, desktop) group due water tasks by place in walking order, with a
  count and one "Done here" (the bulk act of `F4-S6`). The reminder's digest names the round and the advice in one line.
- No town chosen or no answer: the plain plan of N1, and no line about weather. An old forecast shows its time.

**Slices.** `N2-S1` announce `shelter`, `sort_order` served, the three values and the advice in the garden's weather
payload, vectors for evaporation and the rule (SharedContracts, S). `N2-S2` the job keeps rain, the advice is computed
and served, thresholds (Server, M). `N2-S3` the round and the advice on Today and in the digest; set a place's shelter
(AndroidApp, M). `N2-S4` the same on the web (S) and the desktop (S); both edit a place's shelter.

**Offline.** The phone keeps the last advice with its time; older than a day it is not shown. **Privacy.** As R-22, no
more. **Proof.** Vectors: evaporation against the paper's examples for three latitudes; the rule on twenty weather
weeks. The weather service is a process boundary: recorded answers; a test shows the request is byte-equal to R-22's
but for the one added value. On the emulator: a seeded garden, a recorded rainy week, the line and the skip.
**Risk M.** Wrong advice dries a plant out: therefore advice only, cautious thresholds, never indoors.

---

## N3. The phone's home screen: widget, shortcuts, share

**The user's view.** The home screen shows "Today: 4" with the first tasks and a tick beside each; a tick works without
opening the app and without a network. A long press on the icon offers "Add plant", "Photo", "Tasks" (and "Scan label"
when the other session's scan exists). A picture received in a messenger can be shared "to PlantLibrary" and lands in
the inbox, to become a plant or a plant's photo later.

**Whom, how often.** Whoever carries the phone, daily. It is the cheapest way to make the common act one touch.

**What exists.** One activity with the launcher filter and nothing else: no widget, no shortcut, no share target
(`app/src/main/AndroidManifest.xml:36-45`). What a widget needs is there: the offline complete with its queue entry
(`FieldActionsRepository.kt:113-283`), the targets that open Tasks or one plant (`core/notifications/.../ReminderTarget.kt:10-47`),
the inbox for a photo without a plant (`core/data/db/entity/InboxEntities.kt:25`), the sync after each write
(`core/sync/.../SyncScheduler.kt:60-105`). Glance is not among the libraries (`gradle/libs.versions.toml`).

**Design.** One Glance widget "Today" in two sizes: up to five due tasks of the active garden, each with a tick (an
action callback into the same repository call the app uses, then the queue), the count, the time of the last sync, the
round's advice line of N2 when there is one. It is redrawn after each write, after each sync and by the daily reminder
run; no timer of its own [12]. Three static shortcuts. A share target for one or several images into the inbox.
◆ After sign-out the widget shows "Sign in" and no plant name. Signed in, plant names stand on the home screen; the
widget is declared for the home screen only, not for the lock screen. No contract change.

**Slices.** `N3-S1` the widget (M). `N3-S2` shortcuts and the share target (S). Both AndroidApp, one plan line.
**Offline.** Complete. **Proof.** The callback is tested through the real repository over a real Room database; on the
emulator the widget is placed by script, a task ticked, the queue entry and the redraw read from the UI dump; a capture
of the launcher in both themes. **Risk M.** A new library; a widget that shows stale ticks is worse than none: the
redraw after a failed write is a test case.

---

## N4. Find anything

**The user's view.** Ctrl+K (web, desktop) or the search field (phone) finds a plant by its own name, its species in
any stored language, its place, a word in a note, a task, a tag, a place. Enter opens it. Today "Search" means the
botanical databases, and the user's own garden is the one thing it does not search.

**What exists and what it misses.** The web's switcher lists pages and three commands, no plant
(`src/app/QuickSwitcher.tsx:55-91`); its Plants filter matches the plant's own name only, which the audit has as `WD-05`
(`pages/plants/plants-queries.ts:237`). The desktop's switcher lists pages and "Add plant" (`main_window.py:966`); its
full-text index covers species texts, not the plant's own name, notes, tags or places (`app/db/fts.py:17`). The Server
lists plants by four filters and no text (`app/api/routes/plants.py:156-170`) and finds a species by three name columns
with `LIKE` (`routes/plant_profiles.py:196-204`). The phone's list search is the good one: name, species, place and its
parents, status, notes (`feature/plants/.../PlantsViewModel.kt:143-162`); it stays as it is and gains tasks and tags.

**Design.** One route `GET /gardens/{id}/find?q=` on the Server: plants (own name, species names in every stored
language (N11), place path, tag, notes), places, tasks (title), problems and seed lots when N10 and N12 exist; each hit
with its kind, a title, one line of context and where to open it; at most 30, ranked: the start of a name before a word
inside a text. PostgreSQL's trigram index, so "tomte" finds "Tomate". The web's switcher and the Plants field use it.
The desktop does the same locally (its index gains the plant's own name, notes, tags, places) so that it works offline.
**Slices.** `N4-S1` Server (S). `N4-S2` web switcher and Plants field; closes `WD-05` (S). `N4-S3` desktop switcher and
index (M). `N4-S4` the phone's search also lists tasks and tags (S). **Privacy.** A member finds only what their role in
that garden may read: the route uses the garden's role check like every other. **Proof.** A seeded garden and a table
of forty queries with the expected first hit, the same table for the Server and the desktop. **Risk L.**

---

## N5. Small things, every day

Each line is small; together they are what a user meets every session. All were read in the code; none is in a queue.
A line that a P2 batch of `PY2-P03`, `WD2-P03` or `AN2-P05` already repairs is struck by the plan act.

**Desktop** (`PlantLibrary_PyApp`):

- Work on the selected plants: watered, move to a place, status, tag, remove. Today a selection can only be exported or
  re-fetched (`app/gui/views/plant_list_view.py:1249`).
- Tag a plant that exists. Today tags are assigned in the wizard's step 3 and nowhere else
  (`app/gui/wizard/steps/step3_review_profile.py:698`).
- "Add another like this" after saving, and "Duplicate" asks how many (`wizard/steps/step6_confirmation.py:258`,
  `app/db/repositories/instance_repo.py:132`).
- The row menu's "Add care event", "Mark as removed", "Add photo" do it; today they only open the page (`main_window.py:1211`).
- Snooze by a day, three days, a week or a date, not always seven days; reopen a task ticked by mistake.
- Change or delete a log entry and a note; the log form asks for amount, unit and product, which the table already has
  (`app/db/models/events.py:36-38`; `plant_detail_view.py:1243`).
- The place dialog edits sun, soil, irrigation and notes, which are stored and cannot be typed (`dialogs/location_dialog.py:49`).
- Saved filters with a name; today a filter lives until the app closes (`app/gui/app_state.py:40`).
- A trash: plants removed in the last thirty days, with "put back". Undo on every delete, not only a species'.
- The backup that runs by itself: the switch exists and is dead (`settings_view.py:1149`). Built on the repaired backup of
  `PY1-B37` (audit D-3): after it, not before.

**Web** (`PlantLibrary_Dashboard`):

- The calendar also draws what was done and what is snoozed, as its own marks (`calendar-queries.ts:64-75` keeps open tasks only).
- Keys: `g` then a letter for a page, `n` new plant, `t` new task, `/` search, `?` a sheet of all keys. Today only
  Ctrl+K and the planner have keys (`src/app/Shell.tsx:145`).
- The lists refresh when the window gets the focus again; today a tab left open shows the morning (`src/main.tsx:17`).

**Phone** (`PlantLibrary_AndroidApp`): filter by health; the conflict page shows the Server's values, which it has no
field for today (`core/sync/.../ConflictSync.kt:24`). Tags on the phone stay excluded (`SYS-GOAL-DEFER-016`).

**Slices.** One batch group per client: `N5-S1` desktop (L, three batches), `N5-S2` web (S), `N5-S3` phone (S).
**Proof.** Each line a test on the real window or page over a real library or the seeded stack. **Risk M** on the
desktop (bulk writes and the trash touch sync); L elsewhere.

---

## N6. The host looks after itself

**The user's view (the operator's).** A page "Host" in the web's Settings, for the person who runs the server: last
backup 03:00 today, 412 MB, restore checked on Sunday; database and photos, how full the disk is; the version, the
contract, the schema; every device with the time it last synced; the weather job's last answer; jobs that failed. Each
line is green, amber or red and says what to do. The backup runs every night without the operator writing a cron line.
A second copy goes to a second folder (a second disk, a mounted NAS path) if one is named.

**Why.** Everything every member records lives on this one machine. Today the backup depends on a line the operator
must write into the host's crontab, and the copy off the disk is a sentence in a guide (`deploy/SETUP_GUIDE.md:206-215`,
`deploy/backup/backup.sh:1-8`). Nothing shows whether last night's backup ran. HortusFox lists backups among its
features [3]. The restore was proved once (`SV1-B06`, 2026-12-05, schema 0012; the head is 0014).

**What exists.** `backup.sh` (dump of the application and of Keycloak, mirror of the photos, 7 daily and 4 weekly, a
failed dump never displaces a good backup) and `restore.sh`; the readiness check with the migration head
(`app/api/routes/health.py:47`); the household compose with nine services and no scheduler (`deploy/household/compose.yml:53-246`);
`client_device.last_seen_at`, never written (`app/db/models/garden.py:74`); the web's one backup sentence
(`SettingsPage.tsx:45`, `SYS-GOAL-DEFER-005`: the web shows status, it never starts a backup: kept).

**Design.**

- A service **`backup`** in the household compose: it reaches the database and the object store over the compose
  network (no Docker socket, nothing on the host, no elevation), runs the same dump, mirror and retention every night at
  a set hour, writes into a folder of the host that the operator names in `.env`, and leaves a small status file (start,
  end, sizes, result). A second folder, if named, gets a copy. `backup.sh` stays for hosts that want cron.
- **A weekly restore check** by the same service: the newest dump is restored into a scratch database beside the real
  one, the tables and rows are counted against the live counts of the moment of the dump, the scratch database is
  dropped. ◆ It creates and drops a database of its own, never a volume, never the real database.
- `GET /api/v1/host/status` for a **host admin**: the values above. ◆ Who is one: the accounts whose e-mail the Server's
  environment names (`PLANTLIBRARY_HOST_ADMINS`); no new role in Keycloak, no admin by default, the route answers 404 to
  everyone else. It reports sizes and times, never a path's content, a secret or a member's data.
- The Server writes `last_seen_at` at each sync of a device.
- The page "Host" (web, only for a host admin); every member's Settings show one line: "Last backup: today 03:00" or, in
  amber, "No backup for 3 days: tell the person who runs the server."
- No check for a new version: it would call out of the house and announce the install.

**Slices.** `N6-S1` the backup service, the status file, the second folder, the guide (Server, M, risk M). `N6-S2` the
restore check (Server, S). `N6-S3` host admin, the status route, `last_seen_at` (Server, S). `N6-S4` the page and the
members' line (Dashboard, S; after the contract step). **Proof.** In the gate's real tier on a stack of its own: the
service runs once, the status route shows it; the check passes on seeded data and turns red on a dump cut in half; a
member who is no host admin gets 404. The proof writes into a scratch database and a scratch folder under the suite's
`.tmp/` and removes neither a volume nor an image: a volume it had to make stays and is listed for the operator
(`CLAUDE.md`, Questions). **Risk M.**

---

## N7. Holiday hand-over

**The user's view.** "Away from 3 to 17 August." The product makes a sheet for the neighbour: place by place in walking
order, each plant with its picture and name, what it needs on which days ("water Mon 4, Thu 7, Mon 11 …; from below"),
a box to tick, the owner's notes that are marked for it, the garden plan as a small map on the first page. Print it or
send the PDF. The neighbour needs no account and no app. Meanwhile the owner's phone is quiet. On return: "23 tasks
fell into your absence: done by the neighbour / skip / keep", one answer for all or per place.

**Whom, how often.** Whoever has pots or house plants: once to three times a year, and each time everything is at
stake. Others solve it with a link for the sitter (WaterMe, PlantHint) or by sharing the account (Planta's Care
Share) [1][2][10]. A link needs a server the sitter can reach from outside: publishing, the operator's decision. Paper
needs nothing.

**What exists.** The plan of N1 gives the dates. Pictures on the web come with `F1-S6` (`WD2-P01`). The web has no
print style yet (`F5-S3` plans one); the desktop's PDF export raises "not implemented"
(`app/services/export_service.py:89`). The phone has quiet hours but no "away" (`core/auth/.../DevicePreferencesStore.kt:43-60`).

**Design.**

- **The sheet** is computed from the series (N1) for the range: water, harvest and what the owner ticks stay on it;
  feeding, cutting and repotting are moved behind the return unless the owner keeps them. One page per place; a picture
  per plant by the one picture rule; a plant's personal notes only when the owner ticks "for the sitter" ◆ (a note may
  be private). The web prints it with a print style; the desktop writes the same pages as a PDF.
- **Away** is a range on the garden membership of the person: their phone posts no reminder in it; tasks that pass are
  not shown as overdue one by one but as the one question on return. "Done by the neighbour" closes them on their due
  days with the reason `away` and counts for the learned rhythm; "skip" closes them without an event.
- **Later, only with members and a reachable server** (`N7-S4`): a membership that ends by itself on a date, for a
  sitter who has the app. ◆ Security: a new field on membership; the role stays one of the three that exist.

**Slices.** `N7-S1` the sheet on the web (Dashboard, M). `N7-S2` the sheet as a PDF on the desktop (PyApp, M).
`N7-S3` away and the question on return (phone S, web S, desktop S; the range is announced with N8's contract line).
`N7-S4` a membership with an end date (SharedContracts and Server, S; after `SV2-P01`). **Offline.** The desktop's sheet
works without a server. **Proof.** A seeded garden and a set clock: the dates on the sheet equal the series' dates
(the PDF's text is read back); a capture of the sheet judged by the GUI reviewer; return: 23 tasks, one answer, the
events exist with their days. **Risk M.** A wrong date on paper cannot be corrected: the dates come from the same
vectors as N1 and from nowhere else.

---

## N8. Who did it

**The user's view.** "Watered by Jona, 18:10" on the plant, on the task, on the round. A page "This week in the garden":
what was done, by whom, what was added, what is open. On a task: "I'll do it" puts a name on it, or the owner gives it
to somebody. Nobody waters twice, and nobody has to ask.

**Whom, how often.** A household of two or more, daily. One care app advertises exactly "anyone taps Watered so that
nobody waters twice" [13]. It is the difference between a shared database and a shared garden.

**What exists.** Members and roles are in the model (`app/db/models/garden.py:39-50`) and their management is planned
(`F5-S5`; the other session designs sharing). No record carries who wrote it: the change log has garden, entity,
version, payload and time (`app/db/models/sync.py:24-42`); events, notes and tasks have no user column.

**Design.** The Server stamps `created_by` on a log entry and a note, `completed_by` and `assigned_to` on a task: the
member's id, taken from the token, never from a client's payload. The feed serves them with the member's display name
(the members list of `F5-S5`). `GET /gardens/{id}/activity?since=`: the garden's acts, newest first, by member and
place. Clients show the name where the act is shown and a week page (web, desktop) or a list under More (phone).
Assign and "I'll do it" are a task update like any other. ◆ Privacy: every member of a garden sees every member's acts
in that garden; that is the purpose, and the Members page says so. A member who leaves keeps their name on what they
did; "removed member" after their account is deleted. Acts recorded before this have no name and say none.

**Slices.** `N8-S1` announce the three fields, the activity answer, the away range of N7 (SharedContracts, S).
`N8-S2` stamping, serving, the activity route (Server, M, risk M: it touches every write path of the three entities).
`N8-S3` names and the week page on web, desktop, phone (S each). **Needs** the members of `SV2-P01`; without a second
member it shows nothing new. **Proof.** On the stack with two signed-in members: one waters, the other's pull carries
the name; a payload that names another member is ignored. **Risk M.**

---

## N9. The garden year

**The user's view.** A page "2026": 38 kg of tomatoes from bed 2 and what each crop gave; the first flower of each plant,
beside last year's date; what was added and what was lost, and *where* it was lost; how often each plant was cared for
and which were forgotten; done on time or late; for every plant with pictures a pair "March / October". The page prints
as a small book. During the year the same page answers "this month against last year".

**Whom, how often.** Everyone once a year with pleasure, the kitchen gardener every month. Harvest apps sell yearly
totals and "top crops" as their paid tier [11]; none of them has the places, the losses and the pictures beside them.

**What exists.** The Server's summary counts plants and tasks by status, health and place and has no time in it
(`app/api/schemas.py:354-363`; the web's "History starts here." placeholder, `StatisticsPage.tsx:262`). The desktop
charts care events per month of the running year without a year picker (`app/services/search_filter_service.py:167`).
The events are all there: 18 kinds with a date, among them `harvested` and `bloom_observed`. Harvest amounts come with
`F4-S6`; a photo's day with `F1-S2`. Daily snapshots were deferred as low value (`SYS-GOAL-DEFER-007`): this is not
that; it adds up events that exist and stores nothing.

**Design.** `GET /gardens/{id}/statistics/year?year=` computed from events, tasks, plants and pictures: care acts per
month and kind; harvest per species and per place (a sum per unit; no unit is converted); first and last
`bloom_observed` per plant with the same of the year before; plants added; plants that became `dead` or `removed`, by
place and species; tasks closed on their day, late, skipped (N1's reasons); plants without an act for 90 days; picture
pairs at least 90 days apart. The desktop computes the same locally by the same vectors, so that a library without a
server has its year. The phone gets none: statistics are excluded there (`page-contracts/android/EXCLUSIONS.md:8`).
A year with little in it says so plainly and shows what is there.

**Slices.** `N9-S1` the route and its vectors (Server and SharedContracts, M). `N9-S2` the page "Year" with print (web,
M). `N9-S3` the same on the desktop, with the year picker its charts lack (PyApp, M). **Proof.** A seeded year whose
sums were worked out by hand in a table; the same table for Server and desktop; a capture of the page and of its print.
**Risk L.** Best after harvest amounts (`SC2-P03`) and `taken_at` (`SC2-B01`); it works without them and shows less.

---

## N10. Problem log: pests and diseases with their course

**The user's view.** In the garden: "Problem" on a plant: a photo, a kind (pest, disease, damage, lack, not sure), a
name (free, with the species' known ones offered), how bad. The product asks "look again in a week?" and reminds. Each
treatment is logged to the problem. It ends as gone, lives with it, or lost the plant. Later: every open problem of the
garden in one list; on a place "late blight 2025, 2026"; and when a tomato is to be planted there: "this bed had late
blight two years running".

**Whom, how often.** The kitchen gardener and the collector, some times a season; then for weeks. Care apps log "pest
treatment" as an act [20]; none ties it to the place and the years, because none has the plan.

**What exists.** Two event kinds `treated_pest` and `treated_disease`; the task kind `inspect_pests`; an image type
`diagnostic` that nothing uses (`PlantLibrary_PyApp/app/db/enums.py:313`); a species' known pests and diseases on the
desktop, read-only, with a dead "+ Add" (`app/db/models/profile_ext.py:21`, `plant_detail_view.py:1414`; in the
contract as not exposed, `sync-contracts/entities.yaml:150`); one health value per plant without a history; the
taxon's family in the feed.

**Design.** A new synced entity **`plant_problem`**: the plants or the place it is on, `kind`, `name`, `first_seen`,
`severity` (1 to 3), `state` (`open`, `treated`, `watching`, `gone`, `lost`), a text. A log entry and a picture gain an
optional `problem_id` (the existing event kinds are used; no word is added to an enum). Creating one offers a series
"look again" (N1, kind `inspect_pests`) that ends with the problem. The list of open problems stands on Today and on the
first page; a place shows its history; adding a plant to a place warns when a problem of the same name met the same
family there in the last three years. The year (N9) counts them. ◆ No diagnosis from a picture and no advice on what to
spray: the product records, it does not prescribe (a wrong remedy is a harm, and a picture would have to leave the house).

**Slices.** `N10-S1` announce the entity and the two links (SharedContracts, S; one line with N12). `N10-S2` Server:
the entity by REST and push, the warning's query (M). `N10-S3` the phone: three taps and a photo, the list, the follow-up
(M). `N10-S4` web (M) and desktop (M): the list, the plant's and the place's history, the warning when adding.
**Offline.** Complete on phone and desktop. **Proof.** On the stack: made on the phone offline with a photo, synced,
seen on the web with its picture; the warning on a seeded bed. **Risk M.**

---

## N11. Your language: plant names first, then the UI in German

**The user's view.** Typing "Tomate" or "Hortensie" finds the plant on every device, and the plant is called that in
lists, on labels and on the sitter's sheet, with the botanical name beneath. Later: the whole product in German, chosen
by the device's language, English kept.

**Whom.** Everyone in a household that does not think in English, every minute; the phone's main act is "type the
name of the plant". ◆ That the household wants German is this session's guess from the context; see `DECISIONS.md`.

**What exists.** A table of other names per taxon with a language code on the Server and the desktop
(`PlantLibrary_Server/app/db/models/taxonomy.py:71-84`; `PlantLibrary_PyApp/app/db/models/taxonomy.py:89`). The Server
writes one row into it, the display name, and takes GBIF's single `vernacularName` without a language as that name
(`app/api/routes/plant_profiles.py:270`, `:409`; `app/search/gbif.py:100`). The feed serves no names; the search reads
three columns (`plant_profiles.py:196-204`). The desktop's "Default language" sets the wizard's search language and
nothing else (`settings_view.py:254`). No client can be translated: the audit has it for the phone as `AN-28`; the
desktop has no translator call; the web has `lang="en"` and mixes date languages (`WD-25`).

**Design, part 1: names (M).** The Server fills the names table per species from sources whose names may be stored:
GBIF's vernacular names with their language (the list route returns all languages; the language is read per record) and
Wikidata's labels and aliases (CC0) [19]. The taxon's payload gains `names` (name, language, preferred). Each client
shows the preferred name in the device's language, else English, else the display name of today; the botanical name
stays beneath. Search and N4 find every stored name. A user's own name for a species (a correction, R-7) wins.
The curated file of 300 (`SC2-P02`) carries the German and English garden names as its first source. Nothing is sent
that is not sent today: the species' name to GBIF and Wikidata by the Server.

**Design, part 2: the UI (XL, after the V1 tag).** One text catalogue in SharedContracts: a key, English, German; the
page contracts cite keys instead of sentences; each client generates its resources from it (Android `strings.xml` and
`values-de`, a typed table for the web, Qt translation files or a lookup for the desktop). Dates, numbers, the first day
of the week and units follow the locale everywhere. Extraction is mechanical: one batch per page group, on Sonnet,
checked by a script that finds a literal in a view. It touches every screen, so it must not run beside the design
batches of V1: after `v1-final`.

**Slices.** `N11-S1` announce `names` (SharedContracts, S). `N11-S2` the Server fills and serves them, search finds them
(M). `N11-S3` the three clients show and find them (S each). `N11-S4` the catalogue and its generator (SharedContracts,
M). `N11-S5` to `-S7` extraction per client (L each). **Proof.** Part 1: recorded real answers of both sources for
thirty common garden plants; "Tomate" finds *Solanum lycopersicum* on each client. Part 2: the script finds no literal;
a capture set of every page in German, judged for cut texts (German is longer). **Risk M:** wrong vernacular names from
a source (the preferred one is the most used across sources; the user's own wins); long German words in tight layouts.

---

## N12. Seeds, sowing, cuttings

**The user's view.** A seed box in the product: each packet with species, variety, where from, the year, how much is
left, where it lies. In February: "You can sow now: 6 of your packets" (indoors, outdoors, after the frost). "Sow"
takes from the packet and makes a tray: sown on, how many. Then two taps as it grows: "came up: 14 of 20", "pricked
out", "planted out to bed 2". Next year the packet says "2026: 14 of 20 came up". A cutting knows its mother plant.

**Whom, how often.** The kitchen gardener and the balcony, weekly from February to June; the collector for cuttings
all year. Seedtime, Planter and Fryd build their products around it [7][8]; dedicated apps exist for cuttings alone [20].

**What exists.** The status words `planned`, `germinating`, `planted`; the task kind `sow`; the schedule kind
`planting_sowing`; `quantity` on a plant; `supplier` on the desktop only (`app/db/models/garden.py:73`); the image
types `seed` and `seedling` (`PlantLibrary_Server/app/db/enums.py:253-257`); the event kinds `planted`, `transplanted`,
`divided`. Sowing months come with the 300-plant file
(`SC2-P02`); today no column stores them. No seed table anywhere. The other session's label scan can read a packet.

**Design.** A new synced entity **`seed_lot`**: species, variety, supplier (a text), acquired on, packed year or best
before, amount and unit (`seeds`, `g`, `packets`), where kept, notes, a picture. A plant gains `origin` (`bought`,
`sown`, `cutting`, `division`, `gift`), `seed_lot_id`, `parent_plant_id`, `sown_on`, `sown_count`, `came_up_count`. The
stages use the status words and event kinds that exist; no word is added to an enum. "Sow now" reads the species' sowing
months and, for outdoor sowing, the frost forecast of R-22 when a town is set. A lot shows its history of came-up rates
and turns amber after its date. "Take cuttings" on a plant makes *n* plants with `origin` `cutting` and the mother's id;
the mother's page lists her children. Money is not recorded (as decided for plants: `entities.yaml:372`).

**Slices.** `N12-S1` announce the entity and the six fields (SharedContracts, S; one line with N10). `N12-S2` Server
(M). `N12-S3` the phone: the box, sow, the stage taps, cuttings (L). `N12-S4` the desktop: the box as a page, the same
acts, CSV import of a seed list (L). `N12-S5` the web (M). **Offline.** Complete on phone and desktop. **Proof.** On the
stack: a lot made on the desktop, sown on the phone offline, synced: the amount fell once, the tray exists on the web.
**Risk M.** Two devices sowing from one lot offline: the amount is the sum of the sowings, never a number each device
overwrites.

---

## N13. Calendar feed

**The user's view.** The garden's tasks stand in the calendar the family already looks at, on the phone or in the mail
program: "Water: balcony (6 plants)", "Cut back the roses", the frost warning. Set once.

**Whom.** A household with a shared calendar, and whoever has no Android phone: an iPhone's calendar subscribes on the
device and reminds by itself. Set once, seen daily.

**What exists.** The task list by date range (`app/api/routes/tasks.py:89`); with N1 the coming occurrences; the
warning of R-22. No file download of any kind on the web, no feed on the Server.

**Design.** `GET /api/v1/gardens/{id}/calendar.ics?key=…`: all-day entries for open tasks and the coming occurrences of
eight weeks, one entry per day, kind and place ("Water: balcony (6)") instead of forty lines ◆; warnings as entries.
◆ Security: the key is a long random value per member and garden, kept as a hash, shown once in Settings, with "last
read" and "revoke"; it reads titles, places and dates of that one garden and nothing else, and writes nothing. A
calendar that fetches from the device (iOS Calendar, Thunderbird, an Android subscription app) reaches a home server at
home; a cloud calendar that fetches from its own servers does not, and the Settings text says so: reaching it from
outside is publishing, the operator's decision. Also "Add to calendar" for one task: a file, no key.

**Slices.** `N13-S1` the key, the feed (Server, S, risk M). `N13-S2` Settings on the web: make, show once, revoke (S).
**Proof.** The feed of a seeded garden parsed by a calendar library: the entries equal the tasks; a revoked key gets
404; a key of garden A reads nothing of garden B. **Risk M** (a secret in a URL; limited to reading titles).

---

## N14. The web as an app on any phone

**The user's view.** A member with an iPhone opens the garden's address, taps "Add to Home Screen" and has an icon. It
opens full screen at phone width, shows today's tasks and the plants, ticks, logs, takes a photo with the camera.
Without a network it still shows what it showed last, with its time, and writes nothing.

**Whom.** Every member without an Android phone; there is no iOS client and none is planned (`SYS-NONGOAL-006`).
◆ Whether the household has such a member is not known: see `DECISIONS.md`.

**What exists.** `F5-S6` plans the phone width (`WD2-P03`, after the V1 tag, a design step first). The web has no
manifest, no service worker, no stored cache (`PlantLibrary_Dashboard/public/` holds only the test worker;
`index.html`); it disables writes when offline and says so (`src/app/ConnectionBanner.tsx:23`). Photo upload on the web
is planned in `F1-S6` (`WD2-P01`).

**Design.** A web manifest with icons; a service worker that keeps the app's own files; the answers last read for
Today, Tasks, Plants and the plants opened are kept on the device and shown with "as of 14:02" when the Server cannot
be reached. No offline writing (`SYS-NONGOAL-004` stays). The photo field of `F1-S6` opens the camera on a phone.
◆ Privacy: the kept answers are removed at sign-out and are not kept at all on a device marked "shared computer" at
sign-in. No push messages: they travel through the browser maker's servers and are unreliable on iOS [18]; reminders
for these members come by the calendar feed (N13). A service worker needs HTTPS, which the household guide of R-9 gives.

**Slices.** `N14-S1` manifest, worker, the kept answers, sign-out clears them (Dashboard, M). The phone width itself is
`F5-S6` and comes first. **Proof.** A browser test at 390 px: install criteria met, the network cut, Today shows with its
time, a tick is refused with the banner; after sign-out the storage is empty. **Risk M:** a worker that serves an old
build after an update (the worker takes over at once and the page reloads once); iOS drops stored data of a site not
used for a week unless it is on the Home Screen [18]: a comfort, never a store.

---

## N15. Take your garden with you

**The user's view.** "Export this garden": one file with everything: plants, places, the plan, tasks and rhythms, the
log, notes, pictures. "Import" makes a new garden from such a file, on this server, another one or the desktop without
a server. A spreadsheet of plants from another program comes in through a page that shows the columns, lets them be
matched, and previews the result.

**Whom, how often.** Every member once (a copy that is theirs); the operator at a move; whoever comes from another
program. Rare, but it is what makes it safe to put years of records into a self-hosted product. The July catalogue has
it as `PROP-FN-029` and `-031`.

**What exists.** The desktop exports JSON without the notes and cannot read it back (`app/services/export_service.py:52`);
its CSV import guesses the columns, has no preview and skips a row whose species it already has, so a second plant of a
species cannot be imported (`app/services/import_service.py:51`); its backup is a ZIP of the database, restorable only
into the same program. The Server has no export, no import and no way to delete an account's data.

**Design.** One documented format in SharedContracts, **the garden archive**: a ZIP with one JSON file in the shapes of
the sync contract, the pictures by id, and a manifest (contract version, counts, hashes). The Server writes it as a job
for an owner and offers it for download for a day; it reads one into a **new** garden whose owner is the importer ◆
(never into an existing garden: no merge, nothing overwritten). The desktop writes and reads the same file. The
desktop's CSV import gets the matching page and the preview, and adds a plant to a species it knows.
◆ An archive holds a member's records and pictures in clear: the download needs the owner's session, and the page says
what is inside. Deleting a garden or an account is not part of this: deleting user data is the operator's.

**Slices.** `N15-S1` the format, its schema and two example archives (SharedContracts, M). `N15-S2` export and import
on the Server, the two buttons on the web (Server M, Dashboard S). `N15-S3` the desktop writes and reads it; the CSV
page (PyApp, L). **Proof.** A seeded garden exported, imported as new, exported again: the two archives are equal but
for ids and times; the desktop reads the Server's archive and the Server the desktop's. **Risk M** (large archives are
streamed; an archive of a newer contract is refused with its version).

---

## 3. Considered and not accepted

| Idea | Why not, in one line |
|---|---|
| Naming a plant from a photo (`SYS-GOAL-DEFER-008`, Pl@ntNet) | A photo leaves the house and the service needs the operator's own key [17]: the operator's decision; not designed here |
| A diagnosis from a photo, an AI that answers "what is wrong" | The same, and a wrong remedy harms; N10 records instead |
| Voice commands | Google replaces the Assistant by Gemini on phones in 2026 and the way for an app to be called is in flux [14]; the keyboard's dictation already fills every text field |
| Push messages on the web | Through the browser makers' servers; unreliable on iOS [18]; N13 reminds instead |
| A weekly e-mail | The Server sends no mail and has no mail account; one would be the operator's credential. To be looked at again when account registration brings mail |
| Companion planting hints, a crop rotation engine (`PROP-FN-009`, `-010`) | No data set with a clear licence and known quality (one CC BY set found, not examined [15]); the bed history of `GP2-H` and N10's "this bed had…" are the part that rests on the user's own facts |
| Succession planting (`PROP-FN-011`) | Needs days to maturity per variety that no storable source gives; after N12 has a year of the user's own sowings |
| Garden jobs timed by the phenological calendar | The ten seasons and their indicator plants are well described [9], but no storable table maps jobs to them; N9 keeps each plant's first flower per year, which is the half that rests on the user's own garden |
| Moon calendar | No evidence; one more thing to switch off |
| A light meter with the phone's sensor | Phone sensors differ by a factor; a false number is worse than "bright window"; sun and shade come from the plan (`GP2-I`) |
| Soil moisture sensors, Home Assistant, a public API with tokens and webhooks (`PROP-FN-040`) | Needs hardware nobody named; N13's key is the first read-only step; again when a second reader wants in |
| An inventory of pots, fertiliser and tools | Used a few times a year; the log's "product" field (N5) carries what matters |
| Costs, suppliers, a spending report | The desktop has price fields; the contract keeps them off the Server on purpose (`entities.yaml:372`); little worth, some privacy |
| A wish list | The status `planned` exists and the planner's shopping list (`GP2-E`) reads it |
| Winter quarters as a second place of a plant | The bulk move (`F5-S3`, `F4-S6`) and the frost warning's "bring in" task (R-22) do it in two taps |
| Trend charts from daily snapshots (`SYS-GOAL-DEFER-007`) | N9 adds up events instead and stores nothing |
| A synced photo inbox | The phone has an inbox (`InboxEntities.kt:25`); syncing unsorted pictures adds a contract for little |
| Settings that follow the user to each device (`SYS-GOAL-DEFER-014`) | Three settings per client; not worth a table and its merge rule |
| Tags on the phone (`SYS-GOAL-DEFER-016`) | Stays excluded; the phone's search finds by place and status, and N4 adds tags to its hits |
| A per-plant journal (`SYS-GOAL-DEFER-009`) | Largely there: the phone's Timeline tab, the desktop's event list, `F4-S3`'s photo timeline; the garden-wide stream is N8's week page |
| Accessibility as a program (`PROP-FN-033`) | Owned: axe on every web page (`WDM1-P03`), the Narrator listen (`PY1-O01`), large-font captures on the phone (`ADM1-P02`) |
| "A new version is there" | Calls out of the house and tells somebody the install exists |
| Sharing with the public, a plant swap, a community | Publishing; not what a household product is for |
| Streaks, badges | No |
| An iOS app (`SYS-GOAL-DEFER-003`), a watch app, a quick-settings tile | N14 serves the iPhone; the others have almost no user here |
| Imperial units, an in-app font size | The system's font scale works on the phone and Windows scales the desktop; nobody here measures in feet |

## 4. Sources

Web, all found on 2026-12-24 by search; the summaries of the search were read, the pages themselves were not opened one
by one. A store listing is its maker's claim. Not confirmed on a primary page: Open-Meteo's terms of use [5]; whether
Bright Sky's answer carries a daily rain sum directly (hourly values were seen) [6]; the state of installed web apps on
iOS in the EU [18].

1. Planta, site: https://getplanta.com/ (weather and climate in the watering schedule)
2. Planta, App Store listing: https://apps.apple.com/us/app/planta-plant-garden-care/id1410126781 (Care Share, light meter, premium list)
3. HortusFox, README: https://github.com/danielbrendel/hortusfox-web (tasks, inventory, calendar, weather, backups; self-hosted)
4. Plant-it: https://github.com/MDeLuise/plant-it (self-hosted, reminders, activity log)
5. Open-Meteo, documentation and its note on reference evapotranspiration: https://open-meteo.com/en/docs , https://openmeteo.substack.com/p/reference-evapotranspiration-for
6. Bright Sky, a JSON service over the German weather service's open data: https://brightsky.dev/
7. Seedtime: https://seedtime.us/sfg-10x , https://apps.apple.com/us/app/-/id6496536815 (seed inventory with expiry and stock, succession timeline)
8. Fryd: https://fryd.app/en/garden-planner , https://apps.apple.com/de/app/fryd/id1492138640 (sowing calendar, dynamic task list, neighbours)
9. NABU on the phenological calendar: https://www.nabu.de/natur-und-artenwissen/pflanzen-und-moose/pflanzenwissen/der-phaenologische-kalender ; the German weather service's open phenology data: https://opendata.dwd.de/climate_environment/CDC/observations_germany/phenology/
10. Sitter features: WaterMe https://www.producthunt.com/products/waterme ; PlantHint https://apps.apple.com/us/app/-/id6759730868 ; PlantPace https://play.google.com/store/apps/details?id=app.plantpace
11. Yearly harvest figures: Veggie Note https://apps.apple.com/ca/app/veggie-note/id6773214837 ; Tomato Journal https://mwm.ai/apps/tomato-journal/6772736632 ; Cropsy https://apps.apple.com/app/id6811652686
12. Android, "Manage and update GlanceAppWidget": https://developer.android.com/develop/ui/compose/glance/glance-app-widget
13. What users complain about: reviews at https://apps.apple.com/us/app/id1054160794 (Happy Plant: a fixed schedule), a summary of Planta's reviews https://www.onclarity.com/leaderboard/insight/getplanta (the percentages there are unverified), Sprouts and Plants https://apps.apple.com/app/id6808654641 (soil check; nobody waters twice)
14. The Assistant's end on phones: https://www.androidauthority.com/google-assistant-shutdown-3694622 ; https://developer.android.com/assistant
15. A companion-plant graph under CC BY 4.0: https://huggingface.co/datasets/windrivergreens/plant-variety-database
16. Water balance, evaporation after FAO-56, soil moisture: https://opendata.dwd.de/climate_environment/CDC/derived_germany/soil/daily/recent/ (the data set's description); https://www.umweltbundesamt.de/themen/wasser/extremereignisseklimawandel/trockenheit-in-deutschland-fragen-antworten
17. Pl@ntNet, terms and prices: https://my.plantnet.org/terms_of_use , https://my.plantnet.org/pricing
18. Installed web apps on iOS: https://www.magicbell.com/blog/pwa-ios-limitations-safari-support-complete-guide ; https://bugs.webkit.org/show_bug.cgi?id=319865
19. GBIF, names by language: https://discourse.gbif.org/t/language-and-the-species-api/2188 ; https://techdocs.gbif.org/en/openapi/
20. Cuttings and collections: Rootling https://apps.apple.com/app/id6758851487 ; Leafolio https://apps.apple.com/us/app/leafolio/id6764116802 ; Cheerful Plants https://apps.apple.com/us/app/cheerful-plants/id1592577372

Inside the project: the audit's twelve planners and its picture and plant-fact sources
(`G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/raw/07_research.md`); the July evidence on seventeen garden
apps (`PlantLibrary_Workspace/docs/EVIDENCE_garden-apps-13-products_2026-07-11.md`, not re-read here).
