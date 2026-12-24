# Area 6 — GUI

Judged from screenshots, as a demanding user and as a designer. 427 pictures: 199 of the desktop, 187 of the web,
31 of the phone (the project's own capture set of 2026-12-23), 6 of the planner walkthrough, 4 of the phone before
the design migration. What each shows: `screens/INDEX.md`, `screens/desktop/INDEX_desktop.md` (28 findings
`GUI-D-..`), `screens/dashboard/INDEX_dashboard.md` (29 findings `GUI-W-..`). The lead looked at about 40 of them
at full size or on contact sheets; the two capture agents looked at about 150 and checked the rest by script
(state reached, overflow, axe on the web).

Not reached: on the phone anything outside the capture set (empty, error, offline, large font); on the desktop
states that need the network or the Server (live search, enrichment, a signed-in account, a running sync), native
file choosers, drawing and dragging on the plan; on the web the plan's edit mode below 1440 px (the app turns it
off), a drag in progress, the loading and error states of five pages. The desktop was rendered offscreen with the
`windows11` style: colour findings deserve one look on a real screen.

## 1. Verdict

The design migration gave all three clients one calm, consistent look: the same greens, the same type, the same
names for the same things, light and dark both worked through. Nothing looks broken at first sight. What a user
notices after a minute:

1. **It is an app about plants that shows no plants.** The web and the phone have no picture anywhere; the desktop
   has them only where a reference picture was downloaded. Rows have an empty square where the plant belongs
   (feature F1).
2. **Text is cut, crushed or stacked in many places.** The desktop's Add-plant step 5 has its fields lying over each
   other at the wizard's own size; the plant page's Overview tab is crushed instead of scrolling; buttons reach into
   the next table row; on the web a viewer's task text is 63 px wide and breaks letter by letter.
3. **The garden plan, the most visual page, gets the least room**: 566 × 394 px on the web at 1440 × 900 with empty
   space below; on the desktop the list beside it hides its own names.
4. **The pages read like records, not like a garden.** A plant page is a table of keys and values; lists repeat
   "- high confidence" and "Synced" on every row; the phone shows two and a half tasks per screen.
5. **Numbers disagree.** The same garden has 72 plants on three web pages and 229 on two others; on the desktop 30,
   147, 137, 150 and 139 (records, pieces, planted ones: no page says which).

None of this needs a new design language. It needs the pictures, a pass for room and overflow on every page, and
five changes to the shared design contracts (section 5).

## 2. Desktop (PyApp)

The eight that matter, with their work order (`QUICK_WINS.md` group M, plan line `PYDM1-P02`, unless said):

| Id | What a user sees | Place | Order |
|---|---|---|---|
| `GUI-D-26` | Add plant, step 5: labels and fields over each other at the wizard's own 900 × 640 (every user who adds a plant passes it) | `app/gui/wizard/steps/step5_garden_details.py`, no scroll area | M-1 |
| `GUI-D-01`, `-02` | The plant page's Overview and Quality tabs are crushed, also at 1920 × 1032 | `app/gui/views/plant_detail_view.py:840,1502` | M-2 |
| `GUI-D-04` | Save, Apply, Delete look like Cancel in most dialogs | `app/gui/widgets/dialog_scaffold.py:118-130` | M-3 |
| `GUI-D-03` | Buttons overlap across rows in Admin review and the conflict list | `app/gui/views/admin_review_view.py` | M-4 |
| `GUI-D-07`, `-06` | The calendar shows three weeks and not today; the plant header's buttons read "garden in" at 1280 px | `app/gui/views/calendar_view.py`, `plant_detail_view.py` | M-5 |
| `GUI-D-05` | A photo added to a plant never appears under Media | `app/services/image_service.py:177` | D-5 |
| `GUI-D-09`, `-10` | The planner's garden list shows counts and hides names; labels on the plan overlap | `app/gui/garden_plan/garden_list.py` | feature `GP2-B` |
| `PG-09` | The window opens in 17 s with 600 plants; a plant page in 2.3 to 2.9 s | `app/gui/views/statistics_view.py:111`, `main_window.py:343` | M-6 |

Seen by the lead and not in the list above: the toolbar is a wide empty bar with five icon buttons at its left and
a second search field on the Plants page right under the toolbar's own; grid cards are 280 px wide in three
columns with large gaps, and a long name runs over the photo (`GUI-D-14`); the plant header card is one third empty.
Smaller, for one later batch (P2): `GUI-D-08`, `-11` to `-13`, `-15` to `-25`, `-27` (swallowed "&", radio buttons
that look like check boxes, stored codes shown as text, whole rows painted in a tag's colour, off-white blocks in
white cards, toasts on an opaque block).

## 3. Web (Dashboard)

| Id | What a user sees | Place | Order |
|---|---|---|---|
| `GUI-W-01` | Settings, the garden, the connection state and Sign out lie below the fold on every long page (at y = 5,063 on Plants); when a page scrolls, navigation and toolbar are gone | `src/components/components.css:1214,1261,1389` (nothing sticks, no viewport height) | N-1 |
| `GUI-W-02` | For a viewer or offline, the task text is 63 px wide: "Prun e clim bing rose" | `src/pages/pages.css:73` | G-4 |
| `GUI-W-03` | Add plant drops the name typed in step 1 | `src/pages/plants/AddPlantWizardPage.tsx:221` | G-5 |
| `GUI-W-04` | 72 plants here, 229 there | counts of records against sums of quantity | N-2 |
| `GUI-W-05` to `-08` | The plan is 566 × 394 px; its list breaks words; the hover card is cut; labels, badges and markers lie on each other | `src/pages/garden-plan/garden-plan.css:31-85,179` | feature `GP2-B` |
| `GUI-W-12` | On Plants the first row starts at y = 654 of 900 under an always-open filter card; 72 plants make a page 5,363 px high with no fixed table head | `src/pages/plants/PlantsPage.tsx:220-326` | `WDM1-P02` |
| `GUI-W-17` | Badges start with typed characters: "- good", "i conflict", "OK Connected", "! overdue", four times per row on Plants | `src/components/StatusBadge.tsx:9-16` | section 5 |
| `GUI-W-18` | Every empty state is a plain grey disc | `src/components/DataState.tsx:40` | section 5 |

Seen by the lead: "Complete" in task rows is plain text and does not look pressable; the garden plant page is a
key-value table under a long heading with no picture; the species page is a table of "your plants" with four
tabs. Smaller (P2, P3): `GUI-W-09` to `-11`, `-13` to `-16`, `-19` to `-28`. Phone width is not designed at all
(`GUI-W-29`, by decision; feature `F5-S6`). axe found no contrast failure on the pages reached and one violation
(`GUI-W-09`: a tab points at a panel that does not exist).

## 4. Phone (AndroidApp) and the planner

**Phone**, from the capture set (15 pages, light and dark):

- Lists and Today have an empty pale square per row; the plant page has no picture on top (F1).
- The plant page says "Not set" for most facts (F2).
- "Synced" and "Medium confidence" stand on every list row: state that is the same on all rows is noise. Show a chip
  only when it differs from the normal case (waiting, conflict, low confidence).
- Tasks rows are very tall: two and a half tasks on a screen. A compact row (title, plant, due, one action) shows six.
- Good: large targets, spoken names, the bottom bar, the dark theme.

Not judged: states outside the capture set. The capture set should grow by empty, error, offline and large-font
states of each page (a device script, `areas/04_harness.md`), then a second look.

**Planner** (desktop and web, from the walkthrough set and both capture sets): the canvas is small on both; tools
are words; plants are dots without names; side panels cut their texts; on the desktop the hatched background is
louder than the plan. All of it is feature `GP2-B` ("the canvas-first GUI") in `areas/07_features.md`; the faults
behind it are `GP-11` to `GP-15`, `GP-19`, `GP-20`, `GP-26`, `GP-28`.

## 5. Five changes to the shared design contracts (SharedContracts, one plan line)

They are the same on every client, so they belong to the design canon, not to three suites.

| # | Change | Why | Where |
|---|---|---|---|
| 1 | **A picture slot** in the contracts of list row, grid card, plant header, task row and candidate row, with a drawn placeholder per growth habit | pictures are the product (F1); today the contracts have no slot, so each client improvises a square | `design/contracts/components/`, page contracts |
| 2 | **Status badges carry an icon, not a typed character**; a badge is shown only when the state differs from the normal one | "- good", "i conflict" read as typing errors; repeated chips are noise | badge contract, `semantic-roles.json` |
| 3 | **One meaning of "plants"**: "n plants" counts records; pieces are "n pieces" or "× n"; a page that sums pieces says so | 72 against 229 on one garden | copy keys of the page contracts |
| 4 | **A compact density** for task and list rows, and a rule "the first content row is above 40 % of the window height" | the phone shows 2.5 tasks, the web's Plants starts at y = 654 | pattern `screen_anatomy` |
| 5 | **An empty-state drawing** (one per kind: no plants, no tasks, no plan, nothing found) | a grey disc on every empty page | design assets |

Plan line (SharedContracts): `| todo | SC1-P03 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/06_gui.md section 5 (five design contract changes: picture slot, badge icons, the meaning of plants, compact density, empty-state drawings): one design step with its gallery pages; then one re-pin line per client. Risk M. |`

## 6. Web and phone: the look batches

- Web: `| todo | WDM1-P02 | plan | opus | high | - | WD1-P02 | Amend Design_Migration_V1 from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group N and G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/screens/dashboard/INDEX_dashboard.md (GUI-W-01, GUI-W-04, GUI-W-09 to GUI-W-16, GUI-W-19 to GUI-W-28): two batches, the shell and Plants first; each row closes with the capture of its page at 1440 and 1024 in both themes; placed before WDM1-B36. Risk M. |`
- Phone: `| todo | ADM1-P02 | plan | opus | high | - | AN1-P02 | Amend Design_Migration_V1 from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/06_gui.md section 4 (chips only when the state differs, compact task rows) and add capture rows for the empty, error, offline and large-font state of each page; placed after ADM1-B46. Risk M. |`

## 7. How the GUI audit becomes routine

The two capture scripts of this audit render every desktop page and every web page from fixtures in a few minutes
without a screen, a stack or a lock. Today they sit in scratch. The queue lines `PYDM1-P03`, `WDM1-P03` and `ADM1-P03` of `MASTER_RUNBOOK.md` move them into
the suites (`scripts/capture/`) and add a device script for the phone (on the graphics card); step `SUP-5` adds a reviewer agent
that judges the contact sheets against the page contracts. From then on every batch that touches a page ends with
its pictures looked at, the nightly run renders all pages, and a row "captures of page X" is minutes of machine
time instead of an hour of a model driving a window (`areas/01_process.md`, PR-08: ten such steps were a third of
the cost of two days).
