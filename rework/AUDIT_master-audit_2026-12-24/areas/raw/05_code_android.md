# 05 Android app: images, features, code review (auditor `android`)

## Read

- **Commits:** superproject `eea2994`; AndroidApp `ece9c0e`; Server `6482775`; PyApp only the files Part A names.
- **Kotlin, read in full:** `app`, `core/auth`, `core/common`, `core/data`, `core/network`, `core/notifications`, `core/sync`,
  all seven `feature/*` modules (`src/main`). `core/design`: `Photo.kt` and `Toast.kt` in full, part of `ListRow.kt` and
  `PlantButton.kt`; the rest was only searched for state and effect calls.
- **Tests:** file list and sizes of all; in full only `TokenRefreshScenarioTest` and `PlantLibraryDatabaseMigrationTest`.
- **Config:** manifests, network security config, `gate.toml`, `android-ci.yml`, version catalog, `app/build.gradle.kts`.
- **Recorded results:** nightly of 2026-12-23 (`ad30a43`, all seven Android steps green), `.tmp/gate/*.log` of 12-23 and 12-24.
- **Not read:** the generated API client, `Tokens.kt`, the content of the Room schema JSON files, the other test files, the
  bodies of desktop views and Dashboard pages (Part B compares their names and the exclusion list only).
- **Not run:** no test, build, emulator or stack. Every finding is from reading; none was reproduced on a device.

## Part A: why the Android app shows no plant images

**Conclusion.** The app can draw images and does draw photos taken in the app itself. It shows none for the operator's
plants because no picture of those plants ever reaches the server, and because the phone's list ignores the ones that do.

1. **The desktop never sends a picture.** `PlantLibrary_PyApp/app/db/sync_hooks.py:80-94` (`ACCEPTED_OPERATIONS`) has no
   `plant_image`; `request_media_upload`, `complete_media_upload`, `get_media_download_url`
   (`app/services/server_api_client.py:172,193,220`) are called only by `tests/services/test_server_api_client.py`.
2. **The server creates a picture only for a phone upload.** The one constructor call is
   `PlantLibrary_Server/app/api/routes/media.py:69` `image = PlantImage(plant_instance_id=instance.id, ...)`. Nothing writes
   a species (reference) image: `app/workers/enrichment.py:16` "It changes no other profile or taxon field", and
   `app/api/routes/plant_profiles.py:130-170` only reads such rows.
3. **Species images could not be downloaded or synced either.** `media.py:44` answers 404 when `image.plant_instance is
   None`; the profile sync payload (`app/sync/registry.py:747-818`) carries no image; the image payload
   (`registry.py:611-620`) carries no date, caption, author or licence.
4. **The phone never reads a species image.** `MediaDao.kt:26` filters `plant_instance_sync_id IS NOT NULL`;
   `MediaDao.kt:22` reads one plant's own photos. The table has the column (`PlantFieldEntities.kt:76-89`
   `plant_profile_sync_id`, `remote_url`) and the pull fills it (`PullRunner.kt:309-328`), but no query uses it.
5. **The Plants list and Today show only files still on this phone.** `MediaRepository.kt:66-71`
   `ofPlant.filter { it.localFilePath != null }`. The file is evicted 14 days after the shot
   (`MediaUploadCoordinator.kt:264`), and a second or reinstalled phone never had it. The row then reads the word "Photo"
   on a grey square (`ListRow.kt:190-203`).
6. **The inbox item page draws no photo at all**, only grey boxes labelled "Photo 1 of 2" (`DraftScreen.kt:135-154`).
7. **Search results have a picture field that stays empty.** `ExternalSearchCandidateOut.thumbnailUrl` is in the contract and
   the Kotlin client; the GBIF adapter does not fill it (`app/search/providers.py:43` default `None`) and Android's
   `SourceCandidate` drops it (`ProfileSources.kt:33-40`).

What works: capture, upload, plant detail and gallery (`PlantDetailScreen.kt:472-507`, `Photo.kt:28-42`, Coil 2.6.0,
`MediaUploadCoordinator.photoModel` 134-152 asking for a signed URL). Bytes are never fetched by sync, only on view.

**Network check.** Signed URLs carry `S3_PUBLIC_ENDPOINT_URL`, else the internal endpoint
(`app/storage/object_storage.py:31`).

| Deployment | Host in the signed URL | Reachable from the phone? |
|---|---|---|
| dev compose (`deploy/docker-compose.dev.yml:60`) | `localhost:9000` | only with `adb reverse tcp:9000`; not on a real phone, not with the `10.0.2.2` defaults of the sign-in form |
| prod compose (`deploy/docker-compose.prod.yml:78`) | `minio:9000` (no public URL set) | never |
| household compose (`deploy/household/compose.yml:22`) | `PLANTLIBRARY_MEDIA_URL`, required | yes, when that host is reachable over https |

So on a real phone against the dev stack even app photos vanish once the local file is evicted.

### Shortest path to "list and detail show a picture"

| Slice | Files | Proof on the emulator (seeded stack, `adb reverse` 8000, 8080, 9000) | Size |
|---|---|---|---|
| S0 Phone shows what the server already has | `MediaRepository.observeThumbnailFiles` returns the chosen `PlantImageEntity` instead of a path; `PlantsViewModel`, `HomeViewModel`, `ListRowPhoto` draw it through `photoModel`; `DraftScreen` draws its files; URL reuse below the server's TTL | reinstall the app, sign in, sync: a photo taken before is in the list and on Today; the inbox page shows the picture | S/M |
| S1 Desktop photos go up | `PlantLibrary_PyApp` sync service: for each local plant photo call the three existing client methods, keep the server `sync_id`; user photos only | add a photo on the desktop, sync both: it is on the phone's list and detail | M |
| S2 Contract | `sync-contracts/entities.yaml:450-475`: `plant_image` pull adds `taken_at`, `caption`, `photographer`, `license_name`, `license_url`; `download-url` allowed for a profile image shared with the garden; regenerate the clients | contract checks | S |
| S3 Server makes species images | fill `thumbnail_url` in the search adapter; on `from-candidate`, manual create and the enrichment job write one selected `PlantImage` (profile, `remote_url`, licence) and `record_change` it for each garden sharing the profile; extend `serialize_image`; relax `media.py:44` for shared profiles | `GET /plant-profiles` returns `thumbnail`; a pull carries the row | M/L |
| S4 Phone data | `MediaDao` query by profile; one rule in `MediaRepository`: selected plant photo, else newest plant photo, else the species image; new columns with a Room auto-migration (v4) | migration test; the DAO test for the rule | S/M |
| S5 Phone UI | list, detail, Today, Tasks and Add rows use that rule; the detail names author and licence for a species image; disk cache is used offline | plant without own photo shows the species picture; airplane mode still shows it | M |

S0 and S1 need no contract change and give the operator pictures of their own plants. S2 to S5 give every plant a picture.
An open choice for the lead: species images as external `remote_url` (small, but the phone then contacts Wikimedia or GBIF
hosts directly and the host must be https) or copied into MinIO (more work, private, works like photos). I propose copying,
because the server then controls size, licence text and availability.

**Planned already.** Done: `AN-V1-MEDIA-01`, `AN-V1-MEDIA-02`, `AN-DM1-PLANTS-03`, `SV-SYNC-IMAGE-01`, `SC-V1-PAGES-11`.
Open and only touching app photos: `AN-V1-ACC-01` (AN1-B10), `SY1-SMOKE-01`. **No open row was found for species images on
the phone, for the desktop's photo upload, or for list thumbnails from the server.** Image processing on the server is
declared post-V1 (`D-V1-02`, `app/workers/tasks.py:8`), so S3 needs a decision.

## Part B: what the app can do, and what is missing

### Screens today

| Screen | What a user can do | Data shown | Conspicuously absent |
|---|---|---|---|
| Sign in | enter server, issuer, client; sign in in the browser | errors per field | a second press is needed after a new server address (AN-20) |
| Choose a garden, First sync | choose, wait, retry | gardens with role, progress | create a garden (web has it) |
| Today | complete, log, undo, open plant, pull to refresh | care due, sync health, inbox, recent plants | pictures from the server; weather |
| Plants | search, facets (place, status, favourite), sort | name, status, place, small picture if the file is on the phone | search by scientific name or place; tags (excluded by decision); bulk actions |
| Plant page | favourite, edit notes, log care, take photo, complete or snooze tasks, resolve conflict | About, Timeline, Tasks, photos | edit name, place, status, health; delete; care needs in practice empty; position on the plan |
| Add | search the garden's catalog and the sources, capture now, enter by hand, choose place and own name, add photo, Identify | candidates without picture | picture of the candidate; planting date (not built by decision `IM-P05`) |
| Inbox item | turn a quick capture into a plant | grey boxes for the photos | the photo itself |
| Camera, Review photo | take, retake, use | the shot | import from the gallery |
| Tasks | filter, complete, log, snooze, undo | overdue, today, later, done in 7 days | create, edit, repeat or delete a task; calendar page (`ADM1-B46` adds marks to the snooze calendar only) |
| More | open sync, settings, places tree to filtered Plants, identification jobs | counts, version | edit places; garden plan |
| Sync, Resolve conflict | sync now, retry or discard a refused change, keep mine or take the server's | queue, reasons | the server's values in a conflict (known product gap `IM-P01`) |
| Settings | switch garden, server, theme, reminders, log out | account | test reminder; storage used |

Desktop and web pages with no phone counterpart: statistics, garden plan, calendar, locations editing, sources and imports,
admin review. Statistics, sources, admin review, bulk edit and tags are excluded on purpose
(`SharedContracts/page-contracts/android/EXCLUSIONS.md`). The garden plan is absent from that list, so a read-only view
would contradict nothing written there.

### The ten best additions, ranked

| # | Feature | Exists already | Missing | Size |
|---|---|---|---|---|
| 1 | **Pictures everywhere** (list, Today, page, Add) | upload, signed URLs, Coil, table column for species images | slices S0 to S5 above | M then L |
| 2 | **Care needs that are filled in**, on the plant page | columns for sun, water, pH, growth, schedule on phone and server; the page section | the server creates profiles with `UNKNOWN`; the phone never shows growth and schedule (AN-06) | M/L |
| 3 | **Edit a plant in the garden**: status, place, name, health, delete | push accepts `plant_instance` update and delete; outbox merges updates | repository methods and an edit sheet (AN-10) | M |
| 4 | **Find a plant fast**: scientific name, place, then a scan | the names are in Room | search fields (AN-08, S). QR or NFC label: deep link `plantlibrary://plant/{id}`, label print on the desktop | S, then M |
| 5 | **Photo timeline**: gallery import, true dates, side-by-side growth | timeline tab, upload pipeline | photo picker (AN-11), `taken_at` in the contract (AN-09), compare view | S + M |
| 6 | **Own tasks**: "remind me to feed this in 14 days" | REST create (`tasks.py:130`) and the generated client | push takes no `care_task` create, so offline needs a contract change; a sheet | M |
| 7 | **Done and Snooze on the reminder itself** | notifications, repository methods with outbox | two broadcast actions; a second daily look for tasks added later | S |
| 8 | **Garden log in one tap for many plants**: "watered the whole bed"; more log types | events with outbox; place tree | multi-select or "all in this place"; the sheet offers 5 of about 18 event types; harvest has no quantity in the server's event model | M (harvest amount: contract) |
| 9 | **Where is this plant**: read-only garden plan | plan endpoints and `PlansApi`; the Dashboard renders plans | plan tables or an online-only read, a Compose canvas, highlight | L |
| 10 | **Frost and heat warning on Today** | reminder worker and channel | a garden location, a weather source, a rule; sends a location to a third party, so an operator decision | M/L |

Considered and lower: photo identification (nothing exists; needs a provider and a decision; today's "Identify" only asks
sources about a species name, so its label misleads); voice notes (the keyboard's dictation already works in the note field);
share a plant or photo (S, system share sheet, no data gap). Offline first is done, except pictures (AN-15).

## Findings

Reconciled with the three batch files `ADM1-B44` to `-B46`, both task checklists and the question register. No P0 was found.

### AN-01 The list, Today and the inbox ignore photos the server has
- place: core/data/.../repository/MediaRepository.kt:66-71 `ofPlant.filter { it.localFilePath != null }`; feature/addplant/.../DraftScreen.kt:135-154
- effect: after 14 days, or on a new phone, every row shows a grey square although the photo is on the server; inbox photos are never shown.
- change: slice S0 of Part A.
- size: M      priority: P1    confidence: high
- covered by: nothing found

### AN-02 Desktop photos never reach the server, so the phone cannot have them
- place: PlantLibrary_PyApp/app/db/sync_hooks.py:80-94 (no `plant_image`); app/services/server_api_client.py:172,193,220 (called by tests only)
- effect: the operator's existing pictures appear on no other device.
- change: slice S1 of Part A.
- size: M      priority: P1    confidence: high
- covered by: nothing found

### AN-03 No plant ever gets a species picture
- place: PlantLibrary_Server/app/api/routes/media.py:44 and :69; AndroidApp core/data/.../dao/MediaDao.kt:26
- effect: a plant without an own photo has no picture on any path.
- change: slices S2 to S5. Needs a decision first (`D-V1-02` puts image processing after V1).
- size: L      priority: P1    confidence: high
- covered by: nothing found

### AN-04 A write and its sync entry are two separate steps; a crash between them loses the change silently
- place: core/data/.../repository/FieldActionsRepository.kt:195 then :205; :249 then :256; PlantInstanceRepository.kt:55 then :76, :104 then :106
- effect: if the process dies in between, the log, note or new plant is on the phone, never syncs, and nothing says so. `docs/repository_plan.md:18` accepts this as "self-healing (the next sync pass reconciles from `server_version`)". That is not true for a create: the server does not know the record, and no code looks for records without an outbox row.
- change: inject the database and wrap both in `db.withTransaction`, as `OutboxChangeRepository.kt:173` already does; correct the document. One-time repair at start: enqueue a create for rows with `serverVersion = 0` and no outbox entry.
- size: M      priority: P1    confidence: high (the window is short, so it is rare)
- covered by: nothing found

### AN-05 An ended session is not reported as "sign in again" in the usual case
- place: core/network/.../AuthorizationInterceptor.kt:23 `runBlocking { tokenRefresher.freshAccessToken() ?: ... }`, outside the `try` of 34-45
- effect: `freshAccessToken()` refreshes by itself once the token is within 60 s of its expiry (`AuthTokenRefresher.kt:40,55-58`). A refused refresh (`invalid_grant`) then throws AppAuth's exception instead of leaving a 401. `SyncFailureCause.of` reads it as `Other` (`PlantLibrarySyncWorker.kt:58-66`), so the worker retries and Sync never says to sign in. A log out on one phone ends the user's sessions on other phones (`D-2026-12-23-07`), so this happens in practice.
- change: put the first call under the same mapping: an I/O cause becomes an `IOException`; a refusal sends the request with the old token, so the server's 401 is the answer. Add the case to `TokenRefreshScenarioTest`, which only ever stores a token valid for another hour (`setUp`, `plusSeconds(3600)`).
- size: S      priority: P1    confidence: high (by reading; the test with an expired token would confirm it)
- covered by: `AN-V1-SYNC-11` is done and fixed the 401 path only

### AN-06 Care facts are empty for every plant the server creates, and two filled columns are never shown
- place: PlantLibrary_Server/app/api/routes/plant_profiles.py:275-277, 415-417 (`SunRequirement.UNKNOWN` ...); app/workers/enrichment.py:16; AndroidApp core/sync/.../PullRunner.kt:195-196 (`growthFieldsJson`, `careScheduleJson` written, no reader)
- effect: the plant page says "No care facts for this species yet." (`PlantDetailScreen.kt:530-531`), the main thing a gardener opens it for.
- change: server: let enrichment or a manual edit fill care fields and record the change; desktop: push the facts it holds. Phone: show growth and monthly care in About, with their source.
- size: L (phone part S)      priority: P1    confidence: high
- covered by: nothing found

### AN-07 A household server on plain HTTP in the home network cannot be used from a phone
- place: core/network/.../ServerUrlStore.kt:50 `if (uri.scheme == "http" && uri.host !in OidcConfig.LOOPBACK_TEST_HOSTS) return null`; app/src/main/res/xml/network_security_config.xml
- effect: PlantLibrary_Server/deploy/SETUP_GUIDE.md offers "Home network, plain HTTP" as a setup and says every client must reach it. The app refuses that address; only a public domain with a trusted certificate works.
- change: operator decision (security). I propose to keep the app strict and say so in the guide's table, with a documented way to a trusted certificate at home. The alternative is an explicit opt-in for private addresses.
- size: S (guide), M (opt-in)      priority: P1    confidence: high
- covered by: nothing found

### AN-08 The Plants search does not find a scientific name or a place
- place: feature/plants/.../PlantsViewModel.kt:137-143 (display name, status, personal notes only)
- effect: "Solanum" or "greenhouse" finds nothing, although both are known on the phone.
- change: add the taxon's scientific name, the profile's name and the place name to the match.
- size: S      priority: P1    confidence: high
- covered by: nothing found

### AN-09 Photos get the date of the sync, not of the shot, on any other phone
- place: core/sync/.../PullRunner.kt:287-288 `createdAt = ... ?: now`, `updatedAt = now`; used by PlantPhotos.kt:46 and PlantTimeline.kt:144
- effect: after a reinstall all photos carry today's date, so the growth timeline is wrong. "Recent plants" on Today sorts by the same local time and is meaningless after a first sync.
- change: contract: add `taken_at` to `plant_image` and send `created_at`/`updated_at` in pull payloads (`registry.py:611-620` has none); phone: read them.
- size: M      priority: P1    confidence: high
- covered by: nothing found

### AN-10 A plant cannot be corrected or deleted on the phone
- place: core/data/.../repository/PlantInstanceRepository.kt:26-28 (only favourite, notes, create); `:61` `currentStatus = "planned"`
- effect: a plant added in the garden stays "planned" until somebody uses the desktop or the web; a typing error or wrong place cannot be repaired. Logs and photos cannot be deleted either.
- change: an edit sheet (name, place, status, health) through `applyFieldUpdate`, and delete with undo.
- size: M      priority: P1    confidence: high
- covered by: nothing found

### AN-11 A photo can only come from the in-app camera
- place: feature/addplant/.../CameraCaptureScreen.kt; no `PickVisualMedia` in the code
- effect: pictures already on the phone cannot be added, and somebody who refuses the camera permission can add none.
- change: a "Choose from gallery" button with the system photo picker (needs no permission), copied into the same photos folder.
- size: S      priority: P1    confidence: high
- covered by: nothing found

### AN-12 Every retried upload leaves an orphan on the server, sometimes a duplicate photo
- place: core/sync/.../MediaUploadCoordinator.kt:169-184 (a new upload intent on every attempt)
- effect: a failed PUT leaves a queued image that the admin review later lists as "Photo upload never completed". If only the answer to `complete` is lost, the first image is complete and the retry makes a second one.
- change: keep the server id and, on retry, ask `complete` first or let the intent accept a client-made id (idempotent create).
- size: M      priority: P2    confidence: high
- covered by: nothing found

### AN-13 A short server fault marks a photo permanently failed
- place: MediaUploadCoordinator.kt:192 and :204 (only an `IOException` leaves it waiting); MediaDao.kt:34 (`failed` is not resumed)
- effect: one HTTP 503 from the store or the API stops the upload until somebody opens that plant and presses Retry.
- change: treat 5xx, 408 and 429 as waiting.
- size: S      priority: P2    confidence: high
- covered by: nothing found

### AN-14 A signed picture address is reused exactly as long as it is valid
- place: MediaUploadCoordinator.kt:266-267 `Duration.ofMinutes(5)`, "the server's TTL is longer"; Server app/storage/object_storage.py:16 `DOWNLOAD_URL_TTL_SECONDS = 300`
- effect: a request near the end of the five minutes gets a 403 and an empty box.
- change: 4 minutes, and correct the comment.
- size: S      priority: P2    confidence: high
- covered by: nothing found

### AN-15 Server photos are blank offline although they are in the disk cache
- place: core/design/.../Photo.kt:35 `if (model == null) return`
- effect: offline no address can be had, so the cache keyed by the photo's id is never asked.
- change: with no model, ask Coil's disk cache for `cacheKey`; or keep a small thumbnail file per photo.
- size: S      priority: P2    confidence: high
- covered by: nothing found

### AN-16 A reminder time inside the quiet hours means no reminder at all, without a word
- place: core/notifications/.../ReminderPlan.kt `val deliverDigest get() = digest.takeUnless { quiet }`; SettingsScreen.kt:337-369
- effect: with quiet hours 21:00 to 07:00 a 06:30 digest never appears. There is one run a day, so nothing follows later.
- change: a warning in Settings when the time lies inside the quiet hours, or delivery at their end.
- size: S      priority: P2    confidence: high
- covered by: nothing found

### AN-17 Pulled pages are applied row by row, without a transaction
- place: core/sync/.../PullRunner.kt:76-80
- effect: every row wakes all list observers; a first sync of a large garden is slow and flickers. A crash is harmless, since the cursor moves last.
- change: apply one page and its cursor in one `withTransaction`; measure with the 200-row page.
- size: M      priority: P2    confidence: high (the cost was not measured)
- covered by: nothing found

### AN-18 A waiting photo of another garden syncs the wrong garden
- place: MediaUploadCoordinator.kt:112 (all gardens) and :222 `syncCoordinator.syncActiveGarden()`
- effect: a new plant with a photo in garden A, then a switch to garden B: the resume syncs B, the check at :227 fails and the photo is marked failed.
- change: skip photos whose plant is not yet on the server and whose garden is not active; leave them waiting.
- size: S      priority: P2    confidence: high
- covered by: nothing found

### AN-19 A waiting photo has no job of its own
- place: core/sync/.../SyncScheduler.kt:66-69; MediaUploadCoordinator.kt:90-92
- effect: a photo taken without a network waits for the next sync pass, up to 30 minutes, and not at all on a low battery. If the app is killed during an upload the same applies.
- change: enqueue a unique one-off job with the network constraint when a photo becomes waiting.
- size: S      priority: P2    confidence: high
- covered by: nothing found

### AN-20 The first sign-in on a new server address restarts the app and forgets the press
- place: feature/auth/.../LoginViewModel.kt:149-153 `serverUrlStore.save(...); restartApp(); return@launch`, `:170` `Runtime.getRuntime().exit(0)`
- effect: the first thing a new user sees is the app closing and the same form again, with no explanation.
- change: S: a notice after the restart, or continue the sign-in by itself. Better, M: read the address per request (an interceptor that rewrites the host), which removes both `exit(0)` calls.
- size: S      priority: P2    confidence: high
- covered by: nothing found

### AN-21 A successful sign-in reads as cancelled if Android ended the app behind the browser
- place: LoginViewModel.kt:175-176 `... || config == null` leads to `LoginNotice.Cancelled`
- effect: on phones with little memory the user signs in and is told it was cancelled.
- change: drop the condition; `handleAuthorizationResponse(config, ...)` never uses `config`.
- size: S      priority: P2    confidence: medium (try with "Don't keep activities" plus a killed process)
- covered by: nothing found

### AN-22 "Use photo" can lose the picture
- place: feature/addplant/.../AddPlantViewModel.kt:890-903; the page calls `onConfirmed()` at once
- effect: the save runs in the scope of a page that is being closed. With no active garden the photo is dropped without a word (:898).
- change: run the save in the coordinator's or repository's own scope, navigate after it, and put a photo without a garden into the inbox.
- size: S      priority: P2    confidence: medium (depends on when the view model is cleared)
- covered by: nothing found

### AN-23 The release build is never made, and its settings are not ready for a store
- place: app/build.gradle.kts:27 `targetSdk = 34`, :28 `versionCode = 1`, :53 `isMinifyEnabled = false`; `proguard-rules.pro` has no rule; scripts/gate.toml and android-ci.yml build only `assembleDebug`
- effect: a fault in the release variant is found by the first user. Google Play asks for a higher target level (35 or more; check the current rule). Turning on R8 later without keep rules can break the generated client.
- change: add an unsigned `assembleRelease` to CI, raise the target level with one emulator pass, then R8 with rules.
- size: M      priority: P2    confidence: high
- covered by: `AN-V1-REL-01` (done) covers signing and migrations only

### AN-24 CI skips the unit tests of the core modules
- place: .github/workflows/android-ci.yml, step "JVM unit tests": `./gradlew --no-daemon :app:testDebugUnitTest`
- effect: the seven test files in `core/data`, `core/network` and `core/sync` never run in CI. The local gate does run them.
- change: `testDebugUnitTest --continue` without `:app:`.
- size: S      priority: P2    confidence: high
- covered by: nothing found

### AN-25 Libraries are one to two years behind
- place: gradle/libs.versions.toml: Room 2.6.1, WorkManager 2.9.0, Navigation 2.7.7, Lifecycle 2.8.4, Coil 2.6.0, CameraX 1.3.4, coroutines 1.8.1
- effect: Room 2.6.1 holds the build on KSP1. The catalog names OkHttp 4.12.0 but the generated client brings 5.1.0, so the catalog misstates what ships.
- change: one maintenance batch: OkHttp catalog entry to what resolves, then Room and KSP2, then the rest; `--real instrumented` after each.
- size: M      priority: P2    confidence: high (newer versions were not looked up)
- covered by: nothing found

### AN-26 Smaller faults, one line each
- place: see each line
- effect and change:
  - `NetworkModule.kt:62`: request logging at BASIC also runs in release, so addresses with the search text reach logcat. Only in debug.
  - `HomeViewModel.kt:460`, `TasksViewModel.kt:388`: `completeTask` has no error handling, while `logCare` has; a database error ends the app.
  - `PlantsViewModel.kt:204-205`, `TasksViewModel.kt:309`: filter, search and sort are lost when Android ends the app. Use `SavedStateHandle`.
  - `CareReminderScheduler.kt:40-50`: after a change of time zone the next reminder keeps the old one.
  - `PlantDisplayNames.kt:17,40`: `optString` turns a JSON null into the word "null".
  - `PullRunner.kt:95`: undoing a discard does not start the pull again, so a skipped change can stay missing.
- size: S      priority: P3    confidence: medium
- covered by: nothing found

### AN-27 Structure that slows change
- place: `describeRecency` in HomeViewModel.kt:538, MoreScreen.kt:298, SyncDiagnosticsScreen.kt:567; `LastGood` in HomeViewModel.kt:265 and SyncDiagnosticsViewModel.kt:117; `mostUrgentState` in MoreScreen.kt:271 and SyncDiagnosticsScreen.kt:532; `restartApp` twice; OIDC discovery twice
- effect: the same sentence or rule must be changed in two or three places. Dead: `PlantInstanceRepository.search`, `observeConfidence`, `observePendingCountForEntity`, `MoreScreen.onOpenConflicts`, `SettingsScreen.onOpenSyncDiagnostics`. List building runs on the main thread (no `flowOn` anywhere).
- change: one shared file for sync words, one small class for `LastGood`; delete the dead members; `flowOn(Dispatchers.Default)` for the Plants, Add and Tasks lists.
- size: M      priority: P3    confidence: high (the main-thread cost was not measured)
- covered by: nothing found

### AN-28 The texts cannot be translated
- place: `strings.xml` holds the app name and notification channels; all other words are in Kotlin
- effect: a German version means a sweep through every screen.
- change: decide whether a second language is wanted. If so, move the words module by module, starting with new ones.
- size: L      priority: P3    confidence: high
- covered by: nothing found

### Tests: what is covered and what is not

- 16 JVM test files (1,352 lines) and 53 Kotlin files under `androidTest` (about 12,200 lines, some of them helpers). The gate runs lint, JVM tests and `assembleDebug`.
  Emulator tests run nightly and when a row asks. The nightly of 2026-12-23 was green in both real tiers.
- **Room:** no destructive fallback; schemas 1 to 3 are exported; both steps have a migration test. Good.
- **Skipped by design without the stack:** the `*StackTest` classes; they ran in the `stack` step.
- **No tests in the module itself:** `core/auth`, `core/design`, `core/notifications` and all `feature/*`; the `app` tests cover part of them.
- **Covered by no test I found by name or search:** refresh of an expired token (AN-05), a retried upload with a lost answer (AN-12), a
  photo of an inactive garden (AN-18), a crash between write and enqueue (AN-04), the release build (AN-23).

## Quick wins

| Finding | File | Change | Done when |
|---|---|---|---|
| AN-05 | `AuthorizationInterceptor.kt` | map the first refresh like the second | a new case with an expired token and `invalid_grant` gives `SignInExpired` |
| AN-08 | `PlantsViewModel.kt:137-143` | match scientific name and place | `PlantsFilterTest` finds a plant by each |
| AN-11 | `CameraCaptureScreen.kt` | system photo picker | an emulator run adds a picture from the gallery to a plant |
| AN-14 | `MediaUploadCoordinator.kt:267` | 4 minutes | constant and comment agree with the server's 300 s |
| AN-24 | `android-ci.yml` | drop `:app:` | the CI report lists the core modules' tests |
| AN-07 | Server `deploy/SETUP_GUIDE.md` | say that the phone needs HTTPS | the table names it |

## Notes for the lead

- **Order I propose:** AN-05, AN-08, AN-11 and AN-14 in one small batch; AN-01 with AN-15; AN-04; then AN-02 on the desktop; then the
  contract wave for AN-09 and AN-03 together, since both change the `plant_image` payload.
- **Decisions the operator owns:** species pictures now or after V1, and copied to our store or linked (AN-03); plain HTTP at home
  (AN-07); weather and its location sharing (feature 10).
- **Shared phone:** log out keeps the data and waiting changes on purpose (`D-2026-12-23-07`). A consequence not named there, from reading only: if
  another member of the same garden signs in, the waiting changes are sent under that person's name.
- **Good, leave as is:** tokens encrypted with the Keystore, `allowBackup=false`, one sync pass at a time, push results matched per
  operation, tombstones, version guard on pull, no `GlobalScope`, reminders through WorkManager (survive a reboot), spoken names and large targets.
- **Not mine, seen in passing:** the nightly of 2026-12-23 has three red Dashboard garden-plan tests without an owner.
