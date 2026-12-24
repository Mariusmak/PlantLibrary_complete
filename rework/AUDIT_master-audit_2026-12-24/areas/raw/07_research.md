# 07 — Web research: garden planners, plant pictures, plant facts

All pages were read on **2026-12-24** (session date). Sources are numbered `[n]`; the list with URLs is at the end.
Labels used:
- **page**: I read the page or PDF itself (web pages came through a summarising fetch tool, PDFs as extracted text).
- **search**: only a search-result summary. Treat as second-hand.
- **unconfirmed**: not found on a primary page. **judgement**: my own view or proposal, not a source fact.

## Read
- Planner manuals as text: GrowVeg user guides 2.5 and 3 `[1][2]`, Artifact Garden Planner help manual `[8]`.
- Feature, pricing, app-store and help pages of the other tools (list at the end).
- Licence and API pages of the picture and data sources; live test calls to Commons, Wikidata, GBIF, iNaturalist, Openverse.
- **Not read** (site refused or failed; not retried): gardenpuzzle.com (403), gbif.org/terms (403), inaturalist.org terms and API practices (403), eol.org terms (403), kew.org terms (403), plants.usda.gov home (timeout), pfaf.org copyright page (503). Perenual, Trefle and EPPO licence texts in full.
- I did not test any planner by hand. A "?" in the table means the pages did not say, not that the tool lacks it.
- I did not look at the project's code, so nothing here says what the product already has beyond the brief.

---

## Part A — Garden planners

### A.1 Tools

**GrowVeg Garden Planner** (the Almanac planner is the same engine; the guide names both) `[1][2][3][4][5]`
- For: vegetable and fruit growers. Web; works on tablet (iPadOS 12+) and phone `[2][3]`.
- Objects: beds, containers, paths, fences, sheds, greenhouses, tunnels, cold frames, cloches, irrigation, supports, compost, water butts. Four behaviours: fixed size; fixed width, free length (buildings sold in 4/5/6/8/10 ft widths); scalable in both directions; line objects (fence, path, hose, row cover) that can be curved `[2]`.
- Drawing: line with a curve handle; outline and filled rectangle, triangle, circle; text; exact size by double-click; grid, rulers, snap to grid; five fixed layers (structures, plants, text, irrigation, layout) with a layer lock; undo, copy/paste, selection box `[1][2]`. Background image of your own aerial photo (PNG/JPEG, max 30 MB), crop, scale, opacity; map-site screenshots are called too coarse `[6]` (search).
- Plants: single, row or block; spacing drawn as a coloured square (colour = crop family) with a plant count; square-foot mode; companions; rotation warnings from up to five earlier plans; succession by in-ground months and a month selector `[1][2]`.
- Sun: no sun map. Greenhouses and covers shift sowing dates `[2]`. Readers asked for a shade calculator `[5]`.
- Outputs: print, PDF, publish to a web page, plant list with calendar bars, parts list (count, length, area), e-mail reminders, journal `[2][5]`.
- Price: 7-day trial; US$35/year auto-renew, US$50 one year, US$85 two years; 5 plans a year `[4]`.

**Garden Planner (Artifact Interactive, smallblueprinter)** `[7][8]`
- For: home garden layout, mostly ornamental. Windows and Mac program. No phone version named.
- Objects: "over 2,100" symbols, all can be recoloured and resized; categories in a drop-down (names not listed on the page); "My Objects" for own saved objects and groups `[7][8]`.
- Drawing: straight, curved, shape (rectangle, circle, rounded) and freehand modes for beds, lawn, walls, fences, paving, decking, paths, pools, gravel, edging, shade areas, hoses, measurement lines, arrows, vines, light strings. Width/length/height/x/y/rotation typed in a properties box (height is record-only). Area or length shown for drawn shapes. Grid, rulers, snap, layers (hide, outline, transparent), lock, group, duplicate in a line, triangulation points to place things from two tape measurements. Image import (jpg/png) to trace; textured ground; drawn (decorative) shadows with a direction setting `[8]`.
- Plants: symbols; vegetable-bed wizard. No calendar found in the manual.
- Outputs: print to a set scale (e.g. 1 cm = 1 m), JPEG/PNG (transparent PNG), vector print to PDF, plant and object list as text/CSV/image, 3D view `[7][8]`.
- Price: one-time US$48 (US$38 sale), free trial `[7]`.

**GARDENA myGarden** `[9][10][11]`
- For: home owners planning layout and irrigation. Free web app; tablet and PC; phone can view, editing limited `[11]` (search).
- Objects: house, plants, furniture and more in categories and sub-categories; drag, resize, rotate. Surfaces (lawn, beds, paving, terrace, gravel, water) use anchor points: move or add corners, curve edges; surfaces cannot be rotated `[9][10]`.
- View: 1×1 m grid, scale bar, show/hide items, grid, surfaces `[9]`.
- Outputs: save, share by link, example gardens; sprinkler planner places sprinklers and pipes and gives a sketch and shopping list `[10]`.
- Price: free. Plants are symbols; no calendar or plant facts found.

**VegPlotter** `[12][13]`
- For: vegetable and allotment growers. Web plus iOS and Android.
- Objects: beds, paths, containers, sheds, hoop houses, drawn to scale; borders and boundaries with fences and gates that can be reshaped `[12][14]`(14 search).
- Plants: spacing shown while dragging (turns red when too close), custom spacing; square-foot style; companion and bad-neighbour warnings; rotation warning for the same family in the past 3 years; timeline of growing and harvest windows with clash and gap spotting; month menu "what can I plant now" `[12]`.
- Outputs: jobs list, notes and photos, print, share with one person (top plan) `[13]`.
- Price: free tier (40 plantings a year; the page also says 20), paid tiers, amounts not shown `[13]`.

**Planter** `[15]`
- For: square-foot vegetable beds. Web, iOS, Android.
- Grid layout, spacing per plant can be changed, companion (green) and combative (red) marks, sow/transplant calendar from frost dates, journal and seed inventory `[15]` (partly search).
- Price: free for 1 garden; US$24.99/year; US$99.99 lifetime `[15]`.

**Fryd** `[16][17]`
- For: European vegetable growers. Phone, tablet, web with sync.
- Beds from drag shapes, sizes in cm; 4,000+ varieties; space need and neighbour score while placing; crop rotation and follow-on crops; calendar, tasks, reminders; journal with photos `[16][17]`(17 search).
- Price: free; premium £9.99/month, £44.99/year, £179.99 lifetime `[16]`.

**Seedtime (layout)** `[18]`
- For: growers who plan by calendar. Web and app.
- Planting locations of any size or shape; landmarks (trees, buildings); layers panel; timeline slider per crop; plant and row spacing; space use over time; layout feeds the task list. Companion advice and location history were listed as "planned" `[18]`.
- Free plan: one layout, up to 8 rectangular beds `[19]` (search).

**Home Outside (also listed as Yard Planner)** `[20]`
- For: home owners, whole-yard concept plans. iPhone/iPad.
- 34 palettes, 800+ hand-drawn elements; resize, rotate, flip, group; snap to grid; rulers in m or ft; sketch tool; map tool that places corner pins and imports a measured map image; photo as background; north arrow; layers (add, rename, hide, lock, reorder); site-analysis symbols for light and moisture `[20]`.
- Price: US$3.99 `[20]`.

**iScape** `[21]`
- For: home owners and landscapers; photo/AR visuals. iOS.
- Design on a photo, in AR or 2D; product inventory of a design; PDF quote (Pro). Free: limited library, two saved designs. Pro US$29.99/month or US$299.99/year `[21]`.

**Gardenpuzzle** `[22]`
- For: quick visual sketches. Web, Mac, iOS.
- Background photo; search plants by name, size or type; paint water, paths, lawn; rotate fences and trellises; ready-made plant groups; four-season and month views. Add-on purchases US$/AU$5.99 each, 6 months premium 49.99 `[22]` (Australian store prices).

**Realtime Landscaping Plus / Architect** `[23]`
- For: serious home design, 3D. Windows.
- 5,900+ plants; houses, decks, gazebos, sheds; patios, drives, paths, retaining walls, fences; lights; terrain; photo import; walk-through shows which plants fall in shadow during the day; plant growth from 3 months to 20+ years. US$149 (Plus) `[23]`.

**SmartDraw (landscape templates)** `[24]` (search)
- For: drawing to scale, business use. Symbols for trees, bushes, walks, decks, water; custom scale incl. metric; import survey, blueprint PDF or satellite image and scale it; layers; symbol count; PNG/SVG/PDF export; share link.

**Also seen** (not in the table): Hortisketch: desktop web drag-and-drop layout with calendar; free tier one plan `[25]` (search). Gardener's Supply Kitchen Garden Planner: free square-foot beds, pre-planned gardens, printable map `[26]` (search). Shoot: 28,000+ plant database and a SketchUp plant-circle plug-in for designers, counts quantities `[27]`. PRO Landscape: professional photo imaging + CAD, plant library with own photos, US$90/month (search, `[28]`). Sun-map helpers exist as separate apps (e.g. sun hours per bed by month) `[29]` (search).

### A.2 Feature × tool
Y yes, P partly, N no, ? not stated on the pages read.
GV GrowVeg · AG Artifact Garden Planner · GM Gardena myGarden · VP VegPlotter · PL Planter · FR Fryd · ST Seedtime · HO Home Outside · IS iScape · GP Gardenpuzzle · RL Realtime Landscaping · SD SmartDraw

| Feature | GV | AG | GM | VP | PL | FR | ST | HO | IS | GP | RL | SD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ready object library | Y | Y | Y | Y | P | P | P | Y | Y | Y | Y | Y |
| Resize with handles | Y | Y | Y | ? | ? | Y | Y | Y | ? | ? | Y | Y |
| Type exact sizes | Y | Y | ? | ? | ? | Y | ? | ? | ? | ? | Y | ? |
| Simple filled shapes | Y | Y | Y | Y | P | Y | Y | Y | ? | P | Y | Y |
| Free polygon surfaces | P | Y | Y | P | ? | ? | Y | P | ? | P | Y | Y |
| Curved edges | Y | Y | Y | ? | ? | ? | ? | P | ? | ? | Y | Y |
| Freehand drawing | ? | Y | ? | ? | ? | ? | ? | Y | ? | P | ? | ? |
| Path/fence line tool | Y | Y | ? | Y | ? | ? | ? | ? | ? | ? | Y | Y |
| Grid | Y | Y | Y | ? | Y | ? | ? | Y | ? | ? | ? | ? |
| Snap | Y | Y | ? | ? | Y | ? | ? | Y | ? | ? | ? | ? |
| Rulers / scale bar | Y | Y | P | ? | ? | ? | ? | Y | ? | ? | ? | Y |
| Measure/dimension lines | P | Y | ? | ? | ? | ? | ? | ? | ? | ? | ? | Y |
| Layers | Y | Y | P | ? | ? | ? | Y | Y | ? | ? | ? | Y |
| Lock / group / duplicate | Y | Y | P | ? | ? | ? | ? | Y | ? | ? | P | ? |
| Photo/plan as background | Y | Y | ? | ? | ? | ? | ? | Y | Y | Y | Y | Y |
| Built-in map/satellite import | N | N | ? | ? | ? | ? | ? | Y | ? | ? | ? | ? |
| Scale the background image | P | P | ? | ? | ? | ? | ? | Y | ? | ? | ? | Y |
| Spacing shown, plants counted | Y | P | ? | Y | Y | Y | Y | ? | P | ? | ? | P |
| Growth by year / mature size | ? | P | ? | ? | ? | ? | ? | ? | ? | ? | Y | ? |
| Square-foot mode | Y | ? | ? | Y | Y | ? | Y | ? | ? | ? | ? | ? |
| Companion hints | Y | ? | ? | Y | Y | Y | P | ? | ? | ? | ? | ? |
| Rotation warnings | Y | ? | ? | Y | ? | Y | N | ? | ? | ? | ? | ? |
| Month view / succession | Y | ? | ? | Y | ? | Y | Y | ? | ? | Y | P | ? |
| Sow/harvest calendar | Y | N | ? | Y | Y | Y | Y | ? | ? | ? | ? | ? |
| Sun/shade simulation | N | N | ? | ? | ? | ? | ? | N | ? | ? | Y | ? |
| 3D or AR view | ? | Y | ? | ? | ? | ? | ? | ? | Y | N | Y | ? |
| Plant/object list | Y | Y | P | P | ? | ? | P | ? | Y | ? | ? | Y |
| Print / image / PDF | Y | Y | P | Y | ? | ? | ? | P | Y | ? | ? | Y |
| Share | Y | P | Y | P | ? | P | ? | Y | Y | ? | ? | Y |
| Phone or tablet | Y | N | P | Y | Y | Y | Y | Y | Y | Y | ? | ? |
| Works offline | ? | Y | ? | ? | ? | ? | ? | ? | ? | P | Y | ? |
| Free use possible | P | P | Y | Y | Y | Y | Y | N | P | Y | P | ? |

Notes: "offline Y" for AG and RL rests on them being installed programs (judgement). "N" for map import in GV/AG: they accept your own image file only.

### A.3 What a gardener notices at once (ranked; ranking is judgement)

| # | Feature | Best at it | Why it matters |
|---|---|---|---|
| 1 | Draw any bed, lawn or terrace shape with straight and curved edges, then type exact sizes | Artifact `[8]`; myGarden for easy corner editing `[9]` | Real gardens are not rectangles; a wrong outline makes the whole plan untrusted. |
| 2 | Trace over a photo or site plan set to true scale | SmartDraw `[24]`; Home Outside map tool `[20]` | Nobody wants to measure a whole garden by hand first. |
| 3 | True-size plants with automatic spacing, count and "too close" warning | VegPlotter `[12]`; GrowVeg `[2]` | It answers "how many do I buy and do they fit?" |
| 4 | Month/season view (what is there, what blooms, what is free) | GrowVeg month list `[2]`; Seedtime timeline `[18]`; Gardenpuzzle seasons `[22]` | A garden changes; one static picture misleads. |
| 5 | Mature size and growth over years | Realtime Landscaping `[23]` | Stops the classic mistake of planting a tree that later shades the beds. |
| 6 | Sun and shade by date and hour | Realtime Landscaping `[23]` | Sun decides what can grow where. |
| 7 | Sowing/planting calendar made from the plan and local frost dates | GrowVeg `[3][5]` | Turns a drawing into a to-do list. |
| 8 | Companion and crop-rotation warnings while placing | VegPlotter `[12]`; GrowVeg (5 years) `[2]` | Advice arrives at the moment of the decision. |
| 9 | Print to a set scale plus plant and parts list (count, length, area), CSV/PDF | Artifact `[8]`; GrowVeg parts list `[2]` | The plan goes outside and to the shop. |
| 10 | Same plan on phone or tablet in the garden, synced | Fryd `[16]`; VegPlotter `[12]` | Changes happen with dirty hands outside, not at the desk. |

Cheap extras every good editor has: layers with lock, group, duplicate-in-a-line, undo, saved own objects `[2][8][20]`.

### A.4 Proposed object catalogue (judgement; 15 categories, about 150 objects)
Base: object kinds seen in `[2][8][9][12][20][23]`. Notation: **F** fixed symbol (scale only); **P(..)** parametric; **A** free area (polygon); **L** free line. Sizes in metres are **proposed defaults**; only those in A.5 have a source.

**1 Trees and shrubs by shape (15)**
round tree small P(⌀,h) 4/5 · round tree medium P(⌀,h) 6/10 · large tree P(⌀,h) 10/18 · columnar tree P(⌀,h) 1.5/7 · weeping tree P(⌀,h) 4/4 · multi-stem tree P(⌀,h) 4/5 · conifer P(⌀,h) 3/8 · dwarf conifer P(⌀) 1.0 · fruit standard P(⌀) 5 · fruit half-standard P(⌀) 4 · fruit bush tree P(⌀) 3 · espalier P(len,h) 3.0×1.8 · round shrub P(⌀) 1.5 · spreading shrub P(⌀) 2.0 · rose bush P(⌀) 0.8

**2 Hedges (6)**
clipped hedge L P(w,h) 0.5/1.5 · informal hedge L 1.0/2.0 · low edging hedge L 0.3/0.4 · tall conifer screen L 0.8/2.5 · flowering hedge L 1.2/1.5 · berry row on wires L P(len) 0.6 wide

**3 Beds and raised beds (10)**
rectangular bed P(l,w) 3.0×1.2 · free-shape bed/border A · round bed P(⌀) 2.0 · keyhole bed P(⌀) 2.0 · herb spiral P(⌀,h) 2.0/0.8 · raised bed low P(l,w,h) 2.0×1.0×0.4 · raised bed tall P 2.0×1.0×0.8 · square-foot bed P 1.2×1.2 · table planter P 1.2×0.6×0.8 · tiered planter F ⌀0.6

**4 Lawn, ground cover and planting patches (13)**
lawn A · flower meadow A · clover lawn A · ground-cover planting A · mulch A · bare soil A · artificial turf A · perennial clump P(⌀) 0.5 · perennial drift A · ornamental grass P(⌀) 0.8 · fern P(⌀) 0.6 · bulb patch P 1.0×0.5 · annual flower patch P 1.0×1.0

**5 Paths, paving, edging, steps (12)**
gravel path L P(w) 1.0 · bark path L 0.6 · grass path L 0.6 · paver path L 0.9 · stepping stones L P(⌀,spacing) 0.4/0.6 · boardwalk L 0.9 · patio paving A · timber deck A · gravel/stone area A · driveway L/A 3.0 · steps P(w,n,tread) 1.2/3/0.3 · edging line L 0.1

**6 Walls, fences, gates (11)**
panel fence L P(panel,h) 1.8/1.8 · picket fence L h1.0 · mesh panel fence L P(panel,h) 2.5/1.0 · wire fence L h1.25 · post-and-rail L h1.2 · woven screen L h1.8 · brick wall L P(t,h) 0.24/1.8 · dry stone wall L 0.5/1.0 · retaining wall L P(t,h) 0.25/0.5 · pedestrian gate P(w) 1.0 · double gate P(w) 3.0

**7 Buildings (11)**
house outline A · garage P 3.0×6.0 · carport P 3.0×5.0 · tool cabinet F 1.8×0.8 · shed small P 1.8×1.2 · shed medium P 2.4×1.8 · shed large P 3.0×2.4 · summer house P 3.0×3.0 · gazebo P(⌀) 3.0 · bike shed P 2.0×1.2 · wood store P 2.4×0.8

**8 Greenhouse, cold frames, crop cover (10)**
greenhouse small P 1.9×1.9 · greenhouse medium P 2.5×1.9 · greenhouse large P 3.8×2.5 · lean-to greenhouse P 2.5×1.3 · mini greenhouse P 1.2×0.6 · polytunnel P(w,len) 3.0×4.0 · tomato shelter P 2.0×0.8 · cold frame P 1.2×0.6 · row cover L P(w) 0.6 · cloche F ⌀0.3

**9 Water and irrigation (13)**
rain barrel P(⌀) 0.6 (210 l) · square water tank 300 l F 0.8×0.6 · IBC tank F 1.2×1.0 · tap F 0.2 · pond A · preformed pond P 1.5×1.2 · raised pond P 1.5×1.2 · bird bath F ⌀0.5 · water feature P(⌀) 1.0 · swimming pool P(⌀ or l,w) 3.6 · sprinkler P(radius) 4.0 · drip line / hose L · hose reel F 0.5×0.4

**10 Compost and utilities (9)**
compost bin F 0.75×0.75 (about 340 l) · slatted compost bay P 1.0×1.0 · three-bay compost P 3.0×1.0 · tumbler F 0.8×0.8 · wormery F ⌀0.5 · wheelie bin F 0.6×0.75 · rotary dryer P(⌀) 1.8 · potting bench P 1.2×0.6 · heap (soil, mulch) P 1.5×1.5

**11 Furniture and play (13)**
table P 1.5×0.9 · round table P(⌀) 1.0 · chair F 0.6×0.6 · bench P(w) 1.5×0.6 · lounger F 2.0×0.7 · parasol P(⌀) 3.0 · hammock F 3.5×1.0 · barbecue F 1.2×0.6 · fire bowl F ⌀0.8 · sandpit P 1.5×1.5 · trampoline P(⌀) 3.05 · swing set F 2.5×1.8 · paddling pool/hot tub P(⌀) 1.8

**12 Pots and containers (8)**
pot small P(⌀) 0.2 · pot medium P(⌀) 0.35 · pot large P(⌀) 0.6 · square planter P 0.5×0.5 · trough P(l) 0.8×0.2 · half barrel F ⌀0.7 · grow bag F 1.0×0.35 · hanging basket F ⌀0.35

**13 Lighting and power (6)**
path light F 0.15 · spotlight F 0.15 · wall light F 0.2 · light string L · outdoor socket F 0.15 · solar panel P 1.7×1.1

**14 Supports and trellises (8)**
trellis panel P(w,h) 1.8×1.8 · obelisk P(⌀,h) 0.5/1.8 · tomato cage/stake F ⌀0.4 · bean wigwam P(⌀,h) 1.2/2.0 · pea/bean netting L · wire frame L · rose arch F 1.4×0.4 (h 2.2) · pergola P 3.0×3.0 (h 2.3)

**15 Animals and wildlife (9)**
bird box F 0.2 · bird feeder F 0.3 · insect hotel F 0.4×0.15 · hedgehog house F 0.6×0.4 · beehive F 0.5×0.5 · log pile P 1.0×0.5 · stone pile P 1.0×1.0 · chicken coop P 2.0×1.0 · chicken run A

Count: 15+6+10+13+12+11+11+10+13+9+13+8+6+8+9 = **154**.
Helpers that are not objects but every tool has: label, measurement line, north arrow, shade area `[8][20]`.

### A.5 Real sizes to use as defaults

| Item | Size | Source |
|---|---|---|
| Bed width | about 1.2 m (reach from both sides); RHS: under 1.5 m | `[30]` search |
| Raised-bed depth | 0.3 m shallow crops; 0.45 m+ most; on paving 0.45–0.6 m | `[30]` search |
| Raised-bed height for working | 0.8–1.0 m standing; 0.5–0.65 m sitting | `[31]` search, mixed sites |
| Path for wheelbarrow | at least 0.45 m (one RHS page) or 0.6 m (older); wheelchair 1 m+ | `[30]` search |
| Garden paths (German advice) | main 0.9–1.2 m; side 0.4–0.8 m | `[32]` search |
| Greenhouse widths | sold in 4, 5, 6, 8, 10 ft (1.22–3.05 m) | `[2]` page |
| Small greenhouse | 1.9×1.9×1.95 m (3.6 m²); also 2.5×1.9, 2.5×3.1 | `[33]` search, retailers |
| Rain barrel | 210 l: ⌀0.6, h 1.1 m; 300 l: 0.78×0.58×0.88 m | `[34]` search, retailers |
| IBC tank 1000 l | 1.2×1.0×1.16 m | `[35]` search, retailers |
| Compost bin 340 l | 0.75×0.75×0.84 m; other models 0.78×0.78×1.04 | `[36]` search, retailers |
| Shed (UK nominal) | 6×4 ft = 1.83×1.22; 7×5 = 2.13×1.52; 8×6 = 2.44×1.83; 10×8 = 3.05×2.44 m (real footprints differ a little) | `[37]` search |
| Privacy fence panel | 1.8×1.8 m | `[38]` search, retailers |
| Double-rod mesh panel | 2.51 m long (some 2.50), e.g. 1.03 m high; post spacing about 2.52 m | `[39]` search |
| Trampoline | ⌀3.05 m common | `[40]` search |
| Sandpit | 1.5×1.5 m | `[40]` search |

**Unconfirmed** (no source read; my defaults): polytunnel and cold-frame sizes, pots, furniture other than bench/table, buildings other than sheds, all plant crown sizes. Plant sizes should come from the plant record, not from the symbol.

---

## Part B — Plant pictures and licences

### B.1 Sources

**Wikimedia Commons** `[41]`–`[47]`
- Offers: free files; good for European and garden plants, often flower/leaf categories.
- Licences: CC0, PD, CC BY, CC BY-SA (many versions and country ports), GFDL and others per file.
- Terms: credit the creator (not the uploader); name the licence where required; hotlinking "possible, but is not recommended" `[41]`. So keeping own copies is normal reuse.
- API rules: descriptive User-Agent with contact is required, else possible 403 `[42]`; 10 requests/min if unidentified, 200/min with a proper User-Agent; at most 3 in parallel; obey 429 `Retry-After` `[43]`. Thumbnails only at standard widths 20, 40, 60, 120, 250, 330, 500, 960, 1280, 1920, 3840 px `[44]`; ask the API (`iiurlwidth`), do not build URLs.
- Query (tested): `https://commons.wikimedia.org/w/api.php?action=query&format=json&titles=File:<name>&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=960` `[45]`. By category (tested): `...&list=categorymembers&cmtitle=Category:Rosa_canina_leaves&cmtype=file` `[46]`. Search: `generator=search&gsrnamespace=6&gsrsearch=<name>` (search was "too busy" in my test).
- Fields: `extmetadata.Artist` (author, may contain HTML), `Credit`, `LicenseShortName`, `License` (e.g. `cc-by-sa-3.0`), `LicenseUrl`, `UsageTerms`, `AttributionRequired`, `ObjectName` (title); `url`, `thumburl`, `descriptionurl` (source page) `[45]`.
- **Trap (seen in test)**: `File:Sunflower_sky_backdrop.jpg` reports only GFDL 1.2 in `LicenseShortName`/`LicenseUrl`, while its categories and permission text also say CC BY-NC 3.0 `[45]`. Accept a file only if `License` is on an allow-list; otherwise skip it. `extmetadata` shows one licence, not all.

**Wikidata P18** `[47][48]`
- Data is CC0 `[49]`; the picture keeps its own Commons licence.
- One general "representative" image per taxon, no flower/leaf split `[47]`.
- Query (tested): `SELECT ?item ?img WHERE { ?item wdt:P225 "Rosa canina" . OPTIONAL { ?item wdt:P18 ?img } }` at `query.wikidata.org/sparql` gave Q146066 with two files `[48]`. Then ask Commons for licence and author.

**GBIF occurrence media** `[50]`–`[55]`
- Offers: millions of observation and specimen photos (many from iNaturalist). Not curated; herbarium sheets mixed in.
- Licences: the media licence is separate from the record licence; read `media[].license` `[54]` (search). Data sets are CC0, CC BY or CC BY-NC `[53]` (search), but **media can be anything**: my test with `license=CC_BY_4_0` also returned media under by-nc, by-nc-nd and "No Rights Reserved" `[52]`.
- Query (tested): `api.gbif.org/v1/species/match?name=Rosa%20canina` → `usageKey` `[55]`; `api.gbif.org/v1/occurrence/search?taxonKey=<key>&mediaType=StillImage&license=CC0_1_0` `[51]`. Fields: `media[].identifier` (file), `creator`, `rightsHolder`, `license` (URL), `references` (source page).
- Image cache: `api.gbif.org/v1/image/cache/occurrence/<gbifId>/media/<md5(identifier)>`, size prefix like `200x`, max 1200 px; keep scripts to **one connection** `[50]`.
- No key for search. User-Agent with URL or e-mail "highly recommended"; 429 possible `[56]`.
- Terms page itself not readable (403).

**iNaturalist** `[57]`–`[61]`
- Offers: curated "taxon photos" (11 for Rosa canina) and observation photos; wild plants mostly, few cultivars.
- Licences: CC0, CC BY, CC BY-NC (**default**), and also NC-ND etc.; some all-rights-reserved `[57][59]`.
- Open data on AWS: original 2048, large 1024, medium 500, small 240, thumb 100, square 75 px at `inaturalist-open-data.s3.amazonaws.com/photos/<id>/<size>.<ext>`; monthly TSV tables with licence and observer `[58]`. Suggested credit: "© Name, some rights reserved (CC-BY-NC)" or "Name, no rights reserved (CC0)" `[58]`.
- Query (tested): `api.inaturalist.org/v1/taxa?q=<name>&rank=species` → `default_photo`; `/v1/taxa/<id>` → `taxon_photos[].photo.license_code`, `attribution`, URL `[59][60]`. No key needed for reads.
- Limits: about 60 requests/min; over 5 GB/hour or 24 GB/day of media may get a permanent block `[61]` (search; official page 403). 10,000/day figure **unconfirmed**.

**Pl@ntNet** `[62][63]`
- Offers: identification API; returns reference pictures. Images "usually" CC BY-SA; reuse, also commercial, with attribution and share-alike; credit form "Photo(s): user / Pl@ntNet, CC BY-SA"; fields `author`, `license`, `citation` `[63]`.
- Key required. Free 500 identifications/day; more is paid (€1,000 per 200,000 a year) `[62]`. Storing copies: not addressed; the general site terms restrict reproduction, so **ask before bulk storing** (unconfirmed).
- Its pictures are sorted by plant organ (flower, leaf, ...) — from my own knowledge, **unconfirmed** today.

**Flickr** `[64]`
- Licences per photo: all-rights-reserved and the CC set.
- API terms: key required; keep photos only for "reasonable periods"; delete on owner request within 24 h; NC photos not in a commercial app; show "This product uses the Flickr API but is not endorsed or certified by SmugMug, Inc." Bad fit for a permanent store. No species names, only tags (judgement).

**Openverse** `[65]`–`[67]`
- Search over openly licensed images (Flickr, Commons and more). Fields (tested): `title, creator, creator_url, license, license_version, license_url, foreign_landing_url, url, thumbnail, attribution, width, height` `[65]`.
- Terms: it does **not verify licences**; you must check; attribute; say the product uses Openverse and is not endorsed; obey limits `[66]`. Works without a key (tested); registering raises limits `[67]`; numbers unconfirmed.
- Text search on tags only; wrong species likely (judgement). Use to find, verify at source.

**Encyclopedia of Life** `[68]` (search; terms page 403)
- Collects media from others; licence per item (CC0, BY, BY-SA, BY-NC); `api.eol.org` records carry licence and owner. Adds little over GBIF/iNaturalist/Commons (judgement).

**USDA PLANTS** `[69]` (search)
- Most images **need permission** from the rights holder; some are free of copyright; credit always. US flora. Use only images flagged public domain.

**Biodiversity Heritage Library** `[70]`
- Old botanical plates. Public-domain items free, also commercially; "no known copyright" use with care; in-copyright items usually CC BY-NC-SA 4.0. Credit: "Image from the Biodiversity Heritage Library. Contributed by [institution]." Check each item's copyright status. API and key: not checked. Drawings, not photos.

**Unsplash** `[71][72]`: licence allows free use also commercially, no credit required, not for building a similar service `[71]`. But the **API guidelines demand hotlinking** their URLs, a download ping and credit with links; 50 requests/hour in demo, more after review `[72]` (search). So no own copies through the API.
**Pexels** `[73][74]`: free use and changes; no unaltered selling; API needs key, a visible Pexels link, credit where possible; 200/hour, 20,000/month. Caching not addressed.
**Pixabay** `[75][76]`: free use without credit; no standalone distribution; API needs key, 100 per 60 s, results cached 24 h, no permanent hotlinking (download to your server), **no systematic mass download**.
All three stock sites have no scientific names, so species accuracy is poor (judgement).

**Trefle** `[77]`: API lists images (about 30 % of species), sources include Wikimedia; per-image licence must be checked at source.
**Perenual** `[78]`: image objects carry `license_name`, `license_url` (sample CC BY-SA 2.0); storage terms not read.
**Plants of the World Online** `[79]` (search): images carry mixed licences (some CC BY 3.0, others CC BY-NC-SA 3.0); no public API terms found.
**World Flora Online** `[80]` (search): taxonomy CC0; text and images CC BY 4.0 "unless otherwise noted", but sources on a page can be NC-SA or all rights reserved. Check each.

### B.2 Table
"Copy" = may we keep it on our server. "Free app"/"Sold" = may we show it. Cells say what the licence/terms allow (my reading), for items under an accepted licence.

| Source | Licences seen | Copy | Free private app | Sold app | Credit | Key | Garden-plant quality (judgement) |
|---|---|---|---|---|---|---|---|
| Commons | CC0, PD, BY, BY-SA, GFDL, some NC | yes | yes | yes, except NC files | yes (not CC0/PD) | no (User-Agent) | good |
| Wikidata P18 | picture = Commons licence | yes | yes | as Commons | as Commons | no | good, one per species |
| GBIF media | CC0, BY, BY-NC, NC-ND, free text | yes, if licence allows | yes | only CC0/BY/BY-SA | yes | no | mixed |
| iNaturalist | CC0, BY, BY-NC (default), others, ARR | yes, CC ones | yes, CC ones | only CC0/BY/BY-SA | yes | no | mixed (wild plants) |
| Pl@ntNet | mostly BY-SA | unclear (ask) | yes | yes (paid API if commercial beyond free) | yes | yes | good for organs (unconfirmed) |
| Flickr | ARR + CC set | only "reasonable periods" | yes | non-NC only | yes + notice | yes | mixed |
| Openverse | CC set, PD (unverified) | per source | per source | per source | yes + "made using" | optional | mixed |
| EOL | per item | per item | per item | non-NC only | yes | ? | mixed |
| USDA PLANTS | mostly permission only; some PD | PD only | PD only | PD only | yes | no | poor (US) |
| BHL | PD; BY-NC-SA 4.0 | yes | yes | PD only | yes (asked) | ? | drawings only |
| Unsplash | own licence | not via API | yes (hotlink) | yes (hotlink) | yes via API | yes | poor for species |
| Pexels | own licence | unclear | yes | yes | link required | yes | poor for species |
| Pixabay | own licence | yes, no mass download | yes | yes, not standalone | say where from | yes | poor for species |
| Trefle | per upstream source | per source | per source | per source | yes | yes | mixed |
| Perenual | per image (BY-SA seen) | unclear | likely | paid plan | yes | yes | mixed |
| POWO | BY 3.0, BY-NC-SA | per image | per image | BY only | yes | no API | mixed |
| WFO | BY 4.0 default, others | per image | per image | check each | yes | no | poor for gardens |

### B.3 Which Creative Commons licences are safe
Legal base: CC 4.0 defines NonCommercial as "not primarily intended for or directed towards commercial advantage or monetary compensation" `[82][83]`. Under 4.0, format changes and technical modifications "never produces Adapted Material" `[81]`. The CC FAQ says whether a change is an adaptation depends on copyright law; a crop must be indicated `[83]`. CC's wiki calls a purely mechanical change or simple crop not an adaptation `[84]` (search). **No CC page read says "a thumbnail is not an adaptation"** — unconfirmed. My reading: a plain resize is a technical change, not an adaptation (4.0). Older 2.x/3.0 licences: similar wording assumed, not checked.

| Licence | (a) private non-commercial app | (b) product sold later | Reason |
|---|---|---|---|
| CC0 | yes | yes | Rights waived; credit is courtesy. |
| PDM / public domain | yes | yes | No copyright known; PDM is a label, not a grant, so check old works and country. |
| BY | yes | yes | Credit, licence link, say if changed `[81]`. |
| BY-SA | yes | yes, with care | Share-alike applies to adapted pictures, not to the app. Do not edit, or release the edited picture under BY-SA (my reading). |
| BY-NC | yes | **no** | Commercial use not granted `[82]`. |
| BY-NC-SA | yes | **no** | Same, plus share-alike. |
| BY-ND | yes, unchanged or resized | yes, unchanged or resized | No sharing of adaptations `[84]`. Do not crop (e.g. square thumbnails); letterbox. |
| BY-NC-ND | yes, unchanged or resized | **no** | Both limits. |

Advice (judgement): store only **CC0, PD, BY, BY-SA** automatically. Then a later sale needs no picture clean-up. Keep NC only if the user picks it by hand, with a flag `commercial_ok=false`.

### B.4 Credit line and licence identifiers
CC recommends **TASL**: Title, Author, Source, License; title only if one exists; use the author name the licensor asks for; link source and licence deed `[85]`. Under 4.0 also: keep copyright/disclaimer notices and say if you changed it `[81][83]`.
Template: `"<Title>" by <Author>, <licence name> (<licence link>), via <source name> (<source page link>). Changes: resized.`

Store per picture: title, author, author link, source page, file URL, licence id, licence URL, modification note, retrieval date.

Normalising licence URLs (judgement; forms observed `[45][51][52][65]`):
1. Lower-case; drop `http://`/`https://`, `www.`, trailing `/`, `/legalcode…`, `/deed…`.
2. `creativecommons.org/publicdomain/zero/1.0` → `CC0-1.0`; `.../publicdomain/mark/1.0` → `PDM-1.0` (own id).
3. `creativecommons.org/licenses/<code>/<version>[/<port>]` → `CC-<CODE>-<version>[-<PORT>]`, e.g. `by-sa/4.0` → `CC-BY-SA-4.0`, `by-sa/3.0/de` → `CC-BY-SA-3.0-DE`.
4. Anything else → unknown → do not store.
- GBIF forms seen: `http://creativecommons.org/licenses/by-nc/4.0/` (media), `.../4.0/legalcode` (record), `http://creativecommons.org/publicdomain/zero/1.0/` and `/legalcode`, `https://` variants under `extensions`, and the free text `No Rights Reserved` `[51][52]`. Treat free text as unknown unless mapped on purpose.
- Commons: `License` = `cc-by-sa-3.0`, `LicenseUrl` = `http://creativecommons.org/licenses/by-sa/3.0/` `[45]`.
- iNaturalist: `license_code` = `cc-by-nc` without version `[59]`; GBIF's copies of those photos show 4.0 `[52]`.
- Openverse: `license` = `by-sa` + `license_version` = `2.0` `[65]`.

### B.5 Order of sources for "whole plant, flower, leaf" (judgement)
The user's own photo always wins.
1. **Commons via Wikidata P18** — one hand-picked, representative picture; good lead picture; clear licence fields.
2. **Commons categories and search** ("<name> flowers", "<name> leaves", habit; prefer featured/quality files) — same licence handling, organ is in the category name. Best chance for cultivars.
3. **Pl@ntNet** — likely the best organ-sorted flower and leaf pictures, CC BY-SA; needs a key and a check on storing.
4. **iNaturalist taxon photos**, filtered to CC0/BY/BY-SA — community-curated, right species; no organ field, so a person or a check must sort them.
5. **GBIF media** (CC0, then BY) — widest cover, least curated; fallback.
6. **Openverse / Flickr** — only as a finder with a manual check; labels are tags.
7. **BHL plates** — a nice drawing when no photo exists.
Do not use stock sites, USDA (permission), POWO/WFO (mixed per page) automatically.
Licence rule in one line: **auto-store only CC0, PD, CC BY, CC BY-SA, with author, licence link and source page; skip everything unknown, NC or all rights reserved.**

---

## Part C — Open plant facts

| Source | Useful fields | Licence | API / dump | State | Checked |
|---|---|---|---|---|---|
| Wikidata | names, synonyms, taxonomy, ids, image; care fields thin (**unconfirmed**, not counted) | CC0 | SPARQL, dumps | alive | `[48][49]` |
| GBIF species API | accepted name, synonyms, classification, ids; no care data | backbone CC BY 4.0 | API | alive | `[55][86]` |
| World Flora Online | accepted names; descriptions per source | taxonomy CC0; text CC BY 4.0 or per source | download, Zenodo | alive | `[80]` search |
| POWO (Kew) | names, native range | metadata CC BY; images mixed | no documented public API found | alive | `[79]` search |
| USDA PLANTS characteristics | height at maturity (ft), bloom period, shade tolerance, pH min/max; about 2,000 species + 500 cultivars, approximate | public domain statement **not found** | CSV download | alive | `[87]` search |
| Trefle | growth, edibility, distribution, images; growth conditions filled only 1.5 % | database CC BY 4.0, upstream licences per record | API key; 60 or 120/min (pages disagree) | alive (beta) | `[77]` page, `[88]` search |
| Perenual | watering, sunlight, toxicity, care guides, hardiness map | terms not read | free: 100 requests/day, species 1–3000; commercial from US$59.99/month | alive, mostly paid | `[89]` page |
| Permapeople | water, light, USDA zone, soil, edibility, companions; height, pH on profiles; bloom and toxicity unconfirmed | **CC BY-SA 4.0** | API key; 180/min, 2,500/h; no free commercial use | alive | `[90]` page, `[91]` search |
| Plants For A Future | edibility, hazards, habit, height, soil, sun, hardiness (field list from my knowledge) | CC BY-NC-SA (pages name different versions) or paid copy US$50 home / US$150 commercial | paid download (Excel/CSV/DB) | alive | `[92]` search |
| Practical Plants | PFAF-like wiki data | non-commercial with attribution (variant unconfirmed) | no dump found | **archived, read-only** | `[93]` search |
| OpenFarm | crop care | data CC0 (per the FarmBot copy) | old repository only | **shut down April 2025** | `[94]` search |
| ASPCA toxic plant list | toxic to dogs, cats, horses | **no copy or storage without written permission** | none | alive | `[95]` page |
| German federal list of especially poisonous plants (2021) | botanical and German names, toxic parts, risk category for small children | official notice; likely free to use under German law (§5 UrhG) — **unconfirmed** | PDF | alive | `[96]` search |
| EPPO | codes, names, pests and hosts | EPPO Open Data Licence | free account, REST | alive | `[97]` search |
| FloraWeb (BfN) | German wild flora, status, range maps | all rights reserved unless marked; distribution data CC BY 4.0 | partial downloads | alive | `[98]` search |
| NaturaDB | garden plant facts (German) | own terms; **no open licence found** | no API found | alive | `[99]` search |
| Flora Incognita | identification | **no API or data terms found** | none public | alive (app) | `[100]` page/search |
| Naturgarten | — | not found / not checked | — | — | — |

**Most useful three** (judgement):
1. **Permapeople** — closest to the wanted care fields, storable with credit and share-alike; blocks free commercial use, so ask before any sale.
2. **GBIF species API (plus Wikidata CC0)** — the clean backbone: names, synonyms, ids to join everything else. No care data.
3. **Plants For A Future** — deepest care and hazard text; fine for a private app (NC), a paid licence or new source needed for sale (check that the paid copy allows redistribution).
Special case: for child toxicity, use the German federal list first; for pets no freely storable list was found.
No open source read gives reliable **bloom months, sowing and harvest months** for European garden plants. Those likely need own curation (judgement).

---

## Findings for the lead (short, actionable)
1. Licence data must be allow-listed per picture; Commons can report only one of several licences `[45]`, and GBIF filters do not guarantee the media licence `[52]`.
2. Commons needs a real User-Agent and standard thumbnail widths, else 403/429 `[42][44]`.
3. Planner gaps to check against the product (not verified): free curved surfaces with typed sizes, photo trace with scale, mature-size display, month view, sun/shade, scaled print and lists.
4. Catalogue: 30 symbols today vs about 150 proposed; make most of them parametric, so fewer drawings are needed.

## Sources (all read 2026-12-24)
1 https://www.growveg.co.uk/downloads/gardenplanneruserguide.pdf
2 https://www.growveg.com/downloads/gardenplanneruserguidev3.pdf
3 https://www.growveg.com/garden-planner-intro.aspx
4 https://www.growveg.com/subscribeinfo.aspx
5 https://www.growveg.com/guides/its-here-our-new-and-improved-garden-planner/
6 https://intercom-help.eu/garden-planner/en/articles/303618-adding-a-background-image-phone
7 https://smallblueprinter.com/garden/
8 https://smallblueprinter.com/garden/helmanual.pdf
9 https://www.gardena.com/int/c/discover/mygarden-planning-tools/garden-planner/faq/studio
10 https://www.gardena.com/int/c/discover/mygarden-planning-tools/garden-planner/faq/objects and https://www.gardena.com/uk/garden-life/garden-planner/
11 https://www.gardena.com/de/c/entdecke/mygarden/planungstool/faq-gartenplaner/mygarden-studio
12 https://vegplotter.com/
13 https://vegplotter.com/pricing
14 https://vegplotter.com/blog/bordersandboundaryshapes
15 https://planter.garden/
16 https://apps.apple.com/gb/app/fryd/id1492138640
17 https://fryd.app/en/support/how-can-i-set-up-my-garden-beds-within-the-app
18 https://help.seedtime.us/en/articles/8371351-introducing-seedtime-layout
19 https://seedtime.us/pages/pricing
20 https://apps.apple.com/us/app/home-outside/id440420011
21 https://apps.apple.com/us/app/iscape-landscape-design/id439688430
22 https://apps.apple.com/au/app/gardenpuzzle-plan-a-garden/id1090920347
23 https://ideaspectrum.com/home-landscaping-software/
24 https://www.smartdraw.com/landscape-design/how-to-create-a-landscape-design.htm and https://www.smartdraw.com/garden-plan/garden-design-layout-software.htm
25 https://gardensavvy.com/pricing/
26 https://www.gardeners.com/kitchen-garden-planner
27 https://articles.shootgardening.com/shootplantplanner and https://shootgardening.com
28 https://www.capterra.com/p/126135/PRO-Landscape/
29 https://shadowmap.org/learn/plan-a-smarter-garden-with-shadowmap
30 https://www.rhs.org.uk/garden-features/raised-beds and https://www.rhs.org.uk/soil-composts-mulches/no-dig-gardening
31 https://www.moebel.de/magazin/outdoor/hochbeete-im-garten-praktische-gartenarbeit-auf-augenhoehe and https://www.news.at/a/hochbeet
32 https://www.hausjournal.net/gartenweg-breite and https://www.gartenjournal.net/gartengestaltung/gartenweg
33 https://www.kaufland.de/product/534492707/ and https://www.obi.de/p/3190303/kgt-gewaechshaus-alu-blank-6-81-m-
34 https://toom.de/p/regentonne-rainbowl-grau-210-l/4304093 and https://www.obi.de/p/5238993/regentonne-300-l-mit-deckel-und-hahn-78-cm-x-58-cm-x-88-cm
35 https://www.obi.at/p/2495901/container-1000-liter-ibc-mit-un-kennzeichnung-lxbxh-120-x-100-x-117-cm
36 https://www.galaxus.ch/en/s4/product/keter-deco-composter-340-l-composter-garden-bag-6050287 and https://www.diy.ie/departments/verve-hot-composter-340l/5063022039026_BQ.prd
37 https://www.gardenbuildingsdirect.co.uk/blog/what-shed-size-should-you-buy/ and https://help.powersheds.com/en-GB/what-is-a-standard-shed-size-653086
38 https://www.obi.de/p/5356019/sichtschutzzaun-element-nancy-anthrazit-180-cm-x-180-cm
39 https://www.baustoffshop.de/infothek/doppelstabmattenzaun-masse/ and https://www.keller-kalmbach.de/p/E1946686/pdf
40 https://www.galaxus.ch/en/s5/product/tectake-trampoline-garfunky-305-cm-trampoline-13823034 and https://www.ebay.de/p/1653925700
41 https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia
42 https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy
43 https://www.mediawiki.org/wiki/Wikimedia_APIs/Rate_limits
44 https://www.mediawiki.org/wiki/Common_thumbnail_sizes and https://www.mediawiki.org/wiki/API:Imageinfo
45 https://commons.wikimedia.org/w/api.php?action=query&format=json&titles=File:Rosa_canina_blatt_2005.05.26_11.50.13.jpg|File:Sunflower_sky_backdrop.jpg&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=500
46 https://commons.wikimedia.org/w/api.php?action=query&format=json&list=categorymembers&cmtitle=Category:Rosa_canina_leaves&cmtype=file&cmlimit=5
47 https://www.wikidata.org/wiki/Property:P18
48 https://query.wikidata.org/sparql (query shown above)
49 https://www.wikidata.org/wiki/Wikidata:Licensing
50 https://techdocs.gbif.org/en/openapi/images
51 https://api.gbif.org/v1/occurrence/search?taxonKey=2878688&mediaType=StillImage&license=CC0_1_0&limit=2 (the key returned Quercus robur)
52 https://api.gbif.org/v1/occurrence/search?q=Rosa%20canina&mediaType=StillImage&license=CC_BY_4_0&limit=20
53 https://www.gbif.org/terms (via search)
54 https://techdocs.gbif.org/en/data-publishing/multimedia-publishing
55 https://api.gbif.org/v1/species/match?name=Rosa%20canina
56 https://techdocs.gbif.org/en/openapi/
57 https://help.inaturalist.org/en/support/solutions/articles/151000173511
58 https://github.com/inaturalist/inaturalist-open-data
59 https://api.inaturalist.org/v1/taxa/55884
60 https://api.inaturalist.org/v1/taxa?q=Rosa%20canina&rank=species&per_page=1
61 https://forum.inaturalist.org/t/discrepancy-between-documented-rate-limit-observed-rate-limit/8612 and https://pyinaturalist.readthedocs.io/en/stable/user_guide/advanced.html
62 https://my.plantnet.org/terms_of_use
63 https://my.plantnet.org/doc/references/using-images
64 https://www.flickr.com/help/terms/api
65 https://api.openverse.org/v1/images/?q=Rosa+canina&page_size=1
66 https://docs.openverse.org/terms_of_service.html
67 https://docs.openverse.org/api/reference/authentication_and_throttling.html
68 https://api.eol.org/media/22631407 and https://eol.org/pages/1679/media?license_group=cc_by_sa
69 https://adminplants.sc.egov.usda.gov/faq.html
70 https://about.biodiversitylibrary.org/help/copyright-and-reuse/
71 https://unsplash.com/license
72 https://help.unsplash.com/en/articles/2511245-unsplash-api-guidelines
73 https://www.pexels.com/license/
74 https://www.pexels.com/api/documentation/
75 https://pixabay.com/service/license-summary/
76 https://pixabay.com/api/docs/
77 https://trefle.io/
78 https://perenual.com/docs/api
79 https://powo.science.kew.org/cite-us and https://www.kew.org/science/collections-and-resources/data-and-digital/terms-of-use (search only)
80 https://www.worldfloraonline.org/termsOfUse
81 https://creativecommons.org/licenses/by/4.0/legalcode.en
82 https://creativecommons.org/licenses/by-nc-nd/4.0/legalcode.en
83 https://creativecommons.org/faq/
84 https://wiki.creativecommons.org/index.php/Frequently_Asked_Questions and https://creativecommons.org/course/cc-cert-edu/unit-4-using-cc-licenses-and-cc-licensed-works/4-4-remixing-cc-licensed-work/
85 https://wiki.creativecommons.org/Recommended_practices_for_attribution
86 https://api.gbif.org/v1/dataset/d7dddbf4-2cf0-4f39-9b2a-bb099caae36c
87 https://plants.sc.egov.usda.gov/characteristics-search and https://adminplants.sc.egov.usda.gov/charinfo.html
88 https://trefle.io/terms
89 https://perenual.com/subscription-api-pricing
90 https://permapeople.org/knowledgebase/api-docs.html
91 https://permapeople.org/knowledgebase/api-docs/
92 https://pfaf.org/user/cmspage.aspx?pageid=136 and https://pfaf.org/user/cmspage.aspx?pageid=126 and https://pfaf.org/user/shop.aspx
93 https://practicalplants.org and https://semantic-mediawiki.org/wiki/Site:Practical_Plants
94 https://farm.bot/blogs/news/sunsetting-openfarm and https://github.com/FarmBot/OpenFarm
95 https://www.aspca.org/about-us/legal-information
96 https://www.bundesanzeiger.de/pub/publication/cb9rFDxrsetJdU4RBZu/content/cb9rFDxrsetJdU4RBZu/BAnz%20AT%2002.07.2021%20B4.pdf and https://www.bfr.bund.de/cm/343/neubewertung-von-giftpflanzen.pdf
97 https://data.eppo.int/
98 https://floraweb.de/impressum.html
99 https://www.naturadb.de/info/nutzungsbedingungen/
100 https://floraincognita.com/faq/
