# Raw: web planner inventory (subagent report, Dashboard working tree at `45e3051` plus the open work of `WGP1-B14`, 2026-12-24 23:14)

Paths relative to `PlantLibrary_Dashboard/`. `P/` = src/pages/garden-plan/. `:n` = same file as the first place. Read from code, not from a run.
14 planner files were modified or new in the tree while this was read; `P/data/planStore.ts` changed during the read: its line numbers may have moved.
Folders: `P/canvas/ commands/ data/ geometry/ panels/ tools/`.

| Row | Status | file:line | How |
|---|---|---|---|
| SETUP create a plan | yes | P/panels/PlanSetup.tsx:84; P/GardenPlanPage.tsx:937 | side panel: name, size, north; POST, then edit mode |
| plan width/depth limits | yes | P/panels/PlanSetup.tsx:58; P/panels/PlanSettings.tsx:115 | 1–500 m; default 10 × 10 |
| north direction | yes | P/panels/PlanSetup.tsx:182; P/canvas/PlanCanvas.tsx:2091 | "Up (0°)" or a typed angle 0 to < 360 |
| grid step setting | yes | P/panels/PlanSettings.tsx:32, :239 | 0.05, 0.1, 0.25, 0.5, 1 m; only in Plan settings |
| garden outline at setup | yes | P/panels/PlanSetup.tsx:148; P/GardenPlanPage.tsx:346 | polygon on the next screen; "Skip" keeps the rectangle |
| edit outline later | no | P/GardenPlanPage.tsx:946 | only from setup |
| change plan settings later | yes | P/panels/PlanSettings.tsx:109; P/commands/build.ts:181 | name, width, depth, north, grid; one undoable step |
| delete a plan | yes | P/panels/PlanSettings.tsx:134 | dialog with counts; not undoable |
| several plans per garden | no | P/GardenPlanPage.tsx:172; P/panels/PlanSetup.tsx:114 | takes the first plan; a second create gets 409 |
| MODE view vs edit | yes | P/GardenPlanPage.tsx:221, :490 | URL `?mode=edit`; leaving clears undo history |
| read-only for a viewer role | yes | src/app/Shell.tsx:57; P/GardenPlanPage.tsx:219 | "Edit plan" disabled with the reason |
| narrow window | yes | P/GardenPlanPage.tsx:117, :219 | below 1200 px no editing, with a reason; view mode at every width |
| TOOL select | yes | P/tools/machine.ts:39 | `select`, V |
| pan/hand | yes | P/tools/machine.ts:40; P/canvas/PlanCanvas.tsx:1509 | `pan`, H; view mode pans by left drag |
| rectangle | partly | P/tools/machine.ts:242; P/tools/ToolRail.tsx:14 | "Shape" option of Area and Surface |
| ellipse | partly | P/tools/machine.ts:253; P/tools/ToolRail.tsx:16 | "Shape" option |
| polygon | partly | P/tools/machine.ts:168, :262 | "Shape" option; close by first point, Enter, double-click; self-crossing refused (open work of WGP1-B14) |
| line | yes | P/tools/machine.ts:165; P/data/catalogue.ts:68 | `line`, L; six kinds |
| surface | yes | P/tools/machine.ts:48; P/data/catalogue.ts:32 | `surface`, S; twelve kinds |
| area (garden_location) | yes | P/tools/machine.ts:42; P/canvas/useEditActions.ts:299 | `area`, A; area form; one step |
| label/text | yes | P/tools/machine.ts:261; P/canvas/PlanCanvas.tsx:1491 | `label`, T; inline field, 200 characters |
| ruler/measure | yes | P/tools/machine.ts:316; P/canvas/EditOverlay.tsx:386 | `measure`, M; click points, total shown; never saved |
| place symbol | yes | P/tools/machine.ts:235; P/canvas/useEditActions.ts:132 | armed tile, click; default size |
| place plant | partly | P/canvas/PlanCanvas.tsx:1460; P/canvas/useEditActions.ts:247 | drag and drop or "Place on plan…" |
| other: outline of an existing location | yes | P/GardenPlanPage.tsx:344; P/canvas/useEditActions.ts:320 | Area tool bound to a "Not drawn" location |
| GESTURE move by drag | yes | P/canvas/PlanCanvas.tsx:997; P/canvas/edit.ts:96 | multi-item; after 4 px; an area carries sub-areas and plants |
| resize by handles | partly | P/canvas/EditOverlay.tsx:184; P/canvas/edit.ts:217 | 8 handles, single item; none on polygons, lines, labels; plants one diameter handle |
| rotate by handle | partly | P/canvas/EditOverlay.tsx:179; P/canvas/edit.ts:175 | single rect, ellipse, symbol, label |
| rotate by typed field | yes | P/panels/Inspector.tsx:317 | every shape kind |
| vertex drag | yes | P/canvas/PlanCanvas.tsx:1038; P/canvas/edit.ts:252 | snaps; a crossing outline flagged, not saved |
| vertex insert | yes | P/canvas/PlanCanvas.tsx:1303; P/canvas/edit.ts:259 | double-click an edge |
| vertex delete | yes | P/canvas/PlanCanvas.tsx:1295; P/canvas/edit.ts:267 | double-click a vertex |
| rubber-band select | yes | P/canvas/PlanCanvas.tsx:854, :1074 | item's centre inside; locked skipped; layer visibility not checked |
| Shift+click multi-select | yes | P/canvas/PlanCanvas.tsx:948 | toggles |
| select all | no | — | searched: selectAll, key === "a" |
| drag from palette | yes | P/panels/LibraryPanel.tsx:175; P/canvas/PlanCanvas.tsx:1922 | symbols only |
| click-to-place | yes | P/panels/LibraryPanel.tsx:96; P/tools/machine.ts:235 | tile then click; Enter twice or "Add to plan" at view centre |
| place several | partly | P/tools/machine.ts:238; P/GardenPlanPage.tsx:275 | symbols disarm after one; surface, line, label stay |
| drag a plant from panel | yes | P/panels/PlantPanel.tsx:98; P/canvas/PlanCanvas.tsx:1460 | plants and library profiles; ghost and drop chip |
| "Place on plan…" | partly | P/panels/PlantPanel.tsx:146; P/panels/GardenList.tsx:536 | only inside the planner |
| double-click | yes | P/canvas/PlanCanvas.tsx:1269, :1584 | edit: finish path, add or remove vertex, open plant page |
| context menu | no | — | searched: onContextMenu |
| wheel zoom | yes | P/canvas/PlanCanvas.tsx:1602; P/canvas/viewport.ts:16 | × 1.25, 25 % to 4000 % |
| pan | partly | P/canvas/PlanCanvas.tsx:1528, :1499 | left drag in view mode or Pan tool; no Space+drag, middle button, scrollbars |
| touch/pinch | partly | P/canvas/PlanCanvas.tsx:1569; P/garden-plan.css:183 | one-finger pan, tap card; no pinch |
| KEY tool letters | yes | P/GardenPlanPage.tsx:398; P/tools/machine.ts:310 | V H A S L T M |
| Delete/Backspace | yes | P/GardenPlanPage.tsx:390; P/canvas/PlanCanvas.tsx:1358 | removes selection; Backspace drops last point |
| Escape | yes | P/canvas/PlanCanvas.tsx:1221, :1363 | running drag, draft, armed symbol, hover card, selection |
| arrow nudge | yes | P/canvas/PlanCanvas.tsx:1321, :1348 | one grid step, Shift ten; item must be focused and selected |
| Ctrl+Z / Y / Shift+Z | yes | P/GardenPlanPage.tsx:373 | edit mode |
| Ctrl+C / V / X | partly | P/GardenPlanPage.tsx:379, :381 | no cut |
| Ctrl+D | yes | P/GardenPlanPage.tsx:385 | |
| Ctrl+A | no | — | |
| zoom keys | yes | P/canvas/PlanCanvas.tsx:1715 | +/=, -, 0 fit |
| Ctrl+arrows pan | yes | P/canvas/PlanCanvas.tsx:1683; P/canvas/viewport.ts:68 | |
| Shift constraints | partly | P/canvas/PlanCanvas.tsx:1033, :1035 | 15° rotation; Shift frees a symbol's ratio |
| Alt | yes | P/canvas/PlanCanvas.tsx:769, :1003 | suspends snapping |
| focus between items | yes | P/canvas/PlanCanvas.tsx:1690; P/canvas/viewport.ts:232 | arrows between areas, symbols, plants |
| Enter/F2 | partly | P/canvas/PlanCanvas.tsx:1377, :1704 | Enter selects or opens a plant's page; no F2 |
| SNAP grid | yes | P/geometry/snap.ts:41; P/canvas/PlanCanvas.tsx:964 | bounding-box centre of the grabbed item |
| snap to vertices | yes | P/geometry/snap.ts:33; P/canvas/edit.ts:138 | within 8 px, wins over grid |
| snap to edges/centres | no | — | |
| alignment guides | partly | P/canvas/EditOverlay.tsx:471; P/canvas/PlanCanvas.tsx:274 | cross-hair through the snapped vertex |
| snap toggle | yes | P/canvas/PlanCanvas.tsx:1847; P/GardenPlanPage.tsx:184 | switch in the canvas bar; no key; not remembered |
| angle snap | yes | P/canvas/edit.ts:179; P/geometry/snap.ts:4 | 15° with Shift |
| CMD undo/redo | yes | P/commands/stack.ts:33; P/commands/useCommands.ts:261 | 100 steps; not plan create/delete, not steps hit by a conflict |
| duplicate | partly | P/canvas/useEditActions.ts:516; P/canvas/edit.ts:342 | plants never copied; key only |
| copy/paste | partly | P/canvas/useEditActions.ts:543, :551 | shapes only; memory clipboard |
| z-order | yes | P/canvas/edit.ts:277; P/panels/Inspector.tsx:428 | four Inspector buttons; no keys |
| lock/unlock | yes | P/panels/Inspector.tsx:441; P/panels/ElementsList.tsx:78 | per shape |
| make area / unmake | yes | P/canvas/useEditActions.ts:339, :392 | |
| delete | yes | P/canvas/useEditActions.ts:481 | undo toast; locked skipped |
| align, distribute, group, flip | no | — | searched: align, distribut, group_id, flip, mirror |
| PANEL palette | yes | P/panels/LibraryPanel.tsx:83; P/tools/library.ts:95 | name search, category filter, thumbnails; 6 categories, 30 symbols, Surfaces, Lines |
| plant panel | partly | P/panels/PlantPanel.tsx:76, :91 | "Not on the plan", "Plant library" (first 50); no count, no filters |
| inspector | yes | P/panels/Inspector.tsx:223, :337 | see below |
| elements list | yes | P/panels/ElementsList.tsx:45, :78 | shapes by layer; click selects; Lock button |
| garden/location list | yes | P/panels/GardenList.tsx:281; P/GardenPlanPage.tsx:583 | tree with counts; show, open page, draw outline, place, drag |
| layers | partly | P/canvas/layerPrefs.ts:18; P/canvas/PlanCanvas.tsx:1857 | Areas and surfaces, Lines, Elements, Plants, Labels, Grid; no lock |
| hover card | yes | P/panels/HoverCard.tsx:70; P/canvas/PlanCanvas.tsx:721 | plants, areas, symbols |
| status bar | partly | P/canvas/PlanCanvas.tsx:1827, :2060 | zoom %, scale bar, north arrow; no pointer coordinates |
| minimap | no | — | |
| toasts | yes | src/components/Toast.tsx:74; P/commands/useCommands.ts:140 | Undo or Retry |
| DIALOG setup | yes | P/panels/PlanSetup.tsx:128 | side panel |
| area form | yes | P/panels/AreaForm.tsx:228 | Name, Kind, Type, Description, Parent, Sun, Soil, Soil pH |
| plan settings | yes | P/panels/PlanSettings.tsx:179 | |
| place-on-plan dialog | yes | P/panels/PlantPanel.tsx:231; P/canvas/placement.ts:155 | |
| conflict review | no | P/commands/useCommands.ts:152 | toast, plan re-read, step dropped |
| delete confirmation | partly | P/panels/PlanSettings.tsx:160 | plan only |
| other: "Discard changes?" | yes | src/components/SidePanel.tsx:173 | |
| PLANT marker | yes | P/canvas/layers.tsx:350, :18 | real-size circle, 16 px dot, habit glyph |
| name label on a plant | no | P/canvas/layers.tsx:447 | |
| quantity ×n | yes | P/canvas/layers.tsx:362 | |
| drawn diameter rule | yes | P/data/model.ts:201; P/canvas/placement.ts:371 | 0.05–50 m |
| re-homing | yes | P/canvas/placement.ts:186; P/canvas/useEditActions.ts:194 | innermost area; outside all: "Not in an area" |
| open plant page and Back | yes | P/GardenPlanPage.tsx:470; src/pages/garden-plant/GardenPlantPage.tsx:323 | |
| MEASURE while drawing | partly | P/canvas/EditOverlay.tsx:377, :408 | polygon m², line total; box only w × d |
| in inspector | yes | P/panels/Inspector.tsx:160 | |
| perimeter | no | — | |
| dimension lines kept | no | P/tools/machine.ts:60 | |
| SAVE autosave | yes | P/commands/useCommands.ts:249; P/data/planStore.ts:287 | sent on release, one step after another |
| offline editing | partly | P/GardenPlanPage.tsx:221; P/data/planStore.ts:104 | edit mode ends; pending steps wait in memory, lost on reload; no service worker, no IndexedDB |
| how changes are sent | yes | src/api/gardenPlan.ts:104, :56 | `POST /api/v1/gardens/{id}/plans/{id}/batch`, one batch per gesture; settings by PATCH with If-Match |
| conflict handling | yes | P/commands/useCommands.ts:152, :30 | 409: toast, re-read, own step dropped |
| changes from another device | no | P/data/usePlanAggregate.ts:24 | no refetch interval or focus refetch |
| error/rollback | yes | P/commands/useCommands.ts:164; P/data/planStore.ts:492 | "Not saved" badge, Retry with the same operation ids |
| EXPORT PNG, SVG, PDF, print, CSV | no | — | searched: toBlob, XMLSerializer, jspdf, window.print, text/csv |
| CATALOGUE source | yes | P/tools/library.ts:1; P/canvas/sprite.tsx:12 | `design/assets/plan-symbols/manifest.json` imported at build; SVGs by `import.meta.glob(".../plan-symbols/*.svg", raw, eager)`; `plan_elements.json` never imported, values hand-mirrored in P/data/catalogue.ts:16-85 |
| symbol rendering | yes | P/canvas/sprite.tsx:32; P/canvas/layers.tsx:251 | inline `<symbol>` sprite; one stretched `<use href="#gp-sym-{id}">` |
| unknown symbol id | yes | P/data/catalogue.ts:103; P/data/model.ts:248 | fallback drawing; stored id kept |
| categories named | yes | P/tools/library.ts:46; design/assets/plan-symbols/manifest.json:8 | manifest `categories` |
| surface and line kinds | yes | P/data/catalogue.ts:32, :68 | string records; patterns P/canvas/sprite.tsx:64 |
| A11Y names | partly | P/canvas/layers.tsx:110, :122 | plants, areas, symbols; surfaces none; lines and labels aria-hidden |
| keyboard reach | partly | P/canvas/PlanCanvas.tsx:462 | areas, symbols, plants; the rest through the Elements list |
| ADDED plant amount −/+ | yes | P/panels/Inspector.tsx:339 | |
| ADDED plant diameter by handle | yes | P/canvas/EditOverlay.tsx:210; P/canvas/PlanCanvas.tsx:1017 | |
| ADDED new plant from the plant library | yes | P/canvas/useEditActions.ts:263; P/canvas/placement.ts:213 | |
| ADDED edit an area's location | yes | P/GardenPlanPage.tsx:302; P/canvas/useEditActions.ts:368 | |
| ADDED sibling overlap warning | yes | P/canvas/placement.ts:312; P/panels/Inspector.tsx:451 | |
| ADDED "Outside {area}" state | yes | P/data/model.ts:283; P/canvas/layers.tsx:384 | |
| ADDED highlight from the list | yes | P/GardenPlanPage.tsx:560; P/canvas/layers.tsx:347 | |
| ADDED zoom buttons and Fit | yes | P/canvas/PlanCanvas.tsx:1824, :1646 | |
| ADDED deep links | yes | P/GardenPlanPage.tsx:417; src/pages/locations/LocationsPage.tsx:642 | `?plant=`, `?area=`, `?mode=edit` |
| ADDED view-mode details panel | yes | P/panels/SidePanel.tsx:33 | |

Inspector fields (P/panels/Inspector.tsx): every shape: X, Y, Rotation, layer name, z-order buttons, Locked, Delete. Symbol: Label, Width, Depth, Keep proportions. Surface: m², Width and Depth for rect and ellipse, "Make this an area". Line: length. Label: text. Area: Name, m², Width, Depth, overlap notices, "Edit area", "Make this a surface". Plant: status (ro), X, Y, Amount, Drawn diameter. Not editable: a line's kind or width, a surface's kind, `text_size`, `relative_height_m`.

## Extra

1. Shape type: `PlanShapeOut` at `PlantLibrary_SharedContracts/generated/typescript/models/PlanShapeOut.ts:21`; `symbolId` (:105) is the only reference; no `props`, `group_id`. `FromJSON` (:182) drops unknown fields. `copyPayload` (P/canvas/edit.ts:312) and `CREATE_DEFAULTS` (P/data/gesture.ts:82) list fields by hand.
2. Unknown values, no crash: `symbol_id` → fallback (P/data/catalogue.ts:103 → P/data/model.ts:248); a manifest id without an SVG file draws nothing (`SYMBOL_IDS`, P/canvas/sprite.tsx:49, has no user). `kind` unknown: not drawn (P/data/model.ts:253-256), listed under "Labels" (P/tools/shapes.ts:23), Inspector title "undefined: …" (P/panels/Inspector.tsx:419). `surface_kind` unknown: "other" pattern (P/canvas/sprite.tsx:95). `line_kind` unknown: invisible (no CSS class, P/garden-plan.css:355).
3. Boxes for an edge snap: `centreOf` (P/canvas/edit.ts:116) computes min/max, returns the centre; `bboxOf` (P/canvas/EditOverlay.tsx:115) has the box, private; `snapMove` (P/canvas/edit.ts:155) takes one reference point. `otherVertices` is called with an empty moving set (P/canvas/PlanCanvas.tsx:757): an item can snap to its own old corners.
4. Garden id: P/GardenPlanPage.tsx:160-161 → `useCurrentGarden()` (src/api/garden.ts:53), localStorage `plantlibrary.currentGarden`.
