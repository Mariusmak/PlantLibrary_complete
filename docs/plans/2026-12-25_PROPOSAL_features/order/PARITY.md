# PARITY — the garden planner on the desktop and on the web

Point 1 of the operator's order. Every function of the desktop's planner against the web's, read from both sources.

- Desktop: PyApp working tree at `1f47bad`. `VIEW` = `app/gui/views/garden_plan_view.py`, `GP/` = `app/gui/garden_plan/`,
  `SVC` = `app/services/garden_plan_service.py`; paths relative to `PlantLibrary_PyApp/`.
- Web: Dashboard working tree at `45e3051` with the open work of `WGP1-B14`. `P/` = `src/pages/garden-plan/`; paths
  relative to `PlantLibrary_Dashboard/`. Fourteen planner files were being changed while they were read: a line number
  may have moved by a few lines.
- Read from code, not from a run. The two inventories with every file:line are `raw/desktop_planner_inventory.md` and
  `raw/web_planner_inventory.md`.
- Verdict: **same**; **web partly** or **web missing** (the web is behind); **desktop partly** or **desktop missing**
  (the desktop is behind); **both missing**.
- "Level by" names the slice that closes the row: `PP-1` to `PP-4` and `AL-1`, `AL-2`, `OB-*` are this design's
  (`DESIGN.md`, points 1, 2, 3); `GP2-A` to `GP2-J` are the audit's planner slices; `PYGP1-P01`, `WGP1-B14` are open lines.

## The result in five lines

1. **The web already does nearly all the desktop does.** Of 109 rows (counted by a script over this file), 57 are
   the same, 22 are missing or partial on both, the web alone is behind in 14, the desktop alone in 15, and in one
   row each is behind in another part.
2. **Where the web is behind, two things matter:** it loses unsent steps on a reload or a lost connection, and it
   drops the user's step on a conflict without showing it. Starting with no connection is left out on purpose,
   scrollbars are not needed, and the other rows are small (handles, two keys, one button).
3. **Where the desktop is behind:** no read-only for a viewer, a label's text cannot be changed, north has eight
   directions only, the area form lacks sun and soil, and four faults that `PYGP1-P01` owns.
4. **What both lack** is what the operator asked for under "align" and what the audit planned as planner 2: edge
   snapping, guides, align, distribute, group, export, print, several plans.
5. **Full offline on the web** (opening the planner with no connection) is not part of parity ◆ (`R-24`). The web
   keeps unsent steps and survives a reload and a short loss; the desktop stays the offline tool.

## Set-up and plan

| Function | Desktop | Web | Verdict | Level by |
|---|---|---|---|---|
| Create a plan | yes `VIEW:1148`, `:1163` | yes `P/panels/PlanSetup.tsx:84` | same | |
| Plan size limits | 1 to 1000 m `GP/setup_dialog.py:70` (the Server takes 1 to 500) | 1 to 500 m `P/panels/PlanSetup.tsx:58` | desktop partly (`GP-08`) | `PYGP1-P01` |
| North | 8 fixed directions `GP/setup_dialog.py:57` | any angle `P/panels/PlanSetup.tsx:182` | desktop partly | `PP-3` |
| Grid step | at set-up and later `GP/setup_dialog.py:67` | only in Plan settings `P/panels/PlanSettings.tsx:32` | web partly | `PP-1` |
| Outline at set-up | yes `VIEW:1176` | yes `P/panels/PlanSetup.tsx:148` | same | |
| Edit the outline later | no `GP/setup_dialog.py:159` | no `P/GardenPlanPage.tsx:946` | both missing | `PP-4` |
| Change plan settings | yes, not undoable `VIEW:1185` | yes, one undoable step `P/panels/PlanSettings.tsx:109` | desktop partly | `PP-3` |
| Delete a plan | yes `VIEW:1235` | yes `P/panels/PlanSettings.tsx:134` | same | |
| Several plans | no `app/db/models/garden_plan.py:37` | no `P/GardenPlanPage.tsx:172` | both missing | `GP2-J` |
| View and edit mode | yes `VIEW:649` | yes `P/GardenPlanPage.tsx:221` | same | |
| Read-only for a viewer | no `VIEW:650` | yes `src/app/Shell.tsx:57` | desktop missing | `PP-3` (and point 8, `G-6`) |
| Narrow window | minimum 1024 × 700 `VIEW:314` | editing from 1200 px `P/GardenPlanPage.tsx:117` | same in effect | `GP2-B` (panels fold away) |

## Tools

| Function | Desktop | Web | Verdict | Level by |
|---|---|---|---|---|
| Select (V) | `GP/tools.py:105` | `P/tools/machine.ts:39` | same | |
| Pan (H) | `GP/tools.py:106` | `P/tools/machine.ts:40` | same | |
| Area (A): rectangle, ellipse, polygon | `GP/tools.py:107`, `:117` | `P/tools/machine.ts:42`, `:242` | same | |
| Surface (S), 12 kinds | `GP/tools.py:108` | `P/tools/machine.ts:48` | same | |
| Line (L), 6 kinds | `GP/tools.py:111` | `P/tools/machine.ts:165` | same | |
| Label (T) | text not editable later; size and rotation never drawn `GP/tools.py:112` | inline field, editable `P/tools/machine.ts:261` | desktop partly (`GP-14`) | `GP2-B`; earlier in `PP-3` |
| Measure (M) | one distance `GP/tools.py:113` | several points, total `P/tools/machine.ts:316` | desktop partly | `PP-3` |
| Place a symbol | `GP/tools.py:831` | `P/tools/machine.ts:235` | same | |
| Place a plant | drag or dialog `GP/tools.py:1106` | drag or dialog `P/canvas/PlanCanvas.tsx:1460` | same | |
| New plant from the plant library | no | yes `P/canvas/useEditActions.ts:263` | desktop missing | `PP-3` |
| Outline for a location not drawn yet | `VIEW:1517` | `P/GardenPlanPage.tsx:344` | same | |
| Self-crossing polygon refused | `GP/tools.py:1232` | open work of `WGP1-B14` | same when that batch lands | `WGP1-B14` |
| Any other tool | none: 7 ids `GP/tools.py:104` | none | same | new tools after `GP2-A` |

## Gestures

| Function | Desktop | Web | Verdict | Level by |
|---|---|---|---|---|
| Move by drag, several at once | `GP/tools.py:1449` | `P/canvas/PlanCanvas.tsx:997` | same | |
| Resize by handles | single shape, polygons too `GP/items.py:998` | not on polygons and lines `P/canvas/EditOverlay.tsx:184` | web partly | `PP-1` |
| Plant diameter by handle | no | yes `P/canvas/EditOverlay.tsx:210` | desktop missing | `PP-3` |
| Rotate by handle | single shape, not lines and labels `GP/items.py:1078` | rect, ellipse, symbol, label; not polygons `P/canvas/EditOverlay.tsx:179` | web partly, desktop partly | `PP-1`, `PP-3` |
| Rotate by typed angle | `GP/inspector.py:151` | `P/panels/Inspector.tsx:317` | same | |
| Drag a vertex | `GP/tools.py:1640` | `P/canvas/PlanCanvas.tsx:1038` | same | |
| Insert a vertex | double-click an edge `GP/tools.py:651` | the same `P/canvas/PlanCanvas.tsx:1303` | same | |
| Delete a vertex | click it, Delete `GP/tools.py:734` | double-click it `P/canvas/PlanCanvas.tsx:1295` | same function, two gestures | `PP-1`, `PP-3`: both gestures on both |
| Rubber band | fully inside; hidden skipped `GP/tools.py:1331` | centre inside; hidden not skipped `P/canvas/PlanCanvas.tsx:854` | web partly | `PP-1` (the desktop's rule) |
| Shift+click | `GP/tools.py:579` | `P/canvas/PlanCanvas.tsx:948` | same | |
| Select all | no | no | both missing | `PP-4` |
| Drag from the palette | symbols `GP/library_panel.py:210` | symbols `P/panels/LibraryPanel.tsx:175` | same | |
| Click to place | `GP/tools.py:538` | `P/panels/LibraryPanel.tsx:96` | same | |
| Place several in a row | symbols disarm after one `GP/tools.py:849` | the same `P/tools/machine.ts:238` | same | `GP2-B` |
| Drag a plant from the panel | `GP/plant_panel.py:172` | `P/panels/PlantPanel.tsx:98` | same | |
| "Place on plan…" from other pages | only inside the planner `GP/garden_list.py:343` | the same `P/panels/PlantPanel.tsx:146` | same | |
| Double-click | `GP/tools.py:651` | `P/canvas/PlanCanvas.tsx:1269` | same | |
| Context menu on the canvas | no | no | both missing | `GP2-B` |
| Wheel zoom | `GP/scene.py:1211` | `P/canvas/PlanCanvas.tsx:1602` | same | |
| Pan with Space or middle button | no `GP/scene.py:714` | no `P/canvas/PlanCanvas.tsx:1528` | both missing | `PP-4` |
| Scrollbars | yes | no | web missing, not needed | none: drag and keys pan |
| Touch | no | one-finger pan, no pinch `P/canvas/PlanCanvas.tsx:1569` | both partly | `PP-4` (pinch on the web) |

## Keys

| Function | Desktop | Web | Verdict | Level by |
|---|---|---|---|---|
| Tool letters V H A S L T M | `GP/tools.py:116` | `P/GardenPlanPage.tsx:398` | same | |
| Delete, Backspace | `GP/tools.py:727` | `P/GardenPlanPage.tsx:390` | same | |
| Escape | a running move is not put back `GP/tools.py:716` | ends everything `P/canvas/PlanCanvas.tsx:1221` | desktop partly (`GP-05`) | `PYGP1-P01` |
| Arrow nudge | on the selection `GP/tools.py:746` | item must be focused too `P/canvas/PlanCanvas.tsx:1321` | web partly | `PP-1` |
| Undo, redo | `VIEW:373` | `P/GardenPlanPage.tsx:373` | same | |
| Copy, paste | shapes `GP/tools.py:705` | shapes `P/GardenPlanPage.tsx:379` | same | |
| Cut | no | no | both missing | `PP-4` |
| Duplicate (Ctrl+D) | shapes and areas `GP/tools.py:1897` | shapes `P/GardenPlanPage.tsx:385` | same | |
| Zoom keys, Ctrl+arrows | `GP/scene.py:1189`, `:1154` | `P/canvas/PlanCanvas.tsx:1715`, `:1683` | same | |
| Shift: 15° steps, free ratio | `GP/tools.py:1636` | `P/canvas/PlanCanvas.tsx:1033` | same | |
| Shift: square, axis lock, line angle | no | no | both missing | `AL-1` |
| Alt suspends snapping | `GP/tools.py:88` | `P/canvas/PlanCanvas.tsx:769` | same | |
| Focus moves between items | only with nothing selected `GP/scene.py:1098` | yes `P/canvas/PlanCanvas.tsx:1690` | desktop partly | `PP-3` |
| Z-order keys | Ctrl+] and Ctrl+[ `GP/tools.py:1810` | buttons only `P/canvas/edit.ts:277` | web partly | `PP-1` |

## Snapping and commands

| Function | Desktop | Web | Verdict | Level by |
|---|---|---|---|---|
| Snap to grid | item centre `GP/tools.py:1401` | box centre `P/geometry/snap.ts:41` | same | |
| Snap to corners | 12 px `GP/tools.py:383` | 8 px `P/geometry/snap.ts:33`; an item can snap to its own old corners `P/canvas/PlanCanvas.tsx:757` | web partly | `AL-1` (one rule, one distance) |
| Snap to edges and centres | no | no | both missing | `AL-1` (was in `GP2-B`) |
| Guides while dragging | a cross at a snapped corner `GP/items.py:1190` | the same `P/canvas/EditOverlay.tsx:471` | both partly | `AL-1` |
| Snap switch | not remembered, no key `VIEW:460` | the same `P/canvas/PlanCanvas.tsx:1847` | same | `AL-1` (remembered) |
| Undo depth | unlimited; not settings `GP/commands.py:36` | 100; settings too `P/commands/stack.ts:33` | same in use | |
| Lock | a locked shape can still be deleted from the list `GP/tools.py:1869` | locked is skipped `P/panels/Inspector.tsx:441` | desktop partly (`GP-07`) | `PYGP1-P01` |
| Area to surface and back | `GP/tools.py:1031` | `P/canvas/useEditActions.ts:339` | same | |
| Delete with Undo toast | `GP/tools.py:1957` | `P/canvas/useEditActions.ts:481` | same | |
| Delete a location from the plan | yes `VIEW:1467` | no | web missing | `PP-1` |
| Align | no | no | both missing | `AL-2` (was in `GP2-G`) |
| Distribute | no | no | both missing | `AL-2` (was in `GP2-G`) |
| Flip | no | no | both missing | `AL-2` |
| Group | no | no | both missing | `GP2-G` (needs a contract field) |

## Panels and dialogs

| Function | Desktop | Web | Verdict | Level by |
|---|---|---|---|---|
| Palette: 30 symbols, surfaces, lines, search | `GP/library_panel.py:311` | `P/panels/LibraryPanel.tsx:83` | same | |
| Plant panel | search, no filters `GP/plant_panel.py:230` | first 50 of the library `P/panels/PlantPanel.tsx:76` | web partly (`GP-16`) | `WGP1-B14` |
| Inspector: position, size, rotation, layer, lock, order | `GP/inspector.py:339` | `P/panels/Inspector.tsx:223` | same | |
| Inspector: a symbol's label, keep proportions | no | yes | desktop missing | `GP2-B` |
| Inspector: Mark planted | yes `GP/inspector.py:233` | status read-only | web missing | `PP-1` |
| Inspector: a line's kind and width, a surface's kind | no | no | both missing | `GP2-B` |
| Elements list | `GP/elements_list.py:28` | `P/panels/ElementsList.tsx:45` | same | |
| Garden list with counts | `GP/garden_list.py:87` | `P/panels/GardenList.tsx:281` | same | |
| Layers | 4 switches `GP/scene.py:81` | 6 switches `P/canvas/layerPrefs.ts:18` | desktop partly (`GP-26`) | `GP2-B` |
| Hover card | `GP/hover_card.py:42` | `P/panels/HoverCard.tsx:70` | same | |
| Zoom, scale bar, north arrow | `VIEW:444`, `GP/scene.py:1371` | `P/canvas/PlanCanvas.tsx:1827` | same | |
| Pointer coordinates, minimap | no | no | both missing | `GP2-B` (coordinates); no minimap planned |
| Area form | name, kind, type, parent, order `app/gui/dialogs/location_dialog.py:49` | and description, sun, soil, pH `P/panels/AreaForm.tsx:228` | desktop partly (`GP-27`) | `PP-3` |
| Place-on-plan dialog | `GP/plant_panel.py:406` | `P/panels/PlantPanel.tsx:231` | same | |
| Conflict review | dialog: mine, theirs, edit `app/gui/dialogs/sync_conflict_dialog.py:61` | a toast; the user's step is dropped `P/commands/useCommands.ts:152` | web missing | `PP-2` |
| Toasts with Undo | `VIEW:861` | `src/components/Toast.tsx:74` | same | |

## Plants on the plan, measuring

| Function | Desktop | Web | Verdict | Level by |
|---|---|---|---|---|
| Marker at real size, amount badge | `GP/items.py:746`, `:797` | `P/canvas/layers.tsx:350`, `:362` | same | |
| Name on a plant | no `GP/scene.py:251` | no `P/canvas/layers.tsx:447` | both missing | `GP2-B` |
| Drawn diameter rule | `SVC:412` | `P/data/model.ts:201` | same | |
| A plant dragged out of every area | keeps the old area `GP/tools.py:1564` | "Not in an area" `P/canvas/placement.ts:186` | desktop partly (`GP-10`) | `PYGP1-P01` |
| Open the plant page and come back | `VIEW:1992` | `P/GardenPlanPage.tsx:470` | same | |
| Sizes while drawing, in the inspector | `GP/tools.py:1211`, `GP/inspector.py:353` | `P/canvas/EditOverlay.tsx:377`, `P/panels/Inspector.tsx:160` | same | |
| Perimeter | no | no | both missing | `GP2-B` |
| Dimension lines that stay | no | no | both missing | `GP2-G` |

## Saving, offline, export, catalogue

| Function | Desktop | Web | Verdict | Level by |
|---|---|---|---|---|
| Save after each gesture | local `VIEW:816` | sent on release `P/commands/useCommands.ts:249` | same | |
| Work without a connection | yes: the local library `SVC:338` | edit mode ends; waiting steps are in memory and lost on reload `P/GardenPlanPage.tsx:221`, `P/data/planStore.ts:104` | web partly | `PP-2` |
| Start without a connection | yes | no | web missing | not planned ◆ (`R-24`) |
| Failed save | gesture rolled back `VIEW:828` | "Not saved", Retry `P/commands/useCommands.ts:164` | same | |
| Changes from another device | after a sync by hand `app/gui/main_window.py:1858` | never without a reload `P/data/usePlanAggregate.ts:24` | web partly | `PP-1` (re-read on focus when nothing waits) |
| Export, print | no `app/gui/actions.py:27` | no | both missing | `GP2-E` |
| Catalogue source | the JSON of a neighbouring checkout, no bundled copy `app/services/plan_catalogue.py:21` (`GP-17`) | manifest at build; kinds copied by hand `P/data/catalogue.ts:16-85` | both partly | `GP2-A` |
| Unknown symbol id | fallback drawing, id kept `GP/symbols.py:59` | the same `P/data/catalogue.ts:103` | same | point 2 builds on it |
| Unknown shape kind | not drawn `GP/scene.py:237-277` | not drawn `P/data/model.ts:253-256` | same | a new kind is never sent to a 1.x client |
| Names for assistive tools | focused item only `GP/items.py:273` | plants, areas, symbols `P/canvas/layers.tsx:110` | both partly | `GP2-B` |

## The slices

| Slice | What | Suite | Size | Needs |
|---|---|---|---|---|
| `PP-1` | Web, small gaps: handles on polygons and lines, rotate a polygon, delete a location from the plan, Mark planted, order keys, grid step at set-up, the desktop's rubber-band rule, nudge without focus, Delete on a vertex, re-read on focus | Dashboard, `Garden_Planner_V2` | M | `GP2-A` on the web (a handle and a key are then one entry each) |
| `PP-2` | Web keeps its steps: the waiting steps of a plan in the browser's database, sent again with the same operation ids after a reload or a lost connection; a conflict shown with mine and theirs | Dashboard, `Garden_Planner_V2` | M | nothing new on the Server: the batch route already takes operation ids `src/api/gardenPlan.ts:104` |
| `PP-3` | Desktop, gaps: read-only for a viewer, north by angle, label text editable and drawn at its size and rotation, measure over several points, diameter handle, new plant from the library, area form with sun, soil, description, settings undoable | PyApp, `Garden_Planner_V2` | M | `GP2-A` on the desktop |
| `PP-4` | Both: select all, cut, Space and middle-button pan, pinch on the web, edit the outline later | PyApp and Dashboard | S each | `GP2-A` |

`GP2-A` stays first on both clients. With it, each row above is one tool, handle or command entry; without it, the
same row touches about ten files on the desktop. `PP-2` does not need `GP2-A` and can start beside it.
