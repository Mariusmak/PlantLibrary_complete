# DESIGN — the operator's order of 2026-12-24 for PlantLibrary

Session FEAT-PL-ORDER. A design, nothing built. Headless sessions plan and build it from `QUEUE_LINES.md`.

- Read at superproject `db69410`. Working trees: PyApp `1f47bad`, Server `fae6bbf`, SharedContracts `3cf15ea`
  (with the uncommitted package of `SC1-P05`), Dashboard `45e3051` (with the open work of `WGP1-B14`), AndroidApp
  `e5e71ca`, Workspace `4d63c08`.
- Paths are relative to `G:/Programmierung/PlantLibrary/`. `Srv/` = `PlantLibrary_Server/`, `Py/` = `PlantLibrary_PyApp/`,
  `Web/` = `PlantLibrary_Dashboard/`, `And/` = `PlantLibrary_AndroidApp/`, `SC/` = `PlantLibrary_SharedContracts/`.
- The inventories behind the file:line facts are in `raw/`. A fact marked "(inv.)" comes from an inventory and was not
  read again by this session; every other fact was read at the source by this session.
- ◆ marks a choice that changes product behaviour, security, privacy or a contract. Each is in `DECISIONS.md` (`R-23` on).
- Sizes: S = one batch of up to 4 rows, M = one batch of 5 to 8 rows, L = two to three batches.
- "The audit" is `G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md`. "The runbook" is
  `docs/plans/2026-12-24_PROMPTS_master-runbook.md`.
- The administrator's pages and routes belong to session ADMIN-LEAD (`../PL-admin/`). This file names what it needs
  from that design and plans none of it.

## Contents

- [Rules that hold for every point](#rules-that-hold-for-every-point)
- [Point 1: planner parity](#point-1-planner-parity)
- [Point 2: own objects](#point-2-own-objects)
- [Point 3: align](#point-3-align)
- [Point 4: a new plant on the phone](#point-4-a-new-plant-on-the-phone)
- [Point 5: scan a label](#point-5-scan-a-label)
- [Point 6: NFC and QR](#point-6-nfc-and-qr)
- [Point 7: harvest](#point-7-harvest)
- [Point 8: several gardens](#point-8-several-gardens)
- [Point 9: accounts](#point-9-accounts)
- [What must be added to SC1-P05 and SCGP1-P01](#what-must-be-added-to-sc1-p05-and-scgp1-p01)
- [The slices in order of use](#the-slices-in-order-of-use)

## Rules that hold for every point

These come from the package `SC1-P05` is writing (`SC/implementation/System_V2_Implementation/`, decisions
`D-2026-12-24-85` to `-87`) and from the runbook. No slice below breaks one.

1. **Additive only.** A client of tag `v1-final` keeps working against every later Server. No field is removed or
   renamed. No word is added to an enum a 1.x client reads: the desktop drops a whole change whose enum word it does
   not know. A new kind of thing is a new field or a new entity, never a new word in an old enum.
2. **Announced, then served.** A new field or entity is announced in the contract one minor version before the Server
   serves it (`fields_announced`, `x-announced`). The contract is `1.10.1` today; `SC2-B01` makes `1.11.0`,
   `SC2-B02` `1.12.0`.
3. **Every batch leaves its suite releasable.** A slice that needs the Server ships its client part behind the
   Server's answer, not behind a hidden switch.
4. **Proof follows the skill `real-stack-testing`.** Only process boundaries are replaced: the camera's frame source,
   the NFC radio, the clock, third-party HTTP. The Server, its database, Keycloak, the sync, each client's storage
   and its pages run for real.
5. **Nothing here needs a paid service, a public release, or the operator's own photos or library.** Test pictures
   are drawn by the tests.

## Point 1: planner parity

The matrix is `PARITY.md` (109 rows, each with file:line on both sides). This section holds the conclusions.

### 1.1 What exists

- Both planners have the same seven tools with the same keys (`Py/app/gui/garden_plan/tools.py:104-117`,
  `Web/src/pages/garden-plan/tools/machine.ts:39-48`), the same catalogue of 30 objects, 12 surfaces and 6 line
  kinds, the same undo, copy, lock, snap to grid and to corners, the same fallback for an unknown object.
- **57 of 109 rows are the same.** The web alone is behind in 14, the desktop alone in 15, both lack 22.
- The web saves each gesture to the Server as one batch with operation ids `Web/src/api/gardenPlan.ts:104`. Steps
  that could not be sent wait in memory and are lost on a reload (`P/data/planStore.ts:104`, inv.). On a conflict
  the user's step is dropped with a toast (`P/commands/useCommands.ts:152`, inv.).
- The desktop works on its local database and syncs by hand; it has a conflict dialog.
- **Planned already:** planner 2 of the audit, slices `GP2-A` to `GP2-J`. `GP2-A` (one catalogue, a tool registry on
  each client) is planned by `SCGP1-P01` (queued), `PYGP1-P02` and `WGP1-P04`. The open V1 lines `PYGP1-P01`
  (five desktop faults) and `WGP1-B14` (running) close six rows of the matrix.

### 1.2 What the user gets

The web planner does what the desktop planner does, in the browser: same tools, same handles, same keys, the same
commands. A reload or a short loss of the connection loses nothing. A conflict shows both versions. The desktop gets
what only the web has today (read-only for a viewer, north by angle, editable labels, the fuller area form).

### 1.3 Design

- **`PP-1`, the web's small gaps** (matrix rows marked `PP-1`): resize handles on polygons and lines, rotate a
  polygon, delete a location from the plan, "Mark planted" in the inspector, the order keys Ctrl+] and Ctrl+[, grid
  step at set-up, the desktop's rubber-band rule (fully inside, hidden layers skipped), nudge without focus, Delete
  on a vertex, re-read the plan when the window gets the focus and nothing waits.
- **`PP-2`, the web keeps its steps** ◆:
  - Every step that is not confirmed by the Server is written to the browser's own database (IndexedDB), keyed by
    account, garden and plan, with its operation ids.
  - Edit mode no longer ends when the connection drops. A banner says "3 changes wait for the connection". On
    return, or after a reload, the steps are sent in order with the same ids, so a step that did arrive is not
    applied twice: the Server's batch route answers a repeated operation id with the stored result
    `Srv/app/api/routes/plans.py:353-363`.
  - A conflict opens a panel: mine, theirs, "keep mine" (sent again on the new version) or "take theirs".
  - Steps older than 7 days are offered for discarding, never sent silently. Signing out with waiting steps asks.
  - **Not built:** opening the planner with no connection at all (a service worker, the whole plan and catalogue
    in the browser). It doubles the web client's storage and sync for a case the desktop covers. ◆ (`R-24`)
- **`PP-3`, the desktop's gaps:** read-only for a viewer, north by typed angle, a label's text editable and drawn at
  its size and rotation, measure over several points, a diameter handle on a plant, a new plant straight from the
  plant library, the area form with description, sun, soil and pH, plan settings as an undoable step.
- **`PP-4`, both:** select all, cut, pan with Space or the middle button, pinch on the web, edit the outline later.
- **Which V2 slices already bring parity:** `GP2-A` (one catalogue for both, row "Catalogue source"), `GP2-B`
  (context menu, names on plants, inspector fields, layers, pointer coordinates, panels that fold away), `GP2-E`
  (export, print), `GP2-G` (group, dimension lines), `GP2-J` (several plans). They stay as planned, less what
  point 3 takes out.
- No contract and no Server change in `PP-1` to `PP-4`.

### 1.4 Edge cases

- Two tabs edit the same plan: each has its own waiting steps; the second to send meets a conflict and sees the panel.
- The plan was deleted while steps waited: the steps are shown as "this plan is gone" and can only be discarded.
- The role fell to viewer while steps waited: the Server refuses them; they are shown and discarded by the user.
- Another account signs in on the same browser: it never sees the first account's waiting steps (the key holds the subject).

### 1.5 Proof

- `PP-1`, `PP-3`, `PP-4`: the planner's shared cases (the 46 vectors both clients run today) get a case for each new
  gesture; a browser test and an offscreen desktop test drive the real page against the real Server.
- `PP-2`: a browser test against the seeded stack: draw, cut the connection at the network layer of the browser
  context, draw more, reload, restore the connection, read the plan from the Server: every step is there once.
  A second browser context makes the conflict.

### 1.6 Risk and slices

Risk M. `PP-2` touches the save path and is the only one with a way to lose or double work; its proof is the test above.

| Slice | Suite | Size | Starts |
|---|---|---|---|
| `PP-2` | Dashboard, `Garden_Planner_V2` | M | when `WGP1-P04` has made the package; beside `GP2-A` |
| `PP-1` | Dashboard, `Garden_Planner_V2` | M | after `GP2-A` on the web |
| `PP-3` | PyApp, `Garden_Planner_V2` | M | after `GP2-A` on the desktop |
| `PP-4` | both | S each | with `PP-1` and `PP-3` |

## Point 2: own objects

### 2.1 What exists

- An object on the plan is a `plan_shape` of kind `symbol` with a `symbol_id` `Srv/app/db/models/plan.py:64-108`.
  The Server checks only the id's form, `[a-z0-9]+(-[a-z0-9]+)*`, at most 120 characters
  `Srv/app/sync/plan_validation.py:39-66`. It does not know the catalogue.
- The catalogue is a file of the contract bundle: `SC/sync-contracts/plan_elements.json`, 30 objects with id, name,
  category, default size, and the rule "a client draws `fallback` for an id it does not know".
- Both clients do that and keep the id: desktop `Py/app/gui/garden_plan/symbols.py:59` (inv.), web
  `Web/src/pages/garden-plan/data/catalogue.ts:103` (inv.).
- The 31 shipped drawings are SVG files on a 100 × 100 box, made of `rect`, `path`, `circle`, `ellipse` only, every
  paint one of eleven named roles (`SC/design/decisions/DECISION_RECORD_2026-10-14.md:451-455`, inv.).
- The desktop has no SVG import and no check of a foreign SVG; its picture store knows plants and profiles only and
  turns every picture into a JPEG without transparency (`Py/app/services/image_service.py:457-504`, inv.).
- The Server's media routes take a plant's photo only `Srv/app/api/routes/media.py:55-96`.
- **An older client skips an entity it does not know:** desktop `Py/app/services/sync_service.py:1502-1505`, phone
  `And/core/sync/src/main/java/com/plantlibrary/android/core/sync/PullRunner.kt:250-252`.
- **Planned already:** `SCGP1-P01` makes the catalogue one versioned bundle (decision `R-8`); `GP2-C` brings 150
  shipped objects. Nothing plans objects made by the user.

### 2.2 What the user gets

On the desktop: draw something with the planner's own tools, select it, "Save as object…", give it a name, a
category and a size. It is in the palette under "My objects". It syncs. On the web it is in the palette too and can
be placed. Everybody who sees the plan sees it drawn. Later: the same on the web, a picture as an object, an SVG
file read in.

### 2.3 Design

#### The entity

New synced entity **`plan_object`**, scope **garden** ◆.

| Field | Rule |
|---|---|
| `garden_id` | the garden that owns it |
| `name` | 1 to 80 characters |
| `category` | one of the catalogue's category ids; a reader shows an unknown one under "Other" |
| `default_width_m`, `default_depth_m` | 0.05 to 50 |
| `aspect_locked` | true or false |
| `drawing_kind` | `shapes` or `picture`; a reader that does not know the word draws the fallback |
| `drawing` | for `shapes`: the list below |
| `image_id` | for `picture`: one picture in the garden's store |
| `retired` | true: gone from the palette, still drawn where placed |

- **Why the garden and not the account:** sync runs per garden, and every member who sees the plan must get the
  object. An account's library would need a second sync channel and would leave a plan with holes for other
  members. "Copy to another of my gardens" is one later command.
- **How a placed copy points to it:** an ordinary `plan_shape` of kind `symbol` with
  `symbol_id = "u-" + the object's id as 32 hex characters`. That fits the Server's pattern today. **No new enum
  word, no change to `plan_shape`.** The prefix `u-` is reserved: no shipped object may begin with it.
- **What an older client does:** it skips `plan_object`, draws the placed copy as the fallback at the right place
  and size, names it "Unknown element", and keeps the id when it saves. Nothing is lost.

#### The drawing: shapes first ◆

A drawing is data, not a file: a list of up to 64 primitives on the 100 × 100 box.

| Primitive | Fields |
|---|---|
| `rect` | x, y, width, height, corner radius |
| `ellipse` | centre, two radii |
| `polygon` | up to 200 points |
| `line` | up to 200 points, width |

Each has a `fill` and a `stroke`, each one of the eleven symbol roles or none. At most 2,000 points and 32 KB in all.

Recommended order, with the reason:

1. **Shapes** (first). Small, syncs inside the entity, draws sharp at any size in Qt, in the browser and later in the
   phone's map, follows light and dark because paints are roles, and cannot carry anything harmful.
2. **Picture** (second). A PNG or JPEG seen from above, for what cannot be drawn. Needs the media route for a
   non-plant owner, which the background picture of `GP2-F` builds: shared work, same slice.
3. **SVG file** (third), **only as a conversion**: see below.

**The first editor is no editor:** the user draws with the tools the planner has (rectangle, ellipse, polygon,
line, with their kinds), selects the pieces and chooses "Save as object…". The pieces are scaled into the box and
their kinds are mapped to roles. A dialog shows the result, name, category, size, "keep proportions". Editing later:
"Edit drawing" puts the pieces back on a scratch sheet. This costs one dialog instead of a drawing program.

#### A foreign SVG, handled safely ◆

- An SVG file is **never stored, synced or drawn.** The importer reads it and builds the primitive list.
- It understands `rect`, `circle`, `ellipse`, `line`, `polyline`, `polygon` and `path` (curves are cut into
  straight pieces), `transform`, and plain `fill` and `stroke` colours, which it maps to the nearest role.
- Everything else is dropped: scripts, event attributes, `style` sheets, `use`, `image`, `foreignObject`, links,
  filters, text, anything with an address.
- The reader takes no document type and no entities, at most 1 MB, at most 5 seconds, and refuses a file that
  yields more than the limits above. The dialog shows what was dropped ("12 elements could not be read").
- Because only our own list leaves the importer, no part of the file can reach another client.

#### A picture as an object

- PNG, JPEG or WebP, at most 5 MB. The client scales it to at most 1024 px and keeps transparency (PNG). The
  desktop's picture store gets a third owner and a path that does not go through JPEG.
- Stored under the garden like a photo, fetched by a short-lived address. Never read from a third party.
- On the plan it is stretched to the copy's width and depth, like a shipped drawing.

#### Server, contract, clients

- **Contract:** the entity, the drawing's schema (in the catalogue bundle's schema file, so shipped and own drawings
  share one vocabulary), the `u-` rule, vectors: 12 drawings with the expected outline of each primitive at three sizes.
- **Server:** table, sync (create, update, delete by push; pull), REST for the web
  (`GET/POST/PATCH/DELETE /gardens/{id}/plan-objects`), limits: 200 objects a garden, the drawing checked against
  the schema, delete refused with 409 `in_use` and a count while a live shape points to it.
- **Desktop:** "Save as object…", "My objects" in the palette, rename, retire, delete, edit drawing, the renderer
  for the list (Qt paths, roles from the theme).
- **Web, first:** palette section, the renderer (SVG elements built from the list, never `innerHTML`), placing.
  **Web, second:** the same "Save as object…" from a selection. So: yes, the web can create one too, as its own slice.
- **Phone:** nothing until its read-only map (`GP2-K`) exists; that map then draws the list as well.
- The catalogue lookup of `GP2-A` gets two sources behind one function: the shipped bundle, then the garden's objects.

### 2.4 Edge cases

| Case | What happens |
|---|---|
| Edited while placed | Name and drawing change on every placed copy at the next sync; each copy keeps its own size |
| Deleted while placed | Refused. The dialog offers "Retire" (stays drawn, leaves the palette) or "Remove the 7 placed copies too" as one undoable step |
| Two members edit one object | The usual conflict of the sync; last confirmed write wins on the web's REST |
| An object arrives after the shape that uses it | The shape draws as the fallback until the object is there, then redraws |
| A member places an object offline, the owner deletes it meanwhile | The copy stays with a dangling id and draws as the fallback; the Elements list says "object removed" |
| Copy and paste to another garden's plan | The id means nothing there: fallback. "Copy to another garden" must copy the object first |
| 201st object | Refused with the limit named |
| A drawing with a role the reader does not know | That primitive is drawn in the plain ink role |

### 2.5 Proof

- Contract: the vectors run in both renderers and compare outlines, not pixels.
- The importer: a set of 20 hostile files (script, `onload`, outside address, `use` of an outside file, entity
  bomb, huge numbers, `foreignObject`, a style sheet with an address) and 10 honest ones. For each: the list holds
  only primitives, the limits hold, the time limit holds.
- Real stack: the desktop makes an object in a temporary library, syncs; a browser test finds it in the palette,
  places it, reloads; the desktop pulls and draws it.
- Old clients: a test in each V1 package pins today's behaviour (unknown entity skipped, unknown `symbol_id` kept
  through a save), so it is true at the tag `v1-final`.

### 2.6 Risk and slices

Risk H for the contract: a wrong cut of entity, scope or id rule is paid three times. The rest M.

| Slice | What | Suite | Size | Starts |
|---|---|---|---|---|
| `OB-1` | Contract: entity, drawing schema, `u-` rule, vectors | SharedContracts, `Garden_Planner_V2` | M | when `SCGP1-P01`'s batches are built (it needs the bundle's schema) |
| `OB-2` | Server: table, sync, REST, limits | Server, `Garden_Planner_V2` | M | after `OB-1` |
| `OB-3` | Desktop: save as object, palette, renderer | PyApp, `Garden_Planner_V2` | M | after `OB-2` and `GP2-A` |
| `OB-4` | Web: palette, renderer, placing | Dashboard, `Garden_Planner_V2` | S | after `OB-2` and `GP2-A` |
| `OB-5` | Web: save as object | Dashboard | S | after `OB-4` |
| `OB-6` | Picture as an object (with `GP2-F`'s media) and SVG import | Server, PyApp, Dashboard | M | with `GP2-F` |

## Point 3: align

### 3.1 What exists

- Snap while moving: to the grid and to other shapes' corners, on both clients (desktop 12 px
  `Py/app/gui/garden_plan/tools.py:383`, web 8 px `Web/src/pages/garden-plan/geometry/snap.ts:33`, inv.). A cross
  marks a snapped corner. No snap to an edge or a centre, no guide line between two objects.
- No align, distribute, flip or group command on either client (searched in both, inv.).
- The boxes are there: desktop `local_bounds` and `plan_outline` `GP/items.py:920`, `:943`; web `bboxOf`
  `P/canvas/EditOverlay.tsx:115` (inv.).
- **Planned already:** edge snapping in `GP2-B` (`PYGP2-P01`, `WGP2-P01`, wave 3); align, distribute and group in
  `GP2-G` (`PYGP2-P04`, `WGP2-P04`, wave 5, behind a contract and a Server line).

### 3.2 What the user gets

- While dragging or resizing, the object snaps to the left, centre and right, top, middle and bottom of the objects
  near it and of the plan's edge. A thin guide line shows what it snapped to. Equal gaps to two neighbours snap too.
- With several objects selected: align left, centre, right, top, middle, bottom; distribute with equal gaps across
  or down; same width, same depth; flip a polygon or a line.
- Shift while moving keeps the object on one axis. Shift while drawing makes a square or a line in 15° steps.
- Alt switches every snap off, as today. The snap switch is remembered.

### 3.3 Design

- **`AL-1`, snap and guides.** Pure geometry, the same on both clients, held by shared vectors:
  - Candidates: the six lines of each other object's box in view, and of the plan. The moving selection has six too.
  - Distance: 8 px on the screen on both clients (the desktop moves from 12 to 8).
  - Order: a corner wins over an edge or centre, which wins over the grid. Across and down are solved apart.
  - A rotated object uses the box around its rotated outline.
  - The web's fault that an object snaps to its own old corners (`P/canvas/PlanCanvas.tsx:757`, inv.) is closed here.
  - Guides are drawn in one role, with the distance when two edges face each other.
- **`AL-2`, the commands.** Each is one undo step and one saved batch.
  - Reference: the box around the selection. Locked objects do not move. A plant counts with the circle it is
    drawn with. An area takes its plants and sub-areas along, as a move does.
  - Distribute needs three or more; the outer two stay.
  - Flip mirrors the points of polygons and lines. Shipped drawings are not flipped (that needs a field; it goes with `GP2-G`).
  - Where: the inspector's "several selected" section gets two rows of buttons; keys from the page contract; the
    context menu when `GP2-B` brings one.
- **No contract field, no Server change.** Every result is an ordinary move or resize of existing shapes. Only
  "group" needs `group_id`, so it stays in `GP2-G`.
- **They come earlier** ◆: `AL-1` and `AL-2` run directly after `GP2-A` on each client, before `GP2-B`. `GP2-B`
  loses "edge snapping" and `GP2-G` loses "align, distribute". They do not wait for `GP2-B`'s page redesign,
  because the controls fit the inspector that exists.
- **Not before `GP2-A`:** on the desktop the snap and the commands sit in the two 2,000-line classes that `GP2-A`
  splits. Built before, they are written twice.

### 3.4 Edge cases

- 1,800 shapes on a plan: candidates come from the shapes in view through the index the corner snap already uses.
- Two guides at the same distance: the one nearer to the pointer wins; both are never drawn across each other.
- A selection that holds a locked object: the others align to the box that includes it.
- Align on plants in different areas: each plant is re-homed by the same rule as a move.

### 3.5 Proof

Shared vectors in the contract bundle: `plan_snap` (moving box, other boxes, zoom; expected offset and guides) and
`plan_align` (selection; expected positions), at least 40 cases, run by both clients. One browser test and one
offscreen desktop test drive a real drag and a real command against the real save path.

### 3.6 Risk and slices

Risk L to M. No data form changes.

| Slice | Suite | Size | Starts |
|---|---|---|---|
| `AL-0` vectors and the guide's look | SharedContracts, `Garden_Planner_V2` | S | when `SCGP1-P01` has made the package |
| `AL-1` + `AL-2` desktop | PyApp, `Garden_Planner_V2` | M | after `GP2-A` on the desktop and `AL-0` |
| `AL-1` + `AL-2` web | Dashboard, `Garden_Planner_V2` | M | after `GP2-A` on the web and `AL-0` |

## Point 4: a new plant on the phone

The main use of the phone, by the operator's word.

### 4.1 What exists

Read from the Android inventory (`raw/android_inventory.md`); the Server facts were read by this session.

- **The flow today:** Add tab, tap the field, type, then one of three ways: a match of the phone's catalogue
  (5 taps to a saved plant, works offline), a candidate of the sources (6 taps, online), "Create manually"
  (5 taps, online). Photos come only after saving: **3 taps for each photo**, one photo per visit of the camera
  (`ADD/CameraCaptureScreen.kt:97`, `PhotoReviewScreen.kt:137-148`, inv.). A plant with two photos and a label
  costs 14 taps and four screens.
- **A plant needs a species record.** The Server's create by push asks for a `plant_profile_id` the user can see
  `Srv/app/api/routes/sync.py:93-243`. A species record is made only online:
  `POST /plant-profiles` `Srv/app/api/routes/plant_profiles.py:244-311`. That route makes a new record at every
  call: no id from the client, no key against a repeated call. The Server refuses a pushed `plant_profile`
  (`SC/sync-contracts/operations.yaml:144`, inv.).
- **So a new name typed without a connection cannot become a plant.** Only the inbox works then: several photos
  and a note, no name, phone-only (`InboxRepository.kt:26-49`, inv.).
- Photos: the app's own camera (CameraX 1.3.4), files in the app's private folder, upload in three calls with a
  waiting state (`MediaUploadCoordinator.kt:100-205`, inv.). A photo is always `user_photo`; nothing marks a label.
  A new photo alone starts no sync, and an upload that fails for another reason than the connection is never tried
  again by itself (inv.).
- Edit: favourite and notes only. Name, place, status are read-only rows (`PlantDetailScreen.kt:561-563`, inv.).
- **Planned already:** `AN1-P05` plans slice `F4-S1` (edit status, place, name, health; delete with undo) and
  creates the phone's V2 package. The order asks for editing, so that line and its edit batch come forward, before
  `ADM1-P02` (`QUEUE_LINES.md`, "Runbook lines that change"). `SC2-B01` announces a picture's `organ` (`whole_plant`, `flower`, `leaf`, `fruit`,
  `bark`), `taken_at` and `caption` (`D-2026-12-24-86`). `SV1-P05` plans the Server's picture routes (list, delete,
  thumbnails). `AN2-P01` plans the phone's pictures (wave 3).

### 4.2 What the user gets: the flow, screen by screen

| Step | Screen | What the user does | Taps |
|---|---|---|---|
| 1 | Home | taps **Add** | 1 |
| 2 | **New plant.** The keyboard is up, the cursor in "Name". Below the field: matches of the phone's catalogue while typing | types the name. May tap a match (the species is then known) | 0, or 1 |
| 3 | the same | taps **Photos** (also the keyboard's action key) | 1 |
| 4 | **Camera**, stays open. Bottom: a switch **Plant / Label**, the shutter, a strip of the photos taken with their count, **Done** | taps the shutter for each plant photo; switches to Label, taps the shutter | 1 each, 1 for the switch |
| 5 | the same | taps **Done** | 1 |
| 6 | **Saved.** The name, the photos, and four actions: Place, Link a tag, Read the label, Open the plant | nothing, or goes on | 0 |

- **Two plant photos and one label photo: 7 taps, two screens** (today 14 and four). Without photos: Add, type,
  "Save" on the keyboard's second action: 2 taps.
- The plant exists at step 5 with its photos. Nothing is asked that can be given later: place, status, amount,
  species details are on the Saved sheet and on the plant page.
- **Without a connection it is the same flow.** The plant shows at once with "not sent yet" and goes up by itself.
- **Later:** the plant page gets "Add photos" (the same camera, several in one go), and each photo a menu: mark as
  label or plant, caption, make it the plant's picture, delete. Name, place and status are edited there (`F4-S1`).

### 4.3 Design

#### Saving without a connection ◆

- The phone makes the species record itself when the name matches nothing on the phone: a `taxon` and a
  `plant_profile` row with ids it creates, origin manual, the typed name as display name. The plant row points to it.
- **One additive Server change:** `POST /plant-profiles` takes an optional `sync_id` from the client. A second call
  with the same id answers with the record of the first. Without the field the route does what it does today.
- A small sender on the phone (built like the photo sender) runs before the push: for each species record not yet
  on the Server it calls that route. The plant's own create waits in the outbox until its species is confirmed.
- Chosen against a pushed `plant_profile` create: that would be a new push action with merge rules for a shared
  entity, and the REST route with all its rules exists. Chosen against a phone-only way without the id: a repeated
  call after a lost answer makes a double record, and every id on the phone must be rewritten afterwards.
- **Before the Server has the field**, the phone does not pretend: a new name without a connection is kept as an
  inbox item that now carries the name and finishes itself when the Server answers. The flow looks the same; the
  item sits under "Waiting" on Home instead of in the plant list. The first phone slice ships with this.

#### The camera

- One screen for one or many photos: the capture use case stays bound and each shutter tap writes a file (CameraX
  takes pictures one after another on repeated calls).
- CameraX moves from 1.3.4 to the current stable line in the same slice (1.7.0 on 2026-11-18, to be confirmed by
  the build).
- "From the gallery" picks several at once (the system's photo picker, no storage permission).
- Camera permission refused: the flow offers the gallery and saving without photos.
- Leaving the camera without Done: the photos are kept in an inbox item with the name. Nothing is lost.
- A shot's time is taken at the shutter and kept (`taken_at`).

#### Plant or label

- The phone keeps the mark in its own table from the first slice (`organ`: none or `label`), so the timeline can
  already leave label photos out and "Read the label" knows its input.
- It goes to the Server when the picture routes of `SV1-P05` take `organ`. **Needed from the contract:** the word
  `label` in the announced field `organ`, added in `SC2-B01` before that batch is built. See "What must be added".
- A label photo never becomes the plant's picture by itself.

#### Repairs taken along

- A new photo starts its upload at once, not at the next half-hour sync.
- An upload that failed for another reason than the connection is tried three more times with growing pauses, then
  shown with "Try again".
- Inbox items draw their pictures instead of placeholders.

### 4.4 Edge cases

| Case | What happens |
|---|---|
| The typed name matches a species on the phone and the user does not tap it | The Saved sheet says "Looks like Lavandula angustifolia: use it?" One tap joins them before anything is sent |
| The same new name twice while offline | Two plants on one species record: the phone finds its own unsent record by name |
| The app is killed in the camera | The files are on disk; the next start offers "3 photos of 'Tomate' were not saved: Save / Discard" |
| Storage full | The shutter says so; photos taken so far stay |
| A viewer | Cannot add a plant; can capture to the inbox, as today |
| The species record was made, the answer lost | The repeated call returns the same record (the `sync_id`) |
| The garden is switched with the flow open | The plant belongs to the garden that was active at step 1 |
| A 1.x Server | The phone sees no `sync_id` support in the contract version and uses the inbox way |

### 4.5 Proof

- Instrumented tests with the real view models, repositories, Room and sync (the existing add-flow harness); the
  camera's frame source is the one replaced part: the test writes real JPEG files and hands them over, as today.
- Against the seeded stack: the whole flow online; then with the emulator in flight mode, back online, and the plant,
  its species record and its three photos are on the Server once each. A repeated create call is sent on purpose.
- A count test pins the taps: the flow's test performs exactly the 7 actions of the table.

### 4.6 Risk and slices

Risk M. The offline species record is the part that can double or orphan data; the `sync_id` and the repeated-call
test carry it.

| Slice | What | Suite | Size | Starts |
|---|---|---|---|---|
| `PH-1` | The flow of 4.2, the camera for several photos, gallery for several, the label mark kept on the phone, the repairs, the name on an inbox item | AndroidApp, V2 package | M | when `AN1-P05` has made the package. No contract change |
| `PH-2` | `sync_id` on `POST /plant-profiles` | Server | S | first row of the Server's first batch for this order |
| `PH-3` | Contract step for `PH-2` | SharedContracts | S | with the contract step of points 7 and 8 |
| `PH-4` | The phone makes the species record offline | AndroidApp | S | after `PH-3` |
| `PH-5` | Photos later: label mark, caption, the plant's picture, delete go to the Server | AndroidApp | S | inside `AN2-P01` (the phone's pictures), whose note gets one sentence |

## Point 5: scan a label

### 5.1 What exists

Nothing. The app has no text recognition, no barcode reader and no Google Play services library (`gradle/libs.versions.toml`, inv.).
The phone's name data is the species of the synced gardens only; it has no list of genera (inv.).

### 5.2 What the user gets

In the camera's Label mode, or later on a label photo: "Read the label". After one to three seconds a sheet shows the
photo with the read lines marked, and under it one row per find: common name, Latin name, variety, description, sun,
water, spacing, height, flowering months. Each row has the value, the words it was read from, a tick and an edit
field. The user corrects, unticks what is wrong, taps "Use". Nothing is saved before that tap. German and English labels.

### 5.3 Design

#### The library ◆

| | Tesseract4Android 4.9.0 | ML Kit text recognition, bundled |
|---|---|---|
| Licence | Apache-2.0 (Tesseract 5.5.1 Apache-2.0, Leptonica BSD) | Google's ML Kit terms, not open |
| The picture | stays on the phone | stays on the phone |
| Anything sent | nothing | usage and device figures to Google, no switch to turn it off |
| Google Play services | not needed | its client libraries are pulled in; use without them not confirmed |
| Size | models `deu` + `eng` (fast) 5.6 MB, plus the native library (to be measured) | about 4 MB per architecture |
| Quality on photos | lower; needs a cropped, straightened picture | higher |

Facts and sources: `raw/research_ocr_nfc_qr_keycloak.md`, sections 1 to 3.

- **Chosen: Tesseract4Android**, with the German and English models inside the app. No call leaves the phone, no
  Google library enters the app, and the licence is open. ML Kit's figures to Google are a privacy change the
  operator would have to accept and the app would have to tell its users.
- **The risk is quality.** So the slice begins with a measurement: 40 label pictures drawn by the test (German and
  English texts in label fonts, turned, blurred, with glare) through the real library on the emulator. The bar: the
  Latin name right on 32 of 40, the common name on 28. Below the bar the plan act stops and takes the fallback:
  the PaddleOCR mobile models on ONNX Runtime (Apache-2.0 and MIT, about 19 MB more). ML Kit stays out either way.
- The models are files in the app, copied to its private folder at first use. Nothing is downloaded.
- The app grows by 6 to 12 MB (32.6 MB today). The batch measures and reports it.

#### Before the reading

The user frames the label in a box on the camera screen. The app crops to the box, turns it upright, makes it grey,
raises the contrast and scales the text to a readable height. Reading runs off the main thread, with a 10-second limit.

#### How the fields are found

A parser in plain Kotlin, with no Android in it, fed with lines (text, box, height, certainty).

| Field | Rule |
|---|---|
| Latin name | Two words, the first capitalised, the second lower-case, optionally `×`, `subsp.`, `var.`, `f.` and a third word. The first word must be a genus of the bundled list (edit distance 1 allowed, so "Lavandu1a" is repaired) or of the phone's species |
| Variety | Text in single quotes after the Latin name, or `'…'` anywhere |
| Common name | The largest line that is not the Latin name, not a keyword line and not a price or code |
| Sun | `Sonne`, `sonnig`, `Halbschatten`, `halbschattig`, `Schatten`, `full sun`, `partial shade`, `shade` |
| Water | `wenig gießen`, `mäßig`, `feucht halten`, `trocken`, `keep moist`, `water regularly`, `drought` |
| Spacing | `Pflanzabstand`, `Abstand`, `spacing`, `apart` with a number and `cm` or `m` |
| Height | `Wuchshöhe`, `Höhe`, `height` with a number or a range and `cm` or `m` |
| Flowering | `Blütezeit`, `blüht`, `flowering`, `blooms` with month names or Roman numerals (VI to VIII) |
| Hardiness | `winterhart`, `frosthart bis`, `hardy to` with a temperature |
| Description | The longest block of running text that is none of the above |

- **A genus list in the app:** names only, a few hundred KB, from an openly licensed plant name source. The plan act
  names source and licence in a decision file; the Server already uses GBIF (`Srv/app/search/gbif.py`).
- **Never read from a label** ◆: toxicity and edibility. The program's rule is "no safety fact comes from a keyword".
- Pictograms (sun symbols, watering cans) are not read. The EU plant passport's block is recognised and left out
  of the description.
- A barcode on the label is not looked up anywhere. It can be linked as a code (point 6).

#### What is saved after "Use"

- Name and Latin name fill the New plant form. With a connection, the Latin name is offered to "Search sources" as
  typed text. The picture is never sent for reading.
- Variety becomes the plant's own name when the species is a known one.
- Sun, water, spacing, height, flowering, hardiness: facts of the species record, as a member's statement
  (`source` manual, confirmed: the form of `D-2026-12-24-87`). They go up when the Server serves facts by push
  (`SC2-B02` and the Server's batches). Until then they are written into the plant's note as plain lines
  ("From the label: full sun; spacing 40 cm"), so nothing read is lost.
- The description becomes a note of the plant.

### 5.4 Edge cases

- Nothing readable: "No text found. Move closer, avoid glare." The photo stays as a label photo.
- Two Latin names on one label (a mix): both are offered; the user picks.
- A handwritten label: usually nothing; the sheet says so honestly.
- A label in another language: the Latin name is still found; the rest stays in the description.
- The phone is slow: the sheet opens with "Reading…" and can be closed; the result waits on the photo.

### 5.5 Proof

- The parser: about 60 label texts (invented, German and English) with the expected fields, as plain unit tests.
- The library: the 40 drawn pictures through the real Tesseract on the emulator. The pictures are made by the test;
  no real label photo is in the repository.
- The flow: an instrumented test hands a drawn label picture to the camera's result, opens the sheet, changes one
  field, taps Use, and finds the plant with name, Latin name and note in the real database and, on the stack, on the Server.
- Only a real phone shows: how well real labels read in garden light. It is on the operator's short list (point 6).

### 5.6 Risk and slices

Risk M: the quality of the reading. The measurement comes first so that no UI is built on a library that fails.

| Slice | What | Suite | Size | Starts |
|---|---|---|---|---|
| `SL-1` | The measurement, the library in the build, the parser with its texts, the genus list | AndroidApp | M | after `PH-1` |
| `SL-2` | The framing box, the sheet, Use, facts or note | AndroidApp | M | after `SL-1` |

## Point 6: NFC and QR

### 6.1 What exists

- The phone: no deep link, no NFC, no scanner. The manifest has the launcher entry only and no NFC permission
  (`app/src/main/AndroidManifest.xml:5-11`, `:36-45`, inv.). The plant page opens by the plant's id from the phone's
  own database (`PlantDetailViewModel.kt:244-282`, inv.). Notifications already enter through a checked target
  (`NOTIF/ReminderTarget.kt:17-45`, inv.): the pattern for an entry from outside.
- A plant has no field for a tag: Server `Srv/app/sync/registry.py:423-441`, phone (`PlantFieldEntities.kt:12-23`, inv.).
- Desktop and web have no print, no PDF and no QR code (searched, inv.). The desktop opens a plant by a local number,
  not by its sync id (`plant_detail_view.py:405-415`, inv.).
- The web's plant page is `/plants/:profileId/instances/:instanceId` `Web/src/app/routes.ts`.
- **Planned already:** `AN2-P02` (wave 4): "a plant opens from a QR or NFC label through `plantlibrary://plant/{id}`".
  `PY2-P03` (wave 4): "the label sheet: a QR label per plant that the phone opens". Both are replaced by the lines
  of this point; see `QUEUE_LINES.md`.

### 6.2 What the user gets

- At set-up or later: "Link a tag". Hold an NFC tag to the phone, or scan a QR code or the barcode of the nursery's
  label. Done.
- Hold the phone to the tag, with the app open or closed: the plant's page opens. Scan a printed QR code with the
  app's scanner or the phone's camera: the same.
- Print QR labels for chosen plants from the desktop and the web: a sheet of labels with code, name and Latin name.
- A plant can have several tags. The plant page lists them and can remove one.

### 6.3 Design

#### What a code is

New synced entity **`plant_code`**, scope garden:

| Field | Rule |
|---|---|
| `plant_instance_id` | the plant it opens |
| `kind` | `nfc`, `qr` or `foreign`; a reader treats an unknown word as `foreign` |
| `code` | for `nfc` and `qr`: 12 characters of a 32-letter alphabet without look-alikes (60 random bits), made by the client, so linking works offline. For `foreign`: the scanned content as it is, up to 512 characters |
| `note` | optional, 80 characters ("stick by the pond") |

- **An opaque code, not the plant's id** ◆. A tag can be moved to another plant or unlinked without being written
  again, and a label in the garden shows nobody the id the API uses.
- **Looked up inside my gardens only** ◆. The Server answers for a code only among the gardens the asking account
  is a member of. Anybody else gets the same "not known" as for a code that does not exist. There is no question
  "is this code used?" a stranger could ask, and codes of two gardens can never clash.
- Several codes per plant: yes. Our own code opens one plant. A **foreign** code (a nursery's barcode means a
  product, not one plant) may be linked to several plants; scanning it then shows the short list.

#### What is on a tag, and what a stranger's phone sees ◆

| Carrier | Content | A phone with the app | A member without the app | A stranger |
|---|---|---|---|---|
| NFC tag | record 1: `plantlibrary://t/<code>`; record 2: the app's package (an Android application record) | the app opens on the plant, also when it was closed (phone unlocked) | nothing opens | nothing opens; the tag shows a random code |
| QR label | `https://<the server's address>/t/<code>` | the app's scanner opens the plant; the phone's camera opens the web page, which has "Open in the app" | the web page of the plant after sign-in (iPhone too) | the sign-in page; no name, no plant |

- **Why NFC does not carry the https address:** an Android app can claim only web addresses written into it when it
  is built, and each household has its own. Since Android 16 a tag with a web link opens the browser, and Android 17
  shows a notice that must be tapped first. A tag with the app's own scheme and the application record opens the
  app directly on every version. The price: an NFC tag does nothing on a phone without the app. The QR label covers that.
- **Why the QR code carries the https address:** every camera app opens it, on every phone, and the server decides
  what is shown. Whether a camera app opens an app's own scheme from a QR code is not confirmed.
- The name of the plant is printed beside the QR code for people, never inside it.
- If the server's address changes, printed QR codes still open in the app's scanner (it reads the code, not the
  host). Through the phone's camera they lead to the old address. The label sheet says so.

#### The phone

- Manifest: NFC permission, NFC as not required, an entry for `plantlibrary://t/…` (view and NFC), kept behind the
  sign-in gate like a notification's target. The code's form is checked before anything is looked up.
- **Link:** on the Saved sheet and on the plant page. A sheet says "Hold the tag to the back of the phone, or scan
  a code". NFC uses reader mode while the sheet is open, so no other app takes the tag. The app writes the two
  records and reads them back.
- **Scan:** a button on Home and in the plant list's search bar. The camera reads QR, EAN-13 and Data Matrix with
  `zxing-cpp` (Apache-2.0, about 2 MB, no Google library) ◆.
- **Open:** look in the phone's own table first (it holds the codes of all my gardens, so it works offline), then
  ask the Server. A plant of another garden of mine: switch and say so (point 8).
- Phone without NFC: the NFC half of the sheets is not shown. NFC switched off: one line with a button to the settings.
- "Lock this tag" makes it read-only for ever. Off by default, with a clear warning ◆.

#### The cases

| Case | What happens |
|---|---|
| Unknown tag or code | "Not linked yet": **Link to a plant** (search) or **New plant with this tag** (the flow of point 4, the tag linked at Done) |
| A tag that opens plant A, scanned in "Link" for plant B | "This tag opens A. Move it to B?" One tap |
| A lost tag | Plant page, "Tags and codes", remove. If it turns up again it is unknown |
| A tag of a garden I am not in | Unknown to me. I can link it for my own garden; the other garden's link is untouched and invisible to me |
| A member of both gardens scans it | A list of the two plants |
| An empty tag that is not formatted | The app formats and writes it |
| A tag that is read-only and holds something else | Linked as a foreign code by its content, if it has any; else "this tag cannot be used" |
| A tag too small | The two records need about 75 of the 137 bytes an NTAG213 offers (by arithmetic; proved on a real tag) |
| The plant was deleted | Its codes go with it; the tag is unknown again |
| A foreign QR code that is a web address | Stored as text and compared as text. The app never opens it |
| Viewer | Can scan and open. Cannot link |

#### Printing

- **Desktop:** "Print labels…" on the plant list (for the selection) and on the plant page. A dialog: label size
  (presets for common A4 label sheets and a single label), what is printed (name, Latin name, place), a preview.
  Output to the printer or a PDF through Qt. The QR code is made with `segno` (BSD, pure Python, no further
  package) ◆. Error correction Q, modules at least 0.5 mm, quiet zone of four modules.
- **Web:** the same dialog as a print page with print styles; the QR code with `qrcode-generator` (MIT, no further
  package) ◆, drawn in the browser.
- Printing makes a `qr` code for each chosen plant that has none. Printing again prints the same code.
- The desktop also opens a plant from a code typed or pasted into its search ("t/…"), by sync id. No camera there.

#### The web page a code opens

`/t/<code>`: signed out, the sign-in page and then back. Signed in: the plant's page, in its garden. Not known in
my gardens: "This code is not linked to a plant in your gardens", and for an editor "Link it to a plant".

#### Server and contract

- Entity with create and delete by push, pull, REST for the web (`GET /codes/{code}` inside my gardens;
  `GET/POST/DELETE /gardens/{id}/plants/{id}/codes`). A code is unique inside a garden; `foreign` content is not.
- At most 10 codes a plant. Deleting a plant tombstones its codes, as it does its events.

### 6.4 Proof, and what only the operator's phone shows

**Proved by machines:**

- Server: lookup inside my gardens only (the isolation matrix of point 8 gets the code routes), move, delete, limits.
- Phone, on the emulator: a view intent with `plantlibrary://t/<code>` opens the plant (signed in), and waits behind
  the sign-in when signed out. An NFC intent built in the test with a real message of the two records takes the same
  path. A QR picture drawn by the test is handed to the real reader as a camera frame and opens the plant. Link,
  move, unknown, another garden: through the real database and, on the stack, the real Server.
- The tag itself is the one replaced part: writing goes through a small interface whose real half talks to the radio.
- Desktop and web: the printed PDF is read back by a QR reader in the test and holds the address and the code.

**Only the operator's phone shows** (a list for them; it holds up no batch, the rows close on the machine proof):

1. Write a tag and read it back.
2. With the app closed and the phone unlocked, the tag opens the plant.
3. An NTAG213 is large enough.
4. Lock a tag.
5. A printed sheet: every code reads from arm's length, from paper and through a label sleeve.
6. The phone's own camera opens the web page from a printed code.
7. A nursery label's barcode reads in garden light.
8. Label reading (point 5) on five real labels.

### 6.5 Risk and slices

Risk M. The security questions are settled by the opaque code and the lookup inside my gardens.

| Slice | What | Suite | Size | Starts |
|---|---|---|---|---|
| `TG-1` | Contract: the entity, the two content forms | SharedContracts | S | with the contract step of points 7 and 8 |
| `TG-2` | Server: entity, sync, REST, lookup | Server | M | after `TG-1` is announced |
| `TG-3` | Phone: link, scan, open, NFC and QR | AndroidApp | M to L | after `TG-2`'s contract step; the scanner part can start with `PH-1` |
| `TG-4` | Web: `/t/<code>`, tags on the plant page, print labels | Dashboard | M | after `TG-2`'s contract step |
| `TG-5` | Desktop: print labels, tags on the plant page, open by code | PyApp | M | after `TG-2`'s contract step |

## Point 7: harvest

### 7.1 What exists

- `harvested` is an event type on the Server `Srv/app/db/enums.py:146-164` and on all three clients. The phone has a
  Harvest button on the plant page (`PlantDetailScreen.kt:751-798`, inv.); the web offers it in "Log care"
  (`garden-plant-queries.ts:30-47`, inv.); the desktop in its event form (`plant_detail_view.py:1287`, inv.).
- **No amount.** The Server's event has title and description only `Srv/app/db/models/events.py:23-43`, and its
  sync form sends no amount `Srv/app/sync/registry.py:621-641`. The contract lists `quantity`, `unit`, `product` as
  not exposed (`SC/sync-contracts/entities.yaml:454-473`, inv.). The desktop and the phone have the columns already.
- **No undo once sent.** An event can only be created: `push_actions={"create"}` `Srv/app/sync/registry.py:1127-1134`,
  REST has GET and POST only (inv.). The phone's Undo removes an event only while it is unsent, about 12 seconds
  (inv.). The web says it in its code: "no Undo, no operation removes an event" (inv.).
- Clients already take a deleted event from the feed: deleting a plant tombstones its events
  (`Srv/app/sync/registry.py:964-983`, inv.).
- **Planned already:** "a harvest with its amount" in `SV2-P01`, `SC2-P03`, `AN2-P03` (waves 3 and 4), for the phone only.

### 7.2 What the user gets

- Phone: Harvest on the plant page opens a small sheet: amount, unit (the last one used for this plant is set),
  day, a note. Save. "Harvested 1.2 kg" is in the timeline at once, with Undo.
- The entry shows on web and desktop with its amount. Both can log one too.
- An entry can be corrected and deleted later, on all three.
- The plant page shows the year's sum per unit ("2026: 4.3 kg, 12 pieces").

### 7.3 Design

- **Server, additive:** `plant_event.quantity` (a decimal above 0, up to 100,000, three places) and `unit`. Both
  optional, on every event type, used by the clients for harvest first.
- **Units** ◆: `g`, `kg`, `pieces`, `bunches`, `l`. A closed list, so sums are possible. `unit` is a new field; its
  rule from the first version: a reader shows an unknown word as it is and does not sum it.
- **Undo and correction** ◆: the push actions `update` (amount, unit, day, title, description) and `delete` for
  `plant_event`, and the REST routes `PATCH` and `DELETE`. Any editor of the garden may do both. A delete is a
  tombstone, as everywhere.
- A 1.x client keeps working: it never sends the new actions and reads a tombstoned event as it does today. The
  phone of today already reads `quantity` (as a number) and `unit` from a pulled event
  `And/core/sync/src/main/java/com/plantlibrary/android/core/sync/PullRunner.kt:131-144`, so it shows amounts as soon
  as the Server serves them. **`quantity` is therefore a JSON number, never a string.** The desktop has the columns;
  the web does not read the keys.
- **Sums:** grams and kilograms add up as weight; pieces, bunches and litres each stand alone. No conversion between kinds.
- **Phone:** the sheet; 2 taps and the number. Undo for 8 seconds: unsent, the entry is dropped; sent, a delete
  goes out. Timeline rows get Edit and Delete. The quick "Harvest" without an amount stays possible (Save with the
  field empty).
- **Web:** amount and unit in "Log care" when the type is harvest; the History row shows them; an Undo toast after
  logging; Edit and Delete in the row's menu.
- **Desktop:** amount and unit in the event form; Edit and Delete in the timeline's menu; the sync hooks take the
  two new actions.
- The year's harvest by species and month on the statistics pages is the ideas session's `N9`; it reads these fields.

### 7.4 Edge cases

- Deleted on one device, edited on another: the delete wins.
- An amount without a unit: refused by every form.
- A harvest task ticked on the desktop makes a harvest event without an amount; the row offers "Add amount".
- A harvest for a plant that was removed since: stays in the history.

### 7.5 Proof

Server tests for the fields and the two actions; on the seeded stack: the phone logs 1.2 kg, the web and the desktop
show it; the web corrects it, the phone's pull shows the new amount; the desktop deletes it, both others lose it.
A test pins that a client of today reads an event with the two new keys and a tombstone without an error.

### 7.6 Risk and slices

Risk L to M. Small, and wanted on the phone: it goes early.

| Slice | What | Suite | Size | Starts |
|---|---|---|---|---|
| `HV-1` | Announce the two fields and the two actions | SharedContracts | S | now (the package exists) |
| `HV-2` | Fields, actions, routes | Server | S | when `SV1-P05` has made the package |
| `HV-3` | Contract step | SharedContracts | S | after `HV-2` |
| `HV-4` | Phone: sheet, undo, edit, delete, sum | AndroidApp | S | after `HV-3` |
| `HV-5` | Web: the same | Dashboard | S | after `HV-3` |
| `HV-6` | Desktop: the same | PyApp | S | after `HV-3` |

`HV-2` to `HV-4` replace the harvest part of `SV2-P01`, `SC2-P03` and `AN2-P03`.

## Point 8: several gardens

The riskiest point. The rule above all: **no data of one garden appears in another.**

### 8.1 What exists

**Server** (complete for one garden, bare for several):

- Routes: list my memberships `Srv/app/api/routes/gardens.py:14-25`, create a garden with me as owner `:28-40`,
  read one `:43-47`. No rename, archive, leave, member or invitation route. The list does not filter
  `Garden.deleted_at` `:19-25`; every other reader does (`Srv/app/api/deps.py:41`).
- Roles `viewer`, `editor`, `owner` `Srv/app/db/models/garden.py:11-16`; one membership per user and garden `:43`.
  `require_garden_role` `Srv/app/api/deps.py:31-57`: 404 for an unknown garden, 403 for a non-member or a low role.
  No route asks for `owner` today (inv.).
- Sync is per garden: the pull filters by garden and cursor `Srv/app/api/routes/sync.py:548-575`; a push into a
  garden the row does not belong to is refused.
- The household guide says it: "Sharing one garden between accounts is not possible yet: no client and no API call
  adds a member to a garden" `Srv/deploy/SETUP_GUIDE.md:162-173`.
- No rate limit exists in the Server (searched `rate_limit`, `limiter`, `429` in `Srv/app`: provider code only).

**Web** (closest):

- The current garden: `Web/src/api/garden.ts:17` (key `plantlibrary.currentGarden`), `:35-42` select, `:53-67` the
  stored one or the first, `:86-103` every garden query carries the garden id in its key.
- A picker shows when there is more than one membership `Web/src/app/StatusBlock.tsx:63-74`; hidden in the narrow
  rail (inv.). The quick switcher lists no gardens `Web/src/app/QuickSwitcher.tsx:55-91` (inv.).
- A second garden cannot be made: an account with a garden is sent away from `/gardens/new`
  `Web/src/auth/ProtectedRoute.tsx:72-75`. The page says the name cannot be changed (`CreateGardenPage.tsx:10-27`, inv.).
- Settings shows garden and role as read-only rows `Web/src/pages/settings/SettingsPage.tsx:123-152`.

**Phone** (built for several, with holes):

- One pull cursor per garden and a garden id on every synced row (`And/…/db/entity/SyncTables.kt:15-20`,
  `SyncEnvelope.kt:18`, inv.). Push and pull run for the active garden only (`SyncCoordinator.kt:40-48`, inv.).
- The switch costs 4 taps (More, Settings, Switch garden, row) and needs the network: the picker loads from the API
  and has no cached list (`GardenSelectionViewModel.kt:49-72`, inv.).
- **Not filtered by garden:** plant profiles and taxa
  `And/core/data/src/main/java/com/plantlibrary/android/core/data/db/dao/CatalogDao.kt:23-24`, `:36-37`; the inbox
  `And/…/repository/InboxRepository.kt:55`. A plant page opens by id whatever the active garden
  (`PlantDetailViewModel.kt:244-282`, inv.).
- No create, rename, members or leave (`GardenSelectionScreen.kt:74-80`, inv.).
- **Account change:** only the other `user_profile` row goes
  `And/…/db/dao/UserGardenDao.kt:28-39`. Gardens, plants, unsent changes, inbox and photos of the previous account
  stay in the same database. `observeGardens()` `:44-45` lists every garden in it.

**Desktop** (one garden by construction):

- "The local tables mirror the Server's without `garden_id`: a PyApp library is one garden (S-19)"
  `Py/app/db/models/garden_plan.py:4-5`.
- One state row: `account_subject`, `active_garden_sync_id`, **one** `last_pull_cursor`
  `Py/app/db/models/sync.py:33-35`. Unsent rows and conflicts record their garden `:93-97`, `:121-124`.
- The "active garden" is a typed id: a text field `Py/app/gui/views/settings_view.py:1531-1544`, stored unchecked
  `:1804-1808`. The client has no call that lists or creates gardens `Py/app/services/server_api_client.py:91-233`.
- Push sends each row to the garden it records `Py/app/services/sync_service.py:791-852`. Pull uses the single
  cursor `:1413`, `:1475`.
- `account_subject` is written `Py/app/services/auth_service.py:141`, `:200`, `:312-320` and never compared
  (searched `account_subject` in `Py/app`: six hits, all writes or the column).
- Paths are fixed at import: `DB_PATH = APP_DATA / "plant_library.db"`, images, cache, backups
  `Py/app/config.py:80-87`. Opening a library already takes its paths as arguments
  `Py/app/services/library_start.py:40-84`.

**The fault that exists today.** Type another garden's id into the desktop after a sync. The pull goes on from the
old garden's cursor into the same tables. Older changes of the new garden never arrive, and its newer rows land
beside the old garden's rows in every list. The Server refuses a wrong push, so the damage is local, but it is a
mix of two gardens in one library, and the next "first sync" would upload it.

**Already planned.** Audit slice `F5-S5` (members of a garden): Server `SV2-P01`, contract `SC2-P03`, web `WD2-P02`,
all wave 3 or 4. `SV2-P01` also holds audit finding `SV-08` (a user is created on the first valid token). Nothing
plans a second garden on the desktop, the phone's holes, invitations, archive or leave.

### 8.2 What the user gets

- Create a garden from any client. Rename it. Each garden has its own plants, places, plan, tasks and photos.
- Switch garden in two clicks or taps: web (sidebar and Ctrl+K), phone (garden name on Home), desktop (garden name
  in the window head, the app reopens on that garden).
- Share a garden: the owner makes an invitation link for a role, sends it by any messenger or shows it as a QR code.
  The other person opens it, signs in or creates an account, and is a member.
- See who is in the garden. An owner changes a role or removes a member. Anybody can leave.
- Put a garden away without deleting it (archive), and bring it back.

### 8.3 Design

#### Roles

| Role | May |
|---|---|
| viewer | read everything in the garden |
| editor | viewer, and change plants, places, plan, tasks, notes, photos |
| owner | editor, and rename, invite, change roles, remove members, archive, restore |

- A garden can have several owners. **The last owner can neither leave nor be lowered** (409 `last_owner`): they
  hand the role to a member first, or archive the garden.
- An invitation gives `viewer` or `editor`, never `owner` ◆. A leaked link can then never take a garden over.
  An owner is made by a role change of an existing member.

#### Invitation by link (works without a mail server) ◆

Changes `SV2-P01`, which says "add by e-mail": an owner would learn which addresses have accounts, the invited
person would not be asked, and a person without an account could not be invited at all.

- Table `garden_invitation`: `id`, `garden_id`, `role`, `token_hash`, `created_by`, `created_at`, `expires_at`,
  `used_by`, `used_at`, `revoked_at`.
- The token is 32 random bytes, shown once to the owner. The database holds only its SHA-256.
- The link is `<dashboard_base_url>/join#<token>`. **The token is in the fragment**, so it reaches no proxy log and no
  `Referer`. The page reads it and sends it in a request body.
- Valid 7 days by default (1 to 30). One use. An owner sees the open ones and can revoke each. At most 20 open per garden.
- An invitation names no person. Whoever holds the link can use it once. That is the price of working without mail;
  the short life, the single use, the role cap and the revoke button bound it.
- The owner's dialog shows the link, a Copy button and a QR code of it (drawn in the client, the token goes to no
  third party).

#### Server (all additive)

| Route | Who | Notes |
|---|---|---|
| `GET /gardens` | signed in | Repaired: skips deleted gardens. New fields per garden: `archived_at`, `member_count`, `my_role` stays |
| `PATCH /gardens/{id}` `{name}` | owner | Same limits as create (1 to 120) |
| `POST /gardens/{id}/archive`, `/restore` | owner | Sets or clears `archived_at`, `archived_by` |
| `GET /gardens/{id}/members` | member | `user_id`, `display_name`, `role`, `since`, `is_me`. `email` only when the caller is an owner ◆ |
| `PATCH /gardens/{id}/members/{user_id}` `{role}` | owner | 409 `last_owner` |
| `DELETE /gardens/{id}/members/{user_id}` | owner, or the member for themselves (leave) | 409 `last_owner` |
| `POST /gardens/{id}/invitations` `{role, days}` | owner | Answers the link once, `Cache-Control: no-store` |
| `GET /gardens/{id}/invitations` | owner | State of each; never a token |
| `DELETE /gardens/{id}/invitations/{id}` | owner | Revoke |
| `POST /invitations/lookup` `{token}` | anybody, rate limited | Garden name, role, inviter's display name, expiry. One answer for unknown, used, revoked and expired: 404 `invitation_not_valid` |
| `POST /invitations/accept` `{token}` | signed in | Adds the membership. Already a member: keeps the higher role and does not use the invitation up |

- **Archive, not delete** ◆. An archived garden is read-only for everybody: `require_garden_role` answers 403
  `garden_archived` to a write. It leaves the pickers and stays under "Archived gardens" in Settings, where an owner
  restores it. Nothing is removed, sync still pulls. **No client and no garden route deletes a garden.** Removing
  a garden's data for good is the administrator's act with its 30 days of waiting (`../PL-admin/areas/server.md`
  6.5), or the operator's on the machine.
- A member who leaves or is removed: the membership row is tombstoned, not removed, so "since" and the audit keep
  their sense. Their notes, plants and photos stay in the garden: they belong to the garden.
- **Rate limit** for the two token routes: 10 tries per address and 10 minutes, counted in Redis (the stack has
  it). It is the Server's first limiter; the admin design needs one too (`server.md` 7.4): one module for both.
- **Dev realm:** two more seeded test users beside `testgrower` (`Srv/deploy/keycloak/realm-export.json`), with
  placeholder passwords as today. Every isolation proof needs two accounts and an outsider.

#### What every client does when access changes

- The clients read `GET /gardens` at each sync. A changed role takes effect then.
- Lowered to viewer: unsent changes are refused by the Server and stay in the list of refused changes, where the
  user can read and discard them. The pages go read-only.
- Left, removed, or the garden gone (403 or 404 on its sync): the client stops syncing that garden and says so.
  Unsent changes stay listed until the user discards them.
- **The local copy** ◆: the phone removes its copy of that garden at the next contact, once nothing unsent is left
  or the user has discarded it. The desktop keeps the library as a file and marks it "no longer shared with you,
  read-only". A device that never connects again keeps what it had: no design can change that, and the members
  page says it in one sentence.

#### Web

- The picker is always there, also with one garden and in the narrow rail. Entries: my gardens, "New garden…",
  "Manage gardens…". Ctrl+K lists "Switch to <garden>".
- The guard at `ProtectedRoute.tsx:75` goes: `/gardens/new` works with a garden.
- A tab keeps its garden until the user switches. The stored choice is only the start value of a new tab ◆.
  Two tabs can show two gardens.
- Switching with unsaved plan steps asks first.
- Settings, new section "Gardens": my gardens with role and member count; rename; members with role change and
  remove; invitations (make, list, revoke, link with Copy and QR); leave; archive and restore; archived gardens.
- New public page `/join`: reads the token from the fragment, shows garden, inviter and role. Signed in: "Join".
  Not signed in: "Sign in to join" and "Create an account" (point 9). After joining it switches to the garden.
- A link to a plant of another garden of mine: the page finds it and offers "This plant is in <garden>. Switch?"
  instead of "not found". Point 6 needs this.

#### Phone

- **Switcher:** the garden name on Home opens a sheet with the gardens the phone knows. 2 taps, works offline for
  a garden that has synced before. A garden never synced says "needs a connection".
- **Sync:** the periodic worker syncs every garden of the account, each with its own cursor (they exist). The
  active garden also syncs after each write, as today. Reminders of the other gardens stay right, and a switch is
  instant. Unsent rows go to the garden they record.
- **The holes closed:**
  - Profiles and taxa: a link table `garden_profile (garden, profile)` filled by each garden's pull. Every list and
    search joins it. A profile used by two gardens is one row with two links. A manual profile of garden A is not
    offered in garden B.
  - Inbox: an item shows only in the garden that was active when it was taken. Items without a garden (taken before
    any sign-in) show in every garden until used.
  - A plant opened by id that belongs to another garden of mine: the app switches to that garden and says
    "Opened in <garden>" ◆. A plant of no garden of mine is "not on this phone".
- **One database file per account** ◆: `plantlibrary_<hash of server and subject>.db`, the photo folder likewise.
  Signing out keeps the file: unsent work is not lost. Another account opens its own file and sees nothing of the
  first. The existing file becomes the file of the first account that signs in after the update. The app restarts
  itself on an account change, as it already does on a changed server address (`SettingsViewModel.kt:216-238`, inv.).
  Rejected: wiping at a change of account (deletes unsent work), and one database with a user column (one missed
  filter leaks).
- Create a garden (needs a connection), rename, members, invite (system share sheet and QR), leave, archived.
- Join: the link opens the web page in the phone's browser; after "Join" the page says "Open the app". The app
  finds the garden at its next sync or on pull-to-refresh. No app link is registered for `/join`.

#### Desktop: one library per garden ◆

- **A library is a folder:** database, pictures, backups, cache. The existing library stays exactly where it is
  (`APP_DATA/plant_library.db` and its folders). **Nothing is moved, converted or re-synced.** Its unsent changes,
  cursor and conflicts stay untouched.
- Each further garden gets `APP_DATA/gardens/<garden id>/` with the same content.
- A small file `APP_DATA/libraries.json` lists the libraries: key, path, garden id and name, server, account
  subject, role, last opened, which is current. It is read before any database opens.
- **Bound:** a library belongs to one garden from its first successful sync on. It cannot be pointed at another
  garden. The typed "Garden ID" field goes; in its place stand the garden's name, the role and "Switch garden…".
- **Switch = the app reopens** on the other library (a new process, the old one ends). The path constants are fixed
  at import, and after a restart no open window can show the other garden. A switch takes about as long as a start.
  The dialog lists the gardens of the account (`GET /gardens`) and, offline, the libraries on this computer.
- A garden without a library here: "Set up <garden> on this computer" makes the folder, copies the settings
  (server, appearance), pulls, and opens it.
- A library that was never synced: "Connect to a garden" picks one from the list or creates one. The first-sync
  assistant then uploads as today. The typed id is no longer needed for that.
- **Account guard:** at sign-in the subject is compared with the library's. Another account does not sync this
  library: "This library belongs to <name>." It can set up its own.
- Sync runs for the open library only. Sign-in tokens, provider keys and logs are shared; settings live in each
  library and are copied when one is set up.
- Role viewer: the library is read-only. Every edit action is off, and the repositories refuse a write outside the
  sync as a second lock.
- "Remove from this computer" moves a library's folder to `APP_DATA/removed/`. The app deletes nothing.
- **What the user loses by the split, said plainly:** the desktop's collection of plant profiles is per library.
  A profile gathered in the first garden is not in the second until a plant of that species is added there (the
  Server then sends it). "Add from my other library" can follow later as its own row.
- **Rejected:** a garden column in every local table. About 20 tables, every query, every unique index and the
  first-sync assistant would change, and one forgotten filter shows one garden's plants in another. The split by
  file cannot leak by construction.

**Small first step (can start now, in V1):** the desktop lists the account's gardens, lets the user pick one
instead of typing an id, and refuses to re-point a library that has synced. This closes today's fault before any
second garden exists.

### 8.4 Edge cases

| Case | What happens |
|---|---|
| Two owners archive and rename at once | Last write wins on the name; archive is idempotent |
| Invitation opened by a member | "You are already in this garden." The link stays unused |
| Invitation opened after 7 days, twice, or revoked | One page: "This invitation is no longer valid. Ask for a new one." |
| The inviting owner leaves before it is used | The invitation stays valid; it belongs to the garden |
| The last owner's account is removed | The administrator names a new owner among the members (`PL-admin`, `server.md` 6.2) |
| A member leaves with unsent changes on the phone | They are refused, listed, and can be discarded; nothing is sent |
| A viewer's phone holds changes from the time as editor | Same |
| Desktop offline, garden switched | Works for a garden with a library here; others are greyed out |
| Desktop: the first library was synced with a typed id of a garden the account is no member of any more | Read-only, "no longer shared with you" |
| Phone: 6 gardens, small storage | Each garden's photos follow the 14-day rule as today; only the active garden loads pictures on mobile data |
| A v1 client (tag `v1-final`) | Sees the same routes as before. It lists an archived garden; a write gets 403, which it shows as a refused change |
| A plant moved from one garden to another | Not offered. A plant belongs to its garden; copy by adding it again |

### 8.5 How it is proved

- **Server, the isolation matrix** (PostgreSQL, real app): gardens A and B, users a (owner A), b (editor B), c
  (viewer A), x (no garden). For every route of the OpenAPI export that takes a garden, and for push, pull, media
  intent and download address: each user against each garden. Expected: own data or 403/404, and a pull of A never
  holds a `sync_id` made in B. **A garden route missing in the matrix fails the test.**
- Role rules: last owner, invitation role cap, single use, expiry (the clock is injected), revoke, rate limit.
- **Desktop:** two real libraries in a temporary app-data folder against the seeded stack (`STACK`). Write in A,
  sync, open B, sync. Then: the `sync_id`s of B's tables and A's share nothing but the plant profiles both gardens
  use. The first library's file is byte-identical in its unsent rows before and after the update's first start.
  A re-point of a synced library is refused.
- **Phone:** instrumented, real Room and real sync against the stack (`EMULATOR`, `STACK`): two gardens, switch
  offline, every list and the search show one garden only; two accounts on one phone see nothing of each other.
- **Web:** live specs with two accounts and two gardens: create, switch, invite, join, lower a role, leave, archive.

### 8.6 Risk

High on the desktop and the Server, medium on phone and web. The leak risk is carried by construction (file per
garden, file per account) and by the matrix test, not by care. The desktop's restart on switch is plain but safe.

### 8.7 Slices

| Slice | What | Suite | Size | Starts |
|---|---|---|---|---|
| `G-0` | Desktop picks its garden from a list; a synced library cannot be re-pointed; account guard | PyApp, V1 package | S | now (needs no Server change) |
| `G-1` | Web: a second garden (guard lifted, picker always there, Ctrl+K, per-tab choice) | Dashboard, V1 package | S | now |
| `G-2` | Server: rename, archive, members, invitations, rate limit, the matrix, test users | Server, V2 package | M to L | when `SV1-P05` has made the package |
| `G-3` | Contract step for `G-2`; page contracts of the garden pages on three clients | SharedContracts | M | announced part with `SC2`; export after `G-2` |
| `G-4` | Web: Settings "Gardens", `/join` | Dashboard, V2 package | M | after `G-3` |
| `G-5` | Phone: switcher, all gardens sync, the holes, file per account, create, invite, leave | AndroidApp, V2 package | L | filters and file per account need no Server change; the rest after `G-3` |
| `G-6` | Desktop: library per garden, switch, set up, read-only for a viewer, create and invite | PyApp, V2 package | L | after `G-0`; create and invite after `G-3` |

`G-2` replaces the member part of `SV2-P01`, `G-3` that of `SC2-P03`, `G-4` is `WD2-P02` made larger. See
`QUEUE_LINES.md` for what those three lines keep.

## Point 9: accounts

### 9.1 What exists

- Keycloak is the only identity store; the Server holds a `user_profile` per subject
  `Srv/app/db/models/user.py:8-23` (`email` unique and required `:15`).
- **A user comes into being in one place:** the web sign-in's callback `Srv/app/api/routes/auth.py:142-151`. It needs
  an e-mail claim and makes no garden. **A bearer token of a subject the Server does not know is refused**: 401
  "Unknown OIDC subject" `Srv/app/core/security.py:258-260`. So a new account that signs in first on the phone or
  the desktop cannot work until it has signed in once on the web.
- The household realm `Srv/deploy/household/realm-plantlibrary.json`: `registrationAllowed false`,
  `resetPasswordAllowed false`, no mail server, brute-force protection on, no password policy. Three clients:
  `plantlibrary-dashboard` (confidential), `plantlibrary-android` and `plantlibrary-desktop` (public), all with PKCE.
  The first user comes from the install's `.env`.
- More members today: by hand in Keycloak's console `Srv/deploy/SETUP_GUIDE.md:162-173`.
- The Server has no setting for registration, no administrator and no mail (`Srv/app/core/config.py`, whole file).
- Sign-in: web by the Server's `/auth/login` with `prompt=login` `Srv/app/api/routes/auth.py:78-116`; phone by
  AppAuth in a custom tab (`And/…/AuthRepository.kt:31-40`, `:89-99`, inv.); desktop by the system browser and a
  loopback address (`Py/app/services/auth_service.py:17`, `:80`, `:117`). The login page has one button and no
  "create account" or "forgot password" (`Web/src/pages/login/LoginPage.tsx:107-146`, inv.).
- The desktop's sign-out does not end the Keycloak session (inv.). The phone's does and revokes its token (inv.).
- A new account with no garden: the web sends it to "Create your garden" `Web/src/auth/ProtectedRoute.tsx:72-75`;
  the phone shows an empty picker that points to web or desktop (inv.); the desktop offers nothing.

**Already planned.** `SV2-P01` (wave 3) holds `SV-08`: a user is created on the first valid token. The admin
session designs the state of an account, blocking, removal, a narrow service account and the script that changes a
running realm (`../PL-admin/areas/server.md` 2.4, 2.5, 6.1, 6.5). Nothing plans registration.

### 9.2 What the user gets

- A person with an invitation link creates their own account on a page of the product: name, e-mail, password.
  They are signed in and, when the link names a garden, in that garden.
- The same account signs in on web, phone and desktop. The first sign-in may be on any of them.
- A signed-in user changes their password. A forgotten password is set anew through a one-time link from the
  administrator.
- A user can close their account.

### 9.3 Design

#### Who may register ◆

One Server setting, `registration`, with three values:

| Value | Who gets an account | For |
|---|---|---|
| `invitation` (**default**) | Whoever holds a valid invitation: of a garden (from its owner) or of the server (from the administrator) | A household and its friends. Fulfils the order: a new person registers by themselves, and no stranger can |
| `approval` | Anybody can ask; the account waits until the administrator lets it in | A club |
| `open` | Anybody | Only where the operator has decided to expose the server. Switching it on is their act |

- Reason for the default: without a mail server nobody proves an address, and an open form on a reachable server
  fills with junk accounts and lets a stranger take a known person's address. An invitation link is proof enough
  that somebody inside wanted this person in.
- A garden owner's invitation can create an account. Whether owners may do that is a second setting,
  `owners_may_invite_new_people`, on by default ◆. Off: an owner's link works for existing accounts only, and new
  people need the administrator's.
- The administrator's invitation without a garden, the list of waiting accounts and the switch itself are pages of
  the admin area (ADMIN-LEAD). The settings live in the Server's settings row that design names (`server.md` 6.2).

#### One registration page, Keycloak's own stays off ◆

- **`/join` on the web** (the page of point 8). With a token and no session it offers "Create an account": display
  name, e-mail, password twice. In mode `open` the same form is reachable as `/join` without a token, and the
  sign-in page links to it. In the other modes the sign-in page says "New here? Ask a member for an invitation."
- The Server creates the account in Keycloak through its admin interface with the service account
  `plantlibrary-server` (designed in `../PL-admin/areas/server.md` 2.4: rights `view-users`, `manage-users`,
  `view-events`), creates the `user_profile`, uses the invitation up and adds the membership, in one step that
  either all holds or is taken back.
- The password passes through the Server once, over the same HTTPS as the page. It is never logged or stored; a
  test reads the logs of a registration and finds neither password nor token. Keycloak checks it against the
  realm's password policy and its answer is shown.
- **Password policy** ◆, new in the realm: at least 12 characters, not the e-mail, not one of the last 3. No
  forced mix of character kinds.
- **Why not Keycloak's own registration form:** it cannot ask for an invitation without a custom extension, it is
  open to everybody who reaches the sign-in page, and closing it again needs the right `manage-realm`, which the
  service account must not hold. Keeping `registrationAllowed false` in every mode keeps one door.
- After creation the page sends the person to the normal sign-in. No session is made by the registration itself:
  the sign-in path stays the only one.
- The realm of a running household changes through the admin design's script `deploy/household/realm_step.py`
  (`server.md` 2.5): the service client and the password policy. One script for both programs. `make_env.py` makes
  the client's secret. Without the secret the registration is off and the page says so.

#### A user exists from the first valid token (`SV-08`, brought forward)

- `get_current_user_profile` creates the `user_profile` for an unknown subject from the token's claims (subject,
  e-mail, name), for bearer tokens and the web alike. The phone and the desktop work on a fresh account at once.
- The e-mail is no longer unique in `user_profile` and is refreshed at each sign-in; Keycloak guards uniqueness.
  This closes the 500 the admin design found (`server.md` 2.3).
- The creation passes the admin design's gate (`access_state`, `server.md` 6.1; its line `SV2-P62`): a blocked or
  leaving account is never made anew, and a subject that stands in `removed_account` is refused. In mode
  `approval` an account made by registration starts as `waiting`.
- An account that exists in Keycloak but came by neither invitation nor approval (made in the console by hand) is
  let in as today: the console is the operator's own door.

#### Confirmation without mail

There is none, and none is pretended. The invitation link, or the administrator's yes, is the confirmation. The
e-mail is a sign-in name and a label for other members; the product sends nothing to it. The page says so. When an
operator later sets up a mail server, Keycloak's own verification can be switched on; nothing here blocks it.

#### Password reset

| Case | Way |
|---|---|
| Signed in, wants a new password | "Change password" in Settings on all three clients opens Keycloak's account page (`/realms/plantlibrary/account`) in the browser |
| Forgotten | The administrator makes a one-time reset link (admin area). The person opens `/reset#<token>`, sets a new password, every sign-in of the account ends. Same token rules as an invitation, valid 24 hours |
| The administrator's own | The machine's script (`server.md` 7.2) |

- `resetPasswordAllowed` stays `false`: Keycloak's "forgot password" needs mail.
- No temporary password is built (the admin design's `R-A24`): the link is the only way. The administrator's page
  that makes the link is the admin design's (`SV2-P64`, `WD2-P62`); the redeem is this design's (`SV2-P22`).
- The sign-in page says: "Forgot your password? Ask the person who runs this server."

#### Sign-in and change of account on each client

| Client | Sign-in | Another account |
|---|---|---|
| Web | `/login`, Keycloak's form, always asks for the password | Sign out, sign in. The stored garden choice is kept per subject |
| Phone | Custom tab, as today | Sign out, sign in. The app opens that account's database file (point 8). Nothing of the first account shows |
| Desktop | System browser and loopback, as today. **New:** sign-out also ends the Keycloak session in the browser, else the next sign-in silently takes the same account | Sign out, sign in. A library bound to another account does not sync (point 8); the new account sets up or opens its own |

#### What a new account sees first

- Came with a garden invitation: that garden, with a one-line welcome naming the role.
- Came without: "Create your garden" (a name, one button) or "I have an invitation" (paste the link). The web has
  the first half today; phone and desktop get the same page, so the first sign-in can happen on any client.
- In mode `approval`, before the yes: a page "Your account waits for approval", and nothing else.

#### Removing an account

- **Built once, on the web**, by the admin design's line `WD2-P63` (its `R-A35`): Settings, "Close my account" and
  "Download my data". The page explains what goes and what stays (gardens with other members stay with them; a
  garden where the user is the last owner must get a new owner or be archived first), asks for the password again,
  and files the request.
- **The phone and the desktop link to that page.** They build no form of their own.
- **What happens** is the admin design's removal (`server.md` 6.5): state `leaving`, 30 days in which it can be
  taken back, then the removal. A leaving account keeps three calls on the web (its `R-A31`): see its state and
  fetch its export, sign out, and "Keep my account". Bearer tokens stay refused.
- This design adds only the rule for the last owner (point 8).
- Nothing in a client deletes an account's data on the spot.

### 9.4 Edge cases

| Case | What happens |
|---|---|
| The e-mail is taken | "An account with this e-mail exists. Sign in instead." The invitation stays unused. In mode `open` the same sentence: it tells a stranger that the address is known, which Keycloak's own sign-in does as well |
| Keycloak created the user, the Server's step failed | The Server removes the Keycloak user again; when that fails too, the next try with the same e-mail adopts the half-made account if it has never signed in |
| Two people open one invitation | The first to submit wins; the second sees "no longer valid" |
| The link is opened on a phone | The page works in the phone's browser; afterwards "Open the app and sign in" |
| A v1 phone or desktop with a new account | Works: the first token creates the user |
| Registration while the service secret is missing | The page says "Registration is not set up on this server"; sign-in is untouched |
| Plain HTTP on a home network | Registration and reset pages stay off, as the admin area does (`server.md` AS-D12) ◆: a password would cross the network readable |
| Many tries on the token routes | 429 after 10 in 10 minutes per address |
| A blocked account opens a new invitation | Refused at the gate |

### 9.5 How it is proved

- **Server** against a real Keycloak (the dev stack, `STACK`): register by invitation, sign in with the three
  clients' flows (code and PKCE each), first call with a bearer token of a fresh account, the three modes, the
  half-failed creation, the reset link, the policy's refusal, the logs free of password and token. The realm script
  is run against a realm made from the old file and must reach the new state; run twice it changes nothing.
- **Web:** live specs through the real pages: join with a new account, sign in, land in the garden; a used link.
- **Phone** (`EMULATOR`, `STACK`) and **desktop** (`STACK`): a fresh account's first sign-in creates the user and
  shows the first page; sign-out and sign-in as another account shows nothing of the first.
- Not proved by a machine: that the operator's own Keycloak upgrade and realm step run on their install. The
  script's `--check` prints what it would do; the operator runs it once.

### 9.6 Risk

High. It handles passwords, widens who can get in, and changes a realm that runs. It is kept small by one page,
one door, a default that needs an invitation, and by leaving every administrator's act to the admin design.

### 9.7 Slices

| Slice | What | Suite | Size | Starts |
|---|---|---|---|---|
| `A-0` | A user exists from the first valid token; e-mail not unique, refreshed at sign-in | Server | S | first, in line `SV2-P20`. Needs no contract change |
| `A-1` | Registration: the modes, `/invitations` used for accounts, the Keycloak call, the policy, the reset redeem | Server | M | its own line `SV2-P22`, after the batches of the admin design's ground line `SV2-P61` (realm step, settings row, service client, limiter: built once) |
| `A-2` | Contract step (`SC2-P24`); page contracts of join, reset and first page (`SC2-P21`) | SharedContracts | S | after `A-1` |
| `A-3` | Web: account form on `/join`, `/reset`, hints on the sign-in page, the waiting page | Dashboard | M | its own line `WD2-P23`, after `G-4` |
| `A-4` | Phone: first page for an account without a garden, change password, a link to the web's close-account page | AndroidApp | S | inside `G-5` |
| `A-5` | Desktop: the same, and sign-out ends the Keycloak session | PyApp | S | inside `G-6`; the sign-out repair with `G-0` |

Sharing a garden (`G-2` to `G-6`) does not wait for `A-1`: an invitation joins an account that exists. Until
`A-1` is built, a new account is made in Keycloak's console by the operator, as today.

Close account and the data download are built once, on the web, by the admin design's line `WD2-P63`. They are in
none of the lines of this design.

## What must be added to SC1-P05 and SCGP1-P01

`SC1-P05` is done (SharedContracts `9e4cd51`): the package, `SC2-B01` (contract 1.11.0, pictures) and `SC2-B02`
(1.12.0, facts), both announced and not built yet. Nothing in this design contradicts it. Seven things are missing;
the line `SC2-P20` plans them as further announced steps (1.13.0 on).

| # | Addition | Why | Point |
|---|---|---|---|
| 1 | **A catch-up rule** ◆. A client that learns a new field or entity has already moved its cursor past the changes that carried it (the desktop and the phone skip what they do not know and go on). Rule: each client stores the contract level it reads; when that level rises, it pulls its gardens once more from the start. The pull must be safe to repeat (same version: applied again, no conflict) | Without it, a desktop updated after the Server never gets the picture dates, amounts, codes and objects that passed it. It holds for `SC2-B01` and `SC2-B02` too | all |
| 2 | The word **`label`** in the announced field `organ` of `plant_image`, and the reader's rule "an unknown `organ` is read as not stated". A label picture is never chosen as the plant's picture by the rule of `D-2026-12-24-86` | A label photo must be told from a plant photo. `organ` is announced and not served, so the word costs nothing now | 4, 5 |
| 3 | `plant_event`: `quantity` (a JSON number) and `unit` leave `fields_not_exposed`; the push actions `update` and `delete` | Harvest with amount, undo | 7 |
| 4 | Entity `plant_code` and its two content forms | Tags and codes | 6 |
| 5 | Optional `sync_id` in the body of `POST /plant-profiles` | A plant with a new name, made offline | 4 |
| 6 | Gardens: `archived_at` and `member_count` in the list; rename, archive, restore, members, invitations, lookup, accept; the refusal codes `last_owner`, `garden_archived`, `invitation_not_valid` | Several gardens | 8 |
| 7 | Accounts: the public answer that tells a client the registration mode; the body of the registration call; the reset redeem. The administrator's routes are the admin design's | Accounts | 9 |

`SCGP1-P01` (queued, not started) plans the catalogue as one bundle. To be added to its note, or taken into its
plan by the session that runs it:

1. **The prefix `u-` is reserved** for objects made by users: no shipped object id begins with it, and the
   bundle's check holds that.
2. **The lookup has two sources behind one function** in every client: the shipped bundle, then the garden's own
   objects. `GP2-A` builds the function with the second source empty.
3. **The drawing vocabulary is a schema of the bundle,** not of each client's SVG reader: the primitives and the
   eleven paint roles. The shipped drawings stay SVG files; the schema is what own objects are checked against,
   and what the phone's map will draw from.

## The slices in order of use

Ordered by what the operator can use first, not by layer. The lines are in `QUEUE_LINES.md`.

| Step | What the operator can use | Slices | Waits for |
|---|---|---|---|
| 0, today | The desktop picks its garden from a list and cannot mix two gardens any more | `G-0` | the P0 repair `PY1-B38` |
| 0, today | (no use yet) decisions filed; page contracts and the contract's announced steps planned | Workspace line, `SC2-P21`, `SC2-P20` | nothing |
| 1 | **Phone: a new plant with several photos in 7 taps**, label photos marked | `PH-1` | the phone's V2 package (`AN1-P05`), the phone's open repair batches |
| 1 | Web: a second garden, switch with Ctrl+K | `G-1` | the web's V2 package (`WD1-P04`) |
| 1 | Web planner: nothing is lost on a reload or a short loss of the connection | `PP-2` | the web planner's V2 package (`WGP1-P04`) |
| 2 | **Harvest with amount and undo** on all three; a new name offline on the phone; a fresh account works on phone and desktop first | `HV-1` to `-6`, `PH-2` to `-4`, `A-0` | the Server's V2 package (`SV1-P05`) |
| 2 | **Tags: NFC and QR on the phone, printed labels from desktop and web** | `TG-1` to `-5` | the same |
| 2 | Phone: read a label | `SL-1`, `SL-2` | `PH-1` |
| 2 | Phone: gardens cannot mix, two accounts on one phone are apart, switch in 2 taps | first half of `G-5` | the phone's V2 package |
| 3 | **Share a garden by link; members and roles; create, rename, archive, leave** on web and phone. An invitation joins an account that exists | `G-2` to `G-5`, `A-4` | the Server's V2 package |
| 4 | **Register by invitation; reset link** | `A-1` to `A-3` | `G-2`, and the batches of the admin design's ground line `SV2-P61` |
| 3 | Desktop: a second garden as its own library, switch, create, invite | `G-6`, `A-5` | `G-0`, the desktop's V2 package (`PY1-P12`) |
| planner track | **Align, distribute, guides** on both clients | `AL-0` to `AL-2` | `GP2-A` on each client |
| planner track | The web's and the desktop's remaining gaps | `PP-1`, `PP-3`, `PP-4` | `GP2-A` |
| planner track | **Own objects** from the desktop, placed on the web; then made on the web | `OB-1` to `OB-5` | the catalogue's batches, `GP2-A` |
| later | A picture as an object, SVG import | `OB-6` | `GP2-F` |

**What gives way.**

- On the Server, the order's first batches stand before the picture batches of `SV1-P05`. They are small, and
  phone, web and desktop wait for them.
- On the phone, `PH-1` stands before the design follow-ups `ADM1-P02` and `ADM1-P04` and before every other V2 line.
  The repair batches `AN1-B25` to `AN1-B29` stay in front. The edit of a plant that `AN1-P05` plans (`F4-S1`)
  comes forward with it.
- On the desktop, `G-0` stands directly behind the P0 repair `PY1-B38`. Everything else of the order waits for the
  desktop's V2 packages and so stands behind the V1 lines by itself.
- In the planner, `GP2-A` stays first on both clients. Align comes directly after it, before `GP2-B`.
- Runbook lines that shrink or fall away: `SV2-P01`, `SC2-P03` (keep only "a task created by push"), `WD2-P02`
  (falls away), `AN2-P02` (keeps the photo timeline), `AN2-P03` (loses the harvest), `PY2-P03` (loses the label
  sheet), `PYGP2-P01` and `WGP2-P01` (lose edge snapping), `PYGP2-P04` and `WGP2-P04` (lose align and distribute).

**The longest wait** is the desktop's second garden: it needs the desktop's V2 package, which the runbook's line
`PY1-P12` creates, and that line requires `PY1-P06`. Both are plan acts; `PY1-P06` stands open near the front of the
desktop's queue. Queue `PY1-P12` now, so that the package exists as soon as `PY1-P06` is done.

