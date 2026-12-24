# Raw: Android app inventory (subagent report, AndroidApp `e5e71ca`, 2026-12-24)

Read from code; no gradle, test or emulator run. Tap counts are counted from the code.

Path prefixes (relative to `PlantLibrary_AndroidApp/`):
- ADD = `feature/addplant/src/main/java/com/plantlibrary/android/feature/addplant/`
- PLANTS, HOME, TASKS, MORE, FAUTH = `feature/{plants,home,tasks,more,auth}/src/main/java/com/plantlibrary/android/feature/{…}/`
- SYNC, DATA, AUTH, NET, DESIGN, NOTIF = `core/{sync,data,auth,network,design,notifications}/src/main/java/com/plantlibrary/android/core/{…}/`
- APP = `app/src/main/java/com/plantlibrary/android/`; NAV = APP`navigation/`; AT = `app/src/androidTest/java/com/plantlibrary/android/`
- SC = `../PlantLibrary_SharedContracts/`; GEN = SC`generated/kotlin/src/main/kotlin/org/openapitools/client/`

## 1. Add plant
- Screens: Find `AddPlantScreen`/`AddContent` ADD AddPlantScreen.kt:81, 107. ADD AddPlantSteps.kt: Preview :68, Manual :136, Details :195, Saved :355. Inbox item ADD DraftScreen.kt:67, `DraftViewModel` ADD DraftViewModel.kt:46. One `AddPlantViewModel` (ADD AddPlantViewModel.kt:397) shared by the flow (NAV AddFlowGraph.kt:26-31, 122-129).
- Steps: (1) Find: one field "Name or scientific name" AddPlantScreen.kt:151-157; "Your catalog" matches :159-172; "Search sources" :179-185, candidates :217-241; "Capture now" :267-280; Inbox :283-305; "Create manually" :308-327. (2) Preview: facts, Next (AddPlantSteps.kt:88-122); manual path: Common name (required), Scientific name (optional), Create profile (:151-183). (3) Details: Place (:210-221), Custom name (:222-228), Confirm (:246-254). (4) Saved: Add photo (:416-426), Identify (:428-430). Planted date and custom fields not built (:63).
- Taps from Home (start page NAV PlantLibraryNavGraph.kt:341): catalog match 5 (Add tab, field, Select, Next, Confirm; offline ok); source candidate 6 (online); manual 5 (Add tab, field, Create manually, Create profile, Confirm; online).
- Typed: only the search text; manual common name prefilled from it (AddPlantViewModel.kt:660-664), required (:698-701).
- Search: local over synced profiles while typing (AddPlantViewModel.kt:276-286); server only on "Search sources": `GET /api/v1/search/external?q=` (SYNC ProfileSources.kt:101-104).
- Identify: not image recognition; starts a server enrichment job `POST /api/v1/plant-profiles/{id}/enrichment-jobs` (SYNC EnrichmentJobs.kt:111-118); online only (AddPlantSteps.kt:449, 475).
- Offline create: possible when the profile is on the phone: `createDraft` writes a Room row and an outbox op `plant_instance`/`create` (DATA repository/PlantInstanceRepository.kt:47-86); payload `plant_profile_id`, `current_status`="planned", optional `garden_location_id`, `custom_name` (:69-84).
- Unknown species: a profile is mandatory (`plantProfileSyncId` non-null DATA db/entity/PlantFieldEntities.kt:15; AddPlantViewModel.kt:750; AddPlantSteps.kt:250; GEN models/PlantInstanceCreate.kt:49-50). Free-text name only online: `POST /api/v1/plant-profiles` origin manual (ProfileSources.kt:123-145) or `…/from-candidate` (:106-121). The Server rejects a pushed `plant_profile` (SC sync-contracts/operations.yaml:144). Offline with an unknown species only the inbox works (AddPlantScreen.kt:186-194).
- Viewer role: cannot add a plant, can capture (AddPlantScreen.kt:121-122).

## 2. Photos
- In-app CameraX: ADD CameraCaptureScreen.kt:97; ImageCapture :149; bind :186-204; `takePicture` to file :207-231. No `ACTION_IMAGE_CAPTURE`.
- Several in one go: no. Shutter, Photo review, "Use photo" closes the capture flow (NAV PlantLibraryNavGraph.kt:503, 514; ADD PhotoReviewScreen.kt:137-148). One pending path (AddPlantViewModel.kt:436, 872-874). Each further photo costs 3 taps.
- Gallery: one picture per pass, `PickVisualMedia` ImageOnly (CameraCaptureScreen.kt:161-169, 309-316); stored as JPEG, max 16 MP (ADD GalleryPhoto.kt:29-51, 72-98).
- Files: app-private `filesDir/photos/<epochMillis>.jpg` (GalleryPhoto.kt:22, 30; CameraCaptureScreen.kt:212); path in `plant_image.local_file_path` (PlantFieldEntities.kt:86) or `inbox_draft_photo.local_file_path` (DATA db/entity/InboxEntities.kt:53).
- Upload (SYNC MediaUploadCoordinator.kt): Room row first :100-104; the plant synced if unknown to the Server :167, 220-230; `POST …/media/upload-intent` :169-176; server id replaces local id :177-184; PUT to the presigned URL :187-193; `POST …/media/{image_id}/complete` :195-199. Own coroutine scope, not WorkManager (:77-81).
- Retry: connection failure → waiting; other error → `failed` (:203-205). The sync worker resumes waiting photos after each good pass (SYNC PlantLibrarySyncWorker.kt:103-111); periodic sync every 30 min (SYNC SyncScheduler.kt:60-79); `failed` needs a manual Retry (PLANTS PlantDetailViewModel.kt:416-419). The after-write sync watches only the outbox (SYNC OutboxSyncTrigger.kt:14-42): a photo alone starts no sync.
- Link: by `plant_instance_id` (:172) or inbox `draft_id` (AddPlantViewModel.kt:890-903).
- Inbox: phone-only, one item = several photos + a note + an optional place, never synced (DATA repository/InboxRepository.kt:26-49); `capture`, `addPhoto` (:61-80); "Continue adding" turns it into a plant: photos become `plant_image`, the note a `plant_note` (AddPlantViewModel.kt:789-804).
- Kind: always `user_photo` (MediaUploadCoordinator.kt:173); Room has no kind column (PlantFieldEntities.kt:76-89). Server enum has no "label" (GEN models/PlantImageType.kt:37-70). The intent carries `plant_instance_id`, `image_type`, `content_type` (GEN models/MediaUploadIntentCreate.kt:40-51).
- 14-day rule: MediaUploadCoordinator.kt:264, :115-127; MediaRepository lists candidates (DATA repository/MediaRepository.kt:83-88), then short-lived download URL (:134-152).
- Contract: 50 MiB per photo; no route lists, deletes or resizes a photo.

## 3. Edit a plant
- Editable: favourite (PLANTS PlantDetailViewModel.kt:402-405), personal notes (:408-410; PlantDetailScreen.kt:564-595), notes add/edit (:306-315), tasks complete/snooze (:292-304).
- Not editable: status, health, position are read-only rows (PlantDetailScreen.kt:561-563); name and place have no control; quantity is no Room field (PlantFieldEntities.kt:12-23); no delete of a plant.
- Repository: `setFavorite`, `updatePersonalNotes` (PlantInstanceRepository.kt:26-27, 88-92); private generic `applyFieldUpdate` (:94-115); `editNote` (DATA repository/FieldActionsRepository.kt:267-282); task methods (:113-147); rejected-change edit/discard/retry (DATA repository/OutboxChangeRepository.kt:173-206); `deletePlant` local, never-synced plants only (DATA db/dao/PlantInstanceDao.kt:35-37).
- Outbox ops enqueued: plant_instance create, update (PlantInstanceRepository.kt:76, 106); plant_event create (FieldActionsRepository.kt:205); plant_note create, update (:256, 273); care_task update (:138, 160); tag, tag_link none. PushRunner handles the four types (SYNC PushRunner.kt:28-31, 152-182); it can map `delete`, nothing enqueues it. Server accepts (operations.yaml): plant_instance create/update/delete (:79-87), plant_event create only (:100-108), plant_note create/update/delete (:92-99), care_task update/delete (:88-91).
- REST update fields: `custom_name`, `garden_location_id`, `current_status`, `quantity`, `planting_date` (GEN models/PlantInstanceUpdate.kt:50-86).

## 4. Events
- Plant page strip: Water, Fertilize, Harvest, More, Photo, Note (PlantDetailScreen.kt:751-798). Home (HOME HomeViewModel.kt:476) and Tasks (TASKS TasksViewModel.kt:418-426) use the Log sheet: Care and When (Now / Yesterday / 2 days ago) (DESIGN CareSheets.kt:27, 38-67).
- Types: app enum `CarePreset`: watered, fertilized, pruned, repotted, harvested (DATA care/CareTasks.kt:56-62). Server enum 18 values (GEN models/EventType.kt:37-91).
- Payload: `plant_instance_id`, `event_type`, `event_date`, optional `title`, `description` (FieldActionsRepository.kt:197-204); UI sends both optional ones null (HomeViewModel.kt:482). Room has `quantity`, `unit`, `product` columns (PlantFieldEntities.kt:35-37); the contract ignores them on push and leaves them out of pull (operations.yaml:107-108).
- Undo: snackbar with Undo and Add details (CareSheets.kt:166-180), 8 s (DESIGN Toast.kt:93, 103); local only: removes the queued create and the row while pending (FieldActionsRepository.kt:217-221); once sent the log stays (CareSheets.kt:193-195); the after-write sync waits 12 s (OutboxSyncTrigger.kt:49-52).

## 5. Gardens
- Active garden: Preferences DataStore `plant_library_active_garden`, key `active_garden_sync_id` (AUTH ActiveGardenStore.kt:13, 25-37).
- List: `GET /api/v1/me`, `GET /api/v1/gardens`, cached in Room (SYNC GardenBootstrapRunner.kt:37-88).
- Switch: More, Settings, Switch garden, row = 4 taps from Home, 5 with the "changes waiting" dialog (MORE SettingsScreen.kt:131-139, 259-291). The picker always loads from the API; offline an error, no cached list (FAUTH GardenSelectionViewModel.kt:49-72; GardenSelectionScreen.kt:60-72): no offline switch.
- Room on switch: nothing wiped (DATA db/dao/FieldActionsDao.kt:24-26). Garden key `garden_id` in the embedded envelope (DATA db/entity/SyncEnvelope.kt:18). Filtered: plants (PlantInstanceDao.kt:26-27), open tasks (FieldActionsDao.kt:27-31), outbox and conflict counts (DATA db/dao/SyncDao.kt:203-216); places in the ViewModel (PLANTS PlantsViewModel.kt:278). NOT filtered: profiles and taxa (DATA db/dao/CatalogDao.kt:23-37), the inbox (InboxRepository.kt:55; HomeViewModel.kt:371-375). Push and pull for the active garden only (SYNC SyncCoordinator.kt:40-48).
- Create or rename on the phone: absent; the empty state points to web or desktop (GardenSelectionScreen.kt:74-80).
- Pull cursor: one `sync_state` row per garden, key `garden_sync_id` (DATA db/entity/SyncTables.kt:15-20; SyncDao.kt:33-38); `GET …/sync/pull?cursor=&limit=200` (SYNC PullRunner.kt:68-90, 294).

## 6. Auth
- AppAuth 0.11.1 in a Custom Tab (AUTH AuthRepository.kt:31-40); authorization code, `prompt=login` (:89-99); scopes openid profile email offline_access (AUTH OidcConfig.kt:16).
- Config: issuer, client id, server URL typed at login (FAUTH LoginViewModel.kt:40-48, 116-162), saved in a DataStore (AUTH OidcSetupStore.kt:13-45); debug defaults realm `plantlibrary`, client `plantlibrary-android` (LoginViewModel.kt:90-97, 217-220); redirect `com.plantlibrary.android:/oauth2redirect` (OidcConfig.kt:25).
- Tokens: DataStore, AES-256-GCM with a Keystore key (AUTH AuthTokenStore.kt:18, 27-39, 90-97; KeystoreTokenCipher.kt:24-77); refresh AuthTokenRefresher.kt:38-53.
- Sign-out: clears tokens and active garden, revokes the refresh token (AuthRepository.kt:125-169); Room and outbox stay (:51-56).
- Different user: only the other `user_profile` row goes (DATA db/dao/UserGardenDao.kt:28-39); gardens, plants, outbox, inbox and photos of the previous user stay; the outbox is keyed by garden, not by user (SyncTables.kt:34-53).
- Account switch: sign out and in, or "Sign in with another account" on the garden picker (APP AppRootViewModel.kt:150-156).
- Server URL: NET ServerUrlStore.kt:15-39; changed in Settings, needs an app restart (MORE SettingsViewModel.kt:216-238; NET di/NetworkModule.kt:84-92). HTTPS rule: cleartext only for 10.0.2.2, localhost, 127.0.0.1 (app/src/main/res/xml/network_security_config.xml:5-10; ServerUrlStore.kt:43-52).

## 7. Navigation and deep links
- Routes (NAV Routes.kt:10-52; NavHost PlantLibraryNavGraph.kt:339-446): `home`, `plants?placeSyncId=`, `add`, `tasks`, `more`, `sync`, `settings`, `conflict_detail/{conflictSyncId}`, `plant_detail/{plantSyncId}?tab=`; `add_plant_flow`: `add_preview`, `add_manual`, `add_details`, `add_saved/{plantSyncId}`, `draft/{draftId}?fromToday=`; `capture_flow`: `camera?plantSyncId=&draftId=`, `photo_review`.
- Intent filters: MAIN/LAUNCHER only (app/src/main/AndroidManifest.xml:36-45); the sole scheme is AppAuth's (app/build.gradle.kts:36). No `plantlibrary://`, `autoVerify`, `navDeepLink`.
- External entry to copy: notification extras through `ReminderTarget` with a route-safe id check (NOTIF ReminderTarget.kt:17-45), read in APP MainActivity.kt:34-43, 77-82; held until after the auth gate (PlantLibraryNavGraph.kt:236-246).
- Plant detail argument: the sync id (Routes.kt:20-21, 46).
- Plant list search: name, scientific name, common name, place with parents, status, personal notes (PlantsViewModel.kt:137-162).

## 8. Manifest and build
- Permissions: INTERNET, ACCESS_NETWORK_STATE, CAMERA, POST_NOTIFICATIONS (AndroidManifest.xml:5-9). No NFC. uses-feature camera, camera.any `required=false` (:10-11).
- SDK: min 29, target 34, compile 36; version 0.1.0 (app/build.gradle.kts:22-29).
- Libraries (gradle/libs.versions.toml:1-93): Compose BOM, Material3, Navigation Compose 2.7.7, Room 2.6.1, Hilt 2.56, WorkManager 2.9.0, DataStore, Coil 2.6.0, CameraX 1.3.4, AppAuth 0.11.1, OkHttp; generated OpenAPI client (settings.gradle.kts:25-29). No ML Kit, ZXing, barcode, Google Play services, text recognition.
- No product flavors. R8 off for release (app/build.gradle.kts:50-56). APK on disk: release 32,618,068 bytes, debug 45,982,287 bytes.

## 9. Room
- Version 3, AutoMigrations 1→2, 2→3 (DATA db/PlantLibraryDatabase.kt:41-46); no destructive fallback (DATA di/DatabaseModule.kt:26-28). Schemas in `core/data/schemas/…`; migration test `core/data/src/androidTest/…/PlantLibraryDatabaseMigrationTest.kt`.
- 18 entities (PlantLibraryDatabase.kt:47-66): user_profile, garden, garden_membership (UserAndGardenEntities.kt:12-38); taxon, plant_profile, garden_location, plant_profile_confidence, enrichment_job (CatalogEntities.kt:13, 32, 49, 60, 74); plant_instance, plant_event, care_task, plant_note, plant_image (PlantFieldEntities.kt:11, 26, 45, 61, 76); sync_state, sync_outbox, sync_conflict (SyncTables.kt:15-20, 30-53, 60-76); inbox_draft (nullable `garden_sync_id`), inbox_draft_photo (InboxEntities.kt:24-32, 38-55). Each synced table has `garden_id` in its envelope.
- `PlantInstanceEntity` has no free field for a tag or label id (PlantFieldEntities.kt:12-23).
- Names: scientific in `taxon` (CatalogEntities.kt:17-18); common name in `plant_profile.display_fields_json` (:37; DATA db/entity/PlantDisplayNames.kt:34-56). No synonyms.
- Profiles synced: only those a garden uses (operations.yaml:198-204).

## 10. Plant page
- Sections: identity block (PlantDetailScreen.kt:419-465), notices (:284-297, 359-384), quick-log strip (:751-787), tabs About, Timeline, Tasks (:253, 301-316); About = The species, How sure, My plant (:518-581).
- Top bar: title and Back, no overflow (PlantLibraryNavGraph.kt:259-276); `ScreenHeader` has an unused `overflow` slot (DESIGN ScreenHeader.kt:47-66, 110-114).
- Load by id: Room only (`observeBySyncId`, PlantDetailViewModel.kt:244-282). Unknown id: "This plant isn't on this phone" (PlantDetailScreen.kt:257-278). A plant of another garden opens if it is on the phone, without switching garden (:276-280).

## 11. Tests
- `androidTest`: `app` (41 files), `core/data`, `core/sync` (12). `AddFlowHarness` builds the real ViewModels, repositories, runners and Room; only the network is replaced (AT AddFlowHarness.kt:71-79).
- Stack tests: six `*StackTest.kt`; AT AddSourcesStackTest.kt:37-61 uses the real local Server and Keycloak through adb reverse; skipped unless `plantlibraryStack=1`; started by `scripts/run_headless_tests.ps1 -StackTests` (:316-319).
- Camera: no test presses the shutter; a real JPEG is written and handed to `onPhotoCaptured(path)` (AT PlantMediaTest.kt:310-316; InboxCaptureTest.kt:80, 107-114). Gallery: a fake picker returns a real MediaStore picture (AT GalleryPhotoTest.kt:61-67, 105).
- Doubles at process boundaries: AT CameraRefused.kt:19-57; AT ScriptedSyncServer.kt:12-80 (MockWebServer); media endpoints PlantMediaTest.kt:458-505; `core/sync/src/androidTest/…/SyncTestHarness.kt:15-25`.

## 12. Invariants and exclusions
- `implementation/System_V1_Implementation/SCOPE.md`:17-28: build and lint green, JDK 21, a build alone closes no runtime row, screenshot naming, a `Gate:` line. None concerns camera, photos, offline, gardens, accounts, NFC, QR, text recognition.
- SC page-contracts/android/EXCLUSIONS.md: no provider secrets, no admin consoles, no backup of the local cache, no bulk editing, no plant-tag management (:24-34); added: the offline quick-capture inbox and care reminders (:36). MobilePageContract_add.md:29-31, 41: manual profile creation needs a connection, Capture now works offline. MobilePageContract_home.md:16: the inbox is local-only and never synced.

## Surprises
1. A plant needs a `plant_profile`, and neither the app nor the Server's push accepts one through sync: a new name typed offline cannot become a plant without a contract change or a deferred online step.
2. One photo per camera visit; the gallery gives one picture.
3. The inbox is the only offline way to hold several photos; it has a note and no name field, draws placeholders instead of pictures (DraftScreen.kt:134-155), and is not filtered by garden.
4. A label photo cannot be marked (hardcoded `user_photo`, no kind column, no "label" word).
5. Photos attach only after Confirm or through an inbox item.
6. Name, place and status cannot be edited after saving, though the Server accepts it.
7. Non-network upload errors become `failed` and are never retried by themselves; a waiting photo of an unsynced plant in a non-active garden ends there too (MediaUploadCoordinator.kt:220-229).
8. Harvest amounts cannot be stored: the contract drops `quantity`/`unit`; a synced event can be neither changed nor deleted.
