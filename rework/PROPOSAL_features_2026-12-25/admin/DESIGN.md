# Administration — the design

Session ADMIN-LEAD, 2026-12-24, for the operator's order of about 23:15: a section in which the person who runs a
PlantLibrary server sees and manages everything about its users. Feature key **`FA`**.

Read at superproject `db69410`; working trees: Server `fae6bbf`, Dashboard `45e3051`, PyApp `1f47bad`, AndroidApp
`e5e71ca`, SharedContracts `3cf15ea`, Workspace `4d63c08`. Nothing was built, started or changed.

- **This file decides.** `areas/server.md` (how the Server does it) and `areas/ux.md` (what the pages look like and
  say) are its working detail and are named by section. Where this file says something else than an area file, this
  file stands; section 0.1 lists every such point.
- The choices are `DECISIONS.md` (`R-A1` to `R-A47`). **◆** marks what the operator can veto.
- It stands on FEAT-PL-ORDER's design (`../PL-order/DESIGN.md`, points 8 and 9: several gardens, accounts). It does
  not design registration, invitations or sharing again.

Contents: 0 in one page · 1 what stands already · 2 principles · 3 where · 4 who · 5 what is seen · 6 data ·
7 contract · 8 Server · 9 web · 10 the machine · 11 security · 12 edge cases · 13 for many users · 14 the proof ·
15 slices · 16 the other designs · 17 found in passing, not proved.

## 0. In one page

- A section **Administration** in the web app, `/admin`. Nine pages: Overview, Users, User, Gardens, Storage, Devices,
  Server, Notices, Activity. Nothing in the desktop app, nothing on the phone.
- An administrator is **a separate account** with a second factor and a session of one hour. It is made by a command
  on the server's machine, never by a page.
- It sees **numbers, never content**: who, when, how much. No plant, no photo. Every act and every look at one person
  is written into a log that nobody can change.
- It can invite, let in, block, sign out, send a reset link, set a limit on space, hand a garden without an owner to a
  member, and remove a person: with 30 days of waiting, a way back and an export.
- What a web page cannot do (the first administrator, a restore, an update, a locked-out administrator) is one command
  on the machine.
- Three repairs come before everything, also before self-registration: the sign-in service's console is reachable from
  outside today, the Server uses the database's superuser, and a blocked person keeps the web for 12 hours.
- Eight slices, `FA-S0` to `FA-S7`. After `FA-S3` the operator's three questions are answered (who is registered, how
  much space, when last online). After `FA-S4` a household is served.

### 0.1 Where this file overrules an area file

| In | It says | Here |
|---|---|---|
| `ux.md` UX-4, 5.2, 6.3 `R8`, 7 "Make an administrator" | an administrator is a role on a normal account; a page makes one | a separate account, made on the machine (4.1, 4.3). Users gets a region "Administrators" (9.2). `ux.md` 13 already draws it |
| `ux.md` 6.3 `R7`, 7 "Remove now" | removal at once, with the e-mail typed | no such act on any page (8.8) |
| `ux.md` 7 "New password"; `server.md` 6.2 "New password" | a temporary password shown once | a one-time reset link (8.7) |
| `ux.md` 7 "Sign out and block a device", 8.1 "A lost device", 8.2 "reported lost" | the app erases its copy at the next contact | sign out and refuse; no erase (8.7, 12) |
| `ux.md` 6.5 `R5`, 7 "Clean up unfinished uploads" | older than a day | older than seven days (8.5) |
| `ux.md` 6.5 `R6` | "Space per user: no limit" as the default | 10 GB for accounts made after the feature (8.5) |
| `server.md` 6.1 | a `leaving` account is refused everywhere | three calls stay open to it (8.2) |
| `server.md` 6.4 | the administrator may fetch the export of a blocked or leaving account | never; the machine does it (8.8, 10) |
| `server.md` 4.4 | unfinished uploads go by themselves after 7 days | by the administrator's button (8.5) |
| `server.md` 6.5, AS-D10 | 7 days for an account that holds nothing | at once, if it never signed in or still waits; else 30 days (8.8) |
| `server.md` 7.2 | `make_admin.py`, `realm_step.py` as two scripts | verbs of one entry `admin.py`; the files behind it are the plan act's (10) |

## 1. What stands already

Nothing like an administration is built or queued. What exists or is decided, and is not planned a second time:

| What | Id, place | For this design |
|---|---|---|
| The person who runs the server is a named kind of user | `SYS-GOAL-USER-004` | This feature is that person's tool |
| The web shows a backup's state and never starts one | `SYS-GOAL-DEFER-005` | Kept (R-A3) |
| Provider keys are not edited in the web | `SYS-GOAL-DEFER-015`, `OD-08`, `SYS-SEC-SECRET-006`; V2 programme page "Not in the programme" | Kept (R-A38): state only |
| Keycloak stays the sign-in service | `D-V1-12` | Everything here uses it; nothing replaces it |
| An account exists from its first accepted sign-in | `SYS-SEC-AUTHN-005`; audit finding `SV-08`; runbook line `SV2-P01` | FEAT-PL-ORDER brings it forward. It must pass the gate of 8.2 |
| Each installation has its own device identity, with revocation | `SYS-SEC-DEVICE-003`, `-005`, `SYS-SEC-DEVICE-REVOKE-001` to `-003` (decided, not built) | Met by sign-in session, not by device row (8.3, 8.7). The device's own name comes later (`FA-S7`) |
| "Last seen" of a device is never written | product gap `P-8`, `UB-20`; checked: no write in `app/` | Closed by 8.3. **Comes earlier**: every week it waits is a week without history |
| A blocked account keeps the web for up to 12 hours | `S7` in the Server's `validation/SV1-B24_security_review_triage.md`; look again at "the V2 plan, or the first account that has to be blocked" | That date is now. Closed by 8.2 (`FA-S1`) |
| A photo can be swapped after it was accepted | `S5`, same file; look again at "gardens can be shared" | That date is now. Closed in `FA-S5` (R-A45) |
| A sign-in service that is down reads as "not signed in" | audit finding `SV-15` | Closed in `FA-S1`: it answers 503 |
| The upload intent accepts any content type | `F-SV1-B24-02` (Server `implementation/FINDINGS.md`) | Taken into `FA-S5`, where the intent changes anyway |
| Export, deletion and how long data is kept must be defined before a public release | `SYS-SEC-PRIVACY-006` | Defined by 8.8 and 13 |
| Traces across the parts; monitoring | `SYS-OPS-MONITOR-003`, `-005` | The Server page shows grouped errors; the lines stay on the machine |
| Backup and restore are host scripts; a restore drill exists | `SV-OPS-BACKUP-01`, `SV-OPS-RESTORE-01`, batch `SV1-B06` | Kept. Reported to the page by `N6-S1`, `N6-S2` |
| "The host looks after itself" | feature `N6` of `../PL-ideas/FEATURES.md`; `PI-18` to `PI-20`; lines `SV2-P34`, `SC2-P38`, `SC2-P40`, `WD2-P33` | Taken in part, replaced in part: section 16 |
| A garden as an archive file | feature `N15`; lines `SC2-P36`, `SV2-P39`, `PY2-P36`, `WD2-P34` | It is the export's format (8.8). `FA-S6` waits for it |
| Who did it | feature `N8`; lines `SC2-P34`, `SV2-P35` | Its stamps must outlive a removed member (8.8) |
| Members of a garden, invitations by link, archive in place of delete, the last owner cannot leave | FEAT-PL-ORDER point 8 (slices `G-0` to `G-6`); replaces the member part of `SV2-P01` | Used as it is. The ownerless garden is this design's (8.7) |
| Registration in three modes, the page `/join`, the reset link, "Close my account" | FEAT-PL-ORDER point 9 (slices `A-0` to `A-5`) | Used as it is. The pages that switch, list and invite are this design's (9.2) |
| A page "Admin review" | `/admin-review`, `PageContract_Admin_review.md` | Renamed "Review" (R-A4) |
| The frost warning's nightly job | `R-22`, line `SV2-P03` | Shares the one scheduler of 8.6 |
| A 401 on the web loses unsaved input | row `WD-V1-QA-26`, batch `WD1-B26` | The refusal's reason rides on its fix |
| One instance is one household | `NG-14`, `WD-05` (proposals only) | No longer true once FEAT-PL-ORDER is built. This design is what makes many households on one server safe |
| An admin console as an idea | `PROP-FN-039` (July) | History. Its one open point, editing provider keys, stays closed |

## 2. Principles

1. **The stricter half first.** An act that touches the Server and the sign-in service is done so that a failure in
   the middle leaves the person with fewer rights, never more.
2. **Nothing is deleted by an act.** Removal is a state with a date, a way back and an export. What deletes for good
   is a job on a date, or the operator's own command.
3. **Numbers, never content.** The Administration counts and measures. It does not look.
4. **Every act leaves a line** that no administrator can change, and the person it was done to can read it.
5. **One place.** The web for what a page can do; one command on the machine for the rest. No third place.
6. **Useful in a household, safe for many.** Every slice helps a server with five people. None needs a paid service,
   a mail server, a public address or a call to outside.
7. **Additive.** An app of today keeps working against the Server of every slice (the V2 programme's first rule).

## 3. Where

**The web, for everything a page can do** (R-A1). The Dashboard is served by the same Caddy as the API
(`deploy/household/app.caddy`), so the Administration needs no new address, no new certificate and no new build.

**The desktop app gets no administration.** It reaches the Server over the same network with the same routes as a
browser. It could do nothing more, it would need the rights a second time, and it works with bearer tokens, which may
never carry an administrator's right (4.2).

**What a web page cannot do**, and where it is done:

| It cannot | Because | Done by |
|---|---|---|
| Make the first administrator, or help one who lost the password or the second factor | nobody is there to sign in | `admin.py make-admin`, `recover-admin` (10) |
| Change a running realm of the sign-in service | needs rights the Server must not hold | `admin.py realm-step` |
| Start a backup, restore one, update, restart a part | needs the Docker socket or a destructive script | the scripts that exist (`deploy/backup/`, the guide's update step). The page shows the state and the command |
| Be there when the API or the sign-in service is down | no API, no page | a static page from Caddy (R-A5); `admin.py status` |
| Work on a plain-HTTP install at home | the cookie cannot be `Secure` (R-A6) | `admin.py status`; the guide's HTTPS chapter |
| Show the log, a secret, a file of the machine | they hold names, addresses and keys | the machine |
| Fetch an export for an account that cannot sign in | only the user may fetch theirs (R-A34) | `admin.py export` |
| Take the protection off an existing account | R-A32 | `admin.py unprotect` |
| Reach a device that is off; see inside a device; take data back from a device | it is not there | at its next contact; the device's own Sync page |
| Send a message outside the apps without a mail server | none is required | the administrator copies the link and sends it |

`ux.md` section 10 has all 17 with the day on which each matters.

## 4. Who

### 4.1 The account

- A row in **`server_admin`**: Keycloak subject, name, when made, when ended, by whom. Not a `user_profile`. No garden,
  no membership, no photos, no limit (R-A7).
- In Keycloak: an ordinary user of the realm `plantlibrary` with the realm role **`plantlibrary-admin`**. No right in
  Keycloak's own console comes with it.
- **Two keys** (R-A8): the role in the token *and* the row. Checked in Keycloak's documentation: `manage-users`, which
  the Server's service account holds, can give that role to anybody. So a role without a row is a refused request and
  a line "Security" on the Overview.
- **More than one** is supported from the first day and recommended (R-A14). Every line of the log names its
  administrator.
- **The last one cannot remove itself:** no page ends one's own right, and none ends the last live row. The machine
  can (10); it warns.

### 4.2 The door

`server.md` 7.2 to 7.4 has the detail. What is fixed here ◆ (R-A10, R-A11):

1. A second, confidential Keycloak client **`plantlibrary-admin`** with one return address, `/auth/admin/callback`. No
   password grant, no offline token, no device flow.
2. `GET /auth/admin/login` always asks Keycloak for a fresh sign-in (`prompt=login`, `max_age=0`).
3. The callback checks, in this order: the token's signature and audience; that it was made for this client; the role;
   the live row in `server_admin`; that the account **holds a second factor** (one call with the service account); that
   `auth_time` is at most 60 seconds old. One "no" is a refusal and a log line.
4. Then: a row in **`admin_session`** and a cookie `__Host-plantlibrary_admin` (HttpOnly, Secure, SameSite=Strict, path
   `/`), one hour, not renewed by use. Ending the row ends the session at the next request.
5. Administrative routes take **this cookie only**. A bearer token is never an administrator, whatever roles it holds.
6. **Asked again:** the acts marked F in 8.7 need an `auth_time` of at most ten minutes; else `403` with
   `code: sign_in_again`, the page sends the person through the sign-in and opens the dialog again with what was chosen.
7. Every changing request needs four things: the cookie (SameSite=Strict), a JSON body, the header
   `PlantLibrary-Admin: 1`, and an `Origin` that is the server's own.
8. Every answer of an administrative route carries `Cache-Control: no-store`.
9. The second factor is Keycloak's: one-time code or security key, set by a required action at the first sign-in.
   After the Keycloak update a "minimum level" per client (from 26.1) can replace the Server's own check of step 3; the
   check stays until a test proves the replacement.

### 4.3 The first administrator

- **A new installation.** The setup guide gets one more step after "the stack is up": `admin.py make-admin`. It asks
  for a name and an e-mail, makes the Keycloak user with the role and the two required actions (new password, second
  factor), adds the row, and prints a temporary password once on the terminal. No default account, no password in
  `.env`, and the garden account that `make_env.py` creates today does not become an administrator by itself.
- **This installation.** The same command, once, after slice `FA-S0`. Every account that exists then is marked
  `protected` by the migration (8.8). Until the command is run nothing changes: the Keycloak console with the bootstrap
  password stays the operator's way in, on the machine.
- The row is written with the migrations' database user. The Server's own user has no `INSERT` on `server_admin`
  (R-A9; needs the three database users of 8.1).

### 4.4 A locked-out administrator

- With a second administrator: that one sends a reset link or takes the second factor away (8.7).
- Alone: `admin.py recover-admin` on the machine sets a temporary password, removes the second factor, ends the
  sessions and writes a log line with the actor "machine".

### 4.5 Administrator and garden owner

| | Garden owner | Administrator |
|---|---|---|
| Is | a `user_profile` with a membership `owner` | a `server_admin` row |
| Answers | "may you change this garden?" | "may you run this server?" |
| Sees | everything in their gardens | no garden's content |
| Signs in with | the garden clients, cookie or bearer token | the client `plantlibrary-admin`, cookie only |
| On the other's routes | `401` on every `/api/v1/admin` route | `401` on every garden and `/me` route with the administrator's cookie |

A person who is both has two accounts. In one browser both sessions can be open: they are two cookies. The sign-in
service itself holds one person per browser; 12 names that edge.

**The daily glance** (R-A13 ◆): `server_admin.glance_user_id` names one ordinary account, set by that administrator
inside the Administration. For that account the user-side call of 7.2 carries `{needs_you: 2, worst: "urgent"}`: a
count and a word. The garden's sidebar shows "Administration: 2 things need you" as a link to the administrator's
sign-in. Slice `FA-S7`.

## 5. What an administrator sees

### 5.1 Seen, and never seen

| Seen | Never seen |
|---|---|
| name, e-mail, when registered, state, whether a second factor is set | a password, a code, a key |
| last online for each sign-in, the kind of app, later its name and version | where a device was; no address is stored (R-A20) |
| gardens by name, owner, number of members, plants and photos as counts, size | a plant, a note, a place, a plan, a photo, a tag |
| what failed, as a kind and a count ("14 thumbnails failed") | which picture, the text of an error with a user's words in it |
| that an export exists, its size and state | the export |
| the address of a failed sign-in, for 30 days | the address of a sign-in that worked |

- No "sign in as this user", no "open garden" (R-A16). Where an administrator is also a member with their other
  account, they open that garden like anybody.
- One line at the foot of the Overview: "These pages show accounts, devices and sizes, never what is in a garden.
  Whoever runs the machine this server is on can reach all of its data."
- The rule is enforced in one place: the administrative routes read the prepared numbers of 6.1 and the account
  tables. A test (14, proof 3) fails when a module under `app/api/routes/admin/` reads a content table.

### 5.2 Support

The user adds the helper's ordinary account to the garden (FEAT-PL-ORDER 8.3, by link) and removes it afterwards
(R-A17). If feature `N8`'s "a membership that ends by itself on its date" is built, the invitation gets an end date.
Nothing new here.

### 5.3 The log

Table `admin_audit` (`server.md` 7.5) ◆ (R-A18):

- **Written:** every act of an administrator with its result; every sign-in to the Administration and every refused
  one; **every opening of one person's page**, of their devices and of their export's state; what users ask about their
  own account (export, close, keep, a device signed out); what the Server does by itself (uploads paused at 5 GB, a
  removal carried out with its counts, an open act repeated, a lock after wrong passwords); what the machine does
  (`make-admin`, `recover-admin`, `unprotect`).
- **Not written:** ordinary sign-ins and syncs, and anything inside a garden. Looking at a list is not written; opening
  a person is.
- **Holds** ids, a kind, numbers, the result. Never a name, an e-mail or text a user wrote. Names are looked up when it
  is shown; a removed person reads "a removed user".
- **Cannot be changed:** a database trigger refuses `UPDATE`, `DELETE` and `TRUNCATE`; the Server's database user has
  `INSERT` and `SELECT` only; each line carries the hash of the one before. `admin.py status` checks the chain.
- **Kept for good.** It holds no personal text, so nothing has to run out.
- **Read by:** every administrator (page Activity); each user their own lines (9.3) with the day and the act, the
  contact line in place of the administrator's name.
- Keycloak's own admin events are switched on for the realm (30 days), so that an act done in its console is on record
  there.

## 6. Data

Additive migrations only. Nothing old is filled in except the photo sums, by the first nightly count.

### 6.1 New tables

| Table | Holds | Slice |
|---|---|---|
| `server_setting` | key, value, changed when and by whom: registration mode, owners may invite, default limit, uploads paused, deleted files' switch, contact line. Shared with FEAT-PL-ORDER (one table) | `FA-S0` |
| `job_schedule`, `service_check` | what the scheduler runs and when it last ran; the newest result of each health check | `FA-S0` |
| `user_activity` | for each user: last contact, last sync | `FA-S1` |
| `user_client` | for each sign-in session of a user: kind of app (from the token's `azp`), session id (`sid`), first and last contact, last sync, ended, refused; later device name and app version | `FA-S1` |
| `server_admin` | 4.1; `glance_user_id` | `FA-S2` |
| `admin_session` | 4.2 | `FA-S2` |
| `admin_audit` | 5.3 | `FA-S2` |
| `identity_mirror` | what Keycloak knows about an account, copied: enabled, created, second factor set, locked until, last sign-in, failed tries. Refreshed at night and when a person's page opens | `FA-S3` |
| `garden_usage` | for each garden: bytes and count of accepted photos, of unfinished uploads, of deleted photos' files; when counted | `FA-S3` |
| `storage_day` | one row a day and kind (users' photos, reference pictures, database, exports, free): bytes. One year | `FA-S3` |
| `request_error_hour`, `sync_refusal_day` | counters by kind: what went wrong, how often | `FA-S3` |
| `overview_put_aside` | administrator, line, until | `FA-S3` |
| `admin_act` | an act with two halves: kind, whom, by whom, state (`open`, `done`, `failed`, `taken back`), tries, class of the last error, due date (the day of a removal) | `FA-S4` |
| `removed_account` | the old Keycloak subject and the day: so that a removed identity is never created anew, and a restore removes it again | `FA-S6` |
| `notice` | to all or to one, kind, text or key, from, until, by | `FA-S7` |

### 6.2 Changed tables

| Table | New column | Meaning |
|---|---|---|
| `user_profile` | `access_state` | `active`, `waiting`, `blocked`, `leaving`. Existing rows: `active` |
| | `sessions_valid_from` | no token or cookie made before it counts |
| | `photo_limit_bytes` | empty: the default applies |
| | `protected` | true for every row that exists when the migration runs (R-A32) |
| | `uploads_paused` | photos of this account wait on its devices |
| `plant_image` | `upload_size_bytes` | the size named in the upload intent, for the limit and the signed address |

`client_device` stays as it is. Its `client_id` is unique over all users, so it cannot serve a shared computer
(`server.md` 13); `user_client` replaces it for "last online".

### 6.3 What the numbers mean

- **Last online** of a person: the newest authenticated request of any of their sign-ins, written at most every five
  minutes in a short transaction of its own (`server.md` 3.2). "Never signed in" when there is none.
- **Space of a person:** the photo bytes of every garden they own (R-A25). With several owners the garden counts for
  the owner with the oldest `owner` membership. A member's own space does not grow by what they add to another's
  garden; the page says so.
- **Space of the server:** users' photos + reference pictures ("Shared") + database + exports that wait + everything
  else on the disk + free. The parts sum to the whole. What cannot be measured reads "Not known", never 0.
- **Database rows** are estimated by the tables' sizes and shown as one row; they are never part of a limit.

## 7. Contract

SharedContracts' V2 rules hold: additive only; no new word in an enum an app of today reads; announced, then served;
page contracts through the design step with a version bump.

### 7.1 What every client meets ◆

| Change | Form | An app of today |
|---|---|---|
| A refusal says why | `401` with body `{"detail": …, "code": …}`; codes `account_blocked`, `account_waiting`, `account_leaving`, `signed_out` | handles the 401 as it does now (`server.md` 6.6); the field is new and ignored |
| The sign-in service is down | `503` in place of today's `401` (`SV-15`) | tries again later in place of signing the person out |
| A photo is refused for space | `413` with `code: storage_limit_reached` or `photo_too_large`; `507` with `code: server_storage_full` or `uploads_paused` | the photo stays on the device. Checked in the contract: a 413 at `complete` is final for that file, so the limit is checked at the **intent**, before any byte is sent |
| The intent names the size | optional `file_size_bytes` in the upload intent | sends none: checked at completion as today |
| Who is calling | optional request header `PlantLibrary-Client: <kind>/<version>; device=<id>` | sends none: the sign-in is listed by its kind only |

### 7.2 For the user

Each under `/api/v1/me`, for the signed-in person only. Names are the plan act's; the needs are fixed.

| Need | Slice |
|---|---|
| my space and my limit, by garden I own | `FA-S5` |
| my sign-ins (devices); end one; end all others | `FA-S4` |
| what an administrator did to my account | `FA-S4` |
| ask for my export; its state; fetch it | `FA-S6` |
| close my account; keep it after all | `FA-S6` |
| who runs this server (the contact line); the last backup (`N6`); for a linked account the glance of 4.5 | `FA-S3`, `FA-S7` |
| notices for me | `FA-S7` |

### 7.3 The administrative routes

- All under `/api/v1/admin`, tag `admin`, one router with one dependency `require_server_admin`. The list is
  `server.md` 9, plus what the pages ask in `ux.md` 11: counts for each state on Users; the full paged list of gardens;
  the daily history and the clean-ups on Storage; a list of all sign-ins for Devices; notices; put aside; the
  administrators' region; the user's own slice of the log.
- Acts go through one route, `POST /admin/users/{id}/acts`, with a kind. An act that cannot be done right now
  answers `409` with a `code` (`last_owner`, `act_open`, `protected`, `last_admin`, `own_account`).
- Sorting, filtering and paging are the Server's, from the first slice (UX-15).
- **Generated clients:** the TypeScript client carries the tag. The Python and the Kotlin client leave it out: no
  administration is built there, and no code for it should ship there.
- With `ADMIN_AREA` off (plain HTTP beyond localhost, R-A6) the whole prefix answers `404`.

### 7.4 Order

For each slice with a route: SharedContracts announces what clients will meet (7.1, 7.2) → the Server serves it and
exports → the contract wave regenerates → the web and the apps adopt. The design step (9.4) runs beside the Server's
first slices: no page is built before its page contract exists.

## 8. Server

Detail and traps: `areas/server.md`. This section fixes the content of each part.

### 8.1 Ground

Before self-registration opens and before any administrative route exists ◆ (R-A43). All checked at the source:

1. **The sign-in service's console is closed to the outside.** `deploy/household/Caddyfile` passes everything on the
   sign-in address to Keycloak today. It passes only `/realms/plantlibrary/*`, `/resources/*` and `/robots.txt`;
   `/admin` and `/realms/master` answer on the machine only. In the plain-HTTP setup Keycloak's port is open to the
   home network without Caddy: the same rule there. Trap (`server.md` 7.1): the console signs in through the public
   address unless its own address is set to the local one; proved in the household test.
2. **Three database users, none the superuser:** one that owns the schema and runs migrations, one for the Server and
   the worker, one for Keycloak's own database. `compose.yml` gives the API and Keycloak the superuser today. New
   installs through `postgres-init/`, the running one by a script that adds users and removes nothing. The backup
   service of `N6` gets a fourth, read-only. The same for the photo store: the Server uses its root account today and
   gets one of its own.
3. **Keycloak is brought to its current release** (26.0 is far behind), by the documented path, with a backup before
   and a sign-in test after. Not proved yet (17).
4. **`realm-step`:** an idempotent step with `--check` that brings a running realm to what the feature needs, because
   the start-up import runs once and skips a realm that exists. It adds: the role `plantlibrary-admin`; the client
   `plantlibrary-admin`; the service client `plantlibrary-server` with `view-users`, `manage-users`, `view-events` and
   nothing else; the events (sign-in and admin, 30 days, the kinds named one by one); the required action for the
   second factor. FEAT-PL-ORDER's realm changes go through the same step.
5. **One scheduler** service in the compose file with `job_schedule`: the health checks, the nightly count, the
   comparison with Keycloak, open acts. Line `SV2-P03` (frost warning) uses the same one; whichever is built first
   creates it.
6. `server_setting`; a health check for the worker; a build number in the image.

No person sees a change after this slice. It is the one that should not wait.

### 8.2 The gate

One function is passed by every request today, `get_current_user_profile` (`app/core/security.py`). The gate lives
there and costs no query: the user's row is loaded already. `server.md` 6.1.

- Refused unless `access_state` is `active`; refused when the token or cookie is older than `sessions_valid_from`.
  The answer is 7.1's `401` with its `code`.
- **`waiting`** is FEAT-PL-ORDER's mode `approval`: the account exists and is let in by an act.
- **`leaving`** ◆ (R-A31): refused everywhere except the calls that show the account's state, fetch its export, keep
  the account and sign out, and only for a browser session, never for a bearer token.
- A new `user_profile` (first valid token, `SV-08`) starts `active` or `waiting` by the registration mode, and is
  refused when its subject stands in `removed_account`.
- The e-mail is no longer unique and is refreshed from the token (FEAT-PL-ORDER 9; closes the 500 of `server.md` 13).
- A photo address that was already handed out works on for its 5 or 15 minutes. Accepted.

### 8.3 Last contact

`server.md` 3. From the token of every authenticated request: the client (`azp`: web, desktop or phone) and the
sign-in session (`sid`). One row in `user_client` for each, updated at most every five minutes; `user_activity` holds
the person's newest. Sync writes "last sync" beside it. The browser session of the web counts by its cookie's id.

This needs no change in any client. The device's own name and the app's version come with the header of 7.1 in
`FA-S7`; until then a row reads "Phone app, signed in 3 Mar".

### 8.4 The accounts' mirror

`server.md` 2. The Server reads Keycloak with the service client and keeps a copy (`identity_mirror`), so that a list
of 500 people is one query and the page still loads when Keycloak is down. At night the two are compared: an account
disabled there and active here is blocked here (the stricter half), unless an act on it is open. Name and e-mail stay
Keycloak's; the pages show them read-only.

### 8.5 Space and limits

`server.md` 4.

- **Counting:** a running sum for each garden, corrected by a nightly recount; the store's own listing is compared
  with it once a week. `storage_day` gets one row a day.
- **Limits** ◆ (R-A26): photos only. Checked three times: at the intent (the named size against what is left), in the
  signed address (the store refuses another length; not proved, 17), at completion (the real size). The limit of a
  garden's photos is its owner's.
- **The floor** ◆ (R-A27): with less than 5 GB free on the disk of the store, every intent answers `507`.
  `uploads_paused` for everybody is a setting, for one person a column; both answer `507` with their code.
- **What stays in the store for ever today** ◆ (R-A28): the Server has no call that removes a file. So the files of
  deleted photos, of unfinished uploads and of replaced pictures stay. From this slice: they are counted and shown;
  deleted photos' files go 30 days after the deletion **only with the switch on** (off by default; the operator's
  word); unfinished uploads older than seven days and exports that ran out go by the administrator's button. The
  clean-up removes files only and never writes a `deleted` change into the feed.
- **`S5`** (R-A45): after `complete` the accepted file can no longer be replaced through the old address; the plan act
  chooses the way (a new key at completion, or a check of size and hash before each read). **`F-SV1-B24-02`**: the
  intent accepts pictures only; announced first, because it changes what a client may send.

### 8.6 Health

`server.md` 5. Checked once a minute by the scheduler, stored in `service_check`, read by the page; a page view never
runs a check. The checks: database and its revision against the code; the store and its free space; the sign-in
service; the worker (last job finished); the web app's build against the Server's; the certificate's end; backup and
restore check (from `N6`'s status file); mail (configured or not; a state, not a fault); the clock; the providers.

The Server never reads the Docker socket, another container's log, the backup folder's content or `.env`.

### 8.7 Acts

`server.md` 6.2 and 6.3; the wording of every dialog is `ux.md` 7. F: asked again (4.2). Every act writes its log line
in the same transaction as its Server half.

| Act | Server | Sign-in service | F | Undone by |
|---|---|---|---|---|
| Invite a person without a garden; let a waiting one in; turn one away | FEAT-PL-ORDER's invitation and state; turning away removes at once (it holds nothing) | account made or removed | | inviting again; block |
| Change how people get in | `server_setting` | none | F for `open` | changing it back |
| Block / unblock | `blocked` / `active` | `enabled` false / true | F | the other one |
| Sign out everywhere | `sessions_valid_from = now` | logout; set a second time after its yes | | signing in |
| End one sign-in | its `user_client` row ended and refused | that session deleted | | signing in |
| Reset link ◆ (R-A24) | FEAT-PL-ORDER's token (8.3 there): 32 random bytes, only the hash stored, 24 hours, one use; shown once to copy | password replaced when the link is used; sessions ended then | F | another link |
| Take the second factor away | log | credential deleted, logout | F | the person sets a new one |
| Unlock after wrong passwords | log | lock deleted | | not needed |
| Set a limit; pause or allow photo uploads (one person, everybody) | column or setting | none | | another value |
| Hand a garden over; set an owner for a garden without one ◆ (R-A33) | the membership `owner` moves; the garden's bytes count for the new owner; both are told | none | | handing back |
| Remove; restore | 8.8 | `enabled` false; true | F | "Restore" for 30 days |
| End an administrator's right | `server_admin` ended, their `admin_session` rows ended, same transaction | role removed | F | `make-admin` on the machine |
| Link my gardening account (4.5) | `glance_user_id` | none | F | unlink |

- **Two halves:** table `admin_act`. If Keycloak does not answer, the act stays `open`, is repeated after 1, 5 and 15
  minutes and then hourly, and the page says "Blocked here. The sign-in service has not confirmed it yet." One open
  act for each person and kind; a second administrator gets `409 act_open`.
- **Never offered:** deleting a photo, a plant or a note; removing a garden that has an owner; reading a garden; a
  restore; several people at once (`ux.md` 7, last paragraph).
- **A lost phone** (R-A36): "End one sign-in" refuses that phone from then on; the person, or the administrator,
  follows with a reset link. The phone keeps its local copy; its own lock protects it.
- **Rates** (R-A37): 30 acts an hour, 5 removals and 10 reset links a day for each administrator; FEAT-PL-ORDER's
  limiter module.

### 8.8 Leaving: export and removal

`server.md` 6.4 and 6.5 ◆ (R-A30 to R-A35).

**Export.** Asked by the user in Settings on the web. A job writes into the store under `exports/`: one garden archive
(feature `N15`, its format unchanged) for each garden they own, and one file with the account's facts (name, e-mail,
sign-ins, limit, the log lines about them). In parts of 2 GB at most. Refused with a sentence when the disk would
fall below the 5 GB floor. Kept seven days; the link lives five minutes; one export at a time. Not in it: gardens of
others they are a member of.

**Closing.** By the user ("Close my account", FEAT-PL-ORDER 9) or by an administrator ("Remove"). Both lead to the
same state:

1. **Refused first** when the person is the only owner of a garden that has other members (`409 last_owner`), with
   the garden named and the hand-over offered. Refused from a page when the account is `protected` (`409 protected`).
2. **Now:** `leaving`; the open act carries the date 30 days ahead; sign-ins ended on both sides. The dialog names
   what will go, with counts, and says whether an export exists.
3. **Meanwhile** the person can sign in on the web to one page: download my data, sign out, and "Keep my account"
   when they closed it themselves. An administrator can restore it on any day. Nothing was removed.
4. **On the date** the job works in this order, each step repeatable: the store's files under each garden only they
   are in; those gardens (their rows go by foreign key); their memberships elsewhere (what they wrote there stays with
   that garden, and `N8`'s stamps then read "a removed member"); sign-ins and activity; the `user_profile`; the row in
   `removed_account`; last the Keycloak user. A log line with the counts.
5. **A failure** leaves the state "Removal failed" on the Overview; the job goes on where it stopped.

**At once, without the waiting time:** only an invitation, a registration that still waits, or an account that never
signed in.

**What it cannot reach, said in the dialog on both sides:** the copies on the person's own devices; the backups, which
keep the data until they rotate out (about five weeks); other people's shared gardens.

**Backups:** the list of removals also lies beside the backups, and `restore.sh` applies it at its end, so that a
restore does not bring a removed person back.

### 8.9 Notices

Table `notice`; the user-side call of 7.2; a banner region in all three shells (`ux.md` 6.8, 8.1, 9 point 8). One
sentence to everybody from an administrator; automatic ones to one person (space nearly full, signed out by the
administrator, the account is leaving, the export is ready). No chat, no reply. A notice reaches a device at its next
contact. Slice `FA-S7`; until then the refusal's `code` and its sentence carry what a person must know.

## 9. Web

Detail, wireframes and every sentence: `areas/ux.md` sections 5 to 9. Fixed here:

### 9.1 Map and shell

```
/admin             Overview    Is all well, and what needs me?
/admin/users       Users       Who is registered, when last here, how much space?
/admin/users/:id   User        Everything about one person, and every act on them
/admin/gardens     Gardens     Which gardens exist, who owns them, which have no owner?
/admin/storage     Storage     What fills the disk, who grows, what can be freed, the limits
/admin/devices     Devices     Which apps talk to this server, how old, which one fails?
/admin/server      Server      Does every part run, versions, failed jobs, the last backup
/admin/notices     Notices     What do I tell everybody?
/admin/activity    Activity    Who did what, and when?
```

- The Dashboard's shell stays; inside `/admin` its sidebar holds these destinations, the garden's regions are absent,
  the identity reads the name and "Administrator" (`ux.md` 5.2, amended by its section 13: the first entry is "Sign out
  of the Administration").
- **Its own guard and its own client.** `/admin` does not pass `MembershipGuard` (which sends an account without a
  garden to "Create your garden"). An `AdminGuard` asks `GET /api/v1/admin/session`. Without a session every `/admin`
  address shows one page: "Administration. Sign in with an administrator's account." With `ADMIN_AREA` off: "The
  Administration needs HTTPS. How to set it up."
- The administrative calls use a client of their own that sends the header of 4.2 and never the garden session's
  state. The code under `src/admin/` is loaded only on `/admin` (a chunk of its own).

### 9.2 Pages

| Page | First slice | Holds | Later |
|---|---|---|---|
| Overview | `FA-S3` | the fact line ("All is well" / "2 things need you"); the list "Needs you" from the fixed conditions of `ux.md` 6.1.1; four tiles; up to eight users as a table; the newest log lines | put aside; "this week" counts above eight users |
| Users | `FA-S3` read; `FA-S4` acts | name, state, last seen, devices, gardens, space, since; search, state filter with counts, paging; "how people get in" with its switch; "Invite a person…"; the waiting list; a region **Administrators** (name, last sign-in, second factor set, "made on the server's machine: how") with "End this administrator's right…" | CSV; more filters |
| User | `FA-S3` read; `FA-S4`, `FA-S5`, `FA-S6` acts | sign-in state; sign-ins (devices); space by garden with the limit; gardens with role; their data (export and removal as states); account (read-only, "managed in the sign-in service"); history; the account acts | device name and version |
| Storage | `FA-S3` read; `FA-S5` acts | the disk; what PlantLibrary holds, as a bar with its table; who, by user and by garden; what can be freed; the limits | the line over time (`FA-S7`) |
| Server | `FA-S3` | checks; backup and restore check (from `N6`); versions; background work by kind with "Retry failed"; grouped errors; addresses and settings read-only; the provider states; "Copy the server report" (no name in it) | a pause for maintenance (not planned) |
| Activity | `FA-S4` | the log with filters; a tab "Sign-in and security": failed sign-ins by day, locks, refused tries at the Administration, a role without a row, rate limits hit; from Keycloak's events (30 days) and the Server's counters | CSV |
| Gardens | `FA-S6` | every garden by name, owner, members, counts, size, last change; the filter "without an owner"; "Set an owner…", "Hand over…". No "Open garden" | |
| Devices | `FA-S7` | all sign-ins with kind, name, version, last seen, last sync, the newest refusal; the filter "too old for this server" (shown, never refused, R-A41) | "Tell their owners…" |
| Notices | `FA-S7` | showing now, planned, past, sent by the server; "New notice…" | to chosen users |

Rules of every page (`ux.md` 5.3): one heading and one fact line that ends with when the numbers were taken; loading,
empty, error and "connection lost" for each region; the address holds the view; a number that could not be measured
reads "Not known"; no id is ever a label; down to 640 px, Overview and User also at 360 px.

### 9.3 For the user

`ux.md` 8. The rule ◆ (R-A19): a user sees about themselves what the administrator sees about them.

- **Settings on the web** grows from three sections to six: Account & connection (with the administrator's contact
  line, the backup line of `N6`, "Changes by an administrator"), **Your space**, **Devices** (sign out one, sign out
  everywhere else), **Your data** (download my data, close my account), Appearance, Providers. `PageContract_Settings.md`
  says today that there is no device list and no storage section; the design step amends it.
- **One sentence for each refusal, the same on all three clients** (`ux.md` 8.2): blocked, waiting, leaving, signed
  out, space full, uploads paused, the account no longer exists. Today the desktop says "Check your connection and try
  again" and the phone says nothing.
- **Desktop and phone** get: these sentences; one line "Your space"; the contact line; the notice banner (`FA-S7`);
  links to the web for devices, data and closing (R-A35). No more.

### 9.4 The design step

One step in SharedContracts before any page is built, as a minor version of the design (`ux.md` 9, 16 points). What is
missing today, checked: the Dashboard has no chart library and its `Table` has neither sort nor pages.

- New or widened: a **meter** (in `C-19`), a **stacked single bar** and the **line** on the web (in `C-04`), a
  **pager** and server-side sort in `C-03`, an **action menu**, a **copy field** with "shown once", date with time, the
  **notice region** in three shells, the Administration form of the shell, nine sidebar drawings, the new state words
  in `C-16`, two copy rules (sizes, times, "Not known"), the round trip of a fresh sign-in in the write pattern.
- Not needed: the typed confirmation (its only user, "Remove now", is not built).
- Nine page contracts for the web, the amended Settings contract, and the rename of "Admin review" to "Review", each
  with its Gallery page.

## 10. The machine

One entry, `deploy/household/admin.py`, run on the server's machine by the person who runs it (R-A2). It reads its
own connection data; it prints no secret. Each changing verb writes a log line with the actor "machine".

| Verb | Does | Slice |
|---|---|---|
| `status` | read-only: every health check with its word; the last backup and restore check; users with state, last online and space; what needs attention; whether the log's chain is whole. Works on a plain-HTTP install and while the web is down | `FA-S2`, grows with `FA-S3` |
| `realm-step [--check]` | 8.1, point 4 | `FA-S0` |
| `make-admin` | 4.3 | `FA-S2` |
| `end-admin`, `recover-admin` | 4.1, 4.4 | `FA-S2` |
| `export <account> --to <folder>` | the export of 8.8 into a folder of the machine, for an account that cannot sign in | `FA-S6` |
| `unprotect <account>` | takes `protected` off one account | `FA-S6` |

- Whether these are files of their own behind the entry (`make_admin.py`, `realm_step.py` in `server.md`) is the plan
  act's choice.
- **Not planned:** a verb that ends a waiting time early. It would delete a person's data at once; the operator can
  ask for it.
- A **static page** `server-down.html` served by Caddy when the API does not answer: "The server does not answer", the
  three commands (`docker compose ps`, `logs`, the guide's check), and nothing that needs the API (`FA-S3`).

## 11. Security

The threats and the answer to each: `server.md` 7.6. The ones that shaped the design:

| Threat | Answer |
|---|---|
| A normal user calls an administrative route | one router, one dependency; a test walks the real route table (14, proof 1); the matrix of 14, proof 2 |
| A garden session or a phone's token is stolen | it is never an administrator's: another client, another cookie, no bearer path (4.2) |
| The administrator's cookie is stolen | one hour; ended by a row; dangerous acts need a sign-in of the last ten minutes; rates; it cannot make an administrator |
| A page of the web app is made to send a request (CSRF), or a script runs in it (XSS) | the four locks of 4.2; the cookie is HttpOnly; the content security policy that Caddy sets already; `no-store` |
| The service client's secret leaks | it can block, reset and hand out the role: the role alone opens nothing (R-A8); it cannot write `server_admin`; `realm-step` renews it |
| A hole in the API reaches the database | the Server's user is no superuser, cannot touch Keycloak's database, cannot change the log, cannot add an administrator (8.1) |
| The sign-in service's console is found from outside | closed at the proxy (8.1) |
| An administrator misuses the right | sees no content; every act and every look is on a log they cannot change and the person can read; a removal waits 30 days; existing accounts are protected; a second administrator sees it |
| Many registrations, many wrong passwords, many photos | FEAT-PL-ORDER's limiter (10 tries in 10 minutes for each address); Keycloak's lock; the default limit; the 5 GB floor; the Overview's lines for a jump in growth |
| A blocked person's token still works | the gate refuses at once; `sessions_valid_from` is set again after Keycloak's yes (`server.md` 6.3) |

Not answered by design, said plainly: whoever has the machine has everything; a device's local copy is the device's.

## 12. Edge cases

| Case | What happens |
|---|---|
| The sign-in service is down | The pages load from the mirror with "The sign-in service did not answer". Acts with a Keycloak half stay open and are repeated. Nobody new can sign in, an administrator included: the machine |
| The API is down | The static page |
| A gardener's sign-in is open in the same browser | The sign-in service holds one person for each browser. The administrator's sign-in must not silently reuse or end the gardener's. The plan act chooses and proves one way: the door asks Keycloak to end its own session first (one confirmation), or the sign-in page offers "another account". The gardener's PlantLibrary session, a cookie of its own, stays (17, not proved) |
| An administrator's right is ended while they are signed in | Their sessions end in the same transaction |
| Two administrators act on the same person | One open act for each person and kind; the second gets "Alex Example is doing this already" |
| The role is in a token, the row is missing | Refused; a line "Security" on the Overview: somebody handed out the role |
| A limit is set below the use | Nothing is deleted; the row reads "420 %"; new photos are refused; plants, tasks and notes sync |
| A hand-over puts the new owner above their limit | The dialog says so before; afterwards only new photos are refused |
| A leaving person owns a garden alone and others are in it | Refused until handed over. An administrator can hand it over for them |
| A leaving person is a member of others' gardens | The membership ends on the date; what they wrote stays |
| A garden has no owner (an owner removed by other means) | "The garden has no owner" under "Needs you"; the administrator names one among its members |
| A removed person registers again with the same e-mail | A new, empty account. The old identity never comes back (`removed_account`) |
| A backup is restored | The removal list is applied again. Acts after the backup's time are undone with it: the Overview says "This server was restored from a backup of 20 Dec. Check blocked accounts." |
| The export is larger than the free space | Refused before it starts, with the numbers |
| A phone was offline for months and its person is blocked | Nothing is lost on the phone. At its next contact: the sentence for "blocked" |
| An account was disabled in Keycloak's console directly | The nightly comparison blocks it here too |
| The clocks of Server and sign-in service differ | A check on the Server page; the 60 seconds of the door fail closed |
| A plain-HTTP install | `ADMIN_AREA` is off: the prefix answers 404, the page explains, `admin.py status` answers |
| An app is too old | Listed on Devices; never refused (R-A41) |
| A lost phone should be emptied from afar | **Not planned** (R-A36). It would need the device's id in every request, an erase on the phone, and it destroys changes that never synced. Described here for the operator's word |

## 13. For many users

### 13.1 A household now, and a server several households share

What the slices already give, in the order in which a growing server needs it:

| Question | Answer in this design |
|---|---|
| **Isolation.** Can one person reach another's garden? | Every garden route passes `require_garden_role`; the administrative routes pass their own guard; neither accepts the other's session. Proof 2 and its mirror image (14) |
| **Who gets in?** | FEAT-PL-ORDER's modes; `invitation` is the default. The switch to `open` is asked again and says what it means |
| **Space.** Who pays for the disk? | The default limit for new accounts, one limit for each person, the 5 GB floor, the pause, the Storage page with who grows and what can be freed |
| **Rates.** | Sign-in, registration and reset tries (FEAT-PL-ORDER); acts of an administrator (R-A37); a push holds at most 5,000 changes already; a device that sends thousands of photos in a day raises a line |
| **Abuse.** | Block, pause uploads, a limit. No judging of content, because none is seen: a quarrel inside a garden is its owner's |
| **Legal texts.** | Two optional settings, shown on `/join` and in Settings when set: a link to terms and one to a privacy text. The texts are the operator's. A household needs none |
| **Storage cost.** | The backups keep up to 11 full copies of the photos on the same disk by default (a finding, 17). The Storage page shows "everything else on this disk" so that it is seen |
| **Scale.** | Lists are paged and sorted by the Server; numbers are prepared, never summed for a page view. Designed for some hundreds of people on one machine. More was not examined |

### 13.2 A public service: described, not planned

Offering a server to strangers is publishing: **the operator's decision** (R-A46). It would need, beyond this design:

1. Proof of an e-mail address at registration, so a mail server.
2. Protection of registration against robots.
3. Terms and a privacy text that a person accepts, with the day kept; a contract with whoever hosts the machine.
4. Written rules for how long what is kept: the log, the sign-in events, the backups.
5. A way to report a member, and a rule for what an administrator may look at then. It is the first rule of this
   design to think over again (R-A16).
6. Backups in another place; alarms that reach somebody who is not looking (mail or the like).
7. A review of the tables all gardens share (`plant_profile`, `taxon`, `source_record`, `enrichment_job`): what one
   person writes there, another reads.
8. A pause for maintenance; an app store's rule that an account can be deleted from a web address (it can: 9.3).
9. A person who is on call.

None of it is in a slice. `SYS-SEC-PRIVACY-006` asks that export, deletion and keeping are defined before such a
release: 8.8, 5.3 and point 4 here are that definition's first half.

## 14. The proof

By the skill `real-stack-testing`: the production entry point, a real database, the routes for real; only process
boundaries are replaced. Every account in a test is made up ("Alex Example"). No test touches the operator's data or
the development stack's data: the removal and restore proofs run in the household test's own stack, which is built
from nothing and removed.

| # | Proves | How | Tier |
|---|---|---|---|
| 1 | No administrative route is without its guard | A test walks the real application's route table: every route under `/api/v1/admin` carries `require_server_admin`; no route with the tag `admin` lies outside the prefix. It fails for a new route without the guard | default |
| 2 | **A normal user is refused on every administrative route** | The matrix is built from the OpenAPI export, so a new route is in it by itself. For every route and method: no sign-in; a normal user's cookie; a normal user's bearer token; a garden owner's; a token with the role but no row; a row but no role; a session that ran out; a session of an ended administrator; the right cookie without the header or with a foreign `Origin`. Each is refused **and** the database is unchanged afterwards | default; and with **a real Keycloak and a real Server** in the stack tier: two made-up accounts, real tokens |
| 3 | The mirror image, and "never content" | The administrator's cookie is refused on every garden and `/me` route. No module of the administrative routes imports a content model | default |
| 4 | The gate | Blocked, waiting, leaving and signed out, for cookie and bearer token, on sync, media and pages; the three calls open to a leaving account and nothing else; on PostgreSQL as well | default; stack (PostgreSQL leg) |
| 5 | Both halves, with a real Keycloak | Block: the real refresh is refused. Sign out everywhere: the old refresh token is refused. Reset link: the old password fails, the new one works. No second factor: no session. A sign-in older than ten minutes: `sign_in_again`. Then with Keycloak stopped: the act stays open, the gate already refuses, the act completes after the start | stack; the stopped half in the household test's own stack |
| 6 | The log | On PostgreSQL the Server's user cannot change or delete a line; the chain verifies; each act and each opening of a person writes exactly one line; a refused act writes one too | stack |
| 7 | The whole, in a real browser | The household install from nothing; `admin.py make-admin`; sign in with a second factor (the test computes the code from the secret it set up); the Overview shows real numbers; block a made-up person and see their browser refused with the sentence. A normal user in a second browser gets the sign-in page of the Administration on every `/admin` address and a refusal on every administrative call. DOM, request and stored state are asserted together; a console error or an unasserted 4xx or 5xx fails the run | real tier `household` |
| 8 | Limits | At the intent, in the signed address (the real store refuses another length), at completion; the codes; the floor; the pause | default; stack with the real store |
| 9 | Leaving | Export of a made-up account opens as garden archives; close, sign in to the one page, keep; close again, move the date, run the job: files gone from the store, rows gone, the shared garden and the other member untouched; restore from a backup made before: the person is removed again | the household test's own stack |
| 10 | The clients' sentences | Each app shows the right sentence for each `code`, against the real Server: web in the live specs, phone and desktop by their suites' real-stack rules | each suite's |
| 11 | A review | The security review of everything since the feature's first commit, as row `SV-V1-SEC-02` did it; its findings become rows | once, after `FA-S4`, again after `FA-S6` |

A skipped required test is a failure. Proofs 5, 6, 7 and 9 take the lock `STACK`.

## 15. Slices

Size: S, M, L. Risk: L, M, H. Each is useful alone. A batch that touches sign-in, schema or security runs on Opus.

| Slice | A person can afterwards | Suites | Size | Risk | Needs |
|---|---|---|---|---|---|
| `FA-S0` Ground | nothing visible; the server is safe to open | Server | M | H | the Server's V2 package |
| `FA-S1` Gate and last contact | a blocked account is out at once; "last online" starts to be recorded | SharedContracts, Server; the sentences on web, phone, desktop | M | H | `FA-S0`; with or right after the line that creates accounts on first sign-in |
| `FA-S2` Door | an administrator exists and can sign in; `admin.py status` answers | Server | M | H | `FA-S0` |
| `FA-S3` See | **who is registered, how much space, when last online, is all well** | SharedContracts (design step, wave), Server, Dashboard | L | M | `FA-S1`, `FA-S2`; the backup line needs `N6-S1` |
| `FA-S4` Act | invite, let in, block, sign out, reset link, end a sign-in; read the log; the user sees their devices and what was done | Server, Dashboard | L | H | `FA-S3`; FEAT-PL-ORDER's slice `A-1` for invitation and reset link |
| `FA-S5` Limits | a limit for each person, a full disk that stops photos and nothing else, "Your space" | SharedContracts, Server, Dashboard, AndroidApp, PyApp | M | H | `FA-S1`; the photo batches of `SV1-P05` |
| `FA-S6` Leave | download my data, close my account, hand a garden over, a garden without an owner | Server, Dashboard | L | H | `FA-S4`; `N15`; FEAT-PL-ORDER's slice `G-2` |
| `FA-S7` Tell, and many | a notice to everybody; devices by name and version; the line over time; CSV; the glance | SharedContracts, Server, all three clients | M | M | `FA-S4` |

### FA-S0 Ground

Section 8.1, all six points; `admin.py realm-step`. Done when: the sign-in address answers nothing under `/admin` and
`/realms/master` from outside and still signs people in; the three database users exist and the stack runs with
them; Keycloak runs its current release with the old realm's accounts; `realm-step --check` reports "nothing to do" on
a second run; the household install test is green from nothing. Risk H: it changes the running installation's
database users and its sign-in service. A backup before, the restore drill after.

### FA-S1 Gate and last contact

Sections 7.1 (the first two changes), 8.2, 8.3. Done when: proof 4; a made-up account blocked in the database is
refused on its next request for cookie and bearer token; `user_client` and `user_activity` fill from real requests of
all three kinds of client; the 503. Closes `S7`, `SV-15`, `P-8`. The sentences on the three clients (9.3) come with it
or right after.

### FA-S2 Door

Sections 4, 5.3, 7.3 (the router and its guard, `GET /session`), 10 (`status`, `make-admin`, `end-admin`,
`recover-admin`). Done when: proofs 1, 2, 3, 6 and the sign-in half of 5; `ADMIN_AREA`. No page yet.

### FA-S3 See

Sections 8.4, 8.5 (counting only), 8.6, 9.1, 9.2 (Overview, Users, User, Storage, Server, each read-only), 9.4, the
static page. Done when: proof 7 up to "the Overview shows real numbers"; the sums on Storage add up against the real
store; a list of 500 made-up people pages and sorts on the Server. The design step and the announce step come first.

### FA-S4 Act

Sections 8.7 (all acts but limits, hand-over and removal), 9.2 (Users' acts, Activity), 9.3 (Devices and "Changes by
an administrator" in Settings), 7.2 (my sign-ins, my log lines). Done when: proof 5 whole, proof 7 whole, proof 11.

### FA-S5 Limits

Sections 7.1 (the last three changes), 8.5 (limits, floor, pause, clean-ups, `S5`, `F-SV1-B24-02`), 9.2 (Storage's
acts), 9.3 ("Your space", the sentences for "space full"). Done when: proof 8; an app of today, which names no size,
still uploads.

### FA-S6 Leave

Sections 8.8, 9.2 (Gardens; "Their data" on User), 9.3 ("Your data"), 10 (`export`, `unprotect`), the change in
`restore.sh`. Done when: proof 9; proof 11 again. Risk H: it is the one slice with a job that deletes.

### FA-S7 Tell, and many

Sections 8.9, 4.5 (the glance), 7.1 (the header), 9.2 (Devices, Notices, the line over time, CSV). Done when: a notice
written on the web shows on all three clients at their next contact; a device row carries the name its app sent.

**Order against the other designs.** `FA-S0` before FEAT-PL-ORDER's `A-1` (self-registration). `FA-S1` with the line
that creates an account at its first sign-in. `N6-S1` before or with `FA-S3`. FEAT-PL-ORDER's `G-2` and `N15` before
`FA-S6`. The queue lines are `QUEUE_LINES.md`.

## 16. The other designs: taken, changed, replaced

Asked by the orchestrating session; the operator ordered the Administration, so this design decides.

**Feature `N6`, "the host looks after itself"** (`../PL-ideas/FEATURES.md`; `PI-18` to `PI-20`):

| Part | Outcome | Why |
|---|---|---|
| `N6-S1` the backup service in the compose file, over the network, no Docker socket, a status file, a second folder (`PI-18`) | **Taken as written**, plus: a database user of its own, read-only (8.1); the counts taken inside the dump's snapshot; the photos compared, not only copied; the size of the kept copies and the free space of the backup folder in the status file (`server.md` 5.3). Linked copies in place of 11 full ones are proposed there: what the backups keep is the operator's word | It is what turns "Backup: not known" into a fact. Should come early |
| `N6-S2` the weekly restore check into a scratch database (`PI-20`) | **Taken as written** | |
| "No version check" (`PI-20`) | **Taken** (R-A3) | |
| `PI-19` "an administrator is an e-mail in the environment" (`PLANTLIBRARY_HOST_ADMINS`) | **Replaced** by the account of section 4 | With registration open and no proof of an address, anybody could register a listed e-mail. One kind of administrator, not two |
| `N6-S3` the route `GET /api/v1/host/status` | **Replaced** by the health route of 8.6 behind the administrator's guard; the status file is read by the scheduler's check | One route for the server's state |
| `N6-S3` "`last_seen_at` is written" | **Replaced** by 8.3 | Sync carries no device id; the token carries the sign-in |
| `N6-S3` failed jobs as counts | **Moved** to 8.6 and the Server page | |
| `N6-S4` the page "Host" | **Replaced** by Administration › Server (9.2) | |
| `N6-S4` one backup line in every member's Settings | **Taken**; it stands in Account & connection (9.3). Its user-side answer is built by `N6`'s line and widened by `FA-S3` with the contact line (7.2): one answer, not two | A member should know whether the server is backed up |

**Feature `N15`, "take your garden with you":** its archive is this design's export format, unchanged; an export is
one archive for each owned garden plus the account's file (8.8). `N15`'s import stays its own. `N15` never deletes;
neither does the export. `FA-S6` waits for `N15`'s Server slice.

**Feature `N8`, "who did it":** its stamps (`created_by` and the like) name a `user_profile`. After a removal they
must not point at a row that is gone and must not keep the name: they read "a removed member". `N8`'s "a membership
that ends by itself on its date" is what makes 5.2's support visit end by itself. The administrator's log (5.3) and
`N8` are two things: `N8` is inside a garden and for its members; the log is about accounts and for administrators.

**FEAT-PL-ORDER, points 8 and 9:** used as written. This design gives it the gate, the service client, `realm-step`,
`server_setting`, the removal and the ownerless garden; it takes from it the modes, the invitation and the reset
link, `last_owner`, the limiter. Two changes asked of it (R-A31, R-A35): a leaving account keeps three calls; closing
the account is built once, on the web, and the phone and the desktop link to it.

**Runbook lines:** the member part of `SV2-P01` is FEAT-PL-ORDER's `G-2` already. What stays in `SV2-P01` (an account
from the first valid token) must pass the gate. `SV2-P03` shares the scheduler.

## 17. Found in passing; not proved

**Found, each for the suite that has to act** (`server.md` 13 has the lines and places):

| Finding | Priority | Where it is closed |
|---|---|---|
| Keycloak's console and admin interface are published by the HTTPS setups | P1 | `FA-S0` |
| The API and Keycloak use the database's superuser | P1 | `FA-S0` |
| A person disabled in Keycloak keeps the web for up to 12 hours (`S7`) | P1 | `FA-S1` |
| The same e-mail with a new Keycloak account: 500 at the first sign-in; a changed e-mail never arrives | P2, P1 with self-registration | FEAT-PL-ORDER's account line; `FA-S1` |
| The backups hold up to 11 full copies of the photos, on the same disk by default | P2 | `N6-S1` shows their size; keeping linked copies in place of full ones is the operator's word |
| The Server never removes a file from the store | P2 | `FA-S5` |
| A shared computer's device cannot belong to two people | P2 | `FA-S1` (`user_client`) |
| Refused changes leave no trace on the Server; desktop and phone say "Sync complete" or nothing | P2 | `FA-S3` (`sync_refusal_day`), the clients' sentences |
| A restore undoes blocks made after the backup | P2 | `FA-S6` (the line on the Overview) |
| The worker has no health check, the image no build number | P3 | `FA-S0` |

**Not proved; each is proved by the batch that builds it:**

1. The service client's calls against a real Keycloak. Its rights were read in the documentation and the source.
2. That the store (`pgsty/silo`) refuses an upload of another length than the signed one.
3. That the console still works on the machine once `/admin` and `/realms/master` are closed outside.
4. The update of a running Keycloak database from 26.0 to the current release; after it: `sid`, `auth_time`, the
   refusal of old refresh and offline tokens, the second factor's check.
5. That the free space the API container sees is the disk of the volumes on the operator's machine.
6. What each client does on a 401 with a `code`, on a 507 and on a 503. It was read in the source, not run.
7. The administrator's sign-in in a browser that holds a gardener's session at the sign-in service (12).
8. The sizes of the slices. They are estimates from reading.
