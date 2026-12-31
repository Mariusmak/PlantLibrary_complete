# Area 7 — Features

Read at superproject `eea2994` (suites as in `QUICK_WINS.md`). Sources: the code reviews under `areas/raw/`
(`05_code_android.md` Parts A and B, `05_code_garden_planner.md` Notes Parts 1 to 4, `05_code_dashboard.md` `WD-07`,
`WD-08`, `WD-22`, `05_code_pyapp_core.md` Notes, `05_code_server_contracts.md`), the web research
`areas/raw/07_research.md` (twelve garden planners, picture sources and their terms, open plant data; read
2026-12-24), the garden planner proposal of 2026-10-14 in the Workspace, and the screenshots under `screens/`.
Not done: no planner of another maker was tried by hand; the operator's own library was not opened, so "most plants
have no care facts" is from the code paths, not from a count.

Each feature: what the user gets, what it needs in data and contracts, the slices in order, how it is proved, the
risk. Each slice is one plan line of `MASTER_RUNBOOK.md` (a session that calls `plan-batch`), named there by the
ids used here (`F1-S0`, `GP2-A`, …).

## 0. What the product lacks most, in order

| # | Feature | Who notices | Size | Why this place |
|---|---|---|---|---|
| F1 | **Pictures everywhere** | every user, every client, at first sight | S0 and S1: M; all: L | The app is about plants and shows none. The phone and the web have no plant picture at all; the desktop has them and keeps them to itself |
| F2 | **Plant facts worth trusting, on every device** | every user who opens a plant | L | The plant page's main content ("how much sun, how much water, is it poisonous") is empty on phone and web and partly wrong on the desktop |
| F3 | **Garden planner 2** | the operator named it; the planner is the product's own idea | XL, in ten slices | Today: 30 fixed symbols, plants as nameless dots, a 480 × 340 px canvas on the web, nothing to print |
| F4 | **The phone in the garden** | whoever stands in the garden | M per slice | The phone can log and photograph; it cannot correct a plant, find one by its species, or make a task |
| F5 | **The web does what its API can** | the web user | M per slice | Tasks cannot be created, planting date, sun and soil cannot be edited, though the Server has all of it |
| F6 | **A household can install it** | the operator, once | M | The setup guide describes a Dashboard setting that does not exist; the phone refuses the guide's plain-HTTP home setup |

F1 and F2 share one cause: decision `Q-C2-833` (a) ("for the operator's review") keeps pictures and care data on the
desktop, and `D-V1-02` puts image work on the Server after V1. Both were reasonable to finish V1 quickly; both are
the reason the two other clients look empty. **The lead's choice, as recommended: reverse both for user photos and
for species reference pictures with a clear licence; keep them for everything else.** It is product behaviour and
touches no user data, so it is taken here and listed for the operator in `PROPOSAL.md`.

---

## F1. Pictures everywhere

### Why no client but the desktop shows a picture (confirmed in four code reviews)

1. The desktop never uploads one: its sync hooks queue picture *metadata* that the Server rejects; the three upload
   methods of its client are called only by a test (`PlantLibrary_PyApp/app/services/server_api_client.py:138-186`).
2. The Server creates a picture row only for a phone upload and has no route for a species picture
   (`PlantLibrary_Server/app/api/routes/media.py:44,69`); `GET /plant-profiles` has picture fields that nothing fills.
3. The phone draws only files that are still on the phone (`MediaRepository.kt:66-71`): after 14 days, or on a new
   phone, grey squares.
4. The web draws pictures on one tab of one page, and that tab has nothing to show (`PlantDetailPage.tsx:461`); the
   API cannot list a plant's photos.
5. Signed addresses point at `localhost:9000` / `minio:9000`; the dev seed photo is a 1 × 1 pixel JPEG, so nobody saw
   the gap in a capture.
6. On the desktop itself a user's own photo is hidden by the licence filter (`QUICK_WINS.md` D-5), and parallel
   downloads overwrite each other (D-1).

### What the user gets

Every row that names a plant shows it: lists, Today, tasks, the Add-plant matches, the planner's palette and hover
card, the plant page with a large picture on top. The rule is the same in all three clients: **the user's chosen
photo, else their newest photo, else the species' reference picture, else a drawn placeholder by growth habit**
(never a grey square). A reference picture names its author and licence where it is shown large. Photos taken on
the phone appear on the desktop and the web, and the desktop's on the phone. Offline, what was seen once is still
there.

### Where reference pictures may come from (research Part B)

- **Auto-store only CC0, public domain, CC BY and CC BY-SA**, with title, author, author link, source page, licence id
  and licence link; skip everything unknown, non-commercial or "all rights reserved". Then a later sale needs no
  clean-up. A non-commercial picture stays possible when the user picks it by hand (flag "not for commercial use").
- Order of sources: the image Wikidata names for the species (`P18`, on Wikimedia Commons) for the lead picture;
  Commons categories for flower and leaf; iNaturalist taxon photos filtered by licence; GBIF media as the fallback.
  Pl@ntNet only after asking about storing. No stock sites.
- Two traps the researcher met in live calls: Commons can report one of several licences of a file, and GBIF's
  licence filter returned non-commercial media too. So the licence is checked per picture by our own parser
  (`QUICK_WINS.md` E-2), never trusted from a filter.
- Commons wants a real User-Agent and its standard thumbnail widths; the desktop today also sends the user's e-mail
  address to every provider (`PY-27`): use the app's own contact.
- Not confirmed on a primary page: that a resized copy is not an "adaptation" (it is the lead's reading of CC 4.0).
  Squares are made by letterboxing, not by cropping, for ND-licensed pictures a user picked by hand.

### Data and contracts

- SharedContracts `plant_image` (`sync-contracts/entities.yaml:450-475`): add `taken_at`, `caption`, `title`,
  `author`, `author_url`, `source_page_url`, `license_id`, `license_url`, `kind` (own photo / reference), `organ`
  (whole, flower, leaf, fruit, bark), `is_preview`; pull payloads carry `created_at`/`updated_at` (photos get the date
  of the shot, not of the sync: `AN-09`).
- Server: species pictures are **copied into the object store** (decision of the lead: copying, not linking; the
  Server then controls size, licence text and availability, and no phone talks to a third party). Thumbnails in three
  standard widths are made by the Server worker. Routes: list a plant's photos, attach a reference picture to a
  profile, download for a profile shared with the garden, delete. Signed addresses use the public base address
  (`SV-10`).
- Desktop: an upload queue for user photos and for the chosen reference pictures; files named by id (D-1).
- Phone: Room version 4, a query by profile, the one rule above in `MediaRepository`.
- Web: one `PlantPicture` component (fixed box, lazy, placeholder, credit when large).

### Slices

| Slice | What | Where | Size | Needs |
|---|---|---|---|---|
| `F1-S0` | The phone draws the photos the Server has; disk cache offline | AndroidApp | M | nothing (`QUICK_WINS.md` H-8, plan line `AN1-P03`) |
| `F1-S1` | The desktop uploads the user's photos (own photos only) | PyApp | M | D-1, D-5; no contract change |
| `F1-S2` | Contract: the `plant_image` fields, list and profile routes | SharedContracts | S | E-2 (licence parser), decision reversing `D-V1-02` |
| `F1-S3` | Server: species pictures on create and on enrichment, copies, thumbnails, routes | Server | L | S2 |
| `F1-S4` | Desktop: chosen reference pictures go up with their licence | PyApp | M | S2, E-2 |
| `F1-S5` | Phone: the rule, Room 4, pictures on list, Today, Tasks, Add, plant page with credit | AndroidApp | M | S3 |
| `F1-S6` | Web: `PlantPicture` on Plants (table and cards), garden plant, species page, Add plant, planner palette; "Your photos" with upload and choosing the preview | Dashboard | L | S3 |
| `F1-S7` | The seed has real pictures (six CC0 photos shipped as fixtures with their credit), so every capture shows them | Server, all | S | S2 |

Proof: per slice a stack test over the real Server and object store with a real JPEG; on the emulator: reinstall,
sign in, sync, the picture is there, airplane mode, still there; a licence table test; a capture of each list with
pictures in light and dark. Risk: storage growth (thumbnails only on the phone; originals on request), licences
(parser first), the 1 × 1 seed hiding faults again (S7).

---

## F2. Plant facts worth trusting, on every device

### State

- The desktop holds structured care facts with a source per field (`profile_source`); that base is good. What is
  derived from it is not: the first search hit of a provider is taken without comparing names (another species'
  data), the weakest source's record replaces the best, keywords become safety facts ("non-toxic" → "not edible"),
  "unknown" counts as known, one confirmed field marks the whole profile verified, a failed lookup is cached as "no
  data" for 60 days, OpenFarm is gone, seven Wikidata property ids are wrong (`QUICK_WINS.md` group E; `PY-17` to
  `PY-20`).
- The Server creates every profile with `UNKNOWN` care fields and nothing fills them (`SV-03`, `AN-06`); the desktop
  does not push its facts (`Q-C2-833`).
- The phone's plant page says "No care facts for this species yet." for every plant; the web's species page hides
  toxicity, edibility, height, spread, hardiness and the monthly care schedule even if they were there (`WD-08`).
- Open sources (research Part C): no open source gives reliable bloom, sowing and harvest months for European garden
  plants. Permapeople (CC BY-SA, key) is closest to the wanted fields; Plants For A Future is the richest but
  non-commercial; GBIF and Wikidata give names and ids only. The ASPCA list may not be stored.

### What the user gets

A plant page that answers, on every device: sun, water, soil, hardiness, height and spread, bloom and harvest
months, edible or poisonous (for people and for pets, each with its source), what to do this month. Each fact says
where it comes from and whether somebody confirmed it; a guessed value looks guessed. A profile shows how complete
it is, and "missing data" lists what is really missing. The user can correct a fact on any device, and the
correction wins over every provider from then on.

### Slices

| Slice | What | Where | Size |
|---|---|---|---|
| `F2-S0` | The faults of `QUICK_WINS.md` group E (names compared, licences, dead providers, no safety fact from a keyword) | PyApp | M (two batches, plan line `PY1-P06`) |
| `F2-S1` | Quality that tells the truth: "unknown" is missing; "verified" per field; plausibility limits; newest record per provider; refresh bypasses the cache (`PY-17`, `PY-19`, `PY-20`) | PyApp | M |
| `F2-S2` | Contract and Server: care facts on a profile are writable and synced with their source and "confirmed" flag; the desktop pushes them; a correction on any device is a change like any other (reverses `Q-C2-833` (a) for care data) | SharedContracts, Server, PyApp | L |
| `F2-S3` | The phone and the web show them: growth, safety, the twelve-month care strip; a group is hidden when empty; "correct this" on the page | AndroidApp, Dashboard | M each |
| `F2-S4` | A curated base for the 300 most common garden plants of Central Europe: bloom, sowing, harvest months, spacing, years to mature size, toxicity for people (the German federal list) — one reviewed data file in SharedContracts, used as the first source | SharedContracts, PyApp, Server | L (data work; a Fable session drafts from sources that may be stored, a second checks a sample of 30 against two references each) |
| `F2-S5` | Permapeople as a provider (key in Settings), Trefle read at the right level, recorded real responses as fixtures, a small live contract check in the nightly | PyApp | M |

`F2-S4` is the unusual one: the planner's spacing, growth and season views (F3) and the phone's "what to do this
month" all need months and sizes that no open source delivers. A reviewed file of 300 plants is a week of sessions
and makes the product useful for the common case; providers then fill the rare plants.

Proof: provider tests on recorded real responses; a table test for the merge rule; the stack test "correct on the
phone, see on the desktop with its source". Risk: the licence of imported texts (store facts, not sentences; keep
the source id), share-alike of Permapeople data (kept as a separate source layer that can be dropped).

---

## F3. Garden planner 2

### Where version 1 stands (reviewer's capability matrix, `05_code_garden_planner.md` Part 1)

Good and worth keeping: one data model for desktop and web, each gesture saved, undo, offline editing on the
desktop, 46 shared geometry cases, recorded 2,000 plants at 25 to 28 ms a frame. Missing, in the user's words:

- **Few objects, none of them clever.** 30 symbols, 12 surfaces, 6 line kinds. A symbol is one drawing that
  stretches: a 6 m greenhouse has the same panes, only wider; a path has one width; line width and kinds cannot be
  changed after drawing.
- **Plants are nameless dots** on both clients; no rows, no spacing, no count, no growth.
- **The canvas is small.** On the web 566 × 394 px in a 1440 × 900 window (484 × 337 in edit mode), with empty
  space below it; on the desktop the side panels cut their own texts. Tools are words.
- **Nothing in and nothing out.** No background picture to trace, no print, no PDF, no list.
- **No garden knowledge on the plan.** No sun and shade, no season, no "what is due here".
- **Adding one symbol costs about 30 files in three repositories**, because the same facts are typed in three
  places and a count of 30 is fixed in two tests.

What good planners offer (research Part A, twelve tools): free and curved shapes with typed sizes; tracing over a
photo at true scale; true-size plants with automatic spacing and count; a month and season view; mature size and
growth over the years; sun and shade by date and hour; a sowing calendar from the plan; companion and rotation
warnings; printing to scale with plant and parts lists; the same plan on the phone. No single tool has all of them;
the design tools lack the plant knowledge and the vegetable planners lack the drawing. **A planner that knows the
user's own plants, their sizes, months and places is the gap this product can fill.**

### What the user gets in version 2

1. **A canvas that fills the window.** Side panels fold away; full screen; tools with icon, name and key; the palette
   shows drawings at first sight, with search (also by other names), favourites and "used lately"; "place several".
2. **About 150 objects in 15 categories** (the proposed list with default sizes is in `07_research.md` A.4: trees and
   shrubs by shape 15, hedges 6, beds and raised beds 10, lawn and planting patches 13, paths and paving 12, walls,
   fences and gates 11, buildings 11, greenhouse and crop cover 10, water and irrigation 13, compost and utilities 9,
   furniture and play 13, pots 8, lighting and power 6, supports 8, wildlife 9). Most are **parametric**: the user
   types length, width, height; a fence repeats its panels, a raised bed keeps its frame, a tree has crown and trunk.
3. **Any shape, exactly.** Curved edges; typed sizes; line width, kind, text and height can be changed afterwards;
   snapping edge to edge with guides and distance chips; align, distribute, group; dimension lines that stay.
4. **Plants at their true size, with names.** A names layer with leader lines; rows, a grid or "fill this bed" with
   the species' spacing, and the count; a warning when two plants are too close; "make this drawn tree a plant".
5. **The garden in time.** A year slider: each plant at its size in that year, from planting date and years to
   maturity. A month slider: what blooms (in its colour), what is harvested, which bed is free. Bed history for
   crop rotation.
6. **Sun and shade.** For a date and hour, or as "hours of sun in June" per spot, from the heights of trees,
   buildings, fences and hedges, the plan's north and the garden's latitude. A plant that needs full sun in a spot
   with three hours is marked.
7. **Trace your garden.** A photo, a site plan or a screenshot of a map as the background: set two points and their
   distance, fade it, lock it.
8. **Take it outside.** Print to a scale on A4 or A3 with legend, north arrow and scale bar; PDF, PNG, SVG; plant
   list (species, amount, bed), shopping list (what is planned and not yet planted), parts list (fence metres, paving
   square metres, soil litres of a raised bed) as CSV.
9. **More than one plan per garden**: "as it is" and "spring 2027"; copy a plan; an example garden to start from.
10. **On the phone: where is this plant?** A read-only map: tap a bed, see its plants, log care for all of them;
    from a plant, "show on the plan". (The October decision left the phone out of the planner; a read-only map
    contradicts nothing written in `page-contracts/android/EXCLUSIONS.md`. Editing stays on desktop and web.)

### Data and contracts

- **One catalogue source.** `sync-contracts/plan_elements.json` holds per object: id, name, other names, category,
  default, smallest and largest size, ratio lock, layer, **scaling mode** (`stretch` as today, `tile` along the
  length, `nine-slice` for frames and corners, `radial` for crown and trunk), optional properties (height,
  material, volume). The manifest, the gallery fixture and the element sheet are generated from it; tests check
  rules, never a count. Surface and line kinds become catalogue entries instead of enums in four places.
- **The catalogue ships as its own versioned bundle**, apart from the design version, copied into each client by
  one command and into the packaged desktop app (`GP-17`). Decision of the lead, as recommended: yes; the drawings
  still pass the design gallery check. It changes design governance, so it is listed for the operator.
- `plan_shape`: `props` (JSON: height, material, text size …), curved vertices (a flag per point; area and hit
  tests on the flattened curve), `group_id`, a `dimension` kind.
- `garden_plan`: several per garden (the unique index goes; one is primary), background picture with scale, offset,
  rotation and opacity. Garden: latitude (typed by the user; nothing is sent to a third party).
- Plant: `removed_on` for bed history; the profile gives mature spread and height, years to maturity, months (F2).
- **Shared rules as vectors** in SharedContracts, run by both clients and the Server: resize of a rotated shape,
  overlap, re-homing, the Server's limits, spacing fill, sun position and shadow outline. Today nine rules are
  written twice with no shared case.
- **A tool registry in both clients** (`GP-30`): one module per tool (press, move, release, preview, finish,
  options). Today a new tool touches about ten files in two 2,000-line classes.

### Slices, in order

A new package `Garden_Planner_V2` in SharedContracts, Server, PyApp and Dashboard (prefixes `SCGP2`, `SVGP2`,
`PYGP2`, `WGP2`, added to each suite's `scripts/gate.toml` `[records]` by the first plan act; the driver's parser
reads the prefixes from there). The faults of version 1 (`QUICK_WINS.md` group F) come first and stay in
`Garden_Planner_V1`.

| Slice | What the user sees afterwards | Suites | Size | Risk |
|---|---|---|---|---|
| `GP2-A` | nothing new; adding an object is one entry and one drawing, a tool one module | SC, SV, PY, WD | L | H: touches every planner file; the 46 shared cases and the recorded walkthroughs are the net |
| `GP2-B` | the canvas-first GUI: full-window canvas, icons, palette with pictures, names on plants, inspector fields for everything drawn, edge snapping, layers with lock, the list that does not cut its names (`GP-11` to `GP-15`, `GP-19`, `GP-20`, `GP-26`, `GP-28`) | PY, WD, SC (page contracts) | L | M |
| `GP2-C` | the 150 objects, parametric | SC (drawings, catalogue), PY, WD (the four scaling modes) | L | M: drawing quality; each batch of 20 drawings is reviewed on a rendered sheet by a GUI reviewer agent before it lands |
| `GP2-D` | rows, grid, fill with spacing, count, "too close" | PY, WD, SC (vectors) | M | M |
| `GP2-E` | plant list, shopping list, parts list, print to scale, PDF, PNG, SVG, CSV | PY, WD | M | L |
| `GP2-F` | background picture with calibration | SC, SV, PY, WD | M | M: media for a plan |
| `GP2-G` | curved edges, align, distribute, group, dimension lines | SC, SV, PY, WD | M | M |
| `GP2-H` | year slider and month slider | PY, WD; needs `F2-S4` for months and years | M | M: only as good as the data |
| `GP2-I` | sun and shade | SC (vectors), PY, WD | M | M: the sun formula is checked against published tables for three latitudes |
| `GP2-J` | several plans, copy, example garden | SC, SV, PY, WD | M | M: sync of a second plan |
| `GP2-K` | the phone's read-only map | AndroidApp (two tables, four columns, a Compose canvas) | L | M |

`GP2-A` and `GP2-B` come first and in that order: A decides the price of everything after it, B is what the user
sees every minute. C and D can run beside each other (C is mostly SharedContracts, D the clients); E is cheap and
loved. After E the planner is already clearly better than version 1; F to K are each a visible step.

Proof: every slice has shared vectors where a rule exists; an offscreen test over the real view and a temp library
on the desktop; component tests and one live spec on the web; **a capture set of the planner in light and dark at
three window sizes, judged by a reviewer agent against the page contract before the batch closes** (the device and
capture scripts of `areas/04_harness.md`); the recorded performance run at 2,000 plants repeated after A and after
C. Risk overall: the planner is the largest code area with the most doubled logic; without `GP2-A` every later
slice pays twice.

---

## F4. The phone in the garden

The phone is the device in the hand when something happens. Ranked by what a gardener standing there needs
(`05_code_android.md` Part B, re-ranked by the lead):

| # | Feature | Exists | Missing | Size | Slice |
|---|---|---|---|---|---|
| 1 | Pictures everywhere | upload, signed addresses, Coil | F1 | M, L | `F1-S0`, `F1-S5` |
| 2 | Care needs on the plant page | columns, page section | F2 | M | `F2-S3` |
| 3 | **Edit a plant**: status, place, name, health, delete with undo | push accepts update and delete | repository methods, an edit sheet (`AN-10`) | M | `F4-S1` |
| 4 | **Find a plant fast**: scientific name and place in the search (H-5); then a QR or NFC label: the desktop prints labels, the phone opens `plantlibrary://plant/{id}` | names in Room | search fields; label print; deep link | S, M | H-5, `F4-S2` |
| 5 | **Photo timeline**: pick from the gallery (H-5), true dates, side-by-side "then and now" | timeline tab, upload | `taken_at` (F1-S2), compare view | S + M | `F4-S3` |
| 6 | **Own tasks**: "feed this in 14 days", repeat | REST create, generated client | push takes no task create: contract; a sheet | M | `F4-S4` (with the web's tasks, `F5-S1`) |
| 7 | **Done and Snooze on the reminder itself**; a reminder inside quiet hours moves to their end instead of vanishing (`AN-16`) | notifications, repository methods | two actions | S | `F4-S5` |
| 8 | **One tap for many plants**: "watered the whole bed"; all 18 event types; harvest with an amount | events, place tree | multi-select or "all in this place"; harvest amount in the contract | M | `F4-S6` |
| 9 | **Where is this plant**: read-only plan | plan endpoints | `GP2-K` | L | `GP2-K` |
| 10 | Frost and heat warning on Today | reminder worker | a garden place, a weather source: sends a place to a third party, so the operator decides | M | not planned; listed for the operator |

Also needed before any of it is trusted: the sync faults of `QUICK_WINS.md` H-1 to H-4, and "a household server on
plain HTTP at home cannot be used from the phone" (`AN-07`, with F6). Considered and placed lower: identification
from a photo (nothing exists, needs a provider and a decision; today's "Identify" button only asks the sources
about a name, so its label misleads), voice notes (the keyboard's dictation works in the note field), sharing a
plant (S, system share sheet).

---

## F5. The web does what its API can

From `WD-22` (the API column was read in the schemas): the web can complete a task and cannot make one; it neither
shows nor asks for the planting date; a location's parent, sun and soil cannot be edited although all four fields
are in the API (the contract's "product gaps" `P-6` and `P-3` are out of date).

| Slice | What | Size | Needs |
|---|---|---|---|
| `F5-S1` | Tasks: create, edit, delete, a list with filters, move by dragging in the calendar with a keyboard way | M | contract texts only |
| `F5-S2` | Facts the API already has: planting date, location parent, sun, soil, tags on a plant, a one-click favourite | M | contract texts only |
| `F5-S3` | Work on several plants: move, status, "watered"; CSV export of the loaded lists; a print style | M | none |
| `F5-S4` | The species page shows growth and safety and the care months (`WD-08`) | M | `F2-S2` |
| `F5-S5` | Share the garden: members in Settings (`SV-08`) | M each | Server first |
| `F5-S6` | Phone width: sidebar as a drawer, tables as cards (nothing is designed below 640 px today) | L | a design decision; after the release |

The four "nothing typed is lost" orders of `QUICK_WINS.md` (G-8 to G-11) come before any of these.

---

## F6. A household can install it

- The household setup has no way to serve the Dashboard; the guide names an "API base" setting that does not exist
  (`WD-10`). Change: the household Caddy serves `dist/` on the API's host, with a content security policy.
- Deploy defaults: metrics public, dev secrets as defaults, the prod compose (`QUICK_WINS.md` B-8, queued as
  `SV1-B20`).
- The phone refuses plain HTTP at home, which the guide offers (`AN-07`). The lead's choice, as recommended: the app
  stays strict; the guide says so and describes the way to a trusted certificate at home (the household Caddy with a
  local certificate authority, or a public name). Security: listed for the operator.
- The signed release APK was never installed on a device (`U-AN-08`); the desktop release rows' validations are not
  commands (`U-PY-34`); `PySide6>=6.8` lets the release take the version that crashed (`U-PY-33`).

One slice `F6-S1` per suite inside the existing release chain (`PY1-B05`, `SY1-B04`, `SY1-B07`, `SY1-B05`): the
release is the proof.

---

## 7. Do six suites need their weight of process?

Measured at the commits above (tracked files only):

| | files | bytes |
|---|---|---|
| Evidence (screenshots, dumps, records under `validation/`, `evidence/`, `current_state/`) | 3,904 | 264 MB |
| Installed design canon copies (`design/` in four repositories) | 1,096 | 56 MB |
| Agent files (`.claude`, `.codex`, `.agents`, `.github`: most are copies) | 1,365 | 25 MB |
| Documents outside packages | 633 | 15 MB |
| Package text (plans, decisions, journals, state) | 970 | 11 MB |
| **Product source, tests, scripts, build files** | 1,495 | **16 MB** |

Two thirds of what is tracked is evidence; one twenty-fifth is the product. 3,201 Markdown files are tracked; the
PyApp's design migration alone has 128 decision files. The run of the last two days added 492 USD of sessions for
92 steps; 28 % of the session time was model time, the rest waiting for gates, locks and devices (`areas/01_process.md`).

Verdict of the lead:

- **Six repositories: keep five, fold one.** Server, SharedContracts and the three clients are real boundaries (own
  language, own release, the contract between them). The Workspace owns no product code and the superproject owns no
  product code: two coordination repositories are one too many, and every cross-suite decision already asks "which
  of the two?". Fold the Workspace into the superproject (`git subtree add`, history kept) **after the V1 release**,
  not now: its package is in the release chain. P2, M.
- **The batch package is worth its weight; the evidence is not.** Since 2026-12-22 the gate's record replaces an
  evidence file for what a machine checks. Screenshots still land in git at 30 to 60 PNG per capture row. From now
  on: a capture set is one contact sheet (JPEG, about 200 KB) and a manifest with hashes in git; the full-size PNGs
  go to an evidence store outside the repositories (`G:\Programmierung\_evidence\PlantLibrary\<suite>\<row>\`,
  kept, not reclaimable scratch). Growth falls by about 95 %. What is tracked today stays (history). P1, M
  (`areas/03_folders.md`, `FO-05`).
- **Decisions: fewer files, same record.** A choice taken "for review" inside a row's scope goes into the batch's
  journal file as today; a decision *file* is for what binds later work. The design-migration packages wrote a file
  per choice. No clean-up of the old ones; the skill text says it once (`areas/02_skills.md`).
- **One gate run per step, a shared stack lock, the emulator on the graphics card** (`areas/01_process.md` PR-01,
  PR-02; `areas/04_harness.md` HA-GPU) take more weight off than any document rule.

---

## 8. What lies open in stage C and what it is worth

Stage C of the continuation runbook is "hand back to validated batch work": finish V1 in every suite and release
it. Open queue lines at `eea2994` and the lead's verdict (the full table with each line's fate is
`MASTER_RUNBOOK.md` section 2):

| What | Lines | Worth it? |
|---|---|---|
| The desktop's reference-data link | `PY1-B28` (running), `SV1-B00` | yes; needed by F1 and F2 whichever way the decision goes |
| The Server's sync write path and deletes | `SV1-B19`, `SV1-B20` (planned from this audit) | yes, first: a P0 (the pull cursor can skip a change for good) |
| The desktop's remaining V1 rows | `PY1-B08`, `-B11`, `-B03`, `-B09`, `-B12`, `-B01`, `-B02` | yes; small, most need no lock |
| The desktop's walkthroughs and captures | `PY1-B00`, `PY1-B10`, `PYDM1-B57` to `-B59`, `PYDM1-B29` | yes, but **after** the repairs of `QUICK_WINS.md` D, E and the look-and-keyboard batch: a capture of a screen that is about to change proves nothing. `PYDM1-P01` (one gathering batch instead of nine re-runs) stays and comes earlier |
| Operator lines | `PYDM1-O01` (a copy of the real library for one row), `PY1-O01` (listen with Narrator), the sign-off in `WDM1-B36` and `ADM1-B23.2` | `PYDM1-O01` falls away: the row is proved with a generated library of the same size, and the operator's real library stays untouched. The listen and the sign-offs stay the operator's, but stop blocking: the lines after them no longer require them |
| A bound Conductor instance | `PY-V1-DV-15` (left open in three batches) | no: nothing is bound and nothing will be; close the row by a decision |
| The phone's last design rows | `ADM1-B23.2`, `ADM1-B46` | yes, after the flaky tests and the graphics-card change (`QUICK_WINS.md` H-6, H-7) |
| The web's last rows | `WD1-B05.2`, `WDM1-B36` | yes, after `QUICK_WINS.md` G-1 to G-4, which change what the sign-off looks at |
| The release chain | `PY1-B05`, `PY1-B10.3`, `AN1-B10`, `SY1-B04`, `SY1-B07`, `SY1-B05` | yes: this is V1. `SY1-B04` needs all four locks for one long walkthrough; split it into a scripted part per client and one short joint smoke |

The honest sum: stage C as queued is about 30 lines and, at the measured 25 minutes and 5 USD a step, a day and a
half of lane time for the PyApp, which sets the end date. It is worth finishing because every line is close to
done. It is not worth finishing *first*: the P0 repairs and the gate changes are cheaper and make every remaining
line faster and its proof true.
