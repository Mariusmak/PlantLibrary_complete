# Raw: events, harvest, print, sign-in, own-object groundwork (subagent report, 2026-12-24)

Read from code; nothing run. `PyApp/` = `PlantLibrary_PyApp/`, `Web/` = `PlantLibrary_Dashboard/`, `Srv/` = `PlantLibrary_Server/`, `SC/` = `PlantLibrary_SharedContracts/`.

## Findings that matter most
- Events are create-only in every suite. No edit, delete or undo.
- The desktop model has `quantity`, `unit`, `product_used` on an event. No desktop form sets them; Server and sync drop them.
- The desktop stores `account_subject` and never compares it: nothing guards against another account signing in.
- A desktop sign-in with a bearer token gets 401 "Unknown OIDC subject" until that user has signed in once on the web. The web callback is the only code that creates a `UserProfile`.
- `GET /gardens` does not filter soft-deleted gardens; every other garden reader does. Nothing sets `Garden.deleted_at` today.
- The create-garden page is reachable only by an account with no garden. It says the name cannot be renamed.

## A. Events and harvest

### A1. Desktop
- Logged inline in the plant detail's Garden tab: quick buttons Watered, Pruned, Bloom observed (`PyApp/app/gui/views/plant_detail_view.py:1270-1281`), then Type, Date, Title, Details, "Add event" (`:1285-1312`); saves via `create_event` (`:2538-2551`). Plants row menu "Add care event…" leads there (`app/gui/views/plant_list_view.py:1991`, `app/gui/main_window.py:1212`). `TaskService.complete_task` also creates an event; a harvest task becomes `harvested` (`app/services/task_service.py:64-72, 91-100`).
- Enum `PyApp/app/db/enums.py:174`, `HARVESTED` `:183`. The combo offers every value (`plant_detail_view.py:1287`). Model has `quantity`, `unit`, `product_used` (`app/db/models/events.py:36-38`); the timeline shows them (`app/gui/widgets/event_timeline.py:98-104`); the form does not send them.
- Listed in the detail timeline (`plant_detail_view.py:2301-2310`). Statistics: a total and "Care events this year" by month, not by type (`app/services/search_filter_service.py:179-181, 218-238`; `app/gui/views/statistics_view.py:204-209`). The calendar shows harvest tasks, not events (`app/gui/views/calendar_view.py:783, 820-822`).
- Local edit or delete: absent (repository only creates and reads, `app/db/repositories/task_repo.py:224-238`).
- Push: `"plant_event": (_CREATE,)` (`app/db/sync_hooks.py:89`), enforced by `_is_accepted` (`:404-419`). An edit of an event whose create is still queued is carried in that create; a delete cancels it (`:465-487`). After sync neither is queued. Server: `push_actions=frozenset({"create"})` (`Srv/app/sync/registry.py:1127-1134`); other actions rejected (`Srv/app/api/routes/sync.py:338-345`).

### A2. Web
- "History", newest first: title, day, description, type badge (`Web/src/pages/garden-plant/GardenPlantPage.tsx:631-677`). Logged in the "Log care" side panel (`GardenPlantWrites.tsx:444-551`).
- Fields: event type, date, title, description (`GardenPlantWrites.tsx:510-549`).
- Types: all except `note` and `photo_taken`; `harvested` offered (`garden-plant-queries.ts:30-47`).
- Undo: none ("no Undo, no operation removes an event", `garden-plant-queries.ts:213`).
- Statistics: no events (`src/pages/statistics/statistics-queries.ts:23-35`: plants and tasks only).
- API call: `plantsApi.createPlantEventApiV1GardensGardenIdPlantsPlantIdEventsPost` (`garden-plant-queries.ts:224`).

### A3. Server
- `PlantEventCreate`: `event_type`, `event_date`, optional `title`, `description`, no length limits (`Srv/app/api/schemas.py:282-286`); columns unbounded (`Srv/app/db/models/events.py:40-41`).
- No `quantity`, `unit`, `product` on the model (`models/events.py:23-43`).
- Routes: GET and POST only (`Srv/app/api/routes/plants.py:323, 346`); POST needs editor (`:350`). No update or delete route. Deleting a plant tombstones its events (`Srv/app/sync/registry.py:964-983`).
- Statistics summary counts no events (`Srv/app/api/routes/dashboard_support.py:83-145`; `schemas.py:354-363`).

### A4. SharedContracts
- `plant_event` fields: `plant_instance_id, event_type, event_date, title, description, quantity, unit, product`; the last three are `fields_not_exposed` (`SC/sync-contracts/entities.yaml:454-466`). Notes `:467-473`.
- `operations.yaml:100-108`: `actions: [create]`.
- `plant_instance` fields `entities.yaml:379-397`: no free key-value, custom or external-id field (desktop model `PyApp/app/db/models/garden.py:84-120`). Nearest: `custom_name`, `personal_notes`.

## B. Printing, labels, QR, export

### B1. Desktop
- No printing, PDF, QR or barcode code (searched `QPrinter`, `QPdfWriter`, `QPrintDialog`, `reportlab`, `QSvgGenerator`, `savefig`, `qrcode`, `segno`, `zxing`, `pyzbar`, `barcode`).
- `export_service.py`: CSV of the plant list (`:35-50`); JSON per profile (`:52-87`); `export_pdf` raises `NotImplementedError` (`:89-90`).
- "Export to PDF…" is a disabled action (`PyApp/app/gui/actions.py:29, 95`; `main_window.py:2478`).
- Runtime dependencies (`PyApp/pyproject.toml:11-26`): PySide6, SQLAlchemy, alembic, Pillow, requests, beautifulsoup4, wikipedia-api, keyring, platformdirs, matplotlib, rapidfuzz, anthropic, uuid7, httpx.

### B2. Web
- No QR or print code, dependency or CSS (searched `@media print`, `window.print`, `qrcode`, `qr-code`, `barcode`).
- Runtime dependencies (`Web/package.json:21-28`): @tanstack/react-query, react, react-dom, react-hook-form, react-router-dom, zod.

### B3. Desktop plant detail (`PyApp/app/gui/views/plant_detail_view.py`)
- Tabs: Overview `:901`, Care `:1050`, Garden `:1112`, Media `:1241`, Data `:1455`, Quality `:1564`.
- Header actions `ActionCluster` `:684`: Edit profile `:686`, Re-enrich `:696`, edit instance `:706`, delete `:715-723`. The Garden tab's instance row: Move, Duplicate, Mark removed, Mark dead, Show on plan (`:1121-1154`).
- Navigation uses local integer ids: `load_selection(instance_id, profile_id)` (`:405-415`), `PlantRef(profile_id, instance_id)` (`main_window.py:1156-1184`). No `sync_id` in navigation. `plant_instance.sync_id` exists with a unique index (`app/db/models/garden.py:80`); a lookup by it is new.

## C. Sign-in

### C1. Desktop `PyApp/app/services/auth_service.py`
- System browser (`:105, 119`), loopback `http://127.0.0.1:<port>/callback` (`:80, 117`), code + PKCE S256 with state (`:147-170`), 180 s timeout (`:109`). Client id constant (`app/constants.py:120`); issuer from `sync_state`, discovery from an app setting (`server_config_service.py:41, 61-68`).
- Keyring entries `oidc_access_token`, `oidc_refresh_token`, `oidc_id_token`, `oidc_token_expiry` (`:89-92`); in-memory fallback (`:103, 217-223`). Service name varies with a custom data folder (`app/config.py:30-46`).
- Refresh silent, 60 s before expiry (`:174-186`); a 400/401 signs out (`:253-258`).
- Sign-out deletes the tokens and clears `account_subject` (`:191-201`). It does not end the Keycloak session.
- Another account: `account_subject` only written (`:141, 200, 312-321`), never compared. No guard; library, active garden and queue stay.
- GUI: Settings, "Account & sync" (`app/gui/views/settings_view.py:2003`); section `:1500-1514`, `_sign_in` `:1739`, `_sign_out` `:1766`.

### C2. Desktop server configuration and first sync
- Fields: Server URL, OIDC issuer URL (`settings_view.py:1474-1481`), Garden ID free text (`:1541-1544`). No garden list.
- Validation: http/https and a host (`server_config_service.py:113-123`); issuer must answer discovery (`:125-153`). Server URL not probed (`:70-86`). Garden id saved unchecked (`settings_view.py:1804-1809`); a non-UUID counts as no garden (`app/db/sync_hooks.py:248-261`). Changing a stored server or issuer asks for confirmation (`:1630-1641`).
- First sync uploads rows with no `server_version`: locations, plan, shapes, tags, plants, events, notes, tag links (`app/services/first_sync_service.py:42-51, 223-252`). Default tags skipped (`:300`). Tasks, photos, profiles not in the list. Target: the active garden id (`settings_view.py:1852`).
- Dry run: counts per table (`:109-126`); dialog (`app/gui/wizard/first_sync_assistant_dialog.py:136-152`). One backup first (`:204-221`).
- Completed marker `sync_state.first_sync_completed_at` (`:184-186, 302-306`).
- Second run: `run()` raises `ValueError` (`:134-135`), button hidden (`settings_view.py:1834`). The marker is per device, not per account or garden.

### C3. Web
- Sign-in: full-page navigation to `/auth/login?redirect=…` (`Web/src/pages/login/LoginPage.tsx:104`); httponly session cookie checked by `GET /me` (`src/auth/session.ts:41-65`). Sign-out tries the provider's end-session (`:80-119`). Login page: one "Sign in" button and notices (`:107-146`); no "create account" or "forgot password".
- Settings read-only: name, email, garden + role, connection, last change, open conflicts, backup line, Sign out (`src/pages/settings/SettingsPage.tsx:143-182`).
- Garden picker: a `<select>` in the sidebar status block, only with more than one membership, hidden in the compact rail (`src/app/StatusBlock.tsx:43, 63-79`). Choice in localStorage (`src/api/garden.ts:17, 35-42`).
- QuickSwitcher: pages, Refresh, Add plant, "Search your plants"; not gardens (`src/app/QuickSwitcher.tsx:55-91`).
- Create garden: a name, max 120, "It can't be renamed in this version." (`CreateGardenPage.tsx:10-27`). An account with a garden is redirected away (`src/auth/ProtectedRoute.tsx:75-77`).

### C4. Server settings (`Srv/app/core/config.py`)
- OIDC names `:31-62`; `session_secret_key` `:64`; `dashboard_base_url` `:71`; `s3_public_endpoint_url` `:26`.
- No registration, admin or mail setting (whole file `:11-99`).
- No server administrator notion (searched `admin`, `is_admin`, `superuser`, `realm_access`, `roles`; hits are the admin-review routes and garden roles). No route requires owner; `GardenRole.OWNER` is used only at garden creation (`gardens.py:37`).

### C5. Server deletes
- No garden or user delete or soft delete. Garden routes: list, create, get (`Srv/app/api/routes/gardens.py:14, 28, 43`).
- `GET /gardens` does not filter `Garden.deleted_at` (`gardens.py:19-25`).
- Readers that filter: `require_garden_role` → 404 (`app/api/deps.py:41-44`), `routes/plant_profiles.py:117`, `app/sync/visibility.py:24`, `app/workers/enrichment.py:80`.
- Memberships and devices have FK `ondelete="CASCADE"` (`models/garden.py:46-49, 68-70`).
- Users created only in `/auth/callback` (`routes/auth.py:142-151`); unknown bearer subject 401 (`app/core/security.py:258-260`).

## D. Own-object groundwork

### D1. Desktop images (`PyApp/app/services/image_service.py`)
- `IMAGES_PATH` = `<app data>/images` (`app/config.py:82`), then `profiles/<id>/` or `instances/<id>/`; another owner raises (`:457-464`).
- Names `thumb_<uuid7>.jpg`, `display_<uuid7>.jpg`, `original_<uuid7><suffix>` (`:404-408`). Original copied byte for byte (`:423-424`); DB stores paths relative to app data (`:466-472`).
- Thumbnail 64 px, display max 1600 px (`app/constants.py:35-36`); both RGB JPEG: transparency lost (`:485-504`).
- Formats JPEG, PNG, WebP by extension (`:61, 474-483`). File dialog filter `plant_detail_view.py:2652`.
- Validation: only `Image.open`; no `verify()`, byte or pixel limit. `create_image` ties a picture to a profile or an instance (`:362-365`).

### D2. SVG on the desktop
- No sanitising or import (searched `svg`, `defusedxml`, `lxml`, `xml.etree`, `ElementTree`). `QSvgRenderer` only on bundled files (`app/gui/garden_plan/symbols.py:62, 75`; `app/gui/icons.py:28`).
- Placeholders `var(--role-<name>)`, regex at `symbols.py:35`, replaced as text (`:43-52`). `currentColor` replaced only for glyphs (`:72-74`).
- Lookup `PLAN_SYMBOLS_PATH/<symbol_id>.svg`, else `fallback.svg` (`:56-62`); cache clear `:175`.
- Item stretched from the viewBox to width × depth, rotated about its centre (`app/gui/garden_plan/items.py:498-512`).

### D3. SharedContracts symbols
- `SC/design/assets/plan-symbols/manifest.json`: `view_box "0 0 100 100"`, `size_unit "m"`, `categories` (trees-shrubs, stones, structures, water, furniture, utilities), `fallback`, `assets` (31). Entry: `id, label, category, default_size {width, height}, aspect_locked, retired`.
- Rules: every paint a role or `currentColor` (`SC/design/CONFIGURATION.md:76`); inline `style` naming plan roles, `stroke-width="1"`, `vector-effect="non-scaling-stroke"`, viewBox `0 0 100 100` (`SC/design/decisions/DECISION_RECORD_2026-10-14.md:455`); `ComponentContract_C-27_Drawn_shape.md:25`.
- Eleven symbol paints: `symbol_foliage, _foliage_ink, _stone, _structure, _wood, _wood_ink, _glass, _water, _water_ink, _soil, _ink` (same record `:451`). The 31 drawings use only `rect, path, circle, ellipse`, `preserveAspectRatio="none"`.
- `SC/schemas/plan_elements.schema.json`: required `id, name, category, default_width_m, default_depth_m, aspect_locked, retired`, no extra keys (`:178-187`); category closed enum (`:153-162`); id pattern (`:138-142`).
- A custom id syncs: the Server checks only the pattern and ≤ 120 characters (`Srv/app/sync/plan_validation.py:64, 305-310`); an unknown id is drawn as `fallback` (`SC/sync-contracts/entities.yaml:342-344`). Its picture would not sync.
