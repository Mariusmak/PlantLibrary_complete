# Garden planner — code and capability review (area `GP`)

Path shorthand used below: `PY/` = `PlantLibrary_PyApp/app/`, `PYG/` = `PlantLibrary_PyApp/app/gui/garden_plan/`,
`VIEW` = `PlantLibrary_PyApp/app/gui/views/garden_plan_view.py`, `WEB/` = `PlantLibrary_Dashboard/src/pages/garden-plan/`,
`SC/` = `PlantLibrary_SharedContracts/`, `SRV/` = `PlantLibrary_Server/app/`.

## Read

**Commits:** PyApp `fea9084`, Dashboard `9e42a4f`, Server `6482775`, SharedContracts `7480e95`, superproject `eea2994`.
PyApp has a running session's changes; no planner file was among them when I checked, except that `sync_service.py` was read at `HEAD`.

- **Desktop, whole:** `tools.py`, `scene.py`, `items.py`, `symbols.py`, `commands.py`, `inspector.py`, `library_panel.py`, `elements_list.py`, `garden_plan_view.py`, `garden_plan_service.py`, `plan_catalogue.py`, the models. **In parts:** `plan_repo.py` (150–1083), `garden_list.py`, `plant_panel.py`, `setup_dialog.py`, `plan_geometry.py`, `sync_service.py`.
- **Web, whole:** `PlanCanvas.tsx`, `edit.ts`, `useEditActions.ts`, `useCommands.ts`, `useGesture.ts`, `placement.ts`, `sprite.tsx`, `catalogue.ts`, `library.ts`, `machine.ts`, `shapes.ts`, `GardenPlanPage.tsx`, `Inspector.tsx`, `LibraryPanel.tsx`, `PlantPanel.tsx`, `SidePanel.tsx`, `ElementsList.tsx`, `PlanSettings.tsx`, `HoverCard.tsx`, `layerPrefs.ts`. **In parts:** `gesture.ts`, `viewport.ts`, `layers.tsx`, `EditOverlay.tsx`, `stack.ts`, `AreaForm.tsx`, `garden-plan.css`, `areas.ts`.
- **Server:** `plan_validation.py`, `routes/plans.py`, `schemas_plan.py`, `models/plan.py`; `registry.py` by search only.
- **Contracts and design:** `plan_elements.json`, its schema and its test, the enums of `plan_shape.schema.json`, the `plan-symbols` manifest and one SVG, the names of the 46 geometry cases, the web page contract by search.
- **Design documents:** 01_REQUIREMENTS and 02_PROPOSAL (§2–§4, §7–§11); `STATE.md` of the four closed packages; findings in the PyApp and Dashboard journals; the performance evidence; recorded screenshots of the validation packs.
- **Android:** the entities and `PullRunner.kt` at `HEAD`.

**Not read:** `hover_card.py`; web `GardenList.tsx`, `chips.ts`, `model.ts`, `freePoint.ts` (searched only); the desktop page contract; the real app on screen (GUI statements come from code and recorded screenshots, not from a run); Server apply paths line by line; the desktop conflict dialog's code.

**Run (scratch in `.tmp/audit-2026-12-24/planner/`, no tracked file touched):** six offscreen desktop probes and two web probes against the real view and page. Findings marked "**run**" were confirmed that way.

## Findings

### GP-01 Web: a self-crossing outline is saved, and the desktop then fails on it
- place: WEB/tools/machine.ts:121-128 (`if (isFillTool(state) && points.length >= 3) { return { … done: { kind: "polygon" …`) checks only the count; SRV/sync/plan_validation.py:127-135 `_points` checks only the form; PYG/inspector.py:361 `self.measure_value.setText(f"{geo.polygon_area(outline):.2f} m²")` and PYG/garden_list.py:80 call a function that raises `InvalidPolygonError`.
- effect: **run**, both halves. The web sent `[[-2,-2],[2,2],[2,-2],[-2,2]]`. On the desktop, selecting an area with such an outline raises an uncaught exception: the Inspector does not open, so the area cannot be repaired there. The web shows no size and no reason.
- change: (1) web: refuse with the desktop's words ("The outline touches or crosses itself.") at finish, vertex drag and insert; `isSimplePolygon` already exists (WEB/geometry/areas.ts:78). (2) Server: the same rule in `validate_shape`. (3) desktop: the two callers show "no size: the outline crosses itself" instead of raising. (4) add validity cases to the shared geometry vectors.
- size: M      priority: P0      confidence: high
- covered by: nothing found

### GP-02 Desktop: arrow-key nudge is applied to the wrong element
- place: PYG/tools.py:1611-1618 `flush_nudge` → `self.move_selection(dx, dy)`, which reads the selection at flush time; the only early flush is VIEW:652 (leaving edit mode).
- effect: **run**. Nudge a bench, select a bed within 600 ms: the bed moved (5.0 → 5.5 m) and the bench did not. An area carries its plants, so a whole bed can shift unnoticed.
- change: store the keys with the burst and flush it in `set_edit_selection`, on mouse press, before undo and redo, and before every other gesture.
- size: S      priority: P0      confidence: high
- covered by: nothing found

### GP-03 Desktop: Ctrl+Z right after a nudge undoes the step before it, then saves the nudge
- place: PYG/tools.py:1611 (the same missing flush); undo action at VIEW:379-382.
- effect: **run**. Drag 15 → 17 m, nudge, Ctrl+Z: the result is 15.5 m. The drag is lost, the nudge stays, and the new gesture clears Redo.
- change: with GP-02: Undo flushes first, then undoes the nudge.
- size: S      priority: P0      confidence: high
- covered by: nothing found

### GP-04 Web: quick successive gestures are drawn back and then overwrite each other
- place: WEB/commands/useCommands.ts:249-253 `const next = queue.current.then(work, work);`. The optimistic update runs only when a step's turn comes (WEB/data/gesture.ts, `runGesture`), but its payload is built at once from the cache (WEB/canvas/useEditActions.ts, `move`: `const aggregate = read();`).
- effect: **run**, with 600 ms per save. Drags 2 and 3 snapped back on screen until drag 1 was saved. A further drag of the same item starts from the stale place, so one of the two moves is lost. On a slow link the planner feels broken.
- change: apply each step to a local optimistic aggregate at once and queue only the sending; on a failure, rebuild the aggregate from the last saved state plus the steps still queued.
- size: M      priority: P1      confidence: high
- covered by: nothing found

### GP-05 Desktop: Escape during a drag leaves the item drawn where it is not
- place: PYG/tools.py:716-718 (`if self._points or self._drag is not None …: self.cancel_drawing()`) and :507-515: `_drag` is cleared, item positions and `_preview` are not.
- effect: **run**. The bench stayed drawn 2 m right and 1 m down of its stored place until the next reload. The user plans against a wrong picture.
- change: `cancel_drawing` restores positions and overlay from `_preview`.
- size: S      priority: P1      confidence: high
- covered by: nothing found

### GP-06 Web: Escape cancels only a plant drag; a shape's move, resize or rotate is still saved
- place: WEB/canvas/PlanCanvas.tsx:1180 `if (current?.type !== "move" || !current.moved || translated.current.length === 0) return false;`; line 1294 then only clears the selection.
- effect: Escape looks accepted, but the release writes the change.
- change: Escape ends any `editDrag`, clears the preview and the guide, and makes the release send nothing.
- size: S      priority: P1      confidence: medium (read, not run; one page test would confirm it)
- covered by: nothing found

### GP-07 Desktop: Delete removes a locked element
- place: PYG/tools.py:1957-2007 `delete_selection` never reads `is_locked` (move does, :1339 and :1379).
- effect: **run**. A locked bench, selected from the Elements list, was gone after Delete. The web keeps it (`if (shape && !shape.isLocked)`, WEB/canvas/useEditActions.ts, `remove`).
- change: skip locked shapes and say "Unlock it first"; the same check in `reorder`.
- size: S      priority: P1      confidence: high
- covered by: nothing found

### GP-08 Desktop accepts edits the Server will always refuse
- place: PY/services/garden_plan_service.py:566-606 `_check` tests only outline validity and position pairs; the Server also has extent (SRV/sync/plan_validation.py:315-322), 300 areas and 1,500 other shapes (:351-359), 500 points, text and size limits. A refused row stays `FAILED` ("keep, never drop", `sync_service.py` push).
- effect: **run** for the extent: x = 500 m on a 20 m plan was saved. Offline work looks saved and never reaches the other devices.
- change: port the Server's limits into `_check`; pin them with shared cases in `api-examples/`.
- size: M      priority: P1      confidence: high
- covered by: nothing found

### GP-09 A location deleted on the Locations page leaves its outline on the plan
- place: PY/db/repositories/location_repo.py:154-161 `session.delete(location)` only; the planner's own delete (`plan_repo.py:938`) removes the outline too.
- effect: a nameless outline stays. By the `PYGP1-B21` journal, its scene key is read as a location id, so an act on it could reach another area with that id (not driven there or here).
- change: one delete rule in the repository, used by both pages, and a repair for outlines already orphaned.
- size: S      priority: P1      confidence: medium (from the journal and the code; not run)
- covered by: proposed in `journal/2026-12-23_pygp1-b21.md`; no row found

### GP-10 Desktop: a plant dragged out of every area keeps its old area
- place: PYG/tools.py:1564-1566 `if area is not None and area != plant.record.garden_location_id:`; a drop from the list sets no area, and so does the web's move (WEB/canvas/placement.ts, `rehomeMoves`).
- effect: the same drag gives different records on desktop and web; amounts per bed differ. `GP-PLC-07` asks for "Not in an area".
- change: drop the `is not None` condition; add the case to the shared vectors.
- size: S      priority: P1      confidence: high
- covered by: nothing found

### GP-11 The web canvas has no height of its own and is small on common screens
- place: WEB/garden-plan.css:179-184 `.plan__svg { inline-size: 100%; block-size: auto; }` with `aspectRatio` from the plan (WEB/canvas/PlanCanvas.tsx:1796); three wrapping columns at :31-71.
- effect: width alone decides the height. A wide plan becomes a low strip (about 390 × 240 px at 1280 px in the recorded evidence); a deep plan (10 × 40 m) runs several screens down. There is no full-screen view.
- change: the stage takes the free viewport height (`block-size: calc(100dvh - header)`), with collapsible side panels and a full-screen button; the viewport maths already handles letterboxing.
- size: M      priority: P1      confidence: high
- covered by: nothing found

### GP-12 Placing several elements is a round trip each time, on both clients
- place: PYG/tools.py:849 `self.view.disarm_library()` with VIEW:920 `self.edit_dock.setCurrentWidget(self.inspector)`; WEB/tools/machine.ts:183 `return { ...state, armed: null, done: …` with WEB/GardenPlanPage.tsx:239 `if (targets.length > 0) setSideTab("inspector");`.
- effect: ten stepping stones need ten returns to the Library tab. With 100 objects this becomes the main friction.
- change: keep a tile armed while Shift is held or "Place several" is on; do not switch the tab while a tile is armed.
- size: S      priority: P1      confidence: high
- covered by: nothing found

### GP-13 Plants are dots without a name on both clients
- place: PYG/items.py:784-798 and WEB/canvas/layers.tsx, `PlantMarker` (`const detailed = plant.diameterM * pixelsPerMetre >= SCREEN.glyph;`): glyph and "×n" only when the footprint is wider than the glyph; no name is drawn anywhere.
- effect: with the 0.3 m default spread a bed reads as identical white dots; the user must hover over each one. The plan cannot be read or printed as a planting plan.
- change: a "Plant names" layer with collision handling and leader lines, on when the zoom allows it; amount and status visible at every zoom.
- size: M      priority: P1      confidence: high
- covered by: nothing found (leader lines are "later" in GP-EDT-16)

### GP-14 What is drawn cannot be corrected: label text, line width, kinds, text size, height
- place: PYG/inspector.py:85-97 lists every signal: no text, width or kind; `text_size` is always `"m"` (PYG/tools.py:1186) and is not read when drawing (PYG/items.py:541). WEB/panels/Inspector.tsx edits label text, but no line width, surface kind, line kind, text size or `relative_height_m`.
- effect: a typing error in a desktop label means delete and redraw. A 1.2 m path cannot be made: every line has its kind's default width. The contract and the Server already hold all these fields.
- change: add the fields to both inspectors; no contract change is needed.
- size: M      priority: P1      confidence: high
- covered by: nothing found

### GP-15 Moving snaps the centre only, so beds cannot be set edge to edge
- place: PYG/tools.py:1401-1410 `_reference` returns the shape's centre; WEB/canvas/PlanCanvas.tsx:946 `reference: centreOf(edit.aggregate, target) ?? point`. Targets are grid points and vertices only (WEB/canvas/edit.ts:138-145).
- effect: two beds of odd widths never meet exactly. `GP-EDT-07` also asks for edges.
- change: snap the moving box's corners, edges and centre against the others' edges and centres, with guides and distance chips; shared vectors for the rule.
- size: M      priority: P1      confidence: high
- covered by: nothing found

### GP-16 The web's plant library shows 50 species and does not say so
- place: WEB/panels/PlantPanel.tsx:33 `LIBRARY_LIMIT = 50`, :92-94 (a request for each typed character; no "more"); :184 every row draws the unknown glyph, and the ghost uses the unknown spread.
- effect: with more than 50 species the rest seem missing until the user searches. A tree is dragged as a 0.3 m dot.
- change: paging or "50 of 312, search for more", a debounce, and habit and spread in the list answer.
- size: S      priority: P1      confidence: high
- covered by: nothing found

### GP-17 The desktop reads the element catalogue from a sibling checkout at run time
- place: PY/services/plan_catalogue.py:21-24 `SHARED_CONTRACTS_DIR = (Path(__file__).resolve().parents[2].parent / "PlantLibrary_SharedContracts")`.
- effect: outside this folder layout (an installed or packaged app) `CatalogueUnavailableError` is raised where the planner needs the catalogue. The drawings come from another copy (`design/assets`), so a symbol added to the catalogue before the design re-pin shows as the fallback box in the palette.
- change: ship the catalogue inside the app, generated with the design pin; a test proves it equal to the contract.
- size: S      priority: P1      confidence: high (path); medium (packaged effect: no `.spec` file exists to run)
- covered by: nothing found

### GP-18 Adding one symbol is a design release and a contract release, copied by hand
- place: SC/tests/contract_validation/test_plan_elements.py `assert len(CATALOGUE["symbols"]) == 30`; PlantLibrary_PyApp/tests/services/test_garden_plan_service.py:210 the same; the same facts are typed in `manifest.json`, `plan_elements.json` and `design/gallery/fixtures/plan-elements.json`.
- effect: about 30 files for one symbol (Part 4), though the drawing code is already generic. This is what holds "many more objects" back.
- change: one source line and one SVG per symbol, the rest generated; no count in tests; see Part 4.
- size: M      priority: P1      confidence: high
- covered by: nothing found

### GP-19 Desktop: the box around a selected plant is about 120 px wide
- place: PYG/tools.py:425-432 uses `sceneBoundingRect()`; a marker's bounds include the hit area and spare room (PYG/items.py:679-696).
- effect: the box hides the neighbours (screenshot `desktop_plan_three-placed.png`).
- change: a ring at the footprint, no box, for a plant.
- size: S      priority: P2      confidence: high
- covered by: nothing found

### GP-20 Desktop: the garden list cuts names to a few letters
- place: PY/gui/widgets/location_tree.py:81-82: column 0 `Stretch`, column 1 `ResizeToContents`; the amount text is long (PYG/garden_list.py, `amount_text`: "1 plant · none planned").
- effect: rows read "Bed s…", "To…", "En…" in the recorded screenshots.
- change: show "1" or "×3 · 2 planned" in the second column, the long form in the tooltip and the accessible text.
- size: S      priority: P2      confidence: high
- covered by: nothing found

### GP-21 The outline cannot be changed after setup, and "Outside the garden" is promised but not drawn
- place: VIEW:1177 is the only place that turns `boundary_mode` on; WEB/GardenPlanPage.tsx:921 likewise. The words "Outside the garden" occur only in the help texts (PYG/setup_dialog.py:51, WEB/panels/PlanSettings.tsx:29).
- effect: a wrong first outline stays unless the plan is deleted. After shrinking the plan the old outline stays larger than the ground, and nothing marks what lies outside.
- change: "Redraw outline" and "Use the rectangle" in settings; mark outside elements in the list and on the plan.
- size: M      priority: P2      confidence: high
- covered by: nothing found

### GP-22 Desktop: settings changes and deletes have no undo
- place: VIEW:1205-1217 `_save_settings` writes directly; delete plan and delete location show no Undo (VIEW:1508). The web makes settings a step (`settingsCommand`).
- effect: a wrong grid or size, or a deleted location, must be rebuilt by hand.
- change: put settings on the undo stack; let a deleted plan be restored for a time.
- size: M      priority: P2      confidence: high
- covered by: nothing found

### GP-23 Desktop: undo of "Draw area" deletes the location even if it was used since
- place: PYG/commands.py:254-257 `if step.entity == "garden_location" and step.action != "update": if current is None: return step; continue`: only existence is checked.
- effect: tasks, a new name or plants given to the area on another page are lost, or lose their place, without a word.
- change: compare the location's fields and its references before the undo; otherwise remove only the outline and say so.
- size: S      priority: P2      confidence: medium (read; a test that renames the location between draw and undo would confirm it)
- covered by: nothing found

### GP-24 Desktop: every gesture rebuilds the whole page
- place: VIEW:816-878 `perform` → `reload_scene` → `refresh_data` (VIEW:525): plan load, scene clear and refill, both lists, and all library profiles (VIEW:1536).
- effect: the cost of one nudge grows with the garden. Recorded: opening the bound plan takes 0.38 s; that is roughly what each gesture repeats. The gesture-save test is often red under load (journals of `PYGP1-B18` to `-B23`), for a disk-flush reason.
- change: apply the gesture's records to the view model and touch only the changed items.
- size: L      priority: P2      confidence: medium (time per gesture on the bound plan not measured)
- covered by: nothing found

### GP-25 Touch: no pinch zoom, and a finger on the plan never scrolls the page
- place: WEB/canvas/PlanCanvas.tsx:397 holds one pointer only; garden-plan.css:183 `touch-action: none`; editing is off below the compact width (`NARROW_REASON`). Desktop: no gesture handler in PYG/scene.py; the wheel always zooms (:1211).
- effect: on a tablet zoom works only by buttons; in edit mode the view cannot be moved while drawing without changing the tool.
- change: two-pointer pan and zoom on both; Space or the middle button pans in every tool.
- size: M      priority: P2      confidence: high
- covered by: nothing found

### GP-26 Layers differ between the clients and cannot be locked
- place: PYG/scene.py:81 `LAYERS = ("grid", "labels", "symbols", "plants")`; WEB/canvas/layerPrefs.ts:19-26 has six, with areas and surfaces as one.
- effect: areas, surfaces and lines cannot be hidden on the desktop, footprints on neither. Without a layer lock, surfaces are caught while planting.
- change: one shared layer list (background, surfaces, areas, lines, elements, footprints, plants, names, labels, grid), each with show and lock.
- size: M      priority: P2      confidence: high
- covered by: nothing found

### GP-27 Desktop: no sun, soil or description on an area
- place: PY/gui/dialogs/location_dialog.py:272 (only name, type, parent, order and kind are read back); the web form has Sun, Soil and Soil pH (WEB/panels/AreaForm.tsx).
- effect: "Needs full sun · Bed south: part shade" can only come from data entered on the web (`GP-AREA-09`).
- change: the same fields in the desktop dialog.
- size: S      priority: P2      confidence: high (no occurrence of sun, soil or description in the file)
- covered by: nothing found

### GP-28 Smaller desktop defects
- place: PYG/tools.py:556 with :1308 (the ruler's start is not snapped, its end is); VIEW:1083-1094 `_inspector_resize` ignores `aspect_locked`; PYG/symbols.py:55 `lru_cache(maxsize=128)` holds 64 symbols in two themes; tool rail without icons or visible keys (PYG/tools.py:173-187).
- effect: wrong first measuring point; a round tree can become an oval; with 100 symbols the cache throws drawings away and reads them again; tools are slow to recognise.
- change: snap both ends; keep the ratio as the web does; size the cache by the catalogue; icon, name and key per tool.
- size: S      priority: P2      confidence: high
- covered by: nothing found

### GP-29 Web: surfaces, lines and labels are out of the keyboard's reach on the canvas
- place: WEB/canvas/PlanCanvas.tsx:444-468: the roving items are areas, symbols and plants only; lines and labels are `aria-hidden` in `layers.tsx`.
- effect: they are reached only through the Elements list, and arrow nudging needs a focused item (:1274), so they cannot be nudged at all.
- change: in edit mode include every drawn kind; let the arrows act on the selection.
- size: S      priority: P2      confidence: high
- covered by: nothing found

### GP-30 A new tool means edits in about ten files, and rules exist twice
- place: PYG/tools.py (2,043 lines, one `EditController` with branches per tool in press, move, release, preview and finish); WEB/canvas/PlanCanvas.tsx (2,031 lines).
- effect: a row tool or a dimension tool touches `tools.py` and `garden_plan_view.py`; `machine.ts`, `shapes.ts`, `EditOverlay.tsx`, `PlanCanvas.tsx`, `useEditActions.ts` and `ToolRail.tsx`; and two page contracts, plus tests. Resize, vertex insert, z-order, overlap, enclosing area, re-homing and copying are written twice with no shared case.
- change: one class or module per tool (press, move, release, preview, finish, options) behind a registry, before new tools are added; extend the shared vectors to those rules.
- size: L      priority: P2      confidence: high
- covered by: nothing found

### GP-31 Web: changes from another device stay unseen while the plan is open
- place: WEB/data/usePlanAggregate.ts:16-18 `staleTime: Infinity,` and `refetchOnWindowFocus: false,`
- effect: a plan left open in a tab shows the old state until a reload or a conflict; the user plans against it and then meets "changed on another device", which drops the step.
- change: refetch on focus and on entering edit mode when no gesture is open or queued.
- size: S      priority: P2      confidence: medium (read, not run)
- covered by: nothing found

### GP-32 Conflict messages do not name what changed, and the desktop review shows no picture
- place: WEB/commands/useCommands.ts:226 `conflictText(command.item)` uses the step's item, so a step over several records reads "2 items was changed on another device"; the desktop review (validation `PYGP1-B22_conflict-review.md`) lists raw fields ("Position x 15.0 / 13.0").
- effect: the user cannot tell which element differs or where it lies.
- change: name the record the Server returned; show both places on a small map (the "visual conflict preview" of GP-SYNC-04).
- size: M      priority: P3      confidence: medium (desktop part from screenshots)
- covered by: web wording proposed in the Dashboard journal `2026-12-23_wgp1-b12.md`; no row found

## Quick wins

| Finding | Files | Change | Done when |
|---|---|---|---|
| GP-02, GP-03 | `PYG/tools.py`, `VIEW` | the burst keeps its keys; flush before selection, press, undo, redo | the two probes pass as tests: the bed stays, and the bench goes back to 17.0 m |
| GP-05 | `PYG/tools.py` | `cancel_drawing` restores positions | after Escape the drawn place equals the stored one |
| GP-06 | `PlanCanvas.tsx` | Escape ends every edit drag | Escape, then release, sends no batch |
| GP-07 | `PYG/tools.py` | locked shapes are skipped | Delete on a locked bench leaves it and says why |
| GP-09 | `location_repo.py`, `plan_repo.py` | one delete rule | deleting a drawn location on Locations leaves no outline |
| GP-10 | `PYG/tools.py` | no area outside every area | desktop and web write the same record for the same drag |
| GP-12 | `PYG/tools.py`, `VIEW`, `machine.ts`, `GardenPlanPage.tsx` | the tile stays armed on request | five stones with five clicks |
| GP-16 | `PlantPanel.tsx` | count, "more", debounce | 60 species: the 51st is reachable without a search |
| GP-17 | `plan_catalogue.py`, a packaged copy | catalogue ships with the app | the planner opens with no sibling checkout |

GP-01 is P0 but size M; its desktop part alone (two guarded callers) is a quick win.

## Notes for the lead

### Part 1 — capability matrix

"C+S" = contract and Server. "—" = not a matter for that column.

| Capability | Desktop | Web | C+S |
|---|---|---|---|
| Plan size | yes, 1–500 m | yes, 1–500 m | yes |
| Units | metres only | metres only | metres |
| North | yes | yes | yes |
| Garden outline | partial: at setup only | partial: at setup only | yes |
| Several plans per garden | no | no: takes the first | no: unique index, `409` |
| Rectangle, ellipse, polygon | yes | yes, but polygon unchecked (GP-01) | yes; validity unchecked |
| Freehand, curve, Bezier | no | no | no: points only |
| Lines | 6 kinds, default width | 6 kinds, default width | 6 kinds, width 0.02–10 m |
| Move | yes | yes | yes |
| Resize | 8 handles, one item at a time | 8 handles, one item | yes |
| Rotate | handle and field; a line by field only | handle and field | yes |
| Vertex edit | drag, insert, delete | drag, insert, delete | yes, up to 500 points |
| Duplicate, copy, paste | yes for shapes and areas; not plants, no cut | the same | — |
| Copy an area with its plants | no | no | — |
| Multi-select | Shift+click, band (full containment); no Ctrl+A | Shift+click, band (centre inside) | — |
| Group, align, distribute | no | no | no field |
| Lock | per element; Delete ignores it (GP-07) | per element | yes |
| Z-order | yes, in the layer | yes, in the layer | yes |
| Nudge keys | yes, with GP-02 and GP-03 | yes; not lines, surfaces, labels | — |
| Snap: grid, vertices | yes, centre only | yes, centre only | grid step stored |
| Snap: edges, centres, equal spacing | no | no | — |
| Snap: angle | 15° with Shift | 15° with Shift, rotation only | — |
| Ruler | two points, temporary | path of points, temporary | no |
| Area, length | inspector and while drawing | inspector and while drawing | — |
| Perimeter | no | no | — |
| Dimension lines kept on the plan | no | no | no kind |
| Labels | create; text not editable | create, edit text | text, s/m/l |
| Layers | 4 toggles, no lock | 6 toggles, no lock | — |
| Symbols | 30, SVG asset, stretch, rotate, ratio lock | the same | any id by pattern |
| Surfaces | 12 kinds; kind fixed after drawing | the same | 12, fixed list |
| Area = `garden_location` | yes; make, unmake, delete | yes; make, unmake; no delete here | one outline per location, 300 per plan |
| Place a plant | drag, or "Place on plan…" (needs an area) | the same | position and plan on the plant |
| Amount | one marker with ×n | the same | `quantity` |
| Drawn diameter | own value, else profile spread, else habit | the same | 0.05–50 m |
| Growth over years | no | no | no |
| Spacing guides, rows, grid, fill an area | no | no | no |
| Plant panel | all species, search | 50 species, search (GP-16) | list with limit |
| Filters in the plant panel | no | no | — |
| Garden list in step with the plan | yes | yes | — |
| View and edit mode | yes | yes; edit needs a wide window | roles |
| Hover card, open plant page, Back | yes | yes | — |
| Undo, redo | unlimited per session; not settings, not deletes | 100 per session; settings too, not delete plan | — |
| Undo after a conflict | whole history cleared | that step dropped | — |
| Autosave | each gesture | each gesture | batch, all or nothing, idempotent |
| Offline editing | yes | no: editing ends | — |
| Conflicts | review dialog, raw values, no picture | toast, reload | base versions |
| Background image, tracing | no | no | designed (§7), not built |
| Sun and shade on the plan | no | words in the card only | sun per location |
| Season, bloom on the plan | no | no | not in the aggregate |
| Companion and spacing warnings | no | no | no |
| Crop rotation, bed history | no | no | no removed date |
| Irrigation | water symbols only | water symbols only | no |
| Elevation, slope | "hill" surface, height not editable | the same | `relative_height_m` on a hill |
| Print, PNG, SVG, PDF, CSV | no | no | no |
| Import, templates, example garden | no | no | no |
| Keyboard | tools by letter, focus by arrows, Ctrl+arrows pan | the same, less GP-29 | — |
| Zoom, pan, fit | yes | yes | — |
| Minimap | no | no | — |
| Touch | no | one finger; no pinch | — |
| Translation | no (English literals) | no (English literals) | — |

**Performance, recorded** at 60 × 40 m, 2,000 plants, 1,800 shapes:
- **Desktop, real window:** p95 frame 25–27 ms panning, 27–28 ms zooming, 19–20 ms dragging, against 33.3 ms (`PYGP1-B06_walkthrough.md` §12).
- **Web:** first draw 0.49 s, pan 57–60 fps, zoom 55 fps, drag 52 fps (`WGP1-B06-20261205`, which records medians); other recorded runs go to 0.80 s and 38 fps in a drag (bound 2 s and 30 fps).
- The number of items at which either falls below 30 fps was never measured.

**Android:** no planner, as decided. It pulls locations (name, parent, type, order) and plants with `garden_location_sync_id`, but `PlantInstanceEntity` has no plan id, coordinates or diameter, and `PullRunner` has no case for `garden_plan` or `plan_shape`. "This plant is in Bed south" needs no new data. A read-only map needs two new tables, four plant columns, their pull cases and a fresh pull of older records.

### Part 2 — GUI friction in one list

GP-11 (small web canvas), GP-12 (placing), GP-13 (nameless plants), GP-14 (nothing to correct with), GP-19, GP-20, GP-21, GP-26, GP-28. Also seen in recorded screenshots, without a finding of their own:
- **Desktop:** the header line wraps at about 230 px; toasts cover the Inspector and cut their own Undo button; the "Elements" tab is cut to "Eleme"; surface patterns turn into uneven stripes at low zoom because the tile brush scales with the scene (PYG/symbols.py:153-172). The `PYGP1-B19` journal records that the Area and Surface options narrow the canvas from 447 to 155 px at 1280 × 800 and that nobody has asked whether they belong there.
- **Web:** "Zoom out" and "Zoom in" as words; reasons such as "Nothing to undo yet." push the header; list rows are three to four lines high because each act is a full button; the library's sections start closed, so no element is visible until one is opened.

### Part 3 — shared rules

The 46 shared cases cover frame, point in polygon, innermost area, snap, rotation, polygon area, line length, free point and outside-own-area. They do not cover resize of a rotated shape, vertex insert and hit, overlap, enclosing area, the moving set, re-homing (GP-10 differs), z-order, or the Server's limits. A failed web save rolls the drawing back and leaves only a toast with Retry (it stays until closed); after a reload the drawing is gone.

### Part 4 — what "many more objects" needs

**Is drawing generic?** Yes, for symbols in both clients. The web builds its sprite from every file (`import.meta.glob(".../plan-symbols/*.svg")`, WEB/canvas/sprite.tsx:12); the desktop reads `<id>.svg` (PYG/symbols.py:55-62). The Server checks only the id's form. **No client or Server code changes for a new symbol in an existing category.**

**Files to add one symbol today: about 30.** Six carry real content and are edited by hand: the SVG, `manifest.json`, `plan_elements.json`, the gallery fixture `plan-elements.json`, and the count of 30 in two tests. The rest is release work, estimated from the last design steps (10 to 13 files each in SharedContracts, 11 to 16 per Dashboard re-pin):

| Where | Files | Count |
|---|---|---|
| SharedContracts | SVG, `manifest.json`, `plan_elements.json`, count test, gallery fixture, `plan-elements.html` (drawings inlined), `index.html`, decision record, `DESIGN_VERSION.md`, `semantic-roles.json` (version), `CONTRACT_VERSION.md` | about 11 |
| PyApp | copies of the design files, the pin in `CONSUMED_DESIGN.md`, regenerated tokens, count test | about 10 |
| Dashboard | the same without the count test | about 9 |
| Android | the design copy, if its pin follows | about 9 more |

**What is hard-coded:**
- **Categories:** free in the web (from the manifest). On the desktop `CATEGORY_NAMES` (PYG/library_panel.py:58) only improves the wording; an unknown category still shows.
- **Surface and line kinds are not data-driven.** One new kind needs the Server lists (`plan_validation.py:46`), two enums in `plan_shape.schema.json`, the catalogue, `semantic-roles.json`, tokens, a drawn pattern in `symbols.py` `_draw_pattern`, and on the web `sprite.tsx`, two or three tables in `catalogue.ts` and CSS classes.
- **Parametric objects do not exist.** Every symbol is one SVG stretched to width × depth: a 6 m greenhouse has the same panes, only wider. A fence is a dash pattern, a path has one width, a tree symbol has no link to canopy or species.

**A catalogue for 100 and more:**
1. One source: `plan_elements.json` holds id, name, category, search words, default, smallest and largest size, ratio lock, layer, and how it scales. The manifest, the gallery fixture and the element sheet are generated from it.
2. Tests check rules (every id has a drawing, sizes in range), never a number.
3. The catalogue and drawings ship as one versioned bundle that each client copies with one command, separate from the design version, so new objects need no token re-pin. This changes design governance and is the operator's decision.
4. A small set of scaling modes in the entry: `stretch` (today), `tile` (repeat a unit along the length: fence, pergola, steps), `nine-slice` (keep frames and corners: raised bed, greenhouse, shed), `radial` (tree with canopy and trunk). Each mode is written once per client; after that an object is one SVG and one entry.
5. Optional properties (height, material, volume, "is a plant") need one JSON field on `plan_shape`; that is a contract change.
6. The palette needs pictures at first sight, favourites, recent items and search by synonyms before it holds 100 tiles.

### Requirements marked "later" or not built

GP-SET-06 example garden · GP-LIB-09 "Make this a plant" · GP-LIB-10 more symbols and categories · GP-EDT-06 and GP-AREA-02 curved edges · GP-EDT-16 leader lines · GP-EDT-17 group, align, distribute, row tool · GP-PLC-13 companion warning · GP-PLC-14 rows, drifts, fill · GP-LST-11 list filter · GP-INF-10 due here, grew here, room left · GP-MEA-02 imperial · GP-MEA-08 dimension lines and levels · GP-BG-01 to -05 background image · GP-EXP-01 to -03 PNG/SVG, CSV, print/PDF · visual conflict preview (GP-SYNC-04) · several plans per garden (02 §2.2: only the unique index stands in the way). Built only in part: GP-EDT-07 (no edge snap), GP-DS-08 (layers), GP-AREA-09 on the desktop, GP-PLC-07 on the desktop.

### Suggested order

1. GP-01 to GP-10: faults, before anything is added.
2. GP-30's tool registry and Part 4's catalogue: they decide the cost of all that follows.
3. GP-11 to GP-16: the better GUI.
4. New abilities by value: export and print, background image, rows and fill with spacing, dimension lines, growth and season view.

Already owned elsewhere: uploading a desktop library's plans in the first sync is `PY-V1-REFDATA-01` (`PY1-B28`, open, in work now).
