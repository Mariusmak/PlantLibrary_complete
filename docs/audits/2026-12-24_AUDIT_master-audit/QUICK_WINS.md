STATUS: ready

# QUICK_WINS — PlantLibrary master audit 2026-12-24

What can be fixed at once, P0 and P1 only. Each entry is a work order: where, what, done-when. Read at superproject
`eea2994`, Server `6482775`, PyApp `fea9084`, Dashboard `9e42a4f`, AndroidApp `ece9c0e`, SharedContracts `7480e95`,
Workspace `7acd725`. Updated as the audit goes on; the last section says what changed.

**How to run them.** Product work orders (groups B to I and K to M) go through the project's own way: one plan line per group in
the suite's `implementation/QUEUE.md`, whose note is the text under "Queue as"; the plan session writes the batch and
its queue line, the driver runs it. Groups A and J change the driver, the gate, the session settings and superproject text: these have no lane
(the superproject has none), and a running driver keeps its old code. Run group A as **one superproject session while
the driver is paused at a batch border** (`drive.py pause`, wait, session, tests of `scripts/orchestrator` and
`scripts/gate`, commit, `drive.py run`). Group A first: it protects everything after it.

**One thing to know before `PY1-B28` is taken further** (it runs now): decision `Q-C2-833` (a), taken "for the operator's
review", keeps the desktop's plant pictures and care data on the desktop. That is why the phone and the web can show
neither (work order B-0 and area 7). `PY1-B28`'s linking by scientific name is needed in every case, so let it finish;
the picture and care-data route is planned as the feature "Pictures everywhere" in `MASTER_RUNBOOK.md`.

---

## A. Driver, gate, session safety (superproject, driver paused) — one session, Opus high

### A-1 The driver does not see a deleted or an added empty file — P1, S
- Where: `scripts/orchestrator/drive.py:146` (`changed_paths`): `paths = [e[2] for e in entries if len(e) == 3 and e[:2] != ["0", "0"]]`.
- Why: the filter for line-ending phantoms also drops a deleted empty file (`git diff --numstat` prints `0 0`). 50
  tracked files are empty (17 in the PyApp, most `__init__.py`). A session can delete one, the tree check passes, and
  the gate judges a tree that is not the commit. Confirmed in a scratch repository by the harness reviewer; line read.
- Change: add the paths of `git diff --name-only --diff-filter=ADT -z HEAD` to the result; keep the `0 0` filter for
  status `M` only. The nightly uses the same function.
- Done when: a test in `scripts/orchestrator/test_drive.py` shows a deleted empty tracked file and a staged new empty
  file are listed, and a file that differs in line endings only is not.

### A-2 Nothing stops a destructive cleanup command — P1, M
- Where: `.claude/settings.json` `permissions.deny` (28 git patterns, nothing else); the incident:
  `.tmp/orchestrator/questions/PYGP1-B18.md` (`find -name "*.db*" -delete` with an unset variable removed one tracked
  fixture and 15,489 ignored files).
- Why: `PYDM1-O01` asks the operator to put a copy of the real library at `PlantLibrary_PyApp/.tmp/pydm1/rtl-09/library.db`:
  the same command would delete it. Not denied today: `rm -rf`, `find … -delete`, `Remove-Item -Recurse`,
  `docker volume rm`, `docker compose down -v`, `docker system prune`, `git clean -xdf`, `git checkout .`,
  `git -C <x> reset --hard`, `git commit --amend`, and (for a driver session) `git push`.
- Change: (a) a second settings file `scripts/orchestrator/templates/settings.driver.json` that the driver passes with
  `--settings` (it already passes the deny list): the present list plus `Bash(git push*)`, `Bash(git commit --amend*)`,
  `Bash(git clean*)`, `Bash(git checkout .*)`, `Bash(git -C * reset --hard*)`, `Bash(docker volume rm*)`,
  `Bash(docker system prune*)`, `Bash(docker compose * down -v*)`, `Bash(docker compose * down --volumes*)`, each
  also for PowerShell; (b) a `PreToolUse` hook script `scripts/orchestrator/hooks/guard_delete.py` in that file, which
  refuses `rm -r`, `find … -delete`, `Remove-Item -Recurse` and `rmdir /s` unless every target is a literal path under a
  `.tmp/` folder of the session's repository, and refuses any such command that contains an unexpanded `$VAR`; (c) in
  `drive.py` `verify_files`: fail the step when a tracked file outside the step's own changes was deleted in the working
  tree (A-1 makes that visible).
- Done when: a driver test with the stand-in executable shows the hook refusing `find . -name "*.db*" -delete` and
  `rm -rf "$X/"`, and allowing `rm -rf .tmp/p/run-1`; the interactive settings keep plain `git push`.

### A-3 One git error on the main loop ends the driver for all lanes — P1, S
- Where: `scripts/orchestrator/drive.py:650` (`lane_problems`), `:1186` (`take_inbox`, `json.loads`), `:1266-1275`
  (`main` catches `KeyboardInterrupt` only). Read by the harness reviewer; not provoked.
- Change: catch per lane in `dispatch` and per file in `take_inbox`, log the error once per lane, go on; stop only when
  the same error stands for ten polls. Add `timeout=120`, `GIT_TERMINAL_PROMPT=0` and `GCM_INTERACTIVE=never` to the
  fetch and push calls (`drive.py:108-118`), and fetch a lane at most every five minutes.
- Done when: a test makes `git` fail for one suite and the other lanes still start their steps.

### A-4 A red driver gate leaves no output behind — P1, S
- Where: `scripts/orchestrator/drive.py:995` (`runs/<id>.gate.txt`, overwritten by the next run). `gates.tsv` has four
  red runs; no `*.gate.txt` contains `GATE RED`.
- Change: name the file `<id>_<time>.gate.txt`; on red also copy the suite's `.tmp/gate/record.json` beside it and put
  the red test ids into the `log.md` line.
- Done when: a red run followed by a green one leaves two files, and the log line names the red test.

### A-5 A finished step keeps `STACK` and `EMULATOR` while it queues for the driver's one gate slot — P1, S
- Where: `scripts/orchestrator/drive.py:501` (`self.gates = threading.Lock()`), locks released only in `work()`'s
  `finally` (`:764`). Measured: `AN1-B16` held its locks 12.7 min for a 26 s gate, `WD1-B18` 11.9 min for 70 s.
  `STACK` was held 87 % of the driver's time, and the Dashboard waited 6.3 h for it.
- Change: release a step's locks when its session has ended and its tree check has passed, except the Server's `STACK`
  (the stack runs from the Server's tree: `KEEPS`); take them again if a red check resumes the session. Two gate
  slots: one for the PyApp, one for all other suites.
- Done when: a driver test shows lane B starting its `STACK` step while lane A's gate still runs.

### A-6 A step that changes only package files runs all 1,717 PyApp tests — P1, S
- Where: `PlantLibrary_PyApp/scripts/gate.toml` step `pytest` (`paths = ["tests"]`); `scripts/gate/gate.py` has no
  selection. The plan acts `PY1-P01`, `-P02`, `-P03` cost 548 + 619 + 417 s of driver gate; `PYDM1-B51` changed package
  files only and met two flaky reds and two questions.
- Change: a key per gate step `skip_if_only = ["implementation/**", "*.md"]`; when every path of `base..HEAD` matches,
  the step is replaced by its `light` list (for the PyApp: `tests/test_batch_package_contract.py` and the hygiene
  tests). The gate prints "pytest: light (package files only)".
- Done when: a commit touching only `implementation/` gates in under a minute in the PyApp; a commit touching `app/`
  runs everything; `scripts/gate/test_gate.py` covers both.

### A-7 A question waits up to an hour for the supervising session — P1, S
- Where: `.tmp/orchestrator/log.md` (answers arrive at minute :22, the orchestrator's heartbeat); the operator's
  standing word: "For Questions choose the recommended option".
- Change: `drive.py run --answer-recommended`: when a question file's `Options:` line begins with an option marked
  "recommended", the driver answers with it at once, with the text "(a), the recommended option, taken by the driver
  under the operator's standing instruction of 2026-12-24; record it as a decision for review". Not for a question
  whose first line carries `[data]`, `[money]`, `[publish]`, `[volume]` or `[sign-off]`; the session template
  `templates/unattended.txt` tells the session to set that mark, and to end the step with the row open and a decision
  file instead of asking when only a sign-off is missing.
- Done when: a driver test with the stand-in shows a recommended question answered in the same poll and a `[sign-off]`
  question left waiting; `log.md` names both.

### A-8 Docker down or the nightly missing is noticed by nobody — P1, S
- Where: `_orchestrator_cr\STATUS.md` (Docker Desktop found stopped twice); `.tmp/orchestrator/nightly/` holds one
  night (2026-12-23); `scripts/orchestrator/nightly_baseline.txt` still lists three reds owned by `WGP1-P02`, done
  since 2026-12-23.
- Change: before a step that names `STACK`, the driver asks the API's `/api/v1/health/ready`; when it does not answer it
  runs the nightly's "start the stack's containers" act and waits; when that fails the step is not started and the log
  says so. When no nightly summary is younger than 26 h and no lane is busy, `run` starts `nightly` itself. Clean the
  three baseline lines if the first night shows them green.
- Done when: with the API stopped, a `STACK` step starts only after the containers are up (driver test with a fake
  health URL); a summary younger than 26 h exists each morning.

---

## B. Server — "the sync write path" and deletes (one plan line, then its batches) — Opus high

**Queue as** (PlantLibrary_Server `implementation/QUEUE.md`, first open line; needs `STACK` for the PostgreSQL legs):
`| todo | SV1-P02 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group B (B-1 to B-8) and areas/raw/05_code_server_contracts.md (SV-02, -04, -05, -06, -07, -10, -12, -13, -16, -17, -18, -21): two batches. First "sync write path": B-1 to B-5 with a PostgreSQL test leg in the stack tier. Second "deletes, limits, deploy defaults": B-6 to B-8. Risk H for both. Each row's validation names the failing case first. Place both lines before SV1-B00. |`

### B-0 (not a quick win, named here because it is P0) No plant type can have a picture
`app/api/routes/media.py:69` is the only place that creates an image, and it is the user's photo upload; `:44` answers
404 for any image that has no plant instance; the synced plant profile carries no image field. Planned as the feature
"Pictures everywhere" (area 7, runbook track F1), not as a quick fix.

### B-1 The pull cursor can skip a change for good — P0, M
- Where: `PlantLibrary_Server/app/api/routes/sync.py:531` (`SyncLogEntry.id > cursor`, ordered by `id`);
  `app/db/models/sync.py:28` (serial id). Read at the line; not yet reproduced on PostgreSQL.
- Why: an id is given at insert, the row is visible at commit. Push A takes id 100 and is still open, B commits 101, a
  client pulls and stores cursor 101: change 100 never reaches that device, without an error.
- Change: serialise the writers of one garden's log: `pg_advisory_xact_lock(<garden_id>)` (or `SELECT … FOR UPDATE` on
  the garden row) before the first `record_change` of a transaction; the enrichment worker, which writes to several
  gardens, takes the locks in id order.
- Done when: a stack-tier test with two PostgreSQL connections holds transaction A open, commits B, pulls, commits A,
  pulls again from the stored cursor, and receives A's change; it fails on today's code.

### B-2 A push operation answered "rejected" still changes the record — P1, S
- Where: `app/sync/registry.py:498` (`task.status = …` is assigned before `completed_at` is parsed at `:502`), `:567`
  (note body before note date); `app/api/routes/sync.py:445-458` returns `rejected` without undoing, `:519` commits.
  Reproduced by the reviewer on SQLite; lines read.
- Change: parse every value first, assign last (as `apply_instance_update` does), and run each operation in a savepoint
  (B-3) so that a rejected one leaves nothing.
- Done when: a test pushes a task update with `status: done` and a broken `completed_at`: the answer is `rejected`, the
  task is unchanged, the feed has no entry.

### B-3 One bad operation makes the whole push fail with 500 — P1, M
- Where: `app/api/routes/sync.py:496-520` (one transaction, no savepoint); `app/sync/registry.py:433-435` (`quantity`,
  `custom_name`, `personal_notes`, `is_favorite` taken unchecked). Reproduced: `quantity: null` beside one good
  location → 500, the location lost too; a client that resends its batch is stuck behind it.
- Change: `with db.begin_nested():` around `_apply_operation`; `IntegrityError`, `DataError` and `StatementError`
  become `rejected` with a reason; validate the four fields (integer ≥ 1, boolean, text length).
- Done when: the same push answers 200 with one `applied` and one `rejected`, on SQLite and on PostgreSQL.

### B-4 Two writers with the same base version both succeed — P1, M
- Where: `app/api/routes/sync.py:392` (read, compare, write; no row lock), `:460`; the REST PATCH and DELETE routes and
  `resolve_conflict` the same. `grep with_for_update|version_id_col app/` finds nothing.
- Change: take B-1's garden lock before the entity is read (one lock repairs both), or `version_id_col` on
  `SyncMixin.server_version` with `StaleDataError` mapped to a conflict.
- Done when: the two-connection test of B-1 has a second case: two updates with base version 5; one is applied, the
  other answers `conflict`.

### B-5 A plant first added by push brings no species record — P1, S
- Where: `app/api/routes/sync.py:219` calls `_ensure_profile_synced_to_garden` only; `app/api/routes/plants.py` also
  calls `_ensure_taxon_synced_to_garden`. Reproduced: the push feeds `plant_profile, plant_instance`; REST feeds
  `taxon, plant_profile, plant_instance`. Worth doing before the desktop's `PY1-B28` is used for real.
- Change: one shared function that logs taxon, then profile; used by both paths and by
  `scripts/backfill_sync_log_for_existing_rows.py`.
- Done when: a pushed first plant of a profile feeds taxon, profile, plant in that order.

### B-6 Deleting a plant leaves its tasks, notes, events and photos alive — P1, M
- Where: `app/api/routes/plants.py:381-392` (only the plant is marked deleted); `app/api/routes/tasks.py:99-107` and
  `dashboard_support.py:111-119` do not filter on a deleted plant. Reproduced: after the delete the task is still
  listed and the statistics say "0 plants, 1 overdue task". A deleted location leaves children pointing at it.
- Change: `delete_dependents` for `plant_instance` (tombstones for tasks, notes, events, images, tag links), used by
  REST and push; for a location: clear the children's parent. One migration that tombstones today's orphans.
- Done when: after deleting a plant, `tasks`, `statistics/summary` and the pull feed agree: no task of it is open, and
  the feed carries a tombstone per child.

### B-7 "Upload complete" is believed without looking; nulls answer 500; pull has no limits — P1, S each
- Where: `app/api/routes/media.py:102-104` (sets `downloaded` without a `head_object`); `app/api/schemas.py`
  (`PlantInstanceUpdate`, `CareTaskUpdate:234`: nullable types over NOT NULL columns → 500 on PATCH with null);
  `app/api/routes/sync.py:525-526` (`limit: int = 200` unbounded; `limit=0` never advances).
- Change: `head_object` in `complete`, 409 when missing, size limit; refuse null and `quantity < 1` with 422;
  `Query(ge=1, le=1000)` for `limit`, a maximum of operations per push, an index on `sync_log(garden_id, id)`.
- Done when: `complete` without an upload answers 409 (stack tier); PATCH with `quantity: null` answers 422;
  `pull?limit=0` answers 422.

### B-8 Deploy defaults — P1, S each
- Where: `deploy/Caddyfile:16-22` (the rule that blocks `/api/v1/metrics` is commented out, the comment at `:8` says it
  is not exposed); `app/core/config.py:14,23,58` (development defaults for the database URL, the S3 secret and the
  session key are accepted in production); `deploy/docker-compose.prod.yml:78` (no public object-store address, no
  JWKS address: photos and probably logins cannot work there, while the household install is right).
- Change: `respond /api/v1/metrics 403` in both Caddyfiles; a settings validator that refuses the defaults when
  `environment == "production"`; retire `docker-compose.prod.yml` in favour of the household install (git mv to
  `deploy/archive/` with a line in the README) or bring it to the same settings; bind the dev compose ports to
  `127.0.0.1`.
- Done when: the Server refuses to start in production mode with a default secret (unit test); `curl` to the metrics
  path through Caddy answers 403 (compose step of the real tier).

---

## C. PyApp — the gate (one plan line) — Opus high

**Queue as** (PlantLibrary_PyApp `implementation/QUEUE.md`, after the running step):
`| todo | PY1-P04 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group C: one batch "the gate sees the start and stops proving isolation one test at a time" with rows C-1 and C-2; risk M; place its line next. |`

### C-1 The offline start is asked of every batch and run by no gate step — P1, S
- Where: `PlantLibrary_PyApp/CLAUDE.md` ("No gate step runs it"); `PYDM1-B74`'s first offline start crashed with an
  access violation under a green gate; `scripts/startup_loop.py` already starts `app.main.main(["main.py","--offline"])`
  offscreen with its own app data.
- Change: a gate step `offline-start` in `scripts/gate.toml`: `{python} scripts/startup_loop.py --starts 4 --parallel 2 --library seeded --out {scratch}/offline-start`
  (the script sets the offscreen platform and its own app data per start and exits 1 when a start did not end well).
- Done when: the gate is red when `main.py --offline` crashes at start (proved once by a planted exception in scratch).

### C-2 Eleven test files re-run other tests one by one in child processes: 11 % of the gate — P1, S
- Where: `tests/test_app_data_isolation*.py` (11 files) and `tests/test_pytest_isolation.py`;
  `tests/test_app_data_isolation_phase11_plant_detail_view.py:1-8`; `.tmp/gate/pytest_durations.json`: 377 of 3,346
  CPU-seconds, the phase-11 file alone 121 s.
- Change: prove it for all tests at once: an autouse fixture in `tests/conftest.py` that fails the test during which a
  `plant_library.db*` appears under the sentinel `PLANT_LIBRARY_APP_DATA` folder the gate sets
  (`scripts/gate.toml:57`), plus one small test that plants such a write and expects the failure. Then remove the
  eleven listing files (they are this change's own orphans only in the sense of the rows that created them,
  `PY-V1-TEST-14`: the plan act amends that row's done-when).
- Done when: the planted write fails the run; the gate's pytest step is at least 40 s shorter at the same verdict.

---

## D. PyApp — the user's data is safe (one plan line) — Opus high

**Queue as** (PlantLibrary_PyApp `implementation/QUEUE.md`; it touches the files `PY1-B28` is changing, so after it):
`| todo | PY1-P05 | plan | opus | high | - | PY1-B28 | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group D (D-1 to D-7; sources areas/raw/05_code_pyapp_core.md PY-01, PY-02, PY-03, PY-11, PY-12, PY-14 and areas/01_unowned_findings.md F-GP3-1, U-PY-01, U-PY-09, F-GP3-4): two batches, first "pictures, backup, triggers" with D-1, D-3, D-5, D-6, then "pull and views tell the truth" with D-2, D-4, D-7; risk H; every row's test runs the real service over a temp library; place both lines before PY1-B08. |`

### D-1 Parallel image downloads overwrite each other: a picture under another author's name and licence — P0, S
- Where: `app/services/image_service.py:323-329` (`_next_base_name`: `max(existing) + 1`), called at `:235` before the
  files are written; `app/gui/workers/image_download_worker.py` runs three downloads at once. The reviewer ran three
  parallel stores: 10 of 10 profiles collided. Line read by the lead.
- Effect: several `plant_image` rows point at one file; deleting one image deletes the other's file.
- Change: name the files by the image's `sync_id` (or a UUID). A one-time check at start lists rows that share a path
  and marks them for a new download.
- Done when: a test stores three images in parallel through the real `ImageService` and finds three files with their
  own content; the three `_FakeImageService` classes (`tests/test_phase6_workers.py:134`,
  `tests/test_phase13_enriched_wizard.py:289`, `tests/test_phase11_plant_detail_view.py:300`) are replaced by the real
  service over a temp folder (they number by call count, which is why no test saw this).

### D-2 The pull moves its cursor past changes it could not apply; one cursor serves all gardens — P0, M
- Where: `app/services/sync_service.py` pull loop (`"Pulled change for %s %s failed to apply; skipping."`, then
  `state.last_pull_cursor = str(next_cursor)`; at `fea9084` lines 1379-1403, in the working tree of `PY1-B28` 1445-1469);
  `set_active_garden_sync_id` (`:258-262`) leaves the cursor as it is. Read by the lead.
- Effect: a change that raises, or whose parent is not there, is dropped for good with a log line while the user sees
  a successful sync. After a switch of gardens the pull starts at the other garden's position.
- Change: a local table of unapplied changes (type, id, payload, reason), retried at the start of each pull and when
  the missing parent arrives; their count in the sync summary. The cursor is stored per garden; the migration starts
  every garden but the active one at 0.
- Done when: a pull with one invalid and one parentless change keeps both, shows "2 waiting", and applies the second
  when its parent comes; a two-garden test pulls each garden's own changes after a switch.

### D-3 A backup taken while the app writes can be unrestorable; a restore is not atomic; no backup before a migration — P0, M
- Where: `app/services/backup_service.py:36-50` (manifest hash first, then the live file is zipped), `:72-84`
  (`copy2`, `rmtree`, `copytree`); `app/main.py:114` `run_migrations()`. The reviewer got one refused backup in three
  runs under concurrent writes. Lines read by the lead.
- Change: backup = SQLite's backup API into a temp file, hash and zip that copy, verify the ZIP, `os.replace` to the
  final name. Restore = extract beside the target, stop workers and sync, remove `-wal`/`-shm`, swap by rename, keep the
  old folders until the migrations pass. Start: when the library's revision is not the head, write a backup first and
  name it in the error; an unknown (newer) revision stops with one sentence.
- Done when: ten backups under a writing thread all restore; a restore interrupted after the extract leaves the old
  library intact; a failing test migration leaves a restorable backup.

### D-4 After "Keep server" the planner and open pages keep the old value, and the next edit writes it back — P0, M
- Where: `app/gui/views/settings_view.py:1828-1834` (`dialog.conflicts_resolved.connect(self.refresh_status)` only);
  seen in `SY1-B09` (finding `F-GP3-1`): moving the area afterwards queued the old position for the next sync.
- Change: one signal "library changed (entity kinds)" on the main window, emitted after a conflict is resolved and
  after a pull applied changes; every view reloads what it shows, the planner drops its loaded plan. No pairwise
  connections.
- Done when: a real-window test resolves a conflict from Settings with the planner open and finds the Server's value
  on the canvas and in the next outbox row.

### D-5 Your own photo never appears — P1, S
- Where: `app/services/image_service.py:131` stores no licence for a user photo, `:170-180` selects only rows with
  `PlantImage.license_name.isnot(None)`; `add_plant_wizard.py:1305`. Read by the lead.
- Change: the filter lets a user's own photo through (source kind, not licence text).
- Done when: a photo added on the plant page and one added in the wizard are in the gallery, over the real service.

### D-6 Libraries created before migration 0009 lost four of five triggers: a plant can be listed twice — P1, S
- Where: `app/db/migrations/versions/0009_sync_metadata.py:76` (`recreate="always"`); `app/db/repositories/image_repo.py:112-120`.
- Change: a migration that removes doubled previews and recreates `TRIGGER_DDL`; `set_selected_preview` unsets the
  siblings itself.
- Done when: a library upgraded from 0008 has the triggers of a new one and one preview per profile.

### D-7 Deleting a location leaves a care task with no plant or place, and its outline on the plan — P1, M
- Where: `app/db/repositories/location_repo.py:154-161` (`session.delete(location)` only), `task_repo.py:256` counts
  the orphan; the planner's own delete (`plan_repo.py:938`) removes the outline (findings `U-PY-09`, `F-GP3-4`, `GP-09`).
- Change: one delete rule in the repository, used by the Locations page and the planner: outline, tasks, a prompt that
  names what goes; a repair for outlines and tasks already orphaned.
- Done when: after a delete on either page no outline and no task of that location is left, and "due" counts agree.

---

## E. PyApp — plant facts are true (one plan line) — Opus high

**Queue as:** `| todo | PY1-P06 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group E (E-1 to E-7; sources areas/raw/05_code_pyapp_core.md PY-05 to PY-10, PY-15, PY-18): two batches, "licences, keys, search" with E-1, E-2, E-5, E-7 and "providers answer for the right plant" with E-3, E-4, E-6; provider tests use recorded real responses, not invented payloads; E-1 before row PY-V1-OPS-01; risk M. |`

### E-1 Provider keys are written to the log file — P1, S
- Where: `app/logging_config.py:201,222` (DEBUG, `urllib3` unfiltered); `app/providers/base_provider.py:424-431`
  (the raw exception is logged beside the redacted URL). Hidden today because the file handler is detached after the
  startup migrations; the open row `PY-V1-OPS-01` repairs the handler and switches the leak on.
- Change: `urllib3` at WARNING; log the exception type or a redacted text; a redaction filter on both handlers.
- Done when: a test with a dummy key, one good and one failed call, finds no key in the log file.

### E-2 The licence check accepts "no derivatives" and refuses every Creative Commons address — P1, S
- Where: `app/providers/normalizers.py:155-160` (substring match); `perenual_provider.py:206-208`;
  `image_service.py:29-32`. GBIF sends licences as addresses: 0 of 31 pictures of one species were usable.
- Change: one parser from name, address or provider number to a licence id with version; an explicit allowed list
  (ND and unknown refused); used by the four image providers, `ImageService` and `confidence_service`.
- Done when: a table test: ND and unknown refused; CC0, BY, BY-SA, BY-NC accepted as name and as address; a number
  does not raise. This comes before any upload of pictures to the Server (group H, feature "Pictures everywhere").

### E-3 Care data of another species; the best name match replaced by the weakest source — P1, S
- Where: `app/providers/trefle_provider.py:170-174` (`return matches[0]`), the same in `openfarm_provider.py:237`,
  `perenual_provider.py:216`, `usda_plants_provider.py:250`; `app/services/enrichment_service.py:1423-1430`.
- Change: search by scientific name first and accept a hit only if genus and species match the accepted name or a
  known synonym; per name keep the most confident record and merge ids and family from the others.
- Done when: a first hit of another species gives "not found"; the three-source case returns the World Flora Online
  id and the family.

### E-4 Dead and misread providers; a failed lookup counts as "no data" for 60 days — P1, M
- Where: `openfarm_provider.py` (host gone; the only source of companions); `wikidata_provider.py:19-49` (seven wrong
  property ids: a synonym can set "medicinal"); `trefle_provider.py:70-72` (values sit under `main_species`);
  `usda_plants_provider.py:503-505`; `wikidata_provider.py:326-329`, `inaturalist_provider.py:231-233,261-263`,
  `app/constants.py:38`.
- Change: remove OpenFarm; correct or drop the Wikidata ids; read `main_species`; map USDA toxicity; let an error
  reach the service (which records failures without caching); "not found" cached for days, not months.
- Done when: fixtures are recorded real responses; after a simulated timeout the next run asks again.

### E-5 Library search raises on ordinary input and finds nothing while typing — P1, S
- Where: `app/db/repositories/search_repo.py:511-524` (raw text into `MATCH`).
- Change: split into words, quote each, `*` on the last.
- Done when: `lav` finds lavender; `Lavender 'Hidcote'`, `rose-`, `l.`, `50%` return without an error.

### E-6 Keywords become safety facts — P1, M
- Where: `app/providers/normalizers.py:226-236` ("non-toxic" gives `is_edible = False`);
  `wikipedia_provider.py:257-266` (any toxicity section gives "toxic", "naturalized" gives "invasive").
- Change: no negative and no safety fact from a keyword: store the sentence as a note; set the field from structured
  sources only; a guessed value shows as "unconfirmed".
- Done when: the reviewer's cases give a note and an unset field.

### E-7 Times are UTC shown as local; "Any region" is sent as a region — P1, S
- Where: `app/gui/widgets/formatters.py:91-98`; `wizard/steps/step1_enter_name.py:261`.
- Done when: the sync line matches the wall clock; the providers get no region for "Any region".

---

## F. Garden planner — faults (three plan lines) — Opus high

**Queue as** (PyApp): `| todo | PYGP1-P01 | plan | opus | high | - | - | Amend Garden_Planner_V1 from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group F rows F-1 to F-5 (source areas/raw/05_code_garden_planner.md GP-01 to GP-03, GP-05, GP-07, GP-08, GP-10): one batch "the plan does what the hand did"; each row with an offscreen test over the real view and a temp library; risk M. |`
**Queue as** (Dashboard): `| todo | WGP1-P03 | plan | opus | high | - | - | Amend Garden_Planner_V1 from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group F rows F-1, F-6, F-7, F-8 (source areas/raw/05_code_garden_planner.md GP-01, GP-04, GP-06, GP-16): one batch; component tests for the rule, one live spec for the slow-link case; risk M. |`
**Server:** the rule of F-1 goes into `SV1-P03` (group I).

### F-1 The web saves an outline that crosses itself, and the desktop then raises on it — P0, M
- Where: `PlantLibrary_Dashboard/src/pages/garden-plan/tools/machine.ts:121-128` (counts points only);
  `PlantLibrary_Server/app/sync/plan_validation.py:127-135` (form only);
  `PlantLibrary_PyApp/app/gui/garden_plan/inspector.py:361` and `garden_list.py:80` call `geo.polygon_area`, which
  raises. Run by the reviewer with `[[-2,-2],[2,2],[2,-2],[-2,2]]`; the desktop line read by the lead.
- Change: web refuses at finish, vertex drag and insert (`isSimplePolygon` exists, `geometry/areas.ts:78`) with the
  desktop's words; the Server's `validate_shape` gets the same rule; the desktop's two callers show "no size: the
  outline crosses itself" and still open the Inspector; validity cases join the shared geometry vectors.
- Done when: the web cannot finish such an outline; the Server answers a pushed one with a rejection; the desktop
  opens and repairs one that is already stored.

### F-2 Desktop: an arrow-key nudge moves the wrong element; Ctrl+Z after a nudge undoes the step before it — P0, S
- Where: `PlantLibrary_PyApp/app/gui/garden_plan/tools.py:1611-1618` (`flush_nudge` moves the selection of the
  moment the timer fires, 600 ms later); undo at `view.py:379-382`. Run by the reviewer (a bed moved 0.5 m, with its
  plants, instead of the bench); line read by the lead.
- Change: the burst keeps its own targets and is flushed in `set_edit_selection`, on mouse press, before undo and
  redo, and before every other gesture.
- Done when: nudge A, select B at once: A moved, B did not; drag, nudge, Ctrl+Z gives the place after the drag.

### F-3 Desktop: Escape during a drag leaves the item drawn where it is not — P1, S
- Where: `tools.py:716-718`, `:507-515` (`_drag` cleared, positions and `_preview` not).
- Done when: after Escape every item is drawn at its stored place.

### F-4 Desktop: Delete removes a locked element; a plant dragged out of every area keeps its old area — P1, S
- Where: `tools.py:1957-2007` (`delete_selection` never reads `is_locked`; move does at `:1339`); `:1564-1566`
  (`if area is not None and …`). The web keeps a locked element and clears the area.
- Done when: Delete on a locked element says "Unlock it first"; the dragged-out plant reads "Not in an area" on both
  clients, with the case in the shared vectors.

### F-5 Desktop accepts edits the Server will always refuse — P1, M
- Where: `PlantLibrary_PyApp/app/services/garden_plan_service.py:566-606` (`_check`: outline and position pairs
  only); the Server's limits in `app/sync/plan_validation.py:315-359` (extent, 300 areas, 1,500 shapes, 500 points,
  text and size). A refused row stays `FAILED` for good.
- Change: the same limits in `_check`, pinned by shared cases in SharedContracts `api-examples/`.
- Done when: x = 500 m on a 20 m plan is refused on the desktop with the Server's words.

### F-6 Web: quick gestures snap back and overwrite each other on a slow link — P1, M
- Where: `PlantLibrary_Dashboard/src/pages/garden-plan/commands/useCommands.ts:249-253`; the payload is built from
  the cache at once (`canvas/useEditActions.ts`, `move`), the optimistic update only when the step's turn comes.
- Change: apply each step to a local optimistic aggregate at once, queue only the sending; on a failure rebuild from
  the last saved state plus the queued steps.
- Done when: with 600 ms per save three quick drags of one item end where the third ended, with no snap back.

### F-7 Web: Escape cancels only a plant drag; a shape's move, resize or rotate is still saved — P1, S
- Where: `canvas/PlanCanvas.tsx:1180` (read by the reviewer, not run).
- Done when: Escape in any drag sends nothing and restores the picture.

### F-8 Web: the plan's plant library shows 50 species and does not say so — P1, S
- Where: `panels/PlantPanel.tsx:33,92-94` (`LIBRARY_LIMIT = 50`, a request per typed character).
- Done when: "50 of n, search for more" or paging; a debounce; habit and spread come with the list.

---

## G. Dashboard — pages keep their data, the live gate stops lying, nothing typed is lost (two plan lines) — Opus high

**Queue as:** `| todo | WD1-P02 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group G rows G-1 to G-7 (source areas/raw/05_code_dashboard.md WD-01, WD-05, WD-06, WD-09, WD-11, WD-16 and areas/01_unowned_findings.md F-WD1-B10-12): two batches, first "the live gate tells the truth" with G-2 and G-3, then "pages keep what they have" with G-1, G-4 to G-7; both placed before WDM1-B36, whose sign-off they change; risk M. |`
**Queue as:** `| todo | WD1-P03 | plan | opus | high | - | WD1-P02 | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group G rows G-8 to G-11 (source areas/raw/05_code_dashboard.md WD-02, WD-03, WD-04, WD-12): one or two batches "the web loses and overwrites nothing"; risk H; each row with a component test and one live spec for the 409 path. |`

### G-1 A failed refresh throws good data away: Locations, Admin review, the garden plan, the Dashboard tiles, Settings — P1, M
- Where: the cause is one line, `src/api/garden.ts:100` (`isError: garden.isError || query.isError`; React Query keeps
  `data` after a failed refetch and sets the flag; read by the lead). Pages that hide everything on the flag:
  `pages/locations/LocationsPage.tsx:183-198`, `pages/admin-review/AdminReviewPage.tsx:420-473`,
  `pages/garden-plan/GardenPlanPage.tsx:702`, `pages/dashboard/DashboardPage.tsx:142` (the reviewer ran it: a tile
  showing 7 disappears), `pages/settings/SettingsPage.tsx:197-199`. The banner above says the data is still shown.
- Change: `useGardenScopedQuery` returns `isError` only when `data === undefined` and adds `refreshFailed`; the same
  rule on the two garden-plan queries and on `useProviderStatus`. Plants, Calendar, Statistics and Sources do it right.
- Done when: one parameterised test for all pages: load, fail the refetch, the rows are still there.

### G-2 Four live specs write into the first garden of an unordered list — P1, S
- Where: `e2e/live/dv-operations.spec.ts:439`, `dv-toast.spec.ts:163`, `qa-resilience.spec.ts:78` (`gardens[0]`,
  read by the lead), `dv-due-today.spec.ts:55`. The test account also holds other gardens; `dv-toast` PATCHes a plant.
- Change: every spec takes the seeded garden by name through one helper in `e2e/support/dv-live.ts`; a lint rule or a
  test fails a spec that reads `gardens[0]`.
- Done when: no spec reads the first garden; the helper fails loudly when the seeded garden is missing.

### G-3 Live gates go red on "refused connection" to port 5173: ten steps, about 22 minutes each — P1, S
- Where: `vite.config.ts` has no `server.host` and `package.json` runs plain `vite`, so the dev server (and
  `vite preview`) listens on `::1` only; `playwright.config.ts:37-38` uses `http://localhost:5173` (both read by the
  lead). The reviewer read the 11 failures in the traces still on disk: all are API calls in a burst of five or six;
  every answered request went to `[::1]`; `127.0.0.1:5173` is closed. Likely cause (medium confidence): one attempt to
  `::1` is lost now and then, Chrome tries the second address of `localhost`, finds it closed and reports that.
- Change: (1) confirm with one live spec in a loop and `--log-net-log` (keep `.tmp/wd1-b10`, `-b15-2`, `-b16-2`,
  `-b17-2`, `-b20` until then); (2) the server answers on both loopback addresses (a small Vite plugin that forwards
  `127.0.0.1:5173`, for dev and preview; not `host: true`; the address stays `localhost` because the login returns
  there); (3) `strictPort: true`; `server.watch.ignored` for `.tmp`, `test-results`, `e2e-report`; one warm-up request
  before the first spec; (4) until the cause is proven the gate reruns a red live case once by itself when its only
  error is `ERR_CONNECTION_*` on 5173, and records it.
- Done when: the net log names the first error; 300 live navigations in a row show no refusal; a planted refusal is
  rerun once and recorded.

### G-4 At 1280 px a task title is squeezed to 25 px — P1, S
- Where: `src/pages/pages.css:75` (the cause of `U-WD-02` and `F-WD1-B17-08`: Calendar day detail, Dashboard task rows).
- Done when: the title keeps at least 12 characters per line at 1280 px in both places; the capture test checks it.

### G-5 Add plant asks for the name and then forgets it — P1, S
- Where: `src/pages/plants/AddPlantWizardPage.tsx:212` (step 1 `name`), `:221` (`customName: ""`), `:215`
  (`manual.displayName: ""`); read by the lead. Five steps later the plant is "Unnamed plant".
- Change: the first time Garden details opens, the name is step 1's text when it differs from the species' names; the
  manual profile's common name starts with it; the two help texts that contradict each other are one contract text.
- Done when: type a name in step 1, finish without touching step 4: the plant carries the name.

### G-6 "Search your plants" finds no plant by its species — P1, S
- Where: `src/pages/plants/plants-queries.ts:237` (`row.name.toLowerCase().includes(needle)`); the reviewer ran it:
  two tomatoes, "tomato" finds 0.
- Change: match name, common name, scientific name and location, ignoring case and accents (all are in the row).
- Done when: the test with an unnamed and a named plant of one species finds both.

### G-7 One render error or a mistyped address replaces the whole app with a developer page — P1, S
- Where: `src/app/router.tsx:67-108` (no `errorElement`, no `path: "*"`; grep by the lead finds none).
- Done when: a planted render error shows "This page could not be shown" inside the shell with Try again; an unknown
  address shows a not-found page with links.

### G-8 Typed text is lost without a question on a sidebar click, Ctrl+K or an ended session — P1, M
- Where: no `useBlocker` in `src/`; `beforeunload` only in `AddPlantWizardPage.tsx:249`; `components/SidePanel.tsx`
  asks only on its own Cancel.
- Change: one `useUnsavedGuard(dirty, subject)` (react-router `useBlocker` plus `beforeunload`) used by `SidePanel`
  and Add plant; on a 401 the draft waits in `sessionStorage` for the return.
- Done when: with a half-written note every way out asks once; after a forced sign-in the text is back.

### G-9 Switching the garden keeps old forms and filters and can save into the wrong garden, also from a second tab — P1, M
- Where: `src/app/Shell.tsx:286` (`<Outlet />` not keyed by garden); `src/api/garden.ts:21-55` (the choice is read
  from `localStorage` at every render, no `storage` event); `garden-plant-queries.ts:351,433` (Retry and Undo use the
  garden of the moment). Read, not reproduced in a browser.
- Change: `<Outlet key={gardenId} />`; the switch runs through the guard of G-8; garden-bound address parameters are
  dropped on a switch; the tab holds its garden in `sessionStorage`; every mutation carries its `gardenId`.
- Done when: a live spec with two tabs: a form begun in garden A is never saved into garden B.

### G-10 The web overwrites newer changes from phone and desktop without a word — P1, M
- Where: `src/pages/garden-plant/garden-plant-queries.ts:182,303`, `src/pages/locations/locations-queries.ts:182,231`:
  none sends `ifMatch` (only `src/api/gardenPlan.ts:67,81` does; grep by the lead). The Server accepts it for plants
  and locations and answers 409.
- Change: send the version the panel was opened with; on 409 keep the panel and show both values, "Keep mine" or
  "Use theirs", as the planner does. Notes and tasks follow when the Server gives them a version.
- Done when: a live spec changes a plant by API while the panel is open: the save asks, nothing is lost.

### G-11 Conflicts can be decided without seeing what would change — P1, M
- Where: `src/pages/admin-review/admin-review-queries.ts:99-118,170-172` (labels for three record types only); the
  Server raises conflicts on more (`app/sync/registry.py:955-1050`: planting date, location, position, notes, plans,
  shapes, tags). A note conflict reads "Fields that differ: none" with "Apply the incoming change" enabled.
- Change: label every mutable field; ids shown as names; an unlabelled field shows as "Other field: {name}" with both
  values; never "none" while the payload holds a field. A test walks the contract's field list.
- Done when: a note, a plan and a location-parent conflict each show both values.

Not a quick win, planned with the household release (`MASTER_RUNBOOK.md`): the household setup has no way to serve
the Dashboard, and the guide names an "API base" setting that does not exist (`WD-10`; Server
`deploy/SETUP_GUIDE.md:110`).

---

## H. AndroidApp — sync writes, the session, the flaky tests, the first pictures (two plan lines) — Opus high

**Queue as:** `| todo | AN1-P02 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group H rows H-1 to H-7 (sources areas/raw/05_code_android.md AN-04, AN-05, AN-08, AN-11 and areas/01_unowned_findings.md U-AN-01, U-AN-02, F-B44-01, F-B45-01, F-B44-02; areas/04_harness.md HA-GPU): two batches, first "the gate is steady and the device is fast" with H-6, H-7 placed next, then "what I do on the phone arrives" with H-1 to H-5; risk M. |`
**Queue as:** `| todo | AN1-P03 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md row H-8 (source areas/raw/05_code_android.md Part A slice S0, AN-01, AN-15): one batch "the phone shows the photos the server has"; no contract change; proof on the emulator against the seeded stack with a real JPEG; risk M. |`

### H-1 Undoing a synced task completion never clears it on the Server — P1, S
- Where: `core/sync/…/PayloadJson.kt` (`decode` drops JSON nulls: `mapNotNull { … takeIf { it != JSONObject.NULL } }`,
  read by the lead); the Server changes `completed_at` only when the key is present (`app/sync/registry.py:499`).
- Done when: after an undo on the phone and a sync the Server's task is open with no completion time (stack test).

### H-2 A new plant and an edit to it, both waiting, go up as two changes and the edit conflicts with yourself — P1, M
- Where: `core/sync` push; `QueuedUpdatesTest.anEditBehindAPendingCreate_…`.
- Change: an update behind a pending create is folded into the create's payload; behind a sent create it takes the
  version the create's answer gave.
- Done when: create, edit, sync: one record with the edit, no conflict.

### H-3 A write and its sync entry are two steps: a crash between them loses the change without a word — P1, M
- Where: `core/data/…/FieldActionsRepository.kt:195` then `:205`, `:249` then `:256`; `PlantInstanceRepository.kt:55`
  then `:76` (read by the lead); `docs/repository_plan.md:18` calls it self-healing, which is not true for a create.
- Change: both in `db.withTransaction` (as `OutboxChangeRepository.kt:173` does); at start, enqueue a create for rows
  with `serverVersion = 0` and no outbox entry; correct the document.
- Done when: a test that fails the enqueue finds no row written; the repair finds a planted orphan.

### H-4 An ended session is not reported as "sign in again" — P1, S
- Where: `core/network/…/AuthorizationInterceptor.kt:23` (the first `freshAccessToken()` is outside the `try` that
  maps a refused refresh; read by the lead). A log out on one phone ends the sessions on the others
  (`D-2026-12-23-07`), so the case is common.
- Done when: `TokenRefreshScenarioTest` with an expired token and `invalid_grant` gives `SignInExpired`.

### H-5 Search finds no scientific name and no place; a photo can come only from the in-app camera — P1, S
- Where: `feature/plants/…/PlantsViewModel.kt:137-143`; `feature/addplant/…/CameraCaptureScreen.kt` (no
  `PickVisualMedia`).
- Done when: `PlantsFilterTest` finds a plant by scientific name and by place; an emulator run adds a picture from
  the system photo picker to a plant.

### H-6 Three device tests hang or fail now and then — P1, S
- Where: `core/sync/src/androidTest/…/SyncPolicyTest.kt:134-139` (teardown can deadlock: one hour of gate);
  `app/src/androidTest/…/SettingsAccountTest.kt` (5 s wait for a 10 s job; the keyboard moves the button).
- Change: the teardown waits for the cancelled pass before `close()`; the settings test waits on the job's state and
  closes the keyboard first; the gate's device step gets a time limit of its own.
- Done when: each of the three passes 20 times in a row on the emulator.

### H-7 The test emulator renders on the CPU: all four of its cores while anything moves — P1, S
- Where: `scripts/run_headless_tests.ps1:119`, `scripts/start_gui_emulator.ps1:51` (`"-gpu", "swiftshader_indirect"`).
  Measured by the lead on this machine (`areas/04_harness.md`, HA-GPU): with `-gpu host` the emulator uses the
  RTX 5070 Ti without a window: 1.43 instead of 3.97 cores while scrolling, frames 20 ms instead of 42 ms.
- Change: `-gpu host` as the default, a parameter `-Gpu swiftshader_indirect` as the fallback; the evidence header
  records the renderer. In the same batch: capture three pages in both modes and compare; if they differ by more
  than anti-aliasing, the capture rows keep the software renderer and everything else uses the card.
- Done when: the scripts start with the card by default and the comparison is in the batch's journal. The skill's
  line (`.claude/skills/android-validation/SKILL.md:84`) follows in group J.

### H-8 The phone shows no photo the Server has: grey squares after 14 days or on a new phone — P1, M
- Where: `core/data/…/repository/MediaRepository.kt:66-71` (`ofPlant.filter { it.localFilePath != null }`);
  `feature/addplant/…/DraftScreen.kt:135-154` (inbox photos are never drawn); server photos are blank offline though
  they are in the disk cache (`AN-15`).
- Change: slice S0 of "Pictures everywhere": the list, Today, Tasks and the inbox draw the chosen image through the
  signed address when no local file exists, with the disk cache used offline. No contract change.
- Done when: reinstall, sign in, sync: a photo taken before is in the list, on Today and on the plant page; in
  airplane mode it is still there.

---

## I. Server — reads tell the truth (one plan line) — Opus high

**Queue as** (after `SV1-P02`'s batches, same files in part):
`| todo | SV1-P03 | plan | opus | high | - | SV1-P02 | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group I (I-1 to I-3; sources areas/01_unowned_findings.md CC-79, F-WD1-B16-11 and QUICK_WINS F-1): one batch; risk M. |`

### I-1 A deleted plant's open tasks are still listed and counted — P1, S
- Where: `app/api/routes/tasks.py` `list_tasks`, `app/api/routes/dashboard_support.py:111-120` (no filter on
  `PlantInstance.deleted_at`); `app/sync/registry.py:896` does not cascade. The web shows "1 task due today" above an
  empty list (`WD1-B17`, `CC-79`). Belongs with B-6 (delete dependents).
- Done when: after a plant delete its tasks are in no list and no count, and the pull carries their tombstones.

### I-2 Locations and gardens come in no fixed order — P1 with I-1, S
- Where: `app/api/routes/locations.py:138` (no `order_by`); the gardens list. The location tree reshuffles between
  loads, and tests that take "the first garden" hit a different one (G-2).
- Done when: both lists are ordered by name, then id.

### I-3 The Server accepts an outline that crosses itself — P0 with F-1, S
- Where: `app/sync/plan_validation.py:127-135`.
- Done when: a pushed self-crossing polygon is rejected with the reason the clients show.

---

## J. Superproject — small text and register fixes (in the session of group A, or one after it)

### J-1 Two questions for the operator are on no list — P1, S
- Where: `rework/REGISTER_open-questions_2026-12-22.md` says none is open. Open are: (1) "Re-enrich" can send plant
  text to the Claude API when AI gap fill is on, without saying so at the button (`PlantLibrary_PyApp` package
  `STATE.md:87`, from `PYDM1-B55`); (2) whether ticking "Water" on the phone records a watering (`AN1-B16`;
  `ADM1-B45` left the tick out).
- Change: two lines on the page, ids after a search from `Q-C2-840` on. The lead's recommended answers: (1) the
  button names it and asks once per library, off by default as now; (2) yes, a tick records a watering event with
  undo. Both are product behaviour: the operator's.
- Done when: both are listed with their recommended option.

### J-2 Skill text a headless session must break — P1, S each
- Where and change: `areas/02_skills.md`, `SK-01` (JDK path in `android-validation`), `SK-02` ("GUI steps are human
  steps" and three recipes that do not exist in `verify-stack`), `SK-03` (a foreign red has no ending the driver
  accepts in `run-batch`), `SK-13` (the plan auditor looks for doubled ids in the old file only), and the emulator
  line of H-7. Each is one edit once the suites stop holding copies (`MASTER_RUNBOOK.md` step `SUP-2`); done before
  that, each edit is seven commits.
- Done when: the four passages are gone and `check_harness_parity.py` passes.

---

## K. PyApp — a click reaches the right record (one plan line, first in the lane) — Opus high

**Queue as** (PlantLibrary_PyApp `implementation/QUEUE.md`; GUI files only, none of them touched by `PY1-B28`; before
`PY1-B00`, whose walkthrough uses these paths):
`| todo | PY1-P07 | plan | opus | high | - | - | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group K (K-1 to K-6; source areas/raw/05_code_pyapp_gui.md PG-01 to PG-05, PG-14, PG-16, PG-29): one batch "a click reaches the right record", risk H, placed first of all open PyApp lines; every row is proved on the real MainWindow over a temp library whose profile and instance ids differ. |`

### K-1 "Open plant" on Locations and in the Calendar opens a different plant — P0, S
- Where: `app/gui/views/locations_view.py:276` emits `(profile_id, instance_id)`; `app/gui/views/calendar_view.py:1297`
  emits `(0, instance_id)`; both are connected (`main_window.py:570`, `:542`) to
  `_on_plant_activated(self, instance_id, profile_id)` (`:1059`), which the plant list calls with
  `(instance_id, profile_id)` (`plant_list_view.py:1506`). Lines read by the lead; run by the reviewer ("Plant-of-08"
  opened "P03").
- Effect: as soon as the two ids differ, another plant's page opens, and a note, event, task or edit made there goes
  to another record.
- Change: one small `PlantRef(profile_id, instance_id)` object for every `plant_activated` signal; the shell looks
  the profile up when only the instance is known.
- Done when: a test on the real `MainWindow` opens a plant from each of the five emitting views and finds that
  plant's page.

### K-2 Opening a species selects an unrelated garden plant; toolbar Edit, Delete and Refresh act on it — P0, S
- Where: `app/gui/views/plant_list_view.py:1510` (`_on_app_selection_changed(self, entity_id, _entity_type)`: the
  type is ignored), `:1862`, `:1528` (writes the found row back to `AppState`), `:1875`. Run by the reviewer: profile 2
  opened from Search, toolbar Edit opened "Plant-of-07". The same cause reduces "Select all" to one row (`PG-14`).
- Change: compare (type, id) everywhere; never write back to `AppState` while the program sets the selection; keep
  the set of selected ids over a reload.
- Done when: the reviewer's two cases pass as tests; Select all after a row click selects all.

### K-3 Editing a garden plant writes old values over newer ones and sends them to the Server — P0, S
- Where: `app/gui/dialogs/edit_instance_dialog.py:320` (`update_instance(id, **values)` with all twelve fields, from
  the copy the page loaded); `main_window.py:1741` (`_on_sync_finished` does not reload the open page);
  `dialogs/location_dialog.py:284-286` the same. Run by the reviewer: the phone's quantity, bed and note were gone
  after a rename on the desktop.
- Change: read the record again when the dialog opens; write only the fields the user changed (as
  `edit_profile_dialog.py:326` does); a `None` from `update_instance` is an error, not "Garden instance updated.".
- Done when: pull a change, rename on the still-open page: the pulled fields are intact and the outbox row holds
  the name only.

### K-4 "Create manually" after a search saves the new plant as the searched species — P0, S
- Where: `app/gui/wizard/add_plant_wizard.py:365` `_go_manual_from_step_one_now` clears matches and images, not
  `profile_data`; `_prepare_manual_profile_defaults` starts with `if not self.wizard_state.profile_data:`.
- Done when: search "Acer palmatum", Back, type another name, Create manually: step 3 shows the typed name and an
  empty profile.

### K-5 A page opened for a deleted plant shows the previous plant; half-typed text follows to the next plant — P1, S
- Where: `app/gui/views/plant_detail_view.py:1515` (`_reload` returns and leaves the old content), `:380`
  (`load_selection` does not clear the note and event fields).
- Done when: the page shows "This plant no longer exists"; text typed for plant 1 is never in plant 2's box.

### K-6 Nothing tests that a click in one view arrives as the right record in another — P1, M
- Where: the view tests stub the shell (`PG-29`; belongs to row `PY-V1-TEST-03`).
- Change: one test module on the real `MainWindow` over a temp library with ids that differ: open, edit, delete,
  complete from every view that offers it.
- Done when: the module fails on today's code at K-1 and K-2 and passes after them.

---

## L. PyApp — the wizard, the list, sync words (one plan line) — Opus high

**Queue as:** `| todo | PY1-P08 | plan | opus | high | - | PY1-P07 | Amend System_V1_Implementation from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group L (L-1 to L-7; source areas/raw/05_code_pyapp_gui.md PG-06 to PG-08, PG-10 to PG-13, PG-15, PG-17 to PG-19, PG-23): two batches, "the wizard keeps what was typed" with L-1 and "list, sync words, settings" with L-2 to L-7; L-6 is built together with D-4 of group D (one refresh signal); risk M. |`

### L-1 The Add wizard loses what the user typed — P1, S each
- Where: `app/gui/wizard/add_plant_wizard.py` (`_back_from_garden_details`, `_handle_step_indicator_click` leave
  step 5 without `store_state`; `_handle_image_candidates_ready` rebuilds the image step while it is open;
  `_apply_selected_match_and_begin_enrichment` replaces `profile_data` as a whole), `wizard/steps/step4_choose_images.py`.
- Effect (run by the reviewer): nickname, notes, dates and location are empty after Back and Next; a photo added
  while the search runs disappears when results arrive; typed facts are replaced by the provider's and still saved as
  "confirmed by you"; "Dog " + a result + "rose" becomes "Dogrose".
- Change: one place stores the current step before every change of step; new candidates are added, not rebuilt;
  dirty fields and the focused field are never overwritten; signals of a worker that is not the current one are ignored.
- Done when: the reviewer's four cases pass as offscreen tests over the real wizard.

### L-2 The plant list sorts only the first 100 rows and ends at 1,000 without a word — P1, S
- Where: `app/gui/models/plant_list_table_model.py:99` (`FETCH_CHUNK = 100`); `views/plant_list_view.py:1572,1606`
  (the proxy sorts the loaded rows only), `:740` (`PAGE_SIZE = 1000`).
- Done when: 260 plants sorted by planting date show the newest first; a full page says "1,000 of n".

### L-3 The search box removes the space between two words — P1, S
- Where: `app/gui/main_window.py:924-926` (the stripped text is written back into the box that has the focus).
- Done when: "rosa canina" typed with a pause stays two words; both boxes use the same short delay.

### L-4 "Sync complete." is shown when nothing was synced — P1, S
- Where: `app/gui/main_window.py:1747` (read by the lead): offline skip and four refused changes both toast green.
- Done when: "Sync skipped: offline" and "4 changes were not accepted" with a way to Settings.

### L-5 Provider setup turns switched-off providers on again, then Settings writes its stale list back — P1, S
- Where: `app/gui/dialogs/provider_setup_dialog.py:283`; `views/settings_view.py:822,884`.
- Done when: a provider switched off stays off after the setup dialog; Settings saves only rows that changed.

### L-6 No common refresh; the close waits for no worker — P1, M
- Where: `app/gui/views/plant_detail_view.py:1610` (every `_reload` makes all ten views refresh: 2.3 to 2.9 s per
  plant page at 600 plants); `main_window.py:1741,1799,1857`; `main_window.py:416` `closeEvent`
  (`workers/worker_thread.py:58` `wait_for_running` is called by tests only; `_commit_pending_delete()` runs before
  the "Discard?" question); resolving a field conflict starts a download from all providers
  (`plant_detail_view.py:2330`).
- Change: the one "library changed (kinds)" signal of D-4, emitted by every write and after a sync; views refresh
  when shown; the close cancels or waits for each worker in the order of the reviewer's table
  (`05_code_pyapp_gui.md`, Notes 2).
- Done when: opening a plant page refreshes nothing else; after a sync the open page is current; closing during a
  sync, an export and a list load ends the process with code 0.

### L-7 CSV files from Excel fail without a message; Sources rebuilds its job list every 5 s for good — P1, S
- Where: `app/gui/main_window.py:2142`, `app/services/import_service.py:63` (`utf-8`, no BOM handling; an umlaut
  raises unseen); `views/sources_view.py` (`PG-23`).
- Done when: "CSV UTF-8" and Windows-1252 files import, a bad file says why; the job list rebuilds only on a change.

---

## M. PyApp — screens that cannot be read (one plan line, before the capture batches) — Opus high

Seen in the audit's own screenshots (`screens/desktop/`, index `INDEX_desktop.md`), each checked there by a measure.

**Queue as:** `| todo | PYDM1-P02 | plan | opus | high | - | - | Amend Design_Migration_V1 from G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/QUICK_WINS.md group M (M-1 to M-6; sources screens/desktop/INDEX_desktop.md GUI-D-01 to GUI-D-07, GUI-D-11, GUI-D-26 and areas/raw/05_code_pyapp_gui.md PG-09 and areas/01_unowned_findings.md U-PY-03, U-PY-04, U-PY-13, U-PY-14): one or two batches placed before PYDM1-B57 and PY1-B10, so that their captures show repaired screens; each row closes with an offscreen capture at 1600x1000 and 1280x800 in both themes; risk M. |`

### M-1 Step 5 of Add plant cannot be read at the wizard's own size — P1, S
- Where: the garden-details step needs 1,033 px of height in a 900 × 640 window and has no scroll area: labels and
  fields lie over each other (`wizard_add_plant__step5_garden__light.png`, seen by the lead).
- Done when: every field is readable at 900 × 640; the step scrolls.

### M-2 The plant page's Overview and Quality tabs are crushed instead of scrolling — P1, S
- Where: `app/gui/views/plant_detail_view.py:840` (Care and Garden have a scroll area, Overview has none), `:1502`,
  `widgets/missing_fields_widget.py` (`plant_detail_overview__full__light.png`: the care strip is cut; still crushed
  at 1920 × 1032).
- Done when: both tabs scroll and show every field at 1280 × 800.

### M-3 Save, Apply and Delete in most dialogs look like Cancel — P1, S
- Where: `app/gui/widgets/dialog_scaffold.py:118-130` (the `variant` property is set after `addButton`, the style is
  not applied again; read by the lead). This is the cause of `U-PY-03`; disabled buttons look enabled (`U-PY-04`,
  `resources/styles/light.qss:591`).
- Done when: the primary button is green and a delete red in every scaffold dialog, in both themes, by a pixel check.

### M-4 Buttons overlap across table rows — P1, S
- Where: `app/gui/views/admin_review_view.py` (Data conflicts, Missing data; only one table calls
  `resizeRowsToContents`, `:800`), `dialogs/sync_conflict_list_dialog.py`: rows 30 px, buttons 44 px.
- Done when: no button reaches into the next row in the three tables.

### M-5 The calendar does not show today; the plant header loses its words at 1280 px — P1, M and S
- Where: `app/gui/views/calendar_view.py` (bloom periods take the height: three weeks at 1600 × 1000, one at
  1280 × 800); the header card of `plant_detail_view.py` ("Delete garden instance" reads "garden in").
- Done when: the month shows all its weeks or scrolls to today; the header's actions fit or fold into a menu.

### M-6 The window takes 17 s to open with 600 plants — P1, M
- Where: `app/gui/views/statistics_view.py:111`, `views/calendar_view.py:855` build a row of widgets per flowering
  plant also while hidden; `main_window.py:343` `_apply_theme` then styles each (11 of the 17 s; measured offscreen
  by the reviewer on the shared machine).
- Change: build those rows when shown; paint the bloom rows in one widget; apply the theme before the views exist.
- Done when: the start with the 600-plant library is under 3 s on this machine, and a theme change under 1 s.

---

## N. Look — the shell that scrolls away, counts that disagree (plan lines in `areas/06_gui.md`)

The plan lines `SC1-P03` (five changes to the shared design contracts), `WDM1-P02` (web look) and `ADM1-P02` (phone
look) are written out in `areas/06_gui.md` sections 5 and 6. The two P1 among their rows:

### N-1 Web: Settings, the garden, the connection state and Sign out lie below the fold; navigation scrolls away — P1, S
- Where: `PlantLibrary_Dashboard/src/components/components.css:1214` (`.shell__sidebar`), `:1261`
  (`.shell__nav-group--pinned { margin-top: auto }`), `:1389` (`.shell__toolbar`): nothing sticks and the sidebar is
  as tall as the document. Measured in the audit's screenshots: Settings at y = 946 on the Dashboard, 5,063 on Plants
  with 72 plants (`GUI-W-01`; `WD-17`; `U-WD-03`).
- Change: the sidebar is `position: sticky; top: 0; block-size: 100dvh` with its own scroll; the toolbar sticks.
- Done when: at 1440 × 900 and 1024 × 768 Sign out is visible on every page without scrolling, in the page captures.

### N-2 The same garden has 72 plants on three pages and 229 on two others — P1, M
- Where: web Dashboard, Plants, Statistics count records; Locations and Garden plan sum the quantity (`GUI-W-04`);
  the desktop shows 30, 147, 137, 150 and 139 for one library (`GUI-D-28`: status bar, Locations, plan header, plan
  list).
- Change: one meaning in the page contracts' copy keys ("n plants" counts records; pieces are "× n" or "n pieces"),
  then each client follows (rows in `SC1-P03`, `WDM1-P02`, `PYDM1-P02`, `ADM1-P02`).
- Done when: one fixture garden shows the same number under the same word on every page of every client.

---

## Changes to this file

- 2026-12-24 14:48 first set: groups A (8 orders), B (8), C (2).
- 2026-12-24 15:02 second set: groups D (PyApp data, 7), E (PyApp plant facts, 7), F (garden planner faults, 8),
  G (Dashboard, 4), H (AndroidApp, 8), I (Server reads, 3), J (superproject, 2). New plan lines: `PY1-P05`, `PY1-P06`,
  `PYGP1-P01`, `WGP1-P03`, `WD1-P02`, `AN1-P02`, `AN1-P03`, `SV1-P03`. `SV1-P02` (group B) is already queued by the
  orchestrator (Server `fdb45ac`).
- 2026-12-24 15:12 group G rewritten from the Dashboard code review: the cause of the emptied pages is one line (G-1),
  the refused connections have a likely cause (G-3, the dev server listens on `::1` only), seven new orders (G-5 to
  G-11), new plan line `WD1-P03`. `WD1-P02`'s note changed: if it was queued from the 15:02 text, replace its note.
  Still to come: the desktop GUI code review.
- 2026-12-24 15:18 groups K, L, M from the desktop GUI code review and the audit's desktop screenshots: five P0 (a click
  opens or edits another plant: K-1 to K-4), new plan lines `PY1-P07` (first in the PyApp lane), `PY1-P08`,
  `PYDM1-P02`. Order in the PyApp lane: `PY1-P07`, then `PY1-P05` (D), `PY1-P04` (C), `PYGP1-P01` (F), `PY1-P06` (E),
  `PY1-P08` (L), `PYDM1-P02` (M), then the V1 block. All reviews are in; later changes to this file will be small.
- 2026-12-24 15:20 group N (two look orders; the plan lines `SC1-P03`, `WDM1-P02`, `ADM1-P02` are in `areas/06_gui.md`).
