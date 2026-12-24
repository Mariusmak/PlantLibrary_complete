# 05 — Code review: PlantLibrary_Dashboard

Paths without a repository name are relative to `PlantLibrary_Dashboard/`. "**run**" marks what was confirmed by running something.
Ids `U-WD-..`, `F-WD1-..`, `CC-79` are lines of `areas/01_unowned_findings.md`; `SV-..` is the server review of this audit, `GP-..` the planner review.

## Read

- Dashboard at `9e42a4f` (tree clean before and after), Server at `fdb45ac`, superproject at `eea2994`.
- **Read in full:** all of `src/` outside `src/pages/garden-plan/`, both shared CSS files, `src/mocks/`, `package.json`, `vite.config.ts`, `playwright.config.ts`, `scripts/gate.toml`, `index.html`, `CLAUDE.md`, `PRODUCT.md`.
- **Read in part:** `GardenPlanPage.tsx:690-760` and `data/useDrawnAreas.ts` (shared code only); Server `tasks.py`, `dashboard_support.py`, `auth.py`, `media.py`, `plants.py`, `schemas.py`, the sync registry; the web page contracts by search; the journals about port 5173; the queue, the V1 `STATE.md`, the open rows of the three checklists; the open-questions page (nothing open) and the unplanned backlog.
- **Run:** a scratch Vitest file with three cases (real components, MSW at the network edge); small Node socket scripts; a script over the 57 Playwright traces still on disk. All under `.tmp/audit-2026-12-24/dashboard/`.
- **Not read:** the rest of the planner (see `05_code_garden_planner.md`); most bodies of the 45 live specs and of the 640-odd unit tests (names, counts and searches only); done batch files; the generated client beyond its exports. **Not run:** the gate, a build, `tsc`, a browser, a dev server, the stack. CSS causes come from reading the rules, not from measuring a page.

## Findings

### WD-01 A failed refresh throws good data away (cause of F-WD1-B15-10, and one more page)
- place: src/api/garden.ts:100 (`isError: garden.isError || query.isError`). React Query keeps `data` after a failed refetch but sets the error flag. Per page:
  - **Locations**: src/pages/locations/LocationsPage.tsx:183,185,194 (`{!isError && ...}` around everything)
  - **Admin review, conflicts**: src/pages/admin-review/AdminReviewPage.tsx:420,426,473 (queue and comparison need `!isError`)
  - **Garden plan**: src/pages/garden-plan/GardenPlanPage.tsx:702 (`failed = plans.isError || aggregate.isError`; every branch needs `!failed`)
  - **Dashboard summary tiles, not in the register**: src/pages/dashboard/DashboardPage.tsx:142 (`if (counts.isError || sync.isError) return ... "Couldn't load the counts."`). **run**: a tile showing 7 disappears after a failed refetch
  - **Settings, providers**: src/pages/settings/SettingsPage.tsx:197-199
- effect: one press of Refresh, or a background refetch on navigation, during a server hiccup empties the page, while the banner says loaded data is still shown. On the garden plan the canvas goes away.
- change: in `useGardenScopedQuery` return `isError` only when `data === undefined`, and add `refreshFailed` for "data kept, last read failed". Use the same rule on the two garden-plan queries and on `useProviderStatus`. Pages that do it right and can be copied: Plants (PlantsPage.tsx:353-364), Calendar, Statistics (`CountsBody`), Plant profile (`ProfilePanel`), Sources, the read-only Admin review tabs, the Dashboard cards. One parameterised test: load, fail the refetch, the data is still there, for all pages.
- size: M      priority: P1      confidence: high
- covered by: known as F-WD1-B15-10, no row; Dashboard tiles and Settings providers are new

### WD-02 Typed text is lost without a question when the page changes
- place: no `useBlocker` anywhere in `src/` (searched); `beforeunload` only in src/pages/plants/AddPlantWizardPage.tsx:249; src/components/SidePanel.tsx asks "Discard changes?" only on its own Cancel, close and Escape; the panel is non-modal, so sidebar, links and Ctrl+K stay usable
- effect: with a half-written note, plant edit or location in the panel, one click on the sidebar, on a link of the page or in the quick switcher drops it silently. Add plant loses all five steps the same way, and a session that ends mid-edit (src/auth/session.ts:139 navigates to the login) loses it too. The write pattern's rule 9 asks the question for the unfinished Add flow.
- change: one `useUnsavedGuard(dirty, subject)` with react-router's `useBlocker` (the app already uses `createBrowserRouter`) and `beforeunload`, called by `SidePanel` and by Add plant, showing the existing discard dialog. For the 401 case keep the draft in `sessionStorage` until the return.
- size: M      priority: P1      confidence: high
- covered by: nothing found

### WD-03 Switching the garden keeps the old page's state and can save into the wrong garden
- place: src/app/Shell.tsx:286 (`<Outlet />`, not keyed by garden); src/app/StatusBlock.tsx:72 (`onChange={(event) => selectGarden(event.target.value)}`, no question); src/api/garden.ts:21-32,55
- effect:
  - An open "Add location" panel or note stays open after the switch and is saved with the new garden's id.
  - Add plant keeps the location and the imported profile of the old garden (AddPlantWizardPage.tsx:219-224,272-276): a location of another garden is a 404, shown as "Couldn't save" with a Retry that can never work.
  - The Calendar's plant and location filters (CalendarPage.tsx:132-133) and Plants' `?location=` keep ids of the old garden: the select shows "All", the list is empty.
  - **Between tabs:** the choice is read from `localStorage` at every render, but no `storage` event is handled. Switching in one tab silently re-scopes another at its next render, so a form begun there saves into the other garden.
  - A failure toast's Retry and an Undo use the garden of the moment (garden-plant-queries.ts:351,433), not the one of the press. `useTriggerEnrichmentJob` does it right: it carries the garden in the request.
- change: `<Outlet key={gardenId} />`; run the switch through the guard of WD-02; drop garden-bound URL parameters on a switch; hold the current garden in memory for the tab (`sessionStorage`), with `localStorage` as the start value for new tabs only; put `gardenId` into every mutation's variables.
- size: M      priority: P1      confidence: high for the code paths, not reproduced in a browser
- covered by: nothing found

### WD-04 The web overwrites newer changes from phone and desktop without a word
- place: src/pages/garden-plant/garden-plant-queries.ts:182 (plant PATCH) and :303 (DELETE), src/pages/locations/locations-queries.ts:182 and :231: none sends `ifMatch`. The Server accepts it (`plants.py` `expected_version: int | None = Depends(if_match_version)`), merges or answers 409, and the read model carries `server_version`. Only `src/api/gardenPlan.ts:67,81` uses it.
- effect: panels send changed fields only, which limits the damage, but "My notes", a description or a name written on the phone while the panel was open is replaced silently. A delete removes a plant somebody has just changed. Notes and tasks have no version in the API at all.
- change: send the `serverVersion` the panel was opened with; on 409 keep the panel open and show the current value beside the typed one, "Keep mine" or "Use theirs", as the planner's conflict path does. Notes and tasks after the Server adds the version.
- size: M      priority: P1      confidence: high
- covered by: backlog `UB-23` names last-write-wins; its Server half is built for plants and locations, no Dashboard row; notes and tasks wait on `SV-20`

### WD-05 "Search your plants" cannot find a plant by its species, and unnamed plants cannot be found at all
- place: src/pages/plants/plants-queries.ts:237 (`row.name.toLowerCase().includes(needle)`); src/pages/garden-plant/GardenPlantPage.tsx:75 (`plantName` returns "Unnamed plant")
- effect: **run**: with one unnamed plant and one called "Lottie", both of the species Tomato, "tomato" answers "0 of 2 plants match". The common and scientific names are already loaded in the row (`row.species`). The toolbar search and the quick switcher go through the same function or the same names. In lists, pickers and tasks an unnamed plant is only "Unnamed plant", even when the species is known, so three unnamed plants look the same.
- change: match name, common name, scientific name and location, ignoring accents and case; use the species' common name as the shown name when `custom_name` is empty. The label is `plants.search.label` "Search plants by name" and `plant.unnamed` is a contract string, so both need a small SharedContracts text change; the matching can go first.
- size: S (search), M (shown name, with the contract)      priority: P1      confidence: high
- covered by: nothing found

### WD-06 Add plant asks for the name and then forgets it
- place: src/pages/plants/AddPlantWizardPage.tsx:212 (step 1 `name`), :57-58 (its help text "What you call it"), :221 (`customName: ""`), :215 (`manual.displayName: ""`)
- effect: a user types "Balcony tomato" in step 1, walks through five steps and gets a plant called "Unnamed plant", unless they type the name again in step 4. "Create a profile by hand" also starts with an empty common name.
- change: when Garden details opens the first time, fill the name with step 1's text if it differs from the chosen species' names; fill the manual profile's common name with it. Correct `addplant.name.help` or `addplant.details.name.help`, which contradict each other today.
- size: S      priority: P1      confidence: high
- covered by: nothing found (`PageContract_Add_plant` line 137 fixes the "Leave it empty" sentence, so this is a contract text for the operator's side to confirm)

### WD-07 Pictures: the web shows them on one page only, and that page has nothing to show
- place: src/pages/plants/plants-queries.ts (the species summary's `thumbnail` is never read), PlantsPage.tsx (table and grid cards text only), GardenPlantPage.tsx (no "Your photos"), SearchPage.tsx:89-102, AddPlantWizardPage.tsx (matches and Review), src/api/client.ts:83-85 (`MediaApi` "has no consumer")
- effect: no picture on Plants, garden plant, Dashboard, Search, Add plant or the planner's library. Only the species page's Images tab draws `media[].remote_url` (PlantDetailPage.tsx:461). Why it stays empty: no Server code writes a species image or a `remote_url` (`SV-01`), so the tab always reads "No reference images for this species yet."; an image that has only a stored file (`has_stored_file`) has no address either, and the client ignores that field.
- change, in this order:
  1. with `SV-01`: one `PlantPicture` component (fixed box, `loading="lazy"`, `referrerPolicy="no-referrer"`, a neutral placeholder, credit where it is shown large) used by Plants table and cards, garden plant header, species page header, Add plant matches and Review, and the planner's library;
  2. after `SV-11` (list, thumbnail, delete, preview): "Your photos" on the garden plant with upload, gallery and choosing the preview. The upload routes exist (`upload-intent`, `complete`), but the API has no way to list a plant's photos, so a photo from the phone cannot be found by the web today;
  3. for Search: a thumbnail field on the candidate.
- size: L (step 1 alone S to M)      priority: P1      confidence: high
- covered by: the web part by nothing; contract `product-gap P-4` names the photos; server part `SV-01`, `SV-11`

### WD-08 The species page hides facts the API already sends, toxicity first
- place: src/pages/plant-detail/PlantDetailPage.tsx:262-311 (Care), :352-376 (Identity). Never read anywhere in `src/`: `growthFields.toxicity`, `.isEdible`, `.lifeCycle`, `.isEvergreen`, `.matureHeightMin/MaxCm`, `.hardinessZoneMin/Max`; `careSchedule`; `displayFields.profileSummary`, `.flowerColors`; `taxonomy.commonNames`; `lastEnrichedAt`; the picture's `licenseUrl`. `growthHabit` shows only in Add plant; the spread only sizes the planner's circles.
- effect: a user cannot see whether a plant is poisonous or edible, how high or wide it gets, whether it survives the winter, or the monthly care calendar. Empty today for most species (`SV-03`), but nothing would show once the data exists.
- change: a "Growth and safety" group (habit, life cycle, evergreen, height, spread, hardiness, edible, toxicity) and a twelve-month care schedule beside the bloom strip; toxicity also under "About this species" on the garden plant. Hide a group when all its fields are empty.
- size: M      priority: P2      confidence: high
- covered by: nothing found; useful after `SV-03`

### WD-09 The flake "refused connection on 5173": the server listens on ::1 only, and Chrome's second try hits a closed port
- place: package.json `dev` is plain `vite`; vite.config.ts has no `server.host`; playwright.config.ts:128-150 uses `http://localhost:5173`; `live-build` uses `vite preview` with the same default
- what is known, from the 11 failures in the traces still on disk (**run**):
  - All 11 are `/api/...` requests, none a script or a page. In all 11 the failing request is one of five or six started in the same moment. The neighbours connect in about 1 ms.
  - Every answered request went to `[::1]`. **run**: `listen("localhost")` binds `::1` only on this machine, and `127.0.0.1` on the same port is refused in about 1 ms.
  - The rate is about one failure per few hundred **new connections** (28 to 357 new connections per failing trace), not per request. One of the 11 is `ERR_CONNECTION_TIMED_OUT`; the journal of `WD1-B16.2` measured 21 s, which is Windows giving up on an unanswered connection.
  - It also happened with `vite preview` (`WD1-B05`).
- ruled out: file watching or reloads as the only cause (preview has none, and the page did not reload); a full event loop (the kernel accepts connections without it); running out of ports (`WD1-B15.2`: 221 of 16,384); reuse of a port still in TIME_WAIT (**run**: 600 of 600 forced reuses accepted); Windows loopback under bursts of six against a bare Node server (**run**: 15,000 of 15,000 connected, slowest 11 ms).
- most likely cause: one connection attempt to `::1` is lost or delayed now and then (network filter, security software or Docker's network driver; not identified). Chrome then tries the second address of `localhost`, `127.0.0.1`, where nothing listens, and reports that refusal. The message therefore hides the real first error.
- how to confirm: run one live spec in a loop with `launchOptions.args: ["--log-net-log=<scratch>/net.json"]`; the log lists every attempt per address with its own error. As a control add `--host-resolver-rules=MAP localhost [::1]`: if the theory holds, "refused" disappears and the true error shows.
- change: make the second address work. Listen on both loopback addresses (a small Vite plugin that forwards `127.0.0.1:5173` to the same server, for dev and preview; not `host: true`, which opens the port to the network), keep the URL `localhost` because the login returns there. Beside it, from the same place: `strictPort: true` in `vite.config.ts` (today a busy 5173 moves Vite to 5174 and the login fails), `server.watch.ignored` for `.tmp`, `test-results`, `e2e-report`, and one warm-up request for `U-WD-09`. Until the cause is proven, let the gate rerun a red live case once by itself when its only error is `ERR_CONNECTION_*` on 5173, and record it: that alone saves the 22 minutes.
- size: S to confirm, S to change      priority: P1      confidence: high for the facts, medium for the cause
- covered by: U-WD-01, no row

### WD-10 The household setup has no working way to serve the Dashboard
- place: src/api/client.ts (`basePath: ""`; the only environment variables read in `src/` are the two dev switches); `PlantLibrary_Server/deploy/SETUP_GUIDE.md:110` ("Dashboard | API base `<API address>`") and `:39`; `PlantLibrary_Server/deploy/household/Caddyfile` and `compose.yml` have no Dashboard service
- effect: the guide names an "API base" setting that does not exist. The app calls `/api` and `/auth` on its own address, so it works only behind a proxy that joins the two, and neither compose file nor Caddyfile provides one. With the guide's separate host names the session cookie also belongs to the API's host. In practice only `npm run dev` works, on the developer's machine.
- change: serve `dist/` from the household Caddy on the API's host (`handle /api/*` and `/auth/*` to the API, everything else a file with fallback to `index.html`), with long caching for `/assets/*`, a content security policy, and `frame-ancestors 'none'`. Correct the guide. Leave `mockServiceWorker.js` out of the build (it is copied from `public/`).
- size: M      priority: P1      confidence: high (read, not deployed)
- covered by: nothing found; same area as `SV-09`

### WD-11 One error while drawing, or a mistyped address, replaces the whole app with a developer page
- place: src/app/router.tsx:67-108: no `errorElement`, no `path: "*"`; no error boundary in `src/` (searched)
- effect: a single unexpected value on one page takes away the navigation and everything open; react-router then shows its own "Unexpected Application Error!" screen, and an old or wrong link shows its "404 Not Found". No way back but the address bar.
- change: an `errorElement` inside the shell ("This page could not be shown", Try again, Go to Dashboard) and one outside it; a not-found page under `*` with links to Dashboard and Plants. One test each.
- size: S      priority: P1      confidence: high (code), the exact default screen not looked at
- covered by: nothing found

### WD-12 Conflicts can be decided without seeing what would change
- place: src/pages/admin-review/admin-review-queries.ts:99-118 (`FIELD_LABELS` for three record types) and :170-172 (only labelled fields are compared). The Server can raise conflicts on more: plant `planting_date`, `garden_location_id`, `position_x/y`, `drawn_diameter_m`, `garden_plan_id`; location `parent_location_id`, `sun_exposure`, `soil_texture`, `soil_ph`; and all fields of `plant_note`, `garden_plan`, `plan_shape`, `tag` (`PlantLibrary_Server/app/sync/registry.py:955-1050`)
- effect: a note or plan conflict reads "A plant note no longer listed", "Fields that differ: none" and an empty table, with "Apply the incoming change" enabled. A plant conflict about its location or planting date says "none" as well. With `SV-14` ("apply" writes back every field sent) the user overwrites things the page never named.
- change: label all mutable fields; resolve ids to names (location, plan); for a field without a label show "Other field: {name}" with both values; read notes for note conflicts; for plan shapes a sentence and "Open garden plan". Never show "none" when the payload holds a field that is not displayed. A test that walks the Server's field list from the contract keeps the two together.
- size: M      priority: P1      confidence: high
- covered by: nothing found (`UB-26` covers the two task dates; `GP-32` asks for plan conflict names)

### WD-13 No banner when the API is down behind a proxy
- place: src/app/ConnectionBanner.tsx:27-29 (`return error instanceof FetchError;`)
- effect: with a reverse proxy, or Vite's proxy in development, a stopped API answers 502 or 500. Nothing counts as a lost connection: no banner, "Connected" in the sidebar, write buttons stay on, each region fails for itself.
- change: treat 502, 503 and 504 without the Server's JSON body as "no answer", except the search route, which uses 502 and 503 with a body on purpose. Do not include 500.
- size: S      priority: P2      confidence: high (code)
- covered by: nothing found

### WD-14 Retry after a lost answer can create a second record
- place: AddPlantWizardPage.tsx:332-343 (plant), locations-queries.ts create, garden-plant-queries.ts:275 (note) and the care event, create-garden-queries.ts:54-60 (garden). The Server's create schemas take no client id
- effect: the request arrives, the answer is lost, the toast says "Couldn't save" with Retry; pressing it makes a second plant, note or log entry. For the garden the cause of U-WD-08 is that the toast with Retry survives after `useReconnect` (:84-104) has already found the garden and moved on.
- change: garden: dismiss the toast when the reconnect succeeds (S, Dashboard only). The rest: an optional `sync_id` on the REST creates, answered with the existing record on repetition, as the push path has it already; the web makes the id when the form opens.
- size: S (garden), M (rest, needs Server and contract)      priority: P2      confidence: high
- covered by: U-WD-08 for the garden; the rest nothing found

### WD-15 Pages can remount endlessly when only the garden list fails (F-WD1-B22-02 confirmed)
- place: src/auth/ProtectedRoute.tsx:68 (`if (memberships.isLoading) return <CheckingSession />;`)
- effect: **run**: with `GET /gardens` answering 500, a page using the garden hook mounted 4,336 times in 2 s and sent 4,337 requests. Mechanism: the failed query has no data; the page mounts and its own observer refetches; the state goes back to pending; the guard removes the page; and again. The test had retries off; the real setting (one retry) slows it to about once per second, forever, with the page blinking.
- change: in `MembershipGuard`, once a first read has failed with no data, show the session error's frame with "Couldn't load your gardens." and Retry instead of the page. The existing comment ("a failed read redirects nowhere, so the pages keep their own error states") stays true for later failures.
- size: S      priority: P2      confidence: high
- covered by: F-WD1-B22-02, no row

### WD-16 The task title squeezed to 25 px, and the reason text beside it (cause of U-WD-02 and F-WD1-B17-08)
- place: src/pages/pages.css:73-75 (`.pl-dashboard-row { grid-template-columns: minmax(0, 1fr) auto; }`) with :98-104 (`.pl-dashboard-row__meta`); CalendarPage.tsx:406 reuses the row in a third-width column (pages.css:457)
- effect: the `auto` column takes its full one-line width first (state badge, priority badge, Complete, and for a viewer the whole reason sentence from `Button.tsx:89`), and the title gets the rest, down to nothing because of `minmax(0, ...)`. `flex-wrap` in the meta cell never helps, as the column is already as wide as the unwrapped content. The garden plant's rows (pages.css:327-329) have the same rule.
- change: `grid-template-columns: minmax(min(100%, 12rem), 1fr) fit-content(50%)` with token units, and in the day detail and below the compact width one column with the meta row under the title. Say the reason once per card, not on every row.
- size: S      priority: P1      confidence: high (rule read, not measured)
- covered by: U-WD-02 and F-WD1-B17-08, no row

### WD-17 The sidebar scrolls away with the page (cause of U-WD-03)
- place: src/components/components.css:1206-1223: `.shell` has `min-height: 100%` and `.shell__sidebar` no height or position, so the grid stretches it to the page's height; `.shell__content { overflow: auto }` (:1445) never scrolls because nothing limits its height
- effect: on a long page the navigation, the garden picker, the connection state and Sign out are out of sight; the toolbar with search and Refresh too.
- change: `.shell__sidebar { position: sticky; top: 0; height: 100dvh; overflow-y: auto; }` and `.shell__toolbar { position: sticky; top: 0; z-index: ... }`. The sticky toolbar may cover a focused row: add `scroll-padding-top`. In the rail the popover and tooltips stick out sideways, so there use `overflow: visible`.
- size: S      priority: P2      confidence: high (rule read, not measured)
- covered by: U-WD-03, no row. The long garden name in the sidebar is fixed (`WD1-B22`, components.css:1344-1347)

### WD-18 Lists cut without saying so
- place: AddPlantWizardPage.tsx:86,262-264 (`MATCH_LIMIT = 20`; the count line prints the number shown as the number found); src/pages/sources/sources-queries.ts:218-224 (no `limit`, `.items` only: the newest 50 enrichment jobs, although the answer carries `total`)
- effect: "20 matches" when there are 60, so the user makes a duplicate profile by hand; older failed jobs cannot be reached.
- change: show "20 of 60, type more to narrow" and "Show more"; page the jobs with the `total` the API sends. The other lists are complete.
- size: S      priority: P2      confidence: high
- covered by: nothing found here; the planner's library is F-WD1-B22-01 / GP-16

### WD-19 Three definitions of "today" on one site
- place: `PlantLibrary_Server/app/api/routes/tasks.py:110` (`date.today()` of the container) feeds the Dashboard's due list and the counts; CalendarPage.tsx:120 (`useMemo(() => new Date(), [])`) and the garden plant page use the browser's day
- effect: with a container in UTC, a German user sees yesterday's tasks as "due today" on the Dashboard until one or two in the morning, while the Calendar calls them overdue. The Calendar's own "today" freezes when the page opens: a tab left open overnight stays on yesterday.
- change: until the Server knows a time zone (`SV-19`), let the Dashboard ask `to=<local today>` and sort into overdue and today with the Calendar's function; one `useToday()` that updates at midnight and on `visibilitychange`.
- size: S      priority: P2      confidence: high (code); the container's zone was not checked
- covered by: `SV-19` for the Server; the web part nothing found

### WD-20 Changes from phone and desktop stay unseen
- place: src/main.tsx:17 (`refetchOnWindowFocus: false`); no polling outside the job lists; "Loaded at" shows only while the connection is lost
- effect: coming back to a tab after working on the phone in the garden shows the old state with nothing that says how old it is; completing a task again or editing old values follows (WD-04).
- change: turn `refetchOnWindowFocus` on with a stale time of about 30 s (after WD-01, or each hiccup empties pages), or poll `sync/status`, whose `last_cursor` says cheaply whether anything changed, and refetch only then.
- size: S      priority: P2      confidence: high
- covered by: nothing found; `GP-31` is the planner's part

### WD-21 A task without a due date is never listed, except on its plant's page
- place: src/pages/dashboard/dashboard-queries.ts:86-87 (`due: "today"`, `due: "overdue"`); src/pages/calendar/CalendarPage.tsx:136 (a date range)
- effect: the due date is optional in the API and on the other clients. An undated task on a location appears nowhere on the web; one on a plant only on that plant. Statistics still counts both as open, and its tile leads to a calendar without them.
- change: a "No date" group under the calendar, or better a task list page (WD-22).
- size: S      priority: P2      confidence: high
- covered by: nothing found

### WD-22 What a demanding web user misses, with what the API has

| Feature | API today | Missing | Size | Priority |
|---|---|---|---|---|
| Create, edit, delete a task | `POST`, `PATCH`, `DELETE /tasks` with title, text, date, priority, status | only the web part (contract `G-a-1` item 6 left it out) | M | P1 |
| Task list with filters | `GET /tasks` with range, plant, location | only the web part | M | P1 |
| Reschedule by dragging in the calendar | `PATCH due_date` | web, with a keyboard way ("Move to..."); snooze waits for `P-5` | M | P2 |
| Repeating tasks | nothing; only the species' `care_schedule`, never filled | a model, sync, all clients: a program of its own | L | P2 |
| Planting date | in create, update and read of a plant | the web neither shows nor asks for it; contract still says `product-gap P-6`, which is out of date | S | P1 |
| Location: parent, sun, soil | all four fields in create, update and read | the web does not edit them; contract `P-3` ("no client operation can set a parent") is out of date | S to M | P1 |
| Tags on a plant | list, create, assign, unassign | the web only filters by them | S | P2 |
| Favourite | in update and read | the web shows "yes/no" and changes it in the Edit panel; no one-click star, no filter, no sort | S | P3 |
| Edit or delete a note, a log entry | note `PATCH` is used; no delete for notes, no change for log entries | Server routes and web | M | P2 |
| Edit species facts | none after creation | Server route and web | L | P2 |
| Work on several plants (move, status, log watering) | none; one request each works for a household | selection in Plants and a run with a result line; a bulk route later | M | P2 |
| Photos | upload only | WD-07 | L | P1 |
| Share the garden | none | `SV-08`, then a Members section in Settings | M each | P1 |
| Import and export | none | CSV export in the browser from loaded lists is S; import needs a decision | S / L | P2 |
| Useful statistics | counts of now | waterings per month from events (no garden-wide event route), tasks done over time (no completion date, `SV-20`) | L | P3 |
| Search quality | provider search returns name, provider, confidence | keep the query in the URL (today it is gone after Back from Add plant), open the found candidate directly instead of searching its name again (SearchPage.tsx:115), pictures | M | P2 |
| Settings on the account | none | start page, first day of week, date format, per device: web only | S | P3 |
| Printing | none | a print style that hides the shell; day list and plant list first | S | P2 |
| Phone width | nothing designed below 640 px (deviation in `WDM1-B36`) | sidebar as a drawer, tables as cards | L | P2 |

- place: as listed; the generated client has all named operations except where "none" stands
- effect: the web can complete a task but not make one, and it leaves out plant and location facts the API carries (planting date, sun, soil, choosing a parent)
- change: one planning step for "tasks on the web" and one for "facts the API already has" (planting date, parent, sun, soil, tags); both need no Server work, but contract texts
- size: L      priority: P1      confidence: high for the API column (schemas and routes read)
- covered by: nothing found, except as named

### WD-23 First load brings the whole app, planner included
- place: src/app/router.tsx:14-28 (every page imported statically). Last build on disk: one script of 702,545 bytes and one style sheet of 98,997 bytes, before compression
- effect: the sign-in page downloads and runs the planner. Every release invalidates everything in the browser's cache.
- change: `lazy:` per route, planner first; a vendor chunk. First untangle three imports that would pull pages together again: `plantName` lives in `GardenPlantPage.tsx` and is imported by the Plants, Locations, Dashboard and Admin review queries; `HealthWord` in `PlantsPage.tsx`; `session.ts:6-7` imports from pages. The error element of WD-11 must come first: a lazy page can fail to load after a deployment.
- size: M      priority: P2      confidence: high
- covered by: the size is a proposed deviation in `WDM1-B36`; no row to reduce it

### WD-24 The same lists are loaded again and again
- place: `list_plant_instances` and `list_locations` are called separately in dashboard-queries.ts `useDueTasks`, `useRecentPlants`, `useDecisions`, admin-review-queries.ts:214-215 and 409-410, garden-plant-queries.ts:104-119 (all plants to find one, although `GET /plants/{id}` exists) and plants-queries.ts, each under its own key
- effect: opening the Dashboard reads all plants and locations up to three times, in one burst with five other reads; every completed task repeats it. It also feeds the burst in which WD-09 strikes.
- change: one `usePlants(gardenId)` and one `useLocations(gardenId)` with stable keys and `select` per page; invalidate these two keys after writes instead of lists of page names.
- size: M      priority: P2      confidence: high
- covered by: nothing found

### WD-25 Mixed date languages
- place: `"en-US"` in DashboardPage.tsx:41, garden-plant-queries.ts:56,66, utils/format.ts:14; `undefined` (the browser's language) in DashboardPage.tsx:90, calendar-utils.ts:26,31, StatusBlock.tsx:30, SourcesPage.tsx:136 and all "Loaded at" times
- effect: on a German browser the English page says "Donnerstag, 24. Dezember" in one card and "Dec 24, 2026" in the next.
- change: one date module with one locale constant for words and the browser's 12/24-hour habit for times; it also replaces the eleven copies of `formatTime`.
- size: S      priority: P2      confidence: high
- covered by: nothing found

### WD-26 Toasts can lose an error or an Undo
- place: src/components/Toast.tsx:76 (`.slice(-MAX_VISIBLE_TOASTS)`, three)
- effect: completing four tasks in a row drops the first Undo; a "Couldn't save" with Retry disappears under three successes, against the rule that an error stays until dismissed.
- change: never drop a toast of tone error; drop the oldest success first, and queue when all are errors.
- size: S      priority: P2      confidence: high
- covered by: nothing found

### WD-27 Dialogs can be stacked by Ctrl+K
- place: src/app/Shell.tsx:145-152 (no check for an open dialog)
- effect: with a delete confirmation or the image viewer open, Ctrl+K opens the quick switcher over it; two modal dialogs hold the focus, and choosing a page leaves the first question unanswered.
- change: ignore the key while an element with `aria-modal="true"` is open.
- size: S      priority: P3      confidence: high (code)
- covered by: nothing found

### WD-28 Accessibility faults with their places
- place: AddPlantWizardPage.tsx:664 and SearchPage.tsx:159 (`<div aria-label="Provider readiness">`, no role, the name is not read); StatisticsPage.tsx:120, AdminReviewPage.tsx:427,533, PlantDetailPage.tsx:245 (scrolling boxes; only `components/Table.tsx` makes one reachable by keyboard); AdminReviewPage.tsx:444-456 (`<tr onClick>` in a grid whose rows hold plain cells); PlantDetailPage.tsx:447-457 (an unavailable image is still "Enlarge: ..." and opens an empty viewer)
- effect: screen reader and keyboard users miss the readiness group and, when a table is wider than its box, its right side.
- change: `role="group"` on the two rows; one `ScrollRegion` component used by all five tables; no button around an unavailable image. The rest of the sidebar, dialogs, side panel, tree and month grid is sound in code: labels, focus return, traps and arrow keys are there.
- size: S      priority: P2      confidence: high for the code, scrolling not measured
- covered by: F-WD1-B19-01, F-WD1-B19-02 for the first two groups; no row

### WD-29 "3 waiting for a decision" for things nobody can decide
- place: src/pages/dashboard/dashboard-queries.ts:210-212 and DashboardPage.tsx:383: the sentence is used for every available category with a count
- effect: broken images, stale species and failed jobs have no decision, only a remedy.
- change: "to look at" for these three, "waiting for a decision" for conflicts only.
- size: S      priority: P2      confidence: high
- covered by: U-WD-05, no row

### WD-30 The hand-written layer round the generated client
- place: src/api/gardenPlan.ts:32-38 (reads the generated class's private `configuration` to send its own request); the text of `WRITE_ERROR` written four times (garden-plant-queries.ts:21, create-garden-queries.ts:13, locations-queries.ts:126, AddPlantWizardPage.tsx:73); a card with a labelled heading written five times (Statistics `Region`, Settings and Sources `Section`, Plant profile `TabRegion`, `DashboardCard`); `focusCardHeading` and the "ref while pending" write pattern repeated; Admin review's queue details cast by hand (admin-review-queries.ts:323,359,413, `as unknown as StaleDetail`)
- effect: all other calls go through the generated client, so drift is small. The casts are the exception: a renamed key in the Server's free-form `detail` shows "undefined" without a type error. Each fix of a repeated pattern (WD-01, WD-03) must be made in several places.
- change: a typed `detail` per category in the OpenAPI; one `useGardenWrite` hook (garden in the variables, in-flight guard, toast with Retry, invalidation) and one `RegionCard`; `formatTime` once (WD-25).
- size: M      priority: P2      confidence: high
- covered by: nothing found

### WD-31 Dead code and unused packages
- place: `react-hook-form` and `zod` in package.json:24,26 (no import in `src/`; `CLAUDE.md` names them as part of the stack); `UserPreferences` in src/types/settings.ts:5; `formatNullable` in src/utils/format.ts:9; the waiting pages behind `AVAILABILITY` constants that are all on (SearchPage.tsx:38-52, SourcesPage.tsx:50-60, the texts in sources-queries)
- effect: readers look for forms that do not exist; tests keep states alive that no user can reach.
- change: remove with the next row that touches the files; decide once whether the availability switch stays. If WD-04 and WD-22 bring real forms, use the two packages or drop them.
- size: S      priority: P3      confidence: high
- covered by: nothing found

### WD-32 Small ones, one batch when somebody is there anyway
- place and effect:
  - StatusBlock/ProtectedRoute.tsx:34, session.ts:134: the way back after login loses the `#section`.
  - ConnectionBanner.tsx:46-54: a new state object on every successful read re-renders the shell and every page; compare before setting, or keep `lastLoadedAt` out of the context.
  - plant-profile-queries.ts:193-202: re-sorts pictures by `sort_order` and so undoes the Server's "chosen preview first".
  - GardenPlantWrites.tsx:286: a health once set cannot be set back to "not recorded".
  - AddPlantWizardPage.tsx:316: the failure of "create by hand" has no Retry, the other two writes have one; Enter does nothing in the wizard (no `<form>`).
  - Statistics: two locations of the same name are one bar (the Server groups by name, `dashboard_support.py:103-107`).
  - Garden plant and location writes keep the default `networkMode`, so a Retry pressed while the browser is offline waits silently and is sent later; create garden and delete location use `"always"`.
  - PlantsPage.tsx:156-157: filters and sorts on every render and draws all rows; fine for some hundred plants, not measured beyond.
- change: as named
- size: S      priority: P3      confidence: high
- covered by: nothing found

### WD-33 What the tests do not see
- place: `tests/` (18 page, shell and sign-in files, plus components, theme and planner), `e2e/smoke.spec.ts` (mocked), 45 live specs, `src/mocks/browser-fixtures.ts:289-294,361-401`
- effect: every page has unit tests and a live walk; the holes are flows across pages:
  - a refresh that fails with data on screen: only the shell's announcement and some regions, not "data stays" per page (WD-01);
  - leaving a page with typed text, by link or Ctrl+K (WD-02);
  - switching the garden with an open form, with filters, in a second tab (WD-03);
  - a 409 outside the planner (WD-04); an unknown address and a render error (WD-11);
  - a conflict on a note, a plan or a field without a label (WD-12);
  - more than 20 matches, more than 50 jobs (WD-18); midnight (WD-19).
  The mocks are mostly plain answers. Three re-implement server rules: the due filter, the job filter and the "job already running" answer in `browser-fixtures.ts`; the vitest defaults do not.
- change: one table-driven Vitest file "every page keeps its data when a refresh fails"; one live spec "two gardens, two tabs". Replace the three rules by fixed answers per query. `F-WD1-B10-12` stays open: `dv-operations.spec.ts:439` still takes `gardens[0]` although `pinSeededGarden` exists in `e2e/support/dv-live.ts`; so do `dv-due-today.spec.ts:55`, `dv-toast.spec.ts:163` and `qa-resilience.spec.ts:78`.
- size: M      priority: P2      confidence: medium (tests searched by name and text, not read in full)
- covered by: F-WD1-B10-12 for the garden choice; the rest nothing found

### Looked at and found sound
- **Sign-in:** cookie is HttpOnly, `SameSite=Lax`, Secure in production; login redirect checked twice (route allow-list in LoginPage.tsx:28-39, `_safe_redirect_target` on the Server); OAuth state and PKCE; a 401 is reported once per burst; a session check with no answer keeps the page.
- **CSRF:** no token, but every write is JSON or a non-simple method and the cookie is Lax. Good enough while no other site shares the registrable domain; worth one line in the auth document.
- **Script injection and secrets:** no `dangerouslySetInnerHTML`; user text is only rendered as text; no addresses are built from user input; `src/` reads two dev switches and no secret. Picture addresses (`remote_url`) come from the Server: allow `https:` only when WD-07 is built.
- **Roles:** every write control outside the planner goes through `useWriteReason` (viewer or lost connection), and the Server checks the role again.
- **Races:** query keys carry the garden, the filter and the range, so a late answer cannot land in the wrong view. No optimistic updates outside the planner. No leaked timers or listeners seen.

## Quick wins

| Finding | Files | Change | Done when |
|---|---|---|---|
| WD-01 | `src/api/garden.ts`, `GardenPlanPage.tsx`, `SettingsPage.tsx`, `DashboardPage.tsx` | error only without data; `refreshFailed` beside it | one test over all pages: a failed refetch keeps the data |
| WD-06 | `AddPlantWizardPage.tsx` | carry the typed name into details and the manual profile | the plant is called what step 1 said |
| WD-05 (search) | `plants-queries.ts` | match species names and location too | "tomato" finds the unnamed tomato |
| WD-11 | `src/app/router.tsx`, two small pages | `errorElement`, `path: "*"` | a throwing page keeps the sidebar; `/nope` shows a not-found page |
| WD-16 | `src/pages/pages.css`, `CalendarPage.tsx` | title keeps a minimum width, meta goes below | title at least 12 rem at 1280 px, as viewer too |
| WD-09 | `vite.config.ts`, `playwright.config.ts` | net-log run, then both loopback addresses, `strictPort`, ignored folders | the log names the first error; ten live runs without a refused connection |
| WD-15 | `ProtectedRoute.tsx` | error with Retry after a failed first read | one request per attempt, no remount |
| WD-14 (garden) | `create-garden-queries.ts` | dismiss the Retry toast on reconnect | no second garden |
| WD-22 (planting date) | garden plant details, edit panel, Add plant | show and send `planting_date` | the date set on the web appears on the plan and the phone |

## Notes for the lead

- **Order:** WD-01, then WD-20 (refetch on focus would otherwise empty pages more often). WD-02 before WD-03, which uses its guard. WD-11 before WD-23. WD-07 and WD-08 only pay off with `SV-01` and `SV-03`. WD-01, WD-16, WD-17 and WD-28 change what `WDM1-B36` signs off, so they belong before it.
- **For the operator:** (a) should an unnamed plant be shown by its species (WD-05); (b) may the web create tasks, which design decision `G-a-1` item 6 left out (WD-22); (c) how the Dashboard is to be served at home (WD-10).
- **Contracts out of date:** `product-gap P-6` (planting date) and `P-3` (parent of a location): the API has both.
- **Port 5173:** the older guesses (watching `.tmp/`, the emulator) do not explain `vite preview`. The evidence is in the traces under `PlantLibrary_Dashboard/.tmp/wd1-b10`, `-b15-2`, `-b16-2`, `-b17-2`, `-b20`: do not clean them before the row that takes WD-09 has run.
- **Assumptions:** findings on layout come from CSS rules; the screenshot agent can confirm WD-16 and WD-17 at 1280 px. How Chrome orders and reports the two addresses of `localhost` is from knowledge, not from a log; the net log settles it.
- Scratch left: `.tmp/audit-2026-12-24/dashboard/` (test file and config, four small scripts; git-ignored).
