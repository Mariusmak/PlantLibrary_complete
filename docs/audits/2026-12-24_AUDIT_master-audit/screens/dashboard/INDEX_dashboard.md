# Screens of the PlantLibrary web dashboard (2026-12-24)

187 PNGs of `PlantLibrary_Dashboard` at 9e42a4f, taken with headless Chromium on a private Vite dev server. Every `/api` call was answered by fixture data in the script; no stack, no real data. Fixture garden: 72 plants, 17 locations in eight levels, 36 tasks, 5 conflicts, a plan of 18 × 12 m with 6 areas, 20 shapes and 29 placed plants. No suffix = 1440×900; `__w1024` = 1024×768; `__w390` = 390×844 at double density. Files with "whole page" show the full scroll height. Animations were off (reduced motion). The coloured pictures on plant pages are placeholders of the fixture. Script and fixtures: `G:\Programmierung\PlantLibrary\.tmp\audit-2026-12-24\web-shots\` (start `server.mjs`, then `node run.mjs "<regex>"`).

## login

- `login__default__dark.png`: Sign in
- `login__default__light.png`: Sign in
- `login__expired__light.png`: Sign in after the session ended
- `login__phone__light__w390.png`: Sign in on a phone. Odd: GUI-W-29

## session

- `session__unknown__light.png`: First session check failed (500)

## create-garden

- `create-garden__default__dark.png`: First garden form
- `create-garden__default__light.png`: First garden form
- `create-garden__validation__dark.png`: Empty name submitted
- `create-garden__validation__light.png`: Empty name submitted

## dashboard

- `dashboard__empty__dark.png`: New garden, no plants or tasks. Odd: GUI-W-18
- `dashboard__empty__light.png`: New garden, no plants or tasks. Odd: GUI-W-18
- `dashboard__error__dark.png`: Card reads answer 500
- `dashboard__error__light.png`: Card reads answer 500
- `dashboard__full__dark.png`: Full garden, open conflicts. Odd: GUI-W-01, GUI-W-04, GUI-W-17, GUI-W-20, GUI-W-22
- `dashboard__full__dark__w1024.png`: Full garden, open conflicts. Odd: GUI-W-01, GUI-W-04, GUI-W-17, GUI-W-20, GUI-W-22
- `dashboard__full__dark__w390.png`: Full garden, open conflicts. Odd: GUI-W-01, GUI-W-04, GUI-W-17, GUI-W-20, GUI-W-22, GUI-W-29, document scrolls sideways by 189 px
- `dashboard__full__light.png`: Full garden, open conflicts. Odd: GUI-W-01, GUI-W-04, GUI-W-17, GUI-W-20, GUI-W-22
- `dashboard__full__light__w1024.png`: Full garden, open conflicts. Odd: GUI-W-01, GUI-W-04, GUI-W-17, GUI-W-20, GUI-W-22
- `dashboard__full__light__w390.png`: Full garden, open conflicts. Odd: GUI-W-01, GUI-W-04, GUI-W-17, GUI-W-20, GUI-W-22, GUI-W-29, document scrolls sideways by 189 px
- `dashboard__full-page__light.png`: Full garden, whole scroll height
- `dashboard__loading__dark.png`: All card reads still running
- `dashboard__loading__light.png`: All card reads still running
- `dashboard__long-garden-name__dark.png`: Two gardens, very long name in the picker and title. Odd: GUI-W-27, selected text cut in the select
- `dashboard__long-garden-name__light.png`: Two gardens, very long name in the picker and title. Odd: GUI-W-27, selected text cut in the select
- `dashboard__long-garden-single__light.png`: One garden with a very long name (no picker)
- `dashboard__offline__dark.png`: Server unreachable after loading: banner, writes off. Odd: GUI-W-02, GUI-W-11, GUI-W-19
- `dashboard__offline__light.png`: Server unreachable after loading: banner, writes off. Odd: GUI-W-02, GUI-W-11, GUI-W-19
- `dashboard__toast-done__dark.png`: Task completed: success toast with Undo
- `dashboard__toast-done__light.png`: Task completed: success toast with Undo
- `dashboard__toast-error__dark.png`: Complete failed: error toast with Retry
- `dashboard__toast-error__light.png`: Complete failed: error toast with Retry
- `dashboard__viewer__dark.png`: Viewer role, read-only. Odd: GUI-W-02, GUI-W-11
- `dashboard__viewer__light.png`: Viewer role, read-only. Odd: GUI-W-02, GUI-W-11

## quick-switcher

- `quick-switcher__open__dark.png`: Ctrl+K
- `quick-switcher__open__light.png`: Ctrl+K
- `quick-switcher__typed__light.png`: Ctrl+K with text

## plants

- `plants__empty__dark.png`: Garden without plants. Odd: GUI-W-18
- `plants__empty__light.png`: Garden without plants. Odd: GUI-W-18
- `plants__error__dark.png`: List answers 500
- `plants__error__light.png`: List answers 500
- `plants__filters__dark.png`: Filters chosen
- `plants__filters__light.png`: Filters chosen
- `plants__grid__dark.png`: 72 plants, grid layout, scrolled to the cards. Odd: GUI-W-12
- `plants__grid__light.png`: 72 plants, grid layout, scrolled to the cards. Odd: GUI-W-12
- `plants__loading__dark.png`: List still loading
- `plants__loading__light.png`: List still loading
- `plants__no-match__light.png`: Filters match nothing
- `plants__search-text__dark.png`: Name search 'tomato'
- `plants__search-text__light.png`: Name search 'tomato'
- `plants__table__dark.png`: 72 plants, table layout. Odd: GUI-W-01, GUI-W-04, GUI-W-12, GUI-W-23, GUI-W-24
- `plants__table__dark__w1024.png`: 72 plants, table layout. Odd: GUI-W-01, GUI-W-04, GUI-W-12, GUI-W-23, GUI-W-24
- `plants__table__dark__w390.png`: 72 plants, table layout. Odd: GUI-W-01, GUI-W-04, GUI-W-12, GUI-W-23, GUI-W-24, GUI-W-29, document scrolls sideways by 189 px, table wider than its box: Garden plants, sorted by name 861>252
- `plants__table__light.png`: 72 plants, table layout. Odd: GUI-W-01, GUI-W-04, GUI-W-12, GUI-W-23, GUI-W-24
- `plants__table__light__w1024.png`: 72 plants, table layout. Odd: GUI-W-01, GUI-W-04, GUI-W-12, GUI-W-23, GUI-W-24
- `plants__table__light__w390.png`: 72 plants, table layout. Odd: GUI-W-01, GUI-W-04, GUI-W-12, GUI-W-23, GUI-W-24, GUI-W-29, document scrolls sideways by 189 px, table wider than its box: Garden plants, sorted by name 861>252
- `plants__table-scrolled__light.png`: The table scrolled down by 700 px. Odd: GUI-W-01
- `plants__viewer__light.png`: Viewer role

## add-plant

- `add-plant__discard-dialog__dark.png`: Cancel after typing
- `add-plant__discard-dialog__light.png`: Cancel after typing
- `add-plant__step1-name__dark.png`: Step 1, nothing typed (Next's reason). Odd: GUI-W-03
- `add-plant__step1-name__light.png`: Step 1, nothing typed (Next's reason). Odd: GUI-W-03
- `add-plant__step2-by-hand__light.png`: Step 2, profile by hand. Odd: GUI-W-03
- `add-plant__step2-match__dark.png`: Step 2, catalog and provider matches. Odd: GUI-W-15
- `add-plant__step2-match__light.png`: Step 2, catalog and provider matches. Odd: GUI-W-15
- `add-plant__step3-review__dark.png`: Step 3, the chosen profile
- `add-plant__step3-review__light.png`: Step 3, the chosen profile
- `add-plant__step4-details__dark.png`: Step 4, details. Odd: GUI-W-03
- `add-plant__step4-details__light.png`: Step 4, details. Odd: GUI-W-03
- `add-plant__step4-validation__dark.png`: Step 4, quantity 0
- `add-plant__step4-validation__light.png`: Step 4, quantity 0
- `add-plant__step5-confirm__dark.png`: Step 5, confirm. Odd: GUI-W-03
- `add-plant__step5-confirm__light.png`: Step 5, confirm. Odd: GUI-W-03

## garden-plant

- `garden-plant__delete-dialog__dark.png`: Confirm delete
- `garden-plant__delete-dialog__light.png`: Confirm delete
- `garden-plant__edit-panel__dark.png`: Edit side panel
- `garden-plant__edit-panel__light.png`: Edit side panel
- `garden-plant__edit-validation__dark.png`: Edit with quantity 0 saved
- `garden-plant__edit-validation__light.png`: Edit with quantity 0 saved
- `garden-plant__full__dark.png`: Garden plant with a very long name. Odd: GUI-W-22, GUI-W-27
- `garden-plant__full__dark__w1024.png`: Garden plant with a very long name. Odd: GUI-W-22, GUI-W-27
- `garden-plant__full__dark__w390.png`: Garden plant with a very long name. Odd: GUI-W-22, GUI-W-27, GUI-W-29, document scrolls sideways by 248 px
- `garden-plant__full__light.png`: Garden plant with a very long name. Odd: GUI-W-22, GUI-W-27
- `garden-plant__full__light__w1024.png`: Garden plant with a very long name. Odd: GUI-W-22, GUI-W-27
- `garden-plant__full__light__w390.png`: Garden plant with a very long name. Odd: GUI-W-22, GUI-W-27, GUI-W-29, document scrolls sideways by 248 px
- `garden-plant__full-page__dark.png`: Whole scroll height: details, species, tasks, history, notes. Odd: GUI-W-28
- `garden-plant__full-page__light.png`: Whole scroll height: details, species, tasks, history, notes. Odd: GUI-W-28
- `garden-plant__log-care__dark.png`: Log care panel
- `garden-plant__log-care__light.png`: Log care panel
- `garden-plant__not-found__light.png`: Plant id not in this garden
- `garden-plant__note-validation__light.png`: Add note saved empty
- `garden-plant__sparse__light.png`: Unnamed plant without history, notes and species data. Odd: GUI-W-20
- `garden-plant__viewer__light.png`: Viewer role: every write with its reason. Odd: GUI-W-11

## plant-profile

- `plant-profile__lightbox__dark.png`: Image lightbox
- `plant-profile__lightbox__light.png`: Image lightbox
- `plant-profile__sparse__light.png`: Species with almost no data, needs review
- `plant-profile__tab1__dark.png`: Species page, first tab. Odd: GUI-W-23, GUI-W-24
- `plant-profile__tab1__light.png`: Species page, first tab. Odd: GUI-W-23, GUI-W-24
- `plant-profile__tab2__dark.png`: Species page, tab 2
- `plant-profile__tab2__light.png`: Species page, tab 2
- `plant-profile__tab3__dark.png`: Species page, tab 3
- `plant-profile__tab3__light.png`: Species page, tab 3
- `plant-profile__tab4__dark.png`: Species page, tab 4
- `plant-profile__tab4__light.png`: Species page, tab 4

## search

- `search__loading__light.png`: Search running
- `search__no-provider__light.png`: Server has no provider (503)
- `search__no-results__dark.png`: No candidates
- `search__no-results__light.png`: No candidates
- `search__results__dark.png`: Results, three providers failed or skipped. Odd: GUI-W-15, GUI-W-24, GUI-W-25
- `search__results__light.png`: Results, three providers failed or skipped. Odd: GUI-W-15, GUI-W-24, GUI-W-25
- `search__start__dark.png`: Before a search
- `search__start__light.png`: Before a search

## calendar

- `calendar__empty__light.png`: No tasks
- `calendar__error__light.png`: Tasks answer 500
- `calendar__month__dark.png`: This month, today selected. Odd: GUI-W-01, GUI-W-13, GUI-W-14, GUI-W-22, GUI-W-23
- `calendar__month__dark__w1024.png`: This month, today selected. Odd: GUI-W-01, GUI-W-13, GUI-W-14, GUI-W-22, GUI-W-23
- `calendar__month__dark__w390.png`: This month, today selected. Odd: GUI-W-01, GUI-W-13, GUI-W-14, GUI-W-22, GUI-W-23, GUI-W-29, document scrolls sideways by 248 px
- `calendar__month__light.png`: This month, today selected. Odd: GUI-W-01, GUI-W-13, GUI-W-14, GUI-W-22, GUI-W-23
- `calendar__month__light__w1024.png`: This month, today selected. Odd: GUI-W-01, GUI-W-13, GUI-W-14, GUI-W-22, GUI-W-23
- `calendar__month__light__w390.png`: This month, today selected. Odd: GUI-W-01, GUI-W-13, GUI-W-14, GUI-W-22, GUI-W-23, GUI-W-29, document scrolls sideways by 248 px
- `calendar__month-full__dark.png`: Whole scroll height with the day's list
- `calendar__month-full__light.png`: Whole scroll height with the day's list
- `calendar__overdue-day__light.png`: A day with an overdue task

## statistics

- `statistics__empty__light.png`: No plants. Odd: GUI-W-18
- `statistics__full__dark.png`: Full garden. Odd: GUI-W-01, GUI-W-04
- `statistics__full__light.png`: Full garden. Odd: GUI-W-01, GUI-W-04
- `statistics__full-page__dark.png`: Whole scroll height. Odd: GUI-W-24
- `statistics__full-page__light.png`: Whole scroll height. Odd: GUI-W-24

## garden-plan

- `garden-plan__conflict-toast__dark.png`: A move answered 409: conflict toast. Odd: GUI-W-07
- `garden-plan__conflict-toast__light.png`: A move answered 409: conflict toast. Odd: GUI-W-07
- `garden-plan__edit-area__dark.png`: Edit mode, area selected, inspector. Odd: GUI-W-06, GUI-W-10
- `garden-plan__edit-area__light.png`: Edit mode, area selected, inspector. Odd: GUI-W-06, GUI-W-10
- `garden-plan__edit-elements__light.png`: Edit mode, Elements list
- `garden-plan__edit-library__dark.png`: Edit mode, library panel. Odd: GUI-W-05, GUI-W-08, GUI-W-09, GUI-W-10
- `garden-plan__edit-library__light.png`: Edit mode, library panel. Odd: GUI-W-05, GUI-W-08, GUI-W-09, GUI-W-10
- `garden-plan__edit-plant__dark.png`: Edit mode, plant selected, inspector. Odd: GUI-W-05
- `garden-plan__edit-plant__light.png`: Edit mode, plant selected, inspector. Odd: GUI-W-05
- `garden-plan__error__light.png`: Plan answers 500
- `garden-plan__hover-card__light.png`: Hover card on a plant. Odd: GUI-W-07
- `garden-plan__layers__dark.png`: Layers menu open
- `garden-plan__layers__light.png`: Layers menu open
- `garden-plan__loading__light.png`: Plan loading
- `garden-plan__no-plan__dark.png`: Garden with locations but no plan. Odd: GUI-W-18
- `garden-plan__no-plan__light.png`: Garden with locations but no plan. Odd: GUI-W-18
- `garden-plan__not-saved__light.png`: A move answered 500. Odd: GUI-W-07
- `garden-plan__settings__dark.png`: Plan settings panel
- `garden-plan__settings__light.png`: Plan settings panel
- `garden-plan__setup__dark.png`: Set up the plan panel
- `garden-plan__setup__light.png`: Set up the plan panel
- `garden-plan__view__dark.png`: View mode, nothing selected. Odd: GUI-W-04, GUI-W-05, GUI-W-06, GUI-W-08
- `garden-plan__view__dark__w1024.png`: View mode, nothing selected. Odd: GUI-W-04, GUI-W-05, GUI-W-06, GUI-W-08
- `garden-plan__view__dark__w390.png`: View mode, nothing selected. Odd: GUI-W-04, GUI-W-05, GUI-W-06, GUI-W-08, GUI-W-29, document scrolls sideways by 248 px
- `garden-plan__view__light.png`: View mode, nothing selected. Odd: GUI-W-04, GUI-W-05, GUI-W-06, GUI-W-08
- `garden-plan__view__light__w1024.png`: View mode, nothing selected. Odd: GUI-W-04, GUI-W-05, GUI-W-06, GUI-W-08
- `garden-plan__view__light__w390.png`: View mode, nothing selected. Odd: GUI-W-04, GUI-W-05, GUI-W-06, GUI-W-08, GUI-W-29, document scrolls sideways by 248 px
- `garden-plan__view-area__dark.png`: View mode, raised bed selected
- `garden-plan__view-area__light.png`: View mode, raised bed selected
- `garden-plan__view-plant__dark.png`: View mode, long-named tomato selected. Odd: GUI-W-06
- `garden-plan__view-plant__light.png`: View mode, long-named tomato selected. Odd: GUI-W-06
- `garden-plan__viewer__light.png`: Viewer role

## locations

- `locations__add-validation__light.png`: Add location saved without a name
- `locations__delete-blocked__dark.png`: Delete refused: plants and sub-locations in the way
- `locations__delete-blocked__light.png`: Delete refused: plants and sub-locations in the way
- `locations__edit__dark.png`: Edit location panel
- `locations__edit__light.png`: Edit location panel
- `locations__empty__dark.png`: No locations
- `locations__empty__light.png`: No locations
- `locations__expanded__dark.png`: Tree expanded to the eighth level, deepest selected. Odd: GUI-W-21
- `locations__expanded__light.png`: Tree expanded to the eighth level, deepest selected. Odd: GUI-W-21
- `locations__tree__dark.png`: 17 locations as first shown. Odd: GUI-W-04, GUI-W-21
- `locations__tree__dark__w1024.png`: 17 locations as first shown. Odd: GUI-W-04, GUI-W-21
- `locations__tree__dark__w390.png`: 17 locations as first shown. Odd: GUI-W-04, GUI-W-21, GUI-W-29, document scrolls sideways by 248 px
- `locations__tree__light.png`: 17 locations as first shown. Odd: GUI-W-04, GUI-W-21
- `locations__tree__light__w1024.png`: 17 locations as first shown. Odd: GUI-W-04, GUI-W-21
- `locations__tree__light__w390.png`: 17 locations as first shown. Odd: GUI-W-04, GUI-W-21, GUI-W-29, document scrolls sideways by 248 px

## admin-review

- `admin-review__comparison__dark.png`: Comparison with long names and notes. Odd: GUI-W-26
- `admin-review__comparison__dark__w1024.png`: Comparison with long names and notes. Odd: GUI-W-26
- `admin-review__comparison__light.png`: Comparison with long names and notes. Odd: GUI-W-26
- `admin-review__comparison__light__w1024.png`: Comparison with long names and notes. Odd: GUI-W-26
- `admin-review__conflicts__dark.png`: Conflict list
- `admin-review__conflicts__light.png`: Conflict list
- `admin-review__empty__light.png`: Nothing to review
- `admin-review__failed-jobs__light.png`: Failed jobs. Odd: GUI-W-22
- `admin-review__stale__light.png`: Stale profiles

## sources

- `sources__full__dark.png`: Providers, jobs and source records. Odd: GUI-W-16, table wider than its box: Enrichment jobs, newest first 578>346
- `sources__full__light.png`: Providers, jobs and source records. Odd: GUI-W-16, table wider than its box: Enrichment jobs, newest first 578>346

## settings

- `settings__full__dark.png`: Settings, whole page. Odd: GUI-W-22
- `settings__full__light.png`: Settings, whole page. Odd: GUI-W-22

## Defects seen

Priority is this agent's proposal. No open row was found for these by keyword in the Dashboard's packages and the open-questions register (a keyword search, not a full read). Batch WD1-B18 (long names stay in the page) is done; GUI-W-02, -06 and -21 are cases it leaves.

### GUI-W-01 Settings, garden, connection, conflicts and Sign out lie below the fold on every long page (P1)
- files: dashboard__full, plants__table, plants__table-scrolled, calendar__month, statistics__full
- what: The sidebar is as tall as the document and nothing sticks. At 1440×900 the Settings entry starts at y = 946 on the full Dashboard, 787 on Calendar (Sign out at 1039), 1462 on Statistics and 5063 on Plants with 72 plants (Sign out at 5315). When Plants is scrolled, the navigation and the toolbar are gone too and an empty green column stays.
- where: `src/components/components.css:1214` `.shell__sidebar` and `:1261` `.shell__nav-group--pinned { margin-top: auto }`: no sticky position, no viewport height; `:1389` `.shell__toolbar` likewise

### GUI-W-02 Viewer and offline: the Due tasks' text is squeezed to a sliver (P1)
- files: dashboard__viewer, dashboard__offline
- what: The reason under every Complete takes the row's width: the task text is 63 px wide for a viewer (278 px for an owner), so words break letter by letter ("Prun e clim bing rose") and the page grows from 1246 to 2050 px. The same sentence is printed once per row.
- where: `src/pages/pages.css:73` `.pl-dashboard-row { grid-template-columns: minmax(0, 1fr) auto }`; `src/pages/dashboard/DashboardPage.tsx` (RowAction `reason`)

### GUI-W-03 Add plant loses the name the user typed (P1)
- files: add-plant__step1-name, add-plant__step4-details, add-plant__step5-confirm, add-plant__step2-by-hand
- what: Step 1 asks "Plant name - What you call it". Step 4 shows an empty Name and step 5 confirms "Name: Unnamed plant" although "tomato" was typed; the plant is saved without a name. "Create a profile by hand" also starts with an empty Common name.
- where: `src/pages/plants/AddPlantWizardPage.tsx:219-221` (`customName: ""`). The page contract words step 4 as it is, so this needs a contract change

### GUI-W-04 Two different plant counts for one garden (P1)
- files: dashboard__full, plants__table, statistics__full vs locations__tree, garden-plan__view
- what: Dashboard, Plants and Statistics say "72 plants", Locations and Garden plan say "229 plants" for the same garden, both as plain "plants in Home garden". The first counts records of every status, the second sums the quantity of living plants. Each follows its contract; the user cannot tell.
- where: Server `app/api/routes/dashboard_support.py:92` (`count()`); `src/pages/locations/locations-queries.ts:97`; `src/pages/garden-plan/data/amounts.ts:181`

### GUI-W-05 Garden plan: the plan gets little of the screen (P1)
- files: garden-plan__view, garden-plan__edit-library, garden-plan__edit-plant
- what: At 1440×900 the drawing is 566×394 px in view mode and 484×337 px in edit mode, while about 180 px below it stay empty; an 18 m garden is drawn at roughly 25 to 28 px per metre. The width goes to three columns and the sidebar.
- where: `src/pages/garden-plan/garden-plan.css:31-85` (`.gp`, `.gp__list`, `.gp__stage`, `.gp__side`), `:179` `.plan__svg` (height follows width only)

### GUI-W-06 Garden plan: the garden list is too narrow for its own rows (P2)
- files: garden-plan__view, garden-plan__view-plant, garden-plan__edit-area
- what: "Greenho-use" breaks inside the word, a plant with a long name takes eight lines, and at deeper levels "Open plant page" is cut at the right edge (content is up to 34 px wider than its row). One plant takes three to five lines, so only two or three plants are visible.
- where: `src/pages/garden-plan/garden-plan.css:38` `.gp__list`, `:59`; `src/pages/garden-plan/panels/GardenList.tsx:474-565`

### GUI-W-07 Garden plan: hover card is cut off and covers the plan (P2)
- files: garden-plan__hover-card, garden-plan__conflict-toast, garden-plan__not-saved
- what: For a plant in the lower half the card runs out of the stage: the lines after "Planted" and the "Open plant page" button are cut. After a keyboard move the card covers about a third of the drawing.
- where: `src/pages/garden-plan/garden-plan.css:174` `.plan__fit { overflow: hidden }`; `src/pages/garden-plan/panels/HoverCard.tsx`

### GUI-W-08 Garden plan: names, badges and markers lie on each other (P2)
- files: garden-plan__view, garden-plan__view (w1024), garden-plan__edit-library
- what: Beds with six plants show overlapping markers; ×12 and ×3 badges cover each other and the area's name ("Raised bed north", "Herb spiral", "Pond", "Orchard corner"). At 1440 the beds' names are missing altogether, at 1024 they show, over the plants.
- where: `src/pages/garden-plan/canvas/layers.tsx`

### GUI-W-09 The tab "Garden" in edit mode points at a panel that does not exist (axe, critical) (P2)
- files: garden-plan__edit-library and every edit shot with the Garden tab
- what: `aria-controls="gp-list-garden-panel"` has no element: only the Elements list is wrapped in a `TabPanel`. The only axe violation of the whole run.
- where: `src/pages/garden-plan/GardenPlanPage.tsx:772-803`

### GUI-W-10 Edit plan header is ragged (P2)
- files: garden-plan__edit-library, garden-plan__edit-area
- what: Undo and Redo stand apart because each carries its own sentence ("Nothing to undo yet." "Nothing to redo."), "Plan settings" sits 12 px lower than Done. The minus of Amount and the Snap switch are out of line in the same way.
- where: `src/pages/garden-plan/GardenPlanPage.tsx:647-674`; `Button`'s `reason` layout

### GUI-W-11 The disabled reason is repeated beside every control (P2)
- files: garden-plant__viewer, dashboard__viewer, dashboard__offline
- what: "Viewers can't change records in Community garden." appears six times on one screen of a garden plant (Add plant, Log care, Edit, Delete, each Complete).
- where: `src/app/Shell.tsx` `useWriteReason`, `src/components/Button.tsx`

### GUI-W-12 Plants: the list starts below the fold's middle (P2)
- files: plants__table, plants__grid, plants__table (w1024)
- what: The always open filter card pushes the first row to y = 654 of 900; three to four rows show at 1440×900, none complete at 1024×768. 72 plants make a page 5363 px high, without paging and without a fixed table head.
- where: `src/pages/plants/PlantsPage.tsx:220-326`

### GUI-W-13 Calendar: the filter row breaks into three lines (P2)
- files: calendar__month, calendar__month (w1024)
- what: The Plant select is as wide as the longest plant name, pushes Location to a second line and leaves the chips at another height; the grid starts at y = 440 and the running week is at the lower edge.
- where: `src/pages/calendar/CalendarPage.tsx:313-365`; `src/pages/pages.css:427`

### GUI-W-14 Calendar: the task words are unreadable in the cells (P2)
- files: calendar__month
- what: "overdue · W…", "overdue · P…", "Check Mon…": the word "overdue" takes the room of the task's name although the triangle and the legend say it already (the design rule wants a word beside each shape, so the word may have to move, not go).
- where: `src/pages/calendar/CalendarPage.tsx:250-254` (`overdue · ${task.title}`)

### GUI-W-15 Search and Add plant: provider messages are wrong or broken (P2)
- files: search__results, add-plant__step2-match
- what: "Trefle is needs key." is no sentence. Add plant says "Plants of the World Online is unreachable. Showing the catalog's matches only." directly above six matches from GBIF and World Flora Online. Three warning boxes in a row push the results down, and the readiness row above says the same.
- where: `src/pages/search/SearchPage.tsx:199`; `src/pages/plants/AddPlantWizardPage.tsx:122`

### GUI-W-16 Sources: three narrow columns for two tables (P2)
- files: sources__full
- what: At 1440 the Enrichment jobs table is 578 px wide in a 346 px box: start, finish and the action are outside, the caption is cut ("Enrichment jobs, newes"), the message column has one word per line. The plain information "Operational home" is a yellow warning.
- where: `src/pages/pages.css` (sources grid), `src/pages/sources/SourcesPage.tsx:105`

### GUI-W-17 Badges start with typed characters (P2)
- files: all pages; plants__table, dashboard__full
- what: "- good", "- high confidence", "- established", "- Owner", "i conflict", "OK Connected", "! overdue": the symbol is a letter in the badge's font and reads as a typing error, on Plants four times per row.
- where: `src/components/StatusBadge.tsx:9-16`

### GUI-W-18 Empty states show an empty circle (P2)
- files: dashboard__empty, plants__empty, garden-plan__no-plan, statistics__empty
- what: The place for an icon or an illustration is a plain grey disc everywhere; statistics__empty shows it five times. The empty Dashboard says "No plants yet. Add your first plant with Add plant." twice and offers no button in the card.
- where: `src/components/DataState.tsx:40`, `src/components/components.css:655`

### GUI-W-19 The Dashboard's error and offline states contradict the banner (P2)
- files: dashboard__offline
- what: The banner says "showing data loaded at …", yet each card shows a red "Couldn't load …" with its own Retry above the rows it still shows, and the four count tiles disappear although their numbers were loaded.
- where: `src/pages/dashboard/DashboardPage.tsx:277-281` (`due.isError` without a look at `due.data` and the connection)

### GUI-W-20 A plant without a name is only "Unnamed plant" (P2)
- files: dashboard__full (Feed rhubarb), garden-plant__sparse
- what: The species is known (Rhubarb), but tasks, lists and the title say "Unnamed plant"; several of them cannot be told apart. The garden plan does fall back to the species' name.
- where: `src/pages/garden-plant/GardenPlantPage.tsx:67`; compare `src/pages/garden-plan/data/model.ts` `plantDisplayName`

### GUI-W-21 Locations: deep levels leave no room for the name (P2)
- files: locations__expanded, locations__tree (w390)
- what: The Hierarchy card takes a third of the width while the right-hand card is mostly empty; from level 4 on a name has 40 to 60 px and breaks into four lines beside "36 plants in 3 locations".
- where: `src/pages/locations/LocationsPage.tsx:198`, `src/components/LocationTree.tsx`

### GUI-W-22 Two date styles (P3)
- files: dashboard__full, garden-plant__full, admin-review__failed-jobs vs settings__full, calendar__month
- what: "due Dec 15, 2026" is fixed US style, "Thursday 24 December" and "24 Dec 2026, 14:06" follow the browser (en-GB here).
- where: `src/pages/dashboard/DashboardPage.tsx:41`, `src/pages/garden-plant/garden-plant-queries.ts:56,66` (`"en-US"`)

### GUI-W-23 A second typeface in fields, chips and tabs (P3)
- files: plants__table, calendar__month, plant-profile__tab1
- what: The toolbar search, the filter chips and the tabs render in Arial, the rest in Segoe UI: they do not inherit the font.
- where: `src/components/components.css` (chip, tab, `#shell-plant-search`: no `font: inherit`)

### GUI-W-24 Table captions repeat the heading, centred (P3)
- files: plants__table, plant-profile__tab1, search__results, statistics__full-page
- what: "Garden plants" and under it, centred over a left-aligned table, "Garden plants, sorted by name"; the same on five more tables.
- where: `src/components/Table.tsx`, `.pl-table__caption` (no rule in `components.css` or `pages.css`)

### GUI-W-25 Search results: "Add this plant" breaks into two lines and spills over its button (P3)
- files: search__results
- what: The column is too narrow, the two lines touch the button's border.
- where: `src/pages/search/SearchPage.tsx:107-120`

### GUI-W-26 Admin review: the comparison's row lines are broken (P3)
- files: admin-review__comparison
- what: The line under the Field cell stands higher than the line under the two value cells; and the subtitle "Records changed on two devices wait here" stays on Stale profiles, Broken images and Failed jobs.
- where: `src/pages/admin-review/AdminReviewPage.tsx:100,535-556`

### GUI-W-27 A long name moves the page's main button (P3)
- files: dashboard__long-garden-name, garden-plant__full
- what: With a long title the actions go from the right edge to a line under the title, so their place differs from plant to plant.
- where: `src/components/PageHeader.tsx`

### GUI-W-28 Garden plant: History says each event twice (P3)
- files: garden-plant__full-page
- what: "watered" as the title and "- watered" as the badge of the same row.
- where: `src/pages/garden-plant/GardenPlantPage.tsx:640-690`

### GUI-W-29 Phone width is not usable (by design) (P3)
- files: all __w390 files
- what: The document scrolls sideways by 189 to 248 px (toolbar), Add plant and the quick switcher are outside the screen. `design/contracts/patterns/Pattern_screen_anatomy.md:203` says that no layout below 640 px is designed; a decision, no bug.
- where: -

## Not reached

- Garden plan edit mode at 1024 and 390: the page turns it off ("Editing the plan needs a wider window."); the view shots show that.
- Conflict (409) outside the garden plan: only the plan's batch call was tried.
- Drawing with the tools (area, surface, line, measure) and a drag under way: not shot, only the resting edit mode.
- Garden plan's "Edit area" and "Place on plan" panels, the Dashboard's session-expired redirect in motion, Undo after a completed task: not shot.
- Loading and error states were shot for Dashboard, Plants, Garden plan (and Calendar's error, Search's loading) only; Statistics, Locations, Admin review, Sources and Settings use the same shared components.
- Broken images tab of Admin review: not shot; its data loads (count 2 on the tab).
- Some secondary states exist in light only (no `__dark` file).
- Forced colours, 200 % zoom, print and real touch were not tried.

## Text cut or wider than its box

- Calendar cells: every task word longer than about ten characters is cut with an ellipsis (up to 445 px missing), light and dark.
- Garden list on the plan: rows up to 34 px wider than the list, cut without an ellipsis.
- Enrichment jobs (Sources, 1440): table 578 px in a 346 px box. Plants table (390): 861 px in 252 px.
- Garden picker in the sidebar: a long garden name is cut in the select, with no other place that shows it in the sidebar.
- No horizontal document scroll at 1440 or 1024 on any page.

## Console errors, unexpected requests and axe per page

Uncaught exceptions: none. Requests the fixtures did not expect: none. Console errors are only the browser's "Failed to load resource" lines of the answers that were made to fail:

- login: console: none. axe: no violation
- session: console: session__unknown__light (500 /api/v1/me). axe: no violation
- create-garden: console: none. axe: no violation
- dashboard: console: dashboard__error__dark (500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/statistics/summary, 500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/plants, 500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/tasks, 500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/admin-review/summary); dashboard__error__light (500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/statistics/summary, 500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/plants, 500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/tasks, 500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/admin-review/summary); dashboard__offline__dark (aborted requests); dashboard__offline__light (aborted requests); dashboard__toast-error__dark (500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/tasks/000000e1-0000-4000-8000-000000000001); dashboard__toast-error__light (500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/tasks/000000e1-0000-4000-8000-000000000001). axe: no violation
- quick-switcher: console: none. axe: no violation
- plants: console: plants__error__dark (500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/plants); plants__error__light (500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/plants). axe: no violation
- add-plant: console: none. axe: no violation
- garden-plant: console: none. axe: no violation
- plant-profile: console: none. axe: no violation
- search: console: search__no-provider__light (503 /api/v1/search/external). axe: no violation
- calendar: console: calendar__error__light (500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/tasks). axe: no violation
- statistics: console: none. axe: no violation
- garden-plan: console: garden-plan__conflict-toast__dark (409 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/plans/000000ab-0000-4000-8000-000000000001/batch); garden-plan__conflict-toast__light (409 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/plans/000000ab-0000-4000-8000-000000000001/batch); garden-plan__error__light (500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/plans/000000ab-0000-4000-8000-000000000001/aggregate); garden-plan__not-saved__light (500 /api/v1/gardens/000000a1-0000-4000-8000-000000000001/plans/000000ab-0000-4000-8000-000000000001/batch). axe: aria-valid-attr-value (critical) at #gp-list-garden-tab, 11 files
- locations: console: none. axe: no violation
- admin-review: console: none. axe: no violation
- sources: console: none. axe: no violation
- settings: console: none. axe: no violation

axe-core ran on every file in its theme and width (WCAG 2.0 to 2.2 A and AA, best practice), from the project's `node_modules`. It reported no contrast violation in light or dark; its "incomplete" results (text over the plan's drawing, for example) were not collected, so contrast on the canvas is not proven.
