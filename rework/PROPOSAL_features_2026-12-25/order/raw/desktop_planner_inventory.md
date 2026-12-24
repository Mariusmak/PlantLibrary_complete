# Raw: desktop planner inventory (subagent report, PyApp working tree at `1f47bad`, 2026-12-24)

Paths relative to `PlantLibrary_PyApp/`. `:n` = same file as the first place. Read from code, not from a run.
Short names: `VIEW` = app/gui/views/garden_plan_view.py, `GP/` = app/gui/garden_plan/, `SVC` = app/services/garden_plan_service.py.

| Row | Status | file:line | How |
|---|---|---|---|
| SETUP create a plan | yes | VIEW:1148, :1163 | empty-state button opens dialog; creates plan, enters edit mode, fits |
| plan width/depth limits | yes | GP/setup_dialog.py:70, :257 | 1–1000 m, 2 decimals, step 0.5; default 20 × 12 |
| north direction | partly | GP/setup_dialog.py:57, :265 | 8 fixed choices (45° steps); pulled in-between angle snaps to nearest |
| grid step setting | yes | GP/setup_dialog.py:67, :179 | 0.05, 0.1, 0.25, 0.5, 1 m; default 0.1 |
| garden outline at setup | yes | VIEW:1176, :1269 | radio "Draw the outline"; polygon becomes the boundary |
| edit outline later | no | GP/setup_dialog.py:159 | radio hidden in settings |
| change plan settings later | yes | VIEW:1185, :1205 | header "Plan settings" (edit mode): name, size, north, grid; not undoable |
| delete a plan | yes | VIEW:1235 | from Plan settings, confirmed with counts; plants and locations stay; not undoable |
| several plans per garden | no | app/db/models/garden_plan.py:37; app/db/repositories/plan_repo.py:471 | unique index: one live plan per library |
| MODE view vs edit | yes | VIEW:649 | "Edit plan"/"Done"; undo stack reset at each switch |
| read-only for a viewer role | no | VIEW:650 | no role check; writes never disabled |
| narrow window | partly | VIEW:314; app/gui/main_window.py:332 | window minimum 1024 × 700; 3 fixed splitter panes (sides ≥ 240 px) |
| TOOL select | yes | GP/tools.py:105, :558 | id `select`, key V |
| pan/hand | yes | GP/tools.py:106, :313 | id `pan`, key H |
| rectangle | yes | GP/tools.py:117, :1289 | sub-shape of Area and Surface; drag; < 0.05 m ignored |
| ellipse | yes | GP/tools.py:117, :1276 | sub-shape of Area and Surface |
| polygon | yes | GP/tools.py:117, :1232 | click corners; double-click or Enter ends; ≥ 3; self-crossing refused |
| line | yes | GP/tools.py:111, :901 | id `line`, key L; path, edging, fence, wall, hedge, stream; default fence |
| surface | yes | GP/tools.py:108, :867 | id `surface`, key S; 12 kinds |
| area (garden_location) | yes | GP/tools.py:107, :937 | id `area`, key A; outline opens area form; one gesture |
| label/text | partly | GP/tools.py:112, :1177 | id `label`, key T; dialog; text not editable later; text_size and rotation never drawn |
| ruler/measure | yes | GP/tools.py:113, :1305 | id `measure`, key M; one straight distance, nothing saved |
| place symbol | yes | GP/tools.py:831 | via palette tile, catalogue default size |
| place plant | yes | GP/tools.py:1106, :1136 | by drag or dialog; new plant quantity 1, planned |
| other tool | no | GP/tools.py:104 | exactly 7 ids: select, pan, area, surface, line, label, measure |
| GESTURE move by drag | yes | GP/tools.py:1449, :1530 | multi-selection moves together; an area carries its plants and sub-areas |
| resize by handles | partly | GP/items.py:998; GP/tools.py:1647 | 8 handles, single shape; none for multi, labels, plants, locked |
| rotate by handle | partly | GP/items.py:1078; GP/tools.py:1628 | single shape; not lines, labels, multi |
| rotate by typed field | yes | GP/inspector.py:151; VIEW:1096 | 0–359.9°, single shape, lines included |
| vertex drag | yes | GP/tools.py:1640 | polygon and line vertices; snaps |
| vertex insert | yes | GP/tools.py:651, :1757 | double-click on an edge |
| vertex delete | yes | GP/tools.py:734, :1780 | click a vertex, Delete; keeps 3 / 2 |
| rubber-band select | yes | GP/tools.py:1331, :1341 | bounding rect fully inside; locked and hidden skipped |
| Shift+click multi-select | yes | GP/tools.py:579 | toggles; Shift+band adds |
| select all | no | app/gui/main_window.py:895, :1430 | app Ctrl+A serves the Plants list only |
| drag from palette | partly | GP/library_panel.py:210; GP/tools.py:809 | symbols only |
| click-to-place | yes | GP/tools.py:538; VIEW:758 | arm tile, click plan; Enter on the armed tile adds at view centre |
| place several | partly | GP/tools.py:849, :896 | symbol disarms after one; surface, line, label stay active |
| drag a plant from panel | yes | GP/plant_panel.py:172; GP/tools.py:764 | ghost at real size, target area highlighted |
| "Place on plan…" | partly | GP/garden_list.py:343; GP/plant_panel.py:282 | only inside the planner; other pages offer "Show on plan" |
| double-click | yes | GP/tools.py:651; GP/scene.py:1252 | ends drawing; adds vertex; on a plant (edit) opens its page |
| context menu | partly | GP/garden_list.py:356; GP/plant_panel.py:219 | none on canvas; lists: Open plant page, Show on plan, Place on plan…, Draw outline |
| wheel zoom | yes | GP/scene.py:1211, :841 | × 1.25 under the pointer |
| pan | partly | GP/scene.py:714, :715 | view-mode left drag, H tool, scrollbars, Ctrl+arrows; no Space+drag, no middle button |
| touch/pinch | no | — | searched: pinch, grabGesture, TouchBegin |
| KEY tool letters | yes | GP/tools.py:116, :751 | V H A S L T M |
| Delete/Backspace | yes | GP/tools.py:727, :734 | vertex or selection; Backspace while drawing drops last point |
| Escape | partly | GP/tools.py:716, :507 | drawing or drag, armed tile, selection; move preview position not reset (GP-05) |
| arrow nudge | yes | GP/tools.py:746, :1589 | one grid step, Shift × 10; a burst (600 ms) written once |
| Ctrl+Z / Y / Shift+Z | yes | VIEW:373, :376 | edit mode; header buttons and Edit menu |
| Ctrl+C / V / X | partly | GP/tools.py:705, :707 | copy and paste; no cut |
| Ctrl+D | yes | GP/tools.py:703, :1897 | canvas focused |
| Ctrl+A | no | app/gui/actions.py:35 | Plants list only |
| zoom keys | yes | GP/scene.py:1189, :1193 | + or =, −, 0 = fit |
| Ctrl+arrows pan | yes | GP/scene.py:1154, :1168 | a tenth of the frame per press |
| Shift constraints | partly | GP/tools.py:1636, :1687 | 15° rotation; Shift frees a symbol's aspect; no square, axis lock, line angle |
| Alt | yes | GP/tools.py:88, :336 | suspends snapping |
| focus between items | partly | GP/scene.py:1098, :1179 | arrows move a roving focus (edit: only with nothing selected); Tab leaves canvas |
| Enter/F2 | partly | GP/scene.py:1183; VIEW:1860 | Enter/Space selects; edit mode: a plant's page opens; no F2 |
| SNAP grid | yes | GP/tools.py:1401; app/services/plan_geometry.py:282 | move snaps the pressed item's centre; drawing the cursor; resize the dragged edge |
| snap to vertices | yes | GP/tools.py:383; app/services/plan_geometry.py:294 | other shapes' corners and line points within 12 px, before the grid; not ellipses; not on resize |
| snap to edges/centres | no | GP/tools.py:383 | only vertices and grid are candidates |
| alignment guides | partly | GP/items.py:1190; GP/tools.py:1464 | crosshair through a snapped vertex, on move only |
| snap toggle | partly | VIEW:460, :741 | switch in the canvas bar; no key; not remembered |
| angle snap | partly | GP/tools.py:1636; app/services/plan_geometry.py:306 | 15° with Shift on the rotate handle |
| CMD undo/redo | partly | GP/commands.py:36, :237 | unlimited per edit session; not setup, settings, delete plan, delete location |
| duplicate | partly | GP/tools.py:1897, :1924 | shapes and areas (new location "(copy)"); plants skipped |
| copy/paste | partly | GP/tools.py:1890, :1902 | in-app clipboard; plants skipped; paste at offset |
| z-order | yes | GP/tools.py:1810; GP/inspector.py:53 | Ctrl+] / Ctrl+[, Shift for front/back; inside the layer |
| lock/unlock | yes | GP/tools.py:1869; GP/inspector.py:204 | shapes only; a locked shape can still be deleted via Elements (GP-07) |
| make area / unmake | yes | GP/tools.py:1031, :1069 | surface to area by the form; back only while no plant is assigned |
| delete | yes | GP/tools.py:1957 | no confirmation; toast with Undo |
| align | no | — | searched: align_ |
| distribute | no | — | searched: distribut |
| group/ungroup | no | — | searched: group_id |
| flip/mirror | no | — | searched: flip, mirror |
| PANEL palette | yes | GP/library_panel.py:311, :114 | 30 symbols in 6 categories, Surfaces, Lines; name search, category box, drawn thumbnails |
| plant panel | partly | GP/plant_panel.py:230, :383 | "Not on the plan" and "Plant library"; search by name; no filters |
| inspector | partly | GP/inspector.py:339, :395 | see below; no kind, stroke-width or text field |
| elements list | partly | GP/elements_list.py:28, :59 | shapes by layer, no plants; multi-select, Locked box |
| garden/location list | yes | GP/garden_list.py:87, :116 | areas nested with counts, plant groups, "Not in an area" |
| layers | partly | GP/scene.py:81; VIEW:514 | Grid, Labels, Symbols, Plants; remembered per device; no lock |
| hover card | yes | GP/hover_card.py:42; VIEW:1928 | after 320 ms or on focus; "Open plant page" |
| status bar | partly | VIEW:444, :628 | zoom %; no pointer coordinates |
| minimap | no | — | |
| toasts | yes | VIEW:861; app/gui/main_window.py:425 | 6 s; Undo on add, place, re-home, remove |
| DIALOG setup | yes | GP/setup_dialog.py:104 | name, size or outline, north, grid |
| area form | yes | app/gui/dialogs/location_dialog.py:49; VIEW:1342 | Name*, Kind, Type, Parent, Sort order |
| plan settings | yes | VIEW:1185 | same dialog, plus "Delete plan…" |
| place-on-plan dialog | yes | GP/plant_panel.py:406; VIEW:1613 | choose a drawn area; lands at its free point |
| conflict review | yes | app/gui/dialogs/sync_conflict_dialog.py:61; app/gui/dialogs/sync_conflict_list_dialog.py:33 | app-wide; keep mine, keep server, edit fields; no plan preview |
| delete confirmation | partly | VIEW:1240, :1489 | only delete plan and delete location |
| other dialog | yes | VIEW:171 | label dialog: one Text field |
| PLANT marker | yes | GP/items.py:746; SVC:412 | real-size footprint, 8 px dot; habit glyph ≥ 16 px; dead, removed, gifted hidden |
| name label on a plant | no | GP/scene.py:251 | only areas and label shapes get one |
| quantity ×n | yes | GP/items.py:797, :818 | badge from 2 |
| drawn diameter rule | yes | SVC:412 | override, else mature spread max, else habit default |
| re-homing | partly | GP/tools.py:1564 | innermost area; outside every area keeps the old one (GP-10) |
| open plant page and Back | yes | VIEW:1992; app/gui/main_window.py:2041 | Back restores centre, zoom, selection |
| MEASURE while drawing | partly | GP/tools.py:1211, :1282 | polygon m², line length; rect and ellipse only w × d |
| in inspector | yes | GP/inspector.py:353 | length for lines, area for the rest |
| perimeter | no | — | |
| dimension lines kept | no | GP/tools.py:507 | one measure line until Escape or tool change |
| SAVE autosave | yes | VIEW:816; app/db/repositories/plan_repo.py:649 | one local transaction per gesture |
| offline editing | yes | SVC:338, :540 | local SQLite only; no account needed |
| sync push | yes | app/db/sync_hooks.py:620; app/services/sync_service.py:791 | one coalesced outbox row per record; sync by hand ("Sync now", app/gui/main_window.py:634) |
| conflict handling | yes | app/services/sync_service.py:1527, :369 | pull onto a pending local edit parks a conflict |
| changes from another device | partly | app/gui/main_window.py:1858; VIEW:525 | reload after a manual sync only |
| error/rollback | yes | VIEW:828; SVC:561 | whole gesture rolled back, message, scene reloaded |
| EXPORT PNG, SVG, PDF, print, CSV | no | app/gui/actions.py:27 | app's Ctrl+E exports Plants rows, not the plan |
| CATALOGUE source | yes | app/services/plan_catalogue.py:21; GP/symbols.py:27 | JSON from the sibling SharedContracts checkout (:21-24), no bundled copy (:138); SVGs from PyApp's own design/assets/plan-symbols/{id}.svg (app/config.py:24) |
| symbol rendering | yes | GP/items.py:485; GP/symbols.py:56 | QGraphicsSvgItem, shared QSvgRenderer; view box stretched to width × depth; roles substituted in the text |
| unknown symbol id | yes | GP/symbols.py:59; app/services/plan_catalogue.py:72 | draws `fallback.svg`, "Unknown element"; stored id kept |
| categories named | yes | GP/library_panel.py:58, :68 | Python dict; unknown id prettified |
| surface and line kinds | yes | app/services/plan_catalogue.py:110; GP/symbols.py:78 | ids from plan_elements.json; looks from design/semantic-roles.json |
| A11Y names | partly | GP/items.py:273; GP/scene.py:1086 | name string; exposed as the canvas's description for the focused item |
| keyboard reach | partly | GP/scene.py:393; GP/elements_list.py:28 | roving focus; no keyboard drawing by points, vertex or handle edits |
| ADDED draw outline for a "Not drawn" location | yes | VIEW:1517; GP/tools.py:964 | garden-list menu in edit mode |
| ADDED delete location from the plan | yes | VIEW:1467 | inspector; plants stay |
| ADDED "Show on plan" from other pages | yes | app/gui/main_window.py:2049; VIEW:1806 | from plant detail and Locations |
| ADDED overlap notice for sibling areas | yes | GP/tools.py:1015 | message only |
| ADDED plant quantity and Mark planted | yes | GP/inspector.py:171, :233 | 1–9999; button for planned plants |
| ADDED change kind of surface/line | partly | VIEW:1421 | areas only, by "Edit area" |
| ADDED scale bar and north arrow | yes | GP/scene.py:1371, :1397 | always drawn |
| ADDED numeric position/size | yes | VIEW:1067, :1083 | X/Y for all; width/depth for rect and ellipse |

Inspector fields: symbol and rect/ellipse surface/area: X, Y, Width, Depth, Rotation, Area (ro), Layer (ro), Locked, 4 z-order buttons, Delete. Polygon: same without Width, Depth. Surface: + "Make this an area". Area: + Edit area, Make this a surface, Delete location. Line: X, Y, Rotation, Length (ro), Layer, Locked, z-order, delete. Label: X, Y, Layer, Locked, z-order, delete. Plant: X, Y, Layer, Drawn diameter, Amount, Mark planted, Remove from plan. Several selected: z-order and Remove.

## Extra

1. `plan_shape` local columns (app/db/models/garden_plan.py:58-98; migration m0012:58-123): garden_plan_id, kind, geometry, x_m, y_m, rotation_deg, width_m, depth_m, points, stroke_width_m, surface_kind, line_kind, symbol_id (String 120), text, text_size, relative_height_m, z_index, is_locked, garden_location_id, deleted_at, sync columns. No `props`, no `group_id`, no custom-symbol reference. A new field also needs `SHAPE_FIELDS` and `ShapeRecord` (app/db/repositories/plan_repo.py:44, :169) and `shape_fields` (GP/items.py:895), else duplicate and undo-of-delete lose it.
2. Unknown symbol_id: GP/scene.py:271-273 → plan_catalogue.py:72-77 (name) and GP/items.py:494 → GP/symbols.py:59-60 (`fallback.svg`). Unknown word on pull: `_coerce` (app/services/sync_service.py:2039) raises only for Enum columns (:2052). `plan_shape` word columns are plain String: stored, not dropped; an unknown `kind` is silently not drawn (GP/scene.py:237-277 has no else) and missing from Elements; unknown surface_kind draws as "other" (GP/symbols.py:94), unknown line_kind as wall (GP/items.py:366). Unknown payload keys such as `props` are ignored (sync_service.py:1650); later pushes omit them (app/db/sync_hooks.py:156). For Enum columns (e.g. plant_instance.current_status) an unknown word drops the whole change (sync_service.py:1446-1457), the cursor still advances (:1475). An unknown entity type is skipped (:1503).
3. Boxes for an edge snap: `obstacles()` (GP/tools.py:402) collects other items' scene rects, cached per drag (:1483), grid-indexed (:1497), but only areas, surfaces and plant markers. Better bases: `local_bounds` / `plan_outline` (GP/items.py:920, :943) with the `_VertexIndex` pattern (GP/tools.py:223, :1427).
