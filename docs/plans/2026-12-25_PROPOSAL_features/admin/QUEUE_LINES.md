# Queue lines for the Administration (feature FA)

Plan lines in the form of a suite's `implementation/QUEUE.md` (eight cells, nine pipes, no `|` in a note). Each starts
one session that calls `plan-batch` and writes the batches. The design they plan from is
`G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md`; the decisions are `DECISIONS.md` beside it.

**How to use them.** Add a line to the suite's queue in a commit of that suite ("queue: <ids> from the design of the
Administration of 2026-12-24"), while no step of that suite runs. A line is added only when

1. its "Queue when" holds, and
2. every id in its `requires` stands in a queue already (the driver calls an unknown id a dead end), and
3. its prefix is in that suite's `scripts/gate.toml` `[records]`. On 2026-12-24 that is true of `SY2` and `SC2` only;
   `SV2`, `WD2`, `AN2` and `PY2` come with the lines `SV1-P05`, `WD1-P04`, `AN1-P05` and `PY1-P12` of the master
   runbook (`docs/plans/2026-12-24_PROMPTS_master-runbook.md`, section 6). None of those four stands in a queue yet.

Ids begin at 61 in each prefix: the runbook's lines are below 20, FEAT-PL-ORDER's are 20 to 30, the ideas' are 31 on,
the driver's own 51 on. No line holds a lock: a plan act reads and writes files; each note says which lock its batch
lines take. The model is Opus 5.6 at high; at xhigh where sign-in, the gate, an administrator's right, a refusal that
every app meets, or a job that deletes is planned (`DECISIONS.md` R-A47). No Fable line.

**Checked** with the driver's own parser (`scripts/orchestrator/suites.py`, `parse_queue`, imported, nothing started):
see the end of this file.

## Order

| Group | Lines | When |
|---|---|---|
| A: now | `SY2-P61`; then `SC2-P61` (the design step), `SC2-P62` (what every app meets) | `SY2-P61` at once; the two others when it stands in the queue |
| B: the ground, **before self-registration** | `SV2-P61` (FA-S0) | as soon as the Server's V2 package exists; before FEAT-PL-ORDER's line for its slice `A-1` |
| C: out means out, and the door | `SV2-P62` (FA-S1, FA-S2); the first batch of `AN2-P61` and of `PY2-P61` (the sentences) | when the batches of `SV2-P61` are built |
| D: see | `SV2-P63`, `SC2-P63`, `WD2-P61` (FA-S3) | after group C; the backup line after the ideas' `SV2-P34` |
| E: act | `SV2-P64`, `WD2-P62` (FA-S4) | after group D and FEAT-PL-ORDER's slice `A-1` |
| F: limits | `SV2-P65`, `SC2-P64`, `WD2-P63`; the second batch of `AN2-P61` and `PY2-P61` (FA-S5) | after group C and the photo batches of `SV1-P05`; may run beside D and E |
| G: leave | `SV2-P66`; the second half of `WD2-P63` (FA-S6) | after group E, the ideas' `SV2-P39` (N15) and FEAT-PL-ORDER's slice `G-2` |
| H: tell, and many | `SV2-P67`, `WD2-P64`; the third batch of `AN2-P61` and `PY2-P61` (FA-S7) | after group E |

After group D the operator's three questions are answered. A household is served after group E.

## Workspace

- **`SY2-P61`**. Queue when: now. Place: behind `SY2-P31` if that line is queued, else behind the last `SY1` plan line.

  ```
  | todo | SY2-P61 | plan | opus | high | - | SY1-P04 | Take the design of the Administration (feature FA, written 2026-12-24 for the operator's order of an admin section) G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md into the V2 program. (1) Record the decisions R-A1 to R-A47 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DECISIONS.md as decision files of System_V2_Implementation, each marked as taken under the operator's standing order to choose the recommended option, for review; list the ones that file marks with a diamond on one page for a veto; its last section, What only the operator decides, becomes six lines on the open-questions page. (2) Add feature FA with its slices FA-S0 to FA-S7, their order and the suite that owns each to SCOPE.md (DESIGN.md heading 15. Slices); say there that FA-S0 runs before self-registration opens. (3) Record what DESIGN.md heading 16. The other designs replaces: decision PI-19 of feature N6 (an administrator named by e-mail in the environment) is replaced by R-A7 to R-A9, the route host status and the page Host by the Administration; if PI-19 has a decision file, mark it replaced and say by what. (4) The registers: S5 and S7 of the Server's security review (PlantLibrary_Server implementation/System_V1_Implementation/validation/SV1-B24_security_review_triage.md) have reached the date at which they are looked at again and are closed by FA-S5 and FA-S1; SYS-SEC-DEVICE-REVOKE-001 to -003, SYS-SEC-PRIVACY-006, SYS-GOAL-DEFER-005 and SYS-GOAL-DEFER-015 each get the sentence of DESIGN.md heading 1. What stands already that says what becomes of it. It plans no batch. Risk M. |
  ```

## SharedContracts

- **`SC2-P61`** (the design step). Queue when: `SY2-P61` stands in the queue. Place: before the ideas' `SC2-P40` if that
  line is queued, because it takes the page Host out of it.

  ```
  | todo | SC2-P61 | plan | opus | high | - | SY2-P61 | Plan into System_V2_Implementation the design step of the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md heading 9.4 The design step, with G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/ux.md sections 5 to 9 as its working detail; where the two differ DESIGN.md stands (its heading 0.1). One minor version of the design through the Configuration's change workflow, with gallery pages: a meter in C-19; a stacked single bar and the line on the web in C-04; a pager and sorting done by the Server in C-03; an action menu; a copy field with a shown-once form; date with time; a notice region in the three shells; the Administration form of the web shell; nine sidebar drawings; the new state words in C-16; the copy rules for sizes, times and Not known; the round trip of a fresh sign-in in the write pattern. No typed confirmation: its only user is not built. Then the page contracts for the web: Overview, Users, User, Storage and Server first (slice FA-S3), then Activity, Gardens, Devices and Notices; the amended Settings contract with Your space, Devices and Your data; Admin review renamed Review with its address kept. Every sentence of a dangerous act is taken from areas/ux.md section 7, except the acts that DESIGN.md heading 0.1 strikes. Then one re-pin line per client. If the design step of SC2-P40 is open, take the page Host out of its note. Risk M. |
  ```

- **`SC2-P62`** (what every app meets). Queue when: `SY2-P61` stands in the queue. Place: before any Server line of
  this file.

  ```
  | todo | SC2-P62 | plan | opus | xhigh | - | SY2-P61 | Plan into System_V2_Implementation the announcement (D-2026-12-24-85) of what every client meets through the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md headings 7.1 What every client meets and 7.2 For the user. Announce: on a 401 the optional field code with account_blocked, account_waiting, account_leaving and signed_out; a 503 when the sign-in service cannot be reached; on the upload intent the optional file_size_bytes and the answers 413 with code storage_limit_reached or photo_too_large and 507 with code server_storage_full or uploads_paused; the optional request header PlantLibrary-Client; the user-side answers for my space, my sign-ins, what an administrator did to my account, my export, closing and keeping my account, who runs this server with the last backup, and notices. No word is added to an enum that a client of today reads; no route is named under announced. Before a form is fixed, read how the generated Python, TypeScript and Kotlin clients and the three apps take a 401 with a body, a 503 and a 507: a client built from v1-final must go on working and must not lose a waiting change or a waiting photo, else stop and ask. The administrative routes are not announced: they come with the Server's export under the tag admin, which the Python and the Kotlin generator leave out; decide and record how. xhigh, because a fault here changes what every app meets at sign-in and at upload. Risk H. |
  ```

- **`SC2-P63`** (contract steps of FA-S1 to FA-S4). Queue when: `SV2-P62`, `SV2-P63` and `SV2-P64` are done (planned).

  ```
  | todo | SC2-P63 | plan | opus | high | - | SV2-P62, SV2-P63, SV2-P64 | Plan into System_V2_Implementation the contract steps for the Server lines SV2-P62, SV2-P63 and SV2-P64 (slices FA-S1 to FA-S4 of the Administration, G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md heading 7.4 Order): one batch per Server batch that changes the export, each requiring that batch, with export, diff, the announced marks taken off what is now served, the regenerated clients and the list of consumers. The tag admin goes into the TypeScript client only (heading 7.3 The administrative routes); a check fails when the Python or the Kotlin client carries an administrative operation. Risk M. |
  ```

- **`SC2-P64`** (contract steps of FA-S5 to FA-S7). Queue when: `SV2-P65`, `SV2-P66` and `SV2-P67` are done (planned).

  ```
  | todo | SC2-P64 | plan | opus | high | - | SV2-P65, SV2-P66, SV2-P67, SC2-P63 | Plan into System_V2_Implementation the contract steps for the Server lines SV2-P65, SV2-P66 and SV2-P67 (slices FA-S5 to FA-S7 of the Administration, G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md heading 7.4 Order): one batch per Server batch that changes the export, each requiring that batch, with export, diff, the announced marks taken off what is now served, the regenerated clients and the list of consumers. The account export carries garden archives of feature N15 unchanged: no second archive form. The tag admin stays in the TypeScript client only. Risk M. |
  ```

## Server

All: Queue when the package `System_V2_Implementation` exists (line `SV1-P05` of the runbook is done), and what each
line adds.

- **`SV2-P61`** (FA-S0, the ground). Queue when: the package exists. Place: **the first V2 line of the Server that
  touches the household install**, before FEAT-PL-ORDER's line for its slice `A-1` and before the ideas' `SV2-P34`.
  Worth doing even if nothing else of this file is queued.

  ```
  | todo | SV2-P61 | plan | opus | xhigh | - | SV1-P05 | Plan into System_V2_Implementation slice FA-S0 of the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md headings 8.1 Ground and FA-S0 Ground; working detail G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/server.md sections 2.4, 2.5, 5.4 and 7.1. (1) The household Caddy passes on the sign-in address only the realm plantlibrary, the resources and robots.txt; Keycloak's console and the master realm answer on the machine only, in the plain-HTTP setup as well. (2) Three database users, none the superuser: one owns the schema and runs migrations, one serves the API and the worker, one is Keycloak's; new installs through postgres-init, a running install by a script that adds users and removes nothing; the API gets a store account of its own in place of the root one. (3) Keycloak brought to its current release, with a backup before and a sign-in test after. (4) An idempotent realm step with a check mode behind deploy/household/admin.py: the role plantlibrary-admin, the clients plantlibrary-admin and plantlibrary-server (view-users, manage-users, view-events and nothing else), events for 30 days, the required action for a second factor; the realm changes of the registration design (G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md point 9) go through the same step. (5) One scheduler service with the table job_schedule (line SV2-P03 uses the same one; if its batch exists, take it), the table server_setting (one table with the registration design), a health check for the worker, a build number in the image. Each row reproduces the fault first. Proof in the household real step, from nothing to nothing, with items 3 to 5 of DESIGN.md heading 17 under Not proved. It deletes no volume, no image and no database user; what it had to make stays and is listed for the operator. Batch lines take the lock STACK. xhigh: it changes the database users and the sign-in service of a running installation. Risk H. |
  ```

- **`SV2-P62`** (FA-S1 and FA-S2: the gate, last contact, the door). Queue when: `SV2-P61` is done (planned) and
  `SC2-P62` stands in the queue. Place: behind `SV2-P61`; with or right after the line that creates an account at its
  first valid token (`SV2-P01`, or FEAT-PL-ORDER's line that brings it forward).

  ```
  | todo | SV2-P62 | plan | opus | xhigh | - | SV2-P61, SC2-P62 | Plan into System_V2_Implementation slices FA-S1 and FA-S2 of the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md headings 8.2 The gate, 8.3 Last contact, 4. Who, 5.3 The log, 7.3 The administrative routes, 10. The machine, FA-S1 Gate and last contact and FA-S2 Door; working detail G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/server.md sections 3, 6.1, 6.6 and 7.2 to 7.5. Two batches at least, each requiring the batches of SV2-P61. First the gate: access_state, sessions_valid_from, protected and uploads_paused on user_profile (every row that exists becomes active and protected), the 401 with its code against the announcement of SC2-P62, the 503 of audit finding SV-15, the e-mail no longer unique and kept current, user_activity and user_client written from the token at most every five minutes; it closes S7 of the security review. Second the door: server_admin, admin_session and admin_audit (a trigger refuses update, delete and truncate; the API's database user may insert and select there and has no insert on server_admin), the client plantlibrary-admin, the callback's six checks, the cookie, the one router with require_server_admin, the session route, ADMIN_AREA, and the verbs status, make-admin, end-admin and recover-admin of deploy/household/admin.py. No page and no act yet. Proofs 1 to 4, 6 and the sign-in half of 5 of DESIGN.md heading 14. The proof: the refusal matrix is built from the OpenAPI export and also runs against a real Keycloak in the stack tier with made-up accounts; a normal user is refused on every administrative route and nothing is changed. No class of a test stands in for the gate or the guard. Batch lines take the lock STACK. xhigh: sign-in, the gate and an administrator's right. Risk H. |
  ```

- **`SV2-P63`** (FA-S3: see). Queue when: `SV2-P62` is done (planned). Its batch for the backup line also requires
  the batches of the ideas' `SV2-P34`; if that line is not queued, the line reads "Not known" and nothing waits.

  ```
  | todo | SV2-P63 | plan | opus | high | - | SV2-P62 | Plan into System_V2_Implementation slice FA-S3 of the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md headings 6. Data, 8.4 The accounts' mirror, 8.5 Space and limits (the counting only), 8.6 Health and FA-S3 See; working detail G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/server.md sections 2, 4.1 to 4.4, 5 and 9, and what the pages ask in G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/ux.md section 11. identity_mirror with its nightly comparison; garden_usage as a running sum with a nightly recount; storage_day; request_error_hour and sync_refusal_day; the health checks once a minute into service_check, the backup and the restore check read from the status file of line SV2-P34 (Not known while there is none); the reading routes for Overview, Users with a count for each state, one user with sign-ins and gardens, Storage with its history, Server, and the user-side answer with the contact line and the last backup; put aside; sorting, filtering and paging done by the Server; every opening of one person's page writes a log line; no administrative module reads a content table (proof 3 of heading 14). The verb status grows with the checks. A static page for a Server that does not answer, served by Caddy. The sums are proved against the real store; a list of 500 made-up people pages and sorts. Batch lines that need the store or Keycloak take the lock STACK. Risk M. |
  ```

- **`SV2-P64`** (FA-S4: act). Queue when: `SV2-P63` is done (planned) and FEAT-PL-ORDER's Server line for its slice
  `A-1` (invitation, reset link, the limiter) stands in the queue; add that line's id to `requires` then.

  ```
  | todo | SV2-P64 | plan | opus | xhigh | - | SV2-P63 | Plan into System_V2_Implementation slice FA-S4 of the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md headings 8.7 Acts, 5.3 The log, 11. Security and FA-S4 Act; working detail G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/server.md sections 6.2, 6.3 and 7.4. The table admin_act with its retries and the rule that what takes a right away is done on the Server first; the acts block, unblock, sign out everywhere, end one sign-in, reset link, take the second factor away, unlock, let a waiting account in, turn one away, invite without a garden, change how people get in, end an administrator's right; asked again after ten minutes; the four locks of every changing request; the rates, through the limiter of the registration design; the user-side routes for my sign-ins and for what an administrator did to my account; the log's route with its view of sign-in and security. Invitation, waiting list and reset link use the tokens and states of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md points 8.3 and 9 and are not designed again; no temporary password is built (decision R-A24). Proof 5 of heading 14 whole: both halves with a real Keycloak, and with Keycloak stopped in the household test's own stack; then proof 11, the security review of everything since the feature's first commit, its findings as rows. Batch lines take the lock STACK. xhigh. Risk H. |
  ```

- **`SV2-P65`** (FA-S5: limits). Queue when: `SV2-P62` is done (planned) and the photo batches of `SV1-P05` are built.
  May run beside `SV2-P63` and `SV2-P64`. Must be built before the registration mode `open` may be switched on.

  ```
  | todo | SV2-P65 | plan | opus | xhigh | - | SV2-P62, SC2-P62 | Plan into System_V2_Implementation slice FA-S5 of the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md headings 8.5 Space and limits and FA-S5 Limits; working detail G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/server.md sections 4.4 to 4.6. A person's limit covers photos only and is checked at the intent, in the signed address and at completion, against the announcement of SC2-P62; accounts that existed before have none, new ones the default of server_setting (10 GB unless changed); below 5 GB free every intent answers 507; photo uploads paused for one person or for everybody; the user-side route for my space; the clean-up of unfinished uploads older than seven days and of exports that ran out, by an act and never by itself, which removes files and never writes a deleted change into the feed; the files of deleted photos are counted and shown, and their removal after 30 days is a switch that is off until the operator turns it on (decision R-A28); an accepted photo can no longer be replaced through its old address (S5 of the security review); the intent accepts pictures only (finding F-SV1-B24-02). A client of today, which names no size, still uploads. Proof 8 of heading 14 with the real store, item 2 of heading 17 under Not proved included. Batch lines take the lock STACK. xhigh: it refuses uploads of every client. Risk H. |
  ```

- **`SV2-P66`** (FA-S6: leave). Queue when: `SV2-P64` is done (planned), the batches of the ideas' `SV2-P39` (the
  garden archive) are built, and FEAT-PL-ORDER's slice `G-2` (owners, `last_owner`) is built. If the ideas' N15 is
  struck, this line's note must name another export form first: ask.

  ```
  | todo | SV2-P66 | plan | opus | xhigh | - | SV2-P64, SV2-P39 | Plan into System_V2_Implementation slice FA-S6 of the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md headings 8.8 Leaving: export and removal, 12. Edge cases and FA-S6 Leave; working detail G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/server.md sections 6.4 and 6.5. The export of an account as a job: one garden archive of feature N15 for each garden the person owns (the writer of line SV2-P39, its format unchanged) and a file with the account's facts, in parts of 2 GB at most, kept seven days, fetched by the person only; closing an account by the person or by an administrator: refused while they are the only owner of a garden that others use (last_owner of the garden design) and, from a page, while the account is protected; the state leaving with a date 30 days ahead, the three calls that stay open to it, keep and restore; the job on the date in the order of heading 8.8, each step repeatable; removed_account; the list of removals beside the backups and its use at the end of deploy/backup/restore.sh; hand a garden over and set an owner for a garden without one; the paged list of gardens; the verbs export and unprotect of deploy/household/admin.py. No route and no page removes at once, except an invitation, a registration that still waits or an account that never signed in. A stamp of feature N8 reads a removed member afterwards. Proof 9 of heading 14 in the household test's own stack with made-up accounts only, never on the data of the development stack; then proof 11 again. Batch lines take the lock STACK. xhigh: the one slice with a job that deletes. Risk H. |
  ```

- **`SV2-P67`** (FA-S7: tell, and many). Queue when: `SV2-P64` is done (planned).

  ```
  | todo | SV2-P67 | plan | opus | high | - | SV2-P64 | Plan into System_V2_Implementation slice FA-S7 of the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md headings 8.9 Notices, 4.5 Administrator and garden owner (the daily glance) and FA-S7 Tell, and many. The table notice with a notice to everybody and the automatic ones to one person; the user-side route for notices; the header PlantLibrary-Client read into user_client (device name and app version; an app that sends none is listed by its kind); the list of all sign-ins for the page Devices with the newest refusal; an app that is too old is shown and never refused (decision R-A41); glance_user_id and the count for the linked account; the users' list and the log as CSV. Risk M. |
  ```

## Dashboard

All: Queue when the package exists (line `WD1-P04` of the runbook is done), and what each line adds.

- **`WD2-P61`** (FA-S3 on the web). Queue when: the batches of `SC2-P61` and those of `SC2-P63` for `SV2-P63` are built.

  ```
  | todo | WD2-P61 | plan | opus | high | - | WD1-P04, SC2-P61, SC2-P63 | Plan into System_V2_Implementation the web's part of slice FA-S3 of the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md headings 9.1 Map and shell, 9.2 Pages and FA-S3 See, against the page contracts of SC2-P61 and the client of SC2-P63; working detail G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/ux.md sections 5, 6.1 to 6.3, 6.5 and 6.7. The section under /admin with a guard of its own (never MembershipGuard) and a client of its own that sends the administrator's header; without a session one page that offers the administrator's sign-in, and with the Administration off the page that says it needs HTTPS; its code loaded only on /admin; the pages Overview, Users, User, Storage and Server, each read-only, with loading, empty, error and connection lost for each region, the address holding the view, Overview and User also at 360 px; Admin review renamed Review. Proof 7 of heading 14 in a real browser against a real Server and a real Keycloak: an administrator with a second factor sees real numbers; a normal user in a second browser gets the sign-in page on every /admin address and a refusal on every administrative call; DOM, request and stored state asserted together. Batch lines take the lock STACK. Risk M. |
  ```

- **`WD2-P62`** (FA-S4 on the web). Queue when: the batches of `WD2-P61` and those of `SC2-P63` for `SV2-P64` are built.

  ```
  | todo | WD2-P62 | plan | opus | high | - | WD2-P61, SC2-P63 | Plan into System_V2_Implementation the web's part of slice FA-S4 of the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md headings 8.7 Acts, 9.2 Pages and 9.3 For the user; working detail G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/ux.md sections 6.2, 6.3, 6.9, 7 and 8. Not built, by DESIGN.md heading 0.1: Remove now, a temporary password, Make an administrator, the erase of a lost device. The acts on Users and User with their dialogs, and the round trip of a fresh sign-in that opens the dialog again with what was chosen; the invitation and the reset link in a copy field shown once; the waiting list and the switch for how people get in; the region Administrators; the page Activity with its second view; in Settings the sections Devices and Changes by an administrator; one sentence for each refusal code on the sign-in page. Each act is proved in a real browser with the state stored on the Server and, for block and sign out, a second browser that is refused. Batch lines take the lock STACK. Risk M. |
  ```

- **`WD2-P63`** (FA-S5 and FA-S6 on the web). Queue when: the batches of `WD2-P62` and those of `SC2-P64` for `SV2-P65`
  are built; its second batch waits for those of `SV2-P66`.

  ```
  | todo | WD2-P63 | plan | opus | high | - | WD2-P62, SC2-P64 | Plan into System_V2_Implementation the web's part of slices FA-S5 and FA-S6 of the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md headings 8.5 Space and limits, 8.8 Leaving: export and removal, 9.2 Pages and 9.3 For the user; working detail G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/ux.md sections 6.3 to 6.5, 7, 8.1, 8.3 and 8.4. Two batches. First the limits: Storage's acts (the default, one person's limit, the pause for one and for everybody, the clean-ups), Your space in Settings, the sentence when a photo is refused. Second leaving: Your data in Settings (download my data, close my account), the one page of a leaving account with keep, download and sign out, Their data and the removal on User, the page Gardens with hand over and set an owner. No Remove now anywhere. Closing an account is built here once; the phone and the desktop link to it (decision R-A35). Batch lines take the lock STACK. Risk M. |
  ```

- **`WD2-P64`** (FA-S7 on the web). Queue when: the batches of `WD2-P62` and those of `SC2-P64` for `SV2-P67` are built.

  ```
  | todo | WD2-P64 | plan | opus | high | - | WD2-P62, SC2-P64 | Plan into System_V2_Implementation the web's part of slice FA-S7 of the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md headings 8.9 Notices, 4.5 Administrator and garden owner and 9.2 Pages; working detail G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/ux.md sections 6.6, 6.8 and 8.1. The notice banner in the shell and the page Notices; the page Devices; the line over time on Storage, drawn by hand like the bar (no chart library); the users' list and the log as CSV; the entry Administration with its count in the sidebar of a linked gardening account. Risk L. |
  ```

## AndroidApp

- **`AN2-P61`**. Queue when: the package exists (line `AN1-P05` of the runbook is done) and the batches of `SC2-P62`
  are built. Its second batch waits for those of `SC2-P64` for `SV2-P65`, its third for those of `SC2-P61` and `SV2-P67`.

  ```
  | todo | AN2-P61 | plan | opus | high | - | AN1-P05, SC2-P62 | Plan into System_V2_Implementation the phone's share of the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md heading 9.3 For the user; working detail G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/ux.md sections 8.1 and 8.2 and G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/server.md section 6.6. Three batches. With slice FA-S1: one sentence for each refusal code on Sync and Home; the first refused refresh is caught, so that it is not tried again and again; no waiting change is lost. With slice FA-S5: the sentences for a full space and for paused uploads, the photos wait on the phone; one line Your space and the administrator's contact line in Settings; links to the web for devices, data and closing the account. With slice FA-S7: the header PlantLibrary-Client on every request, and the notice banner against the design step of SC2-P61. No administration on the phone and no administrative operation in its client. Each batch against the real Server by this suite's real-stack rules; batch lines take the locks EMULATOR and STACK. Risk M. |
  ```

## PyApp

- **`PY2-P61`**. Queue when: the package exists (line `PY1-P12` of the runbook is done) and the batches of `SC2-P62`
  are built. Its second and third batch wait as the phone's do.

  ```
  | todo | PY2-P61 | plan | opus | high | - | PY1-P12, SC2-P62 | Plan into System_V2_Implementation the desktop's share of the Administration: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md heading 9.3 For the user; working detail G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/ux.md sections 8.1 and 8.2 and G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/areas/server.md section 6.6. Three batches. With slice FA-S1: one sentence for each refusal code in place of Check your connection and try again; work on the local library goes on and no refusal ever touches the library. With slice FA-S5: the photo's row says that it waits because the space on the server is full or uploads are paused; one line Your space and the administrator's contact line in Settings; links to the web for devices, data and closing the account. With slice FA-S7: the header PlantLibrary-Client on every request, and the notice banner against the design step of SC2-P61. No administration in the desktop app and no administrative operation in its client. Every row on the real MainWindow over a temp library against the real Server. Risk M. |
  ```

## Lines of the other plans that change

The operator ordered the Administration, so this design decides (`DESIGN.md` heading 16). These lines are not queued
yet; the change is made in the file that holds them, or when they are queued.

**From `../PL-ideas/QUEUE_LINES.md`** (feature N6):

- **`SV2-P34`** keeps its id, its `requires` and its place, and gets this note. It loses the host admin by e-mail, the
  status route, `last_seen_at` and the failed jobs.

  ```
  | todo | SV2-P34 | plan | opus | high | - | SV1-P05, SV1-P04 | Plan into System_V2_Implementation slices N6-S1 and N6-S2 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-ideas/FEATURES.md, heading N6. The host looks after itself, as changed by G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md heading 16. The other designs: a backup service in deploy/household/compose.yml that works over the compose network (no Docker socket, nothing on the host, no elevation: PI-18), with a read-only database user of its own, runs the dump, the mirror and the retention of deploy/backup/backup.sh every night, takes its counts inside the dump's snapshot, compares the photos, leaves a status file (last backup, sizes, the size of the kept copies, the free space of the backup folder, the last restore check) and copies to a second folder if one is named; a weekly restore check into a scratch database beside the real one, counted and then dropped, never a volume and never the real database (PI-20); one backup line that every member may read, as a field of a user-side answer that slice FA-S3 of the Administration widens; the setup guide. What the backups keep is not changed. Not in this line any more: the host admin by e-mail (PI-19 is replaced by decisions R-A7 to R-A9 of the Administration), the status route, last_seen_at and the failed jobs, which are slices FA-S1 to FA-S3 (lines SV2-P62 and SV2-P63). The status file's form is fixed here and read by the health check of SV2-P63. The proof runs in the real tier under scratch names and removes neither a volume nor an image: one it had to make stays and is listed for the operator. Risk M. |
  ```

- **`SC2-P38`**: in its note "the host status of feature N6" becomes "the members' backup line of feature N6". Nothing
  else.
- **`SC2-P40`**: in its note "the page Host and the members' backup line" becomes "the members' backup line (the page
  Host is replaced by the page Server of the Administration, design step SC2-P61)".
- **`WD2-P33`**: in its note "the page Host for a host admin, which shows and starts nothing (SYS-GOAL-DEFER-005), and
  one backup line in every member's Settings" becomes "one backup line in every member's Settings (the page Host is
  replaced by the page Server of the Administration, line WD2-P61)".
- **`SY2-P31`**: where it records `PI-19`, it records it as replaced by `R-A7` to `R-A9`.
- **`SV2-P35`** (N8): add "A stamp outlives a removed member: it then reads a removed member and keeps no name
  (the Administration's DESIGN.md heading 8.8)."
- **`SV2-P39`** (N15): add "The archive's writer is a function that the account export of line SV2-P66 calls for each
  owned garden." Its sentence "No route deletes a garden or an account" stays true of N15.
- No line of the ideas falls away whole.

**From FEAT-PL-ORDER** (`../PL-order/`; its ids are 20 to 30). Its queue lines were not written when this file was
closed, at 23:53, so the lines are named by their slice. Its decisions were read then and agree with this design:
`R-51` (the reset link), `R-52` (off on plain HTTP), `R-53` (closing an account is a request into this design's
removal).

- The Server line of its slice **`A-1`** (self-registration): requires the batches of `SV2-P61` (the ground). It
  shares `realm-step`, `server_setting`, the service client and the limiter with this design: built once, by whichever
  batch comes first.
- The line that creates an account at its first valid token: the new account passes the gate of `SV2-P62`, and a
  subject in `removed_account` is refused.
- Its slices **`A-3`** to **`A-5`** ("Close my account" on all three clients): built once, on the web, by `WD2-P63`;
  the phone and the desktop link to it (`R-A35`). A leaving account keeps three calls (`R-A31`).
- Its slice **`G-2`**: nothing changes. `SV2-P66` uses its `last_owner`.

**From the master runbook:** `SV2-P01`: its member part is FEAT-PL-ORDER's already; what stays passes the gate.
`SV2-P03`: its batch and `SV2-P61`'s share one scheduler.

## Checked

2026-12-24, 23:53, at superproject `db69410`. The driver's parser was imported (`scripts/orchestrator/suites.py`,
`parse_queue` and `packages`), with bytecode writing off; nothing was started and no file of the repository changed.

- **19 lines parsed without an error:** the 18 new ones (`SY2-P61`; `SC2-P61` to `SC2-P64`; `SV2-P61` to `SV2-P67`;
  `WD2-P61` to `WD2-P64`; `AN2-P61`; `PY2-P61`) and the changed `SV2-P34`. Each: nine pipes, eight cells, kind `plan`,
  status `todo`, model `opus`, effort `high` or `xhigh`, no lock, a note, no `|` in it.
- **Prefixes.** `SY2` and `SC2` were read from the suites' own `scripts/gate.toml`. `SV2`, `WD2`, `AN2` and `PY2` are
  not there yet: for these the parser was given the prefix that the runbook's package-creating line adds, as the
  runbook itself did. Without it the parser refuses each of those lines ("scripts/gate.toml [records] has no package
  for the prefix SV2"): that is rule 3 at the top of this file, seen working.
- **The check checks:** the same Workspace line with a `|` put into its note is refused ("9 cells, not the eight").
- **Ids.** No id of this file stands in any suite's queue, in the master runbook or in the ideas' line file (296 ids
  compared). FEAT-PL-ORDER's line file did not exist; its block is 20 to 30.
- **`requires`.** Every id named is a line of a queue (`SY1-P04`), of the runbook (`SV1-P05`, `WD1-P04`, `AN1-P05`,
  `PY1-P12`), of the ideas' file (`SV2-P39`) or of this file. The parser does not look at this; the driver does, at
  the time a line is queued.
- **Headings.** The 38 headings of `DESIGN.md` that the notes name were compared with the file's own headings by a
  script: all exist. The sections of `areas/server.md` and `areas/ux.md` that the notes name were compared by eye.
