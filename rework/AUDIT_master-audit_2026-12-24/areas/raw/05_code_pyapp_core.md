# 05 PyApp core (non-GUI code)

## Read

Commit reviewed: PlantLibrary_PyApp `fea9084` (superproject `eea2994`), taken with `git archive` into scratch, so the running session's uncommitted PY1-B28 work is not in it. All paths are relative to `PlantLibrary_PyApp/`; line numbers are those of `fea9084`.

- **Read whole:** `app/services/` (39 files), `app/db/` (models, repositories, `sync_hooks.py`, `triggers.py`, `fts.py`, `seed.py`, `enums.py`, migrations 0001-0017), `app/providers/`, `app/dto/`, `app/plant_search/`, `app/main.py`, `app/config.py`, `app/constants.py`, `app/logging_config.py`, `main.py`, `app/gui/workers/`.
- **`backend/`:** config, main, db, models, images, sync, worker broker and actor read; migration `b0002` in part; `b0001` and the three spikes by name only.
- **Server (read only for the image question):** `app/api/routes/media.py`, `app/api/routes/plant_profiles.py`, `app/sync/registry.py`, in part.
- **Not read:** `app/gui/` outside `workers/` (only callers, by grep). `tests/` was surveyed by grep (fakes, which module or class a test names), not read file by file: the "no test" statements mean "no test names it", not measured coverage.
- **Run (throwaway data in `.tmp/audit-2026-12-24/pyapp-core/`):** 9 small scripts, plus a few anonymous GET requests to the public provider APIs. No suite, no gate. "Confirmed by running" below refers to these.

Recorded faults, state at HEAD:
- **Qt teardown "no such table" and workers outliving windows:** repaired by PY1-B29 (`WorkerThread` base class, window teardown in tests).
- **Health-check thread crash during garbage collection (`app/main.py:47`):** repaired by PY1-B27 for the recorded case: the housekeeping thread now starts after `window.show()`; its record says 0 faults in 40 starts.
- **What remains of the pattern:** Python's garbage collector can still run on any non-GUI thread (housekeeping thread, `ThreadPoolExecutor`, `QRunnable`, `QThread`) and destroy Qt objects there. I did not reproduce a crash.

## Findings

### PY-01 Parallel image downloads overwrite each other: wrong picture under another author's name and licence
- place: `app/services/image_service.py:323-329` `return f"{prefix}_{max(existing, default=0) + 1:03d}"`; called at `:235` before the files are written; `app/gui/workers/image_download_worker.py` runs up to 3 downloads at once
- effect: two or three downloads pick the same number. Several `plant_image` rows then point to one file, so a picture is shown with a wrong author and licence, and deleting one image deletes the other's file. Confirmed by running: 3 concurrent stores collided in 10 of 10 profiles.
- change: name files by a UUID (or the image's `sync_id`). Add a one-time check that lists rows sharing a path, so that they can be downloaded again.
- size: S      priority: P0      confidence: high
- covered by: nothing found

### PY-02 The pull moves its cursor past changes it could not apply
- place: `app/services/sync_service.py:1379-1403` `"Pulled change for %s %s failed to apply; skipping."` … `state.last_pull_cursor = str(next_cursor)`
- effect: a change that raises, or whose parent is not there yet, is dropped for good with only a log line, and the user sees a successful sync. The record stays missing or old until the Server changes it again. Confirmed by running: one invalid and one unresolved change were dropped and the cursor moved on.
- change: keep every unapplied change in a local table (type, id, payload, reason), retry it at the start of each pull, and show the count in the sync summary. Also retry when the missing parent arrives in a later batch.
- size: M      priority: P0      confidence: high
- covered by: nothing found (PY-V1-SYNC-11 to -13 change what is applied, not this)

### PY-03 A backup taken while the app writes can be unrestorable; a restore is not atomic
- place: `app/services/backup_service.py:42-47` (manifest hash first, then `archive.write(self._database_path, …)` of the live file); `:77-82` `shutil.copy2(…)`, `shutil.rmtree(self._images_path)`, `shutil.copytree(…)`
- effect:
  - The hash and the copy are two reads of a changing file. Confirmed by running, intermittent: one of three runs under concurrent writes gave a backup that restore refuses with "Database checksum does not match the backup manifest."
  - The ZIP is written under its final name, so an interrupted run leaves a file that looks like a backup.
  - During restore, a full disk or a locked file after `rmtree` leaves the new database without images. Old `-wal`/`-shm` files are not removed, and other threads can still hold connections (both by reading).
- change:
  - Backup: copy with SQLite's backup API to a temp file, hash and zip that copy, verify the ZIP, then `os.replace` to the final name.
  - Restore: extract beside the target, stop workers and sync, remove `-wal`/`-shm`, swap directories by rename, keep the old ones until migrations succeed.
- size: M      priority: P0      confidence: high (backup), medium (restore)
- covered by: nothing found

### PY-04 The desktop sends no image to the Server, and the Server has no way to receive a profile image
- place: `app/services/server_api_client.py:138,159,186` (`request_media_upload`, `complete_media_upload`, `get_media_download_url`: called only by a test); `app/db/sync_hooks.py:59,91-95` (queues `plant_image` metadata); Server `app/api/routes/media.py:52-91` (upload intent takes only `plant_instance_id`)
- effect: this is the desktop half of "Android shows no plant images".
  - **Sent today:** for each image, one outbox row with the metadata columns (`remote_url`, author, licence, caption …) without the three local paths. The Server rejects a pushed `plant_image`, so nothing arrives. No image bytes are ever sent, neither profile images nor user photos.
  - **Server side:** its only writer of images creates garden-plant photos. `GET /plant-profiles` offers `remote_url`, `photographer`, `license_name`, `license_url`, `source_name`, but nothing fills them. A stored profile image also has no download path (recorded in the Server's `Garden_Planner_V1/STATE.md:140-145`, no row).
- change, in this order:
  1. Server and SharedContracts: a route that attaches a reference image to a profile, with source page, author, author link, licence id, licence link, attribution and an optional file; plus a download path for it.
  2. Desktop: an upload queue for selected profile images and for user photos, using the three client methods that already exist.
  3. Android and Dashboard: show the image with its attribution.
- size: L      priority: P1      confidence: high
- covered by: nothing found in the PyApp, Server or Android packages

### PY-05 Provider API keys are written to the log file
- place: `app/logging_config.py:201,222` (root and file handler at DEBUG, no level for `urllib3`); `app/providers/base_provider.py:424-431` (URL redacted, but the raw `exc` is logged beside it)
- effect: Trefle (`token=`) and Perenual (`key=`) keys land in `plant_library.log`, which users attach to bug reports. Confirmed by running with a dummy key: once per successful call (urllib3) and once per failed attempt (`exc`). Today the file handler is detached after the startup migrations, which hides this; **the open row PY-V1-OPS-01 will switch the leak on when it repairs the log.**
- change: set `urllib3` to WARNING, log only the exception type (or a redacted text), and add a redaction filter on both handlers.
- size: S      priority: P1      confidence: high
- covered by: nothing found; do it with or before PY-V1-OPS-01

### PY-06 The image licence check accepts forbidden licences and refuses free ones
- place: `app/providers/normalizers.py:155-160` `return any(allowed in normalized for allowed in OPEN_LICENSES)`; `app/providers/perenual_provider.py:206-208` `license_name=image.get("license")`, `attribution_text=image.get("license_name")`
- effect (confirmed by running):
  - Accepted: "CC BY-ND 4.0", "CC BY-NC-ND 4.0", "Copyright, not public domain".
  - Refused: every Creative Commons URL. GBIF sends licences as URLs: 0 of 31 real pictures of *Lavandula angustifolia* were usable, so GBIF never supplies an image.
  - Perenual sends a number as `license`; the check raises `AttributeError`. The licence name is stored as attribution text.
  - `is_licensed_commercial` is false for common names such as "CC BY-SA 4.0", because it compares exact strings (`image_service.py:29-32`).
- change: one parser from name, URL or provider number to a fixed licence id plus version, with an explicit list of allowed ids (ND and unknown refused); use it in all four image providers, `ImageService` and `confidence_service`.
- size: S      priority: P1      confidence: high
- covered by: nothing found

### PY-07 Care data of another species: the first search hit is taken without comparing names
- place: `app/providers/trefle_provider.py:170-174` `query = common_name.strip() if common_name …` / `return matches[0]`; the same in `openfarm_provider.py:237` and `perenual_provider.py:216`; `usda_plants_provider.py:250` (`LIKE` prefix match)
- effect: the profile silently gets sun, water, height or toxicity of a different plant, marked with a source. Confirmed by running with a stubbed response: for *Salvia officinalis* / "Sage" the first hit *Phlomis fruticosa* was accepted.
- change: search by scientific name first; accept a hit only if genus and species match the profile's accepted name or a known synonym; otherwise report "not found".
- size: S      priority: P1      confidence: high
- covered by: nothing found

### PY-08 Several providers are dead or read fields that do not exist
- place: `app/providers/openfarm_provider.py`; `app/providers/wikidata_provider.py:19-49`; `app/providers/trefle_provider.py:70-72`; `app/providers/usda_plants_provider.py:196`
- effect:
  - **OpenFarm** (enabled by default, the only source of companion plants): the host now redirects to a GitHub page; the app reports "not found" for every plant.
  - **Wikidata:** seven property ids are wrong. P1420 is "taxon synonym" but is read as "uses", so a synonym can set `is_medicinal` (confirmed by running). P1772 is the USDA id but is stored as the World Flora Online id. P2911, P4032, P1505 and P3648 are not hardiness, toxicity, allergen or invasive status.
  - **Trefle:** its documentation nests the values under `main_species`; the code reads the top level, so months and pH stay empty (confirmed with a payload in the documented shape, no key for a live call).
  - **USDA:** the CSV address timed out twice from this machine (low confidence that it is dead). If it works, a "slight" or "moderate" toxicity raises `LookupError` and the whole USDA result is lost (confirmed by running, `:503-505`).
  - Tests stay green because their fixtures invent the payload shapes.
- change: remove OpenFarm; correct or drop the Wikidata ids; read `main_species`; map USDA toxicity to the enum. Replace invented fixtures with recorded real responses, and add a small live contract check to the nightly run.
- size: M      priority: P1      confidence: high (OpenFarm, Wikidata), medium (Trefle), low (USDA address)
- covered by: nothing found

### PY-09 The best taxon match is replaced by the weakest source's record
- place: `app/services/enrichment_service.py:1423-1430` `match_lookup = {(item.canonical_name or item.scientific_name)…: item for item in deduped}`
- effect: when several sources return the same name, the last one wins. Confirmed by running: World Flora Online 1.0, GBIF 0.98 and Wikidata 0.45 gave the Wikidata record, without family, shown with confidence 1.0. The taxon is saved without the ids that later lookups need.
- change: keep the most confident record per name and merge ids and family from the others.
- size: S      priority: P1      confidence: high
- covered by: nothing found

### PY-10 Library search fails on ordinary input and finds nothing while typing
- place: `app/db/repositories/search_repo.py:511-524` `WHERE plant_search_index MATCH :query` with the raw text
- effect: confirmed by running: `Lavender 'Hidcote'`, `rose-`, `l.`, `50%`, `lavender (blue)` raise an SQLite syntax error (`PlantListQueryWorker` reports it as a failed load), and `lav` finds no lavender.
- change: split into words, quote each, add `*` to the last; test cultivar names, hyphens, umlauts and empty input.
- size: S      priority: P1      confidence: high
- covered by: nothing found

### PY-11 One pull cursor for all gardens
- place: `app/services/sync_service.py:258-262` (`set_active_garden_sync_id` leaves `last_pull_cursor` unchanged), read at `:1341`
- effect: after a switch of gardens the pull starts at the other garden's position, so older changes of the new garden can be skipped without a message.
- change: store the cursor per garden; on migration, start gardens other than the active one at 0.
- size: M      priority: P1      confidence: medium (by reading; a two-garden pull test would confirm it)
- covered by: no row. Proposed in `journal/2026-12-23_py1-b26.md:34-35`; PY-V1-DV-14 only records it. Give it a row together with PY-02.

### PY-12 Upgraded libraries lost four database triggers
- place: `app/db/migrations/versions/0009_sync_metadata.py:76` (`recreate="always"` drops a table's triggers); `app/db/repositories/image_repo.py:112-120` (relies on the trigger to unset the old preview)
- effect: a library created before 0009 keeps only one of five triggers. Two images can be "the" preview, and the plant list then shows one plant twice; `updated_at` is no longer maintained by the database. Confirmed by running: 2 rows for 1 plant. A freshly created library keeps all five (checked), which is why tests do not see it.
- change: a migration that removes duplicate previews and recreates `TRIGGER_DDL`; unset the siblings in `set_selected_preview` itself; a test that compares the triggers after a full upgrade.
- size: S      priority: P1      confidence: high
- covered by: nothing found

### PY-13 CSV import: a failing row leaves half a plant, and the next import skips it
- place: `app/services/import_service.py:63-121` (`create_taxon`, `create_profile`, `create_instance` are separate transactions; `if self._profile_exists(display_name): … skipped`)
- effect: a bad date or quantity leaves taxon and profile without the plant, and the corrected file is then skipped. A second plant of a species already in the library is always skipped. A file saved by Excel as "CSV UTF-8" loses its first column name (`utf-8` instead of `utf-8-sig`). The search index is rebuilt completely for each row.
- change: validate the row first, write it in one transaction, reuse an existing profile and still add the plant, read with `utf-8-sig`, rebuild the index once. Extend the only test (`tests/test_phase4_services.py:321`) with these cases.
- size: M      priority: P1      confidence: high (by reading)
- covered by: nothing found

### PY-14 No backup before a schema migration, no clear message for a newer library
- place: `app/main.py:114` `run_migrations()`; `app/db/migration_runner.py:24-26`
- effect: a migration that fails half-way changes the user's only copy; several rebuild whole tables. A library written by a newer version ends in an Alembic traceback. There is no scheduled backup either (Settings shows that switch as unavailable, which is honest).
- change: when the revision is not the head, first write a backup (with PY-03's method) and name it in the error message; check for an unknown revision and stop with one clear sentence.
- size: S      priority: P1      confidence: high (by reading)
- covered by: nothing found

### PY-15 A failed lookup is stored as "no data" for 60 days
- place: `app/providers/wikidata_provider.py:326-329` `except Exception: binding = None`; `app/providers/inaturalist_provider.py:231-233,261-263`; `app/constants.py:38` `API_CACHE_DAYS = 60`; also `app/services/name_resolution_service.py` (24 h)
- effect: one network error at the wrong moment, and the plant gets no Wikidata facts or iNaturalist images for two months; the job shows the provider as "no new data".
- change: let the error pass to the service, which already records failures without caching them; cache true "not found" answers for days, not months.
- size: S      priority: P1      confidence: high (by reading)
- covered by: nothing found

### PY-16 An edit made while a push answer is processed is never sent
- place: `app/services/sync_service.py:895-925` (rows loaded and compared, then `_apply_accepted` at `:1190` sets `SENT`)
- effect: the check for "a local write reached this record while the call ran" covers the network call, not the moment between loading the rows and the commit. An edit in that window stays local while the record looks synced. The window is milliseconds; confirmed only by injecting a write there.
- change: start the transaction with a write lock (`BEGIN IMMEDIATE`) before loading, or set `SENT` with an `UPDATE … WHERE status = 'in_flight' AND payload_json = :sent` and treat 0 rows as superseded.
- size: S      priority: P2      confidence: high
- covered by: nothing found

### PY-17 Refreshing a profile brings old data back, and a provider conflicts with itself
- place: `app/services/enrichment_service.py:1150` (60-day cache, while a profile is stale after 30 days); `app/services/plant_creation_service.py:1259-1261` (a new value wins only with better priority or higher confidence); `app/db/repositories/source_repo.py:118-131`
- effect: "refresh" on a stale profile mostly answers from the cache. When a provider does change its answer, the old value stays and the two appear as a conflict of the provider with itself (confirmed by running).
- change: bypass the cache on an explicit refresh, as `run_single_provider` already does; compare only the newest record per provider, both when choosing the winner and when listing conflicts.
- size: M      priority: P2      confidence: high
- covered by: nothing found

### PY-18 Text guesses produce wrong plant facts
- place: `app/providers/normalizers.py:226-236`; `app/providers/wikipedia_provider.py:257-266`; PFAF, Perenual, USDA providers
- effect:
  - "non-toxic" gives `is_edible = False` (confirmed by running).
  - Any toxicity section on Wikipedia gives "toxic", and "naturalized" gives "invasive".
  - A PFAF rating of 1-2 gives "not edible"; a USDA "noxious: No" gives "not invasive".
  - The Wikipedia pest list becomes one entry holding the whole section (confirmed by running).
  - Edibility and toxicity are safety facts.
- change: never derive a negative or a safety fact from a keyword. Store the sentence as a note, set the field only from structured sources, and mark guessed values as "unconfirmed" in the profile.
- size: M      priority: P1      confidence: high
- covered by: nothing found

### PY-19 Quality display: "unknown" counts as known, one confirmed field verifies the whole profile
- place: `app/services/confidence_service.py:184-208` (`is not None`; the columns default to `unknown`), `:343` `accepted_certainty=1.0`, `:371`; `app/services/plant_creation_service.py:964,988` `profile.data_confidence = DataConfidence.VERIFIED_BY_USER`
- effect: a nearly empty profile looks complete for sun, water and pH, so it never appears in "missing data"; correcting one field labels all others as verified. Users trust data that nobody checked.
- change: treat `unknown` as missing; derive the profile level from its fields; keep "verified" per field (`profile_source.is_user_confirmed` exists already).
- size: S      priority: P2      confidence: high
- covered by: nothing found

### PY-20 No plausibility check on numbers; ranges are averaged again and again
- place: `app/services/plant_creation_service.py:1144` (`_merge_numeric_range`); `app/db/repositories/profile_repo.py:545-552` (`unique_months[0]`, `[-1]`)
- effect: a wrong height, pH or temperature is stored as it comes; repeated merges drift; a plant that blooms from November to February is shown as January to December.
- change: limits per field and min ≤ max at the one place where suggestions are applied; choose a source's range instead of averaging; compute the bloom start and end across the turn of the year.
- size: M      priority: P2      confidence: medium (by reading)
- covered by: nothing found

### PY-21 AI gap filling fails on its own vocabulary and skips the promised approval
- place: `app/services/ai_extraction_service.py:12` ("requires admin approval before use"), `:95-117`, `:430` `max_tokens=1024`; `app/services/enrichment_service.py:1543`
- effect: the prompt offers `moderate`, `acid`, `none`, which are not in the enums. Confirmed by running: such an answer raises, outside the `try`, during the enrichment job. Valid answers go straight into the profile. The feature is off by default.
- change: build the prompt lists from the enums; validate each field and drop only the bad one; put results into the review queue; raise the token limit; update the model id (`constants.py:108`, `claude-sonnet-4-6`).
- size: M      priority: P2      confidence: high
- covered by: nothing found

### PY-22 Image handling: untouched rotation, unlimited size, lost source fields, broken-image check never runs
- place: `app/services/image_service.py:98-104,215-290`; `app/gui/workers/image_download_worker.py:130-141`; `app/gui/workers/` `ImageVerificationWorker` (never started)
- effect:
  - Phone photos can appear rotated, because the EXIF orientation is not applied (by reading).
  - Commons originals of up to 11.5 MB are loaded into memory; there is no limit.
  - The worker drops `creator_url`, `plant_part`, `source_record_id` and the scores, although the table has columns for them.
  - If the database write fails, the files stay as orphans.
  - The "broken images" review list can never fill.
- change: apply the orientation, stream with a size limit, request Commons at 1600 px (`iiurlwidth`), pass all fields, delete the files on failure, start or remove the verification worker.
- size: M      priority: P2      confidence: medium
- covered by: nothing found

### PY-23 Nested sessions commit the outer work early
- place: `app/services/plant_creation_service.py:748` `self.profile_repo.find_by_common_name(name)` inside an open `get_session()`; read-only cases in `provider_registry` and `provider_health_monitor`
- effect: `get_session()` is not re-entrant: the inner call commits and closes the outer transaction, so an error later in the loop leaves half of the companion links. This is the class of fault recorded as F-B06-11.
- change: pass the session in; let `get_session()` raise in tests when it is nested in the same thread.
- size: S      priority: P2      confidence: high (by reading)
- covered by: nothing found

### PY-24 Search index: rebuilt completely on each save, not at all after a pull
- place: `app/db/fts.py:157-160` `rebuild_fts_entry` → `rebuild_fts_full(session)`; no index call in `app/services/sync_service.py`
- effect: each save costs time in proportion to the library, inside the write transaction; plants received by sync cannot be found until something else is saved.
- change: update one row; index the touched profiles at the end of a pull.
- size: S      priority: P2      confidence: high (by reading)
- covered by: nothing found

### PY-25 `ThumbnailLoader` builds `QPixmap` outside the GUI thread
- place: `app/gui/workers/thumbnail_worker.py:77` `pixmap = QPixmap(str(self.path))`, run in a `QRunnable`
- effect: Qt allows `QPixmap` only in the GUI thread; this is a possible source of rare crashes like the recorded ones. The shared pixmap cache is also used from several threads.
- change: load a `QImage` in the worker, convert it in the slot.
- size: S      priority: P2      confidence: medium (rule broken for certain; no crash reproduced)
- covered by: nothing found

### PY-26 Small faults in deletes and generated tasks
- place: `app/services/plant_creation_service.py:623-625` (`scalar_one_or_none()` over all other profiles of the taxon), `:586` (`discard_draft`), `:1287-1296`; `app/services/task_service.py:103,227-231,255`
- effect:
  - Deleting a profile raises when two or more other profiles share its taxon; nothing is deleted.
  - Tag links stay behind after a delete and can attach to a new record that gets the same id.
  - A discarded draft leaves its image folder.
  - A task generated for the current month is due on the 1st, so it is overdue when created.
  - A snoozed task whose date has passed is missing from the overdue list, which reads only `status = 'open'`.
- change: use `.first()`; delete tag links and folders with their owner; date tasks no earlier than today; include snoozed tasks after their date.
- size: S      priority: P2      confidence: medium (by reading)
- covered by: PY-V1-TAGS-01 may touch the tag links; nothing found for the rest

### PY-27 Privacy: the user's e-mail address goes to every provider
- place: `app/services/request_identity.py:28-33` `(contact: {email})`, used by `base_provider.py:569-576` and `image_service.py:292-305`
- effect: once the user enters an address in Settings, all providers and image hosts receive it with each request.
- change: use the app's own contact address; send the user's only where a provider requires it, and say so beside the field.
- size: S      priority: P2      confidence: medium
- covered by: nothing found

### PY-28 Tests replace app logic with copies of it
- place: `tests/test_phase6_workers.py:134`, `tests/test_phase13_enriched_wizard.py:289`, `tests/test_phase11_plant_detail_view.py:300` (three `_FakeImageService` classes with their own file naming); `FakeBackupService` in `tests/services/test_first_sync_service.py:53` and `tests/integration/test_first_sync_assistant.py:74`; `_FakePlantListService` in `tests/test_phase9_plant_list_view.py:191`
- effect: this breaks the project's own rule "never fake the layer under test", and it hid real faults: the image fake numbers files by call count, so PY-01 could not show; the provider fixtures hide PY-06 and PY-08.
- change: use the real `ImageService` and `BackupService` with a temp folder and a local HTTP server; keep fakes only for HTTP. Add the missing tests listed under Notes with the fix each belongs to.
- size: M      priority: P2      confidence: high
- covered by: nothing found (PY-V1-TEST-02/-03 have other aims)

### PY-29 Dead code: the old `backend/` and three unused modules
- place: `backend/` (28 files); `app/services/normalization_service.py` (761 lines); `app/services/wfo_snapshot_service.py` (its host does not resolve); `app/plant_search/disambiguation.py`; uncalled methods (`schedule_refresh`, `AIExtractionService.extract`, `PROVIDER_CACHE_TTL_SECONDS`)
- effect: `backend/` is an older second server, replaced by PlantLibrary_Server. Nothing in `app/` imports it; only `tests/test_p0_config.py` and the hygiene and harness lists name it. It adds `fastapi`, `psycopg2`, `minio` and `dramatiq` to `pyproject.toml:38-43`, and `CLAUDE.md:199` still presents it as the plan.
- change: one decision entry, then delete it with its dependencies, its tests and the guide's paragraph.
- size: S      priority: P2      confidence: high
- covered by: nothing found

### PY-30 Files worth splitting, and one that is not
- place: `app/services/sync_service.py` (1915 lines), `plant_creation_service.py` (1640), `enrichment_service.py` (1602)
- effect: the sync and enrichment faults above sit in long methods that are hard to test alone.
- change, only together with the fixes:
  - sync: push, pull, and conflict resolution as three modules over a shared record mapper (with PY-02, PY-11).
  - plant creation: move the field merge and provenance code (`:1109-1460`) into its own module (with PY-17 to PY-20).
  - enrichment: one loop for the three near-identical provider loops (`:71`, `:347`, `:490`).
  - `plan_geometry.py` and `plan_repo.py` are fine as they are.
- size: L      priority: P3      confidence: medium
- covered by: nothing found

### PY-31 Smaller performance and robustness points
- place: `app/constants.py:78-85`; `app/db/repositories/source_repo.py:133-150`; `app/providers/usda_plants_provider.py:181,315`; `app/services/plant_creation_service.py:648-654`; `app/services/sync_service.py:1190`
- effect:
  - The rate limit is keyed `wikimedia`, the provider is `wikimedia_commons`; Wikipedia, Perenual, Trefle and USDA have none.
  - The conflict list runs one or more queries per conflict, also for the dashboard count.
  - USDA counts its whole table for each lookup and does not close its SQLite connections.
  - A failing confidence calculation is swallowed without a log line.
  - Sent outbox rows are never removed.
- change: correct the keys, one joined query, `closing(...)`, log the exception, purge sent rows after 30 days.
- size: M      priority: P3      confidence: medium (by reading)
- covered by: nothing found

## Quick wins

| Finding | Files | Change | Done when |
|---|---|---|---|
| PY-01 | `app/services/image_service.py` | UUID file names | a test storing 3 images in parallel through the real service gets 3 different files, each with its own content |
| PY-05 | `app/logging_config.py`, `app/providers/base_provider.py` | `urllib3` at WARNING, redact exceptions | a test with a dummy key, one good and one failed call, finds no key in the log file |
| PY-06 | `app/providers/normalizers.py`, `perenual_provider.py`, `image_service.py` | one licence parser | table test: ND and unknown refused; CC BY, BY-SA, BY-NC and CC0 accepted as name and as URL; a number does not raise |
| PY-07 | `trefle_`, `openfarm_`, `perenual_`, `usda_plants_provider.py` | compare genus and species | a first hit of another species gives "not found" |
| PY-09 | `app/services/enrichment_service.py` | keep the most confident record, merge ids | the three-source case returns the World Flora Online id and the family |
| PY-10 | `app/db/repositories/search_repo.py` | quote words, prefix on the last | `lav`, `Lavender 'Hidcote'`, `rose-`, `50%` return without an error and `lav` finds lavender |
| PY-12 | new migration, `image_repo.py` | recreate triggers, repair previews | a library upgraded from 0008 has the same triggers as `TRIGGER_DDL` and one preview per profile |
| PY-14 | `app/main.py`, `migration_runner.py` | backup before migrating, message for a newer library | a failing test migration leaves a restorable backup |
| PY-15 | `wikidata_`, `inaturalist_provider.py` | do not swallow errors | after a simulated timeout the next run asks the provider again |

## Notes for the lead

**Images, the whole path on the desktop**
- **Found:** `wikimedia_commons` (on by default; licence, author and licence link from the file's metadata), `gbif` (on, but delivers none, PY-06), `inaturalist` (off by default; CC0, BY, BY-SA, BY-NC, BY-NC-SA; 500 px), `perenual` (off, needs a key; number as licence, PY-06). In practice only Commons delivers. It searches by scientific or common name, and my test search also returned butterflies, fields and SVG files.
- **Stored:** `images/profiles/<id>/` with a thumbnail, a display copy of up to 1600 px and optionally the original. Fields: `remote_url`, `remote_page_url`, `source_page_url`, `photographer`, `creator_url`, `license_name`, `license_url`, `attribution_text`, `caption`. `creator_url` is lost on the way (PY-22).
- **Synced:** nothing (PY-04). The question reaches SharedContracts, Server, desktop, Android and Dashboard, so it needs one cross-suite plan. The licence parser (PY-06) must come first, otherwise wrongly licensed images are published to other users.

**Profile data quality**
- Structured with enums: sun, water, pH class, toxicity, growth habit, life cycle. Numbers: height, spread, pH, temperature, hours of sun. Free text: hardiness zone, native region, flower colours, all notes.
- Provenance per field exists (`profile_source`: source, value, confidence, confirmed). It is a good base; the faults are in how winners, conflicts and "verified" are derived (PY-17, PY-19).
- Without API keys, only Wikipedia, Wikidata and PFAF deliver care data (PFAF answered 503 during my check). By reading, companions, harvest, hardiness, height, pH, bloom and temperature will be empty for most plants. I did not look at the operator's library to count.
- Most effective order: PY-07, PY-09, PY-08, PY-18, then PY-19 and PY-20.
- Wikipedia and PFAF texts are stored without a licence on the source record. Attribution is needed before such texts are shared through the Server.

**Tests**
- **Quarantine:** at HEAD the list (`tests/quarantine.txt`, named in `scripts/gate.toml:45`) holds **4** tests, not 24: three in `tests/test_phase13_enriched_wizard.py` (PY-DM-ADD-01, -03) and `tests/gui/test_other_views.py::test_ov09_job_row_shows_plant_name` (PY-DM-SWEEP-01).
- **No test names these classes:** `LoginWorker`, `ProviderHealthWorker`, `ProviderTestWorker`, `WFOSnapshotService`, nor the module `plant_search/disambiguation.py`.
- **Only one test file names these:** `ImportService`, `BackupWorker`, `ExportWorker`, `ImageDownloadWorker`, and the providers OpenFarm, PFAF, Wikipedia, COL and USDA.
- **Paths without a test, as far as grep shows:** backup during writes, a full upgrade from an old library with data, parallel image downloads.

**Order and overlap**
- PY1-B28 is being implemented now in `sync_service.py` and `sync_hooks.py`: start PY-02, PY-11 and PY-16 after it.
- PY-V1-OPS-01 must not land before PY-05.
- PY-03 comes before PY-14, which uses its backup.

**Not settled**
- Whether World Flora Online and Plants of the World Online work from the app: both answered my client with a Cloudflare 403. One live call from the app would show it.
- Whether a provider key saved in Settings is used before a restart: registries are built separately in `settings_view.py:374`, `provider_setup_dialog.py:148` and the services. Not followed to the end.
