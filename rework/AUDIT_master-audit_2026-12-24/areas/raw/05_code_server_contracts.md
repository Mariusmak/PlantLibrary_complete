# 05 Code review: Server and SharedContracts

## Read

- **`PlantLibrary_Server`** at `6482775` (last code commit `d75c610`). Read in full: every file of `app/`; the compose files, both Caddyfiles, Dockerfile, household realm, `make_env.py`, `SETUP_GUIDE.md`, backup and restore scripts; migrations `0001`, `0003` to `0012`; the scripts `backfill_sync_log…`, `seed_android…`, `export_openapi`, `gate_openapi`; `tests/conftest.py`, `tests/test_media.py`, `tests/stack/test_media_stack.py`.
- **`PlantLibrary_SharedContracts`** at `7480e95` (contract 1.8.2). Read in full: `sync-contracts/operations.yaml`, `entities.yaml`, `schemas/{_sync_envelope,pull_response,push_request,conflict_response,plant,media}`, `scripts/validate_contracts.py`.
- **Reconciled with:** Server `STATE.md`, open checklist rows, `QUEUE.md`, `SCOPE.md`, the security triage `SV1-B06_security_review_triage.md`; Garden Planner `STATE.md` (by search); SharedContracts `STATE.md` (partly); the open lines of all suites' `QUEUE.md`; PyApp `PY1-B28` and decision `Q-C2-833`; the open-questions register (empty). The other packages were searched by keyword only, so "nothing found" means no hit in that search.
- **Run:** a scratch pytest file on in-memory SQLite against the real app (`.tmp/audit-2026-12-24/server/test_confirm.py`, `test_schema.py`). Findings confirmed that way say "**run**"; the others rest on reading. On the running dev stack only two GETs (`health/ready`, `metrics`) and `/docs`.
- **Not read, or only in part:**
  - Server: migration `0002` (indexes only), `deploy/README.md` (first 90 lines), `household/smoke.py` (header), `keycloak/realm-export.json` (a few keys), `scripts/seed_garden_plan_bound.py`, `scripts/harness`, `scripts/hygiene`; most test bodies (names and searches only).
  - SharedContracts: all `page-contracts/`, `design-tokens/`, `design/`, `generate_clients.py`, `gate_client_drift.py`, `gate_design.py`, test bodies (names only); the task, note, event, taxon, location and instance schemas by property list only; `generated/` not reviewed.
- **Not tested:** nothing concurrent was reproduced, and nothing was run on PostgreSQL, MinIO or Keycloak.

## The image question: what a client must call

**(a) A plant type's profile picture: not possible today.**
1. `GET /api/v1/plant-profiles` and `/{profile_id}` have the fields (`thumbnail`, `media[]` with `remote_url`, licence, `has_stored_file`), but nothing in `app/` ever creates a profile image. The only `PlantImage(` in `app/` or `scripts/` is the user-photo upload (`app/api/routes/media.py:69`).
2. A stored profile image could not be fetched either: the only download route answers 404 for it (`media.py:44`).
3. The synced `plant_profile` record carries no image field, and profile images are never written to the sync feed.

**(b) A user's own photo: works, in two calls, online only.**
1. The pull delivers a `plant_image` record: `sync_id`, `plant_profile_id`, `plant_instance_id`, `image_type`, `download_status`, `remote_url` (always null for uploads), `is_selected_preview`.
2. Call `GET /api/v1/gardens/{garden_id}/media/{image_id}/download-url` with the login; the answer's `download_url` is valid for 300 s.
3. `GET` that URL from the object store (dev: `http://localhost:9000`), which the device must be able to reach.

**A client holding only the synced record cannot show any image.** Android does make the call (`MediaUploadCoordinator.photoModel`). PyApp has `get_media_download_url`, but nothing in its `app/` calls it.

**Gaps:** no profile images (SV-01); no download route for them (SV-01); the desktop's pictures stay on the desktop by decision (SV-01); photos unreachable on the VPS baseline and on a real phone in dev (SV-09); `complete` believes the client (SV-10); no thumbnail or smaller size, no list per plant, no delete, no way to choose the preview (SV-11); the contract names the wrong routes and fields (SC-02). Also: the dev seed's photo is a 1x1 JPEG and the seed makes no profile image, so a correct Android build on seeded data still looks empty.

## Findings

### SV-01 No plant type can have a picture: nothing writes one, serves one or syncs one
- place: PlantLibrary_Server/app/api/routes/media.py:44 (`if image is None or image.plant_instance is None or …: raise HTTPException(404`), :69 (the only `PlantImage(` in the product); app/sync/registry.py `serialize_profile` (no image field); app/search/providers.py:43 (`thumbnail_url`, which the GBIF adapter never sets and the import drops)
- effect: the likely server-side cause of "Android shows no plant images". Every client gets an empty `thumbnail` and `media`. The desktop does fetch pictures with licences, but decision `Q-C2-833` point 4 keeps "pictures, sources and confidence values" local. That decision was taken by the orchestrator "for the operator's review", not by the operator.
- change: (1) put `Q-C2-833` points on pictures and care data to the operator; (2) store reference images on the Server (`remote_url`, licence, photographer, source; a stored copy with a small size), filled by an enrichment provider or sent by the desktop; (3) add `GET /plant-profiles/{id}/media/{image_id}/download-url` under the profile-visibility rule; (4) add the preview image to the synced profile; (5) a contract wave.
- size: L     priority: P0      confidence: high
- covered by: no row. The gap in the download route is noted in Server `Garden_Planner_V1/STATE.md` ("No row is proposed") and `SV1-B01_catalog_endpoints.md` gap 2; that nothing writes a picture is given there as the reason to wait.

### SV-02 The pull cursor can skip a change for good
- place: PlantLibrary_Server/app/api/routes/sync.py:531 (`SyncLogEntry.id > cursor`, ordered by `id`); app/db/models/sync.py:28 (serial `id`)
- effect: the serial number is given at insert, but the row becomes visible at commit. If push A takes id 100 and is still open while B commits 101, a client that pulls now stores cursor 101 and never receives 100. The record stays missing or old on that device until it changes again, with no error. Large pushes, plan batches and the enrichment worker writing at the same time make the window real.
- change: serialise log writers per garden before the first `record_change` of a transaction (`pg_advisory_xact_lock(garden_id)` or `SELECT … FOR UPDATE` on the garden row), with a PostgreSQL test of two overlapping transactions in the stack tier. The worker writes to several gardens: take the locks in id order.
- size: M     priority: P0      confidence: high (by reading; a two-connection PostgreSQL test would confirm it)
- covered by: nothing found

### SV-03 The Server holds almost no plant facts, and enrichment adds none
- place: PlantLibrary_Server/app/workers/enrichment.py:73-77 (sets only `last_enriched_at`); app/api/routes/plant_profiles.py:418 (`data_confidence=candidate.confidence or DataConfidence.LOW`); app/api/schemas.py:533-546 (a manual profile takes names only)
- effect: an imported or hand-made profile has names, family and ids; sun, water, soil, bloom, size and care stay `unknown` or empty on phone and web. An enrichment run reports success, stamps the profile fresh and changes no field. The profile can read "high confidence", which is the confidence of the *name match*. The desktop's care data stays there (`Q-C2-833`). No route edits a profile's fields.
- change: decide with SV-01 where care facts come from (the desktop's data through a contract change, option (b) of `Q-C2-833`, or a Server provider). Until then, do not show name-match confidence as data confidence, and let the job's result say "no new facts".
- size: L     priority: P1      confidence: high
- covered by: the desktop's link by name is `PY1-B28` (names only); applying provider values is noted as post-V1 in the worker's docstring; no row

### SV-04 A push operation answered "rejected" can still change the record
- place: PlantLibrary_Server/app/sync/registry.py:498 (`task.status = …` before `completed_at` is parsed at :502), :567 (`note.body = …` before `note_date` at :571); app/api/routes/sync.py:445-458 (the except branch returns without undoing), :519 (`db.commit()`)
- effect: **run**: a task update with `status: done` and a bad `completed_at` answered `rejected`, version 1; the task was then `done`, still version 1, and the feed still said `open`. The same happened to a note's text. The Server and every client then disagree with no version difference to reveal it.
- change: parse everything first and assign last, as `apply_instance_update` does; and run each operation in a savepoint (SV-05), which also covers the generic field loop.
- size: S     priority: P1      confidence: high
- covered by: nothing found

### SV-05 One bad operation makes the whole push fail with 500, on every retry
- place: PlantLibrary_Server/app/api/routes/sync.py:496-520 (one transaction, no savepoint); app/sync/registry.py:433-435 (`quantity`, `custom_name`, `personal_notes`, `is_favorite` are taken unchecked)
- effect: **run**: a push of one good location and one plant update with `quantity: null`, `is_favorite: null` or `is_favorite: "yes"` answered 500 and the good location was lost too. A client that keeps its batch and resends it is stuck behind that one change. `quantity: "abc"` and `-3` were accepted on SQLite; PostgreSQL should refuse the text with the same 500. Which shipped client sends such a value was not established.
- change: `with db.begin_nested()` around `_apply_operation`, turning `IntegrityError`/`DataError`/`StatementError` into `rejected` with a reason; validate the four fields (integer ≥ 1, boolean, text length). This also covers two devices creating the garden's plan at the same moment.
- size: M     priority: P1      confidence: high
- covered by: nothing found (Android `AN-V1-SYNC-09` context names whole-batch 4xx as open; not this cause)

### SV-06 Two writers with the same base version both succeed
- place: PlantLibrary_Server/app/api/routes/sync.py:392 (`if entity.server_version != op.base_server_version`), :460 (`entity.server_version += 1`); the same read-check-write in the REST PATCH and DELETE routes and in `resolve_conflict`
- effect: no row lock and no `version_id_col` exist anywhere in `app/`. Two overlapping requests both read version 5, both pass and both write version 6; the earlier one is overwritten without a conflict, and the feed holds two different version 6 entries.
- change: SQLAlchemy `version_id_col` on `SyncMixin.server_version` (with a mapped `StaleDataError` → conflict), or `with_for_update()` on the entity read. The per-garden lock of SV-02 fixes this too if it is taken before the read; plan the two together.
- size: M     priority: P1      confidence: high (by reading)
- covered by: nothing found

### SV-07 Deleting a plant leaves its tasks, notes, events and photos alive
- place: PlantLibrary_Server/app/api/routes/plants.py:381-392 (only the plant is marked); app/api/routes/tasks.py:99-107 and dashboard_support.py:111-119 (no filter on a deleted plant)
- effect: **run**: after the delete, `GET …/tasks` still listed the plant's task, and `statistics/summary` said 0 plants and 1 overdue task. The web counts ghosts for good, and other devices get no tombstone for the children. Deleting a location likewise leaves child locations pointing at the deleted parent (**run**).
- change: a `delete_dependents` for `plant_instance` that tombstones its tasks, notes, events, images and tag links, used by REST and push alike; for a location, clear the children's parent and handle its tasks. A one-time cleanup of existing orphans. Contract note: clients then receive the tombstones.
- size: M     priority: P1      confidence: high
- covered by: nothing found

### SV-08 A second household member cannot be added to a garden, and cannot start on phone or desktop
- place: PlantLibrary_Server/app/api/routes/gardens.py:31 (the only `GardenMembership(` in `app/`, for the creator); app/core/security.py:199-201 (`"Unknown OIDC subject"` → 401); app/api/routes/auth.py:148 (users are created only by the web sign-in)
- effect: `deploy/SETUP_GUIDE.md:104` promises that a member "is added to a garden from the app"; no route does it. A member who first signs in on Android or the desktop gets 401 until they have signed in once on the web. Sharing a garden, and with it the editor and viewer roles, is unreachable.
- change: member routes for owners (list, add by e-mail, change role, remove) and creation of the user on the first valid bearer token. Until then correct the setup guide.
- size: M     priority: P1      confidence: high
- covered by: nothing found (`SV1-B09_object-store.md:46` notes that a bearer token creates no user)

### SV-09 The VPS baseline cannot serve photos and probably cannot validate a Keycloak login
- place: PlantLibrary_Server/deploy/docker-compose.prod.yml:78 (`S3_ENDPOINT_URL: http://minio:9000`; no `S3_PUBLIC_ENDPOINT_URL`, no bucket or migrate service, no `OIDC_JWKS_URL`); deploy/Caddyfile (no route to MinIO); app/core/security.py:40 (falls back to `{issuer}/.well-known/jwks.json`, which is not Keycloak's address)
- effect: photo URLs are signed for a name only the containers know, so no client can upload or show a photo there. Without a hand-set key address the token check fails with 401. The household install sets all of it correctly.
- change: retire `docker-compose.prod.yml` in favour of the household install, or bring it to the same settings; derive the key address from the issuer's `openid-configuration`.
- size: S     priority: P1      confidence: high for photos, medium for login (not run)
- covered by: nothing found

### SV-10 "Upload complete" is believed without looking
- place: PlantLibrary_Server/app/api/routes/media.py:102-104 (`image.download_status = ImageDownloadStatus.DOWNLOADED`)
- effect: **run**: `complete` with no upload answered 200 and `downloaded`; every other device then shows a broken photo that will not heal. The signed upload has no size limit. A second upload to a still valid URL replaces the picture unseen.
- change: `head_object` in `complete`; 409 when the object is missing; take size from the store and refuse above a limit. The open list of allowed types is F5 (`Q-C2-763`, deferred): do both in one change.
- size: S     priority: P1      confidence: high
- covered by: type allowlist deferred as F5, register entry by `SY1-SEC-01` (`SY1-B07`); the rest: nothing found

### SV-13 A plant added by push brings no species record with it
- place: PlantLibrary_Server/app/api/routes/sync.py:219 (`_ensure_profile_synced_to_garden` only) against app/api/routes/plants.py, which also calls `_ensure_taxon_synced_to_garden`
- effect: **run**: for a profile's first use in a garden the push fed `plant_profile, plant_instance`, the REST route `taxon, plant_profile, plant_instance`. The profile names a `taxon_id` the garden's clients never receive. PyApp's batch file says a new profile "waits" when its reference does not resolve, so the plant may not appear on the desktop at all.
- change: one shared function that logs taxon and profile, used by both; also in `backfill_sync_log_for_existing_rows.py`.
- size: S     priority: P1      confidence: high for the feed, medium for the effect on clients
- covered by: the duplicate function is listed in Server `STATE.md` ("Findings without a row") as tidiness; that the copies differ is new. Worth doing before `PY1-B28`.

### SV-21 The default tests never meet PostgreSQL, and no test covers two writers
- place: PlantLibrary_Server/tests/conftest.py (`create_engine("sqlite://"`, one shared session for test and app)
- effect: type, length and constraint errors (SV-05, SV-12) and all races (SV-02, SV-06) are invisible to the gate. A shared session also hides missing commits.
- change: a PostgreSQL leg for `test_sync*`, `test_crud` and `test_garden_plan` (CI already runs a PostgreSQL service), one session per request, and a small two-connection test module.
- size: M     priority: P1      confidence: high
- covered by: nothing found

### SC-01 The entity schemas do not describe what the Server sends, and no check notices
- place: PlantLibrary_SharedContracts/schemas/_sync_envelope.schema.json (`"required": ["sync_id", "server_version", "created_at", "updated_at"]`), schemas/plant.schema.json; scripts/validate_contracts.py (checks only the hand-written `api-examples/`)
- effect: **run**: seven real pull payload types (taxon, profile, plant, location, task, note, image) were checked against their schemas and all seven failed: the envelope fields are not in the payload, null is sent where only text is allowed, and `plant.schema.json` wants `display_name` and `profile_version` at the top while the Server nests the name and has no version. By the project's rule "the contract wins", all of these are defects of one side.
- change: decide per field (mostly: correct the schemas), then add a Server test that validates every pull payload against the pinned schemas.
- size: M     priority: P1      confidence: high
- covered by: nothing found

### SC-02 The media contract names routes and fields that do not exist
- place: PlantLibrary_SharedContracts/sync-contracts/operations.yaml:280 (`POST /api/v1/media/upload-intent`; the real one is under `/api/v1/gardens/{garden_id}/media/`); entities.yaml:457-470 and :473 (`Sync_Media_Flow.md`, not in `sync-contracts/`)
- effect: a client built from the contract calls wrong addresses and expects `attribution`, `license`, `width`, `height`, `is_broken`, `is_verified`, none of which is served. The served `image_type` and `download_status` are missing. The example shows a `remote_url`, which for a user photo is always null, and never says that a second call is needed. `plant_image` is `full` for all clients yet refused by push, and is in neither the accepted nor the rejected list.
- change: correct the routes, list the served fields, move the others to `fields_not_exposed`, state the two-call rule for photos, add `plant_image` to the rejected list. Do it with SV-01's wave.
- size: S     priority: P1      confidence: high
- covered by: nothing found

### SV-11 Photos have one size, no list, no delete and no chosen preview
- place: PlantLibrary_Server/app/api/routes/media.py (three routes only: intent, complete, download-url); app/storage/object_storage.py:18-31 (a new client per signature)
- effect: a plant list on the phone loads full camera pictures, each after its own API call, again after each URL expiry. A user cannot remove a photo from the Server or choose which one stands for the plant. Abandoned uploads stay in the store.
- change: a thumbnail made by the worker on `complete`; `size=thumb|full` on the download route, and a batch route for several ids; `DELETE` and `PATCH is_selected_preview`; a cleanup of queued uploads older than a day.
- size: L     priority: P2      confidence: high
- covered by: "image processing stays post-V1" (`Garden_Planner_V1/STATE.md`); delete and preview: nothing found

### SV-12 An explicit null in a REST update answers 500
- place: PlantLibrary_Server/app/api/schemas.py (`PlantInstanceUpdate`, `CareTaskUpdate:234`: nullable types over NOT NULL columns)
- effect: **run**: `PATCH` of a plant with `quantity`, `is_favorite` or `current_status` null gave 500; `quantity: 0` was accepted. By reading, task `title`, `priority`, `status` and note `body` have the same gap, and a garden name over the column's length fails on PostgreSQL.
- change: refuse null for these fields as `LocationUpdate.name` already does (422), `quantity` ≥ 1, and a length on `GardenCreate.name`.
- size: S     priority: P2      confidence: high
- covered by: nothing found

### SV-14 `keep_mine` writes back every field of the old copy
- place: PlantLibrary_Server/app/api/routes/sync.py:637-645 (`resolved_payload = … conflict.client_payload`, applied whole)
- effect: a client may send a full snapshot; choosing "keep mine" for a changed name then also returns the plant's status, location and notes to the client's old values. The conflict stores no list of what the client changed.
- change: store `changed_fields` on `SyncConflict` and apply only those; without a list, keep today's behaviour.
- size: S     priority: P2      confidence: medium (depends on which client sends snapshots; check PyApp's push)
- covered by: nothing found

### SV-15 A Keycloak outage looks like a bad login
- place: PlantLibrary_Server/app/core/security.py:197 (`except jwt.PyJWTError` → 401; PyJWT's connection error is a subclass)
- effect: when the Server cannot fetch the signing keys, valid clients are told their token is invalid and may sign the user out.
- change: catch `PyJWKClientConnectionError` first and answer 503.
- size: S     priority: P2      confidence: medium (by reading)
- covered by: nothing found

### SV-16 Pull and push have no limits
- place: PlantLibrary_Server/app/api/routes/sync.py:525-526 (`cursor: int = 0, limit: int = 200`); app/api/schemas_sync.py:30 (`operations` without a maximum); app/db/models/sync.py:26-30
- effect: `limit=0` never advances (**run**), a very large one loads the whole history, a negative one should fail on PostgreSQL. A new device replays every change ever made. List routes for tasks, events and notes return everything.
- change: `Query(ge=1, le=1000)` and a maximum batch size now; an index on `(garden_id, id)`; later a first-sync snapshot. `SCOPE.md`'s rule on share rows binds any pruning of the log.
- size: S for the limits, L for the snapshot     priority: P2      confidence: high
- covered by: nothing found

### SV-17 Metrics are public, although the proxy file says they are not
- place: PlantLibrary_Server/deploy/Caddyfile:8 ("intentionally not exposed publicly here") and :16-22 (the blocking rule is commented out); app/api/routes/health.py:64
- effect: anyone can read `/api/v1/metrics` on a public install.
- change: `respond /api/v1/metrics 403` as the default in both Caddyfiles.
- size: S     priority: P2      confidence: high
- covered by: nothing found

### SV-18 The Server starts in production with the built-in development secrets
- place: PlantLibrary_Server/app/core/config.py:14, :23, :58 (`database_url`, `s3_secret_key`, `session_secret_key` have defaults)
- effect: outside the two compose files, which demand the values, a missing variable leaves a publicly known session key, with which anyone can sign themselves in as any user.
- change: a settings validator that refuses the defaults when `environment == "production"`. Also bind the dev compose ports (5432, 6379, 9000, 9001, 8080) to `127.0.0.1`.
- size: S     priority: P2      confidence: high
- covered by: nothing found

### SV-19 "Today" and "overdue" follow the container's clock
- place: PlantLibrary_Server/app/api/routes/tasks.py:110, dashboard_support.py:124 (`date.today()`)
- effect: in a UTC container a German user's tasks turn due or overdue one to two hours late after midnight, and web and phone disagree.
- change: a time zone per garden, or a `today` parameter sent by the client.
- size: S     priority: P2      confidence: medium (the container's time zone was not checked)
- covered by: nothing found

### SV-20 A task finished on the web gets no completion date
- place: PlantLibrary_Server/app/api/schemas.py:234-251 (`CareTaskUpdate`, `CareTaskOut` without `completed_at`, `snoozed_until`, `server_version`)
- effect: history and statistics differ by the device used, and the web cannot see a snooze or detect a conflict.
- change: add the three fields to the read model; set `completed_at` when the status becomes done.
- size: S     priority: P2      confidence: high
- covered by: `server_version` and `If-Match` by `GP-DEC-12` ("when a row next touches them"); the dates: nothing found

### SC-03 Smaller contract statements that are not true
- place: PlantLibrary_SharedContracts/schemas/push_request.schema.json (`client_id` required; the Server has no such field); sync-contracts/operations.yaml:179 ("until the server signals no further changes": there is no signal), :206 (`keep_mine` as a new push: the Server applies it itself), :220 ("Every REST read model carries … `server_version`"); entities.yaml (`user_profile`, `garden`, `garden_membership` marked as synced; nothing logs them)
- effect: every new client author has to find the truth in the Server's code.
- change: correct the text in one documentation pass; add `has_more` to the pull answer.
- size: S     priority: P2      confidence: high
- covered by: `server_version` by `GP-DEC-12`; the rest: nothing found

### SC-04 The live API reports contract 1.1.0
- place: PlantLibrary_Server/app/core/config.py:10 (`contract_version`); SharedContracts is at 1.8.2
- effect: no client or operator can tell which contract a running Server speaks. Apart from this line the two OpenAPI files are identical (compared).
- change: set it from the pinned contract version, with the pinning test.
- size: S     priority: P2      confidence: high
- covered by: Server `STATE.md`, "Findings without a row" ("the next contract adoption here owns it")

### SV-22 Upkeep, one batch when somebody is there anyway
- place: PlantLibrary_Server/deploy/Dockerfile (runs as root, unpinned dependencies); app/db/models (`plant_note.plant_instance_id` and `plant_profile.taxon_id` have no index); app/api/routes/plans.py, plant_profiles.py, enrichment_jobs.py (import private helpers of sibling routes); app/api/routes/auth.py:119 (`async` route with blocking calls)
- effect: builds are not repeatable; note lists and profile lookups scan whole tables as data grows; a slow Keycloak answer during sign-in blocks other requests.
- change: a lock file and a non-root user; two indexes; shared helpers into `app/services/`; make the callback a plain `def`.
- size: M     priority: P3      confidence: high
- covered by: nothing found

## Security: checked and found in order

By reading: every router except health, metrics and auth depends on the login or a garden role; reads and writes are scoped to the garden; storage keys are built by the Server; no SQL from strings; the provider address is fixed and its ids must be digits (no SSRF seen). There is no CORS setting, which is right for the same-origin web, and no rate limit in the app; Keycloak's brute-force protection is on in the household realm. The dev realm accepts password logins and wildcard redirects: never use it for an install. F5 and C1 of the security review are settled.

## Routes and tests

- 64 operations. A text search of `tests/` found **no operation that no test names**. This shows naming, not depth. Three were not matched as literal calls but are named in their own test modules (`from-candidate`, the two enrichment-job reads).
- The live tier (`tests/stack`) names health, auth, `me`, gardens, plants, plant profiles, enrichment jobs, media, and sync push, pull and conflicts. **Named in no live test:** locations, tasks, events, notes, tags and tag links, plans and the plan batch, statistics, admin review, external search, providers status, conflict resolution.
- `tests/test_media.py` never contacts an object store; only `tests/stack/test_media_stack.py` does the real round trip, and the default gate does not run it.

## Quick wins

| Finding | Files | Change | Done when |
|---|---|---|---|
| SV-04 | `app/sync/registry.py`, `tests/test_sync.py` | parse before assigning in the task and note updates | a rejected update leaves the record as it was |
| SV-13 | `app/api/routes/sync.py`, `plants.py` | one shared "share profile and taxon" function | a pushed first plant feeds taxon, profile, plant in that order |
| SV-09 | `deploy/docker-compose.prod.yml` or its removal | the household's photo and key settings, or retire the file | the smoke script's sign-in and media legs pass, or the file is gone |
| SV-10 | `app/api/routes/media.py`, `app/storage/object_storage.py` | check the object on `complete` | `complete` without an upload answers 409 (stack tier) |
| SC-02 | `operations.yaml`, `entities.yaml`, `media.schema.json`, its example | true routes, fields and the two-call rule | the names match the OpenAPI file, checked by a test |

## Notes for the lead

- **Pictures and care facts are first a decision, not a bug.** `Q-C2-833` keeps the desktop's pictures and care data on the desktop, and `PY1-B28` (in the queue, `todo`) builds exactly that. If the operator wants a phone that shows plants properly, ask before `PY1-B28` runs. Its links by scientific name are needed either way.
- **One "sync write path" batch** can take SV-02, SV-04, SV-05, SV-06 and SV-13, with the PostgreSQL tests of SV-21. They touch the same few functions. It fits before `SY1-B04`, the cross-platform smoke, which would otherwise accept a sync with these holes.
- The Server's package has no open work except a blocked row, so nothing in the plan would find these.
- For the Android and PyApp reviewers: does any client send null or full snapshots in a push (SV-05, SV-14)? What does each do with a profile whose taxon never comes (SV-13)?
- The seed needs a real photo and a profile picture, or nobody will see on the emulator whether images work.
- Scratch left under `.tmp/audit-2026-12-24/server/` (two test files, git-ignored).
