# PlantLibrary — improvement proposal

Master audit of 2026-12-24. Read at superproject `eea2994` to `a434a43` and the suite commits named in each area
file. Everything said here has its place, effect, change, size and priority in `QUICK_WINS.md` and `areas/01` to
`07`; the order of work is `MASTER_RUNBOOK.md`. Section 6 says what was not read.

## 1. The short answer

The product's middle is sound: one data model, an offline desktop, generated clients, a careful phone, a driver that
finishes ninety steps in a day. It fails in four places, and they are the places a user or the operator touches:

1. **A click can reach the wrong plant, and data can be lost quietly.** 180 code findings, 13 of them P0, each read
   at its source line by the lead. On the desktop "Open plant" on Locations and in the Calendar opens a different
   plant; the toolbar's Edit and Delete can act on an unrelated one; an edit after a sync writes old values back;
   parallel picture downloads put one author's picture under another's name and licence; a backup taken while the
   app writes may not restore; the Server's pull can skip a change for good.
2. **An app about plants shows no plants.** The phone and the web have no plant picture anywhere, and their plant
   pages have no care facts. This is no bug: two earlier decisions keep pictures and care data on the desktop.
3. **The garden planner is a good base and a thin tool**: 30 fixed symbols, plants as nameless dots, a canvas of
   566 × 394 px on the web, nothing to print, and about 30 files in three repositories to add one symbol.
4. **The machine waits more than it works.** In the measured run, 72 % of session time was tools and waiting; one
   Docker stack was held 87 % of the time; every step ran its gate twice; four red gates were all flaky tests.
   Two thirds of the tracked bytes are screenshots; a skill edit is seven commits.

None of it needs a rewrite. It needs about forty repair steps, two decisions reversed, a faster driver, and then
the features in the order below.

## 2. What to do, best first

### 2.1 Repair what puts data or trust at risk (now; about 40 steps)

Seventeen plan lines are written out in `QUICK_WINS.md` and `areas/06_gui.md`; five are queued, three of them
already planned into batches. The ones that matter most:

| What the user gets | Where | Line |
|---|---|---|
| A click opens, edits and deletes the plant that was clicked | desktop | `PY1-P07`, first in its lane |
| Pictures keep their own author and licence; a pull never skips a change; backups restore; a restore is all or nothing; "Keep server" is seen by every open page | desktop | `PY1-P05` |
| A pull cannot lose a change; "rejected" changes nothing; two writers cannot both win; a deleted plant takes its tasks along | Server | `SV1-B19`, `-B20`, `-B21` (planned) |
| A failed refresh no longer empties good pages; nothing typed is lost; the web stops overwriting newer changes from phone and desktop | web | `WD1-B24`, `-B25` (planned), `WD1-P03` |
| An outline that crosses itself is refused everywhere; an arrow key moves the selected element; Delete respects a lock | planner | `PYGP1-P01`, `WGP1-P03` |
| Undo of a done task reaches the Server; a crash between a write and its sync entry loses nothing; "sign in again" is said | phone | `AN1-P02` |
| Provider keys leave the log; "no derivatives" is refused; care data belongs to the right species; a keyword is no safety fact | desktop | `PY1-P06` |
| Screens that cannot be read today: Add plant step 5, the plant page's tabs, Save that looks like Cancel; the window opens in 17 s with 600 plants | desktop | `PYDM1-P02` |
| The schemas describe what the Server really sends (today seven of seven payload types fail their own schema) | contracts | `SC1-P04` |

Six fault patterns repeat across the suites (`areas/05_code.md` section 3). The one worth a rule: **a stand-in hid
the fault** in each of the worst cases (a fake image service that could not collide, a seed photo of one pixel,
view tests that stub the shell). The project's rule "never fake the layer under test" is right and nothing checks
it; step `SUP-6` adds a guard.

### 2.2 Pictures everywhere (feature F1; first slice now)

The rule for every row that names a plant, in all three clients: **the user's chosen photo, else their newest,
else the species' reference picture, else a drawn placeholder; never a grey square.** In slices: the phone draws
what the Server has (`AN1-P03`, no contract change); the desktop uploads the user's photos (`PY1-P10`); then the
contract, the Server's copies and thumbnails, and the pictures on every list of phone and web.

Reference pictures come from Wikimedia Commons (the image Wikidata names for the species), iNaturalist and GBIF.
Stored unasked: only CC0, public domain, CC BY and CC BY-SA, each with author, licence and source, checked per
picture by our own parser (in live calls one source's licence filter let non-commercial pictures through). Copied
into the Server's store, not linked: then no phone talks to a third party and a picture cannot vanish.

### 2.3 A driver that works about twice as fast, without a watcher (steps `SUP-1` to `SUP-4`)

The driver is a large gain over the time before it (11 questions in 94 steps instead of 432 in 280) and stays.

| Change | Effect, measured or reckoned |
|---|---|
| One gate per step: the driver's; the session runs a quick gate | 17 of the 45 minutes of a PyApp step are its gate, run twice |
| A shared lock for clients that only read the stack | Dashboard and AndroidApp waited 6.3 h and 3.8 h for it in one day |
| A recommended answer is taken at once; a sign-off or a listen never blocks a lane | about 11 lane-hours in the run, one 7-hour stall |
| The emulator on the graphics card | measured here: 1.4 instead of 4.0 cores while scrolling, 20 instead of 42 ms a frame |
| A step that changed only package text gates light | three plan acts cost 26 minutes of tests that could not fail |
| Findings a session names are filed by the driver and planned when five have gathered | 100 findings of the last two days had no owner |
| One page `NOW.md`: what runs, what waits for you, what was decided in your name | today that is spread over six places |
| Safety: a hook refuses `rm -r` and `find -delete` outside scratch; a deleted empty file is seen; one git error no longer stops all lanes | one cleanup command already deleted 15,489 files |

Together a median step falls from about 25 to about 15 minutes and the lanes overlap more. No check is removed:
the complete gate still runs at every commit, the real tier where a row names it and every night.

### 2.4 Plant facts worth trusting (feature F2)

A plant page that answers on every device: sun, water, soil, hardiness, size, bloom and harvest months, edible or
poisonous, what to do this month; each fact with its source, a guess looking like a guess, and a correction by the
user winning from then on. First the faults (wrong species' data, dead providers), then sync of the facts, then the
pages on phone and web. One unusual slice: **a reviewed data file for the 300 most common garden plants of Central
Europe**, because no open source delivers months, spacing and years to maturity, and the planner's best features
need exactly those.

### 2.5 Garden planner 2 (feature F3; ten slices in four suites)

Compared with twelve planners (`areas/raw/07_research.md`): the drawing tools lack plant knowledge, the vegetable
planners lack drawing. A planner that knows the user's own plants, their sizes, months and places is the gap.

| Slice | What the user sees |
|---|---|
| A | nothing; afterwards an object is one entry and one drawing, a tool one module |
| B | a canvas that fills the window, tools with icons, a palette with pictures, names on plants, snapping, layers |
| C | about 150 objects in 15 categories, most with typed sizes (a fence repeats its panels, a tree has crown and trunk) |
| D | plants in rows, a grid or "fill this bed" with the species' spacing, a count, "too close" |
| E | print to scale, PDF, plant list, shopping list, parts list |
| F, G | trace over a photo or site plan; curved edges, align, group, dimension lines |
| H, I | the garden in five years and in July; sun and shade by date and hour |
| J, K | several plans per garden; on the phone a read-only map: "where is this plant?" |

A comes first and is planned by a Fable session: it sets the price of everything after it. After E the planner is
already clearly better than today. The faults of version 1 are repaired before any of it.

### 2.6 The phone in the garden, the web that does what its API can (F4, F5)

Phone, by what a gardener standing there needs: pictures, care needs, **edit a plant**, find it fast (scientific
name, place, later a QR label), the photo timeline with true dates, own tasks, Done and Snooze on the reminder,
one tap for a whole bed. Web: create and edit tasks, planting date, sun and soil of a place, work on several
plants, share the garden. For most of it the Server already has the routes.

### 2.7 The look (427 screenshots, taken by script from generated data)

The design migration gave three clients one calm look. What a user notices after a minute: no pictures; text cut,
crushed or stacked (57 findings with their picture in `screens/`); the plan gets the least room; pages read like
records; the same garden has 72 plants on three pages and 229 on two others. Five small changes to the shared
design contracts and three batches per client cover it. The capture scripts of this audit render every desktop and
web page in minutes without a screen, a stack or a lock; they move into the suites, and a reviewer agent judges
the sheets. A capture row is then machine minutes, not a model driving a window for an hour (ten such steps were a
third of the money).

### 2.8 One home for skills, one tree of folders, names that sort by date

- **Skills** (24 findings): the driver starts suite sessions with the superproject added, so 130 mirrored files and
  600 unused copies leave the suites, and a skill edit is one commit. Four stale passages that a headless session
  must break today are corrected in the same step.
- **Folders**: the same seven places in every repository: `NOW.md`, `docs/plans`, `docs/audits`, `docs/journal`,
  `docs/evidence`, `docs/guide`, `docs/archive`; `implementation/` holds live packages only. The superproject goes
  from 16 top-level entries to 11, the Workspace from 19 to 12. 706 documents get a new path, 499 of them into the
  archive, by `git mv`; nothing is deleted. Every tracked file has its line in `areas/03_dispositions.csv`.
- **Names**: `<YYYY-MM-DD>_<TYPE>_<topic>.md`. Today's checker forbids that form, and the checker comes from the
  shared Kit: so the Kit gets a release with a switch, then one script moves, renames and rewrites references in
  one stop of about three hours, each repository in one commit, after a rehearsal on clones.
- **Evidence**: 264 of 391 tracked megabytes are screenshots. From now on a capture set in git is one contact
  sheet, a manifest with hashes and the verdict; full pictures go to a store outside the repositories.

### 2.9 Does the project need its weight?

Six repositories: five are real boundaries; the Workspace and the superproject are two coordination repositories
where one would do (fold after the V1 release). The batch package earns its weight; the evidence did not; decision
files are written too often for choices that bind nothing later. Stage C is worth finishing, since every line is
close to done, but not *first*: the repairs and the faster gate make every remaining line cheaper and its proof
true. One row falls away (a bound Conductor instance that will never exist), one operator act falls away (the
copy of your real library), and your listen and sign-offs stop blocking lanes.

## 3. What is good and stays

The driver and its queue files. The batch package and the gate. Offline-first on the desktop with a source per
fact. The planner's one data model with 46 shared geometry cases and a recorded 2,000-plant run. On the web the
generated client, the sign-in flow and focus handling. On the phone encrypted tokens, one sync pass at a time, a
version guard on pull, reminders that survive a restart. The design tokens and page contracts as one source.

## 4. Order and cost

`MASTER_RUNBOOK.md` has nine superproject and Kit steps as complete prompts and 64 queue lines in six waves, each
checked with the driver's own parser. Startable at once: `SUP-1` (the driver is paused right now), `KIT-1`, and the
wave-0 lines. In days of machine time: repairs and the driver's safety today; skills and the single gate on day 1;
the unattended driver on day 2 while V2 opens; the folder move on day 4; planner 2 after that.

At the measured 5 USD and 25 minutes a step: repairs about 40 steps, the rest of V1 about 30, V2 without the
planner about 90, planner 2 about 100. So roughly 1,300 USD before the driver changes and noticeably less after
them. The spend is yours to cap; the runbook's waves are the natural places to stop.

## 5. Decisions taken in your name, and what stays yours

You said: choose the recommended option. These were chosen; the full list is `MASTER_RUNBOOK.md` section 3. The
ones that change behaviour, security or governance, with their reason, for your veto:

| Decision | Reason |
|---|---|
| Pictures and care facts leave the desktop (reverses `Q-C2-833` (a) and `D-V1-02` for them) | both were taken "for review" to finish V1 sooner; they are why two of three clients look empty |
| Reference pictures are copied to the Server, and only under four free licences unless you pick one by hand | no third party sees a phone; a later sale needs no clean-up |
| A correction by the user wins over every provider, on every device | otherwise the same wrong fact returns with each refresh |
| The planner's catalogue is versioned apart from the design version | 150 objects would otherwise mean a design release per batch of drawings |
| The phone stays strict about HTTPS; the household guide is corrected | the guide promises a plain-HTTP setup the app rightly refuses |
| Skill copies under `.agents` and `.github/skills` are removed | nothing in the project runs Copilot or Codex; the Kit's installer can write them again |
| The driver takes a recommended answer itself, except for data, money, publishing, volumes and sign-offs | answers arrived on the supervising session's hourly beat |
| "Re-enrich" says at the button when plant text goes to an AI service; a tick on "Water" records a watering | two open product questions that stood on no list |
| `PY-DM-RTL-09` is proved on a generated library; `PY-V1-DV-15` is closed | your real library stays untouched; nothing is bound on a Conductor instance |

**Yours alone**, none of which stops a lane (`MASTER_RUNBOOK.md` section 8): the listen with Narrator and two
sign-offs before the release; GitHub's CI settings; removing the scratch volumes of the restore drill; whether the
two database folders of July's validation run, tracked in the Workspace and opened by no session, held real data;
a deny list in your own settings for sessions you start by hand; a second place for the evidence store; a weather
service for frost warnings (it would be sent the garden's place); the budget.

## 6. What this audit did not do

- No complete test run and no gate was started (the machine is shared); recorded results were read, and single
  scripts confirmed findings. Nothing was run against PostgreSQL, the object store, Keycloak or a device, except
  one read-only emulator start to measure the graphics card.
- The phone was judged from the project's own 31 captures of 2026-12-23, not captured anew. Desktop pictures were
  rendered without a screen: colours deserve one look on a real one.
- Your own library, photos, browser and running programs were never opened. "Most plants have no care facts" is
  from code paths, not from a count.
- No other maker's planner was tried by hand; the comparison is from their public pages.
- Most documents were placed by where they lie and who cites them, not by reading them. Sixteen module notes, most
  journals and all evidence folders were not read.
- A subagent's finding is a claim: every P0 and about twenty further findings were read at the source by the lead (none was
  wrong, one number was corrected); the P2 and P3 were not.
- Nothing tracked was changed, nothing committed, no driver touched.
