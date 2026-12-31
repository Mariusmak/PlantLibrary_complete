# ADMIN-SERVER: what the Server, Keycloak and the machine can deliver, and how it is made safe

Written 2026-12-24 from 23:25. Read at superproject `db69410`, Server `fae6bbf`, SharedContracts `3cf15ea`, PyApp `1f47bad`
(re-checked at `9e6698f`), Dashboard `45e3051`, AndroidApp `e5e71ca`, Workspace `4d63c08`. Keycloak was read in its own source at tag
`26.0.0`, the version the household runs. Nothing was run except one local check of a signed address (section 4.5).
Paths without a repository are in `PlantLibrary_Server/`. ◆ marks a choice about product behaviour, security, privacy or a
contract: the operator can veto it. Sizes: S, M, L.

## 0. What matters most

1. **The web is enough.** Every act on users, limits and health can be a web page. What the web cannot do is work on the
   machine itself: start and stop services, restore a backup, upgrade, name the first administrator. That is a script on
   the machine, not a page of the desktop app. The desktop app gains nothing an administrator needs.
2. **Today nobody can be shut out at once.** Disabling a user in Keycloak's console stops new sign-ins. The web session of
   that user goes on for up to 12 hours, because the Server never asks again (`app/core/security.py:27`, `:263-274`).
   The first thing to build is a gate in the Server: one state per user, read with the row every request loads anyway.
3. **`last online` does not exist.** `client_device.last_seen_at` is in the table (`app/db/models/garden.py:74`) and nothing
   writes it. No client registers a device either. The sign-in's own token names client and session, so "last online" per
   user and per sign-in works without any change in a client. Device names and app versions need one new header.
4. **Space can be told exactly for photos and only roughly for rows.** The Server never deletes an object from the store,
   not even for a deleted plant (`app/sync/registry.py:965-967`). So "used" and "on the disk" are two numbers.
5. **The backups need far more disk than the photos.** Each of up to 11 kept backups holds a full copy of every photo
   (`deploy/backup/backup.sh:43-44`, `:121-132`). 10 GB of photos become up to 110 GB of backups, on the same disk by default.
6. **Two holes must be closed before an administrator page exists:** the HTTPS setup publishes Keycloak's own admin
   console and API (`deploy/household/Caddyfile:26-29`), and the API connects to PostgreSQL as its superuser, who can also
   open Keycloak's database (`deploy/household/compose.yml:21`, `:58`, `:119-121`).
7. **An administrator is not a user.** ◆ Recommended: a separate account with its own sign-in, its own cookie, a second
   factor, no garden. Tokens of phone and desktop never open an administrative route.

### Choices taken

| Id | Choice | Reason |
|---|---|---|
| AS-D1 ◆ | An administrator is a row of a new table `server_admin`, never a `user_profile`. It owns no garden and appears in no member list | Garden scope cannot mix in by construction. The operator allowed a separate account |
| AS-D2 ◆ | Two keys to enter: the realm role `plantlibrary-admin` in the token **and** the row in the database | A mistake in one of the two systems gives nobody the right |
| AS-D3 ◆ | No route makes an administrator. A script on the machine does. A route may take the right away | The worst theft (a stolen administrator session) cannot make itself permanent |
| AS-D4 ◆ | Administrative routes accept only the administrator's cookie, never a bearer token | A stolen phone or desktop token is worth nothing there |
| AS-D5 ◆ | A second factor is required. Without one the pages stay closed | One password would otherwise open every account |
| AS-D6 ◆ | The administrator sees names, sizes, counts and times. Never plants, notes, photos, and no "sign in as" | The task needs no content. It is also the easiest promise to give to users |
| AS-D7 ◆ | A photo counts for the owner of its garden | The uploader is recorded nowhere, and the owner is the one who can end the garden |
| AS-D8 ◆ | Limits cover photos only. No limit for accounts that exist when it is switched on, 10 GB for new ones, changeable | A limit must not stop a running phone overnight. 10 GB are about 2,500 phone photos |
| AS-D9 ◆ | Below 5 GB of free disk no photo is accepted from anyone | PostgreSQL lives on the same disk and stops when it is full |
| AS-D10 ◆ | Removing an account waits 30 days, blocked, and can be taken back | It cannot be undone afterwards except from a backup |
| AS-D11 ◆ | Keycloak keeps sign-in events for 30 days; they hold IP addresses. The Server keeps only the last times, no history | Enough to see an attack; no movement profile |
| AS-D12 ◆ | The administrative routes are off where the install is plain HTTP on a home network | Password and cookie would cross the network readable (`make_env.py:70-72` marks exactly this case) |

## 1. What is planned already (not planned again here)

| What | Where | What this area needs from it |
|---|---|---|
| Members of a garden; a user is created on the first valid token | `SV2-P01` (audit `SV-08`), and the session FEAT-PL-ORDER, points 8 and 9 | The creation must pass the gate of section 6.1: a blocked or removed account is never created anew. **`SV2-P01` should come earlier** (today wave 3), it carries everything here |
| Thumbnails, delete a photo, list of photos | `SV1-P05` (`F1-S3`, `SV-11`) | Derived files need a size and the same key prefix as their garden, else the space per garden is wrong |
| A job that runs several times a day | `SV2-P03` (frost warning) | The Server has no scheduler at all (`compose.yml:53-246`, `app/workers/tasks.py`). Whoever is built first builds it for all: section 5.4 |
| A Keycloak outage looks like a bad sign-in | audit `SV-15`, in `SV2-P02` | Still open: `PyJWKClientConnectionError` ends as 401 (`security.py:254-257`). It must be 503 before "blocked" gets a wording, else an outage reads like a block |
| Backup service, its status file, weekly restore check, host page | ideas session, `PL-ideas/FEATURES.md` N6 | **Taken over: `N6-S1` and `N6-S2` as written.** `N6-S3` and `N6-S4` merge into this area's health page. Dropped: "host admin by a list of e-mail addresses". With open registration and no mail check, anybody could register a listed address |
| Who did what inside a garden (`created_by`) | ideas session, N8 | Would also name a photo's uploader. Not needed here |
| `/admin-review` | done; a garden page every member sees (`app/api/routes/dashboard_support.py:331-358`) | A naming clash. The new prefix is `/admin`, and the pages need another word than "Admin review" |

## 2. Users

### 2.1 What Keycloak holds and gives

Rights read in Keycloak's source, `services/.../resources/admin/` at `26.0.0`. All addresses are under
`/admin/realms/plantlibrary`.

| Wanted | Call | Right needed | Trap |
|---|---|---|---|
| List, search, count | `GET /users?first&max&briefRepresentation=true`, `GET /users/count` | `query-users` to ask, `view-users` to see (`UsersResource:272`, `UserPermissions:276-301`) | The short form has no second-factor field. The full form does (`totp`), at one more look-up per user |
| Created, enabled, e-mail, address confirmed | same answer: `createdTimestamp`, `enabled`, `email`, `emailVerified` | `view-users` | Without mail an address is never confirmed. The page must say "address not confirmed", also because gardens will be shared by address |
| Second factor | `GET /users/{id}/credentials`: types `otp`, `webauthn` | `view-users` (`UserResource:734-740`) | `totp` in the user answer covers the authenticator app only, not a security key |
| Running sessions | `GET /users/{id}/sessions` | `view-users` (`:420-428`) | **Online sessions only.** Phone and desktop hold offline tokens (`OidcConfig.kt:16`; `app/constants.py:121`). Theirs are under `offline-sessions/{client's internal id}`, whose id another right would have to read. Not needed: section 3 has its own record |
| Sign-in events | `GET /events?type=LOGIN&user=…` | `view-events` (`RealmAdminResource:767-781`) | **Off in the household realm** (`realm-plantlibrary.json` sets no `eventsEnabled`). Without an end date they are kept for ever, and each holds an IP address |
| Failed sign-ins, locked for a while | `GET /attack-detection/brute-force/users/{id}`: `numFailures`, `lastFailure`, `disabled` | `view-users` | Works today, the protection is on (`realm-plantlibrary.json` `bruteForceProtected`) |
| Unlock | `DELETE` on the same address | `manage-users` | Enabling a user clears it as well (`UserResource:187-196`) |
| Block, unblock | `PUT /users/{id}` with `{"enabled": false}` | `manage-users` | Sending only this field keeps the rest: missing attributes are taken from the stored user (`:203-211`). A test must hold this, because a list of `requiredActions` in the same body removes the ones it does not name |
| New password without mail | `PUT /users/{id}/reset-password` with `temporary: true` | `manage-users` (`:688-726`) | The user must choose a new one at the next sign-in. The mail ways (`execute-actions-email`) need a mail server, and the install has none |
| Take a lost second factor away | `DELETE /users/{id}/credentials/{id}` | `manage-users` | It lowers the account's safety: ask again, and log it |
| Sign out everywhere | `POST /users/{id}/logout` | `manage-users` (`:619-635`) | It lists online sessions only, but it also sets the user's "not before" time, and the refresh checks this **for offline tokens too** (`TokenManager:219-226`). So phone and desktop are out as well. Their entries stay in the offline list and look alive |
| End one sign-in | `DELETE /sessions/{id}?isOffline=true` | `manage-users` (`RealmAdminResource:628-645`) | Needs the session's id: section 3 keeps it |
| Delete | `DELETE /users/{id}` | `manage-users` | Final |

What Keycloak does **not** give: the last request, the last sync, anything about gardens or space.

**How long a sign-out takes.** Keycloak refuses the next refresh at once. An access token already handed out stays valid
until it ends, 5 minutes by Keycloak's default (the realm sets none), because the Server checks its signature and does
not ask. The Server's own gate (6.1) closes these minutes.

### 2.2 What the Server holds

- `user_profile`: `oidc_subject`, `email`, `display_name`, created and changed (`app/db/models/user.py:13-16`).
  No state, no role, no last time, no limit.
- `garden_membership`: user, garden, role, since when (`app/db/models/garden.py:39-53`).
- `client_device`: name, platform, `last_seen_at` (`:62-76`). Empty in practice: section 3.
- `revoked_session`: the ids of web sessions that were signed out (`app/db/models/auth_session.py`). There is **no list of
  running web sessions**: a session is a signed cookie and nothing else.
- Nothing names who wrote a row or uploaded a photo (`sync_log`: garden, entity, version, time; `app/db/models/sync.py:24-42`).

### 2.3 How the two are kept together

- **Today** they meet once: the first web sign-in copies subject, e-mail and name (`app/api/routes/auth.py:141-151`). They
  never meet again. A changed e-mail in Keycloak never reaches the Server.
- **Trap, a real fault:** `user_profile.email` is unique. Somebody whose Keycloak account was deleted and who registers
  again with the same address gets a new subject and the old address, and the insert fails with a 500
  (`auth.py:148-150`). It cannot happen today without the console; with self-registration it will. Repair: update e-mail
  and name at every sign-in, compare subjects only, drop the uniqueness of the e-mail column (Keycloak guards it).
- **Design:** a mirror table `identity_mirror` (subject, e-mail, name, enabled, address confirmed, second factor, created,
  read at). Filled by paging through `GET /users`, 100 at a time: when the user page is opened and the mirror is older
  than 60 seconds, and once every night. 1,000 users are 10 calls. Search, sorting and paging then run in one database
  query. Without the mirror, a page of 50 users would be 50 calls.
- **The nightly comparison** names: in Keycloak but never used here; here but gone from Keycloak; blocked on one side only.
  Rule: **a "no" on either side is a "no".** Blocked here and enabled there: the block is sent again. Disabled in the
  console: the Server takes it over.
- Keycloak not reachable: the page shows the mirror with its time and says so. It is never shown as empty.

### 2.4 The narrow service account

- **New confidential client `plantlibrary-server`** in the realm `plantlibrary`: service account on, every other flow
  off, no redirect address. Its rights from `realm-management`: `view-users`, `manage-users`, `view-events`. Nothing else:
  not `manage-realm`, `manage-clients`, `impersonation`, `realm-admin`, and never the console's administrator, who lives
  in the realm `master`.
- **How narrow is it?** Not very, and this must be said. In 26.0 `manage-users` includes setting any password, so its
  secret is worth every account of this realm. It cannot make somebody a realm administrator: Keycloak lets nobody hand
  out a right they do not hold (`RolePermissions.checkAdminRoles`). From 26.4 on, the fine-grained rights know
  `reset-password` as a right of its own; after the upgrade (2.5) it can be tried whether the account can be cut further.
- **How the secret is kept:** like the Dashboard's (`OIDC_CLIENT_SECRET`): made by `make_env.py`, only in
  `deploy/household/.env`, handed to `api` and `worker` as an environment variable. Never in a log, an answer or the audit table.
  Changing it is one command of the realm script (2.5).
- **Trap for running installs:** a new variable written with `:?` in `compose.yml` would stop `docker compose up` after
  `git pull`. It gets an empty default, and empty means: administrative area off.
- The Server asks Keycloak on the compose network (`http://keycloak:8080`), as it does for keys and tokens
  (`compose.yml:181-183`).
- **Rejected:** a second account so that the internet-facing API can only read and the worker acts. It is the better cut,
  but worth nothing while the API is the database's superuser (section 7.1, threat 6). Look again after that is repaired.

### 2.5 Changing a realm that already exists

- `--import-realm` reads the realm file on the first start only (`SETUP_GUIDE.md:242-243`). So clients, roles and event
  settings need a second way for every running install.
- **Design:** `deploy/household/realm_step.py`, standard library only like `make_env.py`. It signs in as the console's
  administrator from `.env` at the local port, compares, and adds what is missing: the client `plantlibrary-server`, the
  client `plantlibrary-admin` (7.2), the role `plantlibrary-admin`, the event settings. Running it twice changes nothing.
  `--check` only reports. **Self-registration needs the same script** (FEAT-PL-ORDER, point 8): one script for both.
- **Keycloak 26.0 is old.** The image is `quay.io/keycloak/keycloak:26.0` (`compose.yml:114`). The project's newest release
  is 26.8.4 of 2026-12-21, and none of its last twelve is a 26.0. Before strangers may register, it should be current.
  Keycloak changes its database at the first start of a new version, and there is no way back without a backup. So: backup,
  upgrade, the household test. Size S to M.

## 3. Last online

### 3.1 What a request already tells

| Source | Read in | Gives |
|---|---|---|
| `azp` in the access token | `TokenManager:1020` | the client: `plantlibrary-android`, `-desktop` |
| `sid` | `TokenManager:1033` | the session's id. For an offline token it stays the same over every refresh: **one id per sign-in on a device** |
| `auth_time` | Keycloak's `basic` scope (`OIDCLoginProtocolFactory:409-417`) | when the user last typed their password there |
| the web cookie | `security.py:157-163` | `jti` and `iat`: the web session and its start |
| the route | `/sync/push`, `/sync/pull` | that this contact was a sync |

So the Server knows sign-in, last contact and last sync per user and per sign-in **with today's clients**. Neither
Keycloak's events nor any change in a client is needed.

What it cannot know today: the device's name and the app's version. No client sends a device id, a version or a name of
its own, and none calls `POST /client-devices` (PyApp: a wrapper without a caller, `server_api_client.py:233-243`; Android: the
API class is provided and never used; web: not built in). So `client_device` holds seeds only.

### 3.2 How it is written without a write per request

- `user_activity`: one row per user with last sign-in, last contact, last sync.
- `user_client`: one row per sign-in: user, kind of client, session id, signed in at, last contact, last sync, ended at;
  later device name and app version.
- **A write at most every 5 minutes per sign-in.** The process remembers when it last wrote for this sign-in, and the
  statement checks again: `… DO UPDATE SET last_contact_at = now WHERE last_contact_at < now - 5 minutes`. 100 users with
  two devices are at most 200 small writes in 5 minutes, in practice far fewer.
- **Traps.** It must run in a short transaction of its own after the answer. Inside the request's own transaction a read
  route never commits it, and a long push would hold the row. The existing middleware is asynchronous (`app/main.py:50-58`),
  so the write goes to the thread pool. A failure is logged and never fails the request.
- `client_device.last_seen_at` is filled from the same place once a client names its device.
- Rows of ended sign-ins go after 90 days. The last times per user stay.

### 3.3 What the numbers mean, for the page's wording

- The phone syncs every 30 minutes with a connection and enough battery (`SyncScheduler.kt:60-69`). "Last contact 40 minutes
  ago" is a healthy phone.
- The desktop syncs only when the user presses "Sync now". Somebody can work on it all day and look offline. The word must
  be "last contact with the server", not "online".
- The web asks while a page is open. "Online now" is honest only as "contact in the last 10 minutes".

### 3.4 Device name and version (needs the clients)

One new, optional header on every request: `PlantLibrary-Client: <kind>/<version>; device=<id>`, plus one call of the existing
`POST /client-devices` with the name after a sign-in. Desktop and phone S each. **Trap:** `client_id` is unique over all
users, and a second user on the same computer gets 409 (`client_devices.py:27-35`). The key must become user and
device together, else a shared family computer fails at its second sign-in. The version is worth it: "whose app is too
old" is the first question before every contract step.

## 4. Space

### 4.1 Photos

- **What exists.** `plant_image.file_size_bytes` is the size the store reports when the upload is completed, never the client's
  word (`media.py:138-143`). The key is `gardens/<garden>/plants/<plant>/<image>` (`media.py:80`), so the store can be counted per
  garden by prefix.
- **Per garden:** the sum of `file_size_bytes` over completed, not deleted images. **Per user:** the sum over the gardens they
  own (AS-D7). No number is stored per user, so a change of owner needs no correction.
- **More than one owner** is possible in the model (`garden.py:26-27`). Then the longest-standing owner counts. If the
  sharing design allows exactly one owner, this rule falls away.
- **What a photo costs beyond itself:** three thumbnails (`F1-S3`), a few percent by estimate, counted with it. Reference
  pictures of species belong to no garden: shown as "shared pictures", counted for nobody.

| Number on the page | Exact? | From |
|---|---|---|
| Photos in use, per garden and user | exact | the database |
| Waiting to be removed (deleted plants and photos, files still there) | exact | the database |
| Files without a record, uploads never finished | exact once a night | the store's own list compared with the database |
| Rows of a garden, in MB | estimate, marked "about" | 4.2 |

### 4.2 Database rows

- Count the rows of each table per garden, and give each garden its share of the table's real size
  (`pg_total_relation_size`, indexes included). The shares then add up to the true size of the database. A byte-exact sum
  per row would read every row and still leave out indexes and empty space.
- Tables with `garden_id` directly: locations, plants, plans, shapes, tags, tag links, `sync_log`, `idempotency_key`,
  `sync_conflict`. Through the plant: tasks, notes, events, images. Profiles and species are shared and count for nobody.
- `sync_log` will be the largest: it keeps each version of each record for ever, with its content. It must not be shortened
  without care: its `plant_profile` rows are what shares a species with a garden (`SCOPE.md`, standing invariants).
- **Cost:** one pass over each table, once a night. A read of a million `sync_log` rows takes seconds; nobody waits for it.
  SQLite, used by the default tests, has no such size function: there only the rows are counted.

### 4.3 Kept or counted

- Table `garden_usage`: photo bytes and count, derived bytes, rows, estimated row bytes, waiting to be removed, counted at.
- **Photo bytes are a running number**, changed in the same transaction as `complete`, a photo's delete and a plant's
  delete. The garden's lock is held there already (`app/api/deps.py:53-54`), so two uploads cannot lose a change.
- **Everything else is counted by the nightly job**, which also counts the photos anew, corrects the running number and
  writes down by how much. A difference that is not zero is shown on the health page: it means a fault.
- **Trap:** `complete` can be called again within the 15 minutes the upload address lives, with another file. Add the
  difference to the old size, not the new size.

### 4.4 What stays in the store for ever today

- Nothing in `app/` deletes an object. Deleted plants leave their photos, and an upload that was never completed leaves a
  file no page names.
- ◆ **Recommended:** the file of a deleted photo goes 30 days after the delete. It does not count for the user from the
  first day. The operator decides, because it is user data, though deleted by the user.
- An unfinished upload's file goes after 7 days. **Trap, checked in the phone's source:** the Server must **not** log this as
  `deleted`. The phone has taken over the Server's id for its waiting photo (`MediaUploadCoordinator.kt`,
  `replaceUploadIdentity`). A pulled `deleted` marks that row as deleted (`PullRunner.kt:163-170`), and the photo that never
  reached the Server disappears from the phone's pages. Remove the file only, and leave the row.

### 4.5 Limits

**Where they are checked**

1. **At the upload intent** (`media.py:55`). The intent has no size today (`schemas.py:317`). New optional field
   `file_size_bytes`; the phone knows the size before it asks (`MediaUploadCoordinator.kt`: the file exists first). In use + reserved + new
   > limit: refused, no row, no address.
2. **In the signed address.** With the size known, it is signed into the address, and the store accepts only this length.
   Checked here with boto3 1.44.18: `ContentLength` makes `content-length` a signed header. That the store refuses another length must
   be proved on the real one. Today an address accepts any size, and the 50 MiB check comes after the bytes are on the
   disk (`object_storage.py:17-18`).
3. **At completion** (`media.py:131`), with the store's size, for clients that send none.

- Reserved: intents with a size, younger than the 15 minutes of their address. Older ones do not count, else a phone's
  repeated tries would fill the limit: each try makes a new intent.
- Two uploads into two gardens of one owner: lock the owner's row after the garden's, then add up. Always in this order.
- Text sync is never stopped by the limit.

**The answers.** `413` with `code: "storage_limit_reached"`, next to today's 413 for one photo that is too large
(`code: "photo_too_large"`). The contract already tells clients that a 413 is final and need not be tried again
(`operations.yaml:380`). When the server's own disk is short (AS-D9): `507` with `code: "server_storage_full"`, which a client may
try again later.

**What each client shows**

| Client | Today | Wanted |
|---|---|---|
| Phone | Every refusal is "Upload failed" with Retry. The photo stays on the phone. Nothing says why | "Your storage is full (10 GB). The photo stays on this phone." It waits and tries again once a day, or after something was deleted. In a garden of somebody else: "The storage of this garden's owner is full" |
| Desktop | Uploads no photos yet (`PY1-P10` plans it) | The same wording from the start; the queue keeps the photo |
| Web | Cannot upload yet | The same wording; the chosen file is not lost |
| All | Settings show no space | "Photos: 3.2 of 10 GB", from a new `GET /me/usage`. Amber from 80 percent on |

**Lowering a limit below the present use** deletes nothing. It stops new photos only, and the page says so before the act.

### 4.6 The machine's disk

- Photos, database, queue and the containers share one disk (named volumes, `compose.yml:248-253`).
- Inside the API container the free space of `/` is that of Docker's own disk, on Linux the same one that holds the volumes.
  `shutil.disk_usage("/")` costs nothing. **Trap:** on Docker Desktop it is the virtual disk's, not the Windows drive's.
- **Backups:** up to 7 daily and 4 weekly full copies. While one runs, the photos exist once more inside the store's own
  container (`backup.sh:126-130`). Photos never change under their key, so a new backup could link the files of the last one instead of
  copying them. Hand this to `N6-S1`: it turns 11 copies into about one.

## 5. Health of the whole

### 5.1 What the API container can see by itself

Everything here goes over the compose network with rights the API has or needs anyway. Each check gets 2 seconds and runs in
the job of 5.4 once a minute; the page reads the last result with its time. So a hanging service never hangs the page.

| Item | How | Trap |
|---|---|---|
| API | process start, contract version (`contract_pin.py`), schema version against the code (`health.py:47-61`) | There is **no build number**: `deploy/Dockerfile` puts no commit into the image. Add a build argument, S |
| PostgreSQL | `SELECT version()`, start time, connections, `pg_database_size` of both databases, the largest tables | The SQLite of the default tests has none of it |
| Redis | `INFO`: version, start time, memory, last save | |
| Worker | Dramatiq's own heartbeat, the sorted set `dramatiq:__heartbeats__` with a time per worker (read in the installed version 2.2.1) | The worker has no health check in `compose.yml:209-223`. If it is dead, nobody sees it today |
| Queue | length of `dramatiq:default`, the age of the oldest waiting job, dead letters in `…XQ` | |
| Keycloak | `http://keycloak:9000/health/ready` (on in `compose.yml:125`; that port is not published), and one call as the service account | "Ready" and "the service account is accepted" are two lines |
| Object store | `/minio/health/live`, and one `head_bucket` | |
| Disk | free space (4.6), growth per week from the nightly numbers, "full in about n weeks" | Docker Desktop: 4.6 |
| Certificates | a TLS connection to `caddy:443` with each of the three host names; the end date is in the certificate | Plain HTTP installs have none: "does not apply", not red. The three names must reach the API as variables |
| Failed jobs | `enrichment_job` by state, over all gardens (`provenance.py:112`) | The present list is per garden. A species' name in the message is content: show the kind and the reason only |
| Sync conflicts | open rows of `sync_conflict` per garden, with their age | Counts only, never `client_payload` |
| **Refused changes** | **nothing today**: a `rejected` change is answered and forgotten (`sync.py:492-511`; `idempotency_key` keeps only applied and conflict) | New small table: day, garden, kind of record, class of reason, count. No content |
| Errors | requests by route and status, counted in the process (`app/core/metrics.py`) | Lost at every restart, right only for one process. Add up per hour into a table |
| Species sources | the last outcome per provider (`providers.py:34-72`) | **No source tells its quota through the Server.** Only the last `rate_limited` is known. The desktop asks its own sources with the user's keys; the Server knows nothing of it |

### 5.2 What the API must not read, and what serves instead

| Not from the API | Why | Instead |
|---|---|---|
| The Docker socket, also "read-only" or through a filter | Whoever talks to it owns the machine; and listing a container shows its variables, so every secret | Each service's own start time and version, as above. An unexpected restart shows as a young start time |
| Logs of the containers | They may hold names and addresses | The hourly error counts, with a request id. The text stays on the machine: `docker compose logs` |
| The backup folder | It holds password hashes and Keycloak's keys (`backup.sh:36-38`) | The status file of the backup service |
| `.env` | All secrets | Which settings are set, as yes or no |
| Starting, stopping, restoring, upgrading | An act on the machine from a web page is the machine for whoever steals the session | The page names the command. `SYS-GOAL-DEFER-005` stands: the web shows, it does not start |

### 5.3 Backups and restore tests

- **Today:** a cron line the operator writes by hand, a log file, nothing the Server can read (`SETUP_GUIDE.md:208-212`). The
  restore was proved by hand once, on 2026-12-05.
- **Taken over from the ideas session (N6):** a service `backup` on the compose network runs dump, mirror, retention and the
  weekly restore check, and writes a small status file into a folder the API mounts read-only.
- **To add there:** (a) its own database role with read rights only; (b) counts taken in the dump's own snapshot
  (`pg_export_snapshot`, `pg_dump --snapshot`), so that the restore check compares equal with equal; (c) photos compared
  by number and total size, five of them by content; (d) linked copies (4.6); (e) free space of the backup folder,
  which only this service can see.
- **Silence is not green.** Every status carries its time. A backup older than 26 hours is amber, older than 3 days red;
  a file that is missing says "unknown".

### 5.4 One scheduler for everybody

- Nothing in the Server runs by the clock today. Needed here: the minute's checks, the nightly count and comparison, retries
  of half-done acts, removals that are due. Needed elsewhere: the forecast (`SV2-P03`).
- **Design:** one more service `scheduler` with the same image: a loop that looks at a table `job_schedule` (name, every, last
  start, last end, last result), takes the due one under a PostgreSQL advisory lock and hands it to the existing queue.
  No new library. Its own heartbeat is a line on the health page.
- **Trap:** a timer inside the API process would run twice with two processes and die with a reload.

## 6. Acts

### 6.1 The gate: one state per user

New on `user_profile`: `access_state` with `active`, `waiting`, `blocked`, `leaving`; `sessions_valid_from`; `photo_limit_bytes`
(empty: the default).

- Read in `get_current_user_profile` (`security.py:248-276`). **It costs no extra query:** the user's row is loaded there for every
  request already. Sync, photos and pages all pass this one function.
- Refused when the state is not `active`, or when the token or cookie was made before `sessions_valid_from` (`iat` is in both).
- `waiting` serves self-registration with approval ("new accounts wait for a yes"). Whether that mode exists is FEAT-PL-ORDER's
  choice; the gate can do it. **Trap:** closing registration in Keycloak itself needs the right `manage-realm`, which the service
  account must not get. The Server's own switch (open, with approval, closed) does the same at the gate.
- A photo address that was already handed out works on for its 5 or 15 minutes. Accepted.

**The answer is 401, not 403.** Body: `{"detail": "…", "code": "account_blocked"}`; the codes are `account_blocked`, `account_waiting`,
`account_leaving`, `signed_out`. Reason, read in the clients: a 401 already does the right thing in all three. The phone tries
one refresh, gets a no from Keycloak and stops at once without losing anything (`AuthorizationInterceptor.kt`,
`PlantLibrarySyncWorker.kt`), while a 403 is retried 5 times and again every 30 minutes. The web goes to its sign-in page, where Keycloak
says that the account is disabled. The field `code` is additive, and the contract describes no 401 body today. ◆ (contract)

### 6.2 The acts

| Act | In the database | In Keycloak | Ask again | Can be undone |
|---|---|---|---|---|
| Block | `blocked` | `enabled: false` | yes | yes |
| Unblock | `active` | `enabled: true` | yes | yes |
| Sign out everywhere | `sessions_valid_from = now` | `/logout` | yes | no (sign in again) |
| End one sign-in | `user_client` ended, its session refused | `DELETE /sessions/{id}` | no | no |
| New password | sessions as above | temporary password, then `/logout` | yes | no |
| Take the second factor away | log only | delete the credential, then `/logout` | yes | no |
| Unlock after wrong passwords | log only | delete the lock | no | not needed |
| Let a waiting account in | `active` | nothing | no | yes (block) |
| Limit | `photo_limit_bytes` | nothing | no | yes |
| Server settings (registration, default limit) | a settings row | nothing | yes | yes |
| Export | a job | nothing | yes | not needed |
| Remove | `leaving`, date | `enabled: false`, `/logout` | yes, with the e-mail typed | for 30 days |
| Take an administrator's right away | `server_admin` ended | remove the role by the realm script | yes | on the machine |

- **"Role"** means the garden roles, which are the owner's business (`SV2-P01`), and the administrator's right (AS-D3). One exception ◆:
  a garden whose only owner is gone can get a new owner from the administrator, chosen among its members.
- **The temporary password** is made by the Server, shown once, never stored or logged. **Trap:** the answer must carry
  `Cache-Control: no-store`, and the audit row says "new password", nothing else.
- A block without a sign-out: the phone's offline token survives and works again after the unblocking. That is wanted: a
  block is a pause. For a lost phone the act is "sign out everywhere" plus a new password.

### 6.3 When one half fails

- There is no common transaction. **Rule: what takes a right away is done here first, what gives a right back is done there
  first.** So a half-done act is always the stricter one.
- Table `admin_act`: what, whom, by whom, state (`open`, `done`, `failed`, `taken back`), tries, last error class. The Server's half, the
  act and its audit row are one transaction. Then Keycloak is asked at once, so normally the page answers "done".
- If Keycloak does not answer: the act stays `open`, the job tries again after 1, 5, 15 minutes and then every hour, and the page says
  "Blocked here. The sign-in service has not confirmed it yet." It is safe meanwhile, because the gate refuses everything.
- All Keycloak calls used may be repeated without harm. "User not found" at a delete counts as done.
- **Trap at sign-out:** between the two halves a device may refresh once more and hold a fresh token for 5 minutes. So
  `sessions_valid_from` is set a second time after Keycloak's yes.
- A new password is the one act that is not repeated by the job: it would replace a password already handed over. It fails, and
  the administrator presses again.
- An unblocking whose second half fails leaves Keycloak open and the Server closed. The nightly comparison would block again:
  it must leave accounts with an open act alone.

### 6.4 Export

- A job writes a ZIP into the store under `exports/`: each garden the user owns as JSON in the form of the pull payloads, so the
  contract describes it already; their photos; their account data. The link lives 5 minutes, the file 7 days ◆.
- ◆ The user gets it themselves in Settings. The administrator may fetch it only for an account that is blocked or leaving,
  because it holds the content they otherwise never see (AS-D6). It is logged.
- **Trap:** it needs as much free disk as the photos. Check against the 5 GB of AS-D9 before the start, and write in parts, never whole
  in memory.
- Nothing exists today except the desktop's local backup.

### 6.5 Remove

1. **Asked:** state `leaving`, sign-in ended on both sides, a date 30 days ahead. The page shows what will go: gardens, plants,
   photos, MB. It names each shared garden and asks what happens to it.
2. **Shared gardens** ◆: a garden with other members is never deleted with its owner. The administrator picks the new owner; the
   suggestion is another owner, else the oldest editor. Its photos then count for the new owner: warn if their limit is passed.
3. **Taken back** any day before the date: unblock, nothing was lost.
4. **On the date** the job works in this order, each step repeatable: the store's files under each garden's prefix; the gardens (their
   rows go with them by foreign key); memberships, devices and activity; the user's row; last the Keycloak user.
5. **What stays:** species records (shared, no owner), a removed account's internal id in the audit table, and `removed_account` with
   the old subject, so that it is never created anew.

- **Trap, orphans:** no foreign key leads from a garden to a user. Deleting the user alone leaves their gardens and photos behind for
  ever, visible to nobody.
- **Trap, backups:** the data stays in the kept backups for about five weeks. The page must say it. And **a restored backup brings
  removed accounts back.** So the list of removals also lies beside the backups, and `restore.sh` applies it again at the end.
- **Trap, devices:** the copy on the user's phone and computer cannot be deleted from here. Say it plainly.
- Deleting data is the operator's own decision each time: nothing is ever removed without this act.

### 6.6 What each client does when its user is blocked in the middle of offline work

| | Today, read in the source | Wanted |
|---|---|---|
| **Phone** | Nothing is lost: outbox and photos stay. With a token still fresh: 401, refresh refused, stops with "sign in again" (`PlantLibrarySyncWorker.kt`, `SignInExpired`). With an old token the refused refresh is not caught before the request (`AuthorizationInterceptor.kt`, first `runBlocking`), so it counts as an unknown fault and is tried again and again. Outside the first sync no page says anything: it shows "n changes waiting" | A line on Sync and Home: "Your account is blocked on this server. n changes are kept on this phone. Ask the person who runs the server." Catch the first refresh. S to M |
| **Desktop** | Nothing is lost. A refused refresh signs the app out and keeps library and outbox (`auth_service.py:253-258`). The user reads "Not signed in". On a 401 or 403 from the Server they read "Check your connection and try again", which is wrong (`sync_worker.py:36-49`: the code `auth` has no text) | The same sentence as above. Work on the local library goes on. S |
| **Web** | A 401 leads to the sign-in page with "Your session ended", and unsaved input is lost (planned: `WD1-B26`, row `WD-V1-QA-26`) | The reason in the address: "Your account is blocked". S |
| **Unblocked** | All three go on; the desktop needs a new sign-in | The waiting changes go up; conflicts as always |
| **Removed** | Phone and desktop keep their copy; the waiting changes can never go up | "This account no longer exists on the server. Your data on this device stays." |

- **Trap for whoever blocks a member of one garden** (role down to viewer, or out): phone and desktop send before they fetch. A
  refused push therefore also stops the pull for as long as a change waits (`SyncCoordinator.kt`; `sync_worker.py:118-130`). Tell
  FEAT-PL-ORDER.
- **Trap, never do it:** send `deleted` changes to a device to take its data away. The clients would apply them to the user's own
  copy.
- **Trap, a second user on the same device:** the first user's waiting changes go out with the second user's token, if both know the
  garden. The Server cannot see it. For the clients; it belongs to the design of accounts on all clients.

## 7. Security

### 7.1 To repair before the first administrative route exists

1. **Keycloak's console and admin API are on the internet** in the HTTPS setups: Caddy passes everything on the sign-in host
   (`Caddyfile:26-29`). Keycloak's own guide says that `/admin/`, `/metrics` and `/health` are not to be exposed. Change: pass only
   `/realms/plantlibrary/*`, `/resources/*` and `/robots.txt`, and answer 404 for the rest, `/realms/master` included. The console then works from the
   machine itself. **Trap:** the console signs in through the public address unless `KC_HOSTNAME_ADMIN`, and perhaps the master realm's
   own address, points to the local one. To be proved in the household test. In the plain HTTP setup port 8080 is open to
   the home network without Caddy. S to M, **P1, should not wait for this feature.**
2. **The API is the database's superuser** (`POSTGRES_USER` in `compose.yml:21` and `:58`), and Keycloak uses the same account and server.
   Whoever breaks the API can change any password in Keycloak's tables and switch every trigger off. Change: three roles without
   superuser rights: the application (owner of its database only), Keycloak (its own only), backup (read only). New installs through
   `postgres-init/`, running ones by a script. M. The object store has the same fault: the API uses its root account
   (`compose.yml:26-27`). S.
3. **Keycloak's version**, section 2.5.

### 7.2 Signing in as an administrator

- A second confidential client `plantlibrary-admin` with one exact return address `/auth/admin/callback`. Only its tokens carry the
  role. The normal web sign-in can never yield an administrator's session, and the other way round.
- Checked at the return: signature, audience, role, `server_admin` row not ended, a second factor stored for the account (one Keycloak
  call), and **`auth_time` not older than 60 seconds**. The last is needed because `prompt=login` stands in an address the browser can
  change.
- Then a cookie of its own: `__Host-plantlibrary_admin`, `HttpOnly`, `Secure`, `SameSite=Strict`, 1 hour, not extended. The prefix `__Host-` stops a
  page on a neighbouring host from planting one; the review of 2026-12-24 showed this attack for the normal cookie
  (`validation/SV1-B24_security_review_triage.md`, F5). The session is a row in the database, so ending it works at once and the list of
  running administrator sessions is real. On plain `http://localhost` Safari keeps no `Secure` cookie: use another browser there.
- **The first administrator:** `deploy/household/make_admin.py` on the machine. It asks for address and first password like the DNS token
  (not shown, not in the history), creates the Keycloak account with the role and the duties "new password" and "set up second factor",
  and writes the `server_admin` row through a command in the `api` container. The same script takes the right away, and helps
  when the second factor is lost.

### 7.3 The routes

- **Prefix `/api/v1/admin`**, one router, one dependency `require_server_admin` on the router itself, so a new route cannot
  forget it. Caddy passes `/api/*` already (`app.caddy:12`).
- No route takes a garden role, and none uses `require_garden_role` or `get_current_user_profile`. Garden and user routes refuse an
  administrator's account: it has no `user_profile`, and the creation on the first token must refuse its subject (tell `SV2-P01`).
- **One route for all acts:** `POST /admin/users/{id}/acts` with a JSON body (`act`, `reason`, `confirm`). So asking again, limits and the log exist in
  one place. The body is always required: a form of a foreign page cannot send JSON without the browser asking first (7.4).
- One contract file as today, with the tag `admin`. **Trap:** the generated Python and Kotlin clients would get these routes as well.
  The generator script should leave the tag out for these two (`scripts/generate_clients.py` of SharedContracts; not there today).
- For the web: a 401 under `/api/v1/` sends the browser to the normal sign-in (`client.ts:62-67`), and the page guard asks for a garden
  (`ProtectedRoute.tsx:70-78`). The administrator's pages need a client and a guard of their own.
- Switched on by the install: `ADMIN_AREA=on` needs HTTPS or `localhost`, and the service account's secret; else the Server names what is
  missing and answers 404 under the prefix (AS-D12).
- ◆ Optional, off by default: Caddy lets the prefix pass from the home network only. **Trap:** on Docker Desktop every visitor seems to come
  from a private address, so there it protects nothing.

### 7.4 Asking again, CSRF, rates

- **Asking again:** the acts marked in 6.2 need a sign-in not older than 10 minutes. Else 403 with `code: "sign_in_again"`; the page leads through the
  sign-in and comes back to the same act. Only the confirmed act runs, never one stored in the address.
- **CSRF:** four locks, each cheap. `SameSite=Strict`; a JSON body (FastAPI refuses others since 0.132, guarded by a test); a header of its own
  `PlantLibrary-Admin: 1`, which a foreign page can only send after a question that the Server answers with no; and the `Origin` must
  be the install's own address. The last is the important one: the media and sign-in hosts are "the same site" for a browser,
  and on `localhost` so is every port.
- **Rates:** Keycloak's lock guards the sign-in. For acts, counted from the audit table, so a restart does not reset it: 30 an hour, 5
  removals a day, 10 new passwords a day ◆. Reads: 120 a minute in the process. There is no limit anywhere in the app today.

### 7.5 The audit table

- `admin_audit`: time, who (id of `server_admin`), act, kind and public id of the target, outcome (`asked`, `done`, `failed`, `refused`), before and after for
  numbers and states, request id, hash of the row before. Never a name, an address, a password or a garden's content. So it needs no
  deletion when an account is removed.
- **Only added to:** a trigger refuses UPDATE, DELETE and TRUNCATE. That stops faults of the program. It does not stop somebody with the
  database's superuser, which is the second reason for 7.1, point 2. The chain of hashes shows a later change, and
  the nightly backup keeps a copy the API cannot reach.
- Reading a user's page or an export is logged once per session and user; reading lists is not.
- Keycloak's own admin events are switched on too, without details: they catch what is done in the console, past this table.

### 7.6 Threats and answers

| # | Threat | Answer | What remains |
|---|---|---|---|
| 1 | A normal user calls an administrative address | 7.3: other cookie, role and row; proof in section 8 | none known |
| 2 | A garden owner thinks owner means more | Garden roles are never read there | none |
| 3 | A stolen phone or desktop token | Bearer tokens are not accepted | none |
| 4 | A stolen administrator cookie | `HttpOnly`, 1 hour, asking again before acts, second factor, ended in the database at once | Reading for up to an hour |
| 5 | An administrator's password is guessed or reused | Second factor required; Keycloak's lock | Somebody who gets both |
| 6 | The API is broken into | 7.1, point 2; no `manage-realm`; no Docker socket; master realm out of reach | All accounts of this realm: `manage-users` can set passwords |
| 7 | The service account's secret leaks | Usable only where Keycloak's admin API is reachable: after 7.1, point 1, only on the machine or the home network | Change it by script |
| 8 | A foreign page makes the browser act | 7.4 | none known |
| 9 | A page stored as a "photo" | Signed `attachment` (done); `image/*` only is still open (`F-SV1-B24-02`): do it with the new intent field | |
| 10 | Script in a name (users choose their own) | Names are data in every answer; the page's content policy; a test with a hostile name | |
| 11 | An administrator makes others administrators, or a thief does | No route does (AS-D3) | Somebody on the machine |
| 12 | The last administrator is locked out | The last one cannot take their own right away; the script on the machine | |
| 13 | An administrator reads private content | No route delivers it; export only with a new sign-in and a log row | Somebody on the machine can read everything. Say so in the privacy text |
| 14 | Traces are removed | 7.5 | Superuser on the machine |
| 15 | Strangers fill the disk | Limit, signed size, the 5 GB stop, approval of new accounts | Rows are not limited: the page shows the largest gardens |
| 16 | A blocked user comes back with a new account | Approval or closed registration | With open registration not preventable |
| 17 | A removed user comes back out of a backup | List of removals beside the backups | |
| 18 | Somebody finds out who has an account | Unknown and forbidden give the same answer. Without mail the registration page itself tells whether an address is taken | Known, small |
| 19 | Keycloak is down | Blocked stays blocked, the web goes on, 503 instead of 401 for tokens (`SV-15`) | No administrator sign-in meanwhile |
| 20 | Sensitive data in logs | Class and id only; a test looks through the log output of every act | |

## 8. How the tests prove it

1. **Every route is guarded, by construction.** A test walks the application's route table: each route under `/api/v1/admin` depends on
   `require_server_admin`; no other route does; none of them uses a garden role. A new route without the guard fails.
2. **A matrix over every operation**, built from the OpenAPI file, not from a list by hand: nobody; a normal user; viewer, editor, owner of a
   garden; a user with a valid bearer token; a token with the role but no row; a row but no role; an ended administrator; an administrator
   after 11 minutes for each act that asks again; a foreign `Origin`; a form body. Each: refused with the named status, **and nothing
   changed** (state of all tables before and after). An operation missing in the matrix fails.
3. **The other way round:** an administrator's cookie on every user and garden route is refused.
4. **On PostgreSQL** (the stack tier runs modules twice already, `tests/conftest.py`): the audit trigger refuses UPDATE, DELETE and TRUNCATE;
   two uploads at once do not pass the limit; a removal leaves no row and no file of the user, and every row of the others.
5. **On the real stack with the real Keycloak** and two made-up accounts: block one in the middle, its next request is 401, its refresh is
   refused, its waiting change is still there and goes up after the unblocking; sign out everywhere ends an **offline** token; the service
   account can do the listed calls and gets 403 for `clients` and for `PUT` on the realm.
6. **Halves:** Keycloak is stopped in the household test's own stack (never the shared one), a block is made, refused here at once, `open` on the page, `done` after
   the start. In the default tier Keycloak is a process boundary: a small local HTTP server with recorded answers, like the store's in
   `tests/conftest.py:147`.
7. **In a real browser** (`tests/household/`): `/admin` and `/realms/master` on the sign-in host answer 404; sign-in with second factor; a normal user
   opens the address by hand and sees no data.
8. **A security review** of the diff before the first release with this area, as `SV-V1-SEC-02` was done.

## 9. Routes and tables, for the lead and the pages

All under `/api/v1/admin` unless named.

| Route | Gives | Cost |
|---|---|---|
| `GET /auth/admin/login`, `/auth/admin/callback`, `POST /auth/admin/logout` | the administrator's session | |
| `GET /session` | who, until when, signed in at | one row |
| `GET /overview` | counts (users, waiting, blocked, active in 7 days), space, disk, what needs attention | a few sums over prepared numbers |
| `GET /users?search&state&sort&cursor` | name, address, state, created, last contact, gardens, photos, limit | one query over mirror, activity, usage |
| `GET /users/{id}` | the same plus second factor, failed sign-ins, open acts | plus two Keycloak calls |
| `GET /users/{id}/devices`, `…/gardens` | sign-ins; gardens with role, size, members' count | one query each |
| `POST /users/{id}/acts`, `GET /acts?state`, `POST /acts/{id}/take-back` | acts and their state | |
| `GET /gardens`, `GET /storage` | largest gardens, gardens without an owner, sums, growth, last correction | prepared numbers |
| `GET /health` | section 5 | prepared, at most a minute old |
| `GET /audit?user&act&from&cursor` | the log | |
| `GET/PUT /settings` | registration mode, default limit | |
| `GET /api/v1/me/usage` (for every user) | own space and limit | one sum |

New tables: `server_admin`, `admin_session`, `admin_act`, `admin_audit`, `identity_mirror`, `user_activity`, `user_client`, `garden_usage`, `sync_refusal_day`,
`request_error_hour`, `job_schedule`, `service_check`, `server_setting`, `removed_account`. New columns: three on `user_profile`, `upload_size_bytes` on `plant_image`. Additive
migrations only; nothing old is filled in except the photo sums, by the first nightly count.

## 10. The Server's slices, in order

| Slice | What | Size, risk | Needs |
|---|---|---|---|
| `A` Ground | Caddy closes Keycloak's admin paths; three database roles; `realm_step.py`; Keycloak brought up to date | M, H | nothing. **Worth doing now, before self-registration** |
| `B` Gate and activity | state per user, `code` in refusals, 503 for an outage (`SV-15`), e-mail kept current, last contact, `PlantLibrary-Client` | M, H | together with or right after `SV2-P01` |
| `C` Door | administrator's client, cookie, second factor, `make_admin.py`, route guard, audit table, proofs 1 to 4 and 7 | M, H | `A` |
| `D` See | scheduler, mirror, usage count, health checks, all `GET` routes | L, M | `B`, `C`; backup lines need `N6-S1` |
| `E` Act | the acts of 6.2 except export and removal, retries, comparison at night | M, H | `C`, `D` |
| `F` Limits | size in the intent and in the address, 413 and 507 with codes, `GET /me/usage`, files of deleted photos | M, H | the batches of `SV1-P05`; a contract step |
| `G` Leave | export, removal, list beside the backups, `restore.sh` | M, H | `E`; the rule for a garden's owner from FEAT-PL-ORDER |

- `D` alone already answers the operator's first questions: who is registered, how much space, when last seen.
- Each slice with a route needs the contract first (SharedContracts, "announced, then served"), then the export row, then the web.
- Clients: wording for a refusal (phone S to M, desktop S, web S) with `B`; the full-storage wording with `F`. All of them can come later than the
  Server without harm, because the 401 already works.
- All batches touch sign-in, schema or security: Opus by session rule 1. `B`, `C`, `E` and `G` take the lock `STACK` for their proofs.

## 11. What the web cannot do, and where it is done instead

| Act | Where |
|---|---|
| Make the first administrator; help a locked-out one | `make_admin.py` on the machine |
| Restore a backup, upgrade, start and stop services, change secrets | scripts and `docker compose` on the machine; the page shows the command |
| Read logs | on the machine |
| Delete data on a user's phone or computer | nowhere |
| Everything else in this file | the web |

None of it is a reason for pages in the desktop app. It would need the same rights over the same network, and it would
open the bearer path that AS-D4 closes.

## 12. Where this file and `areas/ux.md` differ (read at 23:30; for the lead to decide)

Agreed without a word between the two: web only, numbers and never content, no "sign in as", photos count for the garden's owner, a limit stops
photos only, one act for a block on both sides, a waiting time before a removal, a log nobody can edit.

| Point | `ux.md` | Here | Recommendation |
|---|---|---|---|
| The administrator's account | `UX-1`, `UX-4`: a role on a normal account; a separate one is advised, not forced | AS-D1: always separate | Separate. If the lead takes `UX-4`, everything else here still holds: own sign-in, own cookie, second factor, `server_admin` row. Only "has no `user_profile`" falls away |
| **Passwords** | `UX-10`: no password passes through a PlantLibrary page; a link opens Keycloak's console | 6.2: a temporary password, shown once | **Here.** 7.1 closes the console to the outside, so the link would work on the machine or at home only. Without mail there is no other way to help from elsewhere |
| **Lost phone** | B7: on its next contact the app erases its copy | 6.6: never take data away from a device | Only as an act of its own ("this phone is lost"), never with a block. The refusal carries a code of its own (`device_lost`), and the user is told that unsent photos go too. No client can do it today: M on the phone, and it needs the device's id (3.4) |
| Removal | `UX-8`: 14 days; refused while the user is the only owner of a shared garden | AS-D10: 30 days; the new owner is chosen in the act | The days are only a number. Refusing until an owner is chosen and choosing inside the act are the same rule |
| Export | `UX-9`: only the user can fetch it | 6.4: the administrator too, for a blocked or leaving account | Take `UX-9`, it is cleaner. Then a blocked user gets their data only after an unblocking |
| Full disk | 95 percent | AS-D9: less than 5 GB free | A fixed amount. 95 percent leaves 2 GB on a small disk and wastes 200 GB on a 4 TB one |
| Log | `UX-16`: kept 400 days | 7.5: kept for ever, no names in it | Either. 400 days need one table per month, because the trigger refuses every delete |
| Sign in again after | 5 minutes | 10 minutes | A number |

What `ux.md` needs and sections 6 and 9 did not name yet:

- **Notices** (`UX-11`): a table `notice` (to all or to one, text or kind, until when) and `GET /me/notices`. Each client shows them. S on the Server.
- **Put aside for seven days** (`UX-12`): a small table by administrator and line. S.
- **The user ends a device themselves** (B7): `GET /me/devices` and `DELETE /me/devices/{id}`, with the functions of slice `E`. The most useful act of
  all for a lost phone, because it needs no administrator. S, in `E`.
- **Turn a wrong registration away** (B8): an account that holds nothing goes at once, without the waiting time.
- **Pause photo uploads for everybody** (B2): a setting; the answer is the 507 of 4.5 with `code: "uploads_paused"`.

## 13. Found in passing

| Finding | Place | Priority |
|---|---|---|
| Keycloak's console and admin API published by the HTTPS setups | `deploy/household/Caddyfile:26-29` | P1 |
| API and Keycloak use the database's superuser | `deploy/household/compose.yml:21`, `:120` | P1 |
| A user disabled in Keycloak keeps the web for up to 12 hours | `app/core/security.py:263-274` | P1 |
| Backups hold up to 11 full copies of the photos | `deploy/backup/backup.sh` | P2 |
| Same e-mail with a new Keycloak account: 500 at the first sign-in; a changed e-mail never arrives | `app/api/routes/auth.py:141-151` | P2, P1 with self-registration |
| A shared computer's device cannot belong to two users | `app/api/routes/client_devices.py:27-35` | P2 |
| Refused changes leave no trace on the Server; desktop and phone say "Sync complete" or nothing | `app/api/routes/sync.py:492-511` | P2 |
| The worker has no health check, the image no build number | `compose.yml:209-223`, `deploy/Dockerfile` | P3 |

## 14. Not proved, to be proved by the batch that builds it

1. The service account's calls against a real Keycloak; the rights were read in the source only.
2. That the store (`pgsty/silo`) refuses an upload of another length than the signed one.
3. That the console still signs in on the machine once `/realms/master` and `/admin` are closed outside.
4. Everything Keycloak-related was read at 26.0.0. After the upgrade: `sid`, `auth_time`, "not before" for offline tokens, the partial `PUT`.
5. The upgrade of a running Keycloak database from 26.0 to the present version.
6. That the free space of `/` in the container is the volumes' disk on the operator's machine.
7. What the clients do was read, not run.

## 15. Sources

- Keycloak 26.0.0, source: [UserResource](https://github.com/keycloak/keycloak/blob/26.0.0/services/src/main/java/org/keycloak/services/resources/admin/UserResource.java),
  [UsersResource](https://github.com/keycloak/keycloak/blob/26.0.0/services/src/main/java/org/keycloak/services/resources/admin/UsersResource.java),
  [RealmAdminResource](https://github.com/keycloak/keycloak/blob/26.0.0/services/src/main/java/org/keycloak/services/resources/admin/RealmAdminResource.java),
  [AttackDetectionResource](https://github.com/keycloak/keycloak/blob/26.0.0/services/src/main/java/org/keycloak/services/resources/admin/AttackDetectionResource.java),
  [UserPermissions, RolePermissions](https://github.com/keycloak/keycloak/tree/26.0.0/services/src/main/java/org/keycloak/services/resources/admin/permissions),
  [TokenManager](https://github.com/keycloak/keycloak/blob/26.0.0/services/src/main/java/org/keycloak/protocol/oidc/TokenManager.java)
- Exposed paths and the console's address: [reverseproxy.adoc](https://github.com/keycloak/keycloak/blob/26.0.0/docs/guides/server/reverseproxy.adoc),
  [hostname.adoc](https://github.com/keycloak/keycloak/blob/26.0.0/docs/guides/server/hostname.adoc)
- Fine-grained rights with `reset-password`: [AdminPermissionsSchema 26.4.0](https://github.com/keycloak/keycloak/blob/26.4.0/server-spi-private/src/main/java/org/keycloak/authorization/fgap/AdminPermissionsSchema.java)
- Releases: [github.com/keycloak/keycloak/releases](https://github.com/keycloak/keycloak/releases) (read 2026-12-24)

STATUS: complete
